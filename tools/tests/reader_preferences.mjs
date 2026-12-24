#!/usr/bin/env node

/* Saved setup, the language control, cross-entrance links and page choices.
 * Synthetic states only: no browser and no generated data. */
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import test from 'node:test';

const require = createRequire(import.meta.url);
const Preferences = require('../../src/web/browser/liturgy/reader-preferences.js');
const Settings = require('../../src/web/browser/liturgy/reader-settings.js');
const Contract = require('../../src/web/browser/liturgy/reader-state.js');

const BIBLES = [
  { id: 'douay-rheims', language: 'en' }, { id: 'king-james-version', language: 'en' },
  { id: 'clementine-vulgate', language: 'la' }, { id: 'torres-amat', language: 'es' }
];

function browser(record = {}, href = 'https://example.test/liturgy/day.html') {
  const held = new Map(Object.entries(record));
  return {
    location: new URL(href), held,
    localStorage: {
      getItem: key => held.has(key) ? held.get(key) : null,
      setItem: (key, value) => held.set(key, String(value)), removeItem: key => held.delete(key)
    }
  };
}
const denied = { location: new URL('https://example.test/liturgy/day.html'),
  get localStorage() { throw new Error('denied'); } };

function page(changes = {}) {
  return {
    edition: { id: 'roman-1962' }, bible: { id: changes.bible || 'douay-rheims' },
    languages: { orations: changes.orations || 'la', ordinary: changes.ordinary },
    requestedMode: changes.mode || 'read',
    options: { ordinary: changes.mode === 'missal', legitimate: changes.variants || {} },
    textDisplay: changes.textDisplay,
    scriptureCompanion: changes.companion ? { id: changes.companion } : undefined,
    apparatus: { why: changes.why === true, rubrics: changes.rubrics !== false,
      sourceNotes: changes.sourceNotes === true, sprinkling: changes.sprinkling === true }
  };
}
const hashOf = link => Object.fromEntries(new URLSearchParams(link.split('#')[1]));

test('every setup key is saved at the reader’s own change, and only where it differs', () => {
  const win = browser();
  Preferences.rememberChange(win, { mode: 'missal', missal: 'roman-1962', bible: 'douay-rheims' }, page());
  assert.deepEqual(Preferences.read(win), { mode: 'missal' });
  Preferences.rememberChange(win, { orations: 'en', 'ordinary-lang': 'la', 'text-display': 'latin-and-selected',
    'scripture-companion': 'clementine-vulgate', rubrics: '0', why: '1', 'source-notes': '1' }, page({ mode: 'missal', ordinary: 'en' }));
  assert.deepEqual(Preferences.read(win), { mode: 'missal', orations: 'en', 'ordinary-lang': 'la',
    'text-display': 'latin-and-selected', 'scripture-companion': 'clementine-vulgate', rubrics: '0', why: '1', 'source-notes': '1' });
});

test('the sprinkling and the prayers after Low Mass are saved, and fill the day alone', () => {
  const win = browser();
  Preferences.rememberChange(win, { sprinkling: '0' }, page());
  assert.equal(win.held.size, 0);
  Preferences.rememberChange(win, { sprinkling: '1', 'low-mass-prayers': '1' }, page({ mode: 'missal' }));
  const saved = Preferences.read(win);
  assert.deepEqual(saved, { sprinkling: '1', 'low-mass-prayers': '1' });
  const fill = (entrance, hash) => Contract.withRemembered(Contract.parseLegacy(entrance, hash), saved).recognized;
  assert.deepEqual(fill('day', '#date=2026-12-27&low-mass-prayers=0'),
    { date: '2026-12-27', 'low-mass-prayers': '0', sprinkling: '1' });
  assert.deepEqual(fill('propers', ''), {});
  const link = target => hashOf(Preferences.linkTo(target, { state: page({ sprinkling: true }), saved }));
  assert.equal(link('day').sprinkling, '1');
  assert.equal(link('propers').sprinkling, undefined);
});

test('what the reader keeps on a regional or free day fills only a day that turns on it', () => {
  const win = browser();
  Preferences.rememberChange(win, { ascension: 'sunday', memorials: 'ask' }, page());
  const saved = Preferences.read(win);
  assert.deepEqual(saved, { ascension: 'sunday', memorials: 'ask' });
  const parsed = Contract.parseLegacy('day', '#date=2026-05-14');
  assert.equal(Contract.withRemembered(parsed, saved).recognized.ascension, undefined);
  assert.deepEqual(Contract.withObservances(parsed, saved, ['ascension']).recognized,
    { date: '2026-05-14', ascension: 'sunday' });
  assert.equal(Contract.withObservances(Contract.parseLegacy('day', '#ascension=thursday'), saved, ['ascension'])
    .recognized.ascension, 'thursday');
});

