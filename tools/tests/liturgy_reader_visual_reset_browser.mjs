#!/usr/bin/env node

/* Real-Chromium assertions and visual evidence for the shared reader reset. */

import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createHash } from 'node:crypto';
import { createServer } from 'node:http';
import { mkdtemp, mkdir, readFile, stat, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { extname, join, resolve, sep } from 'node:path';
import process from 'node:process';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(process.env.TRIPTYCH_REVIEW_ROOT || resolve(import.meta.dirname, '../..'));
const PREVIEW = '/build/public-alpha/preview/liturgy/';
const DATA = '/build/public-alpha/preview/browse';
const captureAt = process.argv.indexOf('--capture-dir');
const captureDir = captureAt >= 0 ? resolve(process.argv[captureAt + 1]) : null;
const ritualFlowAt = process.argv.indexOf('--ritual-flow-dir');
const ritualFlowDir = ritualFlowAt >= 0 ? resolve(process.argv[ritualFlowAt + 1]) : null;
const chromeBinary = process.env.TRIPTYCH_CHROME || '/usr/bin/google-chrome-stable';
const failures = [];
const assertions = [];
const consoleProblems = [];
const failedRequests = [];
const httpProblems = [];
const requests = [];

async function sha256(path) {
  return createHash('sha256').update(await readFile(path)).digest('hex');
}

const STATES = Object.freeze({
  romanRead: '#date=2026-08-02&missal=roman-1962&bible=douay-rheims&orations=la&mass=pentecost-10&ordinary=0',
  romanWhy: '#date=2026-08-02&missal=roman-1962&bible=douay-rheims&orations=la&mass=pentecost-10&ordinary=0&why=1',
  romanWhyCompleteSlots: '#date=2026-01-15&missal=roman-1962&bible=douay-rheims&orations=la&ordinary=0&why=1',
  romanMissal: '#date=2026-08-02&missal=roman-1962&bible=douay-rheims&orations=la&mass=pentecost-10&ordinary=1&ordinary-lang=en&rubrics=1&why=0',
  postRead: '#date=2026-11-29&missal=postconciliar&bible=douay-rheims&orations=la&mass=advent-1&ordinary=0&ordinary-lang=en&eucharistic-prayer=ep-ii',
  postMissal: '#date=2026-11-29&missal=postconciliar&bible=douay-rheims&orations=la&mass=advent-1&ordinary=1&ordinary-lang=en&rubrics=1&eucharistic-prayer=ep-ii',
  postWhy: '#date=2026-11-29&missal=postconciliar&bible=douay-rheims&orations=la&mass=advent-1&ordinary=1&ordinary-lang=en&rubrics=1&why=1&eucharistic-prayer=ep-ii',
  // Claret's own Collect remains rights-withheld; the Common supplies the
  // Secret and Postcommunion. Vianney's former gap was restored in Phase 5.
  partial: '#date=2026-10-23&missal=roman-1962&bible=douay-rheims&orations=la&mass=s-antonii-mariae-claret-episcopi-confessoris&ordinary=1&ordinary-lang=en&rubrics=1',
  territorialEpiphany: '#date=2026-01-04&missal=postconciliar&bible=douay-rheims&orations=la&ordinary=0&why=0',
  territorialEpiphanyWhy: '#date=2026-01-04&missal=postconciliar&bible=douay-rheims&orations=la&ordinary=0&why=1',
  propers: '#missal=roman-1962&type=seasonal&mass=advent-1&bible=douay-rheims&orations=la',
  propersCycleChoice: '#missal=postconciliar&type=seasonal&mass=advent-1&bible=douay-rheims&orations=la',
  dayStudy: '#date=2026-11-22&missal=roman-1962&bible=douay-rheims&orations=la&mode=study&ordinary=0',
  dayCompare: '#date=2026-11-22&missal=roman-1962&bible=douay-rheims&orations=la&mode=compare&compare=recension&peer-missal=postconciliar&territory=universal&ordinary=0',
  browse: '#missal=roman-1962&bible=douay-rheims&orations=la'
});

function mime(path) {
  return ({
    '.css': 'text/css; charset=utf-8', '.html': 'text/html; charset=utf-8',
    '.js': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8',
    '.png': 'image/png', '.svg': 'image/svg+xml', '.pdf': 'application/pdf'
  })[extname(path)] || 'application/octet-stream';
}

async function listen(server) {
  await new Promise((accept, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', accept);
  });
  return server.address().port;
}

function staticServer() {
  return createServer(async (request, response) => {
    try {
      const url = new URL(request.url, 'http://127.0.0.1');
      const relative = decodeURIComponent(url.pathname).replace(/^\/+/, '');
      if (relative === 'favicon.ico') {
        response.writeHead(204, { 'cache-control': 'no-store' });
        response.end();
        return;
      }
      const file = resolve(ROOT, relative || 'README.md');
      if (file !== ROOT && !file.startsWith(ROOT + sep)) throw new Error('outside root');
      const body = await readFile(file);
      response.writeHead(200, {
        'content-type': mime(file), 'cache-control': 'no-store',
        'x-robots-tag': 'noindex, nofollow'
      });
      response.end(body);
    } catch (_error) {
      response.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' });
      response.end('not found');
    }
  });
}

async function freePort() {
  const server = createServer();
  const port = await listen(server);
  await new Promise((accept) => server.close(accept));
  return port;
}

async function waitForJson(url, attempts = 120) {
  for (let attempt = 0; attempt < attempts; attempt += 1) {
    try {
      const response = await fetch(url);
      if (response.ok) return response.json();
    } catch (_error) { /* Chromium is still starting. */ }
    await new Promise((accept) => setTimeout(accept, 50));
  }
  throw new Error('Chromium debugging endpoint did not become ready: ' + url);
}

class CDP {
  constructor(url) {
    this.socket = new WebSocket(url);
    this.next = 0;
    this.pending = new Map();
    this.events = new Map();
  }
  async ready() {
    await new Promise((accept, reject) => {
      this.socket.addEventListener('open', accept, { once: true });
      this.socket.addEventListener('error', reject, { once: true });
    });
    this.socket.addEventListener('message', (event) => {
      const message = JSON.parse(event.data);
      if (message.id) {
        const pending = this.pending.get(message.id);
        if (!pending) return;
        this.pending.delete(message.id);
        clearTimeout(pending.timer);
        if (message.error) pending.reject(new Error(message.error.message));
        else pending.accept(message.result);
        return;
      }
      (this.events.get(message.method) || []).forEach((listener) => listener(message.params || {}));
    });
  }
  on(name, listener) {
    if (!this.events.has(name)) this.events.set(name, []);
    this.events.get(name).push(listener);
  }
  send(method, params = {}) {
    const id = ++this.next;
    return new Promise((accept, reject) => {
      const timer = setTimeout(() => {
        this.pending.delete(id);
        reject(new Error('CDP command timed out: ' + method));
      }, 20000);
      this.pending.set(id, { accept, reject, timer });
      this.socket.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { this.socket.close(); }
}

async function evaluate(cdp, expression, awaitPromise = true) {
  const result = await cdp.send('Runtime.evaluate', {
    expression, awaitPromise, returnByValue: true, userGesture: true
  });
  if (result.exceptionDetails) {
    throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
  }
  return result.result.value;
}

async function waitFor(cdp, expression, label, attempts = 180) {
  for (let attempt = 0; attempt < attempts; attempt += 1) {
    if (await evaluate(cdp, `Boolean(${expression})`)) return;
    await new Promise((accept) => setTimeout(accept, 50));
  }
  throw new Error('Timed out waiting for ' + label);
}

async function stableFrames(cdp, selector = null) {
  return evaluate(cdp, `(async () => {
    const selector = ${JSON.stringify(selector)};
    let prior = null;
    let stable = 0;
    let frames = 0;
    while (frames < 180) {
      await new Promise(resolve => requestAnimationFrame(resolve));
      frames += 1;
      const node = selector ? document.querySelector(selector) : null;
      const rect = node ? node.getBoundingClientRect() : null;
      const sample = { scrollY, top: rect && rect.top, bottom: rect && rect.bottom };
      if (prior && Math.abs(sample.scrollY - prior.scrollY) <= 0.5 &&
          (!rect || (Math.abs(sample.top - prior.top) <= 0.5 && Math.abs(sample.bottom - prior.bottom) <= 0.5))) {
        stable += 1;
      } else stable = 0;
      prior = sample;
      if (stable >= 5) return { settled: true, stableFrames: stable, frames, sample };
    }
    throw new Error('visual settlement timed out: ' + JSON.stringify({ selector, prior, stable, frames }));
  })()`);
}

async function viewport(cdp, width, height) {
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width, height, deviceScaleFactor: 1, mobile: width <= 768,
    screenWidth: width, screenHeight: height
  });
}

function prototypeUrl(base, entrance, design, state) {
  const page = entrance === 'day' ? 'reader-visual-reset-day.html' : 'reader-visual-reset-propers.html';
  return `${base}${PREVIEW}${page}?design=${design}&data=${encodeURIComponent(DATA)}${state}`;
}

function productionUrl(base, entrance, state) {
  const page = entrance === 'day' ? 'day.html' : 'index.html';
  return `${base}${PREVIEW}${page}?data=${encodeURIComponent(DATA)}${state}`;
}

function retainedCandidateUrl(base, entrance, state) {
  const page = entrance === 'day' ? 'day-reader.html' : 'propers-reader.html';
  return `${base}${PREVIEW}${page}?data=${encodeURIComponent(DATA)}${state}`;
}

async function fresh(cdp, target, entrance, selector = null) {
  await cdp.send('Page.navigate', { url: 'about:blank' });
  await waitFor(cdp, `location.href === 'about:blank'`, 'blank document');
  await cdp.send('Page.navigate', { url: target });
  const ready = entrance === 'day' ? 'window.dayReaderReady === true' : 'window.propersReaderReady === true';
  try {
    await waitFor(cdp,
      `${ready} && window.readerVisualResetDebug`,
      `${entrance} visual-reset readiness`);
  } catch (error) {
    const state = await evaluate(cdp, `({
      href: location.href,
      ready: ${ready},
      visualReset: Boolean(window.readerVisualResetDebug),
      outcome: window.${entrance === 'day' ? 'dayReaderDebug' : 'propersReaderDebug'}?.outcome,
      errors: window.${entrance === 'day' ? 'dayReaderDebug' : 'propersReaderDebug'}?.error,
      renders: window.${entrance === 'day' ? 'dayReaderDebug' : 'propersReaderDebug'}?.renders,
      loads: window.${entrance === 'day' ? 'dayReaderDebug' : 'propersReaderDebug'}?.loads,
      title: document.title,
      reading: document.querySelector('#reader-document')?.textContent.slice(0, 160)
    })`);
    throw new Error(error.message + ': ' + JSON.stringify(state));
  }
  return stableFrames(cdp, selector);
}

async function productionFresh(cdp, target, entrance, selector = null) {
  await cdp.send('Page.navigate', { url: 'about:blank' });
  await waitFor(cdp, `location.href === 'about:blank'`, 'blank production document');
  await cdp.send('Page.navigate', { url: target });
  const ready = entrance === 'day' ? 'window.dayReaderReady === true' : 'window.propersReaderReady === true';
  await waitFor(cdp,
    `${ready} && document.querySelector('.reader-instrument')`,
    `${entrance} production Instrument readiness`);
  return stableFrames(cdp, selector);
}

async function click(cdp, selector) {
  await evaluate(cdp, `(() => {
    const node = document.querySelector(${JSON.stringify(selector)});
    if (!node) throw new Error('missing selector: ' + ${JSON.stringify(selector)});
    const mode = node.closest('[data-reader-surface="mode"]');
    if (mode && !mode.open && node.dataset.readerAction === 'details') {
      document.querySelector('[data-reader-action="mode"]').click();
    }
    node.click();
  })()`);
}

async function escape(cdp) {
  for (const type of ['keyDown', 'keyUp']) {
    await cdp.send('Input.dispatchKeyEvent', {
      type, key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27, nativeVirtualKeyCode: 27
    });
  }
  await waitFor(cdp, 'document.querySelectorAll("dialog[open]").length === 0', 'surface close');
}

async function shot(cdp, path) {
  const result = await cdp.send('Page.captureScreenshot', {
    format: 'png', captureBeyondViewport: false, fromSurface: true
  });
  await writeFile(path, Buffer.from(result.data, 'base64'));
}

async function check(name, callback) {
  try {
    await callback();
    assertions.push({ name, status: 'pass' });
  } catch (error) {
    failures.push({ name, message: error.stack || String(error) });
    assertions.push({ name, status: 'fail', detail: error.message });
  }
}

async function metrics(cdp) {
  return evaluate(cdp, `(() => {
    const root = document.querySelector('[data-visual-reset], .reader-instrument');
    const reading = document.querySelector('#reader-document');
    const identity = document.querySelector('.reader-identity');
    const actions = document.querySelector('.reader-actions');
    const coverage = document.querySelector('#coverage-notice');
    const locus = document.querySelector('[data-reader-locus]');
    const currentRow = document.querySelector('[data-reader-contents] [aria-current="location"]');
    const contentsScroller = document.querySelector('[data-reader-surface="contents"] [data-reader-contents]');
    const firstClaim = reading.querySelector('.proper .unit-claim');
    const text = reading.querySelector('.passage, .composed');
    const liturgical = reading.querySelector('.proper, .ordinary-element, .candidate-entry, .candidate-limitation');
    const division = reading.querySelector('.ordinary-division');
    const rect = node => node ? (() => { const r = node.getBoundingClientRect(); return {
      x: Math.round(r.x * 100) / 100, y: Math.round(r.y * 100) / 100,
      width: Math.round(r.width * 100) / 100, height: Math.round(r.height * 100) / 100,
      top: Math.round(r.top * 100) / 100, bottom: Math.round(r.bottom * 100) / 100
    }; })() : null;
    const width = text ? text.getBoundingClientRect().width : reading.getBoundingClientRect().width;
    const font = text ? parseFloat(getComputedStyle(text).fontSize) : 0;
    const approximateCharacters = font ? Math.round(width / (font * 0.49)) : 0;
    const interactive = [...document.querySelectorAll('button, a, input, select, summary')]
      .filter(node => !node.closest('[hidden]') && getComputedStyle(node).display !== 'none' &&
        node.getBoundingClientRect().width > 0 && node.getBoundingClientRect().height > 0)
      .map(node => ({ name: node.getAttribute('aria-label') || node.textContent.trim(), ...rect(node) }));
    const duplicateIds = [...document.querySelectorAll('[id]')].map(node => node.id)
      .filter((id, index, ids) => ids.indexOf(id) !== index);
    const actionStyle = actions ? getComputedStyle(actions) : null;
    const visible = node => {
      if (!node) return false;
      const box = node.getBoundingClientRect();
      return box.bottom > 0 && box.top < innerHeight && box.right > 0 && box.left < innerWidth;
    };
    const overlaps = (one, two) => one && two && Math.max(0,
      Math.min(one.right, two.right) - Math.max(one.left, two.left)) * Math.max(0,
      Math.min(one.bottom, two.bottom) - Math.max(one.top, two.top));
    const locusRect = locus && !locus.hidden ? locus.getBoundingClientRect() : null;
    const obscured = locusRect ? [...reading.querySelectorAll('.passage, .composed')]
      .map(node => overlaps(locusRect, node.getBoundingClientRect())).filter(area => area > 0) : [];
    // Block rectangles include paragraphs already passing behind the accepted
    // opaque masthead. Probe character rectangles and compare paint hit targets
    // with only the locus hidden to isolate any newly covered reading glyphs.
    const glyphObscuration = (() => {
      const result = { overlappingGlyphs: 0, newlyObscuredGlyphs: 0,
        alreadyBehindMasthead: 0 };
      if (!locusRect) return result;
      const masthead = document.querySelector('.reader-masthead');
      const samples = [];
      const range = document.createRange();
      for (const block of reading.querySelectorAll('.passage, .composed')) {
        if (!overlaps(locusRect, block.getBoundingClientRect())) continue;
        const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
        let node;
        while ((node = walker.nextNode())) {
          if (!node.nodeValue.trim()) continue;
          range.selectNodeContents(node);
          if (![...range.getClientRects()].some(rect => overlaps(locusRect, rect))) continue;
          for (let index = 0; index < node.length; index += 1) {
            if (!node.nodeValue[index].trim()) continue;
            range.setStart(node, index);
            range.setEnd(node, index + 1);
            for (const rect of range.getClientRects()) {
              if (!rect.width || !rect.height || !overlaps(locusRect, rect)) continue;
              const x = (Math.max(rect.left, locusRect.left) + Math.min(rect.right, locusRect.right)) / 2;
              const y = (Math.max(rect.top, locusRect.top) + Math.min(rect.bottom, locusRect.bottom)) / 2;
              samples.push({ block, x, y, before: document.elementFromPoint(x, y) });
            }
          }
        }
      }
      result.overlappingGlyphs = samples.length;
      const priorVisibility = locus.style.visibility;
      try {
        locus.style.visibility = 'hidden';
        for (const sample of samples) {
          const after = document.elementFromPoint(sample.x, sample.y);
          if (sample.block.contains(after) && !sample.block.contains(sample.before)) {
            result.newlyObscuredGlyphs += 1;
          } else if (masthead && masthead.contains(after)) {
            result.alreadyBehindMasthead += 1;
          }
        }
      } finally {
        locus.style.visibility = priorVisibility;
      }
      return result;
    })();
    const actionButtons = actions ? [...actions.querySelectorAll('button')].map(node => {
      const label = node.querySelector('.action-label');
      const labelStyle = label ? getComputedStyle(label) : null;
      const labelLineHeight = labelStyle ? parseFloat(labelStyle.lineHeight) : 0;
      return {
        name: node.getAttribute('aria-label') || node.textContent.trim(),
        label: label ? label.textContent.trim() : '',
        box: rect(node), labelBox: rect(label),
        labelLines: label && labelLineHeight ? Math.round(label.getBoundingClientRect().height / labelLineHeight) : 0,
        labelScrollWidth: label ? label.scrollWidth : 0,
        labelClientWidth: label ? label.clientWidth : 0,
        whiteSpace: labelStyle ? labelStyle.whiteSpace : null,
        overflowWrap: labelStyle ? labelStyle.overflowWrap : null
      };
    }) : [];
    const divisionStyle = division ? getComputedStyle(division) : null;
    const divisionLineHeight = divisionStyle ? parseFloat(divisionStyle.lineHeight) : 0;
    const divisionContentHeight = division ? division.getBoundingClientRect().height -
      parseFloat(divisionStyle.paddingTop) - parseFloat(divisionStyle.paddingBottom) -
      parseFloat(divisionStyle.borderTopWidth) - parseFloat(divisionStyle.borderBottomWidth) : 0;
    return {
      href: location.href, hash: location.hash, design: root.dataset.design,
      entrance: root.dataset.entrance, semanticProgress: root.dataset.semanticProgress,
      viewport: { width: innerWidth, height: innerHeight }, scrollY,
      document: { scrollWidth: document.documentElement.scrollWidth,
        clientWidth: document.documentElement.clientWidth,
        scrollHeight: document.documentElement.scrollHeight },
      reading: rect(reading), identity: rect(identity), actions: rect(actions),
      locus: { hidden: !locus || locus.hidden, text: locus ? locus.textContent.trim() : '',
        box: rect(locus && !locus.hidden ? locus : null), obscuredTextCount: obscured.length,
        obscuredTextArea: Math.round(obscured.reduce((sum, area) => sum + area, 0) * 100) / 100,
        glyphObscuration },
      currentLocation: currentRow ? currentRow.dataset.readerLocation : null,
      contentsCurrent: currentRow ? {
        id: currentRow.dataset.readerLocation, label: currentRow.textContent.trim(),
        ordinal: currentRow.dataset.ordinal, box: rect(currentRow),
        scroller: rect(contentsScroller), scrollTop: contentsScroller.scrollTop,
        scrollMax: Math.max(0, contentsScroller.scrollHeight - contentsScroller.clientHeight),
        visible: visible(currentRow),
        intersectsScroller: (() => {
          const row = currentRow.getBoundingClientRect();
          const scroller = contentsScroller.getBoundingClientRect();
          return row.bottom > scroller.top && row.top < scroller.bottom;
        })()
      } : null,
      firstLiturgical: rect(liturgical), firstText: rect(text),
      firstClaim: firstClaim ? { ...rect(firstClaim), text: firstClaim.textContent.trim() } : null,
      coverage: { hidden: coverage ? coverage.hidden : true, box: rect(coverage),
        text: coverage ? coverage.textContent.trim() : '' },
      absences: {
        directNotices: reading.querySelectorAll('.ordinary-element > .notice').length,
        inlineGroups: reading.querySelectorAll('.ordinary-absence-inline').length,
        inlineNotices: reading.querySelectorAll('.ordinary-absence-inline > .notice').length
      },
      firstDivision: { box: rect(division), text: division ? division.textContent.trim() : '',
        approximateLines: divisionLineHeight ? Math.max(1, Math.round(divisionContentHeight / divisionLineHeight)) : 0 },
      shell: actionStyle ? { background: actionStyle.backgroundColor, borderRadius: actionStyle.borderRadius,
        boxShadow: actionStyle.boxShadow, borderTopWidth: actionStyle.borderTopWidth,
        borderLeftWidth: actionStyle.borderLeftWidth } : null,
      actionButtons,
      firstTextSample: text ? text.textContent.trim().slice(0, 180) : '',
      text: { fontSize: font, width: Math.round(width * 100) / 100, approximateCharacters },
      visibleHierarchy: {
        principal: [...reading.querySelectorAll('.passage, .ordinary-element:not(.is-rubric) > .composed')].filter(visible).length,
        rubrics: [...reading.querySelectorAll('.ordinary-element.is-rubric > .composed')].filter(visible).length,
        references: [...reading.querySelectorAll('.citation-ref, .proper-ref, .ordinary-locus, .composed-note')].filter(visible).length
      },
      interactive, duplicateIds,
      dialogs: [...document.querySelectorAll('dialog[open]')].map(node => node.id),
      activeElement: { tag: document.activeElement.tagName, id: document.activeElement.id,
        label: document.activeElement.getAttribute('aria-label') || document.activeElement.textContent.trim() },
      robots: document.querySelector('meta[name=robots]')?.content || null,
      ready: root.dataset.entrance === 'day' ? dayReaderDebug : propersReaderDebug
    };
  })()`);
}

async function compareRailGeometry(cdp) {
  return evaluate(cdp, `(() => {
    const shell = document.querySelector('.reader-instrument');
    const reading = document.querySelector('#reader-document');
    const actions = document.querySelector('.reader-actions');
    const box = node => {
      const r = node.getBoundingClientRect();
      return { left: r.left, right: r.right, top: r.top, bottom: r.bottom,
        width: r.width, height: r.height };
    };
    const rail = box(actions);
    const overlap = r => Math.min(r.right, rail.right) > Math.max(r.left, rail.left) + 0.5 &&
      Math.min(r.bottom, rail.bottom) > Math.max(r.top, rail.top) + 0.5;
    const leftContent = [...reading.querySelectorAll(
      '.compare-intro, .compare-calendar-results, .compare-unit, ' +
      '.compare-pair > .compare-side:first-child, .compare-calendar-pair > :first-child'
    )].map(node => ({ className: node.className, ...box(node) }));
    const glyphCollisions = [];
    const walker = document.createTreeWalker(reading, NodeFilter.SHOW_TEXT);
    const range = document.createRange();
    let node;
    while ((node = walker.nextNode())) {
      if (!node.nodeValue.trim()) continue;
      range.selectNodeContents(node);
      if ([...range.getClientRects()].some(overlap)) {
        glyphCollisions.push(node.parentElement.className);
      }
    }
    return { wideRail: matchMedia('(min-width: 72rem)').matches,
      rem: parseFloat(getComputedStyle(document.documentElement).fontSize),
      viewport: { width: document.documentElement.clientWidth, height: innerHeight },
      shell: box(shell), reading: box(reading), rail, leftContent, glyphCollisions,
      paired: Boolean(reading.querySelector('.text-pair')),
      pairs: [...reading.querySelectorAll('.compare-pair, .compare-calendar-pair')].map(pair =>
        [...pair.children].map(box)),
      overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth };
  })()`);
}

async function runCompareRailAssertions(cdp, base) {
  const cases = [
    ['day', STATES.dayCompare],
    // Advent's date-free Sunday/feria condition is intentionally unresolved.
    ['propers', STATES.propers.replace('mass=advent-1', 'mass=trinity') +
      '&mode=compare&compare=oration-language&peer-orations=en']
  ];
  await check('production Compare body and rendered left content clear the unchanged wide action rail', async () => {
    for (const [width, height] of [[1280, 900], [1440, 900], [1024, 768]]) {
      await viewport(cdp, width, height);
      for (const [entrance, state] of cases) {
        await productionFresh(cdp, productionUrl(base, entrance, state), entrance);
        const value = await compareRailGeometry(cdp);
        assert.ok(value.leftContent.length > 2, `${entrance}: Compare content absent`);
        assert.ok(value.overflow <= 1, JSON.stringify({ entrance, width, ...value }));
        assert.ok(value.reading.right <= value.shell.right + 1);
        if (value.wideRail) {
          // Preserve the accepted rail and the full 70rem measure when it fits.
          const railLeft = Math.max(0.75 * value.rem, value.shell.width / 2 - 33 * value.rem);
          assert.ok(Math.abs(value.rail.left - railLeft) <= 1, JSON.stringify(value));
          assert.ok(Math.abs(value.rail.width - 4.25 * value.rem) <= 1);
          assert.ok(value.reading.left >= value.rail.right + value.rem * 0.5, JSON.stringify(value));
          value.leftContent.forEach(node => assert.ok(node.left >= value.rail.right + value.rem * 0.5,
            `${entrance} ${width}px ${node.className}: ${JSON.stringify(value)}`));
          assert.deepEqual(value.glyphCollisions, [], JSON.stringify(value));
          assert.ok(value.reading.width > 56 * value.rem, 'Compare lost its wider reading measure');
          if (width === 1440) assert.ok(value.reading.width >= 70 * value.rem - 1);
        } else {
          assert.ok(Math.abs(value.rail.width - value.viewport.width) <= 1,
            '1024px dock must span the layout viewport: ' + JSON.stringify(value));
          assert.ok(Math.abs(value.rail.bottom - value.viewport.height) <= 1,
            '1024px dock must remain at the viewport bottom: ' + JSON.stringify(value));
        }
      }
    }
  });

  await check('production paired Compare keeps its existing outer rail clear of content', async () => {
    await viewport(cdp, 1280, 900);
    for (const [entrance, state] of cases) {
      await productionFresh(cdp, productionUrl(base, entrance,
        state + '&scripture-companion=clementine-vulgate'), entrance);
      const value = await compareRailGeometry(cdp);
      assert.equal(value.paired, true);
      assert.ok(value.reading.left >= value.rail.right + value.rem * 0.5, JSON.stringify(value));
      assert.deepEqual(value.glyphCollisions, [], JSON.stringify(value));
      assert.ok(value.overflow <= 1);
    }
  });

  await check('production Compare retains 320px pairs, Contents focus and unobscured destinations', async () => {
    await viewport(cdp, 320, 852);
    for (const [entrance, state] of cases) {
      await productionFresh(cdp, productionUrl(base, entrance, state), entrance);
      const value = await compareRailGeometry(cdp);
      assert.equal(value.wideRail, false);
      assert.ok(value.overflow <= 1);
      assert.ok(value.pairs.length > 0);
      for (const pair of value.pairs) {
        assert.equal(pair.length, 2);
        assert.ok(Math.abs(pair[0].left - pair[1].left) <= 1, JSON.stringify(pair));
        assert.ok(pair[1].top >= pair[0].bottom - 1, JSON.stringify(pair));
      }
      await click(cdp, '[data-reader-action="contents"]');
      await waitFor(cdp, 'document.querySelector("#contents-surface").open', 'Compare Contents');
      const location = await evaluate(cdp,
        `document.querySelector('[data-reader-location^="compare/"]').dataset.readerLocation`);
      await click(cdp, `[data-reader-location=${JSON.stringify(location)}]`);
      await stableFrames(cdp, `[data-semantic-location=${JSON.stringify(location)}]`);
      const landing = await evaluate(cdp, `(() => {
        const target = [...document.querySelectorAll('[data-semantic-location]')]
          .find(node => node.dataset.semanticLocation === ${JSON.stringify(location)});
        const heading = target.querySelector(':scope > h2, :scope > h3') || target;
        const rect = heading.getBoundingClientRect();
        return { focus: document.activeElement.dataset.semanticLocation,
          top: rect.top, bottom: rect.bottom,
          masthead: document.querySelector('.reader-masthead').getBoundingClientRect().bottom,
          dock: document.querySelector('.reader-actions').getBoundingClientRect().top,
          open: document.querySelector('#contents-surface').open };
      })()`);
      assert.equal(landing.focus, location, JSON.stringify(landing));
      assert.equal(landing.open, false);
      assert.ok(landing.top >= landing.masthead - 1 && landing.bottom <= landing.dock + 1,
        JSON.stringify(landing));
    }
  });
}

async function runAssertions(cdp, base) {
  await runCompareRailAssertions(cdp, base);
  await viewport(cdp, 1440, 900);

  await check('three directions preserve one Roman Day semantic document', async () => {
    const projections = [];
    for (const design of ['folio', 'instrument', 'reader']) {
      const target = prototypeUrl(base, 'day', design, STATES.romanRead);
      await fresh(cdp, target, 'day');
      projections.push(await evaluate(cdp, `({
        design: readerVisualResetDebug.design,
        semantic: dayReaderDebug.semantic.events.map(row => row.id),
        title: document.querySelector('#celebration-title').textContent,
        properCount: document.querySelectorAll('#reader-document .proper').length,
        robots: document.querySelector('meta[name=robots]').content
      })`));
    }
    assert.deepEqual(projections[0].semantic, projections[1].semantic);
    assert.deepEqual(projections[0].semantic, projections[2].semantic);
    assert.equal(new Set(projections.map(row => row.title)).size, 1);
    assert.equal(new Set(projections.map(row => row.properCount)).size, 1);
    projections.forEach(row => assert.match(row.robots, /noindex/));
  });

  await check('directions are materially distinct compositions, not palette aliases', async () => {
    const layouts = [];
    for (const design of ['folio', 'instrument', 'reader']) {
      await fresh(cdp, prototypeUrl(base, 'day', design, STATES.romanMissal), 'day');
      layouts.push(await evaluate(cdp, `(() => {
        const root = document.querySelector('[data-visual-reset]');
        const title = document.querySelector('.celebration-title');
        const action = document.querySelector('.reader-actions');
        const element = document.querySelector('.ordinary-element');
        return { design: root.dataset.design, background: getComputedStyle(root).backgroundColor,
          titleFamily: getComputedStyle(title).fontFamily,
          action: getComputedStyle(action).gridTemplateColumns,
          element: getComputedStyle(element).display };
      })()`));
    }
    assert.equal(new Set(layouts.map(row => row.background)).size, 3);
    assert.notEqual(layouts[0].titleFamily, layouts[1].titleFamily);
    assert.notEqual(layouts[0].element, layouts[1].element);
    assert.notEqual(layouts[1].action, layouts[2].action);
  });

  await check('Day Read and Missal retain source-honest production outcomes and event identity', async () => {
    const cases = [
      [STATES.romanRead, 'read', 'ready', []],
      [STATES.romanMissal, 'missal', 'ready', []],
      [STATES.postRead, 'read', 'ready', []],
      [STATES.postMissal, 'missal', 'unresolved', ['ritus-initiales/gloria-in-excelsis']]
    ];
    for (const [state, mode, outcome, ordinaryUnresolved] of cases) {
      await fresh(cdp, prototypeUrl(base, 'day', 'instrument', state), 'day');
      const value = await evaluate(cdp, `({ mode: dayReaderDebug.mode,
        events: dayReaderDebug.semantic.events.length,
        properCount: document.querySelectorAll('#reader-document .proper').length,
        ordinaryCount: document.querySelectorAll('#reader-document .ordinary-element').length,
        outcome: dayReaderDebug.outcome,
        ordinaryUnresolved: dayReaderDebug.semantic.ordinaryUnresolved.map(row => row.element) })`);
      assert.equal(value.mode, mode);
      assert.equal(value.outcome, outcome);
      assert.deepEqual(value.ordinaryUnresolved, ordinaryUnresolved);
      assert.ok(value.events > 5);
      assert.ok(value.properCount > 0);
      if (mode === 'missal') assert.ok(value.ordinaryCount > 10);
      else assert.equal(value.ordinaryCount, 0);
    }
  });

  await check('Propers ready and Browse states share the visual foundation without defaults', async () => {
    await fresh(cdp, prototypeUrl(base, 'propers', 'reader', STATES.propers), 'propers');
    let value = await evaluate(cdp, `({ outcome: propersReaderDebug.outcome,
      properCount: document.querySelectorAll('#reader-document .proper').length,
      modes: [...document.querySelectorAll('[data-mode]')].map(node => node.dataset.mode) })`);
    assert.equal(value.outcome, 'ready');
    assert.ok(value.properCount > 5);
    assert.deepEqual(value.modes, ['read']);
    await fresh(cdp, prototypeUrl(base, 'propers', 'reader', STATES.browse), 'propers');
    value = await evaluate(cdp, `({ outcome: propersReaderDebug.outcome,
      selected: document.querySelector('#reader-formulary').value,
      dialog: document.querySelector('#browse-surface').open,
      results: document.querySelectorAll('.browse-result').length })`);
    assert.equal(value.outcome, 'browse');
    assert.equal(value.selected, '');
    assert.equal(value.dialog, true);
    assert.ok(value.results > 2);
  });

  await check('persistent shell stays one action away and restores focus at deep scroll', async () => {
    await fresh(cdp, prototypeUrl(base, 'day', 'folio', STATES.romanMissal), 'day');
    await evaluate(cdp, `document.querySelector('#reader-document .proper:last-of-type').scrollIntoView({block:'center'})`);
    await stableFrames(cdp, '#reader-document .proper:last-of-type');
    const before = await evaluate(cdp, 'scrollY');
    await click(cdp, '[data-reader-action="contents"]');
    await waitFor(cdp, 'document.querySelector("#contents-surface").open', 'Contents surface');
    assert.equal(await evaluate(cdp, 'document.activeElement.getAttribute("aria-label")'), 'Close Contents');
    await escape(cdp);
    const after = await evaluate(cdp, 'scrollY');
    assert.ok(Math.abs(after - before) <= 2, `${before} -> ${after}`);
    assert.equal(await evaluate(cdp, 'document.activeElement.dataset.readerAction'), 'contents');
  });

  await check('production ritual locus and Contents current map share stable semantic ownership', async () => {
    for (const [width, height, enlargement] of [[1440, 900, false], [393, 852, false], [393, 852, true]]) {
      await viewport(cdp, width, height);
      await productionFresh(cdp, productionUrl(base, 'day', STATES.romanMissal), 'day');
      if (enlargement) await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
      const sought = await evaluate(cdp, `(async () => {
        const nodes = [...document.querySelectorAll('[data-reader-locus-major]')];
        const canon = nodes.filter(node => /Canon/i.test(node.dataset.readerLocusMajor));
        const start = Math.min(...canon.map(node => node.getBoundingClientRect().top + scrollY));
        const end = Math.max(...canon.map(node => node.getBoundingClientRect().bottom + scrollY));
        for (let y = start + 120; y < end - 120; y += 80) {
          scrollTo({ top: y, behavior: 'instant' });
          await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
          const locus = document.querySelector('[data-reader-locus]');
          if (locus && !locus.hidden && /Canon/i.test(locus.textContent)) return { found: true, y };
        }
        const locus = document.querySelector('[data-reader-locus]');
        return { found: false, start, end, scrollY, locus: locus && {
          hidden: locus.hidden, text: locus.textContent.trim()
        }, near: nodes.filter(node => {
          const box = node.getBoundingClientRect(); return box.bottom > -100 && box.top < innerHeight + 100;
        }).slice(0, 12).map(node => ({ major: node.dataset.readerLocusMajor,
          unit: node.dataset.readerLocusUnit || '', top: node.getBoundingClientRect().top,
          height: node.getBoundingClientRect().height })) };
      })()`);
      assert.equal(sought.found, true, JSON.stringify(sought));
      await stableFrames(cdp);
      await waitFor(cdp,
        `/Canon/i.test(document.querySelector('[data-reader-locus]')?.textContent || '') && document.querySelector('[data-reader-locus]')?.hidden === false`,
        'Canon locus');
      const locus = await evaluate(cdp, `(() => {
        const node = document.querySelector('[data-reader-locus]');
        const box = node.getBoundingClientRect();
        return { text: node.textContent.trim(), width: box.width, scrollWidth: node.scrollWidth,
          current: document.querySelector('[data-reader-contents] [aria-current="location"]')?.dataset.readerLocation };
      })()`);
      assert.match(locus.text, /Canon/i);
      assert.equal(locus.current, 'ordinary-section/canon');
      assert.ok(locus.scrollWidth <= locus.width + 1, JSON.stringify(locus));
      await click(cdp, '[data-reader-action="contents"]');
      const map = await metrics(cdp);
      assert.equal(map.contentsCurrent.id, 'ordinary-section/canon');
      assert.equal(map.contentsCurrent.intersectsScroller, true);
      const rowCenter = (map.contentsCurrent.box.top + map.contentsCurrent.box.bottom) / 2;
      const surfaceCenter = (map.contentsCurrent.scroller.top + map.contentsCurrent.scroller.bottom) / 2;
      assert.ok(Math.abs(rowCenter - surfaceCenter) <= 70 ||
        map.contentsCurrent.scrollTop >= map.contentsCurrent.scrollMax - 1,
      JSON.stringify(map.contentsCurrent));
      assert.equal(map.activeElement.label, 'Close Contents');
      await escape(cdp);
      if (enlargement) await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
    }
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanRead), 'day');
    assert.equal(await evaluate(cdp, `document.querySelector('[data-reader-locus]').hidden`), true);
  });

  await check('mobile ritual locus adds no reading-glyph obstruction', async () => {
    for (const [entrance, state, width, semantic] of [
      ['day', 'romanMissal', 393, 'ordinary-element/canon/forma-corporis'],
      ['day', 'romanMissal', 320, 'ordinary-element/canon/forma-corporis'],
      ['propers', 'propers', 393, 'proper/roman-1962/advent-1/010']
    ]) {
      await viewport(cdp, width, 852);
      await productionFresh(cdp, productionUrl(base, entrance, STATES[state]), entrance);
      const shown = await evaluate(cdp, `(async () => {
        const target = [...document.querySelectorAll('[data-semantic-location]')]
          .find(node => node.dataset.semanticLocation === ${JSON.stringify(semantic)});
        if (!target) throw new Error('missing semantic target ${semantic}');
        target.scrollIntoView({ block: 'center', behavior: 'instant' });
        for (let attempt = 0; attempt < 12; attempt += 1) {
          await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
          if (!document.querySelector('[data-reader-locus]').hidden) return true;
          scrollBy({ top: 48, behavior: 'instant' });
        }
        return false;
      })()`);
      assert.equal(shown, true, `${entrance} ${width}: locus remained hidden`);
      const measured = await metrics(cdp);
      assert.equal(measured.locus.glyphObscuration.newlyObscuredGlyphs, 0,
        JSON.stringify({ entrance, width, locus: measured.locus }));
    }
  });

  await check('Read and Missal mode switching keeps semantic location and focus behavior', async () => {
    await fresh(cdp, prototypeUrl(base, 'day', 'reader', STATES.postRead), 'day');
    const selector = '[data-semantic-event-id="proper/postconciliar/advent-1/007"]';
    await evaluate(cdp, `document.querySelector(${JSON.stringify(selector)}).scrollIntoView({block:'center'})`);
    await stableFrames(cdp, selector);
    const generation = await evaluate(cdp, 'dayReaderDebug.committedRender.generation');
    await click(cdp, '[data-reader-action="mode"]');
    await click(cdp, '[data-mode="missal"]');
    await waitFor(cdp, `dayReaderDebug.ready && dayReaderDebug.mode === 'missal' &&
      dayReaderDebug.committedRender.generation > ${generation}`, 'Missal transition');
    await stableFrames(cdp, selector);
    const value = await evaluate(cdp, `(() => {
      const rect = document.querySelector(${JSON.stringify(selector)}).getBoundingClientRect();
      return { top: rect.top, bottom: rect.bottom, viewportHeight: innerHeight, mode: dayReaderDebug.mode,
        focus: document.activeElement.dataset.readerAction };
    })()`);
    assert.equal(value.mode, 'missal');
    assert.ok(value.bottom > 0 && value.top < value.viewportHeight);
    assert.equal(value.focus, 'mode');
  });

  await check('partial coverage stays explicit and subordinate to held text', async () => {
    await fresh(cdp, prototypeUrl(base, 'day', 'folio', STATES.partial), 'day');
    const value = await evaluate(cdp, `({ notice: document.querySelector('#coverage-notice').textContent,
      hidden: document.querySelector('#coverage-notice').hidden,
      text: document.querySelectorAll('#reader-document .composed, #reader-document .passage').length,
      noticeTop: document.querySelector('#coverage-notice').getBoundingClientRect().top,
      firstTextTop: document.querySelector('#reader-document .composed, #reader-document .passage').getBoundingClientRect().top })`);
    assert.equal(value.hidden, false);
    assert.match(value.notice, /partial|unavailable|not held|not yet transcribed/i);
    assert.ok(value.text > 3);
    assert.ok(value.noticeTop < value.firstTextTop);
  });

  await check('Instrument consolidates exact partial and postconciliar absences', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.partial), 'day');
    let value = await evaluate(cdp, `({
      coverage: document.querySelector('#coverage-notice').textContent.trim(),
      uncompiled: document.querySelectorAll('#reader-document > .uncompiled').length,
      held: document.querySelectorAll('#reader-document .composed, #reader-document .passage').length
    })`);
    assert.match(value.coverage, /unavailable/i);
    assert.equal(value.uncompiled, 0);
    assert.ok(value.held > 3);

    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.postMissal), 'day');
    value = await evaluate(cdp, `({
      direct: document.querySelectorAll('.ordinary-element > .notice').length,
      groups: document.querySelectorAll('.ordinary-absence-inline').length,
      notices: document.querySelectorAll('.ordinary-absence-inline > .notice').length,
      held: document.querySelectorAll('#reader-document .composed, #reader-document .passage').length
    })`);
    assert.equal(value.direct, 0);
    assert.ok(value.groups > 3);
    assert.ok(value.notices >= value.groups);
    assert.ok(value.held > 3);
  });

  await check('320px reflow has no horizontal overflow or undersized dock targets', async () => {
    await viewport(cdp, 320, 852);
    for (const design of ['folio', 'instrument', 'reader']) {
      await fresh(cdp, prototypeUrl(base, 'day', design, STATES.romanMissal), 'day');
      const value = await metrics(cdp);
      assert.ok(value.document.scrollWidth <= value.document.clientWidth + 1);
      value.interactive.filter(node => ['Date', 'Contents', 'ModeRead', 'Details'].some(label => node.name.replace(/\s/g, '').includes(label)))
        .forEach(node => assert.ok(node.height >= 44, `${node.name}: ${node.height}`));
      assert.deepEqual(value.duplicateIds, []);
    }
  });

  await check('Instrument intermediate widths use an opaque square edge dock with reserved end space', async () => {
    await viewport(cdp, 1024, 768);
    for (const state of [STATES.romanRead, STATES.romanMissal]) {
      await fresh(cdp, prototypeUrl(base, 'day', 'instrument', state), 'day');
      let value = await metrics(cdp);
      assert.ok(value.actions.x <= 1, `left edge: ${value.actions.x}`);
      assert.ok(Math.abs(value.actions.width - value.document.clientWidth) <= 1,
        `dock width: ${value.actions.width}`);
      assert.equal(value.shell.borderRadius, '0px');
      assert.equal(value.shell.boxShadow, 'none');
      assert.equal(value.shell.borderTopWidth, '2px');
      assert.equal(value.shell.background, 'rgb(250, 248, 242)');
      assert.ok(value.document.scrollWidth <= value.document.clientWidth + 1);
      assert.deepEqual(value.actionButtons.map(node => node.label), ['Date', 'Contents', 'Mode', 'Details']);
      value.actionButtons.forEach(node => {
        assert.ok(node.box.width >= 44, `${node.label} width: ${node.box.width}`);
        assert.ok(node.box.height >= 44, `${node.label} height: ${node.box.height}`);
        assert.ok(node.name.length > 0, `${node.label} accessible name`);
      });
      await evaluate(cdp, `scrollTo(0, document.documentElement.scrollHeight)`);
      await stableFrames(cdp);
      value = await evaluate(cdp, `(() => {
        const actions = document.querySelector('.reader-actions').getBoundingClientRect();
        const reading = document.querySelector('#reader-document');
        const last = reading.lastElementChild.getBoundingClientRect();
        return { dockTop: actions.top, lastBottom: last.bottom,
          overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth };
      })()`);
      assert.ok(value.lastBottom <= value.dockTop - 1,
        `last content ${value.lastBottom} beneath dock ${value.dockTop}`);
      assert.ok(value.overflow <= 1);
    }
  });

  await check('Instrument 200% text reflows to a labeled two-by-two dock without word breaks', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.romanMissal), 'day');
    await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
    await stableFrames(cdp);
    const value = await metrics(cdp);
    assert.ok(value.document.scrollWidth <= value.document.clientWidth + 1);
    assert.deepEqual(value.actionButtons.map(node => node.label), ['Date', 'Contents', 'Mode', 'Details']);
    assert.equal(new Set(value.actionButtons.map(node => node.box.x)).size, 2);
    assert.equal(new Set(value.actionButtons.map(node => node.box.y)).size, 2);
    value.actionButtons.forEach(node => {
      assert.equal(node.labelLines, 1, `${node.label} lines`);
      assert.ok(node.labelScrollWidth <= node.labelClientWidth + 1,
        `${node.label} clips: ${node.labelScrollWidth}/${node.labelClientWidth}`);
      assert.equal(node.whiteSpace, 'nowrap');
      assert.ok(node.box.width >= 44, `${node.label} width: ${node.box.width}`);
      assert.ok(node.box.height >= 44, `${node.label} height: ${node.box.height}`);
      assert.ok(node.name.length > 0, `${node.label} accessible name`);
    });
    await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
  });

  await check('200% text enlargement retains one readable plane and usable surfaces', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.postMissal), 'day');
    await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
    await stableFrames(cdp);
    await click(cdp, '[data-reader-action="details"]');
    await waitFor(cdp, 'document.querySelector("#details-surface").open', 'enlarged Details');
    const value = await evaluate(cdp, `({ page: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      surface: document.querySelector('#details-surface').scrollWidth - document.querySelector('#details-surface').clientWidth,
      close: document.querySelector('#details-surface [data-reader-close]').getBoundingClientRect().width })`);
    assert.ok(value.page <= 1);
    assert.ok(value.surface <= 1);
    assert.ok(value.close >= 44);
    await escape(cdp);
    await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
  });

  await check('200% Contents headings keep whole words on Day and Propers', async () => {
    const cases = [
      ['day', STATES.romanMissal],
      ['propers', STATES.propers]
    ];
    for (const width of [393, 320]) {
      for (const [entrance, state] of cases) {
        await viewport(cdp, width, 852);
        await productionFresh(cdp, productionUrl(base, entrance, state), entrance);
        await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
        await stableFrames(cdp);
        await click(cdp, '[data-reader-action="contents"]');
        await waitFor(cdp, 'document.querySelector("#contents-surface").open', 'enlarged Contents');
        const value = await evaluate(cdp, `(() => {
          const surface = document.querySelector('#contents-surface');
          const title = document.querySelector('#contents-surface-title');
          const close = surface.querySelector('[data-reader-close]');
          const titleBox = title.getBoundingClientRect();
          const closeBox = close.getBoundingClientRect();
          const style = getComputedStyle(title);
          return {
            pageOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            surfaceOverflow: surface.scrollWidth - surface.clientWidth,
            titleHeight: titleBox.height,
            titleLineHeight: parseFloat(style.lineHeight),
            titleRight: titleBox.right,
            closeLeft: closeBox.left,
            closeWidth: closeBox.width,
            overflowWrap: style.overflowWrap,
            wordBreak: style.wordBreak
          };
        })()`);
        assert.ok(value.pageOverflow <= 1, `${entrance} ${width}px page overflow: ${value.pageOverflow}`);
        assert.ok(value.surfaceOverflow <= 1, `${entrance} ${width}px surface overflow: ${value.surfaceOverflow}`);
        assert.ok(value.titleHeight <= value.titleLineHeight * 1.25,
          `${entrance} ${width}px Contents title wrapped: ${value.titleHeight}/${value.titleLineHeight}`);
        assert.ok(value.titleRight <= value.closeLeft,
          `${entrance} ${width}px Contents title overlaps close control`);
        assert.ok(value.closeWidth >= 44, `${entrance} ${width}px close width: ${value.closeWidth}`);
        assert.equal(value.overflowWrap, 'normal');
        assert.equal(value.wordBreak, 'normal');
        await escape(cdp);
        await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
      }
    }
  });

  await check('400% browser scale keeps the compact reader operable', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'day', 'reader', STATES.romanRead), 'day');
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 4 });
    await stableFrames(cdp);
    const value = await evaluate(cdp, `({
      overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      actions: [...document.querySelectorAll('.reader-actions button')].map(node => ({
        label: node.getAttribute('aria-label') || node.textContent.trim(),
        width: node.getBoundingClientRect().width, height: node.getBoundingClientRect().height
      }))
    })`);
    assert.ok(value.overflow <= 1);
    assert.equal(value.actions.length, 4);
    value.actions.forEach(node => assert.ok(node.width > 0 && node.height > 0, node.label));
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 });
  });

  await check('400% production Contents jump reveals its destination above the action dock', async () => {
    await viewport(cdp, 393, 852);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanMissal), 'day');
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 4 });
    try {
      await click(cdp, '[data-reader-action="contents"]');
      await waitFor(cdp, 'document.querySelector("#contents-surface").open', '400% Contents');
      await click(cdp, '[data-reader-location="ordinary-section/canon"]');
      await stableFrames(cdp, '[data-semantic-location="ordinary-section/canon"]');
      const destination = await evaluate(cdp, `(() => {
        const target = document.querySelector('[data-semantic-location="ordinary-section/canon"]');
        const heading = target.getBoundingClientRect();
        const dock = document.querySelector('.reader-actions').getBoundingClientRect();
        const masthead = document.querySelector('.reader-masthead').getBoundingClientRect();
        const top = Math.max(visualViewport.offsetTop, masthead.bottom);
        const bottom = Math.min(visualViewport.offsetTop + visualViewport.height, dock.top);
        return { headingTop: heading.top, headingBottom: heading.bottom,
          unobscuredTop: top, unobscuredBottom: bottom, scale: visualViewport.scale,
          focus: document.activeElement.dataset.semanticLocation || null };
      })()`);
      assert.equal(destination.scale, 4);
      assert.equal(destination.focus, 'ordinary-section/canon');
      assert.ok(destination.headingTop >= destination.unobscuredTop - 1 &&
        destination.headingBottom <= destination.unobscuredBottom + 1,
      JSON.stringify(destination));
    } finally {
      await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 });
    }
  });

  await check('400% Day Compare Contents jump reveals Calendar results in the visual viewport', async () => {
    await viewport(cdp, 393, 852);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.dayCompare), 'day');
    await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 4 });
    try {
      await click(cdp, '[data-reader-action="contents"]');
      await waitFor(cdp, 'document.querySelector("#contents-surface").open', 'Compare Contents');
      await click(cdp, '[data-reader-location="compare/calendar-result"]');
      // The shallow jump receives a debounced visual-viewport correction.
      await new Promise(resolve => setTimeout(resolve, 350));
      await stableFrames(cdp, '[data-semantic-location="compare/calendar-result"]');
      const destination = await evaluate(cdp, `(() => {
        const target = document.querySelector('[data-semantic-location="compare/calendar-result"]');
        const heading = (target.querySelector(':scope > h2, :scope > h3') || target).getBoundingClientRect();
        const dock = document.querySelector('.reader-actions').getBoundingClientRect();
        const masthead = document.querySelector('.reader-masthead').getBoundingClientRect();
        return { headingTop: heading.top, headingBottom: heading.bottom,
          unobscuredTop: Math.max(visualViewport.offsetTop, masthead.bottom),
          unobscuredBottom: Math.min(visualViewport.offsetTop + visualViewport.height, dock.top),
          scale: visualViewport.scale,
          focus: document.activeElement.dataset.semanticLocation || null,
          contentsOpen: document.querySelector('#contents-surface').open };
      })()`);
      assert.equal(destination.scale, 4);
      assert.equal(destination.focus, 'compare/calendar-result');
      assert.equal(destination.contentsOpen, false);
      assert.ok(destination.headingTop >= destination.unobscuredTop - 1 &&
        destination.headingBottom <= destination.unobscuredBottom + 1,
      JSON.stringify(destination));
    } finally {
      await cdp.send('Emulation.setPageScaleFactor', { pageScaleFactor: 1 });
    }
  });

  await check('Day Study Mode modal wraps its radio and secondary controls and restores Mode on Escape', async () => {
    await viewport(cdp, 393, 852);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.dayStudy), 'day');
    await evaluate(cdp, `document.querySelector('[data-reader-action="mode"]').focus()`);
    for (const type of ['keyDown', 'keyUp']) {
      await cdp.send('Input.dispatchKeyEvent', {
        type, key: ' ', code: 'Space', windowsVirtualKeyCode: 32, nativeVirtualKeyCode: 32
      });
    }
    await waitFor(cdp, 'document.querySelector("#mode-surface").open', 'Study Mode surface');
    const focused = () => evaluate(cdp, `(() => {
      const node = document.activeElement;
      return { close: node.matches('#mode-surface [data-reader-close]'),
        id: node.id, action: node.dataset.readerAction || null,
        settings: node.hasAttribute('data-reader-settings-open'),
        mode: node.dataset.mode || null, inside: document.querySelector('#mode-surface').contains(node),
        visible: node.matches(':focus-visible'), outline: getComputedStyle(node).outlineStyle };
    })()`);
    let value = await focused();
    assert.equal(value.close, true, JSON.stringify(value));
    for (const type of ['keyDown', 'keyUp']) {
      await cdp.send('Input.dispatchKeyEvent', {
        type, key: 'Tab', code: 'Tab', windowsVirtualKeyCode: 9, nativeVirtualKeyCode: 9
      });
    }
    value = await focused();
    assert.equal(value.mode, 'study', JSON.stringify(value));
    assert.equal(value.inside, true);
    assert.equal(value.visible, true);
    assert.equal(value.outline, 'solid');
    for (const [property, expected] of [['id', 'mode-share'], ['id', 'mode-print'], ['settings', true],
      ['action', 'details'], ['close', true]]) {
      for (const type of ['keyDown', 'keyUp']) {
        await cdp.send('Input.dispatchKeyEvent', {
          type, key: 'Tab', code: 'Tab', windowsVirtualKeyCode: 9, nativeVirtualKeyCode: 9
        });
      }
      value = await focused();
      assert.equal(value[property], expected, JSON.stringify(value));
      assert.equal(value.inside, true);
      assert.equal(value.visible, true);
      assert.equal(value.outline, 'solid');
    }
    for (const type of ['keyDown', 'keyUp']) {
      await cdp.send('Input.dispatchKeyEvent', {
        type, key: 'Tab', code: 'Tab', modifiers: 8,
        windowsVirtualKeyCode: 9, nativeVirtualKeyCode: 9
      });
    }
    value = await focused();
    assert.equal(value.action, 'details', JSON.stringify(value));
    assert.equal(value.inside, true);
    await escape(cdp);
    const restored = await evaluate(cdp, `({
      open: document.querySelector('#mode-surface').open,
      action: document.activeElement.dataset.readerAction || null,
      visible: document.activeElement.matches(':focus-visible'),
      outline: getComputedStyle(document.activeElement).outlineStyle
    })`);
    assert.equal(restored.open, false);
    assert.equal(restored.action, 'mode');
    assert.equal(restored.visible, true);
    assert.equal(restored.outline, 'solid');
  });

  await check('forced colors, reduced motion, and keyboard focus remain explicit', async () => {
    await cdp.send('Emulation.setEmulatedMedia', { media: 'screen', features: [
      { name: 'forced-colors', value: 'active' },
      { name: 'prefers-reduced-motion', value: 'reduce' }
    ] });
    try {
      await viewport(cdp, 393, 852);
      await productionFresh(cdp, productionUrl(base, 'propers', STATES.propers), 'propers');
      await click(cdp, '[data-reader-action="details"]');
      await waitFor(cdp, 'document.querySelector("#details-surface").open', 'forced-color Details');
      const value = await evaluate(cdp, `({ close: document.querySelector('#details-surface [data-reader-close]').getBoundingClientRect().width,
        reduced: matchMedia('(prefers-reduced-motion: reduce)').matches,
        forced: matchMedia('(forced-colors: active)').matches,
        focus: document.activeElement.getAttribute('aria-label') })`);
      assert.equal(value.reduced, true);
      assert.equal(value.forced, true);
      assert.ok(value.close >= 44);
      assert.equal(value.focus, 'Close Details');
      await escape(cdp);
      const restored = await evaluate(cdp, `(() => {
        const node = document.activeElement;
        const style = getComputedStyle(node);
        return { action: node.dataset.readerAction, visible: node.matches(':focus-visible'),
          outlineStyle: style.outlineStyle, outlineWidth: style.outlineWidth,
          outlineOffset: style.outlineOffset };
      })()`);
      assert.equal(restored.action, 'mode');
      assert.equal(restored.visible, true);
      assert.equal(restored.outlineStyle, 'solid');
      assert.equal(restored.outlineWidth, '2px');
      assert.equal(restored.outlineOffset, '-3px');
    } finally {
      await cdp.send('Emulation.setEmulatedMedia', { media: 'screen' });
    }
  });

  await check('production Instrument Read matches the accepted axis and portrait measure', async () => {
    await viewport(cdp, 768, 1024);
    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.romanRead), 'day');
    const oracle = await metrics(cdp);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanRead), 'day');
    const production = await metrics(cdp);
    assert.equal(production.ready.mode, 'read');
    assert.equal(production.ready.outcome, 'ready');
    assert.equal(production.text.width, 636);
    assert.equal(production.text.approximateCharacters, 75);
    assert.ok(Math.abs(production.reading.width - oracle.reading.width) <= 1);
    assert.ok(Math.abs(production.identity.x - oracle.identity.x) <= 1);
    // C2 added a truthful Bible-reconstruction claim to both DOMs. Production
    // makes that claim smaller and closer to the passage; the frozen oracle's
    // inherited body styling puts the same words 18px lower. Guard the source
    // claim, text, and unobscured first viewport instead of pinning that offset.
    assert.equal(production.firstClaim.text, oracle.firstClaim.text);
    assert.equal(production.firstTextSample, oracle.firstTextSample);
    assert.ok(production.firstClaim.bottom < production.firstText.top);
    assert.ok(production.firstText.top <= oracle.firstText.top + 1,
      JSON.stringify({ production: production.firstText, oracle: oracle.firstText }));
    assert.ok(production.firstText.bottom < production.actions.top,
      JSON.stringify({ text: production.firstText, dock: production.actions }));
    assert.ok(production.document.scrollWidth <= production.document.clientWidth + 1);
    assert.deepEqual(production.actionButtons.map(row => row.label), ['Date', 'Contents', 'Mode', 'Study']);
    // The governed browser uses the explicitly private public-alpha preview;
    // canonical source/public builds are separately required to be indexable.
    assert.match(production.robots, /noindex/);
  });

  await check('production Instrument shell is continuous at intermediate and extreme reflow states', async () => {
    await viewport(cdp, 1024, 768);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanMissal), 'day');
    let value = await metrics(cdp);
    assert.ok(value.actions.x <= 1);
    assert.ok(Math.abs(value.actions.width - value.document.clientWidth) <= 1);
    assert.equal(value.shell.borderRadius, '0px');
    assert.equal(value.shell.boxShadow, 'none');
    assert.equal(value.shell.background, 'rgb(250, 248, 242)');
    value.actionButtons.forEach(row => {
      assert.ok(row.box.width >= 44 && row.box.height >= 44, row.label);
      assert.ok(row.name.length > 0, row.label);
    });

    await viewport(cdp, 393, 852);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanMissal), 'day');
    await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
    await stableFrames(cdp);
    value = await metrics(cdp);
    assert.equal(new Set(value.actionButtons.map(row => row.box.x)).size, 2);
    assert.equal(new Set(value.actionButtons.map(row => row.box.y)).size, 2);
    value.actionButtons.forEach(row => {
      assert.equal(row.labelLines, 1, row.label);
      assert.ok(row.labelScrollWidth <= row.labelClientWidth + 1, row.label);
      assert.equal(row.whiteSpace, 'nowrap');
      assert.ok(row.box.width >= 44 && row.box.height >= 44, row.label);
    });
    assert.ok(value.document.scrollWidth <= value.document.clientWidth + 1);
    await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
  });

  await check('production Instrument preserves accepted Missal action and warning hierarchy', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.romanMissal), 'day');
    const oracle = await metrics(cdp);
    await productionFresh(cdp, productionUrl(base, 'day', STATES.romanMissal), 'day');
    let production = await metrics(cdp);
    assert.equal(production.ready.mode, 'missal');
    assert.ok(Math.abs(production.firstText.top - oracle.firstText.top) <= 4,
      JSON.stringify({ production: production.firstText, oracle: oracle.firstText }));
    assert.equal(production.absences.directNotices, 0);

    await productionFresh(cdp, productionUrl(base, 'day', STATES.partial), 'day');
    production = await metrics(cdp);
    assert.match(production.coverage.text, /unavailable/i);
    assert.equal(await evaluate(cdp, `document.querySelectorAll('#reader-document > .uncompiled').length`), 0);
    assert.ok(await evaluate(cdp, `document.querySelectorAll('#reader-document .composed, #reader-document .passage').length`) > 3);

    await productionFresh(cdp, productionUrl(base, 'day', STATES.postMissal), 'day');
    production = await metrics(cdp);
    assert.equal(production.absences.directNotices, 0);
    assert.ok(production.absences.inlineGroups > 3);
    assert.ok(production.absences.inlineNotices >= production.absences.inlineGroups);
  });

  await check('production Propers retains its distinct Browse entrance in the accepted Instrument system', async () => {
    await viewport(cdp, 393, 852);
    await fresh(cdp, prototypeUrl(base, 'propers', 'instrument', STATES.propers), 'propers');
    const oracle = await metrics(cdp);
    await productionFresh(cdp, productionUrl(base, 'propers', STATES.propers), 'propers');
    const production = await metrics(cdp);
    assert.equal(production.ready.outcome, 'ready');
    assert.deepEqual(production.ready.semantic.events.map(row => row.id),
      oracle.ready.semantic.events.map(row => row.id));
    assert.ok(Math.abs(production.reading.width - oracle.reading.width) <= 2,
      JSON.stringify({ production: production.reading, oracle: oracle.reading }));
    assert.deepEqual(production.actionButtons.map(row => row.label), ['Browse', 'Contents', 'Mode', 'Study']);
    await productionFresh(cdp, productionUrl(base, 'propers', STATES.browse), 'propers');
    assert.equal(await evaluate(cdp, `document.querySelector('#browse-surface').open`), true);
    assert.equal(await evaluate(cdp, `propersReaderDebug.outcome`), 'browse');
    assert.equal(await evaluate(cdp, `document.querySelectorAll('#reader-document .proper').length`), 0);
  });

  await check('production Day Why exposes source-owned reasoning without changing the reading plane', async () => {
    for (const [width, height] of [[1440, 900], [393, 852]]) {
      await viewport(cdp, width, height);
      await productionFresh(cdp, productionUrl(base, 'day', STATES.romanWhy), 'day');
      const value = await evaluate(cdp, `(() => {
        const apparatus = document.querySelector('.day-reasoning');
        return {
          outcome: dayReaderDebug.outcome,
          why: dayReaderDebug.state.apparatus.why,
          count: document.querySelectorAll('.day-reasoning').length,
          summary: apparatus && apparatus.querySelector('summary').textContent.trim(),
          loci: apparatus && apparatus.querySelectorAll('.reasoning-locus').length,
          text: apparatus && apparatus.textContent,
          properCount: document.querySelectorAll('#reader-document .proper').length,
          overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth
        };
      })()`);
      assert.equal(value.outcome, 'ready');
      assert.equal(value.why, true);
      assert.equal(value.count, 1);
      assert.equal(value.summary, 'Why this Mass');
      assert.ok(value.loci > 0);
      assert.match(value.text, /Tenth Sunday after Pentecost/);
      assert.ok(value.properCount > 0);
      assert.ok(value.overflow <= 1);
    }
  });

  await check('production Day renders every real Epiphany territorial branch without inference', async () => {
    for (const [width, height] of [[1440, 900], [393, 852]]) {
      await viewport(cdp, width, height);
      await productionFresh(cdp, productionUrl(base, 'day', STATES.territorialEpiphany), 'day');
      const value = await evaluate(cdp, `(() => {
        const branches = [...document.querySelectorAll('.territorial-branch')];
        const locations = [...document.querySelectorAll('[data-semantic-location]')]
          .map(node => node.dataset.semanticLocation);
        const ids = [...document.querySelectorAll('[id]')].map(node => node.id);
        return {
          outcome: dayReaderDebug.outcome,
          title: document.querySelector('#celebration-title').textContent.trim(),
          branches: branches.map(node => node.dataset.territorialBranch),
          headings: branches.map(node => node.querySelector('.territorial-branch-heading h2').textContent.trim()),
          properCounts: branches.map(node => node.querySelectorAll('.proper').length),
          unresolvedChoices: branches.map(node =>
            node.querySelectorAll('[data-unresolved-choice]').length),
          semanticBranches: dayReaderDebug.semantic.map(row => row.territory),
          uniqueLocations: new Set(locations).size === locations.length,
          uniqueIds: new Set(ids).size === ids.length,
          overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth
        };
      })()`);
      assert.equal(value.outcome, 'unresolved');
      assert.match(value.title, /Regional Observances$/);
      assert.deepEqual(value.branches, ['epiphany-january-6', 'epiphany-transferred-to-sunday']);
      assert.deepEqual(value.semanticBranches, value.branches);
      assert.equal(new Set(value.headings).size, 2);
      value.properCounts.forEach((count, index) =>
        assert.ok(count > 0 || value.unresolvedChoices[index] > 0));
      assert.ok(value.unresolvedChoices.some(count => count > 0));
      assert.equal(value.uniqueLocations, true);
      assert.equal(value.uniqueIds, true);
      assert.ok(value.overflow <= 1);
    }
  });

  await check('production Day and Propers Details expose counterpart and contextual navigation', async () => {
    for (const [entrance, state, counterpart] of [
      ['day', STATES.romanRead, 'Browse the Propers'],
      ['propers', STATES.propers, 'Open the Day reader']
    ]) {
      for (const [width, height] of [[1440, 900], [393, 852]]) {
        await viewport(cdp, width, height);
        await productionFresh(cdp, productionUrl(base, entrance, state), entrance);
        await click(cdp, '[data-reader-action="details"]');
        await waitFor(cdp, 'document.querySelector("#details-surface").open', `${entrance} Details`);
        const value = await evaluate(cdp, `(() => {
          const surface = document.querySelector('#details-surface');
          const links = [...surface.querySelectorAll('a')].map(node => node.textContent.trim());
          return {
            headings: [...surface.querySelectorAll('.details-section h3')].map(node => node.textContent.trim()),
            links,
            focus: document.activeElement.getAttribute('aria-label'),
            overflow: surface.scrollWidth - surface.clientWidth
          };
        })()`);
        assert.ok(value.headings.includes('Related reader'));
        assert.ok(value.headings.includes('Elsewhere in Triptych'));
        assert.ok(value.links.includes(counterpart));
        assert.ok(value.links.includes('Every Document'));
        assert.ok(value.links.includes('The Code, Canon by Canon'));
        assert.equal(value.focus, 'Close Details');
        assert.ok(value.overflow <= 1);
        await escape(cdp);
        // The dock holds Mode on a small screen; the toolbar holds it on a wide one.
        assert.deepEqual(await evaluate(cdp, `[document.activeElement.dataset.readerAction || null,
          document.activeElement.dataset.workspaceMode || null]`),
        width >= 1152 ? [null, state.includes('mode=') ? new URLSearchParams(state.slice(1)).get('mode') : 'read'] : ['mode', null]);
      }
    }
  });

  await check('production Propers emits stable public state and accepts legacy aliases only as input', async () => {
    await viewport(cdp, 393, 852);
    await productionFresh(cdp, productionUrl(base, 'propers', STATES.propersCycleChoice), 'propers');
    assert.ok(await evaluate(cdp, `document.querySelectorAll('.cycle-choice-controls button').length`) > 0);
    await click(cdp, '.cycle-choice-controls button');
    await waitFor(cdp, `propersReaderDebug.ready && new URLSearchParams(location.hash.slice(1)).has('cycle')`,
      'public Propers cycle state');
    let value = await evaluate(cdp, `({
      hash: location.hash,
      cycle: propersReaderDebug.state.cycle,
      publicKeys: propersReaderDebug.publicKeys,
      legacyInputAliases: propersReaderDebug.legacyInputAliases
    })`);
    assert.ok(value.cycle);
    assert.match(value.hash, /(?:^|&)cycle=/);
    assert.doesNotMatch(value.hash, /_candidate-/);
    assert.deepEqual(value.publicKeys,
      { cycle: 'cycle', alternative: 'alternative', translationWitness: 'translation-witness' });
    assert.deepEqual(value.legacyInputAliases,
      { cycle: '_candidate-cycle', alternative: '_candidate-alternative',
        translationWitness: '_candidate-translation-witness' });

    const legacy = STATES.propersCycleChoice + '&_candidate-cycle=' + encodeURIComponent(value.cycle);
    await productionFresh(cdp, retainedCandidateUrl(base, 'propers', legacy), 'propers');
    value = await evaluate(cdp, `({ cycle: propersReaderDebug.state.cycle,
      unknown: propersReaderDebug.legacy.unknown.map(row => row.key) })`);
    assert.ok(value.cycle);
    assert.equal(value.unknown.includes('_candidate-cycle'), false);
  });

  await check('retained reader pages preserve exact noindex and route-neutral rendered copy', async () => {
    await viewport(cdp, 1440, 900);
    for (const [entrance, state, titleSuffix] of [
      ['day', STATES.romanRead, ' — Day — Triptych'],
      ['propers', STATES.propers, ' — Propers — Triptych']
    ]) {
      await productionFresh(cdp, retainedCandidateUrl(base, entrance, state), entrance);
      const value = await evaluate(cdp, `({
        robots: document.querySelector('meta[name="robots"]').content,
        title: document.title,
        visible: document.body.innerText
      })`);
      assert.equal(value.robots, 'noindex, nofollow, noarchive, nosnippet, noimageindex');
      assert.ok(value.title.endsWith(titleSuffix), value.title);
      assert.doesNotMatch(value.visible, /internal (?:reader )?candidate|W3 candidate/i);
    }
  });

  await check('prototype resources remain local and network-clean', async () => {
    const external = requests.filter(url => !url.startsWith(base) && !url.startsWith('about:'));
    assert.deepEqual(external, []);
    assert.deepEqual(consoleProblems, []);
    assert.deepEqual(failedRequests.filter(row => !row.canceled), []);
    assert.deepEqual(httpProblems, []);
  });
}

