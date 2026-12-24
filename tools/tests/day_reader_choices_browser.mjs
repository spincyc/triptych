#!/usr/bin/env node
import { browserDataRoot, repositoryPath } from './_product_data.cjs';

/* Focused real-browser contract for first-class Day and Proper-form choices. */

import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { access, mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { extname, join, resolve, sep } from 'node:path';
import process from 'node:process';
import { gunzipSync, gzipSync } from 'node:zlib';
import { refreshCoverage, readerTools, fixtureRequest, verifyRealWitnesses, allSoulsEnglishRoles } from './reader_coverage_fixture.mjs';

const ROOT = resolve(import.meta.dirname, '../..');
const ROUTE = '/src/web/browser/liturgy/day.html';
const DATA = '/build/public-alpha/preview/browse';
const chromeBinary = process.env.TRIPTYCH_CHROME || '/usr/bin/chromium';
const captureAt = process.argv.indexOf('--capture-dir');
const captureDir = captureAt >= 0 ? resolve(process.argv[captureAt + 1]) : null;

function mime(path) {
  return ({
    '.css': 'text/css; charset=utf-8', '.html': 'text/html; charset=utf-8',
    '.js': 'text/javascript; charset=utf-8', '.json': 'application/json'
  })[extname(path)] || 'application/octet-stream';
}

async function listen(server) {
  await new Promise((accept, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', accept);
  });
  return server.address().port;
}

async function exists(path) {
  try { await access(path); return true; } catch (_error) { return false; }
}

function withAuthoredForms(payload) {
  const structure = JSON.parse(payload);
  const mass = (structure.masses || []).find((row) => row.key === 'advent-1');
  if (!mass || mass.propers.length < 4) throw new Error('advent-1 fixture Mass is absent');
  const boundary = Math.floor(mass.propers.length / 2);
  const forms = [
    { id: 'night', name: 'At Night', ordinal: 1, propers: mass.propers.slice(0, boundary) },
    { id: 'day', name: 'During the Day', ordinal: 2, propers: mass.propers.slice(boundary) }
  ];
  forms.forEach((form) => form.propers.forEach((proper) => { proper.form_id = form.id; }));
  mass.forms = forms;
  return JSON.stringify(refreshCoverage(structure, ROOT));
}

function withMultipleOrdinaryGroups(payload) {
  const structure = JSON.parse(payload);
  const groups = [
    ['reader-fixture-option', 'Focused reader option'],
    ['reader-fixture-second-option', 'Second focused reader option']
  ].map(([id, name]) => ({
    group: id, name,
    what: 'Synthetic browser-only proof that independent Ordinary choices remain exclusive.',
    options: [
      { id: id + '-a', name: 'Fixture A', default: true },
      { id: id + '-b', name: 'Fixture B', default: false }
    ]
  }));
  structure.variants = [...(structure.variants || []), ...groups];
  const anchors = new Set((structure.slots || []).map((slot) => slot.anchor));
  groups.forEach((group) => {
    const candidates = [];
    (structure.sections || []).forEach((section) => {
      (section.elements || []).forEach((element) => {
        if (!anchors.has(element.key) && !element.variant &&
            !(element.alternatives || []).length && !(element.conditions || []).length) {
          candidates.push(element);
        }
      });
    });
    if (candidates.length < 2) {
      throw new Error('ordinary fixture needs two unconditional non-anchor elements');
    }
    const first = candidates[0];
    const second = candidates[1];
    first.key += '-' + group.group + '-a';
    first.alternatives = [{ group: group.group, option: group.group + '-a' }];
    second.key += '-' + group.group + '-b';
    second.name = (second.name || second.key) + ' — Fixture B';
    second.alternatives = [{ group: group.group, option: group.group + '-b' }];
  });
  return JSON.stringify(refreshCoverage(structure, ROOT));
}

function withMultipleOrdinaryIndexGroups(payload) {
  const index = JSON.parse(payload);
  const row = (index.calendars || []).find((entry) => entry.calendar === 'roman-1962');
  if (!row) throw new Error('Roman 1962 Ordinary index row is absent');
  row.variants = [...(row.variants || []),
    'reader-fixture-option', 'reader-fixture-second-option'];
  return JSON.stringify(index);
}

function withAuthorizedCalendarChoices(payload) {
  return payload + `
;(function (root) {
  const held = root.MassAssembly;
  const choices = {
    '2026-08-07': [
      ['saints-sixtus-ii-pope-companions-martyrs', 'Saints Sixtus II and Companions'],
      ['saint-cajetan-priest', 'Saint Cajetan'],
      ['ot-18-friday', 'Friday of the Eighteenth Week in Ordinary Time']
    ],
    '2027-06-05': [
      ['immaculate-heart-blessed-virgin-mary', 'The Immaculate Heart of Mary'],
      ['saint-boniface-bishop-martyr', 'Saint Boniface'],
      ['ot-9-saturday', 'Saturday of the Ninth Week in Ordinary Time']
    ]
  };
  root.MassAssembly = Object.freeze(Object.assign({}, held, {
    derive(input) {
      const result = held.derive(input);
      const rows = choices[result.date];
      if (!rows) return result;
      const branch = result.options[0];
      const locus = 'focused authorized-choice fixture';
      return Object.assign({}, result, {options: [Object.assign({}, branch, {
        winner: null, settled: true, unsettled: [],
        choice: {
          id: 'calendar-formulary', required: true, locus,
          what: 'the calendar source authorizes these coequal formularies',
          among: rows.map(([key, name]) => ({id: key, key, candidateId: key, name}))
        },
        readable: rows.map(([key, label]) => ({
          id: key, key, label, state: 'option', choice: 'calendar-formulary',
          locus, why: 'explicit choice required'
        }))
      })]});
    }
  }));
}(globalThis));
`;
}

function staticServer() {
  return createServer(async (request, response) => {
    try {
      const url = new URL(request.url, 'http://127.0.0.1');
      let relative = decodeURIComponent(url.pathname).replace(/^\/+/, '');
      if (relative === 'favicon.ico') {
        response.writeHead(204, { 'cache-control': 'no-store' });
        response.end();
        return;
      }
      const builtData = 'build/public-alpha/preview/browse/';
      if (relative.startsWith(builtData)) {
        const sourceRelative = 'src/web/data/' + relative.slice(builtData.length);
        if (await exists(repositoryPath(ROOT, sourceRelative))) relative = sourceRelative;
      }
      const file = resolve(ROOT, relative || 'README.md');
      if (file !== ROOT && !file.startsWith(ROOT + sep)) throw new Error('outside root');
      let body = await readFile(repositoryPath(ROOT, file));
      if (relative === 'src/web/browser/liturgy/assembly-model.js') {
        body = Buffer.from(withAuthorizedCalendarChoices(body.toString('utf8')));
      }
      // The synthetic Advent forms below belong to this complete test structure.
      if (relative === 'src/web/data/structure/propers/index.json') {
        const index = JSON.parse(body);
        delete index.missals.find(row => row.id === 'postconciliar').reader_index;
        body = Buffer.from(JSON.stringify(index));
      }
      if (relative === 'src/web/data/structure/propers/postconciliar.json' ||
          relative === 'src/web/data/structure/propers/postconciliar.json.gz') {
        const raw = body.length >= 2 && body[0] === 0x1f && body[1] === 0x8b ? gunzipSync(body) : body;
        const mutated = Buffer.from(withAuthoredForms(raw.toString('utf8')));
        body = relative.endsWith('.gz') ? gzipSync(mutated) : mutated;
      }
      if (relative === 'src/web/data/structure/ordinary/index.json') {
        body = Buffer.from(withMultipleOrdinaryIndexGroups(body.toString('utf8')));
      }
      if (relative === 'src/web/data/structure/ordinary/roman-1962.json') {
        body = Buffer.from(withMultipleOrdinaryGroups(body.toString('utf8')));
      }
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

async function waitForJson(url) {
  for (let attempt = 0; attempt < 160; attempt += 1) {
    try {
      const response = await fetch(url);
      if (response.ok) return await response.json();
    } catch (_error) { /* Chromium is starting. */ }
    await new Promise((accept) => setTimeout(accept, 50));
  }
  throw new Error('Chromium debugging endpoint did not start');
}

class CDP {
  constructor(url) {
    this.socket = new WebSocket(url);
    this.next = 0;
    this.pending = new Map();
  }
  async ready() {
    await new Promise((accept, reject) => {
      this.socket.addEventListener('open', accept, { once: true });
      this.socket.addEventListener('error', reject, { once: true });
    });
    this.socket.addEventListener('message', (event) => {
      const message = JSON.parse(event.data);
      if (!message.id || !this.pending.has(message.id)) return;
      const pending = this.pending.get(message.id);
      this.pending.delete(message.id);
      if (message.error) pending.reject(new Error(message.error.message));
      else pending.accept(message.result);
    });
  }
  send(method, params = {}) {
    const id = ++this.next;
    return new Promise((accept, reject) => {
      this.pending.set(id, { accept, reject });
      this.socket.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { this.socket.close(); }
}

async function evaluate(cdp, expression) {
  const result = await cdp.send('Runtime.evaluate', {
    expression, awaitPromise: true, returnByValue: true, userGesture: true
  });
  if (result.exceptionDetails) {
    throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
  }
  return result.result.value;
}

async function waitFor(cdp, expression, label) {
  for (let attempt = 0; attempt < 240; attempt += 1) {
    try {
      if (await evaluate(cdp, `Boolean(${expression})`)) return;
    } catch (_error) { /* a top-level navigation replaced the execution context */ }
    await new Promise((accept) => setTimeout(accept, 50));
  }
  throw new Error('Timed out waiting for ' + label);
}

function state(rows) {
  return '#' + new URLSearchParams({
    date: rows.date, missal: 'postconciliar', bible: 'douay-rheims',
    orations: 'la', mode: 'read', why: '0', rubrics: '1', ...rows
  }).toString();
}

async function navigate(cdp, base, hash) {
  const target = `${base}${ROUTE}?data=${DATA}${hash}`;
  await evaluate(cdp, `location.href = ${JSON.stringify(target)}; true`);
  await waitFor(cdp,
    `window.dayReaderReady === true && dayReaderDebug.committedRender && ` +
      `dayReaderDebug.committedRender.href === location.href`,
    'committed Day navigation');
}

async function snapshot(cdp) {
  return evaluate(cdp, `(() => ({
    path: location.pathname, hash: location.hash,
    outcome: dayReaderDebug.outcome,
    eventCount: (dayReaderDebug.semantic && dayReaderDebug.semantic.events || []).length,
    resolved: dayReaderDebug.semantic && dayReaderDebug.semantic.resolved,
    error: dayReaderDebug.error,
    choice: document.querySelector('[data-unresolved-choice]')?.dataset.unresolvedChoice || null,
    options: [...document.querySelectorAll('[data-choice-option]')].map((row) => row.dataset.choiceOption),
    contents: [...document.querySelectorAll('[data-reader-contents] button')]
      .map((row) => row.textContent.trim()),
    fallbackUnits: document.querySelectorAll('.proper, [data-semantic-event-id]').length,
    formularyControlHidden: document.querySelector('#reader-formulary-field').hidden,
    witnessChoices: [...document.querySelectorAll('[data-translation-witness-choice]')]
      .map((row) => row.dataset.translationWitnessChoice),
    witnessAnchors: [...document.querySelectorAll('[data-translation-witness-choice]')]
      .map((row) => row.dataset.witnessFirstEvent ||
        row.previousElementSibling?.dataset.semanticEventId ||
        row.closest('[data-semantic-event-id]')?.dataset.semanticEventId || null),
    witnessOptions: [...document.querySelectorAll('[data-translation-witness]')]
      .map((row) => row.value),
    witnessLimitations: [...document.querySelectorAll('[data-translation-witness-limitation]')]
      .map((row) => row.textContent.trim()),
    semanticLocations: [...document.querySelectorAll('[data-semantic-location]')]
      .map((row) => row.dataset.semanticLocation),
    stateLocation: dayReaderDebug.state?.semanticLocation || null,
    englishComposed: document.querySelectorAll('.composed[lang="en"]').length,
    absentInWitness: (dayReaderDebug.semantic?.events || []).filter(row =>
      row.selected?.reason === 'absent-in-witness').length,
    coverageNotice: document.querySelector('#coverage-notice')?.textContent || '',
    ordinaryLoads: Object.keys(dayReaderDebug.loads).filter((path) =>
      path.includes('structure/ordinary/') && !path.endsWith('/index.json')),
    ordinaryPresentations: dayReaderDebug.ordinaryPresentations,
    ordinaryOptionGroups: [...document.querySelectorAll('[data-option-group]')]
      .map((row) => row.dataset.optionGroup),
    ordinaryChecked: [...document.querySelectorAll('[data-option-group] input:checked')]
      .map((row) => row.closest('[data-option-group]').dataset.optionGroup + ':' + row.value),
    ordinaryUnresolved: (dayReaderDebug.semantic?.ordinaryUnresolved || [])
      .map((row) => row.element),
    metadata: document.querySelector('#celebration-meta').textContent,
    ordinaryOptionFieldHidden: document.querySelector('#reader-ordinary-option-field').hidden
  }))()`);
}

async function click(cdp, selector) {
  await evaluate(cdp, `(() => {
    const node = document.querySelector(${JSON.stringify(selector)});
    if (!node) throw new Error('missing selector');
    node.click(); return true;
  })()`);
}

async function testPrecedingPalmService(cdp, base) {
  const date = '2027-03-21';
  const service = 'blessing-of-palms';
  const control = 'a[data-preceding-service="blessing-of-palms"]';
  for (const mode of ['read', 'missal']) {
    await navigate(cdp, base, state({date, missal: 'roman-pre-1955', mode, ordinary: mode === 'missal' ? '1' : '0'}));
    const host = await evaluate(cdp, `(() => ({
      href: location.href, links: document.querySelectorAll('${control}').length,
      label: document.querySelector('${control}')?.textContent.trim(),
      candidates: [...document.querySelectorAll('#reader-formulary option, [data-choice-option], [data-day-appointment]')]
        .map(node => node.value || node.dataset.dayAppointment)
    }))()`);
    assert.equal(host.links, 1, mode);
    assert.equal(host.label, 'Open the preceding Blessing and Procession of Palms');
    assert.ok(!host.candidates.includes(service));
    await click(cdp, control);
    await waitFor(cdp, `window.propersReaderDebug?.ready && propersReaderDebug.outcome === 'ready' &&
      document.querySelector('#reader-document')?.getAttribute('aria-busy') === 'false'`, 'Palm service in Propers');
    const destination = await evaluate(cdp, `(() => ({
      href: location.href,
      readings: [...document.querySelectorAll('#reader-document [data-semantic-event-id]')].map(node => node.dataset.semanticEventId)
    }))()`);
    const url = new URL(destination.href);
    const fields = new URLSearchParams(url.hash.slice(1));
    assert.equal(url.searchParams.get('data'), DATA);
    assert.deepEqual([fields.get('missal'), fields.get('type'), fields.get('mass'), fields.get('mode')],
      ['roman-pre-1955', 'seasonal', service, mode], 'the reader keeps the mode');
    assert.deepEqual(destination.readings, Array.from({length: 27},
      (_, index) => 'proper/roman-pre-1955/blessing-of-palms/' + String(index + 1).padStart(3, '0')));
    await evaluate(cdp, 'history.back(); true');
    await waitFor(cdp, `location.href === ${JSON.stringify(host.href)} && window.dayReaderDebug?.ready &&
      document.querySelectorAll('${control}').length === 1`, 'return to Palm Sunday Mass');
  }
}

async function testEpiphanyVigilHistoricalLatin(cdp, base) {
  const roles = ['Collect', 'Secret', 'Postcommunion'].flatMap(role =>
    [role + ' (S. Telesphori)', role + ' (De S. Maria)']);
  for (const orations of ['la', 'en']) {
    await navigate(cdp, base, state({date: '2027-01-05', missal: 'roman-pre-1955', orations}));
    const shown = await evaluate(cdp, `(() => {
      const prayers = [...document.querySelectorAll('[data-historical-prayer]')];
      const consults = [...document.querySelectorAll('[data-historical-sources]')];
      return {roles: prayers.map(n => n.dataset.historicalPrayer), text: prayers.map(n => n.innerText),
        scans: prayers.map(n => n.closest('.proper').querySelector('.missal-rite-source').title),
        sources: consults.map(n => n.querySelector('a').hash)};
    })()`);
    assert.deepEqual(shown.roles, orations === 'la' ? roles : []);
    assert.equal(new Set(shown.sources).size, 6);
    assert.ok(shown.sources.every(hash => hash.includes('1922-tours-mame') && hash.includes('vigil-epiphany-')));
    if (orations === 'la') {
      assert.ok(shown.text.every(text => text.includes('Historical Latin · Tours, Mame (1922)')));
      assert.ok(shown.scans.every(title => title.includes('Bonn')));
      assert.ok(shown.text[1].endsWith('Qui tecum.'));
      assert.ok(shown.text[4].endsWith('Per Dóminum.'));
      assert.ok(shown.text[5].endsWith('Per eúmdem Dóminum.'));
    }
  }
}

async function testHistoricalDismissal(cdp, base) {
  const selector = '[data-semantic-event-id="ordinary-element/conclusio/dominus-vobiscum-ite-missa-est"]';
  const cases = [
    ['2027-01-04', 'octave-holy-innocents', 'Go, you are dismissed.', 'Ite missa est.'],
    ['2027-01-05', 'vigil-epiphany', 'Go, you are dismissed.', 'Ite missa est.'],
    ['2027-05-03', 'rogation-mass', 'Let us bless the Lord.', 'Benedicamus Domino.']
  ];
  for (const [date, mass, english, latin] of cases) {
    for (const [language, display] of [['en', 'selected'], ['la', 'selected'], ['en', 'latin-and-selected']]) {
      const fields = {missal: 'roman-pre-1955', mode: 'missal', mass, bible: 'douay-rheims',
        ordinary: '1', orations: 'en', 'ordinary-lang': language, 'text-display': display};
      for (const entrance of ['day', 'propers']) {
        if (entrance === 'day') {
          await navigate(cdp, base, state({...fields, date}));
        } else {
          const params = new URLSearchParams({...fields, type: 'seasonal'});
          await cdp.send('Page.navigate', {url: base + '/src/web/browser/liturgy/index.html?data=' + DATA + '#' + params});
          await waitFor(cdp, `window.propersReaderDebug?.ready && propersReaderDebug.semantic?.resolved.formulary === ${JSON.stringify(mass)} &&
            document.getElementById('reader-document')?.getAttribute('aria-busy') === 'false'`, 'standalone Mass');
        }
        const visible = await evaluate(cdp, `document.querySelector(${JSON.stringify(selector)}).innerText`);
        assert.doesNotMatch(visible, /\(or\)|\(vel\)/);
        assert.equal(visible.includes(english), language === 'en');
        assert.equal(visible.includes('Thanks be to God.'), language === 'en');
        const showsLatin = language === 'la' || display === 'latin-and-selected';
        assert.equal(visible.includes(latin), showsLatin);
        assert.equal(visible.includes('Deo gratias.'), showsLatin);
      }
    }
  }
}

async function testCalendarChoices(cdp, base) {
  const cases = [
    ['2026-08-07', [
      'saints-sixtus-ii-pope-companions-martyrs', 'saint-cajetan-priest', 'ot-18-friday'
    ]],
    ['2027-06-05', [
      'immaculate-heart-blessed-virgin-mary', 'saint-boniface-bishop-martyr',
      'ot-9-saturday'
    ]]
  ];
  for (const [date, options] of cases) {
    await navigate(cdp, base, state({ date }));
    const held = await snapshot(cdp);
    assert.equal(held.path, '/src/web/browser/liturgy/day.html');
    assert.equal(held.outcome, 'unresolved', JSON.stringify(held.error));
    assert.equal(held.eventCount, 0);
    assert.equal(held.choice, 'calendar-formulary');
    assert.deepEqual(held.options, options);
    assert.deepEqual(held.contents, ['Choose a formulary']);
    assert.equal(held.fallbackUnits, 0);
    assert.equal(held.formularyControlHidden, true);
  }

  await click(cdp, '[data-reader-action="contents"]');
  await click(cdp, '[data-reader-contents] button');
  assert.equal(await evaluate(cdp,
    `document.activeElement.dataset.unresolvedChoice`), 'calendar-formulary');
  await click(cdp, '[data-choice-option="ot-9-saturday"]');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'ready' && ` +
      `dayReaderDebug.semantic.resolved.formulary === 'ot-9-saturday'`,
    'explicit calendar formulary');
  const selected = await snapshot(cdp);
  assert.equal(new URLSearchParams(selected.hash.slice(1)).get('mass'), 'ot-9-saturday');
  assert.ok(selected.eventCount > 0);
  assert.match(await evaluate(cdp, 'document.activeElement.dataset.semanticEventId || ""'), /^proper\//);
  const beforeBack = await evaluate(cdp, 'dayReaderDebug.renders');
  await evaluate(cdp, 'history.back(); true');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.renders > ${beforeBack} && ` +
      `dayReaderDebug.outcome === 'unresolved'`, 'calendar choice history restoration');
  assert.equal((await snapshot(cdp)).eventCount, 0);

  await navigate(cdp, base, state({ date: '2027-01-03', mass: 'epiphany', form: 'vigil' }));
  const territorial = await evaluate(cdp, `({
    sides: dayReaderDebug.semantic.map(row => [row.territory, row.document?.resolved?.formulary,
      row.document?.resolved?.form || 'main']),
    failures: document.querySelectorAll('.candidate-failure').length
  })`);
  assert.deepEqual(territorial.sides, [
    ['epiphany-january-6', 'second-sunday-after-nativity', 'main'],
    ['epiphany-transferred-to-sunday', 'epiphany', 'vigil']
  ]);
  assert.equal(territorial.failures, 0);
  assert.equal(await evaluate(cdp, "document.querySelectorAll('#reader-document .day-reading-selector').length"), 0);
  const branchOption = '[data-territorial-branch="epiphany-transferred-to-sunday"]';
  await click(cdp, '.ws-formulary-chip');
  assert.match(await evaluate(cdp, `document.querySelector('#workspace-formulary-popover ${branchOption}[data-form="vigil"]').textContent`),
    /preceding evening/);
  await click(cdp, `#workspace-formulary-popover ${branchOption}[data-form="day"]`);
  await waitFor(cdp, `dayReaderReady && dayReaderDebug.semantic[1].document?.resolved?.form === 'day'`,
    'regional form switch');
  assert.equal(await evaluate(cdp, `document.activeElement.closest('[data-territorial-branch]')?.dataset.territorialBranch`),
    'epiphany-transferred-to-sunday');
  assert.equal(await evaluate(cdp, 'dayReaderDebug.semantic[0].document.resolved.formulary'),
    'second-sunday-after-nativity');
  // The Date dialog has no single-branch Mass fields in this state.
  await click(cdp, '[data-reader-action="date"]');
  const beforeApply = await evaluate(cdp, 'dayReaderDebug.renders');
  await click(cdp, '#date-form .surface-apply');
  await waitFor(cdp, `dayReaderReady && dayReaderDebug.renders > ${beforeApply}`, 'regional Date Apply');
  assert.equal(await evaluate(cdp, "new URLSearchParams(location.hash.slice(1)).get('mass')"), 'epiphany');
  assert.equal(await evaluate(cdp, "new URLSearchParams(location.hash.slice(1)).get('form')"), 'day');
  await click(cdp, '.ws-formulary-chip');
  await click(cdp, `#workspace-formulary-popover ${branchOption}[data-mass="most-holy-name-jesus"]`);
  await waitFor(cdp, `dayReaderReady && dayReaderDebug.semantic[1].document?.resolved?.formulary === 'most-holy-name-jesus'`,
    'open displaced formulary from its territorial result');
  await click(cdp, '.ws-formulary-chip');
  assert.match(await evaluate(cdp, `document.querySelector('#workspace-formulary-popover ${branchOption}[aria-current]').textContent`), /Displaced/);
  await click(cdp, '.ws-formulary-chip');
  assert.equal(await evaluate(cdp, "new URLSearchParams(location.hash.slice(1)).has('form')"), false);
  const displaced = await evaluate(cdp, `[...document.querySelectorAll('.territorial-branch-heading')]
    .map(node => [node.querySelector('h2').textContent, node.querySelector('.entry-meta')?.textContent])`);
  assert.deepEqual(displaced, [
    ['The Most Holy Name of Jesus', 'Displaced'], ['The Most Holy Name of Jesus', 'Displaced']
  ]);


  await navigate(cdp, base, state({ date: '2028-04-07', missal: 'roman-1962' }));
  const passionFriday = await snapshot(cdp);
  assert.equal(passionFriday.choice, 'seven-sorrows-where-devotions-are-held');
  assert.equal(passionFriday.eventCount, 0);
  assert.equal(passionFriday.fallbackUnits, 0);

  // Under CDWDS 2020 Responsa & NUALC 60, 2033-06-24 now settles cleanly to
  // Sacred Heart of Jesus while Nativity of St. John the Baptist anticipates to 2033-06-23.
  await navigate(cdp, base, state({ date: '2033-06-24' }));
  const sacredHeart = await snapshot(cdp);
  assert.equal(sacredHeart.choice, null);
  assert.equal(sacredHeart.resolved.formulary, 'most-sacred-heart-jesus');
  assert.ok(sacredHeart.eventCount > 0);
  const appointment = await evaluate(cdp, 'dayReaderDebug.semantic.calendarResult');
  assert.equal(appointment.settled, true);
  assert.equal(appointment.winner, 'most-sacred-heart-jesus');
  await navigate(cdp, base, state({ date: '2033-06-23' }));
  const anticipatedJohn = await snapshot(cdp);
  assert.equal(anticipatedJohn.choice, null);
  assert.equal(anticipatedJohn.resolved.formulary, 'nativity-saint-john-baptist');
  assert.equal(anticipatedJohn.resolved.form, 'day');
  assert.ok(anticipatedJohn.eventCount > 0);
}

async function testProperForms(cdp, base) {
  const baseState = state({ date: '2026-11-29', mass: 'advent-1' });
  await navigate(cdp, base, baseState);
  const held = await snapshot(cdp);
  assert.equal(held.outcome, 'unresolved');
  assert.equal(held.choice, 'proper-form:postconciliar/advent-1');
  assert.deepEqual(held.options, ['night', 'day']);
  assert.equal(held.options.includes('main'), false);
  assert.equal(held.eventCount, 0);
  assert.equal(held.fallbackUnits, 0);
  assert.deepEqual(held.contents, ['Choose a Mass form']);

  const ax = await cdp.send('Accessibility.getFullAXTree');
  const formNames = ax.nodes.filter((node) => node.role?.value === 'button')
    .map((node) => node.name?.value).filter((name) => ['At Night', 'During the Day'].includes(name));
  assert.deepEqual(formNames, ['At Night', 'During the Day']);
  // Nothing is chosen until the reader presses one, and one press is enough.
  assert.equal(new URLSearchParams(held.hash.slice(1)).has('form'), false);
  await click(cdp, '[data-choice-option="day"]');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'ready' && ` +
      `dayReaderDebug.semantic.resolved.form === 'day'`, 'explicit Proper form');
  const selected = await snapshot(cdp);
  const selectedParams = new URLSearchParams(selected.hash.slice(1));
  assert.equal(selectedParams.get('mass'), 'advent-1');
  assert.equal(selectedParams.get('form'), 'day');
  assert.ok(selected.eventCount > 0);

  await navigate(cdp, base, baseState + '&form=foreign');
  const invalid = await snapshot(cdp);
  assert.equal(invalid.outcome, 'invalid');
  assert.equal(invalid.eventCount, 0);
  assert.equal(invalid.fallbackUnits, 0);
  await testRealFormReselection(cdp, base);
}

async function testRealFormReselection(cdp, base) {
  const cases = [
    { name: 'christmas-desktop', date: '2026-12-25', mass: 'nativitate-domini-octave',
      forms: ['night', 'dawn', 'day'], foreign: 'first', width: 1440, height: 900, mobile: false },
    { name: 'all-souls-mobile', date: '2026-11-02', mass: 'commemoratione-omnium-fidelium-defunctorum',
      forms: ['first', 'second', 'third'], foreign: 'night', width: 393, height: 852, mobile: true }
  ];
  for (const row of cases) {
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: row.width, height: row.height, deviceScaleFactor: 1, mobile: row.mobile
    });
    const hash = state({ date: row.date, missal: 'roman-1962' });
    await navigate(cdp, base, hash);
    const initial = await snapshot(cdp);
    assert.equal(initial.outcome, 'unresolved');
    assert.deepEqual(initial.options, row.forms);
    if (row.name === 'christmas-desktop') {
      assert.deepEqual(await evaluate(cdp, `[...document.querySelectorAll('.candidate-choice-option [lang="la"]')]
        .map(n=>n.parentElement.innerText.split('\\n').map(s=>s.trim()).filter(Boolean))`),
        [['First Mass at night', 'Ad primam Missam in nocte'], ['Second Mass at dawn', 'Ad secundam Missam in aurora'],
          ['Third Mass in the day', 'Ad tertiam Missam in die']]);
    }
    assert.equal(await evaluate(cdp,
      `document.querySelectorAll('[data-choice-option]:checked, [data-choice-option][aria-pressed="true"]').length`), 0);
    assert.equal(new URLSearchParams(initial.hash.slice(1)).has('form'), false);
    assert.equal(await evaluate(cdp,
      `document.querySelector('#reader-mass-form-field')?.hidden ?? true`), true);
    await click(cdp, `[data-choice-option="${row.forms[0]}"]`);
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.outcome === 'ready' &&
      dayReaderDebug.semantic.resolved.form === ${JSON.stringify(row.forms[0])}`,
    row.name + ' first form');
    const first = await snapshot(cdp);
    assert.equal(first.resolved.formulary, row.mass);
    assert.equal(await evaluate(cdp, "document.querySelectorAll('#reader-document .day-reading-selector').length"), 0);
    const chip = '.ws-formulary-chip';
    const popover = '#workspace-formulary-popover';
    const position = await evaluate(cdp, `(() => {
      const el = document.querySelector('${chip}');
      return el && !el.hidden ? el.getBoundingClientRect().toJSON() : null;
    })()`);
    assert.ok(position && position.top >= 0 && position.bottom <= row.height && position.width > 40,
      'form reselection config chip is visible before opening Date: ' + JSON.stringify(position));
    const press = async function (key, code) {
      for (const type of ['keyDown', 'keyUp']) await cdp.send('Input.dispatchKeyEvent', {
        type, key, code: key, windowsVirtualKeyCode: code, nativeVirtualKeyCode: code,
        ...(key === 'Enter' && type === 'keyDown' ? {text: '\r'} : {})
      });
    };
    await evaluate(cdp, `document.querySelector('${chip}').focus()`);
    await press('Enter', 13);
    assert.equal(await evaluate(cdp, `document.querySelector('${popover}').hidden`), false);
    assert.deepEqual(await evaluate(cdp, `[...document.querySelectorAll('${popover} [data-form]')].map(n=>n.dataset.form)`), row.forms);
    assert.equal(await evaluate(cdp, `document.querySelector('${popover} [data-form][aria-current]').dataset.form`), row.forms[0]);
    await press('Tab', 9);
    assert.equal(await evaluate(cdp, 'document.activeElement.dataset.form'), row.forms[1]);
    await press('Enter', 13);
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.semantic?.resolved?.form === '${row.forms[1]}'`,
      row.name + ' config-bar keyboard change');
    await cdp.send('Emulation.setEmulatedMedia', {media:'print'});
    assert.equal(await evaluate(cdp, `document.querySelector('.reader-form-subtitle').checkVisibility()`), true);
    assert.equal(await evaluate(cdp, `document.querySelector('.reader-workspace-bar').checkVisibility()`), false);
    await cdp.send('Emulation.setEmulatedMedia', {media:''});
    await evaluate(cdp, 'history.back()');
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.semantic?.resolved?.form === '${row.forms[0]}'`, 'Back after inline form change');
    await click(cdp, '[data-reader-action="contents"]');
    await evaluate(cdp, `(() => {
      const buttons = [...document.querySelectorAll('[data-reader-contents] button')];
      buttons.at(-1).click(); return true;
    })()`);
    await waitFor(cdp, `Boolean(new URLSearchParams(location.hash.slice(1)).get('location'))`,
      row.name + ' deep first-form location');
    const firstLocation = await evaluate(cdp, `new URLSearchParams(location.hash.slice(1)).get('location')`);
    await click(cdp, '[data-reader-action="date"]');
    assert.equal(await evaluate(cdp, `document.querySelector('#reader-mass-form-field').hidden`), false);
    assert.deepEqual(await evaluate(cdp,
      `[...document.querySelector('#reader-mass-form').options].map(option => option.value)`), row.forms);
    assert.equal(await evaluate(cdp, `document.querySelector('#reader-mass-form').value`), row.forms[0]);
    const ax = await cdp.send('Accessibility.getFullAXTree');
    assert.equal(ax.nodes.filter(node => node.role?.value === 'combobox' &&
      node.name?.value === 'Mass form').length, 1);
    if (captureDir) {
      await mkdir(captureDir, { recursive: true });
      const image = await cdp.send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
      await writeFile(join(captureDir, row.name + '-form-selector.png'), Buffer.from(image.data, 'base64'));
    }
    await evaluate(cdp, `document.querySelector('#reader-mass-form').focus(); true`);
    for (const type of ['keyDown', 'keyUp']) {
      await cdp.send('Input.dispatchKeyEvent', {
        type, key: 'ArrowDown', code: 'ArrowDown', windowsVirtualKeyCode: 40, nativeVirtualKeyCode: 40
      });
    }
    assert.equal(await evaluate(cdp, `document.querySelector('#reader-mass-form').value`), row.forms[1]);
    await click(cdp, '#date-form .surface-apply');
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.outcome === 'ready' &&
      dayReaderDebug.semantic.resolved.form === ${JSON.stringify(row.forms[1])}`,
    row.name + ' second form');
    const second = await snapshot(cdp);
    const params = new URLSearchParams(second.hash.slice(1));
    assert.equal(params.get('mass'), row.mass);
    assert.equal(params.get('date'), row.date);
    assert.equal(params.get('form'), row.forms[1]);
    assert.equal(params.has('location'), false);
    assert.equal(second.stateLocation, null);
    assert.equal(second.resolved.formulary, row.mass);
    assert.ok(second.eventCount > 0);
    assert.match(await evaluate(cdp,
      `document.activeElement.dataset.semanticEventId || ''`), /^proper\//);
    assert.equal(await evaluate(cdp,
      `document.documentElement.scrollWidth > innerWidth`), false);
    await click(cdp, '[data-reader-action="date"]');
    await evaluate(cdp, `document.querySelector('#reader-orations').focus(); true`);
    for (const type of ['keyDown', 'keyUp']) {
      await cdp.send('Input.dispatchKeyEvent', {
        type, key: 'ArrowDown', code: 'ArrowDown', windowsVirtualKeyCode: 40, nativeVirtualKeyCode: 40
      });
    }
    assert.equal(await evaluate(cdp, `document.querySelector('#reader-orations').value`), 'en');
    await click(cdp, '#date-form .surface-apply');
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.state.languages.orations === 'en' &&
      dayReaderDebug.semantic.resolved.form === ${JSON.stringify(row.forms[1])}`,
    row.name + ' language-only change preserves form');
    const translated = await snapshot(cdp);
    assert.equal(translated.resolved.formulary, row.mass);
    assert.equal(new URLSearchParams(translated.hash.slice(1)).get('form'), row.forms[1]);
    await evaluate(cdp, 'history.back(); true');
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.state.languages.orations === 'la' &&
      dayReaderDebug.semantic.resolved.form === ${JSON.stringify(row.forms[1])}`,
    row.name + ' language Back preserves form');
    const renders = await evaluate(cdp, 'dayReaderDebug.renders');
    await evaluate(cdp, 'history.back(); true');
    await waitFor(cdp, `dayReaderReady && dayReaderDebug.renders > ${renders} &&
      dayReaderDebug.semantic.resolved.form === ${JSON.stringify(row.forms[0])}`,
    row.name + ' Back restores first form');
    const restored = await snapshot(cdp);
    assert.equal(restored.resolved.formulary, row.mass);
    assert.equal(new URLSearchParams(restored.hash.slice(1)).get('location'), firstLocation);
    assert.deepEqual(restored.semanticLocations, first.semanticLocations);
    await navigate(cdp, base, hash + '&mass=' + row.mass + '&form=' + row.foreign);
    const rejected = await snapshot(cdp);
    assert.equal(rejected.outcome, 'invalid');
    assert.equal(rejected.eventCount, 0);
    assert.equal(rejected.fallbackUnits, 0);
    assert.equal(await evaluate(cdp, `document.querySelector('#reader-mass-form-field').hidden`), true);
    assert.deepEqual(await evaluate(cdp,
      `[...document.querySelector('#reader-mass-form').options].map(option => option.value)`), []);
  }
  await navigate(cdp, base, state({ date: '2026-11-02', missal: 'roman-1962',
    mass: 'commemoratione-omnium-fidelium-defunctorum', form: 'second', mode: 'missal' }));
  await cdp.send('Emulation.setDeviceMetricsOverride', {width: 320, height: 852, deviceScaleFactor: 1, mobile: true});
  await evaluate(cdp, `(() => {
    const size = document.querySelector('#reader-text-size');
    size.value = '200'; size.dispatchEvent(new Event('change', {bubbles: true}));
    document.querySelector('.ws-formulary-chip').click();
  })()`);
  assert.deepEqual(await evaluate(cdp, `[document.documentElement.scrollWidth, document.documentElement.clientWidth,
    getComputedStyle(document.documentElement).fontSize]`), [320, 320, '32px']);
  await evaluate(cdp, "const size = document.querySelector('#reader-text-size'); size.value='100'; size.dispatchEvent(new Event('change', {bubbles:true}))");
  await navigate(cdp, base, state({date: '2027-04-01'}));
  assert.equal(await evaluate(cdp, "document.querySelector('.day-reading-selector') === null && document.querySelector('.ws-formulary-chip').hidden === true"), true);
  await cdp.send('Emulation.clearDeviceMetricsOverride');
}

async function testColdRead(cdp, base) {
  await cdp.send('Page.navigate', { url: 'about:blank' });
  await waitFor(cdp, "location.href === 'about:blank'", 'fresh document for cold load');
  await navigate(cdp, base, state({ date: '2026-08-02', mass: 'ot-18' }));
  const defaults = await snapshot(cdp);
  assert.equal(defaults.outcome, 'unresolved');
  assert.ok(defaults.contents.includes('Source Proper choice: Communion Antiphon'));
  assert.equal(new URLSearchParams(defaults.hash.slice(1)).get('ordinary-lang'), null);

  await navigate(cdp, base, state({
    date: '2026-08-02', mass: 'ot-18', 'ordinary-lang': 'en',
    'eucharistic-prayer': 'ep-ii'
  }));
  const held = await snapshot(cdp);
  assert.equal(held.outcome, 'unresolved');
  assert.ok(held.contents.includes('Source Proper choice: Communion Antiphon'));
  assert.deepEqual(held.ordinaryLoads, ['structure/ordinary/postconciliar.json']);
  assert.equal(held.ordinaryPresentations, 0);
  const params = new URLSearchParams(held.hash.slice(1));
  assert.equal(params.get('mode'), 'read');
  assert.equal(params.get('ordinary-lang'), 'en');
  assert.equal(params.get('eucharistic-prayer'), 'ep-ii');

  await navigate(cdp, base, state({
    date: '2026-08-02', mass: 'ot-18', 'eucharistic-prayer': 'foreign'
  }));
  const invalidOption = await snapshot(cdp);
  assert.equal(invalidOption.outcome, 'invalid');
  assert.equal(invalidOption.eventCount, 0);
  assert.equal(invalidOption.error[0].path, 'eucharistic-prayer');

  await navigate(cdp, base, state({
    date: '2026-08-02', mass: 'ot-18', 'ordinary-lang': 'fr'
  }));
  const invalidLanguage = await snapshot(cdp);
  assert.equal(invalidLanguage.outcome, 'invalid');
  assert.equal(invalidLanguage.eventCount, 0);
  assert.equal(invalidLanguage.error[0].path, 'ordinary-lang');
}

async function testMultipleOrdinaryGroups(cdp, base) {
  await navigate(cdp, base, state({
    date: '2026-08-02', missal: 'roman-1962', mass: 'pentecost-10',
    mode: 'missal', 'ordinary-lang': 'en'
  }));
  const held = await snapshot(cdp);
  assert.equal(held.outcome, 'ready', JSON.stringify(held.error));
  assert.ok(held.ordinaryOptionGroups.includes('reader-fixture-option'));
  assert.ok(held.ordinaryOptionGroups.includes('reader-fixture-second-option'));

  await click(cdp, '[data-reader-action="date"]');
  assert.equal((await snapshot(cdp)).ordinaryOptionFieldHidden, true);
  await click(cdp, '[data-reader-action="date"]');

  await click(cdp,
    '[data-option-group="reader-fixture-option"] input[value="reader-fixture-option-b"]');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'ready' && ` +
      `dayReaderDebug.state.options.legitimate['reader-fixture-option'] === ` +
        `'reader-fixture-option-b'`,
    'second independent Ordinary option');
  const selected = await snapshot(cdp);
  assert.equal(new URLSearchParams(selected.hash.slice(1)).get('reader-fixture-option'),
    'reader-fixture-option-b');
  assert.ok(selected.semanticLocations.some((id) =>
    id.endsWith('-reader-fixture-option-b')));
  assert.ok(!selected.semanticLocations.some((id) =>
    id.endsWith('-reader-fixture-option-a')));
  assert.ok(selected.semanticLocations.some((id) =>
    id.endsWith('-reader-fixture-second-option-a')));
  assert.ok(!selected.semanticLocations.some((id) =>
    id.endsWith('-reader-fixture-second-option-b')));
  assert.equal(await evaluate(cdp,
    `document.activeElement.closest('[data-option-group]')?.dataset.optionGroup || ''`),
  'reader-fixture-option');
}

async function testDismissalForms(cdp, base) {
  const group = '[data-option-group="dismissal-form"]';
  for (const language of ['en', 'la']) {
    await navigate(cdp, base, state({date: '2026-12-25', mass: 'nativity', form: 'day', mode: 'missal',
      'ordinary-lang': language, 'dismissal-form': 'dismissal-peace'}));
    for (const [option, key, held] of [
      ['dismissal-mass-ended', 'dimissio', true], ['dismissal-gospel', 'dimissio-evangelium', false],
      ['dismissal-glorifying', 'dimissio-glorificando', false], ['dismissal-peace', 'dimissio-in-pace', true]
    ]) {
      const id = 'ordinary-element/ritus-conclusionis/' + key;
      await click(cdp, group + ' input[value="' + option + '"]');
      await waitFor(cdp, `dayReaderReady && dayReaderDebug.state.options.legitimate['dismissal-form'] === ${JSON.stringify(option)}`,
        'dismissal ' + option);
      const actual = await evaluate(cdp, `(() => {
        const id = ${JSON.stringify(id)}, section = document.querySelector('[data-semantic-event-id="' + id + '"]');
        const event = dayReaderDebug.semantic.events.find(row => row.id === id);
        const url = new URLSearchParams(location.hash.slice(1));
        return [document.querySelector('${group} input:checked').value, url.get('dismissal-form'), url.get('location'),
          event.selected.availability, section.querySelector('a.published-prayer-link')?.href];
      })()`);
      assert.deepEqual(actual, [option, option, id, held ? 'held' : 'unavailable', language === 'en'
        ? 'https://rmhealey.com/docs/RMU/#dismissal' : 'https://www.liturgyoffice.org.uk/Missal/Text/Compare-3-Peoples.pdf#page=12']);
    }
    for (const date of ['2027-03-28', '2027-05-16']) {
      await navigate(cdp, base, state({date, mode: 'missal', 'ordinary-lang': language}));
      assert.equal(await evaluate(cdp, `document.querySelector('${group}') === null`), true);
      assert.match(await evaluate(cdp, `document.querySelector('[data-semantic-event-id$="/dimissio-appointed"]').innerText`),
        /allel[uú][ij]a, allel[uú][ij]a/i);
    }
  }
}

async function testConditionedOrdinaryGroups(cdp, base) {
  await navigate(cdp, base, state({
    date: '2026-11-29', mass: 'advent-1', form: 'night', mode: 'missal',
    'ordinary-lang': 'en', 'eucharistic-prayer': 'ep-iv'
  }));
  const held = await snapshot(cdp);
  assert.equal(held.outcome, 'unresolved', JSON.stringify(held.error));
  assert.deepEqual(held.ordinaryOptionGroups,
    ['salutatio-form', 'penitential-act', 'creed', 'eucharistic-prayer', 'private-preparation', 'dismissal-form']);
  assert.ok(held.ordinaryChecked.includes('eucharistic-prayer:ep-iv'));
  assert.deepEqual(held.ordinaryUnresolved, [
    'ritus-initiales/gloria-in-excelsis',
    'prex-eucharistica/prex-eucharistica-iv'
  ]);
  assert.ok(!held.semanticLocations.some((id) =>
    id.endsWith('ordinary-element/prex-eucharistica/prex-eucharistica-iv')));
  assert.match(held.metadata, /Eucharistic Prayer: IV \(applicability unresolved\)/);

  await click(cdp, '[data-option-group="eucharistic-prayer"] input[value="ep-ii"]');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'unresolved' && ` +
      `dayReaderDebug.state.options.legitimate['eucharistic-prayer'] === 'ep-ii'`,
    'applicable Eucharistic Prayer');
  const selected = await snapshot(cdp);
  const params = new URLSearchParams(selected.hash.slice(1));
  assert.equal(params.get('eucharistic-prayer'), 'ep-ii');
  assert.ok(params.get('location').endsWith(
    'ordinary-element/prex-eucharistica/prex-eucharistica-ii'));
  assert.ok(selected.semanticLocations.some((id) =>
    id.endsWith('ordinary-element/prex-eucharistica/prex-eucharistica-ii')));
  assert.deepEqual(selected.ordinaryUnresolved,
    ['ritus-initiales/gloria-in-excelsis']);
  assert.equal(await evaluate(cdp,
    `document.activeElement.closest('[data-option-group]')?.dataset.optionGroup || ''`),
  'eucharistic-prayer');

  await click(cdp, '[data-option-group="eucharistic-prayer"] input[value="ep-iv"]');
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'unresolved' && ` +
      `dayReaderDebug.state.options.legitimate['eucharistic-prayer'] === 'ep-iv'`,
    'unresolved-applicability Eucharistic Prayer');
  const unresolved = await snapshot(cdp);
  const unresolvedParams = new URLSearchParams(unresolved.hash.slice(1));
  assert.equal(unresolvedParams.get('location'), 'ordinary-section/prex-eucharistica');
  assert.ok(unresolved.ordinaryChecked.includes('eucharistic-prayer:ep-iv'));
  assert.deepEqual(unresolved.ordinaryUnresolved, [
    'ritus-initiales/gloria-in-excelsis',
    'prex-eucharistica/prex-eucharistica-iv'
  ]);
  assert.ok(!unresolved.semanticLocations.some((id) =>
    id.endsWith('ordinary-element/prex-eucharistica/prex-eucharistica-iv')));
  assert.equal(await evaluate(cdp,
    `document.activeElement.closest('[data-option-group]')?.dataset.optionGroup || ''`),
  'eucharistic-prayer');
}

async function testTranslationWitnesses(cdp, base) {
  const editionWitness = 'edition.edward-caswall.lyra-catholica.london-1849';
  const artifactWitness =
    'artifact.edward-caswall.lyra-catholica.london-1849.missal-sequences-en';
  const lasanceWitness =
    'edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945';
  const lasance1946Witness =
    'edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945-printing-1946';
  const studyWitness = 'project-created';
  const baseState = state({
    date: '2026-09-15', missal: 'roman-1962',
    mass: 'septem-dolorum-beatae-mariae-virginis', orations: 'en'
  });
  await navigate(cdp, base, baseState);
  const held = await snapshot(cdp);
  assert.equal(held.outcome, 'ready', JSON.stringify(held.error));
  assert.deepEqual(held.witnessChoices, []);
  await click(cdp, '.ws-witness-chip');
  const heldPopoverIds = await evaluate(cdp, `[...document.querySelectorAll('#workspace-witness-popover [data-translation-witness]')].map(el => el.dataset.translationWitness)`);
  assert.deepEqual([...new Set(heldPopoverIds)].sort(),
    [editionWitness, lasanceWitness, lasance1946Witness, studyWitness].sort());
  await click(cdp, '.ws-witness-chip');
  // Three Lasance 1946 historical chants and one study Alleluia join the four
  // historical principal texts and the three source-appointed Nicomedes prayers.
  assert.equal(held.englishComposed, 11);
  for (const witness of [editionWitness, artifactWitness]) {
    await navigate(cdp, base, baseState + '&translation-witness=' + witness);
    const alias = await snapshot(cdp);
    assert.equal(alias.outcome, 'ready', JSON.stringify(alias.error));
    assert.deepEqual(alias.witnessChoices, []);
    assert.equal(alias.englishComposed, 1);
    const orations = await evaluate(cdp,
      `(dayReaderDebug.semantic.events || []).filter(row => ['Collect', 'Secret', 'Postcommunion'].includes(row.editionSlotLabel)).map(row => [row.editionSlotLabel, row.selected.reason, row.selected.text])`);
    assert.deepEqual(orations, ['Collect', 'Secret', 'Postcommunion']
      .map(name => [name, 'absent-in-witness', null]));
  }
  await navigate(cdp, base, baseState + '&translation-witness=' + lasanceWitness);
  const dolorsOrations = await snapshot(cdp);
  assert.equal(dolorsOrations.outcome, 'ready', JSON.stringify(dolorsOrations.error));
  assert.deepEqual(dolorsOrations.witnessChoices, []);
  assert.equal(dolorsOrations.englishComposed, 6);
  assert.match(dolorsOrations.coverageNotice, /6\/11 uses available from the selected witness/);
  const sequence = await evaluate(cdp,
    `(dayReaderDebug.semantic.events || []).find(row => row.editionSlotLabel === 'Sequence').selected`);
  assert.equal(sequence.reason, 'absent-in-witness');
  assert.equal(sequence.text, null);

  await navigate(cdp, base, baseState + '&translation-witness=' + studyWitness);
  const study = await snapshot(cdp);
  assert.equal(study.outcome, 'ready', JSON.stringify(study.error));
  assert.deepEqual(study.witnessChoices, []);
  assert.equal(study.englishComposed, 1);
  assert.match(study.coverageNotice, /1\/11 uses available from the selected witness/);
  const studyBodies = await evaluate(cdp,
    `(dayReaderDebug.semantic.events || []).filter(row => row.selected?.kind === 'composed' && row.selected.language === 'en' && !row.selected.missing).map(row => [row.editionSlotLabel, row.selected.sourceId, row.selected.rights])`);
  assert.deepEqual(studyBodies, ['Alleluia']
    .map(name => [name, studyWitness, 'project-created']));
  const studyAbsences = await evaluate(cdp,
    `(dayReaderDebug.semantic.events || []).filter(row => ['Collect', 'Sequence', 'Secret', 'Postcommunion'].includes(row.editionSlotLabel)).map(row => [row.editionSlotLabel, row.selected.reason, row.selected.text])`);
  assert.deepEqual(studyAbsences, ['Collect', 'Sequence', 'Secret', 'Postcommunion']
    .map(name => [name, 'absent-in-witness', null]));

  await navigate(cdp, base, baseState + '&translation-witness=foreign');
  const invalid = await snapshot(cdp);
  assert.equal(invalid.outcome, 'invalid');
  assert.equal(invalid.eventCount, 0);
  assert.equal(invalid.error[0].path, 'translation-witness');

  const allSouls = state({
    date: '2026-11-02', missal: 'roman-1962',
    mass: 'commemoratione-omnium-fidelium-defunctorum', form: 'first', orations: 'en'
  });
  await navigate(cdp, base, allSouls);
  const partial = await snapshot(cdp);
  assert.equal(partial.outcome, 'unresolved', JSON.stringify(partial.error));
  assert.deepEqual(partial.witnessChoices, []);
  assert.deepEqual(partial.witnessLimitations, []);
  const chipState = await evaluate(cdp, `(() => {
    const el = document.querySelector('.ws-witness-chip');
    return el ? { hidden: el.hidden, unresolved: el.classList.contains('is-unresolved'), text: el.textContent.trim() } : null;
  })()`);
  assert.ok(chipState && chipState.hidden === false && chipState.unresolved === true && chipState.text.includes('6'),
    'translation witness config chip should advertise 6 unresolved witnesses: ' + JSON.stringify(chipState));
  await click(cdp, '.ws-witness-chip');
  const popoverIds = await evaluate(cdp, `[...document.querySelectorAll('#workspace-witness-popover [data-translation-witness]')].map(el => el.dataset.translationWitness)`);
  assert.deepEqual([...new Set(popoverIds)].sort(), Object.keys(allSoulsEnglishRoles).sort());
  const tree = await cdp.send('Accessibility.getFullAXTree');
  const witnessButtonNames = tree.nodes.filter((node) => node.role?.value === 'button')
    .map((node) => node.name?.value).filter(Boolean);
  for (const [name, count] of [['Lyra Catholica', 1], ['Cummiskey', 3],
      ['Lasance & Walsh (1945/55)', 2], ['1946 Benziger', 1], ['Hymns A&M', 1], ['Triptych Study English', 2]]) {
    assert.ok(witnessButtonNames.some(label => label.includes(name) && label.includes(count + ' of 9 uses')),
      'Missing accessible witness and count: ' + name + ' in ' + JSON.stringify(witnessButtonNames));
  }
  await click(cdp, `#workspace-witness-popover [data-translation-witness="${editionWitness}"]`);
  await waitFor(cdp,
    `dayReaderReady && dayReaderDebug.outcome === 'ready' && ` +
      `dayReaderDebug.state.languages.translationWitness === ${JSON.stringify(editionWitness)}`,
    'partial translation witness');
  const selected = await snapshot(cdp);
  assert.equal(new URLSearchParams(selected.hash.slice(1)).get('translation-witness'), editionWitness);
  assert.deepEqual(selected.witnessChoices, []);
  assert.equal(selected.englishComposed, 1);
  assert.equal(selected.absentInWitness, 8);
  const selectedNotes = await evaluate(cdp,
    `[...document.querySelectorAll('.composed-note')].map(node => node.textContent)`);
  assert.equal(selectedNotes.filter(text =>
    /No English text is available from the selected witness for this Proper/.test(text)).length, 8);
  assert.ok(!selectedNotes.some(text => /No English or Latin body is held here/.test(text)));
  assert.match(selected.coverageNotice, /1\/9 uses available from the selected witness/);

  for (const [witness, roles] of Object.entries(allSoulsEnglishRoles)) {
    if (witness !== editionWitness) await navigate(cdp, base, allSouls + '&translation-witness=' + witness);
    const choice = await snapshot(cdp);
    assert.equal(choice.outcome, 'ready', JSON.stringify(choice.error));
    assert.equal(choice.englishComposed, roles.length);
    assert.equal(choice.absentInWitness, 9 - roles.length);
    assert.ok(choice.coverageNotice.includes(roles.length + '/9 uses available from the selected witness'));
    const heldRoles = await evaluate(cdp, `dayReaderDebug.semantic.events.filter(row =>
      row.selected?.kind === 'composed' && row.selected.language === 'en' && !row.selected.missing
    ).map(row => row.editionSlotLabel)`);
    assert.deepEqual(heldRoles, roles, witness);
  }
}

async function testSemanticLocations(cdp, base) {
  const baseState = state({ date: '2026-08-02', mass: 'ot-18' });
  await navigate(cdp, base, baseState);
  const initial = await snapshot(cdp);
  assert.equal(initial.outcome, 'unresolved');
  assert.ok(initial.contents.includes('Source Proper choice: Communion Antiphon'));
  assert.ok(initial.semanticLocations.length > 0);
  const location = initial.semanticLocations[0];

  await navigate(cdp, base, baseState + '&location=' + encodeURIComponent(location));
  const restored = await snapshot(cdp);
  assert.equal(restored.outcome, 'unresolved', JSON.stringify(restored.error));
  assert.deepEqual(restored.stateLocation, { eventId: location });
  assert.ok(restored.semanticLocations.includes(location));

  const invalidLocation = 'proper/postconciliar/ot-18/999';
  await navigate(cdp, base,
    baseState + '&location=' + encodeURIComponent(invalidLocation));
  const invalid = await snapshot(cdp);
  assert.equal(invalid.outcome, 'invalid');
  assert.equal(invalid.eventCount, 0);
  assert.equal(invalid.fallbackUnits, 0);
  assert.ok(invalid.error.some((row) =>
    row.path === 'location' && row.code === 'invalid-semantic-location'));
  assert.equal(new URLSearchParams(invalid.hash.slice(1)).get('location'), invalidLocation);
}

async function testStudyModeContract(cdp, base) {
  await navigate(cdp, base, state({ date: '2026-08-02', mass: 'ot-18', mode: 'study' }));
  const study = await snapshot(cdp);
  assert.equal(study.outcome, 'unresolved');
  assert.ok(study.semanticLocations.length > 0);
  assert.ok(await evaluate(cdp, `Boolean(document.querySelector('.study-overview .study-calendar'))`));
  const studyParams = new URLSearchParams(study.hash.slice(1));
  assert.equal(studyParams.get('mode'), 'study');
  assert.equal(studyParams.get('ordinary'), '0');
  assert.equal(studyParams.get('ordinary-lang'), null);
  await navigate(cdp, base, study.hash);
  assert.equal((await snapshot(cdp)).outcome, 'unresolved');

  await navigate(cdp, base, state({
    date: '2026-08-02', mass: 'ot-18', mode: 'study', ordinary: '1'
  }));
  const studyOrdinary = await snapshot(cdp);
  assert.equal(studyOrdinary.outcome, 'unresolved');
  assert.ok(studyOrdinary.contents.includes('Source Proper choice: Communion Antiphon'));
  assert.ok(studyOrdinary.semanticLocations.some(id => id.startsWith('ordinary-element/')));
  assert.ok(await evaluate(cdp, `Boolean(document.querySelector('.study-overview') &&
    document.querySelector('[data-study-event-id^="ordinary-element/"]'))`));
  assert.deepEqual(await evaluate(cdp, 'dayReaderDebug.deferred'), []);
  const studyOrdinaryParams = new URLSearchParams(studyOrdinary.hash.slice(1));
  assert.equal(studyOrdinaryParams.get('mode'), 'study');
  assert.equal(studyOrdinaryParams.get('ordinary'), '1');
  assert.equal(studyOrdinaryParams.get('ordinary-lang'), 'en');
  await navigate(cdp, base, studyOrdinary.hash);
  const replayedStudyOrdinary = await snapshot(cdp);
  assert.equal(replayedStudyOrdinary.outcome, 'unresolved');
  assert.deepEqual(replayedStudyOrdinary.semanticLocations, studyOrdinary.semanticLocations);

  await navigate(cdp, base, state({
    date: '2026-08-02', mass: 'ot-18', mode: 'study',
    location: 'proper/postconciliar/ot-18/999'
  }));
  const studyLocation = await snapshot(cdp);
  assert.equal(studyLocation.outcome, 'invalid');
  assert.ok(studyLocation.error.some((row) =>
    row.path === 'location' && row.code === 'invalid-semantic-location'));

  await navigate(cdp, base, state({ date: '2026-08-02', mass: 'ot-18', mode: 'compare' }));
  const compare = await snapshot(cdp);
  assert.equal(compare.outcome, 'invalid');
  assert.equal(compare.eventCount, 0);
  assert.ok(compare.error.some((row) => row.code === 'invalid-explicit-value' &&
    row.path === 'peer-missal'));
}

async function testMemorialPrayerSources(cdp, base) {
  await navigate(cdp, base, state({date: '2027-07-15', mode: 'missal', orations: 'en'}));
  const controls = '[data-memorial-prayer]';
  assert.deepEqual(await evaluate(cdp, `[...document.querySelectorAll('${controls}')].map(e =>
    [e.dataset.memorialPrayer, e.open, e.previousElementSibling?.dataset.semanticEventId])`),
    [['Prayer over the Offerings', false, 'ordinary-element/praeparatio-donorum/super-oblata'],
      ['Prayer after Communion', false, 'ordinary-element/ritus-communionis/post-communionem']]);
  await evaluate(cdp, `document.querySelectorAll('${controls}').forEach(control => { control.open = true; }); true`);
  await waitFor(cdp, `[...document.querySelectorAll('${controls} > label select')].every(s => s.options.length > 10)`,
    'independent memorial Common and current weekday forms');
  const selectSource = async (role, suffix) => {
    const selector = '[data-memorial-prayer="' + role + '"]';
    await evaluate(cdp, `(() => {
      const select = document.querySelector('${selector} > label select');
      select.value = [...select.options].find(o => o.value.endsWith('${suffix}')).value;
      select.dispatchEvent(new Event('change', {bubbles: true})); return true;
    })()`);
    await waitFor(cdp, `document.querySelector('${selector} .memorial-prayer-preview a')?.href.includes('location=')`,
      role + ' source page');
    return evaluate(cdp, `new URL(document.querySelector('${selector} .memorial-prayer-preview a').href).hash`);
  };
  const offering = await selectSource('Prayer over the Offerings', '/commune-doctorum-ecclesiae/doctors-2');
  const after = await selectSource('Prayer after Communion', '/ot-34/main');
  assert.equal(new URLSearchParams(offering.slice(1)).get('form'), 'doctors-2');
  assert.equal(new URLSearchParams(after.slice(1)).get('mass'), 'ot-34');
  const sourceLinks = await evaluate(cdp, `[...document.querySelectorAll('[data-memorial-prayer="Prayer after Communion"] .memorial-prayer-preview a')].map(link => link.href)`);
  assert.ok(sourceLinks.includes('https://rmhealey.com/docs/RMU/#Y34'));
  assert.ok(sourceLinks.includes('https://www.clerus.org/bibliaclerusonline/en/glj.htm#kg'));
  assert.equal(await evaluate(cdp, `dayReaderDebug.semantic.resolved.formulary`), 'saint-bonaventure-bishop-doctor-church');
  assert.ok(await evaluate(cdp, `document.querySelector('[data-semantic-event-id="proper/postconciliar/saint-bonaventure-bishop-doctor-church/001"]') !== null`));
}

async function main() {
  const server = staticServer();
  const port = await listen(server);
  const base = `http://127.0.0.1:${port}`;
  const debugPort = await freePort();
  const scratch = resolve(process.env.TRIPTYCH_BROWSER_SCRATCH || join(ROOT, '.scratch'));
  await mkdir(scratch, { recursive: true });
  const profile = await mkdtemp(join(scratch, 'day-choice-chrome-'));
  const chrome = spawn(chromeBinary, [
    '--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu',
    '--disable-extensions', '--disable-background-networking', '--disable-sync',
    `--remote-debugging-port=${debugPort}`, `--user-data-dir=${profile}`,
    '--no-first-run', '--no-default-browser-check', 'about:blank'
  ], { stdio: ['ignore', 'ignore', 'pipe'] });
  let cdp;
  try {
    await waitForJson(`http://127.0.0.1:${debugPort}/json/version`);
    const created = await fetch(`http://127.0.0.1:${debugPort}/json/new?about%3Ablank`, {
      method: 'PUT'
    }).then((response) => response.json());
    const target = (await waitForJson(`http://127.0.0.1:${debugPort}/json/list`))
      .find((row) => row.id === created.id);
    cdp = new CDP(target.webSocketDebuggerUrl);
    await cdp.ready();
    await Promise.all([
      cdp.send('Page.enable'), cdp.send('Runtime.enable'),
      cdp.send('Accessibility.enable')
    ]);
    await testPrecedingPalmService(cdp, base);
    await testEpiphanyVigilHistoricalLatin(cdp, base);
    await testHistoricalDismissal(cdp, base);
    await testCalendarChoices(cdp, base);
    await testMemorialPrayerSources(cdp, base);
    await testProperForms(cdp, base);
    await testColdRead(cdp, base);
    await testMultipleOrdinaryGroups(cdp, base);
    await testConditionedOrdinaryGroups(cdp, base);
    await testDismissalForms(cdp, base);
    await testTranslationWitnesses(cdp, base);
    await testSemanticLocations(cdp, base);
    await testStudyModeContract(cdp, base);
    process.stdout.write(JSON.stringify({
      status: 'pass',
      assertions: [
        'preceding-palm-service', 'epiphany-vigil-historical-latin', 'historical-dismissal', 'calendar-formulary-choices', 'proper-form-choices', 'cold-read-validation',
        'memorial-prayer-sources', 'multiple-ordinary-groups', 'conditioned-ordinary-groups', 'dismissal-forms', 'translation-witness-choices',
        'semantic-location-contract', 'study-mode-contract'
      ].map((name) => ({ name, status: 'pass' }))
    }) + '\n');
  } finally {
    if (cdp) cdp.close();
    const exited = new Promise((accept) => chrome.once('exit', accept));
    chrome.kill('SIGTERM');
    await Promise.race([
      exited, new Promise((accept) => setTimeout(accept, 2000))
    ]);
    await new Promise((accept) => server.close(accept));
    await rm(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
  }
}

if (process.argv.includes('--check-fixtures')) {
  const read = async (kind, edition) => readFile(resolve(browserDataRoot(ROOT),
    'structure', kind, edition + '.json'), 'utf8');
  const { T, A } = readerTools(ROOT);
  const forms = JSON.parse(withAuthoredForms(await read('propers', 'postconciliar')));
  const mass = forms.masses.find(row => row.key === 'advent-1');
  assert.equal(new Set(mass.propers.map(row => row.coverage?.occurrence_id).filter(Boolean)).size,
    mass.propers.filter(row => row.coverage).length);
  for (const form of mass.forms) {
    const result = A.adaptPropers({ structure: forms,
      request: fixtureRequest(forms, mass, { form: form.id }) });
    const expected = form.propers.flatMap(row => T.coverageUnitsOf(row));
    const selected = T.selectedCoverageUnits(result, forms);
    assert.deepEqual(new Set(selected.map(row => row.occurrence_id)),
      new Set(expected.map(row => row.occurrence_id)));
  }
  assert.deepEqual(T.summarizeCoverage(mass.propers.flatMap(row => T.coverageUnitsOf(row))),
    { ...mass.coverage, scope: 'selection' });
  const ordinary = JSON.parse(withMultipleOrdinaryGroups(await read('ordinary', 'roman-1962')));
  assert.equal(ordinary.variants.filter(row => row.group.startsWith('reader-fixture')).length, 2);
  const ordinaryUnits = ordinary.sections.flatMap(section => section.elements.map(row => row.coverage));
  assert.deepEqual(T.summarizeCoverage(ordinaryUnits), { ...ordinary.coverage, scope: 'selection' });
  const checks = verifyRealWitnesses(JSON.parse(await read('propers', 'roman-1962')), ROOT);
  process.stdout.write(JSON.stringify({ status: 'pass', mode: 'fixtures-only',
    checks: ['authored-form-reports', 'ordinary-group-reports', ...checks] }) + '\n');
} else {
  await main();
}
