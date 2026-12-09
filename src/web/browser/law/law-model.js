/* ===========================================================================
 * Shared DOM-free Law View-Model (Web `/law/` + Lectern Law TUI)
 * ===========================================================================
 *
 * Single source of truth for turning `code-of-canon-law` fragments into
 * structured view-models consumed identically by `src/web/browser/law/law.js`
 * and `scripts/lectern/adapters/law.js` — retiring `page-slice.law()` and
 * eliminating all drifted `PORT:` blocks.
 * ======================================================================== */

(function (root, factory) {
  'use strict';
  const C = (root && root.TriptychCode)
    || ((typeof module === 'object' && module.exports && typeof require === 'function')
      ? require('./code-model.js')
      : null);
  const api = factory(C);
  if (typeof module === 'object' && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.TriptychLawModel = api;
  }
}(typeof window !== 'undefined' ? window : globalThis, function (C) {
  'use strict';

  const STUDY_AID_DISCLAIMER =
    'Study and reference aid only — not an official publication of the Holy See ' +
    'nor canonical/legal advice. Where a project working English translation is ' +
    'shown, the official Latin text governs.';

  const WORKING_TRANSLATION_BADGE =
    'Project working translation — official Latin governs';

  const ACT_CLASS_LABELS = {
    codification: 'Codification / promulgation',
    amendment: 'Direct textual amendment',
    interpretation: 'Authentic interpretation',
    rescript: 'Papal rescript',
    derogation: 'Derogating / curial act',
    edition: 'Historical edition / compilation',
    commission: 'Commission / curial institution'
  };

  function lineMap(spine) {
    const out = new Map();
    ((spine && spine.lines) || []).forEach(function (line) {
      out.set(line.id, line);
    });
    return out;
  }

  function stationMap(spine) {
    const out = new Map();
    ((spine && spine.stations) || []).forEach(function (st) {
      out.set(st.id, st);
    });
    return out;
  }

  function lineLabel(spine, id) {
    const found = lineMap(spine).get(id);
    return (found && found.label) || id || '';
  }

  function actClassLabel(station) {
    if (!station) return '';
    if (station.act_class && ACT_CLASS_LABELS[station.act_class]) {
      return ACT_CLASS_LABELS[station.act_class];
    }
    return station.kind || '';
  }

  /**
   * Above-the-fold scope & coverage tally computed strictly from the slice.
   */
  function scopeSummary(spine, index, searchManifest) {
    C.readVocabulary(spine);
    if (index) C.learnGroups(index);
    const units = (index && index.units) || [];
    const stations = (spine && spine.stations) || [];
    const lines = (spine && spine.lines) || [];
    const shardsByLine = new Map();
    ((searchManifest && searchManifest.shards) || []).forEach(function (sh) {
      shardsByLine.set(sh.line, sh);
    });

    const perLine = lines.map(function (line) {
      const lineUnits = units.filter(function (u) { return u.line === line.id; });
      const lineCanons = C.canons(lineUnits);
      const lineActs = stations.filter(function (st) { return st.line === line.id; });
      const shard = shardsByLine.get(line.id);
      const withLatin = shard ? shard.with_latin : lineUnits.filter(function (u) { return u.has_text; }).length;
      const withEnglish = shard ? shard.with_english : lineUnits.filter(function (u) { return u.has_translation; }).length;
      const bounds = C.CODE_BOUNDS[line.id] || null;
      return {
        id: line.id,
        label: line.label,
        note: line.note || '',
        acts: lineActs.length,
        units: lineUnits.length,
        canons: lineCanons.length,
        withLatin: withLatin,
        withEnglish: withEnglish,
        canonicalTotal: bounds && bounds.max ? bounds.max : null
      };
    });

    const totalInterpretations = stations.reduce(function (sum, st) {
      return sum + ((st.changed && st.changed.interpretations) || 0);
    }, 0);

    return {
      slice: (spine && spine.slice) || 'code-of-canon-law',
      recordedOn: (spine && spine.recorded_on) || '',
      disclaimer: STUDY_AID_DISCLAIMER,
      totalActs: stations.length,
      totalUnits: units.length,
      totalCanons: C.canons(units).length,
      totalInterpretations: totalInterpretations,
      totalWitnesses: ((spine && spine.witnesses) || []).length,
      lines: perLine,
      extent: (spine && spine.extent) || ''
    };
  }

  /**
   * Unified lookup resolver:
   *  - mode === 'cite': strict citation parsing ONLY (zero substring fallback!)
   *  - mode === 'search': bilingual full-text / rubric / act search ONLY
   *  - mode === 'auto': if `parseCitation` succeeds -> strict citation ONLY
   *    (NEVER falls back to substring search when a citation is missing!);
   *    otherwise -> bilingual full-text search.
   */
  function resolveLookup(query, options) {
    const opts = options || {};
    const raw = String(query || '').trim();
    const mode = opts.mode || 'auto';
    const lineFilter = opts.line || '';
    const rows = opts.units || [];
    const filteredRows = lineFilter
      ? rows.filter(function (r) { return r.line === lineFilter; })
      : rows;

    if (!raw) {
      return { kind: 'empty', query: '' };
    }

    if (mode !== 'search') {
      const cited = C.parseCitation(raw);
      if (cited) {
        // Explicit Code in citation overrides sidebar filter; otherwise respect filter
        const lookupPool = cited.line ? rows : filteredRows;
        const found = C.find(lookupPool, cited);
        if (!found.length) {
          return {
            kind: 'citation-missing',
            query: raw,
            cited: cited,
            reason: C.explainMissingCitation(cited, cited.line || lineFilter)
          };
        }
        if (found.length === 1) {
          return { kind: 'citation-single', query: raw, cited: cited, entry: found[0] };
        }
        return { kind: 'citation-multiple', query: raw, cited: cited, entries: found };
      }
      if (mode === 'cite') {
        return {
          kind: 'citation-invalid',
          query: raw,
          reason: 'Not a recognized canon citation. Try e.g. "c. 1095", "CIC 1983 c. 750 §2", "CIC 1917 c. 1081 §1", "CCEO c. 1", "cc. 1671-1691", "D. 1 c. 1", or "X 1.2.1".'
        };
      }
    }

    // Bilingual full-text, division, and act search
    const hits = C.searchLaw(raw, {
      shards: opts.shards || [],
      stations: opts.stations || [],
      divisions: opts.divisions || [],
      line: lineFilter,
      lang: opts.lang || 'all',
      limit: opts.limit || 60
    });
    return {
      kind: 'search',
      query: raw,
      hits: hits
    };
  }

  /**
   * Build the full structured canon view-model from loaded unit fragments.
   */
  function canonView(entry, unitFragments, spine, index, options) {
    const opts = options || {};
    const langMode = opts.langMode || 'bilingual'; // 'latin' | 'bilingual' | 'english'
    const stationsById = stationMap(spine);
    const unitsById = new Map();
    ((index && index.units) || []).forEach(function (row) {
      unitsById.set(row.unit, row);
    });

    const firstRow = entry.rows[0] || {};
    const trail = C.chainOf(firstRow);
    const paragraphs = entry.rows.map(function (row) {
      const frag = unitFragments.get(row.unit) || null;
      const stops = (frag && frag.stations) || [];
      let recent = null;
      for (let i = stops.length - 1; i >= 0; i -= 1) {
        if (stops[i] && stops[i].after) {
          recent = stops[i];
          break;
        }
      }
      const after = (recent && recent.after) || null;
      const body = C.bodyOf(after);
      const askedMatch = Boolean(
        (entry.asked && C.paragraphOf(row) === entry.asked) ||
        (entry.asked_item && C.itemOf(row) === entry.asked_item)
      );
      const history = stops.map(function (stop) {
        const stMeta = stationsById.get(stop.act) || {};
        return {
          act: stop.act,
          date: stop.date || stMeta.date || '',
          effective_date: stMeta.effective_date || '',
          title: stop.title || stMeta.title || stop.act,
          instrument: stop.instrument || stMeta.instrument || '',
          authority: stMeta.authority || '',
          act_class: stMeta.act_class || '',
          state: stop.state,
          kinds: stop.kinds || [],
          isInterpretation: C.isInterpretation(stop),
          before: stop.before ? C.bodyOf(stop.before) : null,
          after: stop.after ? C.bodyOf(stop.after) : null,
          subject_note: (stop.after && stop.after.subject_note) || '',
          moved_from: (stop.after && stop.after.moved_from) || '',
          replaced_by: (stop.after && stop.after.replaced_by) || '',
          cited: stop.cited || [],
          marker: stop.marker || null,
          interpretation: stop.interpretation ? Object.assign({}, stop.interpretation, {
            forceWords: C.forceWords(stop.interpretation.force),
            papalActWords: C.papalActWords(stop.interpretation.papal_act)
          }) : null
        };
      });

      const cites = ((frag && frag.cites) || []).map(function (uid) {
        const meta = unitsById.get(uid);
        return { unit: uid, name: (meta && meta.name) || uid, line: (meta && meta.line) || entry.line };
      });
      const citedBy = ((frag && frag.cited_by) || []).map(function (uid) {
        const meta = unitsById.get(uid);
        return { unit: uid, name: (meta && meta.name) || uid, line: (meta && meta.line) || entry.line };
      });

      return {
        unit: row.unit,
        name: C.citationOf(row),
        paragraph: C.paragraphOf(row),
        item: C.itemOf(row),
        askedMatch: askedMatch,
        standing: frag ? Boolean(frag.standing) : Boolean(row.standing),
        enteredAt: (frag && frag.entered_at) || row.entered_at || '',
        leftAt: (frag && frag.left_at) || row.left_at || null,
        body: body,
        subject_note: (after && after.subject_note) || '',
        moved_from: (after && after.moved_from) || '',
        replaced_by: (after && after.replaced_by) || '',
        history: history,
        fontes: (frag && frag.fontes) || [],
        citedInFontes: (frag && frag.cited_in_fontes) || [],
        cites: cites,
        citedBy: citedBy,
        triptychArticles: (frag && frag.triptych_articles) || []
      };
    });

    const anyStanding = paragraphs.some(function (p) { return p.standing; });
    const allStanding = paragraphs.every(function (p) { return p.standing; });
    const standingSummary = allStanding
      ? 'Standing in force at the latest station on this line'
      : anyStanding
        ? 'Partially standing (some paragraphs abrogated or replaced)'
        : 'Abrogated / no longer standing at the latest station on this line';

    // Collect navigable cross-links for keyboard jump pickers (TUI & Web)
    const links = [];
    const seenLinks = new Set();
    function addLink(kind, id, label, meta) {
      const k = kind + ':' + id;
      if (seenLinks.has(k)) return;
      seenLinks.add(k);
      links.push({ kind: kind, id: id, label: label, meta: meta || '' });
    }
    paragraphs.forEach(function (p) {
      p.history.forEach(function (h) {
        addLink('act', h.act, h.date + ' — ' + h.title, h.isInterpretation ? 'interpretation' : h.state);
      });
      p.fontes.forEach(function (f) {
        if (f.target_unit) {
          addLink('unit', f.target_unit, (f.target_name || f.target_unit) + ' (' + f.relation + ')', f.source);
        }
      });
      p.citedInFontes.forEach(function (f) {
        if (f.unit) {
          addLink('unit', f.unit, (f.name || f.unit) + ' (' + f.relation + ')', f.source);
        }
      });
      p.cites.forEach(function (c) {
        addLink('unit', c.unit, c.name + ' (cited in text)', 'intra-Code');
      });
      p.citedBy.forEach(function (c) {
        addLink('unit', c.unit, c.name + ' (cites this canon)', 'backlink');
      });
      p.triptychArticles.forEach(function (a) {
        addLink('article', a.url, a.document + ' (' + a.provider + ')', 'Triptych article');
      });
    });

    return {
      key: entry.key,
      canon: entry.canon,
      citation: C.canonCitation(entry.canon),
      line: entry.line,
      lineLabel: lineLabel(spine, entry.line),
      trail: trail,
      asked: entry.asked || null,
      askedItem: entry.asked_item || null,
      askedMissing: Boolean(entry.asked_missing),
      standingSummary: standingSummary,
      langMode: langMode,
      workingTranslationBadge: WORKING_TRANSLATION_BADGE,
      paragraphs: paragraphs,
      links: links
    };
  }

  /**
   * Build the structured act view-model.
   */
  function actView(station, diff, spine) {
    const stationsById = stationMap(spine);
    const twin = station.same_instrument_as ? stationsById.get(station.same_instrument_as) : null;
    const companions = (station.companion_acts || []).map(function (id) {
      return stationsById.get(id) || { id: id, title: id };
    });
    const witnesses = ((spine && spine.witnesses) || []).filter(function (w) {
      return w.attests === station.id;
    });
    const unitRows = ((diff && diff.units) || []).slice().sort(function (a, b) {
      return C.byOrder(a.after || a.before || { unit: a.unit }, b.after || b.before || { unit: b.unit });
    });
    const divisionRows = (diff && C.groupsIn(diff)) || [];
    const interpretations = ((diff && diff.interpretations) || []).map(function (row) {
      return Object.assign({}, row, {
        forceWords: C.forceWords(row.force),
        papalActWords: C.papalActWords(row.papal_act)
      });
    });

    const links = [];
    if (twin) {
      links.push({ kind: 'act', id: twin.id, label: twin.title + ' (same instrument)', meta: lineLabel(spine, twin.line) });
    }
    companions.forEach(function (comp) {
      links.push({ kind: 'act', id: comp.id, label: comp.title + ' (companion act)', meta: lineLabel(spine, comp.line) });
    });
    (station.parents || []).forEach(function (pid) {
      const p = stationsById.get(pid);
      links.push({ kind: 'act', id: pid, label: ((p && p.title) || pid) + ' (parent)', meta: (p && p.date) || '' });
    });
    unitRows.forEach(function (u) {
      links.push({ kind: 'unit', id: u.unit, label: C.citationOf(u.after || u.before || { unit: u.unit }), meta: u.state });
    });
    interpretations.forEach(function (it) {
      links.push({ kind: 'unit', id: it.unit, label: it.unit + ' (interpreted)', meta: it.citation });
    });
    witnesses.forEach(function (w) {
      if (w.sources_url) {
        links.push({ kind: 'source', id: w.sources_url, label: w.label, meta: '/sources/' });
      }
    });

    return {
      id: station.id,
      title: station.title,
      line: station.line,
      lineLabel: lineLabel(spine, station.line),
      date: station.date,
      effectiveDate: station.effective_date || '',
      kind: station.kind || '',
      actClass: station.act_class || '',
      actClassLabel: actClassLabel(station),
      stationKind: C.KIND.of(station, C.KIND.stated((spine && spine.stations) || [])),
      authority: station.authority || '',
      instrument: station.instrument || '',
      citation: station.citation || '',
      actCitation: station.act_citation || '',
      effect: station.effect || '',
      effectEstablished: Boolean(station.effect_established),
      totalCanonsTouched: station.total_canons_touched || null,
      statePath: station.state_path || '',
      twin: twin ? { id: twin.id, title: twin.title, line: twin.line, lineLabel: lineLabel(spine, twin.line) } : null,
      companions: companions.map(function (c) {
        return { id: c.id, title: c.title, line: c.line || '', lineLabel: lineLabel(spine, c.line) };
      }),
      witnesses: witnesses,
      edges: (diff && diff.edges) || {},
      totals: (diff && diff.totals) || station.changed || {},
      units: unitRows,
      divisions: divisionRows,
      interpretations: interpretations,
      unestablished: (diff && diff.unestablished) || [],
      links: links
    };
  }

  /**
   * Build the standing state view-model (supports both pointer and full states).
   * When `includeEmpty === false`, omits empty orphan divisions cleanly!
   */
  function stateView(station, standing, spine, options) {
    const opts = options || {};
    const includeEmpty = Boolean(opts.includeEmpty);
    const groups = C.groupsIn(standing).map(function (group) {
      const id = C.groupOf(group) || group.id || '';
      const units = (group.units || []).slice().sort(C.byOrder);
      return {
        id: id,
        designation: group.designation || '',
        title: group.title || '',
        latin_title: group.latin_title || '',
        note: group.note || '',
        units: units
      };
    }).filter(function (g) {
      return includeEmpty || g.units.length > 0;
    });

    return {
      act: station.id,
      title: station.title,
      date: station.date,
      effectiveDate: station.effective_date || '',
      line: station.line,
      lineLabel: lineLabel(spine, station.line),
      stateMode: (standing && standing.state_mode) || 'full',
      totals: (standing && standing.totals) || { divisions: groups.length, units: 0 },
      divisions: groups,
      unestablished: (standing && standing.unestablished) || [],
      interpretations: (standing && standing.interpretations) || []
    };
  }

  /**
   * Build filterable act timeline / DAG data for the embedded `/law/` timeline.
   */
  function timelineView(spine, filters) {
    const f = filters || {};
    const all = C.byDate((spine && spine.stations) || []);
    const actClasses = Array.from(new Set(all.map(function (st) {
      return st.act_class || st.kind || '';
    }).filter(Boolean))).sort();

    const filtered = all.filter(function (st) {
      if (f.line && st.line !== f.line) return false;
      if (f.actClass && (st.act_class || st.kind) !== f.actClass) return false;
      if (f.query) {
        const needle = C.normalizeSearchText(f.query);
        const hay = C.normalizeSearchText([st.id, st.title, st.date, st.authority, st.instrument, st.effect].filter(Boolean).join(' '));
        if (hay.indexOf(needle) === -1) return false;
      }
      return true;
    });

    return {
      total: all.length,
      actClasses: actClasses,
      stations: filtered.map(function (st) {
        return {
          id: st.id,
          line: st.line,
          lineLabel: lineLabel(spine, st.line),
          date: st.date,
          effectiveDate: st.effective_date || '',
          title: st.title,
          authority: st.authority || '',
          kind: st.kind || '',
          actClass: st.act_class || '',
          actClassLabel: actClassLabel(st),
          stationKind: st.station_kind || 'promulgated',
          parents: st.parents || [],
          sameInstrumentAs: st.same_instrument_as || '',
          companionActs: st.companion_acts || [],
          magnitude: C.magnitude(st),
          totalCanonsTouched: st.total_canons_touched || null,
          changed: st.changed || {}
        };
      })
    };
  }

  /**
   * Build the Bodies of Law + Commonality + Witnesses view-model.
   */
  function bodiesView(spine, index, searchManifest) {
    const summary = scopeSummary(spine, index, searchManifest);
    const stationsById = stationMap(spine);
    const commonality = ((spine && spine.commonality) || []).map(function (row) {
      return {
        a: row.a,
        aLabel: lineLabel(spine, row.a),
        b: row.b,
        bLabel: lineLabel(spine, row.b),
        sharedBase: (row.shared_base || []).map(function (aid) {
          const st = stationsById.get(aid);
          return { id: aid, title: (st && st.title) || aid, date: (st && st.date) || '' };
        }),
        divergedAt: row.diverged_at || null
      };
    });
    return {
      summary: summary,
      commonality: commonality,
      witnesses: (spine && spine.witnesses) || []
    };
  }

  return {
    STUDY_AID_DISCLAIMER: STUDY_AID_DISCLAIMER,
    WORKING_TRANSLATION_BADGE: WORKING_TRANSLATION_BADGE,
    ACT_CLASS_LABELS: ACT_CLASS_LABELS,

    lineLabel: lineLabel,
    actClassLabel: actClassLabel,
    scopeSummary: scopeSummary,
    resolveLookup: resolveLookup,
    canonView: canonView,
    actView: actView,
    stateView: stateView,
    timelineView: timelineView,
    bodiesView: bodiesView
  };
}));