async function captureOne(cdp, base, directory, row, options = {}) {
  const { file, entrance, design, state, width, height, action = null, deep = false,
    enlargement = false, media = null, keyboard = false, reasoning = false,
    surfaceEnd = false, scrollSelector = null, semanticLocation = null,
    semanticBlock = 'start', contentsMap = false, expectedCurrent = semanticLocation,
    requireExpectedCurrent = contentsMap, revealLocus = false,
    variant = 'prototype' } = row;
  const problemStart = {
    console: consoleProblems.length,
    failed: failedRequests.length,
    http: httpProblems.length
  };
  await viewport(cdp, width, height);
  if (media) await cdp.send('Emulation.setEmulatedMedia', { media: 'screen', features: media });
  const target = variant === 'production'
    ? options.canonicalArtifact
      ? `${base}/liturgy/${entrance === 'day' ? 'day.html' : 'index.html'}${STATES[state]}`
      : productionUrl(base, entrance, STATES[state])
    : prototypeUrl(base, entrance, design, STATES[state]);
  if (variant === 'production') await productionFresh(cdp, target, entrance);
  else await fresh(cdp, target, entrance);
  if (enlargement) {
    await evaluate(cdp, `document.documentElement.style.fontSize = '200%'`);
    await stableFrames(cdp);
  }
  if (deep) {
    const selector = entrance === 'day' ? '#reader-document .proper:last-of-type' : '#reader-document .proper:last-of-type';
    await evaluate(cdp, `document.querySelector(${JSON.stringify(selector)}).scrollIntoView({block:'center'})`);
    await stableFrames(cdp, selector);
  }
  if (semanticLocation) {
    const selector = `[data-semantic-location=${JSON.stringify(semanticLocation)}]`;
    const count = await evaluate(cdp,
      `document.querySelectorAll(${JSON.stringify(selector)}).length`);
    if (count !== 1) throw new Error(`semantic target count ${count}: ${semanticLocation}`);
    await evaluate(cdp, `document.querySelector(${JSON.stringify(selector)}).scrollIntoView({
      block: ${JSON.stringify(semanticBlock)}, behavior: 'instant'
    })`);
    await stableFrames(cdp, selector);
    if (requireExpectedCurrent && expectedCurrent) await waitFor(cdp,
      `document.querySelector('[data-reader-contents] [aria-current="location"]')?.dataset.readerLocation === ${JSON.stringify(expectedCurrent)}`,
      `current semantic location ${expectedCurrent}`);
    if (revealLocus) {
      await evaluate(cdp, `(async () => {
        const locus = document.querySelector('[data-reader-locus]');
        for (let delta = 72; delta <= Math.min(480, innerHeight * 0.62); delta += 48) {
          scrollBy({ top: 48, behavior: 'instant' });
          await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
          if (locus && !locus.hidden) return;
        }
        document.querySelector(${JSON.stringify(selector)}).scrollIntoView({
          block: 'center', behavior: 'instant'
        });
        await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      })()`);
      await stableFrames(cdp);
    }
  }
  if (options.observe) await options.observe('positioned', await metrics(cdp));
  const openedAction = contentsMap ? 'contents' : action;
  if (openedAction) {
    await click(cdp, `[data-reader-action="${openedAction}"]`);
    await waitFor(cdp, `document.querySelector('[data-reader-surface="${openedAction}"]').open`, `${openedAction} surface`);
    await stableFrames(cdp);
  }
  if (reasoning) {
    await evaluate(cdp, `(() => {
      const rows = [...document.querySelectorAll('.day-reasoning')];
      if (!rows.length) throw new Error('missing Day reasoning apparatus');
      rows.forEach(node => { node.open = true; });
      (rows[0].querySelector('summary') || rows[0]).scrollIntoView({
        block: 'start', behavior: 'auto'
      });
    })()`);
    await stableFrames(cdp, '.day-reasoning summary');
  }
  if (surfaceEnd && openedAction) {
    await evaluate(cdp, `(() => {
      const surface = document.querySelector('[data-reader-surface="${openedAction}"]');
      const scroller = surface && (surface.querySelector('.surface-body') || surface);
      if (!scroller) throw new Error('missing ${openedAction} surface scroller');
      scroller.scrollTop = scroller.scrollHeight;
    })()`);
    await stableFrames(cdp, `[data-reader-surface="${openedAction}"]`);
  }
  if (scrollSelector) {
    await evaluate(cdp, `document.querySelector(${JSON.stringify(scrollSelector)}).scrollIntoView({
      block: 'start', behavior: 'auto'
    })`);
    await stableFrames(cdp, scrollSelector);
  }
  if (keyboard) {
    if (!action) {
      await click(cdp, '[data-reader-action="contents"]');
      await waitFor(cdp, 'document.querySelector("#contents-surface").open', 'keyboard Contents');
    }
    await cdp.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Tab', code: 'Tab', windowsVirtualKeyCode: 9 });
    await cdp.send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Tab', code: 'Tab', windowsVirtualKeyCode: 9 });
  }
  await stableFrames(cdp);
  await shot(cdp, join(directory, file));
  const measured = await metrics(cdp);
  if (options.observe) await options.observe('captured', measured);
  if (openedAction || keyboard) {
    await escape(cdp);
    if (options.observe) {
      await stableFrames(cdp);
      await options.observe('dismissed', await metrics(cdp));
    }
  }
  if (enlargement) await evaluate(cdp, `document.documentElement.style.fontSize = ''`);
  if (media) await cdp.send('Emulation.setEmulatedMedia', { media: 'screen' });
  return { ...row, variant, target, measured,
    consoleErrors: consoleProblems.slice(problemStart.console).length,
    failedRequests: failedRequests.slice(problemStart.failed).filter(one => !one.canceled).length,
    httpErrors: httpProblems.slice(problemStart.http).length };
}

