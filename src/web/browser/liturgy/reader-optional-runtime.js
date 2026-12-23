/* Load presentation dependencies only when validated reader state uses them. */
'use strict';

(function (root) {
  const doc = root.document;
  const source = new URL('day.js', doc.currentScript.src).href;
  let pending = null;

  function loadOrdinary() {
    if (root.TriptychOrdinaryRenderer) return Promise.resolve(root.TriptychOrdinaryRenderer);
    if (pending) return pending;
    pending = new Promise(function (resolve, reject) {
      const script = doc.createElement('script');
      script.src = source;
      script.onload = function () {
        if (root.TriptychOrdinaryRenderer) resolve(root.TriptychOrdinaryRenderer);
        else { pending = null; script.remove(); reject(new Error('The Ordinary presenter did not initialize')); }
      };
      script.onerror = function () {
        pending = null;
        script.remove();
        reject(new Error('The Ordinary presenter could not be loaded'));
      };
      doc.head.appendChild(script);
    });
    return pending;
  }

  // Each entrance has its own Compare assembler; both share the rest.
  const entrance = doc.querySelector('[data-reader-shell]').dataset.entrance;
  const COMPARE = entrance === 'propers'
    ? ['propers-compare.js', 'TriptychPropersCompare', 'present']
    : ['day-compare.js', 'TriptychDayCompare', 'present'];
  const modules = {
    compare: [
      COMPARE,
      ['reader-comparison.js', 'LiturgyReaderComparison', 'compare'],
      ['reader-compare-view.js', 'LiturgyReaderCompareView', 'render']
    ],
    study: [['reader-study-view.js', 'LiturgyReaderStudyView', 'attach']]
  };
  const pendingModules = new Map();

  function request(tag, file, settle) {
    const node = doc.createElement(tag);
    const url = new URL(file, source).href;
    function fail(problem) {
      pendingModules.delete(file);
      node.remove();
      settle(new Error(file + problem));
    }
    node.onload = function () { settle(null, fail); };
    node.onerror = function () { fail(' could not be loaded'); };
    if (tag === 'script') node.src = url;
    else { node.rel = 'stylesheet'; node.href = url; }
    return node;
  }

  function loadModule(descriptor) {
    const [file, name, method] = descriptor;
    function initialized() { return root[name] && typeof root[name][method] === 'function'; }
    if (initialized()) return Promise.resolve(root[name]);
    if (pendingModules.has(file)) return pendingModules.get(file);
    const promise = new Promise(function (resolve, reject) {
      doc.head.appendChild(request('script', file, function (error, fail) {
        if (error) reject(error);
        else if (initialized()) resolve(root[name]);
        else fail(' did not initialize');
      }));
    });
    pendingModules.set(file, promise);
    return promise;
  }

  // A mode's own sheet goes before the shared sheets that adjust it.
  function loadStyle(mode) {
    const file = 'reader-' + mode + '-view.css';
    const next = doc.querySelector('link[href="reader-share-print.css"]');
    if (!next || doc.querySelector('link[href$="' + file + '"]')) {
      return pendingModules.get(file) || Promise.resolve();
    }
    const promise = new Promise(function (resolve, reject) {
      next.before(request('link', file, function (error) { if (error) reject(error); else resolve(); }));
    });
    pendingModules.set(file, promise);
    return promise;
  }

  function forState(state) {
    const selected = modules[state.requestedMode];
    const ordinary = state.options.ordinary ? loadOrdinary() : Promise.resolve(null);
    if (!selected) return ordinary;
    return Promise.all([ordinary, loadStyle(state.requestedMode)].concat(selected.map(loadModule)))
      .then(function (loaded) { return loaded[0]; });
  }

  function compare() { return loadModule(COMPARE); }

  /** Compare's form comes to life the first time Compare is chosen. */
  function bindCompare(controls) {
    const button = doc.querySelector('[data-mode="compare"]');
    const setup = doc.getElementById('compare-setup');
    if (!button || !setup) return;
    const note = doc.getElementById('compare-setup-note');
    const words = note.textContent;
    let state = 'idle';
    setup.addEventListener('submit', function (event) { event.preventDefault(); });
    button.addEventListener('click', function () {
      if (state !== 'idle') return;
      state = 'loading';
      setup.hidden = false;
      note.textContent = 'Loading…';
      compare().then(function (api) {
        state = 'bound';
        note.textContent = words;
        api.bindControls(controls);
        if (button.getClientRects().length) button.click();
      }, function () {
        state = 'idle';
        note.textContent = 'Compare did not load. Check the connection, then choose it again.';
      });
    });
  }

  root.TriptychReaderOptionalRuntime = Object.freeze({ loadOrdinary: loadOrdinary, forState: forState,
    compare: compare, bindCompare: bindCompare });
}(window));
