/* Shared validated calendar-index and selected-Mass transport for every reader. */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyReaderProperPayload = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const CATALOG_SCHEMA = 'triptych-propers-read-catalog/v1';
  const MASS_SCHEMA = 'triptych-propers-read-mass/v1';
  const MASS_PACKS_SCHEMA = 'triptych-hash-packs/v1';
  const DEFAULT_PACK_BUCKETS = 128;
  const ID = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  const SHA = /^[a-f0-9]{64}$/;
  const DESCRIPTOR_KEYS = ['key', 'name', 'kind', 'season', 'date', 'listing', 'titles', 'coverage', 'forms'];
  const UTF8_ENCODER = typeof TextEncoder === 'function' ? new TextEncoder() : null;

  function fnv1a32(text) {
    const bytes = UTF8_ENCODER ? UTF8_ENCODER.encode(String(text)) : [];
    let h = 0x811c9dc5;
    for (let i = 0; i < bytes.length; i += 1) {
      h ^= bytes[i];
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    return h >>> 0;
  }

  function bucketName(key, buckets) {
    const width = Math.max(2, String(buckets - 1).length);
    return String(fnv1a32(key) % buckets).padStart(width, '0');
  }

  function validateMassPacks(calendar, packs) {
    const expectedPrefix = 'structure/propers/mass-packs/' + calendar + '/';
    if (!object(packs) ||
        !same(Object.keys(packs).sort(), ['buckets', 'prefix', 'schema', 'suffix']) ||
        packs.schema !== MASS_PACKS_SCHEMA ||
        !Number.isInteger(packs.buckets) || packs.buckets < 1 || packs.buckets > 1024 ||
        packs.prefix !== expectedPrefix ||
        packs.suffix !== '.json.gz') {
      fail('mass_packs descriptor is invalid');
    }
    return packs;
  }

  function packPath(calendar, key, packs) {
    return packs.prefix + bucketName(key, packs.buckets) + packs.suffix;
  }

  function object(value) {
    return value !== null && typeof value === 'object' && !Array.isArray(value);
  }
  function fail(message) { throw new Error('Proper read payload: ' + message); }
  function same(left, right) {
    if (Array.isArray(left) || Array.isArray(right)) {
      return Array.isArray(left) && Array.isArray(right) &&
        left.length === right.length && left.every(function (one, index) {
          return same(one, right[index]);
        });
    }
    if (object(left) || object(right)) {
      if (!object(left) || !object(right)) return false;
      const keys = Object.keys(left).sort();
      const other = Object.keys(right).sort();
      return same(keys, other) && keys.every(function (key) {
        return same(left[key], right[key]);
      });
    }
    return left === right;
  }
  function descriptorOf(mass) {
    return {
      key: mass.key, name: mass.name, kind: mass.kind,
      season: mass.season ?? null, date: mass.date ?? null,
      listing: mass.listing ?? null, titles: mass.titles ?? null,
      coverage: mass.coverage,
      forms: (mass.forms || []).map(function (form) {
        return { id: form.id, name: form.name, ordinal: form.ordinal };
      })
    };
  }

  // These are source addresses, not a second calendar or choice resolver. Walk
  // every offered branch/option so leaving a coequal choice open loses no text.
  const REFERENCE_KEYS = new Set(['key', 'mass', 'of', 'source_key', 'host',
    'companion', 'takes_from', 'taken_from', 'common_from']);
  function references(value, known) {
    const found = new Set();
    function visit(one, field) {
      if (typeof one === 'string') {
        if (REFERENCE_KEYS.has(field) && known.has(one)) found.add(one);
      } else if (Array.isArray(one)) {
        if (['target', 'terminal_common'].includes(field) && known.has(one[0])) found.add(one[0]);
        one.forEach(function (child) { visit(child, field); });
      } else if (object(one)) {
        // Memorial Commons are consulted individually when the reader chooses a
        // prayer. Loading every permitted Common would fetch unrelated forms.
        if (field === 'memorial_prayer_sources') return;
        Object.entries(one).forEach(function (entry) { visit(entry[1], entry[0]); });
      }
    }
    visit(value, 'key');
    return Array.from(found);
  }

  // The Masses whose Gospel ends a Mass shown today, where the Order of Mass
  // names them in its own table. Commemorated Masses are already loaded.
  function lastGospelRoots(branch, explicit, ordinary) {
    const rule = ordinary && ordinary.ordinary_usage && ordinary.ordinary_usage.last_gospel;
    const shown = (branch.readable || []).map(function (one) { return one.key; }).concat(explicit || []);
    return (rule && rule.another || []).filter(function (row) { return shown.includes(row.mass); })
      .flatMap(function (row) {
        return row.gospel.mass || (branch.candidates || []).filter(function (one) {
          return one.nature === row.gospel.day;
        }).map(function (one) { return one.key; });
      }).map(function (key) { return { key: key }; });
  }

  function dayRoots(derived, explicit, orationOwner, ordinary) {
    return [explicit, orationOwner, (derived && derived.options || []).map(function (branch) {
      return { last_gospel: lastGospelRoots(branch, explicit, ordinary), winner: branch.winner, orations: branch.orations,
        // Displaced celebrations remain in the index for explanation. Their
        // bodies become necessary only when a request explicitly names them.
        readable: (branch.readable || []).filter(function (one) { return one.state !== 'displaced'; }) };
    })];
  }

  function indexedDescriptor(mass) {
    const result = Object.assign({}, mass);
    delete result.propers;
    delete result.payload;
    delete result.january_prayer_sources;
    delete result.off_date_chants;
    if (Array.isArray(result.forms)) result.forms = result.forms.map(function (form) {
      const descriptor = Object.assign({}, form);
      delete descriptor.propers;
      return descriptor;
    });
    return result;
  }

  // One request planner serves both async browser fetches and synchronous local
  // reads. Completed entries replace only their own descriptor; concurrent
  // selections can safely share the same growing, generation-bound structure.
  function* hydration(input) {
    const structure = input.structure;
    if (!structure || structure.reader_index !== true) return structure;
    if (structure.schema !== 'triptych-propers-structure/v1' ||
        !ID.test(structure.calendar || '') || !SHA.test(structure.generation || '') ||
        !Array.isArray(structure.masses)) fail('reader index identity is invalid');
    const packs = Object.prototype.hasOwnProperty.call(structure, 'mass_packs') &&
      structure.mass_packs !== undefined
      ? validateMassPacks(structure.calendar, structure.mass_packs)
      : null;
    const byKey = new Map();
    structure.masses.forEach(function (mass, index) {
      if (!object(mass) || !ID.test(mass.key || '') || byKey.has(mass.key) ||
          (!mass.payload && !Array.isArray(mass.propers))) {
        fail('reader index Mass identity is invalid or duplicated');
      }
      byKey.set(mass.key, index);
    });
    const seen = new Set();
    const loadedPacks = new Map();
    let pending = references(input.roots, byKey);
    while (pending.length) {
      const keys = pending.filter(function (key) { return !seen.has(key); });
      if (!keys.length) break;
      keys.forEach(function (key) { seen.add(key); });
      const requests = keys.filter(function (key) {
        return Boolean(structure.masses[byKey.get(key)].payload);
      }).map(function (key) {
        const descriptor = structure.masses[byKey.get(key)];
        const path = 'structure/propers/mass/' + structure.calendar + '/' + key + '.json';
        if (descriptor.payload !== path) fail('reader index Mass path disagrees with its identity');
        return { key: key, path: path, descriptor: descriptor };
      });
      let envelopes;
      if (packs && requests.length) {
        const packPaths = [];
        const seenPaths = new Set();
        requests.forEach(function (one) {
          const where = packPath(structure.calendar, one.key, packs);
          one.packPath = where;
          if (!loadedPacks.has(where) && !seenPaths.has(where)) {
            seenPaths.add(where);
            packPaths.push(where);
          }
        });
        if (packPaths.length) {
          const fetched = yield packPaths;
          packPaths.forEach(function (where, index) {
            const pack = fetched[index];
            if (!object(pack)) fail('Mass pack payload is not an object: ' + where);
            loadedPacks.set(where, pack);
          });
        }
        envelopes = requests.map(function (one) {
          const pack = loadedPacks.get(one.packPath);
          return object(pack) && Object.prototype.hasOwnProperty.call(pack, one.key)
            ? pack[one.key] : undefined;
        });
      } else {
        envelopes = requests.length ? yield requests.map(function (one) { return one.path; }) : [];
      }
      requests.forEach(function (one, index) {
        const envelope = envelopes[index];
        if (!object(envelope) || envelope.schema !== MASS_SCHEMA ||
            envelope.calendar !== structure.calendar || envelope.generation !== structure.generation ||
            !object(envelope.mass) || !Array.isArray(envelope.mass.propers) ||
            !same(indexedDescriptor(envelope.mass), indexedDescriptor(one.descriptor))) {
          fail('Mass envelope disagrees with its reader index descriptor: ' + one.key);
        }
      });
      requests.forEach(function (one, index) {
        structure.masses[byKey.get(one.key)] = envelopes[index].mass;
      });
      pending = references(keys.map(function (key) { return structure.masses[byKey.get(key)]; }), byKey);
    }
    return structure;
  }

  async function hydrate(input) {
    const plan = hydration(input);
    let step = plan.next();
    while (!step.done) step = plan.next(await Promise.all(step.value.map(input.load)));
    return step.value;
  }

  function hydrateSync(input) {
    const plan = hydration(input);
    let step = plan.next();
    while (!step.done) step = plan.next(step.value.map(input.load));
    return step.value;
  }

  function indexPath(calendar, row) {
    const expectedPlain = 'structure/propers/reader/' + calendar + '.json';
    const expectedGz = expectedPlain + '.gz';
    if (!ID.test(calendar || '') || !object(row) || row.id !== calendar ||
        row.reader_index !== true ||
        (row.reader_file !== expectedPlain && row.reader_file !== expectedGz)) {
      fail('the index row has no matching reader file');
    }
    return row.reader_file;
  }

  function structurePath(calendar, row) {
    if (!ID.test(calendar || '')) fail('calendar identity is invalid');
    const plain = 'structure/propers/' + calendar + '.json';
    const gz = plain + '.gz';
    if (object(row) && row.id === calendar && row.structure_file !== undefined) {
      if (row.structure_file !== plain && row.structure_file !== gz) {
        fail('the index row has no matching structure file');
      }
      return row.structure_file;
    }
    return plain;
  }

  function searchPath(calendar, row) {
    if (!ID.test(calendar || '')) fail('calendar identity is invalid');
    const plain = 'structure/propers/search/' + calendar + '.json';
    const gz = plain + '.gz';
    if (object(row) && row.id === calendar && row.search_file !== undefined) {
      if (row.search_file !== plain && row.search_file !== gz) {
        fail('the index row has no matching search file');
      }
      return row.search_file;
    }
    return plain;
  }

  async function loadIndexed(input) {
    if (!object(input) || typeof input.load !== 'function' || !ID.test(input.calendar || '')) {
      fail('calendar and load callback are required');
    }
    const structure = await input.load(indexPath(input.calendar, input.indexRow));
    if (!structure || structure.calendar !== input.calendar || structure.reader_index !== true) {
      fail('the selected calendar has no matching reader index');
    }
    const rowPacks = input.indexRow && input.indexRow.read_payload &&
      input.indexRow.read_payload.mass_packs;
    if (rowPacks !== undefined && !same(structure.mass_packs, rowPacks)) {
      fail('reader index mass_packs disagrees with the index row');
    }
    return hydrate({ structure: structure, roots: input.roots, load: input.load });
  }

  function warm(load, path) {
    try {
      const pending = load(path);
      // A speculative failure is handled by the ordinary validated load path.
      pending.catch(function () {});
      return pending;
    } catch (_error) { return null; }
  }

  function warmDay(input) {
    const parsed = input.parsed;
    const present = parsed && parsed.present || [];
    const rows = input.index && input.index.missals;
    const row = (Array.isArray(rows) ? rows : []).find(function (one) {
      return one.id === input.missal;
    });
    if (row && row.reader_index) return warm(input.load, indexPath(input.missal, row));
    const catalogPlain = 'structure/propers/catalog/roman-1962.json';
    const catalogGz = catalogPlain + '.gz';
    if (input.missal !== 'roman-1962' || input.mode !== 'read' ||
        input.needsOrdinary || !row || !row.read_payload ||
        (row.read_payload.catalog !== catalogPlain && row.read_payload.catalog !== catalogGz) ||
        !parsed || !parsed.recognized || (parsed.duplicates || []).length ||
        parsed.recognized.why === '1' ||
        ['mass', 'form', 'territory', 'compare', 'peer-missal'].some(function (key) {
          return present.includes(key);
        })) return null;
    return warm(input.load, row.read_payload.catalog);
  }

  const HINTED_TYPES = ['seasonal', 'christological', 'marian', 'sanctoral',
    'requiem', 'votive', 'occasional-prayers'];

  function warmPropers(load, rawHash) {
    const params = new URLSearchParams(String(rawHash || '').replace(/^#/, ''));
    const keys = Array.from(params.keys());
    const allowed = new Set([
      'missal', 'type', 'mass', 'form', 'bible', 'orations', 'mode',
      'cycle', 'alternative', 'translation-witness', 'location'
    ]);
    if (params.get('missal') !== 'roman-1962' ||
        !HINTED_TYPES.includes(params.get('type')) ||
        !ID.test(params.get('mass') || '') ||
        (params.has('mode') && params.get('mode') !== 'read') ||
        keys.some(function (key) { return !allowed.has(key); }) ||
        new Set(keys).size !== keys.length) return null;
    return warm(load, 'structure/propers/reader/roman-1962.json.gz');
  }

  const HINTED_MISSALS = ['roman-1962', 'postconciliar', 'roman-pre-1955'];
  // Keys that change how a selection is shown, never which files it opens first.
  const PRESENTATION_KEYS = ['why', 'rubrics', 'sprinkling', 'low-mass-prayers', 'text-display', 'scripture-companion',
    'ordinary-lang', 'bible', 'orations', 'translation-witness', 'location', 'mode', 'ordinary'];

  // Hints only warm browser responses. The ordinary loaders remain responsible
  // for parsing, publication admission, selection validation and split fallback.
  function startupHints(input) {
    if (!object(input) || typeof input.rawHash !== 'string' ||
        typeof input.dataPath !== 'function' ||
        !['day', 'propers'].includes(input.entrance)) return [];
    const params = new URLSearchParams(input.rawHash.replace(/^#/, ''));
    const keys = Array.from(params.keys());
    const missal = params.get('missal');
    const mode = params.get('mode') || 'read';
    const allowed = PRESENTATION_KEYS.concat(input.entrance === 'day'
      ? ['date', 'missal'] : ['missal', 'type', 'mass', 'form', 'cycle', 'alternative']);
    if (keys.some(function (key) { return !allowed.includes(key); }) ||
        new Set(keys).size !== keys.length || !HINTED_MISSALS.includes(missal) ||
        !['read', 'missal'].includes(mode)) return [];
    const paths = ['bibles.json', 'structure/propers/index.json', 'structure/ordinary/index.json',
      'structure/propers/reader/' + missal + '.json.gz'];
    if (mode === 'missal' || params.get('ordinary') === '1') {
      paths.push('structure/ordinary/' + missal + '.json.gz');
    }
    if (input.entrance === 'day') {
      const date = params.get('date') || '';
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return [];
      const stamp = Date.parse(date + 'T00:00:00Z');
      if (Number.isNaN(stamp) || new Date(stamp).toISOString().slice(0, 10) !== date) return [];
      paths.push('structure/rubrics/index.json', 'structure/rubrics/' + missal + '.json',
        'structure/calendar/' + missal + '/' + date.slice(0, 4) + '.json.gz');
    } else {
      const mass = params.get('mass') || '';
      if (!HINTED_TYPES.includes(params.get('type')) ||
          mass.length > 128 || !ID.test(mass)) return [];
      paths.push('structure/propers/mass-packs/' + missal + '/' + bucketName(mass, DEFAULT_PACK_BUCKETS) + '.json.gz');
    }
    try {
      const urls = paths.map(function (path) { return new URL(input.dataPath(path), input.baseURI); });
      if (urls.some(function (url) {
        return !['http:', 'https:'].includes(url.protocol) ||
          url.origin !== input.origin || url.username || url.password;
      })) return [];
      return urls.map(function (url) { return url.href; });
    } catch (_error) { return []; }
  }

  // Explicit Latin avoids reimplementing effective language or witness choices.
  function framedRequest(parsed) {
    return object(parsed) && object(parsed.recognized) && parsed.recognized.orations === 'la' &&
      !(parsed.duplicates || []).length && !(parsed.unknown || []).length;
  }

  // A framed fast path needs one complete Mass and no second Mass's bodies.
  function selfContainedMass(mass) {
    if (!object(mass) || mass.takes_from || mass.common_from || mass.common_sets ||
        (mass.forms || []).length > 1) return false;
    const rows = (mass.propers || []).concat((mass.forms || []).flatMap(function (form) {
      return form.propers || [];
    }));
    return !rows.some(function (proper) {
      return proper && (proper.taken_from || proper.common_from);
    });
  }

  function framedMass(mass, parsed) {
    if (!selfContainedMass(mass) || !framedRequest(parsed)) return false;
    const forms = mass.forms || [];
    if ([mass].concat(forms).some(function (owner) {
      return owner.ordinary_frame && owner.ordinary_frame.applicability !== 'full';
    })) return false;
    return (mass.propers || []).every(function (proper) {
      return proper && proper.name !== 'Placeholder' && !proper.ordinary_disposition &&
        !Object.keys(proper.cycles || {}).length &&
        !Object.keys(proper.weekday_cycles || {}).length;
    });
  }

  async function load(input) {
    if (!object(input) || typeof input.load !== 'function' ||
        !ID.test(input.calendar || '') || !ID.test(input.massKey || '')) {
      fail('calendar, Mass key, and load callback are required');
    }
    const calendar = input.calendar;
    const key = input.massKey;
    const row = input.indexRow;
    const paths = row && row.read_payload;
    const catalogPlain = 'structure/propers/catalog/' + calendar + '.json';
    const catalogGz = catalogPlain + '.gz';
    const hasPacks = object(paths) && Object.prototype.hasOwnProperty.call(paths, 'mass_packs') &&
      paths.mass_packs !== undefined;
    const allowedKeys = hasPacks ? ['catalog', 'mass_packs', 'mass_prefix'] : ['catalog', 'mass_prefix'];
    if (!object(row) || row.id !== calendar || !object(paths) ||
        !same(Object.keys(paths).sort(), allowedKeys) ||
        (paths.catalog !== catalogPlain && paths.catalog !== catalogGz) ||
        paths.mass_prefix !== 'structure/propers/mass/' + calendar + '/') {
      fail('the index row has no matching bounded payload paths');
    }
    const packs = hasPacks ? validateMassPacks(calendar, paths.mass_packs) : null;
    const targetPath = packs ? packPath(calendar, key, packs) : paths.mass_prefix + key + '.json';
    const [catalog, loadedTarget] = await Promise.all([
      input.load(paths.catalog), input.load(targetPath)
    ]);
    const envelope = packs
      ? (object(loadedTarget) && Object.prototype.hasOwnProperty.call(loadedTarget, key)
          ? loadedTarget[key] : undefined)
      : loadedTarget;
    if (!object(catalog) || catalog.schema !== CATALOG_SCHEMA ||
        catalog.calendar !== calendar || !SHA.test(catalog.generation || '') ||
        !object(catalog.structure) || catalog.structure.calendar !== calendar ||
        Object.prototype.hasOwnProperty.call(catalog.structure, 'masses') ||
        !Array.isArray(catalog.masses) || !catalog.masses.length) {
      fail('catalog schema, calendar, generation, or structure is invalid');
    }
    const seen = new Set();
    catalog.masses.forEach(function (descriptor) {
      if (!object(descriptor) || !same(Object.keys(descriptor).sort(), DESCRIPTOR_KEYS.slice().sort()) ||
          !ID.test(descriptor.key || '') || seen.has(descriptor.key) ||
          typeof descriptor.name !== 'string' || !descriptor.name ||
          typeof descriptor.kind !== 'string' || !descriptor.kind ||
          (descriptor.listing !== null && !object(descriptor.listing)) ||
          (descriptor.titles !== null && !object(descriptor.titles)) ||
          !object(descriptor.coverage) || !Array.isArray(descriptor.forms) ||
          descriptor.forms.some(function (form) {
            return !object(form) || !same(Object.keys(form).sort(), ['id', 'name', 'ordinal']) ||
              !ID.test(form.id || '') || typeof form.name !== 'string' || !form.name ||
              !Number.isInteger(form.ordinal) || form.ordinal < 1;
          })) {
        fail('catalog Mass descriptor is malformed or duplicated');
      }
      seen.add(descriptor.key);
    });
    if (!seen.has(key)) fail('requested Mass is absent from the catalog');
    if (!object(envelope) || envelope.schema !== MASS_SCHEMA ||
        envelope.calendar !== calendar || envelope.generation !== catalog.generation ||
        !object(envelope.mass) || envelope.mass.key !== key ||
        !same(catalog.masses.find(function (one) { return one.key === key; }),
          descriptorOf(envelope.mass))) {
      fail('Mass envelope disagrees with the selected catalog descriptor');
    }
    return Object.assign({}, catalog.structure, {
      masses: catalog.masses.map(function (descriptor) {
        return descriptor.key === key ? envelope.mass : descriptor;
      })
    });
  }

  return Object.freeze({ load: load, hydrate: hydrate, hydrateSync: hydrateSync,
    loadIndexed: loadIndexed, indexPath: indexPath, structurePath: structurePath, searchPath: searchPath,
    bucketName: bucketName, dayRoots: dayRoots, references: references,
    warmDay: warmDay, warmPropers: warmPropers,
    DEFAULT_PACK_BUCKETS: DEFAULT_PACK_BUCKETS, startupHints: startupHints, selfContainedMass: selfContainedMass, framedRequest: framedRequest, framedMass: framedMass,
    CATALOG_SCHEMA: CATALOG_SCHEMA, MASS_SCHEMA: MASS_SCHEMA, MASS_PACKS_SCHEMA: MASS_PACKS_SCHEMA });
}));

(function (root) {
  const doc = root.document;
  const browser = root.Triptych;
  if (!doc || !doc.head || typeof doc.querySelector !== 'function' || !browser ||
      typeof browser.dataPath !== 'function' || !root.LiturgyReaderProperPayload) return;
  const shell = doc.querySelector('[data-reader-shell][data-entrance]');
  if (!shell) return;
  const urls = root.LiturgyReaderProperPayload.startupHints({
    entrance: shell.getAttribute('data-entrance'), rawHash: root.location.hash,
    dataPath: browser.dataPath, baseURI: doc.baseURI, origin: root.location.origin
  });
  urls.forEach(function (url) {
    try {
      const present = Array.from(doc.head.querySelectorAll('link[rel="preload"][as="fetch"]'))
        .some(function (link) { return link.href === url && link.crossOrigin === 'anonymous'; });
      if (present) return;
      const link = doc.createElement('link');
      link.rel = 'preload';
      link.as = 'fetch';
      link.crossOrigin = 'anonymous';
      link.href = url;
      doc.head.append(link);
    } catch (_error) { /* An optional hint never replaces the normal load path. */ }
  });
}(typeof globalThis !== 'undefined' ? globalThis : this));
