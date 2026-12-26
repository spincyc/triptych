/* Joins a memorial's readings to those of the weekday it falls on.

   The weekday's readings are read on a memorial, except where the memorial has
   proper ones (Ordo lectionum Missae, Praenotanda 82-83). The data says which
   those are; the date says which weekday it is. Nothing here holds a text. */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyMemorialReadings = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const WEEKDAY = 'weekday';
  const MEMORIAL = 'memorial';
  // A psalm goes with the reading before it, an acclamation with its Gospel.
  const GROUPS = [
    ['First Reading', 'Responsorial Psalm'],
    ['Gospel Acclamation', 'Verse Before the Gospel', 'Gospel'],
  ];
  // Any note after the name: `Gospel (shorter form)`, `Gospel (ad libitum)`.
  const VARIANT = / \([^)]*\)$/;

  function groupOf(name) {
    const base = String(name).replace(VARIANT, '');
    return GROUPS.findIndex(function (group) { return group.includes(base); });
  }

  // The one certain weekday this branch of the day puts behind the memorial.
  function weekdayKey(input) {
    const mass = input.mass;
    const branch = input.branch;
    if (!mass || !mass.memorial_readings || !branch) return null;
    const found = (branch.candidates || []).filter(function (one) {
      return one.certain && one.nature === 'weekday' && one.key !== mass.key;
    });
    return found.length === 1 ? found[0].key : null;
  }

  // Returns the rows to print in order, each with the Mass that owns it, or null
  // when there is no weekday to join and the memorial's own rows must stand.
  // `choice` is 'weekday' (the default) or 'memorial'.
  function join(input) {
    const mass = input.mass;
    const weekday = input.weekday;
    const ruling = mass && mass.memorial_readings;
    if (!ruling || !weekday || !Array.isArray(mass.propers) || !Array.isArray(weekday.propers)) return null;
    const own = GROUPS.map(function (_group, index) {
      return mass.propers.filter(function (one) { return groupOf(one.name) === index; });
    });
    const day = GROUPS.map(function (_group, index) {
      return weekday.propers.filter(function (one) { return groupOf(one.name) === index; });
    });
    // A weekday whose readings are not held must not empty the page.
    if (!day.every(function (rows) { return rows.length; })) return null;
    const choice = input.choice === MEMORIAL ? MEMORIAL : WEEKDAY;
    const groups = GROUPS.map(function (group, index) {
      const required = group.some(function (slot) { return ruling.keep.includes(slot); });
      const memorial = own[index].length && (required || choice === MEMORIAL);
      // The saint's other readings are a choice only where some are held.
      const offers = !required && own[index].length > 0;
      return { required: required, offers: offers, from: memorial ? MEMORIAL : WEEKDAY, owner: memorial ? mass.key : weekday.key,
        rows: memorial ? own[index] : day[index] };
    });
    return {
      choice: choice,
      alternative: groups.some(function (group) { return group.offers; }),
      locus: ruling.locus,
      groups: groups,
      rows: groups.flatMap(function (group) {
        return group.rows.map(function (proper) {
          return { proper: proper, owner: group.owner, from: group.from, required: group.required };
        });
      }),
    };
  }

  // The weekday's rules for its readings ("in Year A this Gospel"), as rules of
  // the memorial's Mass, for as many of those readings as it takes.
  function rulesOf(weekday, readings, key) {
    const taken = readings.filter(function (row) { return row.source_path_relation && row.appointment_identity; });
    const place = function (at) { return JSON.stringify([at.form_id, at.proper, at.occurrence]); };
    const places = new Set(taken.map(function (row) { return place(row.appointment_identity); }));
    return (weekday.proper_source_paths || []).filter(function (rule) {
      return taken.some(function (row) { return row.source_path_relation === rule.id; });
    }).map(function (rule) {
      return Object.assign({}, rule, { paths: rule.paths.map(function (path) {
        const members = path.members.filter(function (one) { return places.has(place(one.appointment)); });
        const groups = new Set(taken.filter(function (row) {
          return members.some(function (one) { return place(one.appointment) === place(row.appointment_identity); });
        }).map(function (row) { return (row.ordinary_disposition || {}).group; }));
        return Object.assign({}, path, {
          choices: Object.fromEntries(Object.entries(path.choices).filter(function (one) { return groups.has(one[0]); })),
          members: members.map(function (one) {
            return Object.assign({}, one, { appointment: Object.assign({}, one.appointment, { mass: key }) });
          }),
        });
      }) });
    });
  }

  // The memorial's Mass with the joined readings in their place, for the
  // assembler. Each reading row names its Mass in `reading_of`. The Mass given is
  // not changed, and comes back as it is when there is nothing to join.
  function view(input) {
    const joined = join(input);
    const mass = input.mass;
    if (!joined) return mass;
    const readings = joined.rows.map(function (row) {
      const ruled = row.from === WEEKDAY && row.proper.source_path_relation && row.proper.appointment_identity;
      return Object.assign({}, row.proper, { form: '', form_id: 'main', reading_of: row.owner },
        ruled ? { appointment_identity: Object.assign({}, ruled, { mass: mass.key }) } : {});
    });
    const rules = rulesOf(input.weekday, readings, mass.key);
    const others = mass.propers.filter(function (one) { return groupOf(one.name) < 0; });
    const held = mass.propers.findIndex(function (one) { return groupOf(one.name) >= 0; });
    const collect = others.findIndex(function (one) { return one.name === 'Collect'; });
    const at = held >= 0
      ? mass.propers.slice(0, held).filter(function (one) { return groupOf(one.name) < 0; }).length
      : collect + 1;
    return Object.assign({}, mass, {
      propers: others.slice(0, at).concat(readings, others.slice(at)), joined_readings: joined,
    }, rules.length ? { proper_source_paths: (mass.proper_source_paths || []).concat(rules) } : {});
  }

  // A day's structure with every memorial said on it joined to its weekday. The
  // weekday is displaced, so its body is not among the day's first loads:
  // `hydrate` (reader-proper-payload.js) fetches it into an indexed structure.
  // The structure given is shared between days, and is left without the join.
  async function prepare(input) {
    const structure = input.structure;
    const masses = new Map(((structure && structure.masses) || []).map(function (one) { return [one.key, one]; }));
    const wanted = new Map();
    ((input.derived && input.derived.options) || []).forEach(function (branch) {
      (branch.readable || []).forEach(function (one) {
        const key = one.state !== 'displaced' && weekdayKey({ mass: masses.get(one.key), branch: branch });
        if (key && masses.has(key)) wanted.set(one.key, key);
      });
    });
    if (!wanted.size) return structure;
    if (structure.reader_index === true) {
      await input.hydrate({ structure: structure, roots: Array.from(wanted.values()), load: input.load });
      structure.masses.forEach(function (one) { masses.set(one.key, one); });
    }
    return Object.assign({}, structure, { masses: structure.masses.map(function (mass) {
      return wanted.has(mass.key)
        ? view({ mass: mass, weekday: masses.get(wanted.get(mass.key)), choice: input.choice }) : mass;
    }) });
  }

  // The choice as a control before the first reading it can change, where the
  // saint has other readings to offer. `onChoose` receives 'weekday' or 'memorial'.
  function attach(input) {
    const joined = input.mass && input.mass.joined_readings;
    if (!joined || !joined.alternative) return null;
    const T = input.T;
    const box = T.el('div', 'reader-inline-control memorial-readings');
    const label = T.el('label', null, 'Readings ');
    const picker = T.el('select');
    [[WEEKDAY, 'Of the weekday (ordinarily read)'], [MEMORIAL, 'Suggested for the saint']].forEach(function (row) {
      const option = T.el('option', null, row[1]);
      option.value = row[0];
      picker.appendChild(option);
    });
    picker.value = joined.choice;
    picker.addEventListener('change', function () { input.onChoose(picker.value); });
    label.appendChild(picker);
    box.appendChild(label);
    if (joined.locus) box.appendChild(T.el('p', 'composed-note', joined.locus));
    // A reading printed with alternatives is a choice event, known by its id.
    const names = GROUPS[joined.groups.findIndex(function (group) { return group.offers; })];
    const events = names.map(function (name) { return '/' + name.toLowerCase().replace(/ /g, '-'); });
    const first = Array.from(input.root.querySelectorAll('[data-reader-locus-unit],[data-semantic-event-id]')).find(function (one) {
      const id = String(one.dataset.semanticEventId || '');
      return names.includes(String(one.dataset.readerLocusUnit || '').replace(VARIANT, '')) ||
        id.startsWith('proper-choice/') && events.some(function (end) { return id.endsWith(end); });
    });
    if (first) first.before(box);
    else input.root.appendChild(box);
    return box;
  }

  return Object.freeze({ WEEKDAY: WEEKDAY, MEMORIAL: MEMORIAL, groupOf: groupOf, weekdayKey: weekdayKey,
    join: join, view: view, prepare: prepare, attach: attach });
}));
