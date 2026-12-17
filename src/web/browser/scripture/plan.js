/* ===========================================================================
 * The plan's front door — what it is, its three tracks, and what it omits
 * ===========================================================================
 *
 * This page reads no scripture and fetches no chapter. It exists because
 * choosing a depth is a different act from reading at one, and because the
 * plan's account of its own omissions needs somewhere it is the subject rather
 * than an aside beneath a passage.
 *
 * A track is entered at ./track.html, which is where every reading lives.
 * Links from here carry the query string forward, so ?data= and ?plan= survive
 * the crossing.
 *
 * The page also honours the addresses the earlier single-page reader published:
 * a hash naming a reading or a tier is forwarded to the track page unchanged,
 * so nothing anyone bookmarked stops working.
 * ======================================================================== */

'use strict';

(function () {
  const T = window.Triptych;
  const P = window.ScripturePlan;
  const es = T.spanish;

  const content = document.getElementById('reading');
  const planBody = document.getElementById('plan-body') || content;
  const lede = document.getElementById('plan-lede');
  let printReady = false;
  T.bindPrint({
    root: content,
    host: document.querySelector('.page-header'),
    label: es ? 'Imprimir el resumen del plan' : 'Print plan overview',
    ready: () => printReady
  });

  const SEARCH = window.location.search;

  function trackHref(hash) {
    return 'track.html' + SEARCH + (hash || '');
  }

  /* ------------------------------------------------------------------------
   * The addresses the single-page reader used
   *
   * It answered at this file with #tier=…&reading=…&bible=…. Those links are in
   * the wild; they now name a place on the track page, and are forwarded there
   * rather than quietly landing on a page that ignores them. `replace` keeps
   * the dead address out of the reader's history.
   * --------------------------------------------------------------------- */

  const arriving = T.readHash();
  if (arriving.get('reading') || arriving.get('tier') || arriving.get('period')) {
    window.location.replace(trackHref(window.location.hash));
    return;
  }

  /* ------------------------------------------------------------------------
   * Rendering
   * --------------------------------------------------------------------- */

  function link(text, href, className) {
    const anchor = T.el('a', className || null, text);
    anchor.href = href;
    return anchor;
  }

  function wrapTable(table) {
    const box = T.el('div', 'table-scroll');
    box.tabIndex = 0;
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', table.firstChild.textContent);
    box.appendChild(table);
    return box;
  }

  function resumeCard(plan) {
    const saved = P.lastPlace();
    if (!saved) return null;
    const offered = P.tiers(plan);
    if (offered.indexOf(saved.tier) < 0) return null;
    const view = P.track(plan, saved.tier);
    const entry = P.entryAt(view, saved.readingKey);
    if (!entry) return null;

    const card = T.el('section', 'resume-card');
    const resume = es ? 'Continuar donde se dejó la lectura' : 'Continue where you left off';
    card.setAttribute('aria-label', resume);
    card.appendChild(T.el('p', 'resume-label', resume));

    const line = T.el('p', 'resume-title');
    line.appendChild(link(
      (es ? 'Lectura ' : 'Reading ') + entry.index + (es ? ' de ' : ' of ') + view.count + ' — ' + entry.title,
      trackHref('#tier=' + encodeURIComponent(view.tier) + '&reading=' + encodeURIComponent(entry.key)),
      'resume-link'
    ));
    card.appendChild(line);

    const bits = [entry.reference, P.trackPhrase(view, { capitalize: true })];
    const done = P.readCount(view);
    if (done > 0) bits.push(P.progress(done, view.count));
    card.appendChild(T.el('p', 'resume-meta', bits.filter(Boolean).join(' · ')));
    return card;
  }

  // One table rather than three cards and a table beside them. The figures
  // were already tabular; the prose around them repeated what the columns
  // say, so the columns are what remain.
  function trackTable(views) {
    const table = T.el('table', 'nesting tracks');
    const caption = T.el('caption', 'nesting-caption',
      es ? 'Cada nivel incluye todas las lecturas del anterior.' :
      'Each track contains the one above it entire.');
    table.appendChild(caption);

    const head = T.el('thead');
    const headRow = T.el('tr');
    const columns = es
      ? ['Nivel', 'Lecturas', 'Nuevas', 'Capítulos', 'Libros', 'Una lectura al día']
      : ['Track', 'Readings', 'New here', 'Chapters', 'Books', 'A reading a day'];
    for (const label of columns) {
      const cell = T.el('th', null, label);
      cell.setAttribute('scope', 'col');
      headRow.appendChild(cell);
    }
    head.appendChild(headRow);
    table.appendChild(head);

    const body = T.el('tbody');
    let previous = 0;
    for (const view of views) {
      const row = T.el('tr');
      const name = T.el('th', 'track-name');
      name.setAttribute('scope', 'row');
      name.appendChild(link(
        view.label,
        trackHref('#tier=' + encodeURIComponent(view.tier)),
        'track-link'
      ));
      row.appendChild(name);
      row.appendChild(T.el('td', null, String(view.count)));
      row.appendChild(T.el('td', null, String(view.count - previous)));
      row.appendChild(T.el('td', null, String(view.chapters)));
      row.appendChild(T.el('td', null, String(view.books)));
      row.appendChild(T.el('td', null, P.pacing(view.count)[0].takes));
      body.appendChild(row);
      previous = view.count;
    }
    table.appendChild(body);
    return wrapTable(table);
  }

  function periodTable(plan, views) {
    const table = T.el('table', 'nesting');
    const caption = T.el('caption', 'nesting-caption',
      es ? 'Los doce períodos son los mismos en todos los niveles. Varía la cantidad de lecturas de cada período.' :
      'The twelve periods are the same twelve at every depth. Only how closely ' +
      'each is read changes.');
    table.appendChild(caption);

    const head = T.el('thead');
    const headRow = T.el('tr');
    const first = T.el('th', null, es ? 'Período' : 'Period');
    first.setAttribute('scope', 'col');
    headRow.appendChild(first);
    for (const view of views) {
      const cell = T.el('th', null, view.label);
      cell.setAttribute('scope', 'col');
      headRow.appendChild(cell);
    }
    head.appendChild(headRow);
    table.appendChild(head);

    const widest = views[views.length - 1];
    const body = T.el('tbody');
    for (const period of widest.periods) {
      const row = T.el('tr');
      const name = T.el('th', null, period.label);
      name.setAttribute('scope', 'row');
      row.appendChild(name);
      for (const view of views) {
        const held = P.periodAt(view, period.key);
        row.appendChild(T.el('td', null, held ? String(held.readings.length) : '—'));
      }
      body.appendChild(row);
    }

    const totals = T.el('tr', 'nesting-total');
    const label = T.el('th', null, es ? 'Todos los períodos' : 'All periods');
    label.setAttribute('scope', 'row');
    totals.appendChild(label);
    for (const view of views) totals.appendChild(T.el('td', null, String(view.count)));
    body.appendChild(totals);

    table.appendChild(body);
    return wrapTable(table);
  }

  function section(id, title) {
    const node = T.el('section', 'plan-block');
    const heading = T.el('h2', 'plan-title', title);
    heading.id = id;
    node.appendChild(heading);
    node.setAttribute('aria-labelledby', id);
    return node;
  }

  function render(plan) {
    const views = P.tiers(plan).map((tier) => P.track(plan, tier));
    T.clear(planBody);

    const rawLede = plan.plan ? String(plan.plan).trim() : '';
    const strippedLede = rawLede.replace(
      /^(?:The Story of Salvation|La historia de la salvación)\s*(?:[:—–-]\s*|$)/i, '');
    lede.textContent = strippedLede
      ? strippedLede.charAt(0).toUpperCase() + strippedLede.slice(1)
      : es ? 'Una lectura abreviada de la historia de la salvación en tres niveles.'
        : 'An abridged reading of the story of salvation, at three depths.';

    const resume = resumeCard(plan);
    if (resume) planBody.appendChild(resume);

    const tracks = section('tracks', es ? 'Tres niveles, una historia' : 'Three tracks, one story');
    tracks.appendChild(T.el('p', 'plan-lead',
      es ? 'En los niveles más breves se lee la misma historia en menos sesiones, con el texto bíblico íntegro de cada pasaje.' :
      'The shorter tracks are not summaries of the longer ones: they are the ' +
      'same story told with fewer sittings.'));
    tracks.appendChild(trackTable(views));
    planBody.appendChild(tracks);

    const periods = section('periods', es ? 'Los doce períodos' : 'The twelve periods');
    periods.appendChild(T.el('p', 'plan-lead',
      es ? 'Los tres niveles recorren los doce períodos.' : 'Every track walks all twelve.'));
    periods.appendChild(periodTable(plan, views));
    planBody.appendChild(periods);

    if (plan.omissions) {
      const cost = section('omissions', es ? 'Qué omite este plan' : 'What this plan does not read');
      cost.appendChild(T.el('p', 'plan-lead',
        es ? 'Para entender el alcance de esta selección conviene saber desde el principio qué libros y pasajes quedan fuera.' :
        'This account belongs at the front and not in a footnote. An ' +
        'abridgement is defined by what it drops, and a reader owed the story ' +
        'in order is also owed the bill for it.'));
      const fold = T.el('details', 'omissions-fold');
      fold.appendChild(T.el('summary', 'fold-summary',
        es ? 'Ver todas las omisiones del plan' : 'Read the full account of what this plan omits'));
      const foldBody = T.el('div', 'fold-body');
      foldBody.appendChild(P.prose(plan.omissions));
      fold.appendChild(foldBody);
      cost.appendChild(fold);
      planBody.appendChild(cost);
    }

    const text = section('text', es ? 'Texto y numeración' : 'Text and numbering');
    const facts = T.el('dl', 'facts');
    const widest = views[views.length - 1];
    const rows = es ? [
      ['Canon', plan.canon === 'catholic-73' ? 'Católico, 73 libros' : plan.canon || 'Sin especificar'],
      ['Referencias', plan.numbering === 'vulgate' ? 'Numeración de la Vulgata' : plan.numbering || 'Sin especificar'],
      ['Lecturas', widest.count + ' en total, en ' + widest.periods.length + ' períodos']
    ] : [
      ['Canon', T.titleCase(String(plan.canon || 'unstated'))],
      ['References', T.titleCase(String(plan.numbering || 'unstated')) + ' numbering'],
      ['Readings', widest.count + ' in all, over ' + widest.periods.length + ' periods']
    ];
    for (const [term, value] of rows) {
      facts.appendChild(T.el('dt', null, term));
      facts.appendChild(T.el('dd', null, value));
    }
    text.appendChild(facts);
    text.appendChild(T.el('p', 'plan-lead',
      es ? 'En cada nivel pueden elegir entre todas las traducciones disponibles. Cuando la numeración de la edición elegida difiere de la del plan, se indican ambas referencias. Es el caso de muchos salmos, cuya numeración varía entre la Vulgata y la tradición hebrea.' :
      'A track offers every translation the corpus carries, and states the ' +
      'reference again in that edition\'s own numbering wherever the two ' +
      'differ — the psalter is numbered one way in the Vulgate tradition and ' +
      'another in the Hebrew, and a reader who notices the disagreement is ' +
      'owed the reason rather than left to doubt one of them.'));
    planBody.appendChild(text);

    content.setAttribute('aria-busy', 'false');
    document.title = es ? 'La historia de la salvación · Triptych' : 'The Story of Salvation · Triptych';
    T.statusLine(
      (es ? 'La historia de la salvación en ' + views.length + ' niveles. ' :
        'The Story of Salvation, in ' + views.length + ' tracks: ') +
      views.map((view) => view.label + ', ' + view.count).join('; ') + '.'
    );
  }

  async function start() {
    content.setAttribute('aria-busy', 'true');
    const loaded = await P.load();
    T.doneBootstrapping();
    if (!loaded.ok) {
      lede.textContent = es ? 'No se pudo cargar el plan de lectura.' : 'The reading plan could not be loaded.';
      T.fail(loaded.message, planBody);
      content.setAttribute('aria-busy', 'false');
      return;
    }

    const problems = P.warnings(loaded.plan);
    if (problems.length) {
      T.showBanner(
        (es ? 'Hay discrepancias en el plan de lectura «' + P.id + '». ' :
          'The reading plan "' + P.id + '" does not agree with itself: ') +
        problems.join('; ') + '.'
      );
    }

    render(loaded.plan);
    printReady = true;
  }

  start();
}());
