/* Propers Study keeps the source-rendered Read text and adds local apparatus. */
'use strict';

(function (root, factory) {
  const api = factory(root);
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.TriptychPropersStudy = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root) {
  // Held from bindControls so each note can name the edition and Bible in use.
  let runtime = null;

  function attach(input) {
    const View = root.LiturgyReaderStudyView;
    if (!View || typeof View.attach !== 'function' ||
        typeof View.sourcesOf !== 'function') {
      throw new Error('Propers Study needs the shared source-adjacent apparatus');
    }
    if (!input || !input.result || input.result.entrance !== 'propers' ||
        input.result.calendarResult !== null) {
      throw new Error('Propers Study needs one date-independent adapter result');
    }
    return View.attach(Object.assign(View.sourcesOf(runtime), { result: input.result, fragment: input.fragment,
      contents: input.contents, locationPrefix: '' }));
  }

  function bindControls(input) {
    runtime = input.runtime;
    root.document.querySelectorAll('[data-mode="study"], [data-reader-action="study"]')
      .forEach(function (button) {
        button.addEventListener('click', function () {
          const current = input.runtime.normalized && input.runtime.normalized.state;
          if (!current || current.requestedMode === 'study') {
            input.readerShell.close();
            return;
          }
          const captured = input.readerShell.captureSemanticLocation();
          const location = current.requestedMode === 'compare'
            ? input.Compare.fromCompareLocation(captured, input.runtime.result)
            : input.ProperEvents.nearestProperLocation(captured, input.runtime.result);
          input.readerShell.close({ restoreFocus: false });
          input.navigate({ mode: 'study' }, input.Compare?.URL_KEYS, {
            location: location, focus: button.dataset.readerAction === 'study' ? 'study' : 'mode'
          });
        });
      });
  }

  function syncMode(mode) {
    const action = root.document.querySelector('[data-reader-action="study"]');
    if (action) action.setAttribute('aria-current', String(mode === 'study'));
  }

  return Object.freeze({ attach: attach, bindControls: bindControls, syncMode: syncMode });
}));
