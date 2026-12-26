/* Public, form-qualified Proper discovery. The index contains no body text.
 *
 * A reader may ask by English or Latin title, first words, saint, Bible
 * passage, day of the month, or an everyday name such as "wedding" or "Low
 * Sunday". The everyday names arrive with the index (`names`; their table is
 * src/sources/calendars/everyday-names.yaml). They only help to find a Mass;
 * they never rename it or decide which Mass belongs to a civil date.
 */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.TriptychProperSearch = api;
})(typeof window === 'object' ? window : null, function () {
  const LIMIT = 20;

  function normalized(value) {
    return String(value || '').toLowerCase().replace(/æ/g, 'ae').replace(/œ/g, 'oe')
      .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/[^a-z0-9]+/g, ' ').trim().replace(/\s+/g, ' ');
  }

  // Latin books print both "Jubilate" and "Iubilate"; a reader may type either.
  function folded(value) { return normalized(value).replace(/j/g, 'i'); }

  // One word a reader may type, and how the titles of either language begin it.
  const WORDS = {};
  [
    ['saint saints st sts', 'saint sanct s ss'], ['john', 'john ioann'], ['peter', 'peter petr'],
    ['paul', 'paul'], ['james', 'iames iacob'], ['mary', 'mary mari'], ['andrew', 'andre'],
    ['stephen', 'stephen stephan'], ['lawrence laurence', 'lawrence laurent'], ['matthew', 'matth'],
    ['mark', 'mark marc'], ['luke', 'luke lucae'], ['anthony antony', 'anthony anton'],
    ['george', 'georg'], ['catherine katherine', 'cathar cather'], ['agnes', 'agnes agnet'],
    ['lucy', 'lucy luciae'], ['cecilia', 'cecil caecil'], ['gregory', 'gregor'], ['ambrose', 'ambros'],
    ['jerome', 'ierom hieronym'], ['augustine', 'augustin'], ['thomas', 'thom'],
    ['ignatius', 'ignat'], ['teresa theresa therese', 'teres theres'], ['clare', 'clare clarae'],
    ['nicholas', 'nichol nicol'], ['barnabas', 'barnab'], ['bartholomew', 'bartholom'],
    ['jude', 'iude iudae'], ['anne', 'anne annae'], ['timothy', 'timoth'], ['titus', 'tit'],
    ['innocents', 'innocent'], ['angel angels', 'angel'], ['guardian', 'guardian custod'],
    ['apostle apostles', 'apost'], ['virgin virgins', 'virg'], ['martyr martyrs', 'martyr'],
    ['bishop bishops', 'bishop episcop pontific'], ['pope popes', 'pope papae pontific'],
    ['abbot abbots', 'abbot abbat'], ['doctor doctors', 'doctor'], ['pastor pastors', 'pastor'],
    ['king', 'king regis'], ['lord', 'lord domin'], ['blood', 'blood sanguin'],
    ['body', 'body corpor corpus'], ['heart', 'heart cordis'], ['cross', 'cross cruc'],
    ['name', 'name nomin'], ['rosary', 'rosar'], ['annunciation', 'annunc annunt'],
    ['purification', 'purificat'], ['visitation', 'visitat'], ['presentation', 'presentat praesentat'],
    ['transfiguration', 'transfigurat'], ['conception', 'concept'], ['immaculate', 'immaculat'],
    ['epiphany', 'epiphan'], ['exaltation', 'exaltat'], ['conversion', 'convers'],
    ['nativity', 'nativ'], ['dedication', 'dedicat'], ['church', 'church eccles'],
    ['sorrows', 'sorrow dolor'], ['dead', 'dead defunct departed'], ['souls', 'souls defunct departed'],
    ['common commons', 'commun common'], ['sunday', 'sunday dominica']
  ].forEach(function (entry) {
    entry[0].split(' ').forEach(function (word) { WORDS[word.replace(/j/g, 'i')] = entry[1].split(' '); });
  });
  const SMALL_WORDS = new Set(['the', 'of', 'a', 'an', 'and', 'on', 'in', 'for', 'feast', 'day']);

  /** The words of an everyday name, without what makes no difference to it. */
  function spoken(value) {
    return folded(value).split(' ').filter(function (word) {
      return word && !SMALL_WORDS.has(word) && !/^(?:s|mass|masses|missa|missae)$/.test(word);
    }).map(function (word) {
      if (/^(?:st|sts|ss|saints)$/.test(word)) return 'saint';
      return word.length > 4 ? word.replace(/s$/, '') : word;
    });
  }

  const nameCache = new WeakMap();

  /** The everyday name a query is, or with `loosely` the longest one inside it. */
  function named(index, query, loosely) {
    const names = index && index.names || [];
    if (!names.length) return null;
    if (!nameCache.has(index)) {
      nameCache.set(index, names.flatMap(function (row) {
        return row.words.map(function (word) { return { row: row, words: spoken(word) }; });
      }));
    }
    const asked = spoken(query);
    if (!asked.length) return null;
    const held = nameCache.get(index);
    const same = held.find(function (one) { return one.words.join(' ') === asked.join(' '); });
    if (same || !loosely) return same ? same.row : null;
    const within = held.filter(function (one) {
      return one.words.length && one.words.every(function (word) { return asked.includes(word); });
    }).sort(function (left, right) { return right.words.length - left.words.length; })[0];
    return within ? within.row : null;
  }

  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
    'October', 'November', 'December'];

  /** "2 November" and "November 2" name the books' own fixed date, 11-02. */
  function monthDay(wanted) {
    const match = /^(?:(\d{1,2})(?:st|nd|rd|th)? ([a-z]{3,})|([a-z]{3,}) (\d{1,2})(?:st|nd|rd|th)?)$/.exec(wanted);
    if (!match) return null;
    const month = MONTHS.findIndex(function (name) {
      return name.toLowerCase().startsWith((match[2] || match[3]).replace(/^ian/, 'jan').replace(/^iu/, 'ju'));
    });
    const day = Number(match[1] || match[4]);
    return month < 0 || day < 1 || day > 31 ? null
      : String(month + 1).padStart(2, '0') + ' ' + String(day).padStart(2, '0');
  }

  const rowCache = new WeakMap();

  function prepared(row) {
    let entry = rowCache.get(row);
    if (entry) return entry;
    const names = [row.name, row.titles && row.titles.en, row.titles && row.titles.la].filter(Boolean).map(folded);
    const name = names[0] || '';
    const key = folded(row.key);
    const incipits = (row.incipits || []).map(function (item) { return folded(item.text); });
    const citations = (row.citations || []).map(function (item) { return folded(item.ref); });
    const fields = names.concat([key, folded(row.kind), folded(row.season),
      folded(row.fixed_date), folded(row.form_name), folded(row.form_id)])
      .concat(incipits)
      .concat(citations)
      // Public witness labels only, as the status line promises: a witness's
      // machine id can carry a date (an artifact made 2026-11-14), and a
      // civil-date query must never match a mass through it.
      .concat((row.witnesses || []).map(function (item) { return folded(item.label); }))
      .join(' ');
    entry = { fields: fields, titles: ' ' + names.join(' ') + ' ' + key + ' ', name: name, names: names, key: key,
      date: folded(row.fixed_date), incipits: incipits, citations: citations };
    rowCache.set(row, entry);
    return entry;
  }

  /** A query's words, without the small ones unless it has no others. */
  function tokensOf(query) {
    const all = folded(query).split(' ').filter(Boolean);
    const kept = all.filter(function (word) { return !SMALL_WORDS.has(word); });
    return kept.length ? kept : all;
  }

  function begins(text, word) {
    // "s" and "ss" are whole words in a Latin title, never the start of one.
    return text.includes(' ' + word + (word.length < 3 ? ' ' : ''));
  }

  const SAINT_WORDS = new Set(['saint', 'saints', 'st', 'sts']);

  function matchesPrepared(entry, tokens) {
    // "St Luke" asks for a person: only a title answers it, not every Mass
    // whose Gospel is from Luke.
    if (tokens.some(function (token) { return SAINT_WORDS.has(token); })) {
      return tokens.every(function (token) {
        return begins(entry.titles, token) || (WORDS[token] || []).some(function (word) {
          return begins(entry.titles, word);
        });
      });
    }
    // With a number the query is a passage or a date ("Luke 10"), and "Luke"
    // there is the book, not the saint kept on 18 October.
    const numbered = tokens.some(function (token) { return /^\d/.test(token); });
    return tokens.length > 0 && tokens.every(function (token) {
      return entry.fields.includes(token) || !numbered && (WORDS[token] || []).some(function (word) {
        return begins(entry.titles, word);
      });
    });
  }

  function matches(row, query) { return matchesPrepared(prepared(row), tokensOf(query)); }

  function scorePrepared(entry, wanted, tokens) {
    if (entry.names.includes(wanted) || entry.key === wanted) return 0;
    if (entry.names.some(function (name) { return name.startsWith(wanted); })) return 1;
    if (entry.names.some(function (name) { return name.includes(wanted); })) return 2;
    if (entry.incipits.some(function (text) { return text.startsWith(wanted); })) return 3;
    if (tokens.every(function (token) {
      return entry.titles.includes(' ' + token) || (WORDS[token] || []).some(function (word) {
        return begins(entry.titles, word);
      });
    })) return 4;
    if (entry.incipits.some(function (text) { return text.includes(wanted); })) return 5;
    if (entry.citations.some(function (text) { return text.includes(wanted); })) return 6;
    return 7;
  }

  /** The rows a name means, in the order of its table. */
  function meantRows(index, name) {
    const meant = name ? name.masses : [];
    return index.rows.map(function (row, ordinal) {
      return { row: row, ordinal: ordinal, score: meant.indexOf(row.key) - meant.length };
    }).filter(function (hit) { return meant.includes(hit.row.key); }).sort(function (left, right) {
      return left.score - right.score || left.ordinal - right.ordinal;
    });
  }

  function find(index, query) {
    if (!index || !Array.isArray(index.rows)) return [];
    const wanted = folded(query);
    if (!wanted) return [];
    const tokens = tokensOf(query);
    const name = named(index, query);
    const meant = name ? name.masses : [];
    const date = monthDay(wanted);
    const results = [];
    index.rows.forEach(function (row, ordinal) {
      const entry = prepared(row);
      let score = null;
      // The Masses a name means come first, in the order of its table.
      if (meant.includes(row.key)) score = meant.indexOf(row.key) - meant.length;
      else if (date && entry.date === date) score = 0.5;
      if (matchesPrepared(entry, tokens)) {
        const own = scorePrepared(entry, wanted, tokens);
        score = score === null ? own : Math.min(score, own);
      }
      if (score !== null) results.push({ row: row, ordinal: ordinal, score: score });
    });
    // "Funeral readings" and "Catholic wedding" still ask for a Mass.
    if (!results.length) return meantRows(index, named(index, query, true));
    return results.sort(function (left, right) {
      return left.score - right.score || left.ordinal - right.ordinal;
    });
  }

  /** The title a page shows in its reader's language, or the row's own name. */
  function shownTitle(row) {
    const T = typeof window === 'object' && window.Triptych;
    return T && T.titleOf ? T.titleOf(row) : { text: row.name || row.key, lang: null };
  }

  /** The title in the page's other language, where the row has one. */
  function otherTitle(row, title) {
    const lang = title.lang === 'la' ? 'en' : 'la';
    const text = title.lang && row.titles && row.titles[lang];
    return text && text !== title.text ? { text: text, lang: lang } : null;
  }

  /** The title, and the second one where the page or its caller shows both. */
  function titleSpan(row, both) {
    const T = window.Triptych;
    const title = shownTitle(row);
    const span = document.createElement('span');
    if (!title.lang) { span.textContent = title.text; return span; }
    span.appendChild(T.titleNode('span', row));
    const beside = title.second || both && otherTitle(row, title);
    if (beside) {
      const second = document.createElement('span');
      second.className = 'proper-title-second';
      second.textContent = beside.text;
      second.lang = beside.lang;
      span.append(' · ', second);
    }
    return span;
  }

  /** Why a row was found, where its title and date do not already show it. */
  function preview(row, query, name) {
    const wanted = folded(query);
    const year = function (item) { return item.cycle ? ' (Year ' + item.cycle + ')' : ''; };
    const shown = shownTitle(row);
    const hits = [
      ...['la', 'en'].filter(function (lang) {
        return row.titles && row.titles[lang] && row.titles[lang] !== shown.text &&
          !(shown.second && shown.second.text === row.titles[lang]);
      }).map(function (lang) { return { value: row.titles[lang], label: LANGUAGES[lang] + ' title', lang: lang }; }),
      ...(row.incipits || []).map(function (item) {
        return { value: item.text, label: item.slot + year(item) + ' begins' };
      }),
      ...(row.citations || []).map(function (item) {
        return { value: item.ref, label: item.slot + year(item) };
      }),
      ...(row.witnesses || []).map(function (item) {
        return { value: item.label, label: (LANGUAGES[item.lang] || item.lang) + ' translation' };
      })
    ];
    const hit = hits.find(function (one) {
      return one.value && folded(one.value).includes(wanted);
    });
    if (hit || !name || !name.masses.includes(row.key) || shown.lang !== 'la') return hit || null;
    // "Wedding" found "Missa votiva pro sponsis": the English title says why.
    return hits.find(function (one) { return one.lang === 'en'; }) || null;
  }

  const LANGUAGES = { la: 'Latin', en: 'English', es: 'Spanish' };
  const SEASONS = {
    advent: 'Advent', christmas: 'Christmas', christmastide: 'Christmas', epiphanytide: 'After Epiphany',
    septuagesima: 'Before Lent', lent: 'Lent', passiontide: 'Passiontide', 'holy-week': 'Holy Week',
    triduum: 'Easter Triduum', easter: 'Easter', paschaltide: 'Easter', 'after-pentecost': 'After Pentecost',
    'resumed-sundays': 'After Pentecost', 'ordinary-time': 'Ordinary Time',
    'solemnities-of-the-lord': 'Solemnity in Ordinary Time'
  };

  function dateLabel(value) {
    const match = /^(\d{2})-(\d{2})$/.exec(value || '');
    return match ? Number(match[2]) + ' ' + MONTHS[Number(match[1]) - 1] : null;
  }

  /** The day or season a Mass belongs to, in words. */
  function occasion(row) {
    const date = dateLabel(row.fixed_date || row.date);
    if (date) return date;
    if (row.kind === 'common') return 'Common';
    const season = listSeason(row);
    if (!season) return null;
    return SEASONS[season] || season.charAt(0).toUpperCase() + season.slice(1).replace(/-/g, ' ');
  }

  /** Which languages this Mass's own prayers can be read in here. */
  function coverage(row) {
    const languages = (row.coverage && row.coverage.languages || []).filter(function (one) {
      return LANGUAGES[one.lang] && one.occurrences;
    });
    if (!languages.length) return 'Scripture only: every text comes from the Bible you choose.';
    const joined = function (values) {
      return values.length < 2 ? values.join('') : values.slice(0, -1).join(', ') + ' and ' + values[values.length - 1];
    };
    const whole = languages.filter(function (one) { return one.available === one.occurrences; });
    const part = languages.filter(function (one) { return one.available > 0 && one.available < one.occurrences; });
    const said = [];
    if (whole.length) said.push('Prayers in ' + joined(whole.map(function (one) { return LANGUAGES[one.lang]; })));
    if (part.length) said.push((said.length ? 'some' : 'Some prayers') + ' in ' + joined(part.map(function (one) {
      return LANGUAGES[one.lang] + ' (' + one.available + ' of ' + one.occurrences + ')';
    })));
    return said.length ? said.join('; ') + '.' : 'Its own prayers cannot be shown here yet; its Scripture can.';
  }

  /* Formulary-list presentation. The order, the display season and each note
   * arrive with the data (`listing`, stamped by mass-propers; see
   * guidance/liturgy/roman-1962-propers.md § Reader list presentation). These
   * helpers only read them, so the web browse list, its search results and the
   * terminal reader show the same groups, marks and notes. */
  const LIST_MARKS = ['†', '‡', '§'];

  /** The season group a list shows an entry in: the stated list season, else its own. */
  function listSeason(entry) {
    return entry && (entry.listing && entry.listing.season || entry.season) || null;
  }

  /** The distinct notes a list's marked entries refer to, each with its mark, in list order. */
  function listNotes(entries) {
    const notes = [];
    (entries || []).forEach(function (entry) {
      const text = entry && entry.listing && entry.listing.note;
      if (!text || notes.some(function (note) { return note.text === text; })) return;
      notes.push({ mark: LIST_MARKS[notes.length] || '*'.repeat(notes.length + 1), text: text });
    });
    return notes;
  }

  /** The mark an entry carries among `notes`, or the empty string. */
  function listMark(entry, notes) {
    const text = entry && entry.listing && entry.listing.note;
    const note = text && (notes || []).find(function (one) { return one.text === text; });
    return note ? note.mark : '';
  }

  /** Write `notes` under a list and name them its description, or clear both. */
  function showListNotes(element, select, notes) {
    if (!element) return;
    element.textContent = (notes || []).map(function (note) {
      return note.mark + ' ' + note.text;
    }).join(' ');
    const empty = !(notes || []).length;
    element.hidden = empty;
    const wrap = element.parentElement && element.parentElement.classList.contains('formulary-notes-disclosure')
      ? element.parentElement : null;
    if (wrap) {
      wrap.hidden = empty;
      if (empty) wrap.open = false;
    }
    if (empty) select.removeAttribute('aria-describedby');
    else select.setAttribute('aria-describedby', element.id);
  }

  /** What a name asks for and this missal has, but the library does not hold yet. */
  function notHere(index, query) {
    const name = named(index, query) || (find(index, query).length ? null : named(index, query, true));
    return name && name.not_here || null;
  }

  const ORDINAL = /^(?:first|second|third|[a-z]+th)\b/;
  // Words of a saint's title that both missals may put differently.
  const RANKS = new Set(['confessor', 'priest', 'religious', 'widow', 'deacon', 'virgin', 'and', 'of', 'the', 'church']);

  // Two saints of one name are told apart by these.
  const OFFICES = ['pope', 'bishop', 'abbot', 'king', 'queen'];

  function titled(mass) {
    const parts = String(mass.titles && mass.titles.en || mass.name || '').split(',');
    return { lead: normalized(parts[0]).replace(/^the /, ''),
      ranks: normalized(parts.slice(1).join(' ')).split(' ').filter(function (word) { return word && !RANKS.has(word); }) };
  }

  /**
   * The Mass of another missal that answers to this one: the same key, else the
   * same everyday name, else one saint or feast of the same title. A Sunday
   * numbered from another day, and a namesake of another rank, are not it.
   * `held` and `other` are the two search indexes; `masses` the other's list.
   */
  function counterpart(mass, held, other, masses) {
    const own = titled(mass);
    const same = masses.find(function (one) { return one.key === mass.key; });
    if (same) {
      const lead = titled(same).lead;
      if (lead === own.lead || !ORDINAL.test(lead) || !ORDINAL.test(own.lead)) return { mass: same, notHere: null };
    }
    const name = (held && held.names || []).find(function (one) { return one.masses[0] === mass.key; });
    const answer = name && named(other, name.words[0]);
    if (answer) {
      const meant = answer.not_here ? null : masses.find(function (one) { return one.key === answer.masses[0]; });
      return { mass: meant || null, notHere: answer.not_here };
    }
    const alike = masses.filter(function (one) { return titled(one).lead === own.lead; });
    const ranks = alike.length === 1 ? titled(alike[0]).ranks : [];
    const agrees = alike.length === 1 && (!ranks.length || !own.ranks.length ||
      ranks.some(function (word) { return own.ranks.includes(word); }) &&
      OFFICES.every(function (word) { return ranks.includes(word) === own.ranks.includes(word); }));
    return { mass: agrees ? alike[0] : null, notHere: null };
  }

  const HINT = 'Search by title, saint, Bible passage, date, or the first words of a chant or prayer, in English or Latin.';

  /* The seasonal index: every Mass of the loaded missal once under its season,
   * its day of the month, the Commons, or the last group. */
  const GROUPS = [
    ['advent', 'Advent', ['advent']],
    ['christmas', 'Christmas and Epiphany', ['christmas', 'christmastide', 'epiphanytide']],
    ['lent', 'Lent and Holy Week', ['septuagesima', 'lent', 'passiontide', 'holy-week', 'triduum']],
    ['easter', 'Easter', ['easter', 'paschaltide']],
    ['after-pentecost', 'After Pentecost', ['after-pentecost', 'resumed-sundays']],
    ['ordinary-time', 'Ordinary Time', ['ordinary-time', 'solemnities-of-the-lord']]
  ];
  // Masses no day appoints, by the kind of their section.
  const CHOSEN = [['requiem', 'Masses for the dead'], ['votive', 'Votive Masses'], ['occasional-prayers', 'Occasional prayers']];
  const CHOSEN_LABEL = 'Wedding, funeral and votive Masses';

  /** The heading of such a section. It speaks of weddings only where a wedding Mass is in it. */
  function chosenLabel(kind, masses) {
    const one = CHOSEN.find(function (row) { return row[0] === kind; });
    const wedding = kind === 'votive' && masses.some(function (mass) { return /spous|spons|marriage/i.test(mass.key + ' ' + mass.name); });
    return wedding ? 'Wedding and votive Masses' : one ? one[1] : null;
  }

  const WEEKDAY = /\bweekday\b|\b(?:mon|tues|wednes|thurs|fri|satur)day\b|\bferia\b/i;

  function seasonalIndex(masses) {
    const held = { days: [], common: [], other: [] };
    const seasons = GROUPS.map(function (group) {
      return { id: group[0], label: group[1], seasons: group[2], entries: [] };
    });
    (masses || []).forEach(function (mass) {
      const date = mass.date || mass.fixed_date || null;
      const home = seasons.find(function (group) { return group.seasons.includes(listSeason(mass)); });
      if (mass.kind === 'common') held.common.push(mass);
      else if (home && (mass.kind === 'seasonal' || !dateLabel(date))) home.entries.push(mass);
      else if (dateLabel(date)) held.days.push(mass);
      else held.other.push(mass);
    });
    // Books that print the Lord's birth among the dated feasts keep it there;
    // Christmas also points to it, because that is where a reader looks.
    const christmas = seasons[1].entries;
    const names = new Set(christmas.map(function (mass) { return normalized(mass.name); }));
    const near = held.days.filter(function (mass) {
      const date = mass.date || mass.fixed_date;
      return mass.kind !== 'sanctoral' && (date >= '12-24' || date <= '01-13') && !names.has(normalized(mass.name));
    }).sort(function (left, right) {
      const at = function (mass) { const date = mass.date || mass.fixed_date; return (date >= '12' ? '0' : '1') + date; };
      return at(left).localeCompare(at(right));
    });
    seasons[1].entries = near.concat(christmas);
    const groups = seasons.map(function (group) {
      const weekdays = group.entries.length > 25
        ? group.entries.filter(function (mass) { return WEEKDAY.test(mass.name || ''); }) : [];
      const sections = [{ label: null, entries: group.entries.filter(function (mass) { return !weekdays.includes(mass); }) }];
      if (weekdays.length) sections.push({ label: 'Weekdays', entries: weekdays });
      return { id: group.id, label: group.label, sections: sections };
    });
    const dated = held.days.slice().sort(function (left, right) {
      return (left.date || left.fixed_date).localeCompare(right.date || right.fixed_date);
    });
    groups.push({ id: 'saints', label: 'Saints and feasts by month', sections: MONTHS.map(function (month, index) {
      const prefix = String(index + 1).padStart(2, '0') + '-';
      return { label: month, dated: true, entries: dated.filter(function (mass) {
        return (mass.date || mass.fixed_date).startsWith(prefix);
      }) };
    }) });
    groups.push({ id: 'commons', label: 'Commons', sections: [{ label: null, entries: held.common }] });
    groups.push({ id: 'other', label: CHOSEN_LABEL, sections: CHOSEN.map(function (one) {
      const entries = held.other.filter(function (mass) { return mass.kind === one[0]; });
      return { label: chosenLabel(one[0], entries), entries: entries };
    }).concat({ label: null, entries: held.other.filter(function (mass) {
      return !CHOSEN.some(function (one) { return one[0] === mass.kind; });
    }) }) });
    return groups.map(function (group) {
      const sections = group.sections.filter(function (section) { return section.entries.length; });
      return Object.assign(group, { sections: sections, count: sections.reduce(function (sum, section) {
        return sum + section.entries.length;
      }, 0) });
    }).filter(function (group) { return group.count; });
  }

  /** The page a reader meets before choosing a Mass: a search box and an index.
   * `masses` is the loaded structure's list; the rest are mount()'s options. */
  function landing(options) {
    const make = function (tag, className, text) {
      const node = document.createElement(tag);
      if (className) node.className = className;
      if (text) node.textContent = text;
      return node;
    };
    const edition = options.edition();
    const node = make('div', 'proper-landing');
    const form = make('form', 'proper-search-form proper-landing-search');
    form.setAttribute('role', 'search');
    const label = make('label', null, 'Find a Mass in the ' + options.editionLabel(edition));
    const input = make('input');
    input.type = 'search';
    input.id = 'proper-landing-input';
    input.autocomplete = 'off';
    input.placeholder = 'Requiem, Corpus Christi, Romans 13';
    label.htmlFor = input.id;
    const submit = make('button', 'surface-apply', 'Search');
    submit.type = 'submit';
    const controls = make('div', 'proper-search-controls');
    controls.append(input, submit);
    const status = make('p', 'surface-note');
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    const caveat = make('p', 'surface-note proper-search-caveat');
    caveat.hidden = true;
    const results = make('div');
    form.append(label, controls);
    node.append(form, status, caveat, results);
    mount(Object.assign({}, options, { form: form, input: input, status: status, caveat: caveat, results: results }));

    const notes = listNotes(options.masses);
    const link = function (mass, dated, other) {
      const home = other || edition;
      const row = { key: mass.key, kind: mass.kind, form_id: 'main' };
      const item = make('li');
      if (dated) item.appendChild(make('span', 'proper-landing-date', String(Number((mass.date || mass.fixed_date).slice(3)))));
      const anchor = make('a');
      anchor.append(titleSpan(mass, !!other), !other && listMark(mass, notes) ? ' ' + listMark(mass, notes) : '');
      anchor.href = options.href(home, row);
      anchor.addEventListener('click', function (click) {
        if (click.button !== 0 || click.metaKey || click.ctrlKey || click.altKey || click.shiftKey) return;
        click.preventDefault();
        options.select(home, row);
      });
      item.appendChild(anchor);
      return item;
    };
    /** One line for each everyday name whose Mass another missal has. */
    const addMissing = function (details) {
      details.addEventListener('toggle', async function () {
        if (!details.open || details.dataset.missing) return;
        details.dataset.missing = 'true';
        try {
          const own = await options.loadIndex(edition);
          const absent = (own.names || []).filter(function (name) { return name.not_here; });
          const said = notHere(own, 'votive');
          if (!said) return;
          details.appendChild(make('p', 'proper-not-here', said));
          for (const other of options.others(edition)) {
            const held = await options.loadIndex(other);
            const rows = absent.map(function (name) {
              return (meantRows(held, named(held, name.words[0]))[0] || {}).row;
            }).filter(function (row, at, all) { return row && all.indexOf(row) === at; });
            if (!rows.length) continue;
            details.appendChild(make('h3', null, 'In the ' + options.editionLabel(other)));
            const list = make('ul');
            rows.forEach(function (row) { list.appendChild(link(row, false, other)); });
            details.appendChild(list);
          }
        } catch (_error) {
          delete details.dataset.missing;
          details.appendChild(make('p', 'surface-note', 'This list could not be loaded.'));
        }
      });
      return details;
    };
    const index = make('nav', 'proper-landing-index');
    index.setAttribute('aria-label', 'Masses by season');
    const groups = seasonalIndex(options.masses);
    groups.forEach(function (group) {
      const details = make('details', 'proper-landing-group');
      details.dataset.group = group.id;
      const summary = make('summary', null, group.label);
      summary.appendChild(make('span', 'proper-landing-count', ' ' + group.count));
      details.appendChild(summary);
      // Six hundred links are built only for the groups a reader opens.
      details.addEventListener('toggle', function () {
        if (!details.open || details.dataset.filled) return;
        details.dataset.filled = 'true';
        group.sections.forEach(function (section) {
          if (section.label) details.appendChild(make('h3', null, section.label));
          const list = make('ul');
          section.entries.forEach(function (mass) { list.appendChild(link(mass, section.dated)); });
          details.appendChild(list);
        });
        const used = notes.filter(function (note) {
          return group.sections.some(function (section) { return section.entries.some(function (mass) {
            return listMark(mass, notes) === note.mark;
          }); });
        });
        used.forEach(function (note) { details.appendChild(make('p', 'surface-note', note.mark + ' ' + note.text)); });
      });
      index.appendChild(group.id === 'other' ? addMissing(details) : details);
    });
    if (!groups.some(function (group) { return group.id === 'other'; })) {
      const details = make('details', 'proper-landing-group');
      details.dataset.group = 'other';
      details.appendChild(make('summary', null, CHOSEN_LABEL));
      index.appendChild(addMissing(details));
    }
    node.appendChild(index);
    return node;
  }

  function mount(options) {
    const form = options.form;
    const input = options.input;
    const status = options.status;
    const results = options.results;
    const caveat = options.caveat;
    let serial = 0;

    function clear() {
      serial += 1;
      input.value = '';
      results.replaceChildren();
      caveat.textContent = '';
      caveat.hidden = true;
      status.classList.remove('proper-not-here');
      status.textContent = HINT;
    }

    async function run(event) {
      event.preventDefault();
      const edition = options.edition();
      const query = input.value.trim();
      const request = ++serial;
      results.replaceChildren();
      caveat.hidden = true;
      status.classList.remove('proper-not-here');
      if (!query) {
        status.textContent = 'Type a title, a saint, a Bible passage or the first words of a chant.';
        input.focus();
        return;
      }
      if (!edition || !options.structure(edition)) {
        status.textContent = 'The list of Masses is still loading. Try again in a moment.';
        return;
      }
      status.textContent = 'Searching the ' + options.editionLabel(edition) + '…';
      let index;
      try {
        index = await options.loadIndex(edition);
        if (!index || index.calendar !== edition || !Array.isArray(index.rows)) {
          throw new Error('the discovery index does not match the selected missal');
        }
      } catch (_error) {
        if (request !== serial || edition !== options.edition()) return;
        status.textContent = 'The search list for this missal could not be loaded. You can still browse the Masses by season.';
        return;
      }
      if (request !== serial || edition !== options.edition()) return;
      const context = options.recension(edition);
      if (context) {
        caveat.textContent = context;
        caveat.hidden = false;
      }
      const found = find(index, query);
      const missing = notHere(index, query);
      if (!found.length && !missing) {
        status.textContent = 'No results in the ' + options.editionLabel(edition) +
          ' for “' + query + '”. ' + (/\d{4}/.test(query)
          ? 'Search does not know which Mass falls on a day of a particular year; open Day for that.'
          : 'Try another spelling, a Bible passage, or a date such as 2 November.');
        return;
      }
      const shown = found.slice(0, LIMIT);
      status.textContent = !found.length ? missing
        : found.length + (found.length === 1 ? ' Mass' : ' Masses') + ' in the ' +
          options.editionLabel(edition) + (found.length > LIMIT
          ? '; the closest ' + LIMIT + ' are shown. Add a word to narrow the search.' : '.');
      status.classList.toggle('proper-not-here', !found.length);
      if (found.length && missing) {
        const line = document.createElement('p');
        line.className = 'proper-not-here';
        line.textContent = missing;
        results.appendChild(line);
      }
      if (found.length) results.appendChild(resultList(index, edition, shown, query));
      if (missing) await elsewhere(edition, query, request);
    }

    /** What other missals have under a name whose Masses are not here for this one. */
    async function elsewhere(edition, query, request) {
      for (const other of options.others(edition)) {
        let index = null;
        try { index = await options.loadIndex(other); } catch (_error) { continue; }
        if (request !== serial || edition !== options.edition()) return;
        const found = meantRows(index, named(index, query, true));
        if (!found.length) continue;
        const heading = document.createElement('h3');
        heading.className = 'proper-search-elsewhere';
        heading.textContent = 'In the ' + options.editionLabel(other);
        results.append(heading, resultList(index, other, found.slice(0, LIMIT), query));
      }
    }

    function resultList(index, edition, matches, query) {
      // Marks are the browse list's own: numbered over the whole edition.
      const notes = listNotes(index.rows);
      const name = named(index, query, true);
      const list = document.createElement('ol');
      list.className = 'proper-search-results';
      matches.forEach(function (match) {
        const row = match.row;
        const item = document.createElement('li');
        const link = document.createElement('a');
        link.href = options.href(edition, row);
        link.append(titleSpan(row), row.form_name ? ' · ' + row.form_name : '');
        link.addEventListener('click', function (click) {
          if (click.button !== 0 || click.metaKey || click.ctrlKey || click.altKey || click.shiftKey) return;
          click.preventDefault();
          options.select(edition, row);
        });
        const mark = listMark(row, notes);
        if (mark) link.append(' ' + mark);
        item.appendChild(link);
        const identity = document.createElement('span');
        identity.className = 'proper-search-identity';
        identity.textContent = [index.edition_short, occasion(row)].filter(Boolean).join(' · ');
        item.appendChild(identity);
        const hit = preview(row, query, name);
        if (hit) {
          const line = document.createElement('span');
          line.className = 'proper-search-hit';
          line.textContent = hit.label + ': ';
          const value = document.createElement('span');
          value.textContent = hit.value;
          if (hit.lang) value.lang = hit.lang;
          line.appendChild(value);
          item.appendChild(line);
        }
        const extent = document.createElement('span');
        extent.className = 'proper-search-coverage';
        extent.textContent = coverage(row);
        item.appendChild(extent);
        if (mark) {
          const note = document.createElement('span');
          note.className = 'proper-search-coverage proper-search-note';
          note.textContent = mark + ' ' + row.listing.note;
          item.appendChild(note);
        }
        list.appendChild(item);
      });
      return list;
    }

    form.addEventListener('submit', run);
    clear();
    return Object.freeze({ clear: clear });
  }

  return Object.freeze({ normalized: normalized, matches: matches, find: find, named: named, notHere: notHere, chosenLabel: chosenLabel, counterpart: counterpart,
    coverage: coverage, occasion: occasion, seasonalIndex: seasonalIndex, landing: landing, listSeason: listSeason, listNotes: listNotes, listMark: listMark,
    showListNotes: showListNotes, mount: mount });
});
