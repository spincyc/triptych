/* Reusable persistent reader shell. It owns interaction, never liturgy. */
'use strict';

(function (root) {
  const FOCUSABLE_SELECTOR = '[data-reader-close], button:not([disabled]), ' +
    'input:not([disabled]), select:not([disabled]), textarea:not([disabled]), ' +
    'a[href], [tabindex]:not([tabindex="-1"])';

  function focusable(surface) {
    return surface.querySelector(FOCUSABLE_SELECTOR);
  }

  function visibleTabStops(surface) {
    return Array.from(surface.querySelectorAll(FOCUSABLE_SELECTOR)).filter(function (node) {
      return !node.hidden && node.tabIndex >= 0 && node.getClientRects().length > 0;
    });
  }

  const SITE_LINKS = [
    ['Home', 'Inicio', 'index.html', 1], ['Español', 'English', 'index.html', 2],
    ['About', 'Acerca de', 'about.html', 1], ['Licensing', 'Licencias', 'license.html', 0],
    ['Third-party material', 'Material de terceros', 'third-party.html', 0],
    ['Feedback', 'Comentarios', 'contributing.html', 1]
  ];

  function installSiteContext(shell, masthead) {
    const brand = masthead?.querySelector('.reader-brand'), body = shell.querySelector('[data-reader-details]');
    let refEs = false, box = null, boxEs = null;
    try {
      const u = document.referrer && window.location && new URL(document.referrer, window.location.href);
      refEs = Boolean(u && u.origin === window.location.origin && /(?:^|\/)es(?:\/|$)/.test(u.pathname));
    } catch (_e) {}
    const spanish = () => {
      if (typeof URLSearchParams !== 'function' || !window.location) return refEs;
      const q = new URLSearchParams(window.location.search).get('lang') || '';
      if (/^(?:es|en)(?:-|$)/i.test(q)) return /^es/i.test(q);
      const h = new URLSearchParams((window.location.hash || '').slice(1));
      return ['orations', 'ordinary-lang', 'bible', 'lang'].some(
        k => /^(?:es|la-es|torres-amat)$/i.test(h.get(k) || '')) || refEs;
    };
    const build = es => {
      const mk = (t, c) => Object.assign(document.createElement(t), c ? { className: c } : {});
      const f = mk('footer', 'details-site-context'), nav = mk('nav'), ul = mk('ul', 'details-site-links'), p = mk('p', 'details-site-note');
      f.dataset.readerSiteContext = '';
      nav.setAttribute('aria-label', es ? 'Acerca de Triptych' : 'About Triptych');
      SITE_LINKS.forEach(([en, sp, path, m]) => {
        const li = mk('li'), a = mk('a');
        a.setAttribute('href', ((m === 1 ? es : m === 2 && !es) ? '../es/' : '../') + path);
        const planned = (m === 2 && !es) || (es && !m);
        a.textContent = (es ? sp : en) + (planned ? ' ' : '');
        if (m === 2 || (es && !m)) a.setAttribute('hreflang', es ? 'en-US' : 'es-US');
        if (planned) {
          const pill = mk('span', 'planned-tag'), note = mk('span', 'planned-tag__note');
          pill.textContent = 'Previsto';
          note.textContent = ' (aún no disponible en español)';
          pill.appendChild(note);
          a.appendChild(pill);
        }
        li.appendChild(a); ul.appendChild(li);
      });
      p.textContent = es
        ? 'Ediciones de estudio independientes; no son publicaciones oficiales de la Iglesia.'
        : 'Independent study editions—not official Church publications.';
      nav.appendChild(ul); f.append(nav, p); return f;
    };
    const sync = () => {
      const es = spanish();
      if (brand) {
        brand.setAttribute('href', es ? '../es/index.html' : '../index.html');
        brand.setAttribute('aria-label', es ? 'Triptych — Inicio' : 'Triptych home');
      }
      if (!body) return;
      if (!box || boxEs !== es) {
        const next = build(es);
        if (box && box.parentNode === body) body.replaceChild(next, box);
        box = next; boxEs = es;
      }
      if (body.lastElementChild !== box) body.appendChild(box);
    };
    ['hashchange', 'popstate', 'triptych:workspace-sync', 'triptych:settings-change'].forEach(
      ev => window.addEventListener(ev, sync));
    if (body && typeof MutationObserver === 'function') new MutationObserver(sync).observe(body, { childList: true });
    sync();
    return sync;
  }

  function create(options) {
    const held = options || {};
    const shell = held.root;
    const reading = held.reading;
    if (!shell || !reading) throw new Error('reader shell needs a root and reading document');

    const actions = new Map();
    shell.querySelectorAll('[data-reader-action]').forEach(function (button) {
      actions.set(button.dataset.readerAction, button);
    });
    const surfaces = new Map();
    shell.querySelectorAll('[data-reader-surface]').forEach(function (surface) {
      surfaces.set(surface.dataset.readerSurface, surface);
    });

    let openName = null;
    let invoker = null;
    let preservedY = 0;
    let preservedLocation = null;
    let currentLocation = null;
    let sections = [];
    const contentsButtons = new Map();
    let currentButton = null;
    let loci = [];
    let updateQueued = false;
    let visualRevealTimer = null;

    const masthead = shell.querySelector('.reader-masthead');
    const identity = shell.querySelector('.reader-identity');
    const locusOut = shell.querySelector('[data-reader-locus]');
    const locusMaj = locusOut && locusOut.querySelector('[data-reader-locus-major]');
    const locusUnit = locusOut && locusOut.querySelector('[data-reader-locus-unit]');
    const locusSep = locusOut && locusOut.querySelector('.reader-locus-separator');
    const syncSiteContext = installSiteContext(shell, masthead);

    // A page may hide or fold parts; a part nobody sees is not where the reader is.
    function isHidden(node) { return typeof held.isHidden === 'function' && held.isHidden(node); }

    function readingLine() { return Math.max(80, Math.min(window.innerHeight * 0.38, 280)); }

    function currentSection() {
      if (!sections.length) return null;
      const line = readingLine();
      let winner = sections[0];
      for (const section of sections) {
        if (isHidden(section.element)) continue;
        if (section.element.getBoundingClientRect().top <= line) winner = section;
        else break;
      }
      return winner;
    }

    function currentLocus() {
      if (!loci.length) return null;
      const line = readingLine();
      let winner = null, nearestTop = -Infinity;
      for (const item of loci) {
        if (isHidden(item.element)) continue;
        const top = item.element.getBoundingClientRect().top;
        if (top > line) break;
        if (top > nearestTop) { winner = item; nearestTop = top; }
      }
      return winner || loci[0];
    }

    function locusHeading(item) {
      if (!item || !item.element) return null;
      if (item.element.matches('.ordinary-division')) return item.element;
      return item.element.querySelector(
        ':scope > .proper-name, :scope > .ordinary-head, :scope > h2, :scope > h3'
      );
    }

    function isReadingHeadingVisible(node, topEdge) {
      if (!node) return false;
      const box = node.getBoundingClientRect();
      return box.bottom > topEdge && box.top < window.innerHeight;
    }

    function updateLocus() {
      if (!locusOut) return;
      const edge = masthead && getComputedStyle(masthead).position === 'sticky'
        ? masthead.getBoundingClientRect().bottom : 0;
      if ((identity && identity.getBoundingClientRect().bottom > edge + 8) || !loci.length) {
        locusOut.hidden = true;
        locusOut.classList.remove('has-unit');
        return;
      }
      const active = currentLocus();
      const headingVisible = isReadingHeadingVisible(locusHeading(active), edge);
      if (headingVisible && active && active.element.matches('.ordinary-division')) {
        locusOut.hidden = true;
        locusOut.classList.remove('has-unit');
        return;
      }
      locusMaj.textContent = active.major;
      locusUnit.textContent = active.unit || '';
      const hasUnit = Boolean(active.unit && active.unit !== active.major && !headingVisible);
      locusUnit.hidden = !hasUnit;
      if (locusSep) locusSep.hidden = !hasUnit;
      locusOut.classList.toggle('has-unit', hasUnit);
      locusOut.hidden = false;
    }

    function captureSemanticLocation() {
      if (window.scrollY <= 8) return { kind: 'top', id: null };
      const documentHeight = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight);
      if (window.scrollY + window.innerHeight >= documentHeight - 8) {
        return { kind: 'end', id: null };
      }
      const candidates = Array.from(reading.querySelectorAll('[data-semantic-location]'));
      if (!candidates.length) return { kind: 'top', id: null };
      const line = readingLine();
      let winner = candidates[0];
      for (const candidate of candidates) {
        if (isHidden(candidate)) continue;
        if (candidate.getBoundingClientRect().top <= line) winner = candidate;
        else break;
      }
      return { kind: 'event', id: winner.dataset.semanticLocation || null };
    }

    function restoreSemanticLocation(location) {
      const held = location || { kind: 'top', id: null };
      if (held.kind === 'end') {
        window.scrollTo({ top: Math.max(0, document.documentElement.scrollHeight), behavior: 'auto' });
        markCurrent();
        return true;
      }
      if (held.kind === 'top') {
        window.scrollTo({ top: 0, behavior: 'auto' });
        markCurrent();
        return true;
      }
      const target = Array.from(reading.querySelectorAll('[data-semantic-location]')).find(function (node) {
        return node.dataset.semanticLocation === held.id;
      });
      if (!target) return false;
      target.scrollIntoView({ block: 'start', behavior: 'auto' });
      revealAtVisualZoom(target);
      currentLocation = held.id;
      markCurrent();
      return true;
    }

    // Pinch zoom exposes only part of the layout viewport. A shallow Contents
    // target can satisfy scrollIntoView in layout coordinates while its heading
    // remains just below the visual viewport.
    function revealAtVisualZoom(target) {
      if (visualRevealTimer) clearTimeout(visualRevealTimer);
      // URL persistence may restore the same target after a Contents click.
      // Wait for that restoration and the layout scroll to settle so one jump
      // receives one visual-viewport adjustment.
      visualRevealTimer = setTimeout(function () {
        visualRevealTimer = null;
        if (!target.isConnected) return;
        const viewport = window.visualViewport;
        if (!viewport || viewport.scale <= 1) return;
        const heading = target.querySelector(':scope > h2, :scope > h3') || target;
        const box = heading.getBoundingClientRect();
        // Deep jumps already have a layout scroll in progress. Adjusting them
        // mid-animation compounds that scroll; only the first-screen targets
        // can satisfy layout visibility without entering the pinch viewport.
        if (box.top + window.scrollY > window.innerHeight) return;
        const top = viewport.offsetTop;
        const bottom = top + viewport.height;
        if (box.top >= top + 8 && box.top < bottom - 8) return;
        const delta = box.top - (top + viewport.height * 0.55);
        window.scrollBy({ top: delta, behavior: 'instant' });
      }, 200);
    }

    function markCurrent() {
      const active = currentSection();
      currentLocation = active ? active.id : null;
      const next = contentsButtons.get(currentLocation) || null;
      if (next !== currentButton) {
        if (currentButton) currentButton.removeAttribute('aria-current');
        if (next) next.setAttribute('aria-current', 'location');
        currentButton = next;
      }
      updateLocus();
    }

    function centerCurrentContents(surface) {
      if (!surface || !surface.open || openName !== 'contents') return;
      const contents = surface.querySelector('[data-reader-contents]');
      const current = contents && contents.querySelector('[aria-current="location"]');
      const scroller = contents && contents.closest('.surface-body');
      if (!contents || !current || !scroller || !current.isConnected) return;
      const row = current.getBoundingClientRect();
      const viewport = scroller.getBoundingClientRect();
      const wanted = scroller.scrollTop + row.top - viewport.top -
        Math.max(0, (scroller.clientHeight - row.height) / 2);
      scroller.scrollTop = Math.max(0, Math.min(wanted,
        scroller.scrollHeight - scroller.clientHeight));
    }

    function scheduleMark() {
      if (updateQueued) return;
      updateQueued = true;
      requestAnimationFrame(function () {
        updateQueued = false;
        markCurrent();
      });
    }

    function close(options) {
      if (!openName) return;
      const closeOptions = options || {};
      const name = openName;
      const surface = surfaces.get(name);
      const button = actions.get(name);
      const restoreTo = invoker;
      const restoreY = preservedY;
      const restoreLocation = preservedLocation;
      const restoreScroll = closeOptions.restoreScroll !== false;
      openName = null;
      invoker = null;
      if (surface && surface.open) surface.close();
      if (button) button.setAttribute('aria-expanded', 'false');
      if (restoreScroll) {
        window.scrollTo({ top: restoreY, behavior: 'auto' });
        currentLocation = restoreLocation;
        markCurrent();
      }
      if (closeOptions.restoreFocus !== false && restoreTo) {
        restoreTo.focus({ preventScroll: true });
      }
      if (typeof held.onClose === 'function') held.onClose(name);
    }

    // Every surface is modal: the page behind it is inert, focus is contained,
    // and Escape returns focus to the invoker. None opens on its own.
    function open(name, button) {
      const surface = surfaces.get(name);
      if (!surface) return;
      // A command inside a surface returns to that surface's visible invoker.
      const returnTo = openName && button && surfaces.get(openName).contains(button)
        ? invoker : button;
      if (openName) close({ restoreFocus: false, restoreScroll: false });
      markCurrent();
      preservedY = window.scrollY;
      preservedLocation = currentLocation;
      invoker = returnTo || actions.get(name) || null;
      if (typeof held.beforeOpen === 'function') held.beforeOpen(name);
      if (name === 'details') syncSiteContext();
      openName = name;
      const action = actions.get(name);
      if (action) action.setAttribute('aria-expanded', 'true');
      surface.showModal();
      const first = focusable(surface);
      if (first) first.focus({ preventScroll: true });
      if (name === 'contents') centerCurrentContents(surface);
      if (typeof held.onOpen === 'function') held.onOpen(name);
    }

    function setContents(items) {
      sections = (items || []).filter(function (item) {
        return item && item.id && item.element;
      });
      loci = Array.from(reading.querySelectorAll('[data-reader-locus-major]')).map(function (element) {
        return {
          element: element,
          major: element.dataset.readerLocusMajor,
          unit: element.dataset.readerLocusUnit || null
        };
      });
      const contents = shell.querySelector('[data-reader-contents]');
      if (!contents) return;
      const list = document.createDocumentFragment();
      contentsButtons.clear();
      currentButton = null;
      let currentGroup = null;
      sections.forEach(function (item, index) {
        const group = item.group || 'Proper of the Mass';
        if (group !== currentGroup) {
          currentGroup = group;
          const division = document.createElement('p');
          division.className = 'contents-division';
          division.textContent = group;
          list.appendChild(division);
        }
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.readerLocation = item.id;
        button.dataset.ordinal = String(index + 1).padStart(2, '0');
        button.textContent = item.label;
        if (item.landmark) button.dataset.landmark = 'true';
        button.addEventListener('click', function () {
          close({ restoreScroll: false, restoreFocus: false });
          item.element.scrollIntoView({ block: 'start', behavior: 'auto' });
          revealAtVisualZoom(item.element);
          item.element.focus({ preventScroll: true });
          currentLocation = item.id;
          markCurrent();
          // The controller owns the URL: a jump is a semantic location it may record.
          if (typeof held.onContentsJump === 'function') held.onContentsJump(item.id);
        });
        list.appendChild(button);
        contentsButtons.set(item.id, button);
      });
      contents.replaceChildren(list);
      markCurrent();
      syncSiteContext();
    }

    actions.forEach(function (button, name) {
      button.addEventListener('click', function () { open(name, button); });
    });
    surfaces.forEach(function (surface) {
      surface.addEventListener('keydown', function (event) {
        if (openName !== surface.dataset.readerSurface || event.key !== 'Tab') return;
        const stops = visibleTabStops(surface);
        if (!stops.length) return;
        const first = stops[0];
        const last = stops[stops.length - 1];
        if (event.shiftKey && (document.activeElement === first ||
            !surface.contains(document.activeElement))) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && (document.activeElement === last ||
            !surface.contains(document.activeElement))) {
          event.preventDefault();
          first.focus();
        }
      });
      surface.querySelectorAll('[data-reader-close]').forEach(function (button) {
        button.addEventListener('click', function () { close(); });
      });
      surface.addEventListener('cancel', function (event) {
        event.preventDefault();
        close();
      });
    });
    // The skip link names no reader address.
    document.addEventListener('click', function (event) {
      if (!event.target.closest?.('.skip-link')) return;
      event.preventDefault();
      reading.focus({ preventScroll: true });
      reading.scrollIntoView();
    });
    window.addEventListener('scroll', scheduleMark, { passive: true });
    window.addEventListener('resize', scheduleMark);

    return Object.freeze({
      open: open,
      close: close,
      setContents: setContents,
      currentLocation: function () { return currentLocation; },
      captureSemanticLocation: captureSemanticLocation,
      restoreSemanticLocation: restoreSemanticLocation,
      readingLine: readingLine,
      openSurface: function () { return openName; },
      refreshLocation: function () {
        markCurrent();
        preservedY = window.scrollY;
        preservedLocation = currentLocation;
      }
    });
  }

  root.TriptychReaderShell = Object.freeze({ create: create,
    renderProperChoice: function (input) {
      return root.TriptychSourceChoiceControls.renderProperChoice(input);
    },
    attachOtherReadings: function (input) {
      return root.TriptychSourceChoiceControls.attachOtherReadings(input);
    },
    properChoiceRemovals: function (state, updates, removals) {
      return root.TriptychSourceChoiceControls.properChoiceRemovals(state, updates, removals);
    } });
}(typeof globalThis !== 'undefined' ? globalThis : window));
