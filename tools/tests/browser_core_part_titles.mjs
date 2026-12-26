import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import vm from 'node:vm';

const source = await readFile(new URL('../../src/web/browser/shared/browser-core.js', import.meta.url), 'utf8');

class Element {
  constructor(tag, text = '') {
    Object.assign(this, { tag, className: '', lang: '', children: [], attributes: {}, dataset: {}, text });
  }
  set textContent(value) { this.children = []; this.text = String(value); }
  get textContent() { return this.text + this.children.map(child => child.textContent).join(''); }
  appendChild(child) { this.children.push(child); return child; }
  append(...children) { children.forEach(child => this.children.push(typeof child === 'string' ? new Element('#text', child) : child)); }
  get firstChild() { return this.children[0] || null; }
  classList = { add() {}, remove() {}, toggle() {}, contains: () => false };
  querySelector() { return null; }
  querySelectorAll() { return []; }
  setAttribute(name, value) { this.attributes[name] = value; }
}

const context = vm.createContext({
  window: { location: { search: '', hash: '', pathname: '/liturgy/day.html', href: 'https://mystago.gy/liturgy/day.html', protocol: 'https:' } },
  document: {
    currentScript: null, getElementById: () => null, querySelector: () => null,
    createElement: tag => new Element(tag), createTextNode: text => new Element('#text', text),
    createDocumentFragment: () => new Element('#fragment'),
  },
  URL, URLSearchParams, TextEncoder, TextDecoder, Uint8Array, setTimeout, fetch: async () => { throw new Error('offline'); },
});
vm.runInContext(source, context);
const T = context.window.Triptych;
const font = { la: 'Benedictio Fontis', en: 'The Blessing of the Font' };

function render(proper, state) {
  T.useTitles({ masses: [] }, state);
  return T.renderProper({ name: 'Prayer at the Font', text: 'Oremus.', ...proper }, null, null,
    { orations: state.languages.orations, heading: 'h2' }).children;
}

test('the heading of a part stands above the first Proper of that part', () => {
  const [part, name] = render({ part_title: font }, { languages: { orations: 'en' }, textDisplay: 'selected' });
  assert.equal(part.className, 'rite-part');
  assert.deepEqual(part.attributes, { role: 'heading', 'aria-level': '2' });
  assert.equal(part.textContent, font.en);
  assert.equal(part.children[0].lang, 'en');
  assert.equal(name.className, 'proper-name');
});

test('a page that sets Latin beside the English gives the heading in both, Latin first', () => {
  const [part] = render({ part_title: font }, { languages: { orations: 'en' }, textDisplay: 'latin-and-selected' });
  assert.equal(part.textContent, font.la + ' ' + font.en);
  assert.deepEqual(part.children.map(child => child.lang), ['la', '', 'en']);
});

test('a Proper that begins no part has no heading of one', () => {
  const [first] = render({}, { languages: { orations: 'la' }, textDisplay: 'selected' });
  assert.equal(first.className, 'proper-name');
});