test('an address says how its day is kept, and a saved observance never reinterprets a Mass it names', () => {
  const epiphany = ['january-6', 'transferred-to-sunday'].map((kept, index) => ({ option: 'epiphany-' + kept,
    winner: { key: ['epiphany', 'christmas-january-8'][index] }, readable: [{ key: ['epiphany', 'christmas-january-8'][index] }] }));
  const free = [{ option: null, readable: [{ key: 'hilary' }, { key: 'weekday' }],
    choice: { among: [{ key: 'hilary' }, { key: 'weekday', underlying: true }] } }];
  const saved = { epiphany: 'sunday', memorials: 'memorial' };
  const read = (hash, key, options) => Contract.withObservances(Contract.parseLegacy('day', '#' + hash), saved, [key], options);
  const kept = hash => read(hash, 'epiphany', epiphany).recognized.epiphany;
  const place = 'location=proper/postconciliar/';
  assert.equal(kept('date=2026-01-06'), 'sunday');
  assert.equal(kept('date=2026-01-06&epiphany=january-6'), 'january-6');
  assert.equal(kept('mass=epiphany'), 'january-6');
  assert.equal(kept('mass=epiphany&epiphany=sunday'), 'january-6');
  assert.equal(kept('mass=christmas-january-8'), 'sunday');
  assert.equal(kept('location=territory/epiphany-transferred-to-sunday/proper/postconciliar/christmas-january-8/001'), 'sunday');
  assert.equal(kept('form=day'), 'january-6');
  assert.equal(read(place + 'weekday/002', 'memorials', free).recognized.memorials, 'weekday');
  assert.equal(read('mass=hilary', 'memorials', free).recognized.memorials, 'memorial');
  assert.equal(read('date=2026-01-13', 'memorials', free).recognized.memorials, 'memorial');
  assert.deepEqual(read('date=2026-01-06', 'epiphany', epiphany).remembered, ['epiphany']);
  // Another day drops what it does not turn on, but still refuses a word it does not know.
  const other = hash => Contract.withObservances(Contract.parseLegacy('day', hash), saved, [], []).recognized;
  assert.deepEqual(other('#date=2026-01-16&epiphany=sunday'), { date: '2026-01-16' });
  assert.equal(other('#date=2026-01-16&epiphany=banana').epiphany, 'banana');
});

test('stepping, choosing a Mass, and passing modes save nothing', () => {
  const win = browser();
  Preferences.rememberChange(win, { date: '2026-12-26', mass: 'x', form: 'y', location: 'z', territory: 'us' }, page());
  Preferences.rememberChange(win, { mode: 'study' }, page());
  Preferences.rememberChange(win, { mode: 'compare', compare: 'edition' }, page());
  assert.equal(win.held.size, 0);
});

test('one change on someone’s link saves that one thing', () => {
  const win = browser({ [Preferences.KEY]: '{"missal":"roman-1962","orations":"en"}' });
  Preferences.rememberChange(win, { missal: 'postconciliar', bible: 'king-james-version', orations: 'es', rubrics: '0' },
    { ...page({ orations: 'es', bible: 'king-james-version' }), edition: { id: 'postconciliar' } });
  assert.deepEqual(Preferences.read(win), { missal: 'roman-1962', orations: 'en', rubrics: '0' });
});

test('leaving Latin accompaniment forgets it', () => {
  const win = browser({ [Preferences.KEY]: '{"text-display":"latin-and-selected","scripture-companion":"clementine-vulgate"}' });
  Preferences.rememberChange(win, { 'text-display': null, 'scripture-companion': null },
    page({ orations: 'en', textDisplay: 'latin-and-selected', companion: 'clementine-vulgate' }));
  assert.deepEqual(Preferences.read(win), { 'text-display': 'selected' });
});

test('a choice made over the former record moves it to the new one', () => {
  const win = browser({ [Preferences.LEGACY_KEY]: '{"missal":"postconciliar"}' });
  Preferences.rememberChange(win, { missal: 'postconciliar' }, page());
  assert.equal(win.held.get(Preferences.KEY), '{"missal":"postconciliar"}');
});

test('damaged, former and denied storage stay usable', () => {
  assert.deepEqual(Preferences.read(browser({ [Preferences.KEY]: '{' })), {});
  assert.deepEqual(Preferences.read(browser({ [Preferences.KEY]: '{"mode":"compare","rubrics":true,"missal":"a b","why":"1"}' })), { why: '1' });
  assert.deepEqual(Preferences.read(browser({ [Preferences.LEGACY_KEY]: '{"missal":"postconciliar"}' })), { missal: 'postconciliar' });
  assert.deepEqual(Preferences.read(denied), {});
  assert.equal(Preferences.remember(denied, { mode: 'missal' }), false);
  assert.equal(Preferences.forget(denied), false);
});

