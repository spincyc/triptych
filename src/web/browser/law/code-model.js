/* ===========================================================================
 * The Code, canon by canon — the model
 * ===========================================================================
 *
 * Arithmetic, citation parsing, structure assembly, and bilingual search.
 * Zero DOM dependencies; shared directly by Web `/law/` and Lectern TUI.
 *
 * THE RECORD DECLARES ITS OWN VOCABULARY, AND THIS READS IT. `act-history`
 * emits one shape for two kinds of slice: a missal's units are prayers standing
 * in a Mass, a code's are canons standing in a division.
 *
 * STRICT CITATION LOOKUP: a parsed citation resolves ONLY by exact identity
 * (or exact numeric range) within the specified Code(s). Never falls back to
 * substring matching on parsed citations — a wrong citation is worse than no
 * citation.
 * ======================================================================== */

(function (root, factory) {
  'use strict';
  const api = factory(root);
  if (typeof module === 'object' && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.TriptychCode = api;
  }
}(typeof window !== 'undefined' ? window : globalThis, function (root) {
  'use strict';

  const DEFAULT_KIND = {
    PROMULGATED: 'promulgated',
    PRINTED: 'printed',
    UNSTATED: 'unstated',
    stated: function (rows) {
      return (rows || []).some(function (row) { return Boolean(row && row.station_kind); });
    },
    of: function (row, stated) {
      return (row && row.station_kind) || (stated ? 'unstated' : 'promulgated');
    }
  };
  const KIND = (root && root.Triptych && root.Triptych.stationKind) || DEFAULT_KIND;

  /* ------------------------------------------------------------------------
   * Vocabulary
   * --------------------------------------------------------------------- */

  const DEFAULT_VOCABULARY = {
    vocabulary: 'liturgy',
    group_key: 'masses',
    group_word: 'mass',
    unit_word: 'unit'
  };

  let vocabulary = DEFAULT_VOCABULARY;

  function readVocabulary(spine) {
    vocabulary = {
      vocabulary: (spine && spine.vocabulary) || DEFAULT_VOCABULARY.vocabulary,
      group_key: (spine && spine.group_key) || DEFAULT_VOCABULARY.group_key,
      group_word: (spine && spine.group_word) || DEFAULT_VOCABULARY.group_word,
      unit_word: (spine && spine.unit_word) || DEFAULT_VOCABULARY.unit_word
    };
    return vocabulary;
  }

  function words() {
    return vocabulary;
  }

  function groupsIn(payload) {
    if (!payload) return [];
    const stated = payload[vocabulary.group_key];
    if (Array.isArray(stated)) return stated;
    if (Array.isArray(payload.divisions)) return payload.divisions;
    if (Array.isArray(payload.masses)) return payload.masses;
    return [];
  }

  function groupOf(row) {
    if (!row) return '';
    const stated = row[vocabulary.group_word];
    if (stated) return String(stated);
    return String(row.division || row.mass || '');
  }

  /* ------------------------------------------------------------------------
   * Code canon bounds & aliases
   * --------------------------------------------------------------------- */

  const CODE_BOUNDS = {
    'pio-benedictine': { code: 'cic17', label: '1917 Code (CIC)', min: 1, max: 2414 },
    'johanno-pauline': { code: 'cic83', label: '1983 Code (CIC)', min: 1, max: 1752 },
    orientale: { code: 'cceo', label: '1990 Eastern Code (CCEO)', min: 1, max: 1546 },
    'ius-antiquum': { code: 'corpus-iuris', label: 'Corpus Iuris Canonici', min: null, max: null }
  };

  const CODE_PREFIX_MAP = {
    cic83: { line: 'johanno-pauline', code: 'cic83' },
    'cic/83': { line: 'johanno-pauline', code: 'cic83' },
    'cic-83': { line: 'johanno-pauline', code: 'cic83' },
    'cic 1983': { line: 'johanno-pauline', code: 'cic83' },
    'cic/1983': { line: 'johanno-pauline', code: 'cic83' },
    '1983 cic': { line: 'johanno-pauline', code: 'cic83' },
    '1983': { line: 'johanno-pauline', code: 'cic83' },
    cic: { line: 'johanno-pauline', code: 'cic83' },
    cic17: { line: 'pio-benedictine', code: 'cic17' },
    'cic/17': { line: 'pio-benedictine', code: 'cic17' },
    'cic-17': { line: 'pio-benedictine', code: 'cic17' },
    'cic 1917': { line: 'pio-benedictine', code: 'cic17' },
    'cic/1917': { line: 'pio-benedictine', code: 'cic17' },
    '1917 cic': { line: 'pio-benedictine', code: 'cic17' },
    '1917': { line: 'pio-benedictine', code: 'cic17' },
    cceo: { line: 'orientale', code: 'cceo' },
    'cceo 1990': { line: 'orientale', code: 'cceo' },
    'cceo/90': { line: 'orientale', code: 'cceo' },
    '1990 cceo': { line: 'orientale', code: 'cceo' },
    '1990': { line: 'orientale', code: 'cceo' }
  };

  function stripLeadingZeros(numStr) {
    if (numStr === null || numStr === undefined || numStr === '') return null;
    const n = Number(numStr);
    return Number.isFinite(n) ? String(n) : String(numStr);
  }

  /* ------------------------------------------------------------------------
   * Multi-grammar strict citation parser
   *
   * Handles:
   *  - Modern Codes: `1095`, `c. 1095`, `can. 1095 §2`, `1095.2`, `1095 par. 2`,
   *    `1095 §1, 2°`, `c. 2319 §1 n. 1`, `cc. 1671-1691`,
   *    `CIC 1983 c. 1095`, `CIC 1917 c. 1081 §1`, `CCEO c. 1`, `c. 1095 CIC`
   *  - Classical Corpus Iuris Canonici:
   *    `D. 1 c. 1`, `Dist. 1 c. 1`, `C. 27 q. 2 c. 1`,
   *    `De pen. D. 1 c. 1`, `De cons. D. 2 c. 1`,
   *    `X 1.2.1`, `VI 5.12.3`, `Clem. 1.1.1`,
   *    `Extrav. Ioann. XXII 14.3`, `Extrav. comm. 1.8.1`
   * --------------------------------------------------------------------- */

  const DECRETUM_DIST = /^(?:(?:decretum\s+)?(?:d(?:ist)?\.?))\s*(\d{1,3})\s*,?\s*c\.?\s*(\d{1,3})$/i;
  const DECRETUM_CAUSA = /^(?:(?:decretum\s+)?)c\.?\s*(\d{1,2})\s*,?\s*q\.?\s*(\d{1,2})\s*,?\s*c\.?\s*(\d{1,3})$/i;
  const DECRETUM_DEPEN = /^de\s+p(?:o)?en\.?\s*(?:d(?:ist)?\.?)\s*(\d{1,2})\s*,?\s*c\.?\s*(\d{1,3})$/i;
  const DECRETUM_DECONS = /^de\s+cons\.?\s*(?:d(?:ist)?\.?)\s*(\d{1,2})\s*,?\s*c\.?\s*(\d{1,3})$/i;
  const DECRETALES_3 = /^(X|VI|Clem\.?|Extrav\.?\s*comm\.?)\s+(\d{1,2})\s*\.\s*(\d{1,2})\s*\.\s*(\d{1,3})$/i;
  const EXTRAV_J22 = /^Extrav\.?\s*(?:Ioann\.?|Ioh\.?|Joann\.?)\s*XXII\s+(\d{1,2})\s*\.\s*(\d{1,3})$/i;

  const CODE_TOKEN = '(?:1983\\s+cic|1917\\s+cic|1990\\s+cceo|cic\\s*(?:1983|1917|83|17)|cic[/-](?:1983|1917|83|17)|cceo\\s*(?:1990|/90)?|cic|1983|1917|1990)';
  const MODERN_PREFIXED = new RegExp(
    '^(' + CODE_TOKEN + ')\\s*,?\\s+(?:canons|canon|cann|can|cc|c)\\.?\\s*(.+)$',
    'i'
  );
  const MODERN_CODE_NUM = new RegExp(
    '^(' + CODE_TOKEN + ')\\s+(\\d{1,4}(?:.*)$)',
    'i'
  );
  const MODERN_SUFFIXED = new RegExp(
    '^(.+?)\\s*,?\\s+(' + CODE_TOKEN + ')$',
    'i'
  );

  const MODERN_CORE = new RegExp(
    '^(?:canons|canon|cann|can|cc|c)?\\.?\\s*' +
    '(\\d{1,4})' +
    '(?:\\s*[–—-]\\s*(\\d{1,4}))?' +
    '(?:\\s*,?\\s*(?:§+|para?\\.?|sect\\.?|\\.)\\s*(\\d{1,2}))?' +
    '(?:\\s*,?\\s*(?:(?:n\\.|no\\.|nn\\.)\\s*(\\d{1,2})|(\\d{1,2})\\s*[°º]))?' +
    '$',
    'i'
  );

  function normalizeCodeSpec(rawToken) {
    const key = String(rawToken || '').trim().toLowerCase().replace(/\s+/g, ' ');
    return CODE_PREFIX_MAP[key] || null;
  }

  function parseCitation(text) {
    let raw = String(text || '').trim();
    if (!raw) return null;
    // Strip wrapping parentheses and trailing sentence punctuation (preserving °/º)
    raw = raw.replace(/^\(\s*/, '').replace(/\s*\)$/, '').replace(/[.;:,\s]+$/, '').trim();
    if (!raw) return null;

    // 1) Classical Corpus Iuris Canonici grammars
    let m = DECRETUM_DEPEN.exec(raw);
    if (m) {
      return {
        grammar: 'decretum-depen', line: 'ius-antiquum', code: 'decretum',
        dist: stripLeadingZeros(m[1]), canon: stripLeadingZeros(m[2]), paragraph: null
      };
    }
    m = DECRETUM_DECONS.exec(raw);
    if (m) {
      return {
        grammar: 'decretum-decons', line: 'ius-antiquum', code: 'decretum',
        dist: stripLeadingZeros(m[1]), canon: stripLeadingZeros(m[2]), paragraph: null
      };
    }
    m = DECRETUM_CAUSA.exec(raw);
    if (m) {
      return {
        grammar: 'decretum-causa', line: 'ius-antiquum', code: 'decretum',
        causa: stripLeadingZeros(m[1]), quaestio: stripLeadingZeros(m[2]),
        canon: stripLeadingZeros(m[3]), paragraph: null
      };
    }
    m = DECRETUM_DIST.exec(raw);
    if (m) {
      return {
        grammar: 'decretum-dist', line: 'ius-antiquum', code: 'decretum',
        dist: stripLeadingZeros(m[1]), canon: stripLeadingZeros(m[2]), paragraph: null
      };
    }
    m = EXTRAV_J22.exec(raw);
    if (m) {
      return {
        grammar: 'decretales', line: 'ius-antiquum', code: 'extrav-ioann-xxii',
        title: stripLeadingZeros(m[1]), chapter: stripLeadingZeros(m[2]),
        canon: stripLeadingZeros(m[2]), paragraph: null
      };
    }
    m = DECRETALES_3.exec(raw);
    if (m) {
      const colRaw = m[1].toLowerCase().replace(/[^a-z]/g, '');
      const colCode = colRaw === 'x' ? 'extra'
        : colRaw === 'vi' ? 'sextus'
          : colRaw === 'clem' ? 'clementinae'
            : 'extrav-comm';
      return {
        grammar: 'decretales', line: 'ius-antiquum', code: colCode,
        book: stripLeadingZeros(m[2]), title: stripLeadingZeros(m[3]),
        chapter: stripLeadingZeros(m[4]), canon: stripLeadingZeros(m[4]), paragraph: null
      };
    }

    // 2) Modern Code citations (with optional Code prefix or suffix)
    let codeSpec = null;
    let core = raw;
    m = MODERN_PREFIXED.exec(raw);
    if (m) {
      codeSpec = normalizeCodeSpec(m[1]);
      core = 'c. ' + m[2].trim();
    } else {
      m = MODERN_CODE_NUM.exec(raw);
      if (m && !/^\d{4}$/.test(m[1].trim())) {
        codeSpec = normalizeCodeSpec(m[1]);
        core = m[2].trim();
      } else {
        m = MODERN_SUFFIXED.exec(raw);
        if (m) {
          const maybeSpec = normalizeCodeSpec(m[2]);
          // Only treat trailing 1917/1983/1990 as code when core starts with canon keyword
          const isBareYear = /^(?:1917|1983|1990)$/.test(m[2].trim());
          if (maybeSpec && (!isBareYear || /^(?:canons|canon|cann|can|cc|c)\.?\s*\d/i.test(m[1]))) {
            codeSpec = maybeSpec;
            core = m[1].trim();
          }
        }
      }
    }

    const found = MODERN_CORE.exec(core);
    if (!found) return null;

    const canon = stripLeadingZeros(found[1]);
    const endCanon = found[2] ? stripLeadingZeros(found[2]) : null;
    const paragraph = found[3] ? stripLeadingZeros(found[3]) : null;
    const itemRaw = found[4] || found[5] || null;
    const item = itemRaw ? stripLeadingZeros(itemRaw) : null;

    // Reject zero canon number (`c. 0`)
    if (canon === '0') return null;

    const result = { canon: canon, paragraph: paragraph };
    if (endCanon) result.endCanon = endCanon;
    if (item) result.item = item;
    if (codeSpec) {
      result.line = codeSpec.line;
      result.code = codeSpec.code;
    }
    return result;
  }

  /* The three forms the generator writes, matched whole. */
  const FROM_NAME = /^\s*cann?\.\s*(\d{1,4})(?:\s*§\s*(\d{1,3}))?(?:\s*,?\s*(\d{1,2})[°º])?\s*$/i;
  const FROM_SLOT = /^can-0*(\d{1,4})(?:-0*(\d{1,3}))?(?:-i0*(\d{1,2}))?$/;
  const FROM_ID = /-c-(\d{1,4})(?:-(\d{1,3}))?(?:-i(\d{1,2}))?$/;

  function numberOf(row) {
    if (!row) return { canon: null, paragraph: null };
    if (row.canon !== undefined && row.canon !== null && row.canon !== '') {
      const paragraph = row.paragraph;
      const out = {
        canon: String(row.canon),
        paragraph: paragraph === undefined || paragraph === null || paragraph === ''
          ? null : String(paragraph)
      };
      if (row.item !== undefined && row.item !== null && row.item !== '') {
        out.item = String(row.item);
      }
      return out;
    }
    const tries = [
      [FROM_NAME, row.name],
      [FROM_SLOT, row.slot],
      [FROM_ID, row.unit]
    ];
    for (let index = 0; index < tries.length; index += 1) {
      const found = tries[index][0].exec(String(tries[index][1] || ''));
      if (found) {
        const out = {
          canon: String(Number(found[1])),
          paragraph: found[2] === undefined ? null : String(Number(found[2]))
        };
        if (found[3] !== undefined) out.item = String(Number(found[3]));
        return out;
      }
    }
    return { canon: null, paragraph: null };
  }

  function canonOf(row) {
    if (row && row.grammar && row.grammar !== 'modern-code') {
      return String(row.citation_label || row.name || row.unit || '');
    }
    return numberOf(row).canon || '';
  }

  function paragraphOf(row) {
    return numberOf(row).paragraph;
  }

  function itemOf(row) {
    return numberOf(row).item || null;
  }

  function citationOf(row) {
    if (!row) return '';
    if (row.citation_label) return String(row.citation_label);
    if (row.name) return String(row.name);
    const at = numberOf(row);
    if (at.canon) {
      let s = 'c. ' + at.canon;
      if (at.paragraph) s += ' §' + at.paragraph;
      if (at.item) s += (at.paragraph ? ', ' : ' ') + at.item + '°';
      return s;
    }
    return String(row.slot || row.unit || '');
  }

  function canonCitation(canon) {
    if (!canon) return '';
    return /^\d+$/.test(String(canon)) ? 'c. ' + canon : String(canon);
  }

  function orderOf(row) {
    if (row && typeof row.order === 'number') return row.order;
    const at = numberOf(row);
    if (!at.canon) return Number.MAX_SAFE_INTEGER;
    return Number(at.canon) * 10000 + Number(at.paragraph || 0) * 100 + Number(at.item || 0);
  }

  function byOrder(a, b) {
    const left = orderOf(a);
    const right = orderOf(b);
    if (left !== right) return left - right;
    return String((a && a.unit) || '').localeCompare(String((b && b.unit) || ''));
  }

  /* ------------------------------------------------------------------------
   * Grouping rows into canons
   * --------------------------------------------------------------------- */

  function canonKey(row) {
    return (row.line || groupOf(row) || '') + '/' + canonOf(row);
  }

  const canonIndexCache = new WeakMap();

  function canonIndex(rows) {
    if (Array.isArray(rows)) {
      const cached = canonIndexCache.get(rows);
      if (cached && cached.length === rows.length) return cached;
    }
    const found = new Map();
    (rows || []).forEach(function (row) {
      const canon = canonOf(row);
      if (!canon) return;
      const key = canonKey(row);
      if (!found.has(key)) {
        found.set(key, {
          key: key,
          canon: canon,
          line: row.line || '',
          group: groupOf(row),
          grammar: row.grammar || 'modern-code',
          rows: []
        });
      }
      found.get(key).rows.push(row);
    });
    const byCanon = new Map();
    const byClassicalKey = new Map();
    found.forEach(function (entry) {
      entry.rows.sort(byOrder);
      let bucket = byCanon.get(entry.canon);
      if (!bucket) {
        bucket = [];
        byCanon.set(entry.canon, bucket);
      }
      bucket.push(entry);
      if (entry.grammar && entry.grammar !== 'modern-code') {
        const normKey = normalizeSearchText(entry.canon);
        if (normKey) {
          let cb = byClassicalKey.get(normKey);
          if (!cb) {
            cb = [];
            byClassicalKey.set(normKey, cb);
          }
          cb.push(entry);
        }
      }
    });
    const list = Array.from(found.values()).sort(function (a, b) {
      if (a.line !== b.line) return String(a.line).localeCompare(String(b.line));
      return byOrder(a.rows[0], b.rows[0]);
    });
    const indexed = {
      length: Array.isArray(rows) ? rows.length : 0,
      list: list,
      byCanon: byCanon,
      byClassicalKey: byClassicalKey
    };
    if (Array.isArray(rows)) canonIndexCache.set(rows, indexed);
    return indexed;
  }

  function canons(rows) {
    return canonIndex(rows).list.slice();
  }

  function classicalCitationKey(cited) {
    if (!cited || !cited.grammar) return '';
    if (cited.grammar === 'decretum-dist') return normalizeSearchText('D. ' + cited.dist + ' c. ' + cited.canon);
    if (cited.grammar === 'decretum-causa') return normalizeSearchText('C. ' + cited.causa + ' q. ' + cited.quaestio + ' c. ' + cited.canon);
    if (cited.grammar === 'decretum-depen') return normalizeSearchText('De pen. D. ' + cited.dist + ' c. ' + cited.canon);
    if (cited.grammar === 'decretum-decons') return normalizeSearchText('De cons. D. ' + cited.dist + ' c. ' + cited.canon);
    if (cited.grammar === 'decretales') {
      const prefix = cited.code === 'extra' ? 'X'
        : cited.code === 'sextus' ? 'VI'
          : cited.code === 'clementinae' ? 'Clem.'
            : cited.code === 'extrav-ioann-xxii' ? 'Extrav. Ioann. XXII'
              : 'Extrav. comm.';
      if (cited.code === 'extrav-ioann-xxii') {
        return normalizeSearchText(prefix + ' ' + cited.title + '.' + cited.chapter);
      }
      return normalizeSearchText(prefix + ' ' + cited.book + '.' + cited.title + '.' + cited.chapter);
    }
    return '';
  }

  function find(rows, cited) {
    if (!cited) return [];
    const idx = canonIndex(rows);

    if (cited.grammar && cited.grammar !== 'modern-code') {
      const key = classicalCitationKey(cited);
      return (idx.byClassicalKey.get(key) || []).slice();
    }

    let matched = [];
    if (cited.endCanon) {
      const start = Number(cited.canon);
      const end = Number(cited.endCanon);
      const lo = Math.min(start, end);
      const hi = Math.max(start, end);
      const cap = Math.min(hi, lo + 250);
      for (let num = lo; num <= cap; num += 1) {
        const bucket = idx.byCanon.get(String(num)) || [];
        for (let i = 0; i < bucket.length; i += 1) {
          matched.push(bucket[i]);
        }
      }
    } else {
      matched = (idx.byCanon.get(cited.canon) || []).slice();
    }

    if (cited.line) {
      matched = matched.filter(function (entry) { return entry.line === cited.line; });
    }

    return matched.map(function (entry) {
      if (!cited.paragraph && !cited.item) return entry;
      const out = Object.assign({}, entry);
      if (cited.paragraph) out.asked = cited.paragraph;
      if (cited.item) out.asked_item = cited.item;
      const hasParagraph = !cited.paragraph || entry.rows.some(function (row) {
        if (paragraphOf(row) === cited.paragraph) return true;
        if (Array.isArray(row.paragraphs) && row.paragraphs.indexOf(Number(cited.paragraph)) !== -1) {
          return true;
        }
        return false;
      });
      const hasItem = !cited.item || entry.rows.some(function (row) {
        if (itemOf(row) === cited.item) return true;
        if (!paragraphOf(row) && Array.isArray(row.paragraphs)) {
          // Whole-canon row; do not falsely assert missing item without full text check
          return false;
        }
        return false;
      });
      if (!hasParagraph || !hasItem) out.asked_missing = true;
      return out;
    });
  }

  /** Explain why a parsed citation returned no rows (out of bounds vs not yet carried). */
  function explainMissingCitation(cited, activeLine) {
    if (!cited) return '';
    const lineId = cited.line || activeLine || '';
    if (cited.grammar && cited.grammar !== 'modern-code') {
      return 'That classical Corpus Iuris Canonici citation is not carried in the loaded catalog.';
    }
    const num = Number(cited.canon);
    if (lineId && CODE_BOUNDS[lineId] && CODE_BOUNDS[lineId].max) {
      const b = CODE_BOUNDS[lineId];
      if (num < b.min || num > b.max) {
        return 'Canon ' + num + ' does not exist in the ' + b.label + ' (canons ' + b.min + '–' + b.max + ').';
      }
      return 'Canon ' + num + ' falls within the ' + b.label + ' (canons ' + b.min + '–' + b.max + '), but is not carried in this slice.';
    }
    if (num > 2414) {
      return 'Canon ' + num + ' exceeds the highest canon number in any modern Code (1917 CIC: 1–2414; 1983 CIC: 1–1752; 1990 CCEO: 1–1546).';
    }
    return 'Canon ' + num + ' is not carried in the selected body of law.';
  }

  /* ------------------------------------------------------------------------
   * Bilingual Latin + English normalized text search
   * --------------------------------------------------------------------- */

  function normalizeSearchText(text) {
    if (!text) return '';
    let s = String(text);
    if (typeof s.normalize === 'function') {
      s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    }
    return s
      .toLowerCase()
      .replace(/æ/g, 'ae')
      .replace(/œ/g, 'oe')
      .replace(/[^a-z0-9§°]+/g, ' ')
      .trim();
  }

  function makeSnippet(raw, terms, maxLen) {
    const clean = String(raw || '').replace(/\s+/g, ' ').trim();
    if (!clean) return '';
    const cap = maxLen || 160;
    if (clean.length <= cap) return clean;
    const lower = normalizeSearchText(clean);
    let pos = -1;
    for (let i = 0; i < terms.length; i += 1) {
      const at = lower.indexOf(terms[i]);
      if (at !== -1 && (pos === -1 || at < pos)) pos = at;
    }
    const start = pos > 40 ? Math.max(0, pos - 40) : 0;
    const slice = clean.slice(start, start + cap).trim();
    return (start > 0 ? '…' : '') + slice + (start + cap < clean.length ? '…' : '');
  }

  /**
   * Search bilingual law shards, acts, and divisions.
   * Returns { canons: [...], acts: [...], divisions: [...] } ranked by relevance.
   */
  function searchLaw(query, options) {
    const opts = options || {};
    const normQuery = normalizeSearchText(query);
    if (!normQuery) return { canons: [], acts: [], divisions: [] };
    const terms = normQuery.split(' ').filter(Boolean);
    const lineFilter = opts.line || '';
    const langFilter = opts.lang || 'all'; // 'all' | 'la' | 'en'
    const limit = opts.limit || 60;

    function matchesAll(haystack) {
      for (let i = 0; i < terms.length; i += 1) {
        if (haystack.indexOf(terms[i]) === -1) return false;
      }
      return true;
    }

    const canonHits = [];
    const shards = opts.shards || [];
    for (let s = 0; s < shards.length; s += 1) {
      const shard = shards[s];
      if (!shard || !Array.isArray(shard.units)) continue;
      if (lineFilter && shard.line !== lineFilter) continue;
      for (let i = 0; i < shard.units.length; i += 1) {
        const entry = shard.units[i];
        const la = langFilter === 'en' ? '' : (entry.la || '');
        const en = langFilter === 'la' ? '' : (entry.en || '');
        const rub = entry.r || '';
        const inter = entry.i || '';
        const sn = entry.sn || '';
        const normName = normalizeSearchText(entry.n || entry.u);
        const normLa = normalizeSearchText(la);
        const normEn = normalizeSearchText(en);
        const normRub = normalizeSearchText(rub);
        const normInter = normalizeSearchText(inter);
        const normSn = normalizeSearchText(sn);
        const combined = [normName, normLa, normEn, normRub, normInter, normSn].join(' ');
        if (!matchesAll(combined)) continue;

        let score = 0;
        let matchedIn = [];
        let snippet = '';
        if (normName.indexOf(normQuery) !== -1) { score += 50; matchedIn.push('citation'); }
        if (normLa && matchesAll(normLa)) {
          score += normLa.indexOf(normQuery) !== -1 ? 40 : 25;
          matchedIn.push('Latin text');
          if (!snippet) snippet = makeSnippet(la, terms);
        }
        if (normEn && matchesAll(normEn)) {
          score += normEn.indexOf(normQuery) !== -1 ? 35 : 22;
          matchedIn.push('English working translation');
          if (!snippet) snippet = makeSnippet(en, terms);
        }
        if (normInter && matchesAll(normInter)) {
          score += 20;
          matchedIn.push('authentic interpretation');
          if (!snippet) snippet = makeSnippet(inter, terms);
        }
        if (normSn && matchesAll(normSn)) {
          score += 18;
          matchedIn.push('note');
          if (!snippet) snippet = makeSnippet(sn, terms);
        }
        if (normRub && matchesAll(normRub)) {
          score += 12;
          matchedIn.push('division rubric');
          if (!snippet) snippet = makeSnippet(rub, terms);
        }
        if (!matchedIn.length) {
          score += 10;
          matchedIn.push('combined fields');
          snippet = makeSnippet(la || en || inter || rub, terms);
        }
        canonHits.push({
          unit: entry.u,
          name: entry.n,
          line: shard.line,
          division: entry.d,
          order: entry.o || 0,
          standing: Boolean(entry.s),
          score: score,
          matchedIn: matchedIn,
          snippet: snippet,
          translationStatus: entry.ts || ''
        });
      }
    }
    canonHits.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      if (a.line !== b.line) return a.line.localeCompare(b.line);
      return (a.order || 0) - (b.order || 0);
    });

    const actHits = [];
    const stations = opts.stations || [];
    for (let i = 0; i < stations.length; i += 1) {
      const st = stations[i];
      if (lineFilter && st.line !== lineFilter) continue;
      const hay = normalizeSearchText([
        st.id, st.title, st.instrument, st.authority, st.date, st.effective_date,
        st.kind, st.act_class, st.citation, st.effect
      ].filter(Boolean).join(' '));
      if (!matchesAll(hay)) continue;
      let score = 15;
      if (normalizeSearchText(st.title || '').indexOf(normQuery) !== -1) score += 30;
      if (normalizeSearchText(st.instrument || '').indexOf(normQuery) !== -1) score += 25;
      if (normalizeSearchText(st.authority || '').indexOf(normQuery) !== -1) score += 20;
      actHits.push({
        id: st.id,
        title: st.title,
        date: st.date,
        effective_date: st.effective_date || '',
        line: st.line,
        authority: st.authority || '',
        act_class: st.act_class || '',
        score: score,
        snippet: makeSnippet(st.effect || st.citation || st.instrument || '', terms)
      });
    }
    actHits.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return String(b.date || '').localeCompare(String(a.date || ''));
    });

    const divisionHits = [];
    const divisions = opts.divisions || [];
    for (let i = 0; i < divisions.length; i += 1) {
      const dv = divisions[i];
      const dvId = groupOf(dv) || dv.id || '';
      const hay = normalizeSearchText([dvId, dv.designation, dv.title, dv.latin_title, dv.note].filter(Boolean).join(' '));
      if (!matchesAll(hay)) continue;
      divisionHits.push({
        id: dvId,
        designation: dv.designation || '',
        title: dv.title || '',
        latin_title: dv.latin_title || '',
        note: dv.note || ''
      });
    }

    return {
      canons: canonHits.slice(0, limit),
      totalCanons: canonHits.length,
      acts: actHits.slice(0, 30),
      totalActs: actHits.length,
      divisions: divisionHits.slice(0, 30),
      totalDivisions: divisionHits.length
    };
  }

  function matches(row, query) {
    const needle = normalizeSearchText(query);
    if (!needle) return true;
    const hay = normalizeSearchText([
      row.unit, row.slot, row.name, row.citation_label, groupOf(row), row.line,
      (row.divisions || []).map(function (d) { return [d.designation, d.title, d.latin_title].join(' '); }).join(' ')
    ].join(' '));
    return hay.indexOf(needle) !== -1;
  }

  /* ------------------------------------------------------------------------
   * Structure tree (single unplaced node + preserved canonical division order)
   * --------------------------------------------------------------------- */

  const titles = new Map();
  const latinTitles = new Map();
  const groupOrder = new Map();
  const groupParent = new Map();
  const groupDesignation = new Map();

  function learnGroups(payload) {
    groupsIn(payload).forEach(function (group, idx) {
      const id = groupOf(group) || group.id;
      if (!id) return;
      const key = String(id);
      const label = group.title || group.designation || '';
      if (label) titles.set(key, label);
      if (group.latin_title) latinTitles.set(key, String(group.latin_title));
      if (group.designation) groupDesignation.set(key, String(group.designation));
      if (group.within) groupParent.set(key, String(group.within));
      groupOrder.set(key, typeof group.order === 'number' ? group.order : idx);
    });
  }

  function groupLabel(id) {
    return titles.get(String(id)) || String(id || '');
  }

  function groupLatinTitle(id) {
    return latinTitles.get(String(id)) || '';
  }

  function chainOf(row) {
    const stated = row && (row.divisions || row.ancestors);
    if (Array.isArray(stated) && stated.length) {
      return stated.map(function (step, position) {
        const id = step.id || step.division || step.mass || String(position);
        return {
          kind: step.kind || step.designation || '',
          id: String(id),
          label: step.label || step.title || groupLabel(id),
          latin_title: step.latin_title || groupLatinTitle(id)
        };
      });
    }
    const only = groupOf(row);
    if (!only) return [];
    const chain = [];
    const seen = new Set();
    let cur = only;
    while (cur && !seen.has(cur)) {
      seen.add(cur);
      chain.push({
        kind: groupDesignation.get(cur) || '',
        id: cur,
        label: groupLabel(cur),
        latin_title: groupLatinTitle(cur)
      });
      cur = groupParent.get(cur) || '';
    }
    chain.reverse();
    return chain;
  }

  function tree(rows) {
    const roots = [];
    const at = new Map();
    let unplacedNode = null;

    canons(rows).sort(function (a, b) { return byOrder(a.rows[0], b.rows[0]); })
      .forEach(function (entry) {
        const chain = chainOf(entry.rows[0]);
        if (!chain.length) {
          if (!unplacedNode) {
            unplacedNode = {
              id: 'unplaced', key: 'unplaced', kind: '', label: 'Unplaced canons',
              latin_title: '', children: [], canons: [], unplaced: true
            };
            roots.push(unplacedNode);
          }
          unplacedNode.canons.push(entry);
          return;
        }
        let siblings = roots;
        let key = '';
        let node = null;
        chain.forEach(function (step) {
          key = key ? key + ' ' + step.id : step.id;
          node = at.get(key);
          if (!node) {
            node = {
              id: step.id, key: key, kind: step.kind, label: step.label,
              latin_title: step.latin_title || '', children: [], canons: []
            };
            at.set(key, node);
            siblings.push(node);
          }
          siblings = node.children;
        });
        node.canons.push(entry);
      });

    function sortNodes(list) {
      list.sort(function (a, b) {
        if (a.unplaced !== b.unplaced) return a.unplaced ? 1 : -1;
        const ao = groupOrder.has(a.id) ? groupOrder.get(a.id) : Number.MAX_SAFE_INTEGER;
        const bo = groupOrder.has(b.id) ? groupOrder.get(b.id) : Number.MAX_SAFE_INTEGER;
        if (ao !== bo) return ao - bo;
        return String(a.id).localeCompare(String(b.id));
      });
      list.forEach(function (n) {
        n.canons.sort(function (x, y) { return byOrder(x.rows[0], y.rows[0]); });
        sortNodes(n.children);
      });
    }
    sortNodes(roots);
    return roots;
  }

  function countIn(node) {
    return node.canons.length + node.children.reduce(function (total, child) {
      return total + countIn(child);
    }, 0);
  }

  /* ------------------------------------------------------------------------
   * Acts
   * --------------------------------------------------------------------- */

  function magnitude(station) {
    const changed = (station && station.changed) || {};
    const containers = changed[vocabulary.group_key + '_touched'];
    return (changed.units_entered || 0) + (changed.units_gone || 0) +
      (changed.units_changed || 0) + (changed.unestablished || 0) +
      (containers || changed.divisions_touched || changed.masses_touched || 0) +
      (changed.interpretations || 0);
  }

  function containersTouched(changed) {
    if (!changed) return 0;
    return changed[vocabulary.group_key + '_touched'] ||
      changed.divisions_touched || changed.masses_touched || 0;
  }

  function byDate(stations) {
    return (stations || []).map(function (station, position) {
      return { station: station, position: position };
    }).sort(function (a, b) {
      const left = String(a.station.date || '');
      const right = String(b.station.date || '');
      if (left !== right) return left < right ? -1 : 1;
      return a.position - b.position;
    }).map(function (row) { return row.station; });
  }

  /* ------------------------------------------------------------------------
   * Canon body states (present / withheld / unread) + working translation
   * --------------------------------------------------------------------- */

  const PRESENT = 'present';
  const WITHHELD = 'withheld';
  const UNREAD = 'unread';

  function bodyOf(side) {
    if (!side) {
      return {
        state: UNREAD, text: '', reason: '', established: '',
        translation: '', translation_status: ''
      };
    }
    const text = side.text || side.incipit || '';
    const established = side.established_at || '';
    const translation = side.translation ? String(side.translation) : '';
    const translationStatus = side.translation_status ? String(side.translation_status) : '';
    if (text) {
      return {
        state: PRESENT, text: String(text), reason: '', established: established,
        translation: translation, translation_status: translationStatus
      };
    }
    if (side.withheld) {
      return {
        state: WITHHELD, text: '', reason: String(side.withheld), established: established,
        translation: translation, translation_status: translationStatus
      };
    }
    return {
      state: UNREAD, text: '', reason: '', established: established,
      translation: translation, translation_status: translationStatus
    };
  }

  function editionsOf(side) {
    const held = side && side.editions;
    if (!Array.isArray(held) || !held.length) return [];
    return held.map(function (edition, position) {
      return {
        id: edition.edition || edition.id || String(position),
        label: edition.label || edition.edition || edition.language || edition.id || '',
        language: edition.language || '',
        body: bodyOf(edition)
      };
    });
  }

  /* ------------------------------------------------------------------------
   * Authentic interpretations (accurately distinguishing 1917 c. 17 §2 & 1983 c. 16 §2)
   * --------------------------------------------------------------------- */

  const INTERPRETED = 'interpreted';

  const FORCE_WORDS = {
    declarative: 'declarative — it declares words certain in themselves and has ' +
      'retroactive force (under 1983 c. 16 §2 it must still be promulgated; ' +
      '1917 c. 17 §2 exempted it from promulgation)',
    restrictive: 'restrictive — it narrows the law, is not retroactive, and must be promulgated',
    extensive: 'extensive — it widens the law, is not retroactive, and must be promulgated',
    'explaining-a-doubt': 'explaining a doubtful law — it is not retroactive and must be promulgated',
    unstated: 'the record does not state which force this interpretation has'
  };

  function forceWords(force) {
    return FORCE_WORDS[force] || FORCE_WORDS.unstated;
  }

  const PAPAL_ACT_WORDS = {
    'publicari-iussit':
      'The Pope, informed of the decision, ordered it published (curial formula; does not by itself declare retroactive force).',
    'confirmavit-et-promulgari-iussit':
      'The Pope confirmed the decision and ordered it promulgated (under 1983 c. 16 §2 all authentic interpretations per modum legis require promulgation).',
    'publici-iuris-fieri-iussit':
      'The Pope ordered the decision made public, with no audience recorded.',
    unstated:
      'The record does not state how the Pope disposed of this decision.'
  };

  function papalActWords(act) {
    return PAPAL_ACT_WORDS[act] || PAPAL_ACT_WORDS.unstated;
  }

  function isInterpretation(stop) {
    return Boolean(stop && (stop.state === INTERPRETED || stop.interpretation));
  }

  return {
    KIND: KIND,
    PRESENT: PRESENT,
    WITHHELD: WITHHELD,
    UNREAD: UNREAD,
    INTERPRETED: INTERPRETED,
    CODE_BOUNDS: CODE_BOUNDS,

    readVocabulary: readVocabulary,
    words: words,
    groupsIn: groupsIn,
    groupOf: groupOf,
    learnGroups: learnGroups,
    groupLabel: groupLabel,
    groupLatinTitle: groupLatinTitle,

    parseCitation: parseCitation,
    explainMissingCitation: explainMissingCitation,
    normalizeSearchText: normalizeSearchText,
    searchLaw: searchLaw,
    numberOf: numberOf,
    canonOf: canonOf,
    paragraphOf: paragraphOf,
    itemOf: itemOf,
    citationOf: citationOf,
    canonCitation: canonCitation,
    orderOf: orderOf,
    byOrder: byOrder,
    canons: canons,
    find: find,
    matches: matches,

    chainOf: chainOf,
    tree: tree,
    countIn: countIn,

    magnitude: magnitude,
    containersTouched: containersTouched,
    byDate: byDate,

    bodyOf: bodyOf,
    editionsOf: editionsOf,

    forceWords: forceWords,
    papalActWords: papalActWords,
    isInterpretation: isInterpretation
  };
}));