export function ritualFlowRows() {
  const rows = [];
  const add = (file, entrance, state, width, height, extras = {}) => rows.push({
    file, entrance, design: 'instrument', state, width, height,
    variant: 'production', ...extras
  });
  const roman = {
    epistle: ['proper/roman-1962/pentecost-10/003', 'proper/roman-1962/pentecost-10/003'],
    gospel: ['proper/roman-1962/pentecost-10/006', 'proper/roman-1962/pentecost-10/006'],
    offertory: ['proper/roman-1962/pentecost-10/007', 'proper/roman-1962/pentecost-10/007'],
    // Pentecost X appoints the Trinity Preface; the old common Preface and
    // postcommunion Paschal rubric are no longer rendered for this state.
    preface: ['ordinary-element/praefatio/praefatio-de-ss-trinitate', 'ordinary-section/praefatio'],
    canon: ['ordinary-element/canon/forma-corporis', 'ordinary-section/canon'],
    communion: ['ordinary-element/communio/domine-non-sum-dignus', 'ordinary-section/communio'],
    postcommunion: ['proper/roman-1962/pentecost-10/010', 'proper/roman-1962/pentecost-10/010'],
    conditional: ['ordinary-element/conclusio/rubrica-in-missis-defunctorum', 'ordinary-section/conclusio']
  };
  for (const [width, height] of [[1440, 900], [393, 852]]) {
    add(`day-roman-missal-top-${width}x${height}.png`, 'day', 'romanMissal', width, height);
    for (const [name, [semanticLocation, expectedCurrent]] of Object.entries(roman)) {
      add(`day-roman-missal-${name}-${width}x${height}.png`, 'day', 'romanMissal', width, height,
        { semanticLocation, expectedCurrent, revealLocus: true });
    }
    add(`day-read-top-${width}x${height}.png`, 'day', 'romanRead', width, height);
    add(`day-read-deep-${width}x${height}.png`, 'day', 'romanRead', width, height,
      { semanticLocation: roman.postcommunion[0], expectedCurrent: roman.postcommunion[1], revealLocus: true });
    add(`day-post-missal-top-${width}x${height}.png`, 'day', 'postMissal', width, height);
    add(`day-post-missal-ordinary-${width}x${height}.png`, 'day', 'postMissal', width, height,
      { semanticLocation: 'ordinary-element/prex-eucharistica/prex-eucharistica-ii',
        expectedCurrent: 'ordinary-section/prex-eucharistica', revealLocus: true });
    add(`day-post-missal-deep-${width}x${height}.png`, 'day', 'postMissal', width, height,
      { semanticLocation: 'proper/postconciliar/advent-1/010',
        expectedCurrent: 'proper/postconciliar/advent-1/010', revealLocus: true });
    add(`propers-read-top-${width}x${height}.png`, 'propers', 'propers', width, height);
    add(`propers-read-deep-${width}x${height}.png`, 'propers', 'propers', width, height,
      { semanticLocation: 'proper/roman-1962/advent-1/010',
        expectedCurrent: 'proper/roman-1962/advent-1/010', revealLocus: true });
    add(`day-why-${width}x${height}.png`, 'day', 'romanWhy', width, height, { reasoning: true });
    add(`day-territorial-${width}x${height}.png`, 'day', 'territorialEpiphany', width, height,
      { scrollSelector: width === 393 ? 'section.territorial-branch:nth-of-type(2)' : null });
    add(`day-details-${width}x${height}.png`, 'day', 'romanMissal', width, height, { action: 'details' });
    add(`propers-details-${width}x${height}.png`, 'propers', 'propers', width, height, { action: 'details' });
  }

  add('day-read-top-768x1024.png', 'day', 'romanRead', 768, 1024);
  add('day-roman-missal-top-320x852.png', 'day', 'romanMissal', 320, 852);
  add('day-roman-missal-canon-320x852.png', 'day', 'romanMissal', 320, 852,
    { semanticLocation: roman.canon[0], expectedCurrent: roman.canon[1], revealLocus: true });
  add('day-roman-missal-deep-320x852.png', 'day', 'romanMissal', 320, 852,
    { semanticLocation: roman.postcommunion[0], expectedCurrent: roman.postcommunion[1], revealLocus: true });
  add('propers-browse-393x852.png', 'propers', 'browse', 393, 852);
  add('day-roman-partial-393x852.png', 'day', 'partial', 393, 852);
  add('day-post-partial-1440x900.png', 'day', 'postMissal', 1440, 900);
  add('day-post-partial-393x852.png', 'day', 'postMissal', 393, 852);
  add('day-text-200-percent-393x852.png', 'day', 'romanMissal', 393, 852, { enlargement: true });
  add('day-keyboard-focus-393x852.png', 'day', 'romanMissal', 393, 852, { keyboard: true });
  add('day-forced-colors-393x852.png', 'day', 'romanMissal', 393, 852,
    { media: [{ name: 'forced-colors', value: 'active' }] });
  add('day-reduced-motion-393x852.png', 'day', 'romanMissal', 393, 852,
    { media: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });

  const maps = [
    ['beginning', null, null, 1440, 900, false],
    ['gospel', roman.gospel[0], roman.gospel[1], 1440, 900, false],
    ['preface', roman.preface[0], roman.preface[1], 1440, 900, false],
    ['canon', roman.canon[0], roman.canon[1], 1440, 900, false],
    ['near-end', roman.postcommunion[0], roman.postcommunion[1], 1440, 900, false],
    ['gospel-mobile', roman.gospel[0], roman.gospel[1], 393, 852, false],
    ['canon-mobile', roman.canon[0], roman.canon[1], 393, 852, false],
    ['near-end-mobile', roman.postcommunion[0], roman.postcommunion[1], 393, 852, false],
    ['canon-200-percent', roman.canon[0], roman.canon[1], 393, 852, true]
  ];
  for (const [name, semanticLocation, expectedCurrent, width, height, enlargement] of maps) {
    add(`contents-${name}-${width}x${height}.png`, 'day', 'romanMissal', width, height,
      { semanticLocation, expectedCurrent, contentsMap: true, enlargement });
  }

  return rows;
}