test('an explicit address outranks the saved setup, key by key', () => {
  const saved = { mode: 'missal', 'ordinary-lang': 'la', 'text-display': 'latin-and-selected',
    'scripture-companion': 'clementine-vulgate', rubrics: '0', why: '1', 'source-notes': '1' };
  const fill = (entrance, hash) => Contract.withRemembered(Contract.parseLegacy(entrance, hash), saved).recognized;
  assert.deepEqual(fill('day', '#date=2026-12-23'), { date: '2026-12-23', ...saved });
  assert.deepEqual(fill('day', '#mode=read&orations=en&bible=douay-rheims&rubrics=1&why=0&source-notes=0'),
    { mode: 'read', orations: 'en', bible: 'douay-rheims', rubrics: '1', why: '0', 'source-notes': '0' });
  assert.equal(fill('day', '#ordinary=0').mode, undefined);
  assert.equal(fill('day', '#compare=edition').mode, undefined);
  assert.equal(fill('propers', '').why, undefined, 'Propers has no calendar account');
  assert.equal(fill('propers', '').rubrics, '0');
});

test('filling never edits the parsed address, and names what it filled', () => {
  const parsed = Contract.parseLegacy('day', '#date=2026-12-23');
  const filled = Contract.withRemembered(parsed, { rubrics: '0' });
  assert.deepEqual(parsed.recognized, { date: '2026-12-23' });
  assert.deepEqual(filled.remembered, ['rubrics']);
});

test('the address inventory carries rubrics and source notes on both entrances', () => {
  for (const entrance of ['day', 'propers']) {
    const parsed = Contract.parseLegacy(entrance, '#rubrics=0&source-notes=1');
    assert.deepEqual(parsed.recognized, { rubrics: '0', 'source-notes': '1' }, entrance);
  }
});

test('the language control writes and recognizes each of its three choices', () => {
  const input = state => ({ state, bibles: BIBLES, saved: {} });
  const missal = page({ mode: 'missal', ordinary: 'en' });
  assert.equal(Preferences.languageChoice(page(), BIBLES), 'mixed', 'the first-visit default is unchanged');
  const both = Preferences.languageUpdates('both', input(missal)).updates;
  assert.deepEqual(both, { orations: 'en', bible: 'douay-rheims', 'text-display': 'latin-and-selected',
    'scripture-companion': 'clementine-vulgate', 'ordinary-lang': 'en' });
  const latin = Preferences.languageUpdates('latin', input(missal)).updates;
  assert.deepEqual(latin, { orations: 'la', bible: 'clementine-vulgate', 'text-display': null,
    'scripture-companion': null, 'ordinary-lang': 'la' });
  assert.equal(Preferences.languageChoice(page({ mode: 'missal', ordinary: 'en', orations: 'en',
    textDisplay: 'latin-and-selected', companion: 'clementine-vulgate' }), BIBLES), 'both');
  assert.equal(Preferences.languageChoice(page({ mode: 'missal', ordinary: 'la', bible: 'clementine-vulgate' }), BIBLES), 'latin');
  assert.equal(Preferences.languageChoice(page({ orations: 'en' }), BIBLES), 'translation');
  assert.equal('ordinary-lang' in Preferences.languageUpdates('both', input(page())).updates, false,
    'Read shows no Ordinary, so its address names no language for one');
});

test('a Spanish reader keeps Spanish, and the Bible last read, through Latin', () => {
  const start = Preferences.languageUpdates('latin', { bibles: BIBLES, saved: {},
    state: page({ orations: 'es', bible: 'torres-amat' }) });
  assert.equal(start.saved['translation-language'], 'es');
  const back = Preferences.languageUpdates('translation', { bibles: BIBLES, saved: start.saved,
    state: page({ bible: 'clementine-vulgate' }) });
  assert.equal(back.updates.orations, 'es');
  assert.equal(back.updates.bible, 'torres-amat');
  const english = Preferences.languageUpdates('translation', { bibles: BIBLES, languages: ['la', 'en'], saved: start.saved,
    state: page({ bible: 'clementine-vulgate' }) });
  assert.equal(english.updates.orations, 'en', 'an edition without Spanish falls back to English');
  const king = Preferences.languageUpdates('latin', { bibles: BIBLES, saved: {},
    state: page({ orations: 'en', bible: 'king-james-version' }) });
  assert.equal(Preferences.languageUpdates('translation', { bibles: BIBLES, saved: king.saved,
    state: page({ bible: 'clementine-vulgate' }) }).updates.bible, 'king-james-version');
});

