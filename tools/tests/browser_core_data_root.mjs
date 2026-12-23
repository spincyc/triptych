import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import vm from 'node:vm';

const source = await readFile(new URL('../../src/web/browser/shared/browser-core.js', import.meta.url), 'utf8');

function load({ href, meta = '', respond, banner = null }) {
  const page = new URL(href);
  const fetched = [];
  const context = vm.createContext({
    window: { location: { search: page.search, hash: page.hash, pathname: page.pathname, href, protocol: page.protocol } },
    document: {
      currentScript: null, getElementById: id => id === 'banner' ? banner : null,
      querySelector: selector => meta && selector.includes('triptych-data-base') ? { getAttribute: () => meta } : null,
    },
    URL, URLSearchParams, TextEncoder, TextDecoder, Uint8Array, setTimeout,
    fetch: async url => { fetched.push(String(url)); return respond(String(url), fetched.length); },
  });
  vm.runInContext(source, context);
  return { T: context.window.Triptych, fetched };
}
const page = data => 'https://mystago.gy/liturgy/day.html' + (data === undefined ? '' : '?data=' + encodeURIComponent(data));
const ok = body => ({ ok: true, status: 200, text: async () => JSON.stringify(body) });

test('a link cannot print another origin’s corpus under this site’s name', () => {
  for (const data of [
    'https://evil.example/browse', 'http://mystago.gy/browse', '//evil.example/browse', '/\\evil.example/browse',
    '\\\\evil.example/browse', ' https://evil.example', 'https://mystago.gy.evil.example', 'https://mystago.gy@evil.example/x',
    'https:evil.example/../..//evil.example', 'data:application/json,{}#', 'blob:https://mystago.gy/1', 'javascript:0', 'https://mystago.gy:8443/browse',
  ]) {
    const { T } = load({ href: page(data) });
    const reached = new URL(T.dataRoot + '/bibles.json', page());
    assert.equal(reached.origin, 'https://mystago.gy', data);
  }
  assert.equal(load({ href: page('https://evil.example/browse') }).T.dataRoot, '../browse');
});

test('a link still chooses another root on this site, and a deployment its own origin', () => {
  assert.equal(load({ href: page() }).T.dataRoot, '../browse');
  assert.equal(load({ href: page('fixture') }).T.dataRoot, '../fixture');
  assert.equal(load({ href: page('/src/web/data/') }).T.dataRoot, '/src/web/data');
  assert.equal(load({ href: page('https://mystago.gy/browse') }).T.dataRoot, 'https://mystago.gy/browse');
  const meta = 'https://data.mystago.gy/browse';
  assert.equal(load({ href: page(), meta }).T.dataRoot, meta);
  assert.equal(load({ href: page('https://evil.example'), meta }).T.dataRoot, meta);
});

test('one dropped connection is retried without troubling the reader', async () => {
  const { T, fetched } = load({ href: page(), respond: (_url, count) => {
    if (count === 1) throw new TypeError('Failed to fetch');
    return ok({ bibles: [] });
  } });
  assert.deepEqual(structuredClone(await T.loadJSON('bibles.json')), { bibles: [] });
  assert.equal(fetched.length, 2);
});

test('a failed first load does not disable the page once the network returns', async () => {
  let online = false;
  const { T } = load({ href: page(), respond: () => {
    if (!online) throw new TypeError('Failed to fetch');
    return ok({ arrived: true });
  } });
  await assert.rejects(T.loadJSON('bibles.json'), /could not be reached/);
  assert.equal(T.isInline(), false);
  online = true;
  assert.deepEqual(structuredClone(await T.loadJSON('structure/rubrics/roman-1962.json')), { arrived: true });
});

test('a page opened from disk keeps its built-in fallback', async () => {
  const { T } = load({ href: 'file:///srv/liturgy/day.html', respond: () => { throw new TypeError('Failed to fetch'); } });
  await T.loadJSON('bibles.json').catch(() => {});
  assert.equal(T.isInline(), true);
});

test('a page that can announce its fallback says so when nothing can be reached', async () => {
  const banner = { textContent: '', hidden: true };
  const { T, fetched } = load({ href: page(), banner, respond: () => { throw new TypeError('Failed to fetch'); } });
  T.setInlineNotice('This page has nothing to show.');
  await T.loadJSON('structure/act-history/index.json').catch(() => {});
  assert.equal(fetched.length, 2);
  assert.equal(T.isInline(), true);
  assert.deepEqual(banner, { textContent: 'This page has nothing to show.', hidden: false });
});