async function captureRitualFlowMatrix(cdp, base, directory) {
  await mkdir(directory, { recursive: true });
  const evidence = [];
  for (const row of ritualFlowRows()) evidence.push(await captureOne(cdp, base, directory, row));
  await writeFile(join(directory, 'capture-metadata.json'), JSON.stringify(evidence, null, 2) + '\n');
  return evidence;
}

export { captureOne as captureRitualFlowCase, metrics as ritualFlowMetrics, STATES as ritualFlowStates };

async function captureMatrix(cdp, base, directory) {
  await mkdir(directory, { recursive: true });
  const rows = [];
  for (const design of ['folio', 'instrument', 'reader']) {
    const prefix = `visual-reset-${design}`;
    rows.push(
      { file: `${prefix}-day-roman-read-1440x900.png`, entrance: 'day', design, state: 'romanRead', width: 1440, height: 900 },
      { file: `${prefix}-day-roman-read-393x852.png`, entrance: 'day', design, state: 'romanRead', width: 393, height: 852 },
      { file: `${prefix}-day-roman-missal-1440x900.png`, entrance: 'day', design, state: 'romanMissal', width: 1440, height: 900 },
      { file: `${prefix}-day-roman-missal-393x852.png`, entrance: 'day', design, state: 'romanMissal', width: 393, height: 852 },
      { file: `${prefix}-propers-advent-1-1440x900.png`, entrance: 'propers', design, state: 'propers', width: 1440, height: 900 },
      { file: `${prefix}-propers-advent-1-393x852.png`, entrance: 'propers', design, state: 'propers', width: 393, height: 852 },
      { file: `${prefix}-day-missal-deep-1440x900.png`, entrance: 'day', design, state: 'romanMissal', width: 1440, height: 900, deep: true },
      { file: `${prefix}-propers-browse-1440x900.png`, entrance: 'propers', design, state: 'browse', width: 1440, height: 900 },
      { file: `${prefix}-day-contents-393x852.png`, entrance: 'day', design, state: 'romanMissal', width: 393, height: 852, action: 'contents' },
      { file: `${prefix}-day-partial-393x852.png`, entrance: 'day', design, state: 'partial', width: 393, height: 852 }
    );
  }

  const detailed = [
    ['instrument-day-read-1024x768.png', 'day', 'romanRead', 1024, 768, {}],
    ['instrument-day-missal-1024x768.png', 'day', 'romanMissal', 1024, 768, {}],
    ['instrument-day-read-768x1024.png', 'day', 'romanRead', 768, 1024, {}],
    ['instrument-day-missal-320x852.png', 'day', 'romanMissal', 320, 852, {}],
    ['instrument-day-missal-200-percent-393x852.png', 'day', 'romanMissal', 393, 852, { enlargement: true }],
    ['instrument-day-forced-colors-393x852.png', 'day', 'romanRead', 393, 852, { media: [{ name: 'forced-colors', value: 'active' }] }],
    ['instrument-day-reduced-motion-393x852.png', 'day', 'romanMissal', 393, 852, { media: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }],
    ['instrument-day-keyboard-focus-393x852.png', 'day', 'romanRead', 393, 852, { keyboard: true }],
    ['instrument-day-long-missal-deep-1440x900.png', 'day', 'romanMissal', 1440, 900, { deep: true }],
    ['instrument-day-postconciliar-read-1440x900.png', 'day', 'postRead', 1440, 900, {}],
    ['instrument-day-postconciliar-missal-1440x900.png', 'day', 'postMissal', 1440, 900, {}],
    ['instrument-day-postconciliar-missal-393x852.png', 'day', 'postMissal', 393, 852, {}],
    ['instrument-day-date-open-1024x768.png', 'day', 'romanRead', 1024, 768, { action: 'date' }],
    ['instrument-day-mode-open-393x852.png', 'day', 'romanRead', 393, 852, { action: 'mode' }],
    ['instrument-day-details-open-1440x900.png', 'day', 'postMissal', 1440, 900, { action: 'details' }],
    ['instrument-propers-browse-393x852.png', 'propers', 'browse', 393, 852, {}]
  ];
  detailed.forEach(([file, entrance, state, width, height, extras]) => rows.push({
    file, entrance, design: 'instrument', state, width, height, ...extras
  }));

  const parityCases = [
    ['01-day-read-1440x900.png', 'day', 'romanRead', 1440, 900, {}],
    ['02-day-read-1024x768.png', 'day', 'romanRead', 1024, 768, {}],
    ['03-day-read-768x1024.png', 'day', 'romanRead', 768, 1024, {}],
    ['04-day-read-393x852.png', 'day', 'romanRead', 393, 852, {}],
    ['05-day-missal-1440x900.png', 'day', 'romanMissal', 1440, 900, {}],
    ['06-day-missal-1024x768.png', 'day', 'romanMissal', 1024, 768, {}],
    ['07-day-missal-393x852.png', 'day', 'romanMissal', 393, 852, {}],
    ['08-day-missal-320x852.png', 'day', 'romanMissal', 320, 852, {}],
    ['09-day-missal-deep-1440x900.png', 'day', 'romanMissal', 1440, 900, { deep: true }],
    ['10-day-partial-393x852.png', 'day', 'partial', 393, 852, {}],
    ['11-day-post-missal-1440x900.png', 'day', 'postMissal', 1440, 900, {}],
    ['12-day-post-missal-393x852.png', 'day', 'postMissal', 393, 852, {}],
    ['13-propers-read-1440x900.png', 'propers', 'propers', 1440, 900, {}],
    ['14-propers-read-393x852.png', 'propers', 'propers', 393, 852, {}],
    ['15-propers-browse-393x852.png', 'propers', 'browse', 393, 852, {}],
    ['16-date-open-1024x768.png', 'day', 'romanRead', 1024, 768, { action: 'date' }],
    ['17-contents-open-393x852.png', 'day', 'romanMissal', 393, 852, { action: 'contents' }],
    ['18-mode-open-393x852.png', 'day', 'romanRead', 393, 852, { action: 'mode' }],
    ['19-details-open-1440x900.png', 'day', 'postMissal', 1440, 900, { action: 'details' }],
    ['20-text-200-percent-393x852.png', 'day', 'romanMissal', 393, 852, { enlargement: true }],
    ['21-forced-colors-393x852.png', 'day', 'romanRead', 393, 852, { media: [{ name: 'forced-colors', value: 'active' }] }],
    ['22-reduced-motion-393x852.png', 'day', 'romanMissal', 393, 852, { media: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }],
    ['23-keyboard-focus-393x852.png', 'day', 'romanRead', 393, 852, { keyboard: true }]
  ];

  const evidence = [];
  for (const row of rows) evidence.push(await captureOne(cdp, base, directory, row));

  const oracleDirectory = join(directory, 'parity', 'prototype');
  const productionDirectory = join(directory, 'parity', 'production');
  await mkdir(oracleDirectory, { recursive: true });
  await mkdir(productionDirectory, { recursive: true });
  // These are two presentations of this exact local tree, not a before/after
  // comparison. A mutable deployed route cannot serve as historical evidence;
  // an actual earlier state belongs in its immutable review package.
  for (const [file, entrance, state, width, height, extras] of parityCases) {
    evidence.push(await captureOne(cdp, base, oracleDirectory, {
      file, entrance, design: 'instrument', state, width, height, ...extras, variant: 'prototype'
    }));
    evidence.push(await captureOne(cdp, base, productionDirectory, {
      file, entrance, design: 'instrument', state, width, height, ...extras, variant: 'production'
    }));
  }

  const compatibilityDirectory = join(directory, 'compatibility');
  await mkdir(compatibilityDirectory, { recursive: true });
  const compatibilityCases = [
    ['01-day-why-1440x900.png', 'day', 'romanWhy', 1440, 900, { reasoning: true }],
    ['02-day-why-393x852.png', 'day', 'romanWhy', 393, 852, { reasoning: true }],
    ['03-day-territorial-epiphany-1440x900.png', 'day', 'territorialEpiphany', 1440, 900, {}],
    ['04-day-territorial-epiphany-393x852.png', 'day', 'territorialEpiphany', 393, 852, {}],
    ['05-day-details-1440x900.png', 'day', 'romanRead', 1440, 900, { action: 'details' }],
    ['06-day-details-393x852.png', 'day', 'romanRead', 393, 852, { action: 'details' }],
    ['07-propers-details-1440x900.png', 'propers', 'propers', 1440, 900, { action: 'details' }],
    ['08-propers-details-393x852.png', 'propers', 'propers', 393, 852, { action: 'details' }],
    ['09-day-details-links-393x852.png', 'day', 'romanRead', 393, 852,
      { action: 'details', surfaceEnd: true }],
    ['10-day-why-complete-slots-393x852.png', 'day', 'romanWhyCompleteSlots', 393, 852, { reasoning: true }],
    ['11-day-why-postconciliar-missal-1440x900.png', 'day', 'postWhy', 1440, 900, { reasoning: true }],
    ['12-day-territorial-why-1440x900.png', 'day', 'territorialEpiphanyWhy', 1440, 900,
      { reasoning: true }],
    ['13-day-territorial-second-branch-393x852.png', 'day', 'territorialEpiphany', 393, 852,
      { scrollSelector: 'section.territorial-branch:nth-of-type(2)' }]
  ];
  for (const [file, entrance, state, width, height, extras] of compatibilityCases) {
    evidence.push(await captureOne(cdp, base, compatibilityDirectory, {
      file, entrance, design: 'instrument', state, width, height, ...extras, variant: 'production'
    }));
  }

  await viewport(cdp, 1024, 768);
  await fresh(cdp, prototypeUrl(base, 'day', 'instrument', STATES.romanMissal), 'day');
  await cdp.send('Emulation.setEmulatedMedia', { media: 'print' });
  const pdf = await cdp.send('Page.printToPDF', {
    printBackground: true, preferCSSPageSize: true, paperWidth: 8.5, paperHeight: 11,
    marginTop: 0.4, marginBottom: 0.4, marginLeft: 0.45, marginRight: 0.45
  });
  await cdp.send('Emulation.setEmulatedMedia', { media: 'screen' });
  await writeFile(join(directory, 'visual-reset-instrument-print-smoke.pdf'), Buffer.from(pdf.data, 'base64'));
  await writeFile(join(directory, 'capture-metadata.json'), JSON.stringify(evidence, null, 2) + '\n');
  return evidence;
}