test('crossing entrances carries the whole setup in both directions', () => {
  const state = page({ mode: 'missal', orations: 'en', ordinary: 'la', textDisplay: 'latin-and-selected',
    companion: 'clementine-vulgate', rubrics: false, sourceNotes: true, why: true, variants: { creed: 'apostles' } });
  const setup = { missal: 'roman-1962', bible: 'douay-rheims', orations: 'en', mode: 'missal', 'ordinary-lang': 'la',
    'text-display': 'latin-and-selected', 'scripture-companion': 'clementine-vulgate', rubrics: '0', 'source-notes': '1' };
  const propers = Preferences.linkTo('propers', { state, saved: {}, search: '?data=../x',
    identity: { type: 'seasonal', mass: 'pentecost' } });
  assert.match(propers, /^index\.html\?data=\.\.\/x#/);
  assert.deepEqual(hashOf(propers), { type: 'seasonal', mass: 'pentecost', ...setup, creed: 'apostles' });
  assert.deepEqual(hashOf(Preferences.linkTo('day', { state, saved: {} })), { ...setup, why: '1', creed: 'apostles' });
});

test('Compare and Study cross as the last reading mode when the other side cannot hold them', () => {
  const link = (mode, identity) => hashOf(Preferences.linkTo('propers', { state: page({ mode }), saved: { mode: 'missal' }, identity })).mode;
  assert.equal(link('compare', { mass: 'pentecost' }), 'missal');
  assert.equal(link('study', {}), 'missal');
  assert.equal(link('study', { mass: 'pentecost' }), 'study');
});

test('a link to today names no date, Mass, form or place', () => {
  const win = browser({}, 'https://example.test/liturgy/index.html#mass=pentecost&form=vigil&location=x&date=2026-05-24');
  const link = new URL(Preferences.todayLink(win, page({ orations: 'en', rubrics: false, variants: { creed: 'apostles' } })));
  assert.equal(link.pathname, '/liturgy/day.html');
  const setup = { missal: 'roman-1962', bible: 'douay-rheims', orations: 'en', mode: 'read', rubrics: '0' };
  assert.deepEqual(hashOf(link.href), { ...setup, epiphany: 'january-6', ascension: 'thursday',
    'corpus-christi': 'thursday', memorials: 'weekday' });
  // The calendar's own value is named too, so that another reader's settings do not fill it.
  Preferences.rememberChange(win, { ascension: 'sunday' }, page());
  const today = offered => hashOf(Preferences.todayLink(win, page({ orations: 'en', rubrics: false }), offered));
  assert.deepEqual(today(['epiphany', 'ascension']), { ...setup, epiphany: 'january-6', ascension: 'sunday' });
  assert.deepEqual(today([]), setup);
});

test('page choices hold only known values and never enter an address', () => {
  const win = browser();
  assert.equal(Settings.writeDisplay(win, { typeface: 'sans', spacing: 'huge', width: 'wide', extra: 1 }), true);
  assert.deepEqual(Settings.readDisplay(win), { typeface: 'sans', spacing: 'normal', width: 'wide', languages: 'auto', awake: 'off' });
  assert.equal(Settings.writeDisplay(denied, {}), false);
  assert.equal(Settings.readDisplay(denied).typeface, 'serif');
  for (const key of Contract.URL_INVENTORY.day.hash) assert.equal(key in Settings.readDisplay(win), false);
});

test('the screen lock is asked for again on return, and only while wanted', async () => {
  const listeners = {}, locks = [];
  const document = { visibilityState: 'visible', addEventListener: (type, run) => { listeners[type] = run; } };
  const request = async () => {
    const lock = { released: false, addEventListener(_type, run) { this.drop = run; }, async release() { this.released = true; this.drop(); } };
    locks.push(lock);
    return lock;
  };
  const keeper = Settings.wakeKeeper({ document, navigator: { wakeLock: { request } } }, () => {});
  await listeners.visibilitychange();
  assert.equal(locks.length, 0);
  await keeper.set(true);
  assert.equal(keeper.held(), true);
  locks[0].drop();
  document.visibilityState = 'hidden';
  await listeners.visibilitychange();
  assert.equal(locks.length, 1);
  document.visibilityState = 'visible';
  await listeners.visibilitychange();
  assert.equal(locks.length, 2);
  await keeper.set(false);
  assert.equal(locks[1].released, true);
  await listeners.visibilitychange();
  assert.equal(locks.length, 2);
  assert.equal(Settings.wakeKeeper({ document, navigator: {} }, () => {}).supported, false);
});
