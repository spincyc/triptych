/* ===========================================================================
 * The catena, as a model — the chapter view, derived, and derived only here
 * ===========================================================================
 *
 * THE ONE THING THIS FILE OWNS: which fragments stand under a chapter.
 *
 * `guidance/catena.md` Rule 5 stores a fragment at its natural extent — the
 * range the commentator actually addressed — and derives the chapter view.
 * Rule 6 then says a fragment whose extent crosses a chapter boundary appears
 * under every chapter it touches, once, at its full extent, and is never split
 * there, because splitting would attribute to one chapter words written about
 * another.
 *
 * Both are questions a reader asks, so both are answered here, at read time,
 * from the per-book file. NOTHING KEYED BY CHAPTER IS WRITTEN TO DISK. That is
 * not an optimisation, it is the point: a stored chapter table and a stored
 * extent are two representations of one fact, and this repository has already
 * been bitten by the pair disagreeing — `passage-commentary-index.yaml` answers
 * the same question at two granularities today and the answers differ.
 *
 * `catena check` runs THIS FILE under node against the solved cases in
 * `src/sources/commentary/fragment-loci.yaml`, exactly as `calendar-rubrics
 * check` runs the liturgy assembly model. So there is one derivation, and a
 * check that would fail if a second one were written beside it.
 *
 * It loads both as a browser global and as a node module, because the harness
 * needs the second and the page needs the first.
 * ======================================================================== */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.CatenaModel = api;
}(typeof self !== 'undefined' ? self : this, function () {

  /* ------------------------------------------------------------------------
   * The typed boundary — asked once, for the page and the model alike
   *
   * UNKNOWN OR MALFORMED STRUCTURED DATA MUST NOT BECOME visible prose, a
   * filter, a label, a count, or terminal state through implicit coercion or an
   * unchecked shape assumption. `String(x)` and `x || []` are both such
   * assumptions: the first turns a record into "[object Object]" and an array
   * into accidental comma-joined text, the second turns a string into a
   * container whose `.length` then counts characters as though they were works.
   *
   * A handful of questions answer that for every field this page displays.
   * They live HERE, beside the derivation, so the page and the model cannot
   * answer them differently — and because this file carries no byte ceiling,
   * asking them properly costs the composition nothing.
   *
   * V5 adds the three the V4.1 review proved were missing, and they are the
   * three that were being answered by coercion instead: what a NUMBER of this
   * corpus is, what a LANGUAGE CODE is, and what the MEMBERS of a collection
   * are. The last is the one that matters most. A container was validated and
   * its members were not, so a single malformed neighbour could throw out of
   * the render and take every valid sibling with it, or count itself into a
   * tally, or manufacture a refusal — and none of those is a fact the record
   * established.
   * --------------------------------------------------------------------- */

  /**
   * "Latin, Greek and English" — names joined as English joins them.
   *
   * Non-mutating: V3 rewrote this to `pop()` to buy bytes in the page, which
   * left a caller's array emptied as a side effect and the precondition pinned
   * by a test rather than by the code. This file carries no ceiling, so the
   * safe form is simply affordable here.
   */
  function joinNames(names) {
    const said = list(names).map(sound).filter(Boolean);
    if (said.length < 2) return said[0] || '';
    return said.slice(0, -1).join(', ') + ' and ' + said[said.length - 1];
  }

  // ISO 639 codes the shared language table lacks. Data, so the page spends no
  // ceiling carrying it; the shared fallback still names everything else.
  const LANGUAGE_NAMES = { grc: 'Greek', el: 'Greek', he: 'Hebrew', syr: 'Syriac' };

  // How a code becomes a name. The page installs the shared table's namer as
  // the fallback; this file never reaches for `window.Triptych`, because it is
  // loaded under node by `catena check` where no such global exists.
  // A PROPERTY LOOKUP IS A COERCION, here as at every other lookup in this
  // file: `LANGUAGE_NAMES[code]` stringifies its key, and a record with a
  // null prototype has no `toString` to stringify with, so the lookup itself
  // threw. The code is asked to be text before it is used as one.
  const spoken = (code) => (typeof code === 'string' ? code : '');
  let nameLanguage = (code) => LANGUAGE_NAMES[spoken(code)] || sound(code);

  function useLanguageNames(namer) {
    nameLanguage = (code) => LANGUAGE_NAMES[spoken(code)] || namer(spoken(code));
  }

  /** The original is named only by itself; a translation, by its language. */
  function voicePhrase(entry) {
    if (!entry) return '';
    if (entry.voice === ORIGINAL) return 'the author\u2019s own language';
    if (entry.voice === ENGLISH) return entry.language ? 'English, no machine translation' : 'English';
    return nameLanguage(entry.language) + ' translation';
  }

  /** The same, opening a label. */
  function voiceLabel(entry) {
    const phrase = voicePhrase(entry);
    return phrase.charAt(0).toUpperCase() + phrase.slice(1);
  }

  /** One code, named. The page asked this two ways and they must not differ. */
  function sayLanguage(code) {
    return nameLanguage(code);
  }

  /**
   * The chip beside a fragment: "Latin — the author's own", "English
   * translation", the bare name where the voice was never established, or ''
   * where the language was not one. Prose derived from a typed record, so it
   * is derived HERE, beside `voicePhrase` and `voiceLabel`, which already are.
   */
  function languageChip(entry) {
    const record = bag(entry);
    const code = tongue(record.language);
    if (!code) return '';
    const said = nameLanguage(code);
    const voice = sound(record.voice);
    return voice === ORIGINAL
      ? said + ' — the author’s own'
      : voice === TRANSLATION ? said + ' translation' : said;
  }

  /** Text, trimmed, or nothing. Never a coerced record, list, number or flag. */
  function sound(value) {
    return typeof value === 'string' ? value.trim() : '';
  }

  /** A container, or nothing. A SCALAR IS NOT A ONE-ITEM LIST. */
  function list(value) {
    return Array.isArray(value) ? value : [];
  }

  /** A record, or nothing. A list and a string are both refused. */
  function bag(value) {
    return value && typeof value === 'object' && !Array.isArray(value) ? value : {};
  }

  /**
   * THE OWN DATA VALUE OF ONE PROPERTY, or undefined.
   *
   * V11, the V10 review: `bag()` asks whether a record arrived, and property
   * lookup then answers from the prototype chain, so
   * `Object.create({stated: false, trail: ''})` presented itself as this
   * route's own absence and opened the carried door, and an inherited
   * `{stated: true, trail: 'structure/catena/text/…'}` composed a request the
   * page never derived. A value a record does not itself carry states nothing
   * about that record.
   *
   * The descriptor, not the lookup, for two reasons. It answers only from the
   * record's own table, so nothing inherited crosses. And it hands back the
   * stored value WITHOUT invoking anything: an own accessor — `get stated()`,
   * a getter with a side effect, a getter that answers differently on the
   * second read — has no `value` on its descriptor, so it reads as undefined
   * and IS NEVER CALLED. That is stronger than reading it once and trusting
   * the answer, and it is why every semantic member below is asked this way.
   *
   * Not exported. `Object.getOwnPropertyDescriptor` throws on `null` and on a
   * name that will not become a property key, and this file's contract is
   * that no export throws on a hostile argument. Every caller here hands it a
   * `bag()`-guarded record and a literal name, so it cannot throw where it
   * stands; and what the boundary owes a reviewer is proof that `fragmentRow`
   * calls no getter, which is asked of `fragmentRow`.
   */
  function ownData(record, name) {
    const spot = Object.getOwnPropertyDescriptor(record, name);
    return spot && Object.hasOwn(spot, 'value') ? spot.value : undefined;
  }

  /**
   * IS THIS RECORD'S CONTRACT ITS OWN? — no member of `names` reachable
   * above it, and no prototype of its own.
   *
   * `ownData` alone makes an inherited member INVISIBLE, which closes every
   * way a prototype could OPEN something: nothing inherited creates a
   * request, composes an address, or reopens the carried door. It leaves one
   * case open in the other direction. A claim carrying its own valid
   * statement and an inherited refusal marker is a record whose semantic
   * contract is partly written somewhere this page did not derive, and
   * answering it as though the prototype were not there would be this page
   * deciding which half of a contradiction to believe.
   *
   * So the small, fixed contract is asked once, whole: a claim is honoured
   * only when its three members are its own and nothing above it names one.
   * A contradiction fails closed rather than being adjudicated. This is
   * asked of the CLAIM alone — three names on a record this page derives
   * itself — and not of the fragment or the edition, whose wide contracts
   * are validated field by field and cannot open an address that the
   * fragment's own id and own path did not compose.
   */
  function ownContract(record, names) {
    const above = Object.getPrototypeOf(record);
    if (above !== null && above !== Object.prototype) return false;
    return above === null || !names.some((name) => name in above);
  }

  /** The prefix statement's whole contract, asked as one. */
  const CLAIM_MEMBERS = ['stated', 'said', 'trail'];

  /**
   * THE NAMES NO PROTOTYPE MAY CONTRIBUTE TO A REQUEST.
   *
   * V12, the V11 review. `ownData` made an inherited member INVISIBLE, and
   * invisible is not the same as refused. `text_prefix` is the case that
   * proves the difference: a spine under
   * `Object.create({text_prefix: 'structure/catena/text/…'})` carries no own
   * property, so presence read false, the value read undefined, and the claim
   * that came out was bit-identical to the one a spine that never mentioned a
   * prefix produces — genuine absence, which is the one state that OPENS the
   * carried fallback door. A record whose semantic contract is partly written
   * above it was read as a record that said nothing, and saying nothing is a
   * meaningful thing to say here. `text_refused` is the same finding from the
   * other side: V11 asked `Object.prototype` about `stated`, `said` and
   * `trail` and about nothing else, so `Object.prototype.text_refused = true`
   * sat beside an own-valid claim and the claim still composed its request.
   *
   * These are the five names that decide whether a request happens, where it
   * goes, and who owns the answer. Contamination in any of them is not
   * absence and not an ordinary refusal: it is a contract this page did not
   * derive, and the page declines the whole request-critical claim rather
   * than adjudicating which half of it to believe.
   */
  const REQUEST_MEMBERS = [
    'text_prefix', 'text_path', 'text_refused', 'stated', 'trail'];

  /**
   * THE REQUEST-CRITICAL STATE OF ONE RECORD, TAKEN ONCE AND HELD.
   *
   * V12, the V11 review: the carried `text_path` descriptor was read twice —
   * once to test that its stem was this fragment's own id, and again for the
   * value that became the request. Two reads are two observations, and a
   * `getOwnPropertyDescriptor` trap that answers `fallback-owned.json` first
   * and `other.json` second therefore passed validation with one path and
   * handed `fetch` another. No amount of validation fixes that, because the
   * thing validated was never the thing used.
   *
   * So the raw record is inspected ONCE, here, and every later question is
   * put to what this returned. Each requested name costs exactly one
   * descriptor read; the prototype is asked exactly once; and what comes back
   * is a null-prototype record of frozen own data properties, so nothing
   * downstream can be handed a second answer by anything — a trap, a getter,
   * a later mutation of the source, or a prototype. `stated` and `value` are
   * separated because presence and value are two facts and V11 read them off
   * the raw record separately: `ownData` for the value, `Object.hasOwn` for
   * the presence, one observation each.
   *
   * `sound` is the whole contract's verdict, and it is false when the record
   * has a prototype of its own, when anything above it names a request-
   * critical member, or when a requested name is an own ACCESSOR. The
   * accessor case is declined rather than called: V11 proved an ordinary
   * accessor need never be invoked, and this keeps that property while
   * refusing to read the absence of a `value` on the descriptor as the
   * absence of a statement — which is exactly the mistake one field over.
   */
  function requestSnapshot(record, names) {
    const source = bag(record);
    const above = Object.getPrototypeOf(source);
    const stated = Object.create(null);
    const value = Object.create(null);
    let sound = above === null || above === Object.prototype;
    for (const name of names) {
      const spot = Object.getOwnPropertyDescriptor(source, name);
      const data = spot !== undefined && Object.hasOwn(spot, 'value');
      if (spot !== undefined && !data) sound = false;
      stated[name] = spot !== undefined;
      value[name] = data ? spot.value : undefined;
    }
    if (sound && above !== null) {
      sound = !REQUEST_MEMBERS.some((name) => name in above);
    }
    const taken = Object.create(null);
    taken.sound = sound;
    taken.stated = Object.freeze(stated);
    taken.value = Object.freeze(value);
    return Object.freeze(taken);
  }

  /**
   * NOTHING ANSWERS FOR A CHAPTER BUT THE CHAPTER'S OWN DATA.
   *
   * The first of the three E1 hardening findings the convergence review left
   * in its backlog (`review/catena-e1-convergence`, from the V16 review's
   * "decisive semantic observation defect"). `normalizeChapter` read the six
   * raw roots of a spine — `fragments`, `sources`, `refusals`, `unfetched`,
   * `blocked`, `leads` — by ordinary lookup, and the refusal, lead and blocked
   * members under them the same way, while every other semantic member of
   * this file had already moved to own data. A value standing on a prototype
   * therefore became the page's authority —
   * `chapterProjection(Object.create({fragments: [hostile]}))` rendered the
   * hostile row as held commentary — and an own accessor was CALLED to find
   * out what it said.
   *
   * These read the way `requestSnapshot` reads a request: by own descriptor,
   * so an accessor is declined and never invoked, with the prototype asked
   * whether it names what was asked. Anything that would have answered from
   * anywhere but the record's own table is neither believed nor ignored: it
   * marks the `verdict` contaminated, and a contaminated chapter is unreadable
   * whole — the sentence the page already says of a record it cannot read.
   * `JSON.parse` makes only plain records and lists of own data properties, so
   * on every real spine these return exactly what the plain lookups did.
   */
  function plainPrototype(value) {
    const above = Object.getPrototypeOf(value);
    return above === null
      || above === (Array.isArray(value) ? Array.prototype : Object.prototype);
  }

  function ownMember(record, name, verdict) {
    if (record === null || typeof record !== 'object') return undefined;
    const spot = Object.getOwnPropertyDescriptor(record, name);
    if (spot !== undefined) {
      if (Object.hasOwn(spot, 'value')) return spot.value;
      verdict.contaminated = true;
      return undefined;
    }
    const above = Object.getPrototypeOf(record);
    if (above !== null && (!plainPrototype(record) || name in above)) {
      verdict.contaminated = true;
    }
    return undefined;
  }

  /** A list's members by own descriptor, in order; `null` for a non-list. A
   *  hole stays a hole (`undefined`, refused later as a non-record). */
  function ownMembers(value, verdict) {
    if (!Array.isArray(value)) return null;
    if (!plainPrototype(value)) verdict.contaminated = true;
    const length = ownData(value, 'length');
    const members = [];
    for (let index = 0; index < length; index += 1) {
      members.push(ownMember(value, String(index), verdict));
    }
    return members;
  }

  /**
   * CAN A PARSED VALUE IN THIS REALM BE TAKEN FOR A PROMISE?
   *
   * The second hardening finding. A spine and a fragment's text both arrive
   * through `Triptych.loadJSON`, which resolves a promise with the parsed
   * value, and resolving a promise with an object asks it for `then`. A
   * `then` reachable from `Object.prototype` — an alternating getter that
   * answers `undefined` once and a resolver for forged text the next time —
   * therefore substituted the document before this file ever saw it, and V16
   * finalized `HOSTILE SECOND-THEN BODY` instead of the record's own words.
   * Nothing the parsed JSON itself carries can do that: an own `then` from
   * JSON is data, never callable. So the only way in is the two prototypes
   * `JSON.parse` builds on, and while either carries a `then` no value that
   * crossed that boundary is believed. Asked by descriptor, so a getter
   * standing there is seen without being run.
   *
   * The shared loader (`browser-core.js` `loadJSON`) now refuses at the
   * boundary itself: it parses from text and hands nothing on while either
   * prototype carries a `then`. This check stays because the loader can only
   * vouch for the moment it returns. Between that and the moment this file
   * finalizes a value, `catena.js` passes it through two or three more
   * promise hops (`cached`, `chapterFile`, the start-up `Promise.all`), each
   * of which asks `then` again; this is the one check that sees the value
   * where it becomes the page's, at the cost of one descriptor read.
   */
  function realmAdmitsThenable() {
    return Object.getOwnPropertyDescriptor(Object.prototype, 'then') !== undefined
      || Object.getOwnPropertyDescriptor(Array.prototype, 'then') !== undefined;
  }

  /**
   * A number AS THE DATA CARRIES IT, or nothing.
   *
   * Not `Number(value)`: that coercion accepts `"1"` and, worse, accepts `[1]`,
   * because a one-member list numifies to its member. Every extent member in
   * the tracked corpus is an integer, so a member that is not one is a
   * malformed record and not a locus to be printed.
   */
  function count(value) {
    return typeof value === 'number' && Number.isFinite(value) ? value : null;
  }

  /** A fact that may legitimately arrive as a finite number, or else as text. */
  function say(value) {
    return Number.isFinite(value) ? String(value) : sound(value);
  }

  /**
   * A number this corpus COUNTS BY — a positive safe integer — or nothing.
   *
   * `count` asks only whether a number arrived. This asks whether it is one of
   * the things this corpus writes as whole positive numbers: a chapter, a
   * verse, a word tally, a digit width. `0`, `-3`, `1.5`, `1e21`, `"4"`, `[4]`
   * and `true` are each a malformed record in those places, and a malformed
   * record is not floored, rounded or coerced into a number to print. The
   * distinction is not pedantry: `Number(x) > 0` accepted `true` and printed
   * "1 words", and accepted `[4]` for a chapter, which put a fragment into a
   * chapter's count that the same record could not give a locus for.
   */
  function whole(value) {
    return typeof value === 'number' && Number.isSafeInteger(value) && value > 0
      ? value
      : null;
  }

  /**
   * A language code fit to be named, shown, or written into a DOM `lang`.
   *
   * NONEMPTY TEXT IS NOT ENOUGH HERE, and this is the one gate in the file
   * that tests a shape rather than a type. `lang` is machine-read metadata: a
   * browser picks a font and hyphenation from it, a screen reader picks a
   * voice, a search engine picks an index. A value that is not a language
   * subtag must therefore not be written at all — least of all
   * `[object Object]`, which is exactly what an unchecked record became when
   * it reached the attribute, in real Chromium, on an otherwise complete page.
   *
   * The form is the one the corpus writes and the route grammar already
   * enforces: two or three letters, and the subtags a code may legitimately
   * carry after them.
   */
  function tongue(value) {
    const code = sound(value);
    return /^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$/.test(code) ? code : '';
  }

  /**
   * The narrower form a VOICE KEY may carry, and the one authority for it.
   *
   * Narrower than `tongue` on purpose. A voice key becomes a control value
   * and a URL, and the page must accept back the addresses it issues: the
   * published route grammar is two or three lowercase letters and nothing
   * else. Composed from anything wider — `en-GB`, an uppercase code, a
   * record — the page writes a link into history and then refuses it on the
   * way back in, which is the self-refusing address V4 recorded and fixed for
   * records alone. The grammar is stated HERE so `voiceKey`, `chapterVoices`
   * and the route's own validation cannot come to hold three opinions of it.
   */
  function voiceLanguage(value) {
    const code = sound(value);
    return /^[a-z]{2,3}$/.test(code) ? code : '';
  }

  /**
   * A TEXTUAL IDENTITY OF THIS CORPUS'S OWN GRAMMAR, or ''.
   *
   * V6, and the one the V5 review proved was still missing. `sound()` asks
   * whether text arrived; it does not ask whether the text NAMES anything
   * here. A fragment id becomes a fetched path and a Source Library href, a
   * book path becomes a directory in a URL, an edition id becomes both a route
   * value and a request — so `"../../etc/passwd"`, `"a b"` and arbitrary prose
   * are each sound text and none of them is an identity this corpus issued.
   *
   * The form is the one the generator writes and every tracked identity
   * satisfies: lowercase alphanumeric runs joined by a single `.` or `-`.
   * 1,351 fragment ids, 12 work ids, 73 canon paths and 7 edition ids pass it
   * unchanged, so it refuses nothing the corpus holds.
   */
  function ident(value) {
    const said = sound(value);
    // AND TRIMMING IS NOT READING. `sound()` is the right question everywhere
    // else in this file, and the wrong one here: `" x"` trimmed to `x` is the
    // page deciding which identity the record meant, and then fetching it and
    // linking to it. An identity is the text the record wrote or it is none.
    if (typeof value !== 'string' || said !== value) return '';
    return /^[a-z0-9]+([.-][a-z0-9]+)*$/.test(said) ? said : '';
  }

  /**
   * A BOOK TOKEN, or ''. Wider than `ident` because the canon writes them as
   * the abbreviations a reader cites — `Gen`, `1Kings`, `Philem` — and they
   * are the one identity the published hash grammar carries verbatim. Wider,
   * and still closed: a token reaches `loadChapter` and becomes a directory in
   * a request, so it may hold no separator but the hyphen and no case but the
   * letters. All 73 tracked tokens pass.
   */
  function bookToken(value) {
    const said = sound(value);
    return /^[A-Za-z0-9]+(-[A-Za-z0-9]+)*$/.test(said) ? said : '';
  }

  /**
   * A RELATIVE DIRECTORY this page may compose a request against, or ''.
   *
   * Segments of `ident`'s grammar, each closed by one slash. No leading slash,
   * no `..`, no empty segment, no query and no scheme: a path that is not one
   * of this data root's own directories is not made into a URL at all. Every
   * tracked `path` and `text_prefix` passes.
   */
  function trail(value) {
    const said = sound(value);
    return /^([a-z0-9]+([.-][a-z0-9]+)*\/)+$/.test(said) ? said : '';
  }

  /**
   * A RELATIVE JSON FILE this page may request, or ''.
   *
   * V7, and the sink the V6 review proved was still open. `trail` states what a
   * DIRECTORY of this data root looks like; nothing stated what a FILE looks
   * like, so a `text_path` the record carried was handed to `fetch` on the
   * strength of being truthy. A trail of `trail`'s own segments, one `ident`
   * stem, and the `.json` suffix the corpus writes: an object, a list, a
   * number, a flag, `''`, `'   '`, `'../../etc/passwd'`, `'/etc/passwd'`,
   * `'%2e%2e%2fsecret.json'` and `'a b.json'` are each refused here rather than
   * three guards later, because the guard that was three guards later was the
   * one that did not exist.
   */
  function leaf(value) {
    const said = sound(value);
    return /^([a-z0-9]+([.-][a-z0-9]+)*\/)+[a-z0-9]+([.-][a-z0-9]+)*\.json$/.test(said)
      ? said
      : '';
  }

  /**
   * THE ONE DIRECTORY CATENA TEXT LIVES IN. V8, and the namespace the V7
   * review proved `trail` and `leaf` never asked about: both state what a path
   * of this data root looks like, and neither states WHICH path this route
   * owns, so `structure/paragraphs/` composed a request and a carried
   * `structure/paragraphs/text/<same-id>.json` fetched a real Sources text
   * sharing that id. A grammar names a shape; only the namespace names a
   * holding. The trailing slash is load-bearing: with it, `startsWith` is a
   * directory-boundary test, so `structure/catena/textual/` is another
   * namespace and not a longer spelling of this one.
   */
  const TEXT_HOME = 'structure/catena/text/';
  const CHAPTER_PACKS_SCHEMA = 'triptych-catena-chapter-packs/v1';
  const TEXT_PARTS_SCHEMA = 'triptych-catena-text-parts/v1';
  const CHAPTER_PACK_HOME = 'structure/catena/chapters/';
  const TEXT_PART_HOME = 'structure/catena/parts/';
  const PARAGRAPH_PACK_HOME = 'structure/paragraphs/';
  const PACK_SUFFIX = '.json.gz';
  const PARAGRAPH_PACK_MODE = 'edition-gzip';
  const PACK_MEMBERS = ['schema', 'prefix', 'suffix'];
  const PARAGRAPH_PACK_MEMBERS = ['pack_mode', 'pack_prefix', 'pack_suffix'];
  const APPARATUS_FIELDS = [
    'basis', 'date_basis', 'acknowledgement', 'snippets', 'source_record', 'text_structure',
    'english_versions'
  ];

  /** The part of its home chapter that holds a passage's words, `01-gen/001-2`,
   *  or ''. It becomes a request, so it is byte-exact or it is nothing. */
  function partName(value) {
    return typeof value === 'string' &&
      /^[0-9]{2}-[a-z0-9]+(?:[.-][a-z0-9]+)*\/[0-9]+-[1-9][0-9]*$/.test(value) ? value : '';
  }

  /** Whether a pack descriptor is exactly the one this page was written for. */
  function validPackSpec(spec, expectedSchema, expectedPrefix) {
    if (realmAdmitsThenable()) return false;
    const record = bag(spec);
    if (record !== spec || !plainPrototype(record)) return false;
    const above = Object.getPrototypeOf(record);
    if (above !== null && PACK_MEMBERS.some((name) => name in above)) return false;
    const verdict = { contaminated: false };
    const schema = ownMember(record, 'schema', verdict);
    const prefix = ownMember(record, 'prefix', verdict);
    const suffix = ownMember(record, 'suffix', verdict);
    return !verdict.contaminated && schema === expectedSchema &&
      prefix === expectedPrefix && suffix === PACK_SUFFIX;
  }

  /**
   * A DIRECTORY CATENA TEXT MAY BE REQUESTED FROM — `TEXT_HOME` or below — or
   * ''. `trail`'s grammar, AND the byte-exact namespace, AND no whitespace
   * repair: as with `ident`, `" structure/catena/text/"` trimmed into validity
   * is the page deciding what the record meant and then requesting it.
   */
  function textTrail(value) {
    return typeof value === 'string' && trail(value) === value
      && value.startsWith(TEXT_HOME)
      ? value
      : '';
  }

  /** A CATENA TEXT FILE — a `leaf` inside `TEXT_HOME`, byte-exact — or ''. */
  function textLeaf(value) {
    return typeof value === 'string' && leaf(value) === value
      && value.startsWith(TEXT_HOME)
      ? value
      : '';
  }

  /**
   * THE REFUSED REFERENCE, SAID. V10, the V9 review: the model projected
   * `text_refused` and no production consumer read it, so the page sent the
   * refused row's empty path through the same `ABSENT` sentinel as genuine
   * absence and told the reader the fragment "carries no text file" — false
   * of a fragment whose spine stated a reference this page declined to use.
   * The sentence lives here, beside the projection that decides the refusal,
   * because the page's own file is at its gzipped ceiling and this one has
   * none. It says only what is established: a reference was supplied, it is
   * not usable as written, and no text is shown. It does not say the corpus
   * lacks the text, the file is missing, a request failed, or anything was
   * blocked — none of which the refusal establishes.
   *
   * V11 narrows what may say it. This sentence makes two claims of its own —
   * that a text reference WAS SUPPLIED, and that it is unusable AS WRITTEN —
   * and both need a supplied written value to be true of. Only a claim
   * carrying a non-empty own textual value may use it.
   */
  const TEXT_REFUSED = 'A text reference was supplied for this fragment, '
    + 'but it cannot be used as written, so no text is shown.';

  /**
   * THE UNESTABLISHED REFERENCE, SAID NO FURTHER. V11, the V10 review: every
   * malformed claim was given the sentence above, so a spine whose
   * `text_prefix` was `null`, a record, a list, a number, a flag, '' or
   * whitespace — and a direct claim that was bare, contradictory, inherited
   * or accessor-backed — each told the reader a text reference "was supplied"
   * and was unusable "as written". None of those establishes that any textual
   * reference value was ever supplied, and none establishes how it was
   * written. The page was asserting the two facts its own state had failed to
   * establish.
   *
   * So the weaker state gets the weaker sentence. It claims only that no text
   * reference is established here and that no text is shown. It does not say
   * a reference was supplied, does not say anything was written, does not
   * name a reference or a file, does not say the corpus lacks the text, does
   * not say a request failed, and blames nothing. It is what is left when the
   * state cannot truthfully say more.
   */
  const TEXT_UNESTABLISHED = 'No text reference is established for this '
    + 'fragment, so no text is shown.';

  /**
   * The members of a list that are RECORDS, and only those.
   *
   * A collection is validated member by member, because a malformed neighbour
   * establishes nothing about its neighbours. A scalar, a list and a null are
   * each refused where a record was written; the valid siblings stand; and
   * whatever is counted afterwards is a count of what stood. `list()` alone
   * left `null` members to throw out of the render tail — one malformed row
   * replacing the whole page with a JavaScript error — and left scalars to
   * render as blank rows that were nonetheless tallied as works.
   */
  function records(value) {
    return list(value).filter(
      (one) => one !== null && typeof one === 'object' && !Array.isArray(one));
  }

  /**
   * Does this extent touch this chapter?
   *
   * Inclusive at both ends and stated over chapters alone. A fragment on
   * Genesis 1:1-2:2 touches chapter 1 and chapter 2; one on Genesis 1:3-1:5
   * touches chapter 1 only. The verses do not enter: a fragment that reaches
   * into a chapter at all is about that chapter, and asking whether it reaches
   * "enough" of it would be a judgment no data here supports.
   */
  function touchesChapter(extent, chapter) {
    // THE SAME NUMBERS THE LOCUS IS PRINTED FROM. `Number()` here and `count()`
    // in `formatExtent` were two answers to one question, and they disagreed:
    // `first_chapter: [1]` coerced to 1 and put the fragment into chapter 1's
    // COUNT, while the label refused the same member and printed the book
    // alone. A fragment whose extent cannot be read stands under no chapter,
    // rather than under one it cannot be shown to address.
    const first = whole(bag(extent).first_chapter);
    const last = whole(bag(extent).last_chapter);
    const wanted = whole(chapter);
    if (first === null || last === null || wanted === null) return false;
    return first <= wanted && wanted <= last;
  }

  function normalizedExtent(value) {
    const extent = bag(value);
    return Object.freeze({
      token: bookToken(ownData(extent, 'token')),
      first_chapter: whole(ownData(extent, 'first_chapter')),
      last_chapter: whole(ownData(extent, 'last_chapter')),
      first_verse: whole(ownData(extent, 'first_verse')),
      last_verse: whole(ownData(extent, 'last_verse'))
    });
  }

  function completeExtent(extent) {
    return Boolean(extent.token && extent.first_chapter && extent.first_verse &&
      extent.last_chapter && extent.last_verse && (extent.first_chapter < extent.last_chapter ||
        (extent.first_chapter === extent.last_chapter && extent.first_verse <= extent.last_verse)));
  }

  function additionalExtents(row) {
    const raw = ownData(bag(row), 'additional_extents');
    if (!Array.isArray(raw)) return [];
    const result = [];
    for (let i = 0; i < raw.length; i++) {
      const extent = normalizedExtent(ownData(raw, String(i)));
      if (completeExtent(extent)) result.push(extent);
    }
    return result;
  }

  function fragmentExtents(fragment) {
    const row = bag(fragment);
    return [bag(ownData(row, 'extent')), ...additionalExtents(row)];
  }

  // The generator places the current book's first range at the head of its row.
  // The other ranges remain visible in the label, including those in other books.
  function bookExtents(fragment, token) {
    const extents = fragmentExtents(fragment);
    const book = token === undefined ? extents[0].token : token;
    return extents.filter((extent) => extent.token === book);
  }

  /** Every fragment standing under one chapter, in the order it was given. */
  function fragmentsOnChapter(fragments, chapter, token) {
    return records(fragments).filter((fragment) => bookExtents(fragment, token)
      .some((extent) => touchesChapter(extent, chapter)));
  }

  /** A focus is one inclusive verse range in this canonical chapter. Empty
   * means the whole chapter; malformed input never widens the selection. */
  function parseVerses(value) {
    if (value === '') return { first: null, last: null, key: '' };
    if (typeof value !== 'string' || !/^[0-9]+(?:-[0-9]+)?$/.test(value)) return null;
    const parts = value.split('-').map(Number);
    const first = parts[0], last = parts.length === 2 ? parts[1] : first;
    if (!Number.isSafeInteger(first) || !Number.isSafeInteger(last) || first < 1 || last < first) return null;
    return { first, last, key: first === last ? String(first) : first + '-' + last };
  }

  /** What a reader may type for a verse: "vv. 3-8", "3–8", "3 - 8", "03", or
   * "8:28" when 8 is the chapter being read. The address keeps parseVerses'
   * strict form; this only brings a typed entry to it. */
  function readVerseEntry(value, chapter) {
    // No verse is this long, and the patterns below are slow on a long run of spaces.
    if (typeof value !== 'string' || value.length > 64) return null;
    let text = value.trim().replace(/[\u2010-\u2015\u2212]/g, '-').replace(/\s*-\s*/g, '-')
      .replace(/^(?:vv?|verses?)\.?\s*(?=[0-9])/i, '');
    const prefixed = /^([0-9]+)\s*[:.]\s*(.+)$/.exec(text);
    if (prefixed) {
      if (Number(prefixed[1]) !== whole(chapter)) return null;
      text = prefixed[2];
    }
    return parseVerses(text.replace(/\b0+(?=[0-9])/g, ''));
  }

  /** True when a hash names a place in the page rather than a chapter. Every
   * address this page writes carries key=value pairs; an in-page link has none. */
  function pageAnchor(hash) {
    return typeof hash === 'string' && /^#[A-Za-z][A-Za-z0-9_-]*$/.test(hash);
  }

  /** Inclusive intersection, never a clipping of the fragment's own extent.
   * This uses Vulgate addresses, independently of the displayed Bible. */
  function touchesPassage(extent, chapter, verses) {
    const focus = parseVerses(verses);
    if (!focus || !touchesChapter(extent, chapter)) return false;
    const range = bag(extent);
    const first = whole(range.first_verse), last = whole(range.last_verse);
    if (first === null || last === null || first < 1 || last < 1 ||
        (range.first_chapter === range.last_chapter && last < first)) return false;
    if (!focus.key) return true;
    return (range.first_chapter < chapter || first <= focus.last) &&
      (range.last_chapter > chapter || last >= focus.first);
  }

  /** One selection and its reader-facing explanations for web and terminal.
   * Chapter-level leads, blocking records and translation research are not
   * promoted into verse-level evidence by this filter. */
  function passageSelection(file, chapter, verses, voice, excluded) {
    const all = chapterFragments(file);
    const focus = parseVerses(verses);
    const token = ownData(bag(file), 'token');
    const overlapping = focus ? (focus.key
      ? all.filter((row) => bookExtents(row, token).some((extent) => touchesPassage(extent, chapter, focus.key))) : all) : [];
    const fragments = overlapping.filter((row) => matchesVoice(row, voice));
    const hidden = new Set(list(excluded).map(sound).filter(Boolean));
    const visible = fragments.filter((row) => !row.author || !hidden.has(row.author));
    const authors = [...new Set(fragments.map((row) => row.author).filter(Boolean))];
    const english = overlapping.filter((row) => row.language === 'en' && !row.text_refused).length;
    const heading = fragments.length === 0 ? 'Commentary held here'
      : fragments.length === 1 ? 'One fragment held here' : fragments.length + ' fragments held here';
    let empty = '';
    if (!focus) empty = 'Enter one verse or an ascending range within this chapter, such as 3 or 3-8.';
    else if (focus.key && !overlapping.length) {
      empty = 'No renderable fragment in this chapter has a recorded extent overlapping Vulgate ' +
        chapter + ':' + focus.key + '. Clear the verse filter to see the whole chapter.';
    } else if (!fragments.length) {
      empty = focus.key
        ? 'No fragment overlapping these verses is held in ' + voicePhrase(parseVoiceKey(voice)) +
          '. Choose “Everything held” to see the ' + overlapping.length +
          (overlapping.length === 1 ? ' overlapping fragment.' : ' overlapping fragments.')
        : emptyChainNote(all.length, chapterBlocked(file).length, voice, chapterVoices(file));
    } else if (!visible.length) empty = 'Every author is switched off. Restore an author with the author filter.';
    return {
      fragments, visible, authors, overlapping: overlapping.length, total: all.length, english,
      heading: visible.length === fragments.length ? heading : heading + ' — ' + visible.length + ' shown',
      empty,
      availability: english + ' ' + (english === 1 ? 'fragment has' : 'fragments have') +
        ' English text ' + (focus && focus.key ? 'overlapping these verses' : 'in this chapter') +
        '; this counts held excerpts, not complete coverage.',
      focusNote: focus && focus.key ? 'Commentary focus: Vulgate ' + chapter + ':' + focus.key +
        '. Scripture remains the full chapter in its edition’s own numbering. Fragments keep their full extent.' : '',
      contextNote: focus && focus.key ? 'Acquisition leads, blocked works and translation research below concern the whole chapter; they do not establish commentary on the selected verses.' : ''
    };
  }

  /**
   * "Genesis 1:1-2:2", "Genesis 1:4-5", "Genesis 1:4" — the full extent, always.
   *
   * Rule 6 again, on the label this time. A fragment shown under Genesis 2 must
   * still say it runs from 1:1, or the reader is told Augustine wrote about
   * chapter 2 when he wrote across the seam.
   */
  function formatExtent(extent, bookName) {
    const range = bag(extent);
    const book = sound(bookName) || sound(range.token);
    const firstChapter = whole(range.first_chapter);
    const lastChapter = whole(range.last_chapter);
    const firstVerse = whole(range.first_verse);
    const lastVerse = whole(range.last_verse);
    // A RANGE THIS RENDERER CANNOT STATE IS NOT GUESSED AT. The four members are
    // validated as the numbers the format is written in; anything else — a
    // structured member, an absent one, a list — leaves the book standing alone
    // rather than printing "Genesis [object Object]:1" or "Genesis
    // undefined:undefined" as though a locus had been established. The
    // structure is left for a renderer that understands it, not flattened.
    if (firstChapter === null || lastChapter === null ||
        firstVerse === null || lastVerse === null) {
      return book;
    }
    // AND A RANGE THAT RUNS BACKWARDS IS NOT A RANGE. Four sound numbers in the
    // wrong order describe no passage, and printing "Genesis 5:1-2:3" would
    // hand the reader a locus the record never established.
    if (lastChapter < firstChapter ||
        (lastChapter === firstChapter && lastVerse < firstVerse)) {
      return book;
    }
    const first = firstChapter + ':' + firstVerse;
    if (firstChapter !== lastChapter) {
      return book + ' ' + first + '-' + lastChapter + ':' + lastVerse;
    }
    if (firstVerse === lastVerse) return book + ' ' + first;
    return book + ' ' + first + '-' + lastVerse;
  }

  function formatFragmentExtent(fragment, bookName, canon) {
    const extents = fragmentExtents(fragment);
    return extents.map((extent) => {
      const book = extent.token === extents[0].token ? bookName : bookOf(canon, extent.token)?.name;
      return formatExtent(extent, book);
    }).join('; ');
  }

  /**
   * A chapter file's fragments, PROJECTED — one typed record each, or none.
   *
   * =======================================================================
   * V7, AND THE CENTRE OF THE V6 REVIEW. This function used to SHALLOW-COPY.
   * =======================================================================
   *
   * The spine writes the author, the work, the date, the language, the printing,
   * the translators and the rights ONCE per distinct set of them under
   * `sources` — on Genesis 1 that saves 107 copies of ten fields, and every
   * copy was a chance for two of them to disagree. The join happens here, at
   * read time, which is where `browser-core.js` says joins belong.
   *
   * V6 joined by copying every own property of the shared record and then of
   * the fragment, and clearing afterwards the two it knew were dangerous.
   * `text_path` was cleared only when the composed form could be built, so a
   * fragment whose id or prefix was unreadable kept whatever `text_path` the
   * RECORD carried and `openFragment` handed it to the real request sink:
   * `'../../../etc/passwd'` is a string, and a string was all the copy asked
   * for. Every other unknown property came through untouched, so the boundary
   * had to be re-established at every later sink — which is why V4, V5 and V6
   * each found one more sink where it had not been.
   *
   * V7 projects: known fields, each validated for the use the page puts it to,
   * and nothing else crosses. There is no `joined[name] = raw[name]` here and
   * there must not be one again. Everything downstream reads this record.
   *
   * A member naming NOTHING of itself is not a thin fragment; it is not a
   * fragment. `{}` rendered a blank row and was counted into "3 fragments held
   * here" — possession claimed by an empty object.
   */

  /**
   * The fields the fold moves to `sources`, and the ONLY ones a fragment may
   * inherit from its edition.
   *
   * `_fold_shared` in `scripts/_catena.py` writes these once per edition; the
   * identity, the locus, the review state and the word tally are the
   * fragment's own. V7's first draft looked every field up through the
   * fallback, which let a fragment inherit its `id` — and so its Source
   * Library href and the one request it can cause — from its edition, so two
   * fragments of one edition linked to one passage and fetched one file. No
   * tracked source carries an `id`, so nothing real did it; it is a widening
   * of exactly the field this projection guards. `attribution`,
   * `rights_basis` and `acknowledgement` are here because they are terms of
   * the edition, and because V6 already read them that way.
   */
  const SHARED_WITH_EDITION = [
    'work_id', 'author', 'work', 'date', 'language', 'voice', 'edition',
    'edition_published', 'translators', 'container', 'rights', 'attribution',
    'rights_basis', 'acknowledgement', 'composition_date_status', 'composition_date_basis',
    'person', 'translation_kind', 'date_text', 'first_published', 'standing_note', 'quality_note'];
  const TRANSLATION_KINDS = ['human', 'machine', 'machine-assisted'];
  const RELATIONS = ['direct', 'passing', 'bookwide'];

  const UNESTABLISHED_DATE = 'Composition date not established';

  /** This class is explicit evidence, never a fallback for a missing year.
   *  Dated rows retain their existing shape; a partial or contradictory
   *  declaration grants no membership in the separately presented section. */
  function compositionDateMetadata(fragment) {
    const row = bag(fragment);
    const reason = sound(ownData(row, 'composition_date_basis'));
    return ownData(row, 'date') === null &&
      ownData(row, 'composition_date_status') === 'unestablished' && reason
      ? { composition_date_status: 'unestablished', composition_date_basis: reason }
      : {};
  }

  function compositionDateLabel(fragment) {
    return compositionDateMetadata(fragment).composition_date_status ? UNESTABLISHED_DATE : '';
  }

  /** Keep the dated chain's exact order. Only explicitly undated texts form
   *  the second section, where author/work/extent order claims no year. Rows alike
   *  in all of these keep the order of the file, which reads locators as numbers. */
  function commentaryGroups(fragments) {
    const dated = [], undated = [];
    for (const row of records(fragments)) {
      (compositionDateLabel(row) ? undated : dated).push(row);
    }
    const order = (row) => {
      const extent = bag(ownData(row, 'extent'));
      return [sound(ownData(row, 'author')), sound(ownData(row, 'work')),
        whole(ownData(extent, 'first_chapter')) || 0,
        whole(ownData(extent, 'first_verse')) || 0];
    };
    undated.sort((a, b) => {
      const left = order(a), right = order(b);
      for (let n = 0; n < left.length; n += 1) {
        if (left[n] !== right[n]) return left[n] < right[n] ? -1 : 1;
      }
      return 0;
    });
    const groups = [];
    for (const row of dated.concat(undated)) {
      const unknown = !!compositionDateLabel(row);
      const author = sound(ownData(row, 'author'));
      const previous = groups[groups.length - 1];
      const date = ownData(row, 'date') || null;
      if (author && previous && previous.author === author &&
          previous.date === date && previous.undated === unknown) previous.fragments.push(row);
      else groups.push({ author, date, undated: unknown, fragments: [row] });
    }
    return groups;
  }

  // A reviewed link names a separate admitted passage. Neither similar titles
  // nor overlapping Scripture extents establish a translation relationship.
  const NO_ENGLISH_LINKS = Object.freeze([]);
  function englishVersionLinks(value, basisOnly) {
    if (!Array.isArray(value)) return NO_ENGLISH_LINKS;
    const links = new Map();
    for (const entry of records(ownMembers(value, {}))) {
      const passage_id = ident(ownData(entry, 'passage_id'));
      const coverage = ownData(entry, 'coverage');
      const basis = sound(ownData(entry, 'basis'));
      if (passage_id && (basisOnly ? basis : coverage === 'whole' || coverage === 'excerpt')) {
        links.set(passage_id, links.has(passage_id) ? null : Object.freeze({ passage_id, coverage, basis }));
      }
    }
    return Object.freeze([...links.values()].filter(Boolean));
  }

  // Only the projection's own frozen row list can reuse the index. A caller
  // supplying a subset, reordered rows or a different chapter gets a fresh
  // lookup restricted to that list and this exact owner.
  const versionIndexes = new WeakMap();

  function versionIndex(owner, chapterFragments) {
    const complete = chapterFragments === owner.rows;
    if (complete && versionIndexes.has(owner)) return versionIndexes.get(owner);
    const unique = new Map();
    const reverse = new Map();
    for (const row of list(chapterFragments)) {
      if (rowOwners.get(row) === owner) unique.set(row.id, unique.has(row.id) ? null : row);
    }
    for (const row of unique.values()) {
      if (!row || !row.language || row.language === 'en' || !row.text_path || row.text_refused) continue;
      for (const link of row.english_versions) {
        const target = unique.get(link.passage_id);
        if (!target || target.language !== 'en' || target.work_id !== row.work_id) continue;
        if (!reverse.has(target)) reverse.set(target, []);
        reverse.get(target).push({ fragment: row, coverage: link.coverage, basis: link.basis });
      }
    }
    const index = { unique, reverse };
    if (complete) versionIndexes.set(owner, index);
    return index;
  }

  function englishVersions(fragment, chapterFragments) {
    const owner = rowOwners.get(fragment);
    if (!owner || !fragment.work_id || !fragment.language || fragment.language === 'en' ||
        !fragment.english_versions.length) return [];
    const { unique } = versionIndex(owner, chapterFragments);
    const versions = [];
    for (const link of fragment.english_versions) {
      const target = unique.get(link.passage_id);
      if (target && target.work_id === fragment.work_id && target.language === 'en' &&
          target.text_path && !target.text_refused) {
        versions.push({ fragment: target, coverage: link.coverage, basis: link.basis });
      }
    }
    return versions;
  }

  /** Follow an explicit edition pairing in either direction within this chapter. */
  function pairedVersions(fragment, chapterFragments) {
    const owner = rowOwners.get(fragment);
    if (!owner) return [];
    if (fragment.language !== 'en') return englishVersions(fragment, chapterFragments);
    if (!fragment.work_id || !fragment.text_path || fragment.text_refused) return [];
    const { reverse } = versionIndex(owner, chapterFragments);
    return (reverse.get(fragment) || []).map((version) => ({ ...version }));
  }

  function versionLabels(versions, bookName, canon) {
    const rows = records(versions);
    const names = rows.map((version) => {
      const target = bag(version.fragment);
      let label = version.coverage === 'whole' ? 'Whole passage in English' : 'English excerpt';
      if (target.language && target.language !== 'en') {
        const source = sayLanguage(target.language) + ' source';
        label = source + (version.coverage === 'whole' ? ' for the whole translation' : ' for this English excerpt');
      }
      return [label,
        formatFragmentExtent(target, bookName, canon), rows.length > 1 ? sound(target.locator) : '']
        .filter(Boolean).join(' · ');
    });
    return names.map((name, index) => {
      const others = rows.filter((row, n) => n !== index && names[n] === name);
      if (!others.length) return name;
      const basis = sound(rows[index].basis);
      const sentences = typeof Intl.Segmenter === 'function'
        ? Array.from(new Intl.Segmenter('en', { granularity: 'sentence' }).segment(basis),
          (part) => part.segment.trim()) : [basis];
      const distinct = sentences.find((s) => s && others.every((row) => !sound(row.basis).includes(s)));
      const label = distinct || basis;
      const sameBasis = others.some((row) => sound(row.basis) === basis);
      return [name, label, sameBasis ? ident(bag(rows[index].fragment).id) : '']
        .filter(Boolean).join(' · ');
    });
  }

  /**
   * One fragment as this page may use it, or null.
   *
   * `prefix` is the spine's `text_prefix` STATEMENT, not a string: `{stated,
   * trail}`, where `stated` says whether the file carried the property at all
   * and `trail` is its `textTrail`-validated value or ''. V9: a string here
   * was two states doing the work of three. This is an exported entry point,
   * so both members are re-asked inside — a claim this function did not
   * derive composes nothing, and any other shape resolves no text at all.
   */
  function fragmentRow(fragment, sources, prefix) {
    // THE SOURCE KEY IS A PROPERTY LOOKUP, and V6's review proved a lookup is a
    // coercion: `sources[["1"]]` is `sources["1"]`, so a one-member LIST
    // silently took a real edition's author, rights and language for a fragment
    // that named no edition at all — and `sources["constructor"]` is a
    // function, which `bag` refuses but the raw index did not. Only a string
    // that the record itself carries as its own key joins anything.
    // `bag`, because this is an exported entry point and a caller is not
    // `chapterFragments`; inside, `records()` has already asked.
    const own = bag(fragment);
    // THE REQUEST-CRITICAL STATE OF THIS FRAGMENT, TAKEN ONCE AND FOR ALL.
    // Its two members are the only fields of a fragment that choose an
    // address: the id every composed path is built from, and the carried path
    // that becomes a request without being composed. V12: they are read here,
    // one descriptor each, and every question below is put to `carried` — so
    // the value validated and the value requested cannot be two values.
    const carried = requestSnapshot(own, ['text_path', 'id']);
    const held = bag(sources);
    const key = ownData(own, 'source');
    const shared = typeof key === 'string' && Object.hasOwn(held, key)
      ? bag(ownData(held, key))
      : {};
    // The fragment's own statement wins over its edition's, as the fold
    // intends — and only a field the fold actually shares may be inherited.
    //
    // "Inherited" here means inherited FROM ITS EDITION, along the one seam
    // the fold writes — never along a JavaScript prototype chain. V11: every
    // read below is `ownData`, so a field a record does not itself carry is
    // not that record's statement, and an own accessor is never invoked. The
    // `Object.hasOwn` guards were already right about presence; the lookups
    // after them were not right about value.
    const said = (name) =>
      Object.hasOwn(own, name) ? ownData(own, name)
        : SHARED_WITH_EDITION.includes(name) && Object.hasOwn(shared, name)
          ? ownData(shared, name) : undefined;

    // THE ID BECOMES A FETCHED PATH AND A LINK. A truthy test let a record
    // through and composed `…/[object Object].json`, which the page then
    // requested; sound text alone still let arbitrary prose and a path-like
    // string through. Read off the fragment ALONE, never off its edition.
    const id = ident(carried.value.id);
    const author = sound(said('author'));
    const work = sound(said('work'));
    // THE LEAST A FRAGMENT MUST SAY. Not "is an object": a fragment row is the
    // page stating that this project holds this commentary here, and a record
    // that can name neither the passage's own identity, nor its author, nor
    // its work states no part of that.
    //
    // The names are read through the JOIN, deliberately. Every fragment of the
    // tracked corpus states its author and its work only through its edition,
    // so asking the fragment's own record for them would refuse all 1,351 of
    // them; and V6 settled, and its review left standing, that a fragment
    // whose id alone is unreadable still renders and still counts — it is a
    // fragment held here minus one fact. The cost is that `{source: "0"}`, a
    // record stating nothing whatever but which edition it belongs to, borrows
    // that edition's author and work and is counted. `REVIEW_REQUEST.md` asks
    // about that case rather than moving the line on it a second time: V6's
    // request asked the same question and the review did not answer it.
    if (!id && !author && !work) return null;

    const extra = additionalExtents(own);
    const voice = sound(said('voice'));
    const rawDate = said('date');
    const composition = compositionDateMetadata({ date: rawDate,
      composition_date_status: said('composition_date_status'),
      composition_date_basis: said('composition_date_basis') });
    // The claim is re-asked, not trusted: `stated` must be the boolean itself
    // and the trail must still be the route's own namespace. V10, the V9
    // review: absence is ONE shape — `{stated: false, trail: ''}`, exactly
    // what `chapterFragments` builds off a spine that never stated a prefix.
    // The old absence arm asked only `stated === false`, so the contradictory
    // direct claim `{stated: false, trail: <valid>}` — absence and a
    // statement at once — opened the carried door the contract said was
    // closed. Every shape that is neither that one absence nor a valid
    // statement now projects as REFUSED: no text resolves, and the row says
    // why. Fail closed means classified closed, not merely unresolved.
    //
    // V11, the V10 review: the shapes were re-asked and the MEMBERS were not.
    // `bag()` established that a record arrived, and `claim.stated` then
    // answered from wherever property lookup found it, so
    // `Object.create({stated: false, trail: ''})` — a record carrying no
    // semantic member of its own — presented as this route's own absence and
    // opened the carried door, while an inherited `{stated: true, trail:
    // <valid>}` composed an address. Each member is now read once, as own
    // data, through `ownData`: nothing inherited is seen, no accessor is
    // invoked, and a second read cannot observe a different answer than the
    // first. A claim whose members are not its own resolves the way a claim
    // with no members resolves — closed.
    //
    // V12, the V11 review: `ownContract` asked `Object.prototype` about the
    // claim's three members and about nothing else, so
    // `Object.prototype.text_refused = true` stood beside an own-valid claim
    // and the claim composed its request anyway — the page answering a
    // contract half-written above it, which is the case this gate exists to
    // refuse. The fragment's own snapshot carries that verdict for all five
    // request-critical names, so a contaminated record resolves the way a
    // claim with no members resolves: closed, and said conservatively.
    const claim = bag(prefix);
    const clean = ownContract(claim, CLAIM_MEMBERS) && carried.sound;
    const stated = ownData(claim, 'stated');
    const written = ownData(claim, 'said');
    const trail = ownData(claim, 'trail');
    const head = textTrail(trail);
    const absent = clean && stated === false && trail === '';
    // WHAT THE STATE MAY TRUTHFULLY SAY. `absent` and `head` decide whether
    // text resolves; this decides which sentence the reader is owed when it
    // does not. `said` is the claim's own record that a NON-EMPTY TEXTUAL
    // value was supplied — the one fact the refusal sentence asserts and the
    // validated trail cannot hold, because a refused string and a value that
    // was never a string both validate to ''. Only a claim that carries it
    // may say a reference was supplied and say how it was written.
    const supplied = clean && written === true;
    const refused = !absent && !(clean && stated === true && head !== '');
    // THE CARRIED ADDRESS, VALIDATED ONCE, off the snapshot and never off the
    // record again.
    const fallback = textLeaf(carried.value.text_path);
    const acknowledged = said('acknowledgement');
    return freezeRow({
      id: id,
      // COMPOSED, NEVER CARRIED. The file states once where its fragment texts
      // live and the fragment states its own identity; the request is built
      // from those two validated values and from nothing else. Where the file
      // states NO prefix — the sample corpus does not — a `text_path` the
      // record itself carries may stand in, but only when it is a Catena text
      // file inside `TEXT_HOME` byte-exactly AND its stem is this fragment's
      // own validated id. So the path can address one thing: the text, in this
      // route's own holding, of the fragment that carried it. A same-stem file
      // in another namespace names some other text by definition — that is the
      // V7 finding — and is discarded here, before projection completes,
      // rather than guarded at the fetch. V9: a prefix the file stated and
      // this page refused is the THIRD state, and it is terminal — the V8
      // finding was `prefix ?`, a truthy test that read refusal as absence
      // and let the carried file stand in for a statement the page had just
      // declined to request against. Only genuine absence opens the carried
      // door; refusal resolves no text at all.
      // V11: the carried path is own data too. It is a fallback ADDRESS —
      // the one field of the fragment that becomes a request without being
      // composed — so a prototype could otherwise hand this route a path it
      // never derived, which is the same finding one field over.
      // V12, the V11 review: this arm read the carried descriptor TWICE —
      // once for the stem test and once for the value — so a drifting
      // descriptor validated `fallback-owned.json` and projected `other.json`,
      // and the address that reached `fetch` had passed no test at all. The
      // snapshot above holds the one value; `fallback` validates it once, and
      // the same string is tested and projected.
      text_path: id
        ? (clean && stated === true && head !== '' ? head + id + '.json'
          : absent && fallback.endsWith('/' + id + '.json') ? fallback : '')
        : '',
      // THE REFUSAL, KEPT. The row is the only channel across the page
      // boundary, and '' alone reads "the record states no text location"
      // over "it stated one this page refused". The fact travels so no later
      // reader has to re-derive it from the absence of a path. Everything
      // that is not the one absence shape and not a valid statement is
      // refused — the stated-and-declined prefix, and every contradictory
      // or malformed claim alike.
      text_refused: refused,
      // WHICH REFUSAL IT IS. Both resolve no text and neither asks anything;
      // they differ only in what the page may truthfully tell the reader, and
      // that difference is decided here rather than re-derived at the sink.
      text_unestablished: refused && !supplied,
      // THE SENTENCE, CHOSEN WHERE THE STATE IS KNOWN. The page holds one
      // branch and prints what the row hands it. V11 put the choice here for
      // the reason V10 put the wording here: `catena.js` is at its gzipped
      // ceiling and this file has none, and the model already knows which of
      // the two facts it is entitled to assert. '' when text resolves.
      text_note: refused ? (supplied ? TEXT_REFUSED : TEXT_UNESTABLISHED) : '',
      author: author,
      work_id: ident(said('work_id')),
      work: work,
      date: composition.composition_date_status ? null : say(rawDate),
      ...composition,
      language: tongue(said('language')),
      english_versions: englishVersionLinks(ownData(own, 'english_versions')),
      // The two the corpus derives, and there is no third; anything else
      // establishes no voice and answers no selection.
      voice: voice === ORIGINAL || voice === TRANSLATION ? voice : '',
      // A TALLY IS A NUMBER THE RECORD WROTE, not one `Number()` can make.
      text_words: whole(said('text_words')),
      // The same four numbers the locus is printed from and the chapter
      // membership is decided by, asked once so the two cannot disagree.
      extent: normalizedExtent(said('extent')),
      ...(extra.length ? {additional_extents: Object.freeze(extra)} : {}),
      locator: sound(said('locator')),
      edition: sound(said('edition')),
      edition_published: sound(said('edition_published')),
      translators: list(said('translators')).map(sound).filter(Boolean),
      rights: sound(said('rights')),
      attribution: sound(said('attribution')),
      rights_basis: sound(said('rights_basis')),
      review: sound(said('review')),
      // Which text part holds the words and their apparatus (`textTarget`).
      part: partName(said('part')),
      // The licence travels above the words, so the two states are kept apart:
      // a note that is sound text, and a note that ARRIVED and is not text.
      // Collapsing them printed nothing where the record had said something
      // unreadable, and the page owes the reader the difference.
      // ONE ASK, TWO FACTS. V14: the note was asked for its text and asked
      // again for whether something unreadable had arrived, so a record
      // answering the second descriptor differently printed one state and
      // reported the other.
      acknowledgement: sound(acknowledged),
      acknowledgement_broken: broken(acknowledged),
      ...preview(said)
    });
  }

  /** What a row may say of itself before it is opened. A member the record does
   *  not state, or states in another form, is left off rather than guessed. */
  function preview(said) {
    const person = ident(said('person')), notes = {};
    for (const name of ['opening', 'date_text', 'first_published', 'standing_note', 'quality_note']) {
      const words = sound(said(name));
      if (words) notes[name] = words;
    }
    const kind = said('translation_kind'), relation = said('relation');
    return {
      ...(person ? { person } : {}),
      ...(TRANSLATION_KINDS.includes(kind) ? { translation_kind: kind } : {}),
      ...(RELATIONS.includes(relation) ? { relation } : {}),
      ...notes
    };
  }

  /**
   * WAS SOMETHING RECORDED HERE THAT THIS PAGE CANNOT READ AS TEXT?
   *
   * The fact is kept APART from the note itself, and the page's one
   * point-of-use acknowledgement channel is why. Two valid supplies render
   * one block; a broken note — said to be broken once — may not claim the
   * channel and erase a valid note the other supply carries; and a malformed
   * supply still says so instead of reading as none. A single value could
   * carry only one of those three states.
   */
  function broken(value) {
    return value !== undefined && value !== null && value !== '' && !sound(value);
  }

  /**
   * Is this chapter spine a document this page cannot read as one?
   *
   * V7, second pass. The correction gave the chapter PAYLOAD a third answer —
   * a 200 carrying `null`, a list or a string is a request that succeeded
   * carrying no spine — and stopped one level too shallow. `fragments` as a
   * record came through as readable, `records()` made it `[]`, and the page
   * printed "No commentary on this chapter is held yet" over a chapter its
   * own index says holds 1,351. `sources` as a list blanked the author, work,
   * edition, printing, translators and RIGHTS of all 107 fragments while
   * still stating possession of them. And an unreadable `refusals` root
   * dropped Rule 4's refusal in silence — the strongest claim this page
   * makes, failing OPEN.
   *
   * `fragments: []` is legitimate and common, so this asks about SHAPE and
   * never about emptiness.
   *
   * `leads`, `blocked`, a per-edition refusal list and `text_prefix` are
   * deliberately NOT here: V5 and V6 each settled those and their reviews
   * accepted them, and reversing an accepted decision is not this file's to
   * do. `REVIEW_REQUEST.md` asks about the one whose copy is imprecise.
   */
  /*
   * WHY THE PAGE ASKS THIS BEFORE IT RENDERS ANYTHING, kept here because the
   * page carries a byte ceiling and this file does not.
   *
   * A 200 CARRYING A DOCUMENT THAT IS NOT A SPINE IS NOT AN EMPTY CHAPTER.
   * `null`, a list and a string are all valid JSON, so the request succeeded
   * and every derivation off the payload then answered nothing — and the page
   * printed "No commentary on this chapter is held yet" over a chapter its own
   * index says holds commentary. The same manufactured negative the index
   * record already had a third answer for.
   */
  function spineUnreadable(file) {
    return witnessed('readability', chapterProjection(file)).unreadable;
  }

  /** Every fragment of one chapter file that can be one, in the order given. */
  function chapterFragments(file) {
    return witnessed('rows', chapterProjection(file)).rows;
  }

  /**
   * HOW MANY FRAGMENTS THIS CHAPTER HOLDS, asked as its own question.
   *
   * V14, the V13 review: the tally was read as `chapterFragments(file).length`
   * and so was recorded as the rows consumer rather than as a consumer of its
   * own. It is not the rows consumer. The rows reach the chain, the request,
   * the cache and the body; the tally reaches a sentence and a spoken status
   * line, and a page can state a count it renders nothing of. The two are
   * separated here so that the consumer roster can show, one identity at a
   * time, that the number the reader is told and the rows the reader is shown
   * came off the same projected chapter.
   */
  function chapterTally(file) {
    return witnessed('tally', chapterProjection(file)).rows.length;
  }

  /**
   * THE ROUTE'S OWN WORD FOR A CHAPTER RECORD THAT WOULD NOT COME.
   *
   * V14, the V13 review. `normalizeChapter` read `unfetched` once and threw
   * the value away, keeping only its effect on readability — so the page,
   * which must print the failing address inside a sentence, had nowhere to
   * read it but the raw record, and read it there a second time. Two plain
   * reads of one request-critical member are two observations of it, and the
   * review's probe answered `undefined` to the first and a forged string to
   * the second: the projection accepted a readable chapter and the page then
   * replaced it with a manufactured unavailable state, losing every row, the
   * recorded refusal and the tally on a value nothing had approved.
   *
   * The fact now travels on the projection, normalized exactly as the page
   * used to normalize it, and no consumer reads the raw member again.
   */
  function chapterUnfetched(file) {
    return witnessed('unfetched', chapterProjection(file)).unfetched;
  }

  /** The held-and-blocked rows of one chapter, off its projection. */
  function chapterBlocked(file) {
    return witnessed('blocked', chapterProjection(file)).blocked;
  }

  /** The lead rows of one chapter, off its projection. */
  function chapterLeads(file) {
    return witnessed('leads', chapterProjection(file)).leads;
  }

  /** The translation shown in place of a withdrawn one, and why, or null. */
  function chapterReplacement(file, id) {
    return witnessed('withdrawn', chapterProjection(file)).withdrawn
      .find((one) => one.passage_id === id) || null;
  }

  /**
   * THE PROJECTION OF A PAYLOAD THAT IS NOT A CHAPTER SPINE AT ALL.
   *
   * One frozen value, shared: `null`, a list, a string and a number are not
   * four different chapters and must not become four different projections.
   * Its `pass` is 0 because no raw chapter was normalized to reach it.
   */
  const NO_CHAPTER = Object.freeze({
    id: 'chapter-projection-none',
    pass: 0,
    unreadable: true,
    unfetched: '',
    prefix: Object.freeze({ stated: false, said: false, trail: '' }),
    rows: Object.freeze([]),
    voices: Object.freeze([]),
    editions: Object.freeze([]),
    refusals: Object.freeze(Object.create(null)),
    blocked: Object.freeze([]),
    leads: Object.freeze([]),
    withdrawn: Object.freeze([])
  });

  /**
   * THE ONE NORMALIZED CHAPTER, MADE ONCE PER RAW SPINE AND HELD.
   *
   * V13, the V12 review. V12 took each record's request-critical state once
   * INSIDE a projection and proved the value validated was the value used —
   * and then the page ran that projection three times over one raw chapter.
   * `spineUnreadable` projected to ask whether a non-empty fragment list
   * yielded a readable row and threw the rows away; the tally projected again
   * to keep a length; `renderChain` projected a third time and kept the rows
   * that reach request, cache, body and ownership. Three passes over one
   * record are three observations of it, so a `text_path` that answers
   * `fallback-owned.json` while readability is being decided and `other.json`
   * while the render is being built passed a test in one projection and
   * reached `fetch` from another. The V12 counts — parent 6, V12 3 — were one
   * descriptor read per projection times three, and one-per-projection is not
   * one.
   *
   * So the raw chapter is normalized HERE, once, and every consumer is handed
   * what this returned. Readability, the tally, the rendered chain, the
   * request and its cache and body, the voice control, the recorded refusal,
   * the absence disclosure and the provenance each read the same frozen
   * projection — the same instance, not an equal value — and none of them
   * reaches past it to the raw record again. `WeakMap` rather than a field on
   * the payload: the raw chapter is a document this page received and does
   * not own, the cache in `catena.js` holds it for the life of the page, and
   * a voice change or an arrow step must reuse the chapter that was read
   * rather than read it again.
   *
   * `pass` is the count this projection was, and it is the whole of the
   * page-level observation claim: one raw chapter load advances it by one,
   * however many consumers ask.
   */
  const chapterProjections = new WeakMap();
  let passes = 0;

  /**
   * WHICH PROJECTION MADE THIS ROW.
   *
   * V14, the V13 review: a request was owned by the path string it carried,
   * so two projected rows addressing one text were one owner, and a late
   * completion belonged to whichever row a path match found first. A row is
   * an object this file made, and the projection that made it is a fact about
   * that object rather than about its fields. Held against the row itself, so
   * ownership survives a same-path sibling, a second projection of the same
   * chapter and a re-render, and so a row this file did not make owns nothing.
   */
  const rowOwners = new WeakMap();

  /**
   * THE OBSERVATION SEAM, and nothing else.
   *
   * V14, the V13 review: the identity claim was argued from ids compared
   * outside the page, which proves two equal strings and not one object. What
   * a reviewer is owed is the reference each consumer actually received, taken
   * where the consumer receives it. `chapterWitness` installs a recorder and
   * returns the one it replaced; with none installed every call below is a
   * single `if` on a `null`, so the page's semantics are exactly what they are
   * without it. The recorder is never given a way to change what is returned.
   */
  let witnessing = null;

  function chapterWitness(recorder) {
    const held = witnessing;
    witnessing = typeof recorder === 'function' ? recorder : null;
    return held;
  }

  function witnessed(consumer, projection, detail) {
    if (witnessing) witnessing(consumer, projection, detail);
    return projection;
  }

  /**
   * THE PROJECTION ONE ROW BELONGS TO, by the row's own identity.
   *
   * `NO_CHAPTER` for anything this file did not project, which is the same
   * answer it gives for a payload that is not a chapter.
   */
  function rowProjection(row) {
    const held = rowOwners.get(row);
    return held === undefined ? NO_CHAPTER : held;
  }

  /**
   * THE ADDRESS OF ONE PROJECTED ROW, ASKED AS THAT ROW.
   *
   * V14, the V13 review: the page took `row.text_path` and handed the string
   * to the request, after which nothing downstream could say which row had
   * asked. The address is now resolved through the row, so the request is
   * created from an object identity and the ownership recorded at creation is
   * the row that initiated it — not the first projected row whose path string
   * matches afterwards.
   *
   * A row no projection of this file made resolves no address at all. That is
   * the same fail-closed rule the carried path already obeys one level down:
   * only a value this file derived may become a request.
   */
  function textAsked(row) {
    const held = rowOwners.get(row);
    witnessed('request', held === undefined ? NO_CHAPTER : held, row);
    return held === undefined ? '' : row.text_path;
  }

  /**
   * THE TRANSPORT OWNER OF ONE ROW — one object, for the life of the row.
   *
   * V15, the V14 review. V14 resolved the ADDRESS through the row, and then
   * handed the resolved string to a cache keyed on nothing else. A second
   * row addressing the same text found an unfinished request there and joined
   * it, so two owners became one owner, and the answer the first row's
   * request was made for was rendered under the second. The paths matched and
   * that was taken for ownership; a path string is not an owner.
   *
   * What a transport may be held against is an object identity, and this is
   * it: one frozen owner per projected row, carrying the row, the projection
   * that made the row, and the address the row asks. It is created once and
   * held against the row, so the owner of a request is the same object when
   * the request completes as when it was made, and a same-path sibling, a
   * second projection of the same chapter and a re-render each own their own.
   *
   * `null` for a row no projection of this file made — the same fail-closed
   * rule `textAsked` obeys, so a row this file did not project may create no
   * transport at all.
   */
  const rowTransports = new WeakMap();

  function rowTransport(row) {
    const held = rowOwners.get(row);
    if (held === undefined) return null;
    let owner = rowTransports.get(row);
    if (owner === undefined) {
      owner = Object.freeze({ row: row, projection: held, path: row.text_path });
      rowTransports.set(row, owner);
    }
    witnessed('transport', held, owner);
    return owner;
  }

  /**
   * THE COMPLETION OF ONE OWNED TRANSPORT — the owner, and the value it
   * finished with, sealed together.
   *
   * V16, the V15 review. V15 carried the owner as far as the request and
   * then let the answer travel alone: `bodyAsked(row, content)` asked only
   * whether `row` was a row this file had projected, so an actual B row
   * authorized ANY content — A's answer, a literal, a value no request ever
   * produced. The association held in production only because one closure
   * happened to carry both halves; the boundary itself proved nothing.
   *
   * So the answer stops travelling alone. A settled transport is sealed here
   * into one frozen envelope carrying the exact `rowTransport` owner beside
   * the value, and the envelope — not the value — is what reaches the body.
   * The envelope is minted only against an owner this file is currently
   * holding for that owner's own row, and only around content this file
   * itself finalized, so neither half can be supplied from outside.
   * `completions` is the proof: a literal of the same shape is not one of
   * these, and `bodyAsked` will not take it.
   *
   * THE ENVELOPE IS NEVER SHARED. It is per-caller by construction — the
   * owner is in it — and the path cache holds the owner-independent content
   * alone, so a second row reusing a finished value is rebound through its
   * OWN envelope rather than inheriting the first row's.
   *
   * `null` for a forged or foreign owner, and for content this file did not
   * finalize: fail-closed, one step later than `rowTransport`.
   */
  const completions = new WeakSet();

  function sealCompletion(owner, failed, content, error) {
    // `bag(owner) !== owner` refuses a scalar, a list and `null` before the
    // map is asked anything, so the identity test below compares two owners
    // and never two absences.
    if (bag(owner) !== owner
      || rowTransports.get(ownData(owner, 'row')) !== owner) return null;
    if (!failed && !contents.has(content)) return null;
    const done = Object.freeze({
      owner: owner,
      failed: failed,
      content: failed ? null : content,
      error: failed ? error : null
    });
    completions.add(done);
    return done;
  }

  /** One owner's finished answer, sealed. */
  function textCompleted(owner, content) {
    return sealCompletion(owner, false, content, null);
  }

  /** One owner's reported failure, sealed the same way. A failure is a body. */
  function textFailed(owner, error) {
    return sealCompletion(owner, true, null, error);
  }

  /**
   * MAY THIS COMPLETION BE APPLIED TO THIS ROW? — asked before the write,
   * and recording nothing.
   *
   * V14 asked the row. V15 asked the row again, at the application. V16 asks
   * the COMPLETION: that it is one this file sealed, that its owner is the
   * transport this file is holding for this very row, and that the owner's
   * projection is the projection that made the row. Three exact-object
   * comparisons, none of them a path, an id or a string.
   *
   * `false` for a row no projection of this file made, for a completion this
   * file did not seal, and for a completion sealed for any other owner.
   */
  function bodyAsked(row, completed) {
    const held = rowOwners.get(row);
    if (held === undefined || !completions.has(completed)) return false;
    return completed.owner === rowTransports.get(row)
      && completed.owner.projection === held;
  }

  /**
   * THE BODY THAT REACHED THE PAGE, RECORDED AFTER IT REACHED IT.
   *
   * V15 recorded the application before the DOM write, so the journal said
   * `applied` for a body that had not been written and could not say whether
   * one ever was. The record now follows the write and its confirmation:
   * `wrote` is the page's own answer to whether the write landed, and a
   * record is appended only when the completion is still owner-valid AND the
   * write is confirmed. A failed write leaves no entry at all, which is the
   * only truthful thing an append-only body journal can do about it.
   *
   * What is bound is everything a reviewer needs to tie one entry to one
   * owned transport: the owner object, the row, the projection, the address,
   * the finalized content value itself and whether the completion was a
   * failure — not a path and a row id that two rows could share.
   */
  function bodyApplied(row, completed, wrote) {
    if (wrote !== true || !bodyAsked(row, completed)) return false;
    witnessed('body', completed.owner.projection, Object.freeze({
      row: row,
      owner: completed.owner,
      projection: completed.owner.projection,
      path: completed.owner.path,
      content: completed.content,
      failed: completed.failed,
      wrote: true
    }));
    return true;
  }

  /**
   * HOW MANY RAW CHAPTERS THIS PAGE HAS NORMALIZED, ever.
   *
   * The page-level observation claim in one number: a reviewer takes it
   * before a render and after, and the difference is the count of raw
   * chapters read — not the count of consumers that asked.
   */
  function chapterPasses() {
    return passes;
  }

  function chapterProjection(file) {
    const record = bag(file);
    // A payload that is not a record is not a chapter this page can hold one
    // projection of, and `WeakMap` will not key on it.
    if (record !== file) return NO_CHAPTER;
    const held = chapterProjections.get(record);
    if (held !== undefined) return held;
    const made = normalizeChapter(record);
    chapterProjections.set(record, made);
    // THE AUTHORITATIVE REFERENCE, RECORDED WHERE IT IS MADE. A reviewer
    // comparing consumers against this one has compared them against the
    // object this file created and froze, not against the answer to a second
    // question asked around a consumer's back.
    witnessed('normalize', made);
    return made;
  }

  /**
   * ONE RAW CHAPTER, READ ONCE INTO STABLE VALUES.
   *
   * Every request-critical member of the spine is taken here and nowhere
   * else. Each raw property is read into a local ONCE — `fragments`,
   * `sources`, `refusals`, `unfetched`, `blocked`, `leads`, `withdrawn` —
   * because a record that answers a second read differently is exactly the
   * state this exists to refuse, and because two reads of one name are two
   * observations of it.
   * What comes back is frozen own data, with no accessor of its own and no
   * inherited semantic value, so a later mutation of the raw chapter cannot
   * reach a consumer that already has it.
   */
  function normalizeChapter(record) {
    const pass = ++passes;
    // THE SEVEN RAW MEMBERS, ONE OWN-DATA READ EACH (`ownMember` says why), and
    // one verdict for everything below that would have answered from
    // somewhere the record does not carry.
    const verdict = { contaminated: realmAdmitsThenable() };
    const listed = ownMember(record, 'fragments', verdict);
    const carried = ownMember(record, 'sources', verdict);
    const refused = ownMember(record, 'refusals', verdict);
    const stopped = ownMember(record, 'unfetched', verdict);
    const barred = ownMember(record, 'blocked', verdict);
    const leading = ownMember(record, 'leads', verdict);
    const gone = ownMember(record, 'withdrawn', verdict);
    // THE MEMBER INVENTORY, TAKEN ONCE AS AN INVENTORY.
    //
    // V14, the V13 review: the list was read once for its members and again
    // for its length, and the two answers decided different things — which
    // members exist, and whether a non-empty list that yielded nothing is a
    // broken record. A raw list that can answer those two questions
    // differently can add a member, drop one, reorder them, invent one, or
    // turn an empty chapter into an unavailable one, and the page would be
    // acting on an inventory nothing had approved whole. One `slice` reads
    // the length once and each index once; every question below is put to
    // the array this file then owns, and the raw list is never asked again.
    // Taken by own descriptor since the E1 hardening backlog: `slice` read
    // each index by ordinary lookup, so an index accessor ran and a hole
    // answered from `Array.prototype`.
    const inventory = ownMembers(listed, verdict);
    const held = bag(carried);
    // EVERY NESTED SOURCE, NORMALIZED ONCE, UNDER ONE RULE.
    const carriedSources = normalizeSources(held);
    const sources = carriedSources.map;
    // THE PREFIX HAS THREE STATES, and `textTrail` alone carries two. V9, the
    // V8 finding: a prefix the file never stated and a prefix the file stated
    // and this page refused both left `textTrail` as '', and `fragmentRow`
    // read that one '' as leave to consult the carried `text_path` — so a
    // refused `structure/paragraphs/` prefix still fetched a valid same-stem
    // carried file. Whether the file SAID anything is a fact the validated
    // trail cannot hold, so it travels beside it: `stated` is property
    // presence on the spine record itself — `null`, a record, a list, a
    // number, a flag, '', whitespace and a wrong namespace are each a
    // statement this page refused, never an absence. `textTrail`, not
    // `trail`: the prefix is the head of a URL this page requests, and only
    // the route's own namespace may head one.
    //
    // V11 asks the spine record the same way `fragmentRow` asks the claim:
    // own data, once, so nothing inherited is seen and an own accessor is
    // never invoked to find out. `said` is the third fact the trail cannot
    // hold: whether a NON-EMPTY TEXTUAL value was supplied at all. `textTrail`
    // answers '' both for a string this page refused and for a value that was
    // never a string, and only the first of those may be told to the reader
    // as a reference supplied and unusable as written.
    //
    // V12, the V11 review: reading an inherited prefix as no prefix produced
    // the ONE claim that opens the carried door. Presence and value were also
    // two separate observations of the raw spine — `Object.hasOwn` after
    // `ownData` — so a record could report the property present at the second
    // read having yielded nothing at the first. Both are taken once now, from
    // one snapshot, and a contaminated spine states the shape that is neither
    // this route's absence nor a statement it derived: something was said
    // here, this page cannot say a textual value was supplied, and no trail
    // survives. That resolves unestablished — no request, no carried door.
    const spine = requestSnapshot(record, ['text_prefix']);
    const value = spine.value.text_prefix;
    const prefix = Object.freeze(spine.sound
      ? {
        stated: spine.stated.text_prefix,
        said: sound(value) !== '',
        trail: textTrail(value)
      }
      : { stated: true, said: false, trail: '' });
    const rows = [];
    // `records` rather than `file.fragments || []`: a spine whose `fragments`
    // is a record or a string is a broken record, and mapping over it threw out
    // of the render tail — past `aria-busy`, past the tally, past the
    // announcement. Its MEMBERS are asked the same question, because a `null`
    // among them threw on the very next line and took every valid sibling with
    // it, and a scalar among them became a blank row that was still counted.
    for (const fragment of records(inventory)) {
      // FROZEN WHERE IT IS MADE, which is inside `fragmentRow` since V14: the
      // row is the only channel across the page boundary, and an exported
      // entry point that hands a caller a mutable row hands it a different
      // contract from the one the page holds.
      const row = fragmentRow(fragment, sources, prefix);
      if (row) rows.push(row);
    }
    // EVERY SOURCE, ONCE. `chapterVoices`, the absence disclosure and the
    // readability question each walked `sources` and each asked its members
    // again; they are all answered from this one walk. A member that is not a
    // record contributes nothing and says so — the V6 finding — and the walk
    // that finds it is the walk that decides readability.
    const voices = new Map();
    const editions = [];
    for (const one of carriedSources.order) {
      const wanted = voiceKey(one);
      if (wanted && !voices.has(wanted)) {
        voices.set(wanted, Object.freeze({
          key: wanted,
          voice: sound(one.voice),
          // Named for a translation and deliberately blank for an original.
          // The reader asking for the author's own language is asking one
          // question, not one per language: a chapter holding Ambrose's Latin
          // beside Severian's Greek holds both authors' own words, and
          // offering them separately would put the reader back on the axis
          // this replaced.
          language: sound(one.voice) === TRANSLATION
            ? voiceLanguage(one.language) : ''
        }));
      }
      // The three members the absence disclosure reads, taken here so that no
      // later mutation of an edition record can change which works this
      // chapter is said to stand for.
      editions.push(Object.freeze({
        work_id: ident(one.work_id),
        author: sound(one.author),
        work: sound(one.work)
      }));
    }
    // A SPINE DOES NOT CARRY THE ROUTE'S OWN WORD FOR A RECORD THAT WOULD NOT
    // COME. `unfetched` is how `chapterFile` says a request failed, and the
    // contract's twelve keys do not include it — so a 200 carrying one was a
    // payload forging the page's own failure, and its string was printed to a
    // reader inside the broken-record sentence.
    //
    // AND A LIST OF MEMBERS NONE OF WHICH IS ONE. `fragments: []` is a real
    // recorded emptiness and 512 of the 562 tracked spines carry it. A
    // NON-EMPTY list that yields no fragment is a record that tried to say
    // something and said nothing this page can read — and answering it with
    // "Nothing held here" turns an over-claim into a manufactured negative,
    // which is the trade this correction exists to refuse.
    //
    // AND A RECORD SOMETHING ELSE ANSWERED FOR. The nested rows are taken
    // first so that what they found is part of the one verdict.
    const refusals = normalizeRefusals(refused, verdict);
    const blocked = Object.freeze(blockedRows(barred, verdict));
    const leads = Object.freeze(leadRows(leading, verdict));
    const withdrawn = Object.freeze(withdrawnRows(gone, verdict));
    const unreadable = verdict.contaminated
      || inventory === null
      || (carried !== undefined && held !== carried)
      || (refused !== undefined && bag(refused) !== refused)
      || stopped !== undefined
      || carriedSources.members
      || (inventory.length > 0 && rows.length === 0);
    const made = Object.create(null);
    made.id = 'chapter-projection-' + pass;
    made.pass = pass;
    made.unreadable = unreadable;
    // THE VALUE, NOT ONLY ITS EFFECT. V13 folded `unfetched` into readability
    // and discarded the string the page prints, so the page read the raw
    // record a second time to get it. It is normalized here, exactly as the
    // page normalized it, and read from here by everything.
    made.unfetched = sound(stopped);
    made.prefix = prefix;
    made.rows = Object.freeze(rows);
    made.voices = Object.freeze(Array.from(voices.values()).sort(byVoice));
    made.editions = Object.freeze(editions);
    made.refusals = refusals;
    made.blocked = blocked;
    made.leads = leads;
    made.withdrawn = withdrawn;
    // `sealed`, not `whole`: this file already has a `whole()` that types a
    // recorded number, and a const of that name would shadow it for the
    // length of this function.
    const sealed = Object.freeze(made);
    // WHICH PROJECTION MADE THIS ROW, recorded against the row itself. The
    // request that a row initiates is owned by this projection because the
    // row is this projection's, and no path string decides that afterwards.
    for (const row of rows) rowOwners.set(row, sealed);
    return sealed;
  }

  /**
   * EVERY NESTED SOURCE, NORMALIZED ONCE, UNDER ONE RULE.
   *
   * V14, the V13 review. `sources` was walked as raw data by two consumers
   * that disagreed about what a member is. The voices and editions walk read
   * `sources[key]` as a plain lookup, which INVOKES an own accessor; every
   * fragment row read the same key through `ownData`, which declines one. So
   * `sources["1"]` written as `get "1"() {…}` gave a real edition its voice,
   * its author and its work in the chapter's own claims, and gave every
   * fragment standing under it nothing — one projection stating two
   * incompatible things about one edition, and the accessor invoked once per
   * consumer besides.
   *
   * One rule now, and it is the stronger of the two: a source entry is the
   * OWN DATA at its key, and each of its shared fields is the own data at
   * that name. An accessor is never invoked — not once, not by anybody — so a
   * getter that answers differently on a second read, or that throws, or that
   * mutates the record it is asked about, has no way in. A key whose value is
   * not a plain record is a member this page cannot read, and it says so the
   * way the walk always said so: the chapter is unreadable, whole, rather
   * than partly believed.
   *
   * `translators` is normalized here rather than per fragment because it is
   * the one shared field that is a container: a list read once and frozen
   * cannot grow a name between the edition that states it and the fragments
   * that stand under it.
   */
  function normalizeSources(held) {
    const map = Object.create(null);
    const order = [];
    let members = false;
    for (const key in held) {
      if (!Object.hasOwn(held, key)) continue;
      const source = ownData(held, key);
      const one = bag(source);
      if (one !== source) members = true;
      const kept = Object.create(null);
      for (const name of SHARED_WITH_EDITION) {
        if (!Object.hasOwn(one, name)) continue;
        const value = ownData(one, name);
        kept[name] = name === 'translators'
          ? Object.freeze(list(value).map(sound).filter(Boolean)) : value;
      }
      Object.freeze(kept);
      map[key] = kept;
      order.push(kept);
    }
    const taken = Object.create(null);
    taken.map = Object.freeze(map);
    taken.order = Object.freeze(order);
    taken.members = members;
    return Object.freeze(taken);
  }

  /** One projected fragment row, sealed with the two members that are not scalar. */
  function freezeRow(row) {
    Object.freeze(row.translators);
    return Object.freeze(row);
  }

  /**
   * ONE CHAPTER'S RECORDED REFUSALS, normalized once.
   *
   * `refusalNote` is asked per edition and per chapter as the reader moves,
   * so it cannot be answered at projection time — but what it reads can be
   * taken here. A null-prototype map of frozen `{kind, chapter, note}` rows
   * keyed by edition: nothing inherited answers the edition lookup, and a
   * refusal member mutated after the chapter was read cannot change the
   * strongest claim this page makes.
   */
  function normalizeRefusals(value, verdict) {
    const held = bag(value);
    const kept = Object.create(null);
    for (const key in held) {
      if (!Object.hasOwn(held, key)) continue;
      const rows = [];
      // Own data at the key, in the list and in each member, like the roots
      // above it (`ownMember`): a refusal is the strongest claim this page
      // makes, and a prototype may not make it for the record.
      for (const one of records(ownMembers(ownMember(held, key, verdict), verdict))) {
        rows.push(Object.freeze({
          kind: sound(ownMember(one, 'kind', verdict)),
          chapter: whole(ownMember(one, 'chapter', verdict)),
          note: sound(ownMember(one, 'note', verdict))
        }));
      }
      kept[key] = Object.freeze(rows);
    }
    return Object.freeze(kept);
  }

  /**
   * ONE FRAGMENT'S TEXT, FINALIZED ONCE INTO THE VALUE THE PAGE RENDERS.
   *
   * V7. `sound(loaded.text)` normalized a record, a list and a number alike to
   * `''`, so a payload that arrived unreadable rendered as an EMPTY paragraph
   * and the route finished without ever saying the words could not be read.
   * Nothing was shown and nothing was claimed, which reads to a reader exactly
   * like a fragment whose text is blank.
   *
   * V16, the V15 review. V15 shallow-froze the RAW PARSED FILE and shared
   * that by path, then projected it here, at render time, by ordinary
   * property lookup. Three things followed. A frozen object still answers
   * from its prototype, so `Object.create({text: '…'})` — or a prototype
   * mutated after the value was already cached — turned an unreadable payload
   * into a readable one between one reader and the next. An own accessor was
   * still CALLED, so a getter answering differently on the second read
   * decided the page. And the shared value was raw: whatever nested mutable
   * structure the file carried stayed reachable and stayed mutable.
   *
   * So the projection moves to the SETTLEMENT and produces the finished value
   * itself. Every field is taken by own descriptor — `ownData`, so nothing
   * inherited is visible and no getter is invoked — and every field is a
   * scalar by construction: `sealText` admits a boolean or `sound()`'s
   * string and nothing else, so no nested object can be in the result to be
   * mutated afterwards. The record has a null prototype, so it has no
   * inherited authority of its own, and it is frozen. What the path cache
   * shares is this value: owner-independent, deterministic in its keys, and
   * finished before it is reachable.
   *
   * `present` is the third state the page needs and the raw object could not
   * carry: a row whose record resolves NO ADDRESS asks nothing and renders
   * `NO_TEXT`, which is a finalized value like any other rather than a
   * sentinel the page has to recognize by identity.
   */
  const TEXT_SCHEMA = Object.freeze(['present', 'unreadable', 'text', 'basis',
    'date_basis', 'acknowledgement', 'acknowledgement_broken']);

  const contents = new WeakSet();
  // Optional nested metadata belongs to the same finalized body, without
  // widening its established scalar schema. Freeze every retained child too.
  const snippetSets = new WeakMap();
  const snippetProblems = new WeakMap();
  const sourceRecords = new WeakMap();
  const versionBases = new WeakMap();
  const textStructures = new WeakMap();

  function sealText(fields) {
    const made = Object.create(null);
    for (const name of TEXT_SCHEMA) {
      // OWN DATA HERE TOO, and for the same reason one level out: `fields` is
      // an ordinary literal, so an unstated member of the schema would be
      // answered by `Object.prototype`. A polluted prototype contributed
      // `text` and `acknowledgement_broken` to a finalized value that had
      // stated neither — the one field this file seals against the WORLD and
      // then read from it. Every schema member is now taken from the literal's
      // own table or not at all.
      const value = Object.hasOwn(fields, name) ? fields[name] : undefined;
      // Source offsets refer to these exact words, including outer whitespace.
      made[name] = name === 'text' && typeof value === 'string' ? value
        : typeof value === 'boolean' ? value : sound(value);
    }
    Object.freeze(made);
    contents.add(made);
    return made;
  }

  /**
   * The finished value for a row that resolves no text file at all. Every
   * member of the schema is stated, so the record is the schema and nothing
   * about it is decided elsewhere.
   */
  const NO_TEXT = sealText({
    present: false,
    unreadable: false,
    text: '',
    basis: '',
    date_basis: '',
    acknowledgement: '',
    acknowledgement_broken: false
  });

  /**
   * WHAT THE PAGE MAY SAY ABOUT ONE FINALIZED BODY, and whether it is the
   * fragment's words or a statement about their absence.
   *
   * The same reason V10 put `TEXT_REFUSED` here and V15 moved three of the
   * page's paragraphs after it: `catena.js` is at its gzipped ceiling and
   * this file has none, and the model already knows which of the three
   * things it is entitled to assert. The page holds one branch and writes
   * what this hands it.
   */
  const TEXT_ABSENT =
    'This fragment carries no text file, so nothing of it can be shown.';
  const TEXT_UNREADABLE =
    'The text of this fragment arrived in a form this page cannot read.';
  const TEXT_LOST = 'The text of this fragment was not published beside the page.';
  const TEXT_FAILED = 'The text of this fragment could not be loaded: ';

  function bodySaying(content) {
    // Own data, like every other semantic member of this file. A finalized
    // value has a null prototype and cannot answer from one, so this is a
    // statement about what the function will accept rather than about what
    // the page hands it: nothing inherited decides which of the three things
    // the page says, whatever it is asked about.
    const held = bag(content);
    const present = ownData(held, 'present') === true;
    const missing = !present || ownData(held, 'unreadable') === true;
    return Object.freeze({
      missing: missing,
      said: !missing ? (typeof ownData(held, 'text') === 'string' ? ownData(held, 'text') : '')
        : snippetProblems.get(held) || (present ? TEXT_UNREADABLE : TEXT_ABSENT)
    });
  }

  const TEXT_UNSAID = 'the reason was not stated.';

  /**
   * The same, for a reported transport failure. A failure is a body.
   *
   * The reason is TAKEN, never coerced: a rejection carrying a stated
   * message states it, a rejection that is itself text states that, and
   * anything else — a record with no message, a hostile object with no
   * primitive form — says that no reason was stated rather than printing
   * `[object Object]` at the reader or throwing out of the sink.
   */
  function failureSaid(missing, error) {
    // OWN DATA, like every other semantic member of this file: a rejection
    // carrying an accessor for `message` has it declined rather than run.
    const why = sound(ownData(bag(error), 'message')) || sound(error);
    return missing ? TEXT_LOST : TEXT_FAILED + (why || TEXT_UNSAID);
  }

  /** E1-hardened resolution of one row's text transport target (direct or packed).
   *  Always records the V14 row-ownership witness through `textAsked(row)`.
   *  Fails closed (`mode: 'invalid'`) on partial, polluted, accessor-backed, or
   *  out-of-namespace pack descriptors instead of falling back to direct paths. */
  function textTarget(index, row) {
    const directPath = textAsked(row);
    if (!rowOwners.has(row)) return null;
    if (!directPath) return Object.freeze({ mode: 'none', path: '' });
    if (realmAdmitsThenable()) return Object.freeze({ mode: 'invalid', path: directPath });
    const root = bag(index);
    if (root !== index || !plainPrototype(root)) {
      return Object.freeze({ mode: 'invalid', path: directPath });
    }
    const above = Object.getPrototypeOf(root);
    if (above !== null && 'text_parts' in above) {
      return Object.freeze({ mode: 'invalid', path: directPath });
    }
    const spot = Object.getOwnPropertyDescriptor(root, 'text_parts');
    if (spot === undefined) return Object.freeze({ mode: 'direct', path: directPath });
    const id = ident(ownData(row, 'id'));
    const part = partName(ownData(row, 'part'));
    if (!Object.hasOwn(spot, 'value') || !id || !part ||
        !validPackSpec(spot.value, TEXT_PARTS_SCHEMA, TEXT_PART_HOME) ||
        directPath !== TEXT_HOME + id + '.json') {
      return Object.freeze({ mode: 'invalid', path: directPath });
    }
    return Object.freeze({
      mode: 'packed',
      id: id,
      path: directPath,
      partPath: TEXT_PART_HOME + part + PACK_SUFFIX
    });
  }

  function packEntry(pack, id) {
    if (realmAdmitsThenable()) return { state: 'invalid', value: null };
    const wantId = ident(id);
    if (!wantId) return { state: 'invalid', value: null };
    const root = bag(pack);
    if (root !== pack || !plainPrototype(root)) return { state: 'invalid', value: null };
    const above = Object.getPrototypeOf(root);
    if (above !== null && wantId in above) return { state: 'invalid', value: null };
    const spot = Object.getOwnPropertyDescriptor(root, wantId);
    if (spot === undefined) return { state: 'missing', value: null };
    if (!Object.hasOwn(spot, 'value')) return { state: 'invalid', value: null };
    const entry = bag(spot.value);
    if (entry !== spot.value || !plainPrototype(entry)) return { state: 'invalid', value: null };
    const verdict = { contaminated: false };
    const entryId = ownMember(entry, 'id', verdict);
    if (verdict.contaminated || entryId !== wantId) return { state: 'invalid', value: null };
    return { state: 'ok', value: entry };
  }

  /** True only when `pack` is a valid plain part that genuinely lacks `id`. */
  function packMissing(pack, id) {
    return packEntry(pack, id).state === 'missing';
  }

  // Retain only this member of a part. Preserve the distinction between an
  // absent and an invalid entry.
  function packSlice(pack, id) {
    const entry = packEntry(pack, id);
    if (entry.state === 'invalid') return null;
    const slice = Object.create(null);
    if (entry.state === 'ok') slice[id] = entry.value;
    return slice;
  }

  /** Finalize a fragment body from its entry in a text part: the words, and the
   *  apparatus members this page knows by name. */
  function packedTextPayload(id, part) {
    const wantId = ident(id);
    if (!wantId || realmAdmitsThenable()) return textPayload(null);
    const held = packEntry(part, wantId);
    if (held.state !== 'ok') return textPayload(null);
    const verdict = { contaminated: false };
    const merged = Object.create(null);
    merged.id = wantId;
    for (const name of ['text', ...APPARATUS_FIELDS]) {
      const value = ownMember(held.value, name, verdict);
      if (verdict.contaminated) return textPayload(null);
      if (value !== undefined) merged[name] = value;
    }
    return textPayload(merged);
  }

  function textPayload(loaded) {
    // A value that crossed the loader while a `then` stood on the prototypes
    // `JSON.parse` builds on may not be the document that was fetched
    // (`realmAdmitsThenable`). It is read as nothing at all — no words, no
    // acknowledgement, no basis — so it finalizes as unreadable below.
    const record = realmAdmitsThenable() ? Object.create(null) : bag(loaded);
    const rawText = ownData(record, 'text');
    const text = typeof rawText === 'string' ? rawText : '';
    const acknowledged = ownData(record, 'acknowledgement');
    const snippets = readSnippets(record, text);
    const made = sealText({
      present: true,
      // A payload is a record that states its words. Anything else — a list, a
      // string, a number, a record whose `text` is not text — is a file this
      // page could not read, and it says so instead of showing nothing.
      unreadable: record !== loaded || !sound(text) || snippets === null,
      text: text,
      basis: sound(ownData(record, 'basis')),
      date_basis: sound(ownData(record, 'date_basis')),
      acknowledgement: sound(acknowledged),
      acknowledgement_broken: broken(acknowledged)
    });
    snippetSets.set(made, snippets || Object.freeze([]));
    if (snippets === null) snippetProblems.set(made,
      'The recorded commentary snippets do not identify valid exact passages in this text. The fragment cannot be shown.');
    sourceRecords.set(made, readSourceRecord(ownData(record, 'source_record')));
    versionBases.set(made, englishVersionLinks(ownData(record, 'english_versions'), true));
    textStructures.set(made, !made.unreadable ? readTextStructure(record, text) : null);
    return made;
  }

  const PARAGRAPH_KINDS = Object.freeze(['lemma', 'commentary', 'plain']);

  function isSurrogateSafe(text, at) {
    return !(at > 0 && at < text.length &&
      /[\uD800-\uDBFF]/.test(text[at - 1]) && /[\uDC00-\uDFFF]/.test(text[at]));
  }

  function validSpan(pair, min, max, text) {
    if (!Array.isArray(pair) || pair.length !== 2) return null;
    const s = ownData(pair, '0'), e = ownData(pair, '1');
    if (!Number.isSafeInteger(s) || !Number.isSafeInteger(e) ||
        s < min || e <= s || e > max ||
        !isSurrogateSafe(text, s) || !isSurrogateSafe(text, e)) return null;
    return Object.freeze([s, e]);
  }

  /** Optional additive text_structure sidecar (UTF-16 offsets into verbatim
   *  `text`). Applied whole or declined whole (guidance/web-data.md): an
   *  invalid structure never corrupts or blocks plain `text`. */
  function readTextStructure(record, text) {
    if (!Object.hasOwn(record, 'text_structure')) return null;
    const raw = ownData(record, 'text_structure');
    const obj = bag(raw);
    if (obj !== raw || ownData(obj, 'version') !== 1) return null;
    const paras = ownData(obj, 'paragraphs');
    if (!Array.isArray(paras) || !paras.length) return null;
    const out = [];
    for (let i = 0; i < paras.length; i++) {
      const p = ownData(paras, String(i));
      const row = bag(p);
      if (row !== p) return null;
      const start = ownData(row, 'start'), end = ownData(row, 'end');
      const kind = ownData(row, 'kind');
      if (!Number.isSafeInteger(start) || !Number.isSafeInteger(end) ||
          start < 0 || end <= start || end > text.length ||
          (out.length && start < out[out.length - 1].end) ||
          !isSurrogateSafe(text, start) || !isSurrogateSafe(text, end) ||
          !PARAGRAPH_KINDS.includes(kind)) return null;
      let speaker = null;
      if (Object.hasOwn(row, 'speaker')) {
        speaker = validSpan(ownData(row, 'speaker'), start, end, text);
        if (!speaker) return null;
      }
      let transition = null;
      if (Object.hasOwn(row, 'transition')) {
        transition = validSpan(ownData(row, 'transition'), start, end, text);
        if (!transition) return null;
      }
      const notes = [];
      if (Object.hasOwn(row, 'notes')) {
        const rawNotes = ownData(row, 'notes');
        if (!Array.isArray(rawNotes)) return null;
        for (let j = 0; j < rawNotes.length; j++) {
          const span = validSpan(ownData(rawNotes, String(j)), start, end, text);
          if (!span || (notes.length && span[0] < notes[notes.length - 1][1])) return null;
          notes.push(span);
        }
      }
      out.push(Object.freeze({
        start, end, kind, speaker, transition, notes: Object.freeze(notes)
      }));
    }
    return Object.freeze({ version: 1, paragraphs: Object.freeze(out) });
  }

  /** Split plain text on blank lines into non-empty paragraph blocks, preserving
   *  inline `[ed. note: ...]` spans when present. */
  function plainBlocks(raw) {
    if (typeof raw !== 'string' || !raw.trim()) return Object.freeze([]);
    const parts = raw.split(/\n\s*\n+/).map((p) => p.trim()).filter(Boolean);
    const out = parts.map((part) => {
      const notes = [];
      const re = /\[ed\.\s*note:[^\]]+\]/gi;
      let match;
      while ((match = re.exec(part)) !== null) {
        notes.push(Object.freeze([match.index, match.index + match[0].length]));
      }
      return Object.freeze({
        kind: 'plain', text: part, speaker: null, transition: null,
        notes: Object.freeze(notes)
      });
    });
    return Object.freeze(out);
  }

  /** Structured paragraph/lemma/speaker/note blocks for a finalized text body
   *  (or a UTF-16 `[start, end)` snippet slice inside it). Shared identically
   *  by the Web UI and Lectern TUI. */
  function textBlocks(content, range) {
    if (!contents.has(content) || content.unreadable) return Object.freeze([]);
    const full = content.text;
    const lo = range && Number.isSafeInteger(range.start) ? Math.max(0, range.start) : 0;
    const hi = range && Number.isSafeInteger(range.end) ? Math.min(full.length, range.end) : full.length;
    if (hi <= lo) return Object.freeze([]);
    const struct = textStructures.get(content);
    if (!struct || !struct.paragraphs.length) return plainBlocks(full.slice(lo, hi));
    const blocks = [];
    for (const p of struct.paragraphs) {
      if (p.end <= lo || p.start >= hi) continue;
      const s = Math.max(p.start, lo), e = Math.min(p.end, hi);
      if (e <= s) continue;
      const slice = full.slice(s, e);
      const lead = slice.length - slice.trimStart().length;
      const trimmed = slice.trim();
      if (!trimmed) continue;
      const base = s + lead;
      const limit = base + trimmed.length;
      const rel = (span) => {
        if (!span) return null;
        const a = Math.max(span[0], base), b = Math.min(span[1], limit);
        return b > a ? Object.freeze([a - base, b - base]) : null;
      };
      const notes = p.notes.map(rel).filter(Boolean);
      blocks.push(Object.freeze({
        kind: p.kind,
        text: trimmed,
        speaker: rel(p.speaker),
        transition: rel(p.transition),
        notes: Object.freeze(notes)
      }));
    }
    return blocks.length ? Object.freeze(blocks) : plainBlocks(full.slice(lo, hi));
  }

  function chapterSpan(ext, chapter) {
    const ch = whole(chapter);
    if (ch === null) return null;
    const fc = whole(ownData(ext, 'first_chapter')), lc = whole(ownData(ext, 'last_chapter'));
    const fv = whole(ownData(ext, 'first_verse')), lv = whole(ownData(ext, 'last_verse'));
    if (fc === null || lc === null || ch < fc || ch > lc) return null;
    const crossesBefore = fc < ch;
    const crossesAfter = lc > ch;
    const start = crossesBefore ? 1 : (fv === null ? 1 : fv);
    const end = crossesAfter ? null : (lv === null ? start : lv);
    if (end !== null && end < start) return null;
    return Object.freeze({ start, end, crossesBefore, crossesAfter });
  }

  function fragmentChapterSpans(fragment, chapter) {
    return bookExtents(fragment).map((extent) => chapterSpan(extent, chapter)).filter(Boolean)
      .sort((a, b) => a.start - b.start || (a.end ?? Infinity) - (b.end ?? Infinity));
  }

  function fragmentChapterSpan(fragment, chapter) {
    return fragmentChapterSpans(fragment, chapter)[0] || null;
  }

  /** Map canonical verse numbers in `chapter` to covering fragments from the
   *  given filtered fragment list. Strictly read-only over validated extents. */
  function verseCommentaryMap(fragments, chapter, chapterLastVerse) {
    const ch = whole(chapter);
    const maxV = whole(chapterLastVerse);
    const byVerse = Object.create(null);
    if (ch === null) return Object.freeze({ byVerse: Object.freeze(byVerse), count: 0, verses: Object.freeze([]) });
    const rows = records(fragments);
    const acc = new Map();
    for (const row of rows) {
      for (const span of fragmentChapterSpans(row, ch)) {
        const lo = Math.max(1, span.start);
        const hi = span.end !== null ? (maxV !== null ? Math.min(span.end, maxV) : span.end)
          : (maxV !== null ? maxV : lo);
        if (hi < lo) continue;
        const id = ident(ownData(row, 'id'));
        const author = sound(ownData(row, 'author'));
        for (let v = lo; v <= hi; v += 1) {
          let entry = acc.get(v);
          if (!entry) {
            entry = { ids: [], authors: [] };
            acc.set(v, entry);
          }
          if (id && !entry.ids.includes(id)) entry.ids.push(id);
          if (author && !entry.authors.includes(author)) entry.authors.push(author);
        }
      }
    }
    const verses = Array.from(acc.keys()).sort((a, b) => a - b);
    for (const v of verses) {
      const entry = acc.get(v);
      byVerse[String(v)] = Object.freeze({
        count: entry.ids.length,
        fragmentIds: Object.freeze(entry.ids),
        authors: Object.freeze(entry.authors)
      });
    }
    return Object.freeze({
      byVerse: Object.freeze(byVerse),
      count: verses.length,
      verses: Object.freeze(verses)
    });
  }

  /** Order fragments by their opening verse in `chapter`, breaking ties by
   *  closing verse and preserving prior chronological/spine order. Never
   *  invents composition dates. */
  function commentaryByVerse(fragments, chapter) {
    const ch = whole(chapter);
    const rows = records(fragments);
    if (ch === null) return Object.freeze(rows.slice());
    return Object.freeze(rows.map((row, index) => ({
      row, index, span: fragmentChapterSpan(row, ch)
    })).sort((a, b) => {
      const as = a.span ? a.span.start : Infinity;
      const bs = b.span ? b.span.start : Infinity;
      if (as !== bs) return as - bs;
      const carried = Number(!!(b.span && b.span.crossesBefore)) -
        Number(!!(a.span && a.span.crossesBefore));
      if (carried) return carried;
      const ae = a.span ? (a.span.end === null ? Infinity : a.span.end) : Infinity;
      const be = b.span ? (b.span.end === null ? Infinity : b.span.end) : Infinity;
      if (ae !== be) return ae - be;
      return a.index - b.index;
    }).map((item) => item.row));
  }

  function dedupeNotes(notes) {
    const seen = new Set();
    const out = [];
    for (const item of list(notes)) {
      const text = sound(item);
      if (text && !seen.has(text)) {
        seen.add(text);
        out.push(text);
      }
    }
    return Object.freeze(out);
  }

  function humanRefusal(problem, bibleLabel) {
    const text = sound(problem);
    // The generator names the edition first and writes for a maintainer. The
    // reader needs what it means here and what to do about it.
    if (/^The (Scripture chapter correspondence could|recorded Scripture extent) /.test(text)) {
      return 'This chapter could not be read in ' + (sound(bibleLabel) || 'this edition') +
        '. Reloading may recover it; the commentary is unaffected.';
    }
    return /^[a-z0-9-]+: /.test(text)
      ? (sound(bibleLabel) || 'This edition') + ' arranges this part of the book differently, and ' +
        'which of its verses belong to this chapter is not established. Choose another edition to ' +
        'read the chapter here; the commentary is unaffected.'
      : text.replace(/ \([^()]*\.json(?:\.gz)?\)/, '');
  }

  function humanRecast(note) {
    const text = sound(note);
    if (!text) return '';
    return text
      .replace(/\bPs\s+(\d+)/g, 'Psalm $1')
      .replace(/\bPsalms\s+(\d+)/g, 'Psalm $1')
      .replace(/\bhebrew numbering\b/g, 'Hebrew numbering')
      .replace(/\bvulgate numbering\b/g, 'Vulgate numbering');
  }

  // Optional reviewed offsets are UTF-16, as String.slice uses them. Never
  // trim the parent text or repair an offset: either would change its witness.
  function readSnippets(record, text) {
    if (!Object.hasOwn(record, 'snippets')) return Object.freeze([]);
    const rows = ownData(record, 'snippets');
    if (!Array.isArray(rows)) return null;
    for (const character of text) if (/^[\uD800-\uDFFF]$/u.test(character)) return null;
    const out = [], ids = new Set();
    const boundary = (at) => !(at > 0 && at < text.length &&
      /[\uD800-\uDBFF]/.test(text[at - 1]) && /[\uDC00-\uDFFF]/.test(text[at]));
    for (let i = 0; i < rows.length; i++) {
      const row = bag(ownData(rows, String(i)));
      const id = ownData(row, 'id'), start = ownData(row, 'start'), end = ownData(row, 'end');
      const locator = ownData(row, 'locator'), basis = ownData(row, 'basis');
      const extent = normalizedExtent(ownData(row, 'extent'));
      if (typeof id !== 'string' || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id) || ids.has(id) ||
          !Number.isSafeInteger(start) || !Number.isSafeInteger(end) || start < 0 || end <= start ||
          (out.length && start < out[out.length - 1].end) ||
          end > text.length || !boundary(start) || !boundary(end) || !sound(text.slice(start, end)) ||
          (start > 0 && !/\s/u.test(text[start - 1])) || (end < text.length && !/\s/u.test(text[end])) ||
          !sound(locator) || !sound(basis) || !completeExtent(extent)) return null;
      ids.add(id);
      out.push(Object.freeze({ id, start, end, extent, locator, basis,
        text: text.slice(start, end) }));
    }
    return Object.freeze(out);
  }

  /** Exact reviewed excerpts overlapping the canonical selection, in source
   * order. No match means use the full natural fragment, never an absence. */
  function matchingSnippets(content, token, chapter, verses = '') {
    if (!contents.has(content) || content.unreadable || !bookToken(token) ||
        whole(chapter) === null || !parseVerses(verses)) return Object.freeze([]);
    return Object.freeze((snippetSets.get(content) || []).filter((row) =>
      row.extent.token === token && touchesPassage(row.extent, chapter, verses)));
  }

  function readSourceRecord(value) {
    const row = bag(value), out = Object.create(null);
    for (const key of ['edition_id', 'artifact_id', 'artifact_sha256', 'segment_id']) {
      const raw = ownData(row, key);
      if (raw === undefined && key === 'segment_id') continue;
      if (key === 'artifact_sha256' ? typeof raw !== 'string' || !/^[a-f0-9]{64}$/.test(raw) : !ident(raw)) return null;
      out[key] = raw;
    }
    for (const key of ['physical_line_ranges', 'artifact_page_ranges']) {
      if (!Object.hasOwn(row, key)) continue;
      const ranges = ownData(row, key);
      if (!Array.isArray(ranges)) return null;
      const kept = [];
      for (let i = 0; i < ranges.length; i++) {
        const range = ownData(ranges, String(i));
        if (!Array.isArray(range) || range.length !== 2) return null;
        const first = whole(ownData(range, '0')), last = whole(ownData(range, '1'));
        if (first === null || last === null || last < first) return null;
        kept.push(Object.freeze([first, last]));
      }
      out[key] = Object.freeze(kept);
    }
    return Object.freeze(out);
  }

  function sourceRecord(content) { return sourceRecords.get(content) || null; }

  /** Why this English corresponds to the passage whose loaded body is given, or
   *  ''. The ground travels with the words it explains, not with the chapter. */
  function versionBasis(content, englishId) {
    const link = (versionBases.get(content) || []).find((one) => one.passage_id === englishId);
    return link ? link.basis : '';
  }

  /* ------------------------------------------------------------------------
   * The index, and the addresses derived from it
   *
   * Every one of these answers a question the page used to answer by string
   * concatenation over raw record members — which is how `[object Object]`
   * reached a fetched URL, and how a malformed index member threw during
   * startup and left the page saying "Loading…" for ever.
   * --------------------------------------------------------------------- */

  /**
   * One canon entry as this page may use it, or null.
   *
   * A book must be able to state its own token, its own name and how many
   * chapters it has before the page may put it in a control, range an address
   * against it, or write its name into a heading. A member that cannot is not
   * a book of the canon so far as this page is concerned, and is left out
   * rather than rendered as `undefined` or counted as a book.
   */
  // The two testaments this canon divides itself into, and the words the page
  // is licensed to print for each. There is no third, and no default: an
  // `else` here printed "New Testament" over a book whose record said
  // `{"half": "old"}`, which is a claim about the canon made out of a value
  // nobody could read.
  const TESTAMENTS = { old: 'Old Testament', new: 'New Testament' };

  function canonBook(entry) {
    const record = bag(entry);
    // `bookToken`: the token becomes a directory inside a chapter request.
    const token = bookToken(record.token);
    const name = sound(record.name);
    const chapters = whole(record.chapters);
    if (!token || !name || chapters === null) return null;
    const testament = sound(record.testament);
    const stated = Object.hasOwn(TESTAMENTS, testament);
    return {
      token: token,
      name: name,
      chapters: chapters,
      testament: stated ? testament : '',
      // The words themselves, derived here beside the value that licenses
      // them, so the page cannot say one while holding the other.
      testamentName: stated ? TESTAMENTS[testament] : '',
      // `ident`: the path becomes a directory in a paragraph-layer request.
      path: ident(record.path)
    };
  }

  /** Every book of the canon this page can state, in the order given. */
  function canonBooks(canon) {
    const books = [];
    for (const entry of records(canon)) {
      const book = canonBook(entry);
      if (book) books.push(book);
    }
    return books;
  }

  /** One of them by its token, or null. */
  const booksByToken = new WeakMap();
  function bookOf(canon, token) {
    const wanted = sound(token);
    if (!wanted || !Array.isArray(canon)) return null;
    let books = booksByToken.get(canon);
    if (!books) {
      books = new Map();
      for (const book of canonBooks(canon)) if (!books.has(book.token)) books.set(book.token, book);
      booksByToken.set(canon, books);
    }
    return books.get(wanted) || null;
  }

  // 'present' also lists research-only chapters. Only explicit excerpt counts
  // in this supplementary index can offer a chapter in the commentary finder.
  function commentaryHoldings(index, books) {
    const held = records(ownMembers(ownData(bag(index), 'held'), {}));
    const result = [];
    for (const book of records(books)) {
      const matching = held.filter((one) => ownData(one, 'token') === book.token);
      if (matching.length !== 1) continue;
      const record = matching[0];
      const present = new Set(ownMembers(ownData(record, 'present'), {}));
      const listed = new Map();
      for (const row of records(ownMembers(ownData(record, 'commentary_chapters'), {}))) {
        const chapter = whole(ownData(row, 'chapter'));
        const fragments = whole(ownData(row, 'fragments'));
        const english = ownData(row, 'english');
        if (chapter && chapter <= book.chapters && present.has(chapter) && fragments &&
            Number.isSafeInteger(english) && english >= 0 && english <= fragments) {
          listed.set(chapter, listed.has(chapter) ? null : { chapter, fragments, english });
        }
      }
      const chapters = [...listed.values()].filter(Boolean);
      if (chapters.length) result.push({ token: book.token, name: book.name,
        chapters: chapters.sort((a, b) => a.chapter - b.chapter) });
    }
    return result;
  }

  /**
   * Where one chapter's spine stands: its path, `''` where nothing is held on
   * that chapter, or `null` where the record cannot say either.
   *
   * THE THIRD ANSWER IS THE POINT OF THE FUNCTION. "Nothing held here" is a
   * claim about the corpus, and a record this page cannot read establishes no
   * such claim; a malformed `present` list or a malformed `path` must reach
   * the page's broken-record notice instead, because an absence inferred from
   * a parse failure is precisely the manufactured negative this boundary
   * exists to refuse. The path itself is composed only from sound text and a
   * whole number: a request for `…/[object Object].json` is a request against
   * nothing, and this page does not make it.
   */
  function chapterPath(index, token, chapter) {
    const wanted = bookToken(token);
    // A BOOK THIS PAGE CANNOT NAME IS NOT A BOOK THE INDEX IS EMPTY OF. V6
    // answered `''` here, which the page reads as recorded emptiness.
    if (!wanted) return null;
    const root = bag(index).held;
    // AND NEITHER IS A HOLDINGS RECORD THAT IS NOT A LIST. `records()` turns a
    // string, a number and a record alike into `[]`, so V6 read every one of
    // them as "this index holds nothing in this book", of every book, and the
    // page said `Nothing held here` over a root it had entirely failed to
    // read. The distinction this whole function exists for is exactly that
    // one: we read the corpus and found nothing, against we could not
    // establish what the corpus holds.
    if (!Array.isArray(root)) return null;
    // EVERY entry for this book, not the first object-shaped one. The V5
    // review proved a malformed same-token record masked a valid sibling
    // standing behind it: `find` stopped at the broken one and the whole book
    // became an unreadable record, though the index stated it perfectly well
    // one member later. Nothing here depends on which order they arrive in.
    //
    // A member that cannot state WHICH BOOK it is about is not merely skipped:
    // it might have been this one, so no emptiness can be drawn from the list
    // that carries it.
    // `readable` is carried through BOTH loops below, and that is the whole of
    // it: V7's first draft consulted it only where no entry for this book was
    // found, so once one readable entry existed the second loop could still
    // answer `''` — a recorded emptiness — with an unreadable sibling standing
    // beside it that might have recorded the very chapter being asked for.
    const held = [];
    let readable = true;
    for (const entry of root) {
      const record = bag(entry);
      const named = record === entry ? bookToken(record.token) : '';
      if (!named) readable = false;
      else if (named === wanted) held.push(record);
    }
    // The index holds nothing at all in this book, and says so of every
    // chapter in it. That is a real, recorded emptiness — and only where every
    // member of the list could be read.
    if (!held.length) return readable ? '' : null;
    const number = whole(chapter);
    if (number === null) return null;
    // A DIGIT WIDTH NOBODY CAN READ COMPOSES THE WRONG PATH. V6 fell back to
    // 1, so a malformed `chapter_digits` sent a real request for a file that
    // cannot exist and reported the 404 as a broken record. Absent is the
    // documented default; present and unreadable is an unreadable index.
    const stated = bag(index).chapter_digits;
    if (stated !== undefined && whole(stated) === null) return null;
    const digits = whole(stated) || 1;
    // '' only if some entry could be read and truthfully recorded no chapter
    // here; `null` if none could be read at all. An absence is a claim, so it
    // is drawn only from a record that states one.
    let recorded = null;
    for (const entry of held) {
      const prefix = trail(entry.path);
      if (!prefix || !Array.isArray(entry.present)) { readable = false; continue; }
      let listed = true;
      let present = false;
      for (const one of entry.present) {
        // A member this page cannot read makes THAT list unreadable, because
        // a chapter's absence from an unreadable list proves nothing.
        if (whole(one) === null) { listed = false; break; }
        if (one === number) present = true;
      }
      if (!listed) { readable = false; continue; }
      if (present) return prefix + String(number).padStart(digits, '0') + '.json';
      recorded = '';
    }
    // `''` only where every record that could have spoken for this book did.
    return readable ? recorded : null;
  }

  /** Resolve one chapter's file: its gzipped shard when `chapter_packs` is
   *  declared, or a direct path when absent. Fails closed (`null`) on a
   *  polluted, accessor-backed or invalid descriptor. */
  function chapterTarget(index, token, chapter) {
    if (realmAdmitsThenable()) return null;
    const root = bag(index);
    if (root !== index || !plainPrototype(root)) return null;
    const above = Object.getPrototypeOf(root);
    if (above !== null && 'chapter_packs' in above) return null;
    const spot = Object.getOwnPropertyDescriptor(root, 'chapter_packs');
    const direct = chapterPath(index, token, chapter);
    if (spot === undefined) {
      return direct ? Object.freeze({ path: direct, logical: direct }) : direct;
    }
    if (!Object.hasOwn(spot, 'value') ||
        !validPackSpec(spot.value, CHAPTER_PACKS_SCHEMA, CHAPTER_PACK_HOME)) return null;
    if (!direct) return direct;
    const match = /^structure\/catena\/([a-z0-9]+(?:[.-][a-z0-9]+)*\/[0-9]+)\.json$/.exec(direct);
    if (!match) return null;
    return Object.freeze({ path: CHAPTER_PACK_HOME + match[1] + PACK_SUFFIX, logical: direct });
  }

  /**
   * Where this edition opens paragraphs in one chapter: its path, `''` where
   * this edition publishes no such layer, or `null` where the layer root
   * cannot be read at all.
   *
   * `''` is not a claim about the chapter: the layer is the EDITION's own, and
   * an edition that publishes none of it leaves every chapter running on,
   * truthfully. What it does mean is that no request is made — a malformed
   * edition record or book path never becomes a fetched URL.
   *
   * V7 adds the third answer for the reason `chapterPath` has one. The V6
   * review proved that a layer root arriving as a string, a list or a number
   * came through `bag()` as `{}` and then out of here as `''`, and the page
   * printed "No paragraph division is held for this chapter in this edition"
   * — a claim about how an edition sets its text, drawn from a file nobody
   * could read.
   */
  /*
   * AND WHY THE PAGE MAY NOT LET THIS RECORD DECIDE IT, kept here for the
   * ceiling's sake. `null` from this function is the layer ROOT unreadable,
   * not the 404 that means this chapter runs on, and the route carries it in
   * its own `unfetched`. A layer that would not come is not a chapter that
   * runs on, and the fetch for an OPTIONAL record may not decide the page: a
   * transport fault on one paragraph file lost the Scripture and 107
   * fragments with it. At startup the same rule governs the layer INDEX —
   * unguarded, a fault there took down the whole bootstrap and blamed the
   * catena index.
   */
  function paragraphPath(layer, edition, bookPath, chapter, token) {
    // A layer that answered 404 is no layer, and that is the absence the page
    // may speak from. The route marks it, because `null` cannot: JSON `null`
    // is a valid document and a 200 carrying it is a file nobody can read,
    // which V7's first pass read as the 404 and printed as an edition that
    // opens no paragraph here.
    // `undefined` IS THE ABSENCE, and it is the only thing that can be: the
    // route resolves its own 404 to it before calling, and no JSON document
    // can be `undefined`. V7's first answer was a record key named `absent`,
    // which meant a layer root could FORGE the page's 404 and suppress the
    // paragraph layer of every chapter of every edition while the page stated
    // a positive fact about how each edition sets its text. A sentinel a
    // payload can carry is not a sentinel.
    //
    // `null` is not the absence either: a 200 answering JSON `null` is a file
    // nobody could read.
    if (layer === undefined) return '';
    const index = bag(layer);
    if (index !== layer) return null;
    // The EDITION KEY is a property lookup again, so it is an identity this
    // corpus issued or it is nothing: `editions[["douay-rheims"]]` resolved a
    // real layer for a value that named no edition.
    const editions = bag(index.editions);
    if (index.editions !== undefined && editions !== index.editions) return null;
    const key = ident(edition);
    // This edition publishes no paragraph layer at all. A real absence, and
    // the one answer here that lets the page say the chapter runs on.
    if (!key || !Object.hasOwn(editions, key)) return '';
    // FROM HERE DOWN EVERY FAILURE IS UNREADABILITY, NOT ABSENCE. V7's first
    // draft answered `''` for an edition record that is not a record and for a
    // `path` that is not a trail, so a member of the layer nobody could read
    // was printed as this edition opening no paragraph here — the same
    // manufactured negative the rest of this function exists to refuse.
    const record = bag(editions[key]);
    if (record !== editions[key]) return null;
    const prefix = trail(record.path);
    const book = ident(bookPath);
    const number = whole(chapter);
    if (!prefix || !book || number === null) return null;
    // AND A DIGIT WIDTH NOBODY CAN READ COMPOSES THE WRONG PATH, exactly as it
    // did in `chapterPath`: the request goes out, 404s, and the 404 is read as
    // an edition that opens no paragraph here.
    const stated = index.chapter_digits;
    if (stated !== undefined && whole(stated) === null) return null;
    // When the index lists which chapters carry paragraph breaks, skip chapters
    // absent from the manifest so unparagraphed chapters incur zero 404 fetches.
    const bookKey = bookToken(token);
    if (bookKey && Object.hasOwn(record, 'chapters')) {
      const chapters = ownData(record, 'chapters');
      if (bag(chapters) !== chapters) return null;
      if (!Object.hasOwn(chapters, bookKey)) return '';
      const present = ownData(chapters, bookKey);
      if (!Array.isArray(present)) return null;
      let matched = false;
      for (let i = 0; i < present.length; i++) {
        const entry = whole(ownData(present, String(i)));
        if (entry === null) return null;
        if (entry === number) matched = true;
      }
      if (!matched) return '';
    }
    return prefix + book + '/' +
      String(number).padStart(whole(stated) || 1, '0') + '.json';
  }

  /** Resolve one chapter's paragraph target: edition gzip pack when `pack_mode`
   *  is declared, direct per-chapter file when pack metadata is absent.
   *  Fails closed (`null`) on partial, polluted, accessor-backed, or hostile pack metadata. */
  function paragraphTarget(layer, edition, bookPath, chapter, token) {
    if (layer === undefined) return '';
    if (realmAdmitsThenable()) return null;
    const root = bag(layer);
    if (root !== layer || !plainPrototype(root)) return null;
    const above = Object.getPrototypeOf(root);
    if (above !== null && PARAGRAPH_PACK_MEMBERS.some((name) => name in above)) return null;
    let hasAny = false;
    const packVals = Object.create(null);
    for (const name of PARAGRAPH_PACK_MEMBERS) {
      const spot = Object.getOwnPropertyDescriptor(root, name);
      if (spot !== undefined) {
        hasAny = true;
        if (!Object.hasOwn(spot, 'value')) return null;
        packVals[name] = spot.value;
      }
    }
    const direct = paragraphPath(layer, edition, bookPath, chapter, token);
    if (!hasAny) {
      if (!direct) return direct;
      return Object.freeze({ packed: false, path: direct, key: '' });
    }
    if (packVals.pack_mode !== PARAGRAPH_PACK_MODE ||
        packVals.pack_prefix !== PARAGRAPH_PACK_HOME ||
        packVals.pack_suffix !== PACK_SUFFIX) {
      return null;
    }
    if (!direct) return direct;
    const edKey = ident(edition);
    const book = ident(bookPath);
    const number = whole(chapter);
    const digits = whole(ownData(root, 'chapter_digits')) || 1;
    if (!edKey || !book || number === null) return null;
    return Object.freeze({
      packed: true,
      path: PARAGRAPH_PACK_HOME + edKey + PACK_SUFFIX,
      key: book + '/' + String(number).padStart(digits, '0')
    });
  }

  /** Extract one chapter's paragraph record from a loaded edition pack. */
  function paragraphEntry(pack, key) {
    if (pack === undefined) return undefined;
    if (realmAdmitsThenable()) return { unfetched: true };
    if (typeof key !== 'string' || !/^[a-z0-9]+(?:[.-][a-z0-9]+)*\/[0-9]+$/.test(key)) {
      return { unfetched: true };
    }
    const root = bag(pack);
    if (root !== pack || !plainPrototype(root)) return { unfetched: true };
    const above = Object.getPrototypeOf(root);
    if (above !== null && key in above) return { unfetched: true };
    const spot = Object.getOwnPropertyDescriptor(root, key);
    if (spot === undefined) return undefined;
    if (!Object.hasOwn(spot, 'value')) return { unfetched: true };
    return spot.value;
  }

  /** The chapter projection is complete even where no commentary is held.
   *  A missing projection never licenses a same-number Scripture request. */
  function scripturePath(index, token) {
    const root = bag(index);
    const prefix = ownData(root, 'scripture');
    const book = bookOf(ownData(root, 'canon'), token);
    return prefix === 'structure/catena/scripture/' && book && book.path
      ? prefix + book.path + '.json' : null;
  }

  /** Validate the verse filter against the canonical citation, never the
   * displayed edition's native verse labels. The caller shares its ordinary
   * Scripture-file cache, so this requires no extra corpus payload. */
  async function passageProblem(index, token, chapter, verses, file) {
    const focus = parseVerses(verses);
    if (focus && !focus.key) return null;
    const problem = (note) => ({ key: 'verses', value: verses, note });
    if (!focus) return problem('is not one verse or an ascending range within this chapter, such as 3 or 3-8');
    try {
      const path = scripturePath(index, token);
      const root = path ? bag(await file(path)) : {};
      const citation = bag(bag(root.chapters)[String(chapter)]);
      const loci = list(bag(citation.loci).vulgate);
      const locus = bag(loci[0]);
      const wholePsalm = token === 'Ps' && locus.first === null && locus.last === null;
      const bounds = wholePsalm ? bag(citation.canonical_bounds) : locus;
      const first = whole(bounds.first), last = whole(bounds.last);
      if (root.schema !== 'triptych-catena-scripture/v1' || root.token !== token ||
          citation.token !== token || citation.numbering !== 'vulgate' ||
          loci.length !== 1 || locus.chapter !== chapter || (locus.book && locus.book !== token) ||
          first === null || last === null || first < 1 || last < first) {
        return problem('cannot be checked because the canonical chapter bounds could not be read');
      }
      return focus.first < first || focus.last > last
        ? problem('is outside this Vulgate chapter’s recorded verses ' + first + '-' + last) : null;
    } catch (_) {
      return problem('cannot be checked because the canonical chapter bounds could not be loaded');
    }
  }

  function scriptureUnavailable(problem) {
    return { ok: false, problem: sound(problem) ||
      'The Scripture chapter correspondence could not be read; no chapter is substituted.' };
  }

  /** The canonical verses each printed verse of one part carries, from the
   * generator's record and nothing else. An unreadable record links nothing: a
   * printed number is never taken for a canonical one. */
  function printedLinks(citation, edition, token, chapter, book, number, verses) {
    const links = bag(citation.links);
    const own = Object.hasOwn(links, edition) ? links[edition] : links['*'];
    const out = Object.create(null);
    if (own === 'identity') {
      if (book === token && number === chapter) for (const key in verses) out[key] = [Number(key)];
      return out;
    }
    for (const entry of list(own)) {
      const run = bag(entry), carried = list(run.canonical);
      const first = whole(run.first), last = whole(run.last);
      const from = whole(carried[0]), to = whole(carried[1]);
      if ((bookToken(run.book) || token) !== book || whole(run.chapter) !== number ||
          first === null || last === null || from === null || to === null || to - from > 999) continue;
      for (const key in verses) {
        const step = Number(key) - first;
        if (step < 0 || Number(key) > last) continue;
        out[key] = last - first === to - from ? [from + step]
          : Array.from({ length: Math.max(0, to - from + 1) }, (_, offset) => from + offset);
      }
    }
    return out;
  }

  /** What one printed verse opens: its canonical address, and how many of the
   * mapped fragments stand on any verse it carries. */
  function verseLink(map, canonical) {
    const carried = list(canonical);
    if (!carried.length) return null;
    const first = carried[0], last = carried[carried.length - 1], ids = new Set();
    for (const verse of carried) {
      const hit = bag(bag(map).byVerse)[String(verse)];
      if (hit) for (const id of hit.fragmentIds) ids.add(id);
    }
    return { key: first === last ? String(first) : first + '-' + last, first, last, count: ids.size };
  }

  /** Read only the generator's edition-specific ranges. Numbering conversion
   *  remains in the source tools; these hooks use the shared chapter cache and
   *  citation picker in both the browser and the terminal reader. */
  async function readScripture(index, token, chapter, bible, io) {
    const path = scripturePath(index, token);
    if (!path) return scriptureUnavailable();
    try {
      const file = bag(await io.file(path));
      if (file.schema !== 'triptych-catena-scripture/v1' || file.token !== token) {
        return scriptureUnavailable();
      }
      const chapters = bag(file.chapters);
      const key = String(chapter);
      const citation = Object.hasOwn(chapters, key) ? bag(chapters[key]) : {};
      if (citation.token !== token || citation.numbering !== 'vulgate') {
        return scriptureUnavailable();
      }
      if (sound(citation.unresolved)) return scriptureUnavailable(citation.unresolved);
      const picked = io.pick(citation);
      if (sound(bag(picked).problem)) return scriptureUnavailable(picked.problem);
      const loci = list(bag(picked).loci);
      if (!loci.length) return scriptureUnavailable();
      const parts = [];
      for (const entry of loci) {
        const locus = bag(entry);
        const book = bookToken(locus.book);
        const number = whole(locus.chapter);
        const first = locus.first == null ? null : whole(locus.first);
        const last = locus.last == null ? null : whole(locus.last);
        if (!book || number === null ||
            (locus.first != null && first === null) ||
            (locus.last != null && last === null) ||
            (first !== null && last !== null && first > last)) {
          return scriptureUnavailable();
        }
        const [result, marks] = await Promise.all([
          io.chapter(book, number), io.paragraphs(book, number)
        ]);
        if (!result.ok) return scriptureUnavailable(result.problem);
        const verses = Object.create(null);
        const lines = chapterLines(result.verses);
        const named = bookOf(bag(index).canon, book);
        if (!lines.length) {
          const raw = bag(result.verses);
          return scriptureUnavailable((named ? named.name : book) + ' ' + number +
            (raw === result.verses && !Object.keys(raw).length
              ? ' carries no verses.' : ' arrived in a form this page cannot read.'));
        }
        // Sorted, unique native verse numbers must cover every integer of
        // the selected run, including its interior. Checking endpoints alone
        // accepted {1, 3} for 1-3 and silently lost the missing middle verse.
        const low = first === null ? lines[0].number : first;
        const high = last === null ? lines[lines.length - 1].number : last;
        const selected = lines.filter((line) => line.number >= low && line.number <= high);
        if (selected.length !== high - low + 1 || !selected.length ||
            selected[0].number !== low || selected[selected.length - 1].number !== high) {
          return scriptureUnavailable('The recorded Scripture extent is not present in this edition’s chapter fragment.');
        }
        for (const line of selected) verses[line.number] = line.text;
        // A number the edition omits breaks the run and not the chapter.
        const before = parts[parts.length - 1];
        const joined = before && before.book === book && before.chapter === number &&
          before.high < low ? before : null;
        const part = joined || { book, chapter: number, verses: Object.create(null), marks,
          name: named ? named.name : book, loci: [] };
        Object.assign(part.verses, verses);
        part.high = high;
        part.loci.push(locus);
        part.label = io.format(part.loci, { book: part.name });
        part.canonical = printedLinks(citation, bible.id, token, chapter, book, number, part.verses);
        if (!joined) parts.push(part);
      }
      const recast = sound(io.recast(citation, picked));
      let shown = 0, linked = 0;
      for (const part of parts) {
        shown += Object.keys(part.verses).length;
        linked += Object.keys(part.canonical).length;
      }
      return { ok: true, parts, note: recast ? 'Shown as ' + recast + '.' : '', linked: linked > 0,
        lastVerse: Math.max(0, ...parts.flatMap((part) => Object.values(part.canonical).flat())),
        // Whether a printed number may stand for the canonical one.
        direct: linked === shown && parts.length === 1 && parts[0].book === token &&
          parts[0].chapter === chapter && Object.keys(parts[0].canonical).every((key) =>
            parts[0].canonical[key].includes(Number(key))),
        linkNote: linked === shown ? '' : linked
          ? 'This edition divides some verses here differently; those verses are not linked to the commentary.'
          : 'This edition’s verses do not match the Vulgate’s one for one in this chapter, so they are not linked to the commentary.' };
    } catch (error) {
      return scriptureUnavailable('The Scripture chapter correspondence could not be loaded: ' +
        (sound(bag(error).message) || 'unreadable record') + '.');
    }
  }

  /** The paragraph statement travels with each native chapter/range. */
  function paragraphNote(read) {
    const lines = list(bag(read).lines);
    const printed = lines.filter((line) => line.kind === 'printed').length;
    const projected = lines.filter((line) => line.kind === 'projected').length;
    const parts = [];
    if (printed) parts.push(printed + (printed === 1 ? ' break is' : ' breaks are') +
      ' printed in this edition');
    if (projected) parts.push(projected + (projected === 1 ? ' is' : ' are') +
      ' projected from the witnesses that concur, and marked');
    return parts.length ? 'Paragraphs: ' + parts.join('; ') + '.'
      : bag(read).marksUnread
        ? 'The paragraph record for this chapter in this edition could not be read, so whether it divides the chapter is not established here.'
        : 'No paragraph division is held for this chapter in this edition, so it runs on. Another edition’s paragraphs are not borrowed for it.';
  }

  // The two claims a recorded paragraph break may make, and there is no third.
  const BREAK_KINDS = ['printed', 'projected'];

  /**
   * The verses of one chapter, in order, each with the mark that opens it.
   *
   * Three separate coercions used to live in this loop. The KEY was read with
   * `Number()`, which took `" 3 "`, `"3.0"` and `"1e3"` for verses the chapter
   * never numbered and sorted them among the ones it did. The VALUE was
   * concatenated raw, so a record printed `[object Object]` and a list printed
   * itself comma-joined, as Scripture. And the MARK was tested for truth
   * alone, so any value at all opened a paragraph while counting as neither
   * kind — leaving the page to print paragraphs and, beneath them, the note
   * saying no paragraph division is held for this chapter.
   */
  function chapterLines(verses, breaks) {
    const said = bag(verses);
    const marks = bag(breaks);
    const lines = [];
    for (const key in said) {
      if (!Object.hasOwn(said, key)) continue;
      // THE CANONICAL FORM, AND ONLY IT. `^[0-9]+$` admitted `"01"` and
      // `"001"` beside `"1"`, and `Number()` folded all three onto verse 1 —
      // so a chapter carrying two encodings of one verse rendered verse 1
      // twice, in two paragraphs, each claiming to be the verse the edition
      // numbers 1. There is one way this corpus writes a verse number and a
      // padded key is not it; a noncanonical encoding is a malformed key, not
      // a second verse and not a silent overwrite of the first.
      if (!/^[1-9][0-9]*$/.test(key)) continue;
      const number = whole(Number(key));
      const text = sound(said[key]);
      if (number === null || !text) continue;
      const kind = sound(marks[key]);
      lines.push({
        number: number,
        text: text,
        kind: BREAK_KINDS.includes(kind) ? kind : ''
      });
    }
    return lines.sort((a, b) => a.number - b.number);
  }

  /**
   * One chapter of Scripture, read: its lines, and what could not be read.
   *
   * V7, and the two false claims the V6 review found on this seam. Both come
   * from the same mistake — reading the ABSENCE OF A READABLE VALUE as a
   * recorded fact about the edition.
   *
   *   `versesUnread`  "Carries no verses" and "arrived in a form this page
   *                   cannot read" were told apart by counting the keys of
   *                   `bag(verses)`, which is `{}` for a list, a string and a
   *                   number alike — so a payload whose `verses` was a LIST was
   *                   reported as a chapter of Scripture with no verses in it.
   *                   `loadChapter` admits an array (`typeof [] === 'object'`)
   *                   and belongs to the shared shell, so the distinction is
   *                   drawn here.
   *
   *   `marksUnread`   A paragraph file that arrived unreadable produced no
   *                   marks, and no marks was printed as "No paragraph division
   *                   is held … so it runs on" — a claim about how the edition
   *                   sets its text. `null`, the 404 that means the chapter
   *                   genuinely runs on, is not unread and is the one case that
   *                   may speak.
   */
  /**
   * Does this `breaks` record state marks and state none this page can read?
   *
   * Asked of the RECORD, never of the lines it was applied to. Judging it by
   * whether any rendered line carried a mark made the answer depend on which
   * verses the chapter happened to have — so a perfectly good paragraph file
   * read as unreadable whenever the verses it marks were not among the ones
   * being rendered, which is 508 of 600 tracked files if you ask it wrongly.
   *
   * A record with a readable member beside an unreadable one is readable: the
   * sibling rule holds here as everywhere.
   */
  function markless(breaks) {
    let stated = 0;
    let read = 0;
    for (const key in breaks) {
      if (!Object.hasOwn(breaks, key)) continue;
      stated += 1;
      if (/^[1-9][0-9]*$/.test(key) && BREAK_KINDS.includes(sound(breaks[key]))) {
        read += 1;
      }
    }
    return stated > 0 && read === 0;
  }

  function chapterReading(verses, marks) {
    const said = bag(verses);
    const layer = bag(marks);
    const readable = said === verses;
    const lines = chapterLines(verses, layer.breaks);
    const breaks = bag(layer.breaks);
    return {
      lines: lines,
      // Not a record, or a record whose keys yielded no line it could read.
      // A record with no keys at all is the edition recording no verse here,
      // which is a fact about the edition and stays sayable.
      versesUnread: !readable ||
        (!lines.length && Object.keys(said).length > 0),
      // `undefined` is the 404 the route resolved for us, and the one answer
      // that means the chapter genuinely runs on. Everything else that
      // arrived is a document, and a document that is not a paragraph record
      // is one this page could not read.
      //
      // A record with NO `breaks` key is unreadable: all 5,547 tracked
      // paragraph files carry one and none is empty. So is one whose `breaks`
      // states marks and yields none — a kind outside the closed two, a
      // non-canonical key, a verse the chapter does not number. The record
      // DID state a division; the page could not read it, and saying the
      // edition holds none is the same manufactured negative `versesUnread`
      // exists to refuse one field away.
      marksUnread: !!layer.unfetched ||
        (marks !== undefined &&
          (layer !== marks || breaks !== layer.breaks || markless(breaks)))
    };
  }

  /* ------------------------------------------------------------------------
   * Why a work standing here is not held in the asked-for language
   *
   * THE FINDING IS THE FACT, and the page had been throwing it away. The
   * generator's closed vocabulary lives in `scripts/_catena.py`. Each
   * answer has a distinct evidentiary scope:
   *
   *   none-published         no translation exists, of any date — about the world
   *   in-copyright           one exists and may not be republished — about the law
   *   partial-public-domain  some public-domain text, not the whole — an offer
   *   no-verified-translation  the recorded search verified no counterpart for inclusion
   *   not-surveyed           nobody has looked — an admission, and NOT a negative
   *
   * The page used to read none of them. It classified a row by whether a
   * `partial` string happened to be attached, which put `not-surveyed` — the
   * one finding that explicitly declines to make a claim — into the sentence
   * "no English this project may publish". That is a holdings claim the
   * corpus never made, and it is manufactured out of an admission that nobody
   * looked. A finding this file does not recognise is treated the same way an
   * unknown finding must be: it is carried, and it claims nothing.
   * --------------------------------------------------------------------- */

  // What each generator finding lets the page say.
  const FINDINGS = {
    'none-published': 'closed',
    'in-copyright': 'closed',
    'partial-public-domain': 'untaken',
    'no-verified-translation': 'unverified',
    'not-surveyed': 'unsurveyed'
  };

  /**
   * One row per distinct work standing under this chapter that the record
   * says something about in this language, in the order the spine gives them.
   *
   * Every field is typed at the read, and a malformed neighbour costs its
   * siblings nothing: a valid typed finding survives a malformed `reason`
   * beside it, and a malformed member of the recorded list is passed over
   * rather than allowed to stand in for one.
   */
  /**
   * One recorded absence as this page may reason from it, or null.
   *
   * V7. `records()` asked whether a member was an object and `tongue()` asked
   * whether it named a language; between them `{language: 'en'}` was an
   * absence record, and a hollow object took a real work's selection slot and
   * spoke for it. An absence is a claim about somebody's property rights or
   * about what this project could find, so a member states a claim or it
   * states nothing.
   *
   * A member states the language it is about and one of the four closed
   * findings. The REASON is deliberately not required, though the generator
   * requires it of its own rows: V6 established that `in-copyright` is a fact
   * about the law and survives a malformed reason beside it, and V7 does not
   * reopen that. What a reason may no longer do is speak for a row whose
   * finding could not be read.
   */
  function absenceMember(entry, wanted) {
    const record = bag(entry);
    if (tongue(record.language) !== wanted) return null;
    const finding = sound(record.finding);
    if (!Object.hasOwn(FINDINGS, finding)) return null;
    return {
      finding: finding,
      reason: sound(record.reason),
      // `partial` IS PROSE OR IT IS NOTHING. The contract writes it as a
      // whitespace-collapsed string and omits it when empty, so an object, a
      // list, a number, a flag and a null are each a malformed value and not a
      // rights statement to be coerced into one. It is read here, beside the
      // finding it can only refine, and never on its own.
      partial: sound(record.partial)
    };
  }

  /**
   * Could the recorded absences be read at all?
   *
   * V7, third pass, and it closes an asymmetry this lane had left standing:
   * the `refusals` root was guarded because an unreadable one drops Rule 4's
   * boundary claim in silence, and the `absences` root was not — though it
   * carries the same kind of claim and fails the same way. An `absences` that
   * is a string, a list or a number made the whole translation-absence
   * disclosure vanish, with nothing said; and `renderAbsences`' own comment
   * says why that is not neutral — unsaid, the page reads as a load failure.
   *
   * One member being unreadable is not this: a work whose rows cannot be read
   * loses its own row and costs its siblings nothing, as everywhere else.
   */
  function absencesUnread(index) {
    const stated = bag(index).absences;
    return stated !== undefined && bag(stated) !== stated
      ? 'What is recorded about translations of the works standing here could ' +
        'not be read, so nothing is said about them.'
      : '';
  }

  /*
   * WHAT THE PAGE DRAWS OFF THIS, kept here for the page's ceiling: why the
   * works standing under a chapter miss the asked-for language. Unsaid, the
   * page reads as a load failure. Partly public domain is SOME, counted
   * apart; the findings themselves are the generator's, and the TYPED
   * finding decides what may be said — dropped, it read `not-surveyed` as a
   * holdings negative.
   */
  function absenceRows(index, file, language) {
    const wanted = tongue(language);
    const recorded = bag(bag(index).absences);
    // V13: the chapter's editions, as its one projection took them. `ident`
    // and `sound` were applied there, once, so a source record mutated after
    // the chapter was read cannot change which works this page says an
    // absence about.
    const editions = witnessed('provenance', chapterProjection(file)).editions;
    const named = [];
    const rows = [];
    if (!wanted) return rows;
    for (const source of editions) {
      // `hasOwn`: the work id is a property lookup into the recorded
      // absences, and a lookup answers for the prototype as readily as for
      // the record.
      const workId = source.work_id;
      if (!workId || named.includes(workId) || !Object.hasOwn(recorded, workId)) continue;
      // THE SOURCE IS VALIDATED BEFORE IT CLAIMS THE SLOT. V6 deduplicated on
      // `work_id` first and read the author and the work afterwards, so a
      // source stating neither took the row for that work and rendered it
      // blank — an absence note about a work the page could not name — while
      // the valid sibling standing behind it, carrying the same work id and
      // both its names, was skipped as a duplicate.
      const author = source.author;
      const work = source.work;
      if (!author && !work) continue;
      // TWO QUESTIONS, NOT ONE. `same` is the members that are about this
      // work in this language at all — the ground for the row existing. `said`
      // is the members that state a claim the page may repeat — the ground for
      // anything the row says. V6 asked only the first and then spoke from
      // whatever it had; a record naming the language and nothing else was
      // enough to put its prose on the page. A member that is not a record, or
      // names no language, is neither, so `{}`, a scalar and a null make no
      // row and take no slot.
      const same = [];
      const said = [];
      for (const one of records(recorded[workId])) {
        if (tongue(one.language) !== wanted) continue;
        same.push(one);
        const member = absenceMember(one, wanted);
        if (member) said.push(member);
      }
      if (!same.length) continue;
      named.push(workId);
      // A SET, NOT A SEQUENCE. The V5 review proved selection was
      // first-match: an unreadable same-language record standing before a
      // valid one erased the valid finding, and the same two records in the
      // other order kept it — so the page said two different things about one
      // work's rights depending on how the generator happened to list them.
      //
      // The recognized findings are gathered from every same-language record.
      // Exactly one distinct recognized finding is the record speaking; two
      // different ones are a record contradicting itself, and the page
      // declines rather than choosing the stronger — an absence must never be
      // resolved by picking the harsher of two claims.
      const stated = [];
      for (const one of said) if (!stated.includes(one.finding)) stated.push(one.finding);
      const finding = stated.length === 1 ? stated[0] : '';
      // Which record's PROSE stands for the row, chosen without reference to
      // position: among the records that carry the chosen finding, the one
      // that states the most, and where two state as much, the one that sorts
      // first. The same set yields the same row in any order.
      //
      // WHERE THERE IS NO ONE FINDING THERE ARE NO CARRIERS, AND SO NO PROSE.
      // V6 fell back to ranking every same-language record, so a page that had
      // just declined to state a finding went on to print one record's
      // `reason` beneath the declining — the rights prose of one side of a
      // contradiction, offered as the reason this work is not held in this
      // language, and chosen because it happened to be the longest. A
      // contradiction is the record failing to say one thing; the page says
      // nothing rather than picking a side, and it must not resolve one by
      // length, by order, or by taking the harsher of the two claims.
      const carriers = finding ? said.filter((one) => one.finding === finding) : [];
      const rank = (one) => one.reason + '\u0000' + one.partial;
      const found = carriers.slice().sort(function (a, b) {
        const x = rank(a);
        const y = rank(b);
        if (x.length !== y.length) return y.length - x.length;
        return x < y ? -1 : x > y ? 1 : 0;
      })[0] || { reason: '', partial: '' };
      rows.push({
        author: author,
        work: work,
        finding: finding,
        // The one value the page's sentences are built from. '' is not a
        // default: it is the page declining to speak for a record it cannot
        // read, and a row holding it enters no count.
        stands: finding ? FINDINGS[finding] : '',
        reason: found.reason,
        // `partial` REFINES A FINDING AND NEVER ESTABLISHES ONE. The V5
        // review proved a stray `partial` string on an unknown or
        // `not-surveyed` row was still printed as "Partly public domain" — a
        // rights claim about somebody's text, manufactured out of a field
        // beside a finding that supports no such thing. Only the finding that
        // says it in its own name licenses the words, and only from a record
        // that carries that finding and states its `partial` as the prose the
        // contract writes.
        partial: finding === 'partial-public-domain' ? found.partial : '',
        // The words themselves, derived beside the value that licenses them:
        // a partial not yet taken is an offer, not an excuse.
        offer: finding === 'partial-public-domain' && found.partial
          ? 'Partly public domain — ' + found.partial
          : ''
      });
    }
    return rows;
  }

  /** How many of those rows stand on one finding class. */
  function absenceCount(rows, stands) {
    // `records`, not `list`: this reads `.stands` off every member, and a
    // `null` among them threw — the omission this file's own `records()` doc
    // condemns, in the two functions that count what the rest of it built.
    return records(rows).filter((row) => row.stands === stands).length;
  }

  /**
   * The one line that summarises them — a clause per finding class, and no
   * clause for a class no row stands on.
   *
   * The sentence lives here, beside `voicePhrase` and `joinNames`, for the
   * same reason they do: it is prose DERIVED FROM A TYPED RECORD, and the
   * derivation and the words it licenses must not be able to drift apart.
   * Each clause says only what its own finding says. The first names the
   * works; the rest carry the number alone, because "4 works standing here
   * have … ; 1 has …" is how the sentence reads aloud.
   */
  function absenceSummary(rows, languageName) {
    const parts = [];
    const closed = absenceCount(rows, 'closed');
    if (closed) {
      parts.push(
        (closed === 1 ? 'One work standing here has' : closed + ' works standing here have') +
          ' no ' + languageName + ' this project may publish');
    }
    const rest = (many) =>
      (parts.length ? String(many)
        : many === 1 ? 'one work standing here' : many + ' works standing here') +
      (many === 1 ? ' has' : ' have');
    const untaken = absenceCount(rows, 'untaken');
    if (untaken) {
      parts.push(rest(untaken) +
        ' only a partly public domain ' + languageName + ', not yet taken');
    }
    const unverified = absenceCount(rows, 'unverified');
    if (unverified) parts.push(rest(unverified) + ' been surveyed for ' + languageName +
      ' without a translation verified for inclusion');
    const unsurveyed = absenceCount(rows, 'unsurveyed');
    if (unsurveyed) parts.push(rest(unsurveyed) + ' not been surveyed for ' + languageName);
    const unread = absenceCount(rows, '');
    if (unread) parts.push(rest(unread) + ' a finding this page cannot read');
    return parts.join('; ');
  }

  /* ------------------------------------------------------------------------
   * The collections the page counts, renders and refuses from
   *
   * V6, and the review's sharpest finding. `records()` asks whether a member
   * is an object; it never asked whether the object is a MEMBER OF THIS
   * COLLECTION. The difference showed three ways on one page.
   *
   * A lead record stating nothing rendered an empty `<li>` and was still
   * counted into "3 unreconciled lead entries on the acquisition record". A
   * blocked record stating nothing rendered an empty row, counted into the
   * tally as a work held, and turned the chain's sentence into "No RENDERABLE
   * commentary on this chapter is held" — a claim about what this project
   * possesses, drawn from a record that said nothing whatever. And an empty
   * refusal record manufactured "Boundary not established", which is a claim
   * about Scripture's own numbering, made by `{}`.
   *
   * So each collection states here, once, what one of its members IS: the
   * least a record must say for there to be anything to render or to count. A
   * member saying none of it is not a thin member; it is not a member, and it
   * enters no row, no count, no tally and no derived claim. Its valid siblings
   * are untouched, which is the whole point — refusing the malformed one must
   * cost the record nothing it really states.
   * --------------------------------------------------------------------- */

  /**
   * One edition of Scripture this page may offer, or null.
   *
   * An edition must be able to name itself before it can be an option, a route
   * value and a fetched directory. The LANGUAGE is separate: an edition whose
   * language nobody can read is still an edition, and still has a label — it
   * simply makes no language claim. `|| 'en'` is how such a record became an
   * English Bible, in the option a reader chooses from and in the `lang` a
   * screen reader picks a voice from; and unchecked, the same value reached
   * the option text as `Douay-Rheims ([object Object])`.
   */
  function bibleRecord(entry) {
    const record = bag(entry);
    const id = ident(record.id);
    const label = sound(record.label);
    if (!id || !label) return null;
    // PROJECTED, not copied. This was the last `said[key] = record[key]` in
    // the file, forty lines from the comment saying there must not be one
    // again — and it carried whatever the manifest held, including an
    // inherited `__proto__` payload whose `numbering` and `psalter` the
    // shared shell reads. Only the manifest fields this route reads cross.
    return {
      id: id,
      label: label,
      language: tongue(record.language),
      edition: sound(record.edition),
      numbering: sound(record.numbering),
      loci: sound(record.loci),
      psalter: sound(record.psalter),
      psalm_titles: sound(record.psalm_titles),
      rights: sound(record.rights)
    };
  }

  /** Every edition the manifest states, in the order it states them. */
  function bibles(value) {
    return bibleRoot(value).bibles;
  }

  /* ------------------------------------------------------------------------
   * The three roots an address is judged against, and whether each was read whole
   *
   * V7, and the V6 review's semantic-integrity blocker. Each collection is read
   * member by member and an unreadable member is left out, so its valid
   * siblings still serve the reader. That is right, and on its own it is how a
   * parse failure became a claim about the corpus:
   *
   *   an unreadable canon member   -> "book=Gen is not a book of this canon"
   *   an unreadable edition record -> "bible=douay-rheims is not a published edition"
   *   an unreadable voices list    -> "voice=translation:en is not a voice this corpus holds"
   *
   * Three negatives about what this project holds, drawn from values nobody
   * could read and handed to the reader as faults in the address they typed.
   * `whole` is the difference between the two sentences the page is allowed:
   * the corpus does not have this, and this page could not establish what the
   * corpus has. What WAS read is returned beside it, so nothing readable is
   * withheld to punish a malformed neighbour.
   * --------------------------------------------------------------------- */

  /** The editions the manifest states, and whether it stated them all. */
  function bibleRoot(value) {
    const out = [];
    let read = Array.isArray(value);
    for (const one of list(value)) {
      const record = bibleRecord(one);
      if (record) out.push(record);
      else read = false;
    }
    return { bibles: out, whole: read };
  }

  /** The canon this page can state, and whether it could state all of it. */
  function canonRoot(canon) {
    const books = [];
    let read = Array.isArray(canon);
    for (const entry of list(canon)) {
      const book = canonBook(entry);
      if (book) books.push(book);
      else read = false;
    }
    return { books: books, whole: read };
  }

  /**
   * The voice keys this corpus states holding something in, and whether the
   * list could be read whole.
   *
   * The members are held to the published route grammar `voiceKey` composes,
   * because a member outside it names no offer this page could ever match an
   * address against — and a list carrying one cannot be the ground for saying
   * an address names a voice the corpus does not hold.
   */
  function voiceRoot(index) {
    const stated = bag(index).voices;
    const keys = [];
    let read = Array.isArray(stated);
    for (const one of list(stated)) {
      const key = sound(one);
      const parsed = parseVoiceKey(key);
      if (key === ORIGINAL ||
          (parsed && parsed.voice === TRANSLATION && voiceLanguage(parsed.language))) {
        keys.push(key);
      } else {
        read = false;
      }
    }
    return { keys: keys, whole: read };
  }

  /**
   * One row of the acquisition list, or null.
   *
   * A lead entry asserts no distinct work, no possession and nothing
   * renderable — but it does assert that SOMETHING was believed to comment
   * here, and a record naming neither a work nor a man asserts not even that.
   */
  function leadRow(entry, verdict) {
    // Own data, by `ownMember`: an inherited author or an author getter is
    // not this record naming a work.
    const record = bag(entry);
    const who = sound(ownMember(record, 'author', verdict));
    const title = sound(ownMember(record, 'title', verdict));
    if (!who && !title) return null;
    // FROZEN LIKE EVERY OTHER ROW THE PAGE RENDERS. V14: the arrays were
    // sealed and their members were not, so a lead or a blocked entry a
    // consumer trusts as final could still be rewritten in place.
    return Object.freeze({ who: who, title: title, when: say(ownMember(record, 'date', verdict)) });
  }

  /** The acquisition list, its members alone, each taken by own descriptor. */
  function leadRows(value, verdict) {
    const rows = [];
    for (const one of records(ownMembers(value, verdict))) {
      const row = leadRow(one, verdict);
      if (row) rows.push(row);
    }
    return rows;
  }

  /**
   * One held-but-not-renderable row, or null.
   *
   * "Held, and not renderable yet" is a claim of possession. A record that can
   * name neither what is held nor why it cannot be shown supports no part of
   * it, and a page that counted such a record told the reader this project
   * holds a work it cannot name.
   */
  function blockedRow(entry, verdict) {
    const record = bag(entry);
    // Each field on its own merit: coupled, a missing author lost the title.
    // Each by own descriptor, as `leadRow` reads its own.
    const named = [sound(ownMember(record, 'author', verdict)),
      sound(ownMember(record, 'work', verdict))]
      .filter(Boolean).join(' — ');
    const why = sound(ownMember(record, 'reason', verdict));
    if (!named && !why) return null;
    return Object.freeze({ named: named, why: why });
  }

  /** The held-and-blocked rows, their members alone, by own descriptor. */
  function blockedRows(value, verdict) {
    const rows = [];
    for (const one of records(ownMembers(value, verdict))) {
      const row = blockedRow(one, verdict);
      if (row) rows.push(row);
    }
    return rows;
  }

  /**
   * The withdrawn translations of a chapter, each with the one in its place.
   *
   * A row that cannot name both, or gives no reason, replaces nothing: the page
   * then says of the link what it says of any passage that is not here.
   */
  function withdrawnRows(value, verdict) {
    const rows = [];
    for (const one of records(ownMembers(value, verdict))) {
      const row = Object.freeze({
        passage_id: ident(ownMember(one, 'passage_id', verdict)),
        replaced_by: ident(ownMember(one, 'replaced_by', verdict)),
        reason: sound(ownMember(one, 'reason', verdict))
      });
      if (row.passage_id && row.replaced_by && row.reason) rows.push(row);
    }
    return rows;
  }

  // The two claims a recorded refusal may make, closed at
  // `scripts/_projection.py` so that a third has to be argued for rather than
  // typed: `displaced` — the numbers agree and the text boundary does not;
  // `unrecorded` — known to diverge, correspondence not established.
  const REFUSAL_KINDS = ['displaced', 'unrecorded'];

  /**
   * The sentence one edition's recorded refusal of THIS chapter opens with, or ''.
   *
   * A refusal is Rule 4: where the projection refuses, the page refuses. It is
   * therefore a claim the RECORD makes, and "Boundary not established" is a
   * claim about Scripture's own numbering — the strongest thing this page says
   * about a text it did not write.
   *
   * V6 required the note alone, and the review proved that too little: a record
   * carrying nothing but a nonempty `note` established the claim without the
   * closed `kind` the source contract writes and without saying which locus it
   * refuses — so a note about anything, filed under any chapter, printed as
   * this chapter's refusal.
   *
   * V7 asks for the whole typed record: the kind the projection recorded, the
   * chapter it stands on MATCHED against the chapter being read, and the note,
   * which remains the whole of what this page may say about a boundary it will
   * not guess at. A list holding no such member refuses nothing, and the first
   * that is one states it, whatever stands around it.
   */
  function refusalNote(file, edition, chapter) {
    const key = ident(edition);
    // V13: off the chapter's one projection, which took every recorded
    // refusal when the chapter was read. The reader moves between editions
    // and chapters, so WHICH refusal is asked for is a question of the
    // moment; what the record said is not, and is no longer re-read here.
    const held = witnessed('refusal', chapterProjection(file)).refusals;
    const here = whole(chapter);
    if (!key || here === null || !Object.hasOwn(held, key)) return '';
    for (const one of held[key]) {
      if (!REFUSAL_KINDS.includes(one.kind)) continue;
      if (one.chapter !== here) continue;
      if (one.note) return one.note.charAt(0).toUpperCase() + one.note.slice(1) + '.';
    }
    return '';
  }

  /* ------------------------------------------------------------------------
   * Whose words these are — the axis the commentary control runs along
   *
   * NOT `la / grc / en`. A father may be held in his own Greek, in an ancient
   * Latin version of that Greek, and in a Victorian English of it, and those
   * are three different claims about one page of words. On a language axis the
   * middle one is invisible: it prints "Latin", indistinguishably from Ambrose
   * writing Latin himself, and a reader who asked for the original would be
   * handed a translation with nothing on the page to say so.
   *
   * So the generator derives `voice` per edition — `original` where the
   * edition is in a language the work was written in, `translation` otherwise —
   * from the work record and the edition record together, and refuses to emit a
   * fragment whose two independent signals for it disagree. This file only
   * counts what arrived.
   *
   * The key a selection carries is `original`, or `translation:` and the
   * language, because "English" and "Latin" are different offers and a reader
   * choosing between them is choosing between two translations.
   * --------------------------------------------------------------------- */

  // All the English there is: the author's own, and every translation into it.
  const ENGLISH = 'english';
  const ENGLISH_HUMAN = ENGLISH + ':human';
  const ORIGINAL = 'original';
  const TRANSLATION = 'translation';

  /** The selectable key for one edition's voice, or '' where it has none. */
  function voiceKey(source) {
    const voice = sound(source && source.voice);
    if (voice === ORIGINAL) return ORIGINAL;
    if (voice === TRANSLATION) {
      // THE KEY BECOMES A CONTROL VALUE AND A URL, so a language that is not
      // of the route's own grammar names no offer at all. Composed from a
      // record this produced `translation:[object Object]`, which the page
      // wrote into history and refused on the way back in — a link the page
      // issued against itself. Sound text alone was not enough to stop it:
      // `translation:not a language code` is sound text.
      const language = voiceLanguage(source && source.language);
      return language ? TRANSLATION + ':' + language : '';
    }
    return '';
  }

  /**
   * Every voice this chapter actually holds, counted rather than assumed.
   *
   * Read off `sources`, which the spine writes with exactly one entry per
   * edition standing under this chapter — so an offer appears here only when
   * something is behind it, and a chapter held in one voice offers one.
   * Originals first, then translations by language, so the control reads
   * outward from the author.
   */
  function chapterVoices(file) {
    return witnessed('voices', chapterProjection(file)).voices;
  }

  /**
   * Originals first, then translations by language, so the control reads
   * outward from the author. Named beside `normalizeChapter`, which is the
   * one place a chapter's voices are gathered.
   */
  function byVoice(a, b) {
    if (a.voice !== b.voice) return a.voice === ORIGINAL ? -1 : 1;
    return a.language < b.language ? -1 : a.language > b.language ? 1 : 0;
  }

  /**
   * What the chain says when this selection shows nothing.
   *
   * Prose derived from typed counts, so it is derived here beside them. A
   * held row that cannot be rendered is NOT absence: beside one, an absence
   * claim covers the renderable rows alone.
   *
   * V7 also stops the sentence naming an empty list. `chapterVoices` reads
   * `sources`, and a chapter whose `sources` nobody can read offers none — so
   * `joinNames([])` reached a reader as "held here, in ;". A clause with
   * nothing to say is not said.
   */
  function emptyChainNote(total, blocked, wanted, voices) {
    const many = whole(total) || 0;
    if (!many) {
      return blocked
        ? 'Nothing held on this chapter is renderable yet; what is held, and ' +
          'why it cannot be shown, stands below.'
        : 'No commentary on this chapter is held yet.';
    }
    const named = joinNames(list(voices).map(voicePhrase));
    return 'No ' + (blocked ? 'renderable ' : '') +
      'commentary on this chapter is held in ' +
      voicePhrase(parseVoiceKey(wanted)) + '. ' + many +
      (many === 1 ? ' fragment is' : ' fragments are') + ' held here' +
      (named ? ', in ' + named : '') + '; choose \u201cEverything held\u201d to see ' +
      (many === 1 ? 'it' : 'them') + '.';
  }

  /** A father held only in his own Latin must not vanish under English. */
  function otherVoicesNote(wanted, others) {
    const named = joinNames(list(others).map(voicePhrase));
    return named
      ? 'Showing ' + voicePhrase(parseVoiceKey(wanted)) +
        ' only. This chapter is also held in ' + named + '.'
      : '';
  }

  /**
   * The one typed truth beside the chapter: the tally, and the line spoken.
   *
   * V7 moves this here because `catena.js` had no bytes left, and it belongs
   * here for a better reason: the page's own comment claimed "the same clauses
   * in the same order, so the two cannot disagree" while writing them twice,
   * twenty lines apart. Written once, there is nothing to disagree.
   *
   * `bold` is the number the tally sets in bold and `tail` is the rest of the
   * same sentence, split so the page can mark one without composing the
   * other. `spoken` is every clause in order, for the live region.
   */
  function chapterSummary(state) {
    const said = bag(state);
    const total = whole(said.total) || 0;
    const shown = whole(said.shown) || 0;
    const blocked = whole(said.blocked) || 0;
    const leads = whole(said.leads) || 0;
    const voice = sound(said.voice);
    const blockedClause = blocked + (blocked === 1 ? ' work' : ' works') +
      ' held, not renderable yet';
    if (said.unfetched) {
      return {
        bold: '',
        tail: 'The commentary record did not load',
        spoken: 'commentary record unavailable'
      };
    }
    const head = total
      ? total + (total === 1 ? ' fragment held' : ' fragments held')
      : blocked ? blockedClause : 'Nothing held here';
    const extras = [];
    // "none in X" is provable only with no blocked row standing.
    if (total && voice && shown < total && (shown || !blocked)) {
      extras.push((shown ? shown + ' in ' : 'none in ') +
        voicePhrase(parseVoiceKey(voice)));
    }
    if (total && blocked) extras.push(blockedClause);
    if (leads) {
      extras.push(leads + (leads === 1 ? ' lead entry' : ' lead entries') +
        ' on the acquisition list');
    }
    const bold = String(total || blocked || 'Nothing');
    return {
      bold: bold,
      tail: head.slice(bold.length) + extras.map((one) => ' \u00b7 ' + one).join(''),
      spoken: [head].concat(extras).join(', ')
    };
  }

  /* ------------------------------------------------------------------------
   * The cited state, judged
   *
   * A value the page cannot honour is never traded for a default: the URL keeps
   * the reader's text and recovery is a link and the controls. WHY it cannot be
   * used is prose about this corpus, so the judgment lives here — the sentence
   * and the value that licenses it must not drift apart.
   *
   * Failing closed was never the defect; the sentence was. Each negative is
   * spoken only from a root read WHOLE, per `canonRoot` above; where one could
   * not be, the page says only that it could not match the value.
   * --------------------------------------------------------------------- */

  const UNMATCHED =
    'is not a value this page could match; the record it would be matched ' +
    'against could not be read whole';

  const ADDRESS_KEYS = ['book', 'chapter', 'bible', 'voice', 'verses', 'at', 'only', 'order', 'layout'];

  /**
   * Everything wrong with one cited address, in the order the page states it.
   *
   * `canon`, `editions` and `voices` are the roots as `canonRoot`,
   * `bibleRoot` and `voiceRoot` read them; `hash` is any `URLSearchParams`.
   */
  function addressProblems(hash, canon, editions, voices) {
    const bad = [];
    // The one argument this cannot type: a `URLSearchParams`. It is asked for
    // what it is rather than assumed to be it, because this is an exported
    // entry point and the page's own habit is not a contract a caller reads.
    if (!hash || ['get', 'getAll', 'keys'].some((name) => typeof hash[name] !== 'function')) {
      return bad;
    }
    const flag = (key, value, note) => bad.push({ key, value, note });
    const said = (whole, negative) => (whole ? negative : UNMATCHED);
    // A name the page does not know is said, not dropped: `Book=John` would
    // otherwise open the first book without a word.
    for (const key of new Set(hash.keys())) {
      if (!ADDRESS_KEYS.includes(key)) {
        flag(key, hash.getAll(key).join(', '), 'is not used here; an address may give ' +
          ADDRESS_KEYS.slice(0, -1).join(', ') + ' and ' + ADDRESS_KEYS[ADDRESS_KEYS.length - 1]);
      }
    }
    // Multiplicity: a recognized key cited twice is refused even when the
    // citations agree. (An undecodable percent-value stays literal, and fails.)
    for (const key of ADDRESS_KEYS) {
      const all = hash.getAll(key);
      if (all.length > 1) flag(key, all.join(', '), 'is cited more than once');
    }
    for (const [key, allowed, note] of [
      ['at', ident, 'is not the address of a passage'],
      ['only', ident, 'is not the address of an author'],
      ['order', (value) => value === 'verse' || value === 'work', 'is not an order; it may be “verse”'],
      ['layout', (value) => ['split', 'scripture', 'commentary'].includes(value),
        'is not a layout; it may be “scripture” or “commentary”']]) {
      const value = hash.get(key) || '';
      if (value && !allowed(value)) flag(key, value, note);
    }
    // `records`, not `list`: this reads `one.token` and `one.id` of every
    // member, and a `null` among them threw — the exact omission this file's
    // own `records()` doc condemns, in the one function that had been moved
    // out of the page and exported without it.
    const books = records(bag(canon).books);
    // EXACTLY, not trimmed. `sound()` here made `#book=%20Ex` resolve to
    // Exodus and pass the address grammar, while `seedControls` handed the
    // untrimmed `" Ex"` to a control that carries no such option, fell back to
    // the first book of the canon, and REPLACED the reader's address with
    // `book=Gen`. A reader who asked for Exodus 3 was shown Genesis 3 and told
    // by the URL that they had asked for it. `bible` was already compared
    // raw, so this also stops two keys of one grammar being judged two ways.
    const named = (token) => books.find((one) => one.token === token) || null;
    const token = hash.get('book') || '';
    const entry = token ? named(token) : null;
    if (token && !entry) flag('book', token, said(bag(canon).whole, 'is not a book of this canon'));
    const chapter = hash.get('chapter') || '';
    if (chapter) {
      const numeric = /^[0-9]+$/.test(chapter) ? Number(chapter) : NaN;
      // Ranged against the book the ADDRESS resolves to — never a
      // leftover control — so every arrival judges alike.
      const anchor = entry || named('Gen');
      if (!(anchor ? numeric >= 1 && numeric <= anchor.chapters : numeric >= 1)) {
        flag('chapter', chapter, anchor
          ? 'is not a chapter of ' + anchor.name + ', which has ' + anchor.chapters
          : 'is not a chapter number');
      }
    }
    const bible = hash.get('bible') || '';
    const verses = hash.get('verses') || '';
    if (!parseVerses(verses)) {
      flag('verses', verses, 'is not one verse or an ascending range within this chapter, such as 3 or 3-8');
    }
    if (bible && !records(bag(editions).bibles).some((one) => one.id === bible)) {
      flag('bible', bible, said(bag(editions).whole, 'is not a published edition'));
    }
    const voice = hash.get('voice') || '';
    if (voice) {
      // The WHOLE key, as a closed grammar: `original` alone, or
      // `translation:` plus one lowercase code — no second colon, no
      // whitespace, no suffix. `original:x` would self-contradict.
      // JUDGED ON THE KEY AS WRITTEN. `parseVoiceKey` and `voiceLanguage`
      // both trim, so `translation:%20en` passed the grammar tier and was
      // refused on the HOLDINGS tier — the reader told this corpus does not
      // hold a voice when the truth is that the value is not a voice key. The
      // same defect the book token's exact comparison closed, in the sibling
      // key, and the grammar is not restated here to fix it: the key is
      // required to be the canonical text it claims to be.
      const parsed = parseVoiceKey(voice);
      if (voice === ENGLISH || voice === ENGLISH_HUMAN) {
        // Any chapter may be asked for its English; one that has none says so.
      } else if (voice !== sound(voice) || /\s/.test(voice) ||
          (voice !== ORIGINAL &&
          !(parsed && parsed.voice === TRANSLATION && voiceLanguage(parsed.language)))) {
        flag('voice', voice, 'is not a voice — “original”, or “translation:” plus a language');
      // The keys the ROOT states, read as keys. `list(index.voices)` answered
      // `[]` for a voices value nobody could read, and every address was then
      // told this corpus holds no such voice.
      } else if (!list(bag(voices).keys).includes(voice)) {
        flag('voice', voice, said(bag(voices).whole, 'is not a voice this corpus holds'));
      }
    }
    return bad;
  }

  /**
   * A selection key read back as the voice it names.
   *
   * Composed by `voiceKey` and taken apart only here, so a page that has to
   * NAME a selection the chapter does not hold — which it must, rather than
   * silently widening — never parses the key a second way.
   */
  function parseVoiceKey(wanted) {
    // `sound`, not `String(wanted || '')`: the second turned a record into
    // `[object Object]` and then took it apart as though it were a key.
    const key = sound(wanted);
    if (!key) return null;
    if (key === ORIGINAL || key === ENGLISH) return { key: key, voice: key, language: '' };
    const cut = key.indexOf(':');
    if (cut < 0) return null;
    return {
      key: key,
      voice: key.slice(0, cut),
      language: key.slice(cut + 1)
    };
  }

  /**
   * Does this fragment answer that selection?
   *
   * An empty selection is every fragment. A fragment whose voice could not be
   * derived answers no selection at all rather than the nearest one: it is
   * refused by the generator's check before it reaches here, and if one ever
   * arrives it must not be served as though someone had established whose
   * words it carries.
   */
  function matchesVoice(fragment, wanted) {
    if (!wanted) return true;
    if (wanted === ENGLISH || wanted === ENGLISH_HUMAN) {
      const row = bag(fragment);
      return row.language === 'en' && (wanted === ENGLISH ||
        row.voice === ORIGINAL || row.translation_kind === 'human');
    }
    return voiceKey(fragment) === wanted;
  }

  return {
    commentaryHoldings: commentaryHoldings,
    englishVersions: englishVersions,
    pairedVersions: pairedVersions,
    versionLabels: versionLabels,
    englishVersionLabels: versionLabels,
    parseVerses: parseVerses,
    readVerseEntry: readVerseEntry,
    pageAnchor: pageAnchor,
    touchesPassage: touchesPassage,
    passageSelection: passageSelection,
    passageProblem: passageProblem,
    touchesChapter: touchesChapter,
    fragmentsOnChapter: fragmentsOnChapter,
    chapterFragments: chapterFragments,
    chapterTally: chapterTally,
    chapterUnfetched: chapterUnfetched,
    chapterProjection: chapterProjection,
    chapterBlocked: chapterBlocked,
    chapterLeads: chapterLeads,
    chapterReplacement: chapterReplacement,
    chapterPasses: chapterPasses,
    chapterWitness: chapterWitness,
    rowProjection: rowProjection,
    rowTransport: rowTransport,
    bodyAsked: bodyAsked,
    bodyApplied: bodyApplied,
    textCompleted: textCompleted,
    textFailed: textFailed,
    textAsked: textAsked,
    textTarget: textTarget,
    packMissing: packMissing,
    packSlice: packSlice,
    packedTextPayload: packedTextPayload,
    versionBasis: versionBasis,
    fragmentRow: fragmentRow,
    textPayload: textPayload,
    textBlocks: textBlocks,
    fragmentChapterSpan: fragmentChapterSpan,
    fragmentChapterSpans: fragmentChapterSpans,
    verseCommentaryMap: verseCommentaryMap,
    verseLink: verseLink,
    commentaryByVerse: commentaryByVerse,
    dedupeNotes: dedupeNotes,
    humanRefusal: humanRefusal,
    humanRecast: humanRecast,
    matchingSnippets: matchingSnippets,
    sourceRecord: sourceRecord,
    NO_TEXT: NO_TEXT,
    bodySaying: bodySaying,
    failureSaid: failureSaid,
    TEXT_SCHEMA: TEXT_SCHEMA,
    formatExtent: formatExtent,
    formatFragmentExtent: formatFragmentExtent,
    chapterVoices: chapterVoices,
    matchesVoice: matchesVoice,
    voiceKey: voiceKey,
    parseVoiceKey: parseVoiceKey,
    spineUnreadable: spineUnreadable,
    addressProblems: addressProblems,
    joinNames: joinNames,
    useLanguageNames: useLanguageNames,
    voicePhrase: voicePhrase,
    voiceLabel: voiceLabel,
    sayLanguage: sayLanguage,
    languageChip: languageChip,
    canonBook: canonBook,
    canonBooks: canonBooks,
    bookOf: bookOf,
    chapterPath: chapterPath,
    chapterTarget: chapterTarget,
    paragraphPath: paragraphPath,
    paragraphTarget: paragraphTarget,
    paragraphEntry: paragraphEntry,
    compositionDateMetadata: compositionDateMetadata,
    compositionDateLabel: compositionDateLabel,
    commentaryGroups: commentaryGroups,
    UNESTABLISHED_DATE: UNESTABLISHED_DATE,
    scripturePath: scripturePath,
    readScripture: readScripture,
    paragraphNote: paragraphNote,
    chapterLines: chapterLines,
    chapterReading: chapterReading,
    chapterSummary: chapterSummary,
    emptyChainNote: emptyChainNote,
    otherVoicesNote: otherVoicesNote,
    absenceRows: absenceRows,
    absenceCount: absenceCount,
    absenceSummary: absenceSummary,
    bibleRecord: bibleRecord,
    bibles: bibles,
    bibleRoot: bibleRoot,
    canonRoot: canonRoot,
    voiceRoot: voiceRoot,
    leadRow: leadRow,
    leadRows: leadRows,
    blockedRow: blockedRow,
    blockedRows: blockedRows,
    refusalNote: refusalNote,
    absenceMember: absenceMember,
    absencesUnread: absencesUnread,
    LANGUAGE_NAMES: LANGUAGE_NAMES,
    FINDINGS: FINDINGS,
    TESTAMENTS: TESTAMENTS,
    BREAK_KINDS: BREAK_KINDS,
    REFUSAL_KINDS: REFUSAL_KINDS,
    sound: sound,
    list: list,
    bag: bag,
    count: count,
    say: say,
    whole: whole,
    tongue: tongue,
    voiceLanguage: voiceLanguage,
    ident: ident,
    bookToken: bookToken,
    trail: trail,
    leaf: leaf,
    TEXT_HOME: TEXT_HOME,
    CHAPTER_PACK_HOME: CHAPTER_PACK_HOME,
    TEXT_PART_HOME: TEXT_PART_HOME,
    PARAGRAPH_PACK_HOME: PARAGRAPH_PACK_HOME,
    TEXT_REFUSED: TEXT_REFUSED,
    TEXT_UNESTABLISHED: TEXT_UNESTABLISHED,
    textTrail: textTrail,
    textLeaf: textLeaf,
    records: records,
    ORIGINAL: ORIGINAL,
    TRANSLATION: TRANSLATION
  };
}));