async function main() {
  const server = staticServer();
  const serverPort = await listen(server);
  const base = `http://127.0.0.1:${serverPort}`;
  const debugPort = await freePort();
  const profile = await mkdtemp(join(tmpdir(), 'triptych-visual-reset-chrome-'));
  const chrome = spawn(chromeBinary, [
    '--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu',
    `--remote-debugging-port=${debugPort}`, `--user-data-dir=${profile}`,
    '--no-first-run', '--no-default-browser-check', 'about:blank'
  ], { stdio: ['ignore', 'ignore', 'pipe'] });
  let chromeStderr = '';
  chrome.stderr.on('data', chunk => { chromeStderr += chunk.toString(); });
  let cdp;
  try {
    await waitForJson(`http://127.0.0.1:${debugPort}/json/version`);
    const response = await fetch(
      `http://127.0.0.1:${debugPort}/json/new?${encodeURIComponent('about:blank')}`,
      { method: 'PUT' }
    );
    const page = await response.json();
    cdp = new CDP(page.webSocketDebuggerUrl);
    await cdp.ready();
    await Promise.all([
      cdp.send('Page.enable'), cdp.send('Runtime.enable'), cdp.send('Network.enable'),
      cdp.send('Accessibility.enable'), cdp.send('Performance.enable')
    ]);
    cdp.on('Runtime.consoleAPICalled', ({ type, args }) => {
      if (['error', 'warning'].includes(type)) consoleProblems.push({
        type, text: args.map(arg => arg.value || arg.description || '').join(' ')
      });
    });
    cdp.on('Network.requestWillBeSent', ({ request }) => requests.push(request.url));
    cdp.on('Network.loadingFailed', event => failedRequests.push({
      error: event.errorText, canceled: Boolean(event.canceled), requestId: event.requestId
    }));
    cdp.on('Network.responseReceived', ({ response: held }) => {
      if (held.status >= 400) httpProblems.push({ status: held.status, url: held.url });
    });

    if (process.argv.includes('--compare-rail-only')) await runCompareRailAssertions(cdp, base);
    else await runAssertions(cdp, base);
    const captures = captureDir ? await captureMatrix(cdp, base, captureDir) : [];
    const ritualFlowCaptures = ritualFlowDir
      ? await captureRitualFlowMatrix(cdp, base, ritualFlowDir) : [];
    const ax = await cdp.send('Accessibility.getFullAXTree');
    const unnamed = ax.nodes.filter(node =>
      ['button', 'link', 'radio', 'textbox'].includes(node.role?.value) && !node.name?.value
    );
    const report = {
      generatedAt: new Date().toISOString(),
      chrome: (await waitForJson(`http://127.0.0.1:${debugPort}/json/version`)).Browser,
      assertions, failures, consoleProblems, failedRequests, httpProblems,
      resources: Array.from(new Set(requests)).map(url => new URL(url).pathname).sort(),
      accessibility: { nodeCount: ax.nodes.length, unnamedInteractiveNodes: unnamed.length },
      captures: captures.length + ritualFlowCaptures.length,
      captureProfiles: { visualReset: captures.length, ritualFlow: ritualFlowCaptures.length },
      sizes: {
        javascript: (await stat(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset.js'))).size,
        css: (await stat(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset.css'))).size,
        dayHtml: (await stat(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset-day.html'))).size,
        propersHtml: (await stat(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset-propers.html'))).size
      },
      assetHashes: {
        oracleCss: await sha256(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset.css')),
        oracleJavaScript: await sha256(join(ROOT, 'src/web/browser/liturgy/reader-visual-reset.js')),
        productionCss: await sha256(join(ROOT, 'src/web/browser/liturgy/reader-instrument.css')),
        canonicalDayHtml: await sha256(join(ROOT, 'src/web/browser/liturgy/day.html')),
        retainedDayHtml: await sha256(join(ROOT, 'src/web/browser/liturgy/day-reader.html')),
        productionDayJavaScript: await sha256(join(ROOT, 'src/web/browser/liturgy/day-reader.js')),
        canonicalPropersHtml: await sha256(join(ROOT, 'src/web/browser/liturgy/index.html')),
        retainedPropersHtml: await sha256(join(ROOT, 'src/web/browser/liturgy/propers-reader.html')),
        productionPropersJavaScript: await sha256(join(ROOT, 'src/web/browser/liturgy/propers-reader.js'))
      }
    };
    if (captureDir) await writeFile(join(captureDir, 'browser-results.json'), JSON.stringify(report, null, 2) + '\n');
    if (ritualFlowDir) await writeFile(join(ritualFlowDir, 'browser-results.json'), JSON.stringify(report, null, 2) + '\n');
    process.stdout.write(JSON.stringify(report, null, 2) + '\n');
    if (failures.length || consoleProblems.length || failedRequests.filter(one => !one.canceled).length ||
        httpProblems.length || unnamed.length) process.exitCode = 1;
  } catch (error) {
    process.stderr.write((error.stack || String(error)) + '\n' + chromeStderr.slice(-4000));
    process.exitCode = 1;
  } finally {
    if (cdp) cdp.close();
    chrome.kill('SIGTERM');
    await new Promise(accept => server.close(accept));
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) await main();
