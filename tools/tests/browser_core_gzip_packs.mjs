import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import vm from 'node:vm';
import { gzipSync } from 'node:zlib';

const source = await readFile(new URL('../../src/web/browser/shared/browser-core.js', import.meta.url), 'utf8');

function loadCore({ resources = {}, metaDataBase = '', search = '', noDecompress = false, onFetch } = {}) {
  const fetches = [];
  const context = vm.createContext({
    window: {
      location: { search, hash: '', pathname: '/sources/', href: 'https://mystago.gy/sources/' + search },
    },
    document: {
      currentScript: null,
      querySelector(sel) {
        if (sel === 'meta[name="triptych-data-base"]' && metaDataBase) {
          return { getAttribute: () => metaDataBase };
        }
        return null;
      },
    },
    URL,
    URLSearchParams,
    TextEncoder,
    TextDecoder,
    Uint8Array,
    ReadableStream,
    DecompressionStream: noDecompress ? undefined : DecompressionStream,
    fetch: async (url, options) => {
      fetches.push({ url: String(url), options });
      if (onFetch) await onFetch(String(url), options);
      const body = resources[String(url)];
      if (body === undefined) {
        return { ok: false, status: 404, text: async () => '', arrayBuffer: async () => new ArrayBuffer(0) };
      }
      const buf = Buffer.isBuffer(body) ? body : Buffer.from(body, 'utf8');
      return {
        ok: true,
        status: 200,
        text: async () => buf.toString('utf8'),
        arrayBuffer: async () => buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength),
      };
    },
  });
  context.window = context.window;
  vm.runInContext(source, context);
  return { T: context.window.Triptych, fetches };
}

test('an address held in data is a link only when it is https or within the site', () => {
  const { T } = loadCore();
  for (const url of ['https://example.org/a', 'HTTPS://example.org/', '../sources/#work=x', 'index.html#a:b', '?q=1', '#top', '/texts/']) {
    assert.equal(T.safeHref(url), url);
    assert.equal(T.pointTo({}, url).href, url);
  }
  for (const url of ['javascript:alert(1)', ' JavaScript:alert(1)', 'java\nscript:alert(1)', 'data:text/html,x', 'http://example.org/',
    'blob:https://example.org/1', '//example.org/', '/\\example.org', '\\\\example.org', 'https://', 'https:example', '', null, undefined]) {
    assert.equal(T.safeHref(url), null, String(url));
    assert.deepEqual(Object.keys(T.pointTo({}, url)), []);
  }
});

test('a reading cycle is named as people say it', () => {
  const { T } = loadCore();
  assert.deepEqual(['A', 'B', 'C', 'I', 'II'].map((key) => T.cycleLabel(key)), ['Year A', 'Year B', 'Year C', 'Year I', 'Year II']);
});

test('loadJSON decompresses .json.gz via DecompressionStream and handles plain UTF-8 fallback', async () => {
  const payload = { ok: true, greek: 'Καθολικὴ Ἐκκλησία' };
  const gz = gzipSync(Buffer.from(JSON.stringify(payload), 'utf8'));
  const { T } = loadCore({
    resources: {
      '../browse/pack.json.gz': gz,
      '../browse/uncompressed.json.gz': JSON.stringify(payload),
    },
  });
  assert.deepEqual(structuredClone(await T.loadJSON('pack.json.gz')), payload);
  assert.deepEqual(structuredClone(await T.loadJSON('uncompressed.json.gz')), payload);
});

test('loadJSON fails clearly when DecompressionStream is unavailable for gzip bytes', async () => {
  const gz = gzipSync(Buffer.from('{"a":1}', 'utf8'));
  const { T } = loadCore({
    resources: { '../browse/pack.json.gz': gz },
    noDecompress: true,
  });
  await assert.rejects(T.loadJSON('pack.json.gz'), /DecompressionStream/);
});

test('createPackLoader deduplicates concurrent requests and evicts LRU entries', async () => {
  const { T, fetches } = loadCore({
    resources: {
      '../browse/a.json.gz': gzipSync(Buffer.from('{"id":"a"}')),
      '../browse/b.json.gz': gzipSync(Buffer.from('{"id":"b"}')),
      '../browse/c.json.gz': gzipSync(Buffer.from('{"id":"c"}')),
    },
  });
  const loader = T.createPackLoader(2);
  const [a1, a2] = await Promise.all([loader.load('a.json.gz'), loader.load('a.json.gz')]);
  assert.deepEqual(structuredClone(a1), { id: 'a' });
  assert.deepEqual(structuredClone(a2), { id: 'a' });
  assert.equal(fetches.length, 1);
  await loader.load('b.json.gz');
  await loader.load('a.json.gz'); // refreshes a, so b is LRU
  await loader.load('c.json.gz'); // evicts b
  assert.equal(fetches.length, 3);
  await loader.load('a.json.gz'); // still cached
  assert.equal(fetches.length, 3);
  await loader.load('b.json.gz'); // re-fetched
  assert.equal(fetches.length, 4);
});

test('pack requests share queued and active work even beyond the LRU capacity', async () => {
  let release;
  const gate = new Promise(resolve => { release = resolve; });
  const names = Array.from({ length: 40 }, (_, n) => n + '.json.gz');
  const resources = Object.fromEntries(names.map(id => ['../browse/' + id, JSON.stringify({ id })]));
  const { T, fetches } = loadCore({ resources, onFetch: () => gate });
  const loader = T.createPackLoader(2, 3);
  const first = names.map(loader.load);
  for (const [n, name] of names.entries()) assert.equal(loader.load(name), first[n]);
  assert.equal(fetches.length, 3);
  release();
  assert.deepEqual((await Promise.all(first)).map(pack => pack.id), names);
  assert.deepEqual(fetches.map(({ url }) => url), Object.keys(resources));
});

test('pack failure releases a slot and a retry makes a fresh request', async () => {
  const resources = { '../browse/next.json': '{}' };
  const { T, fetches } = loadCore({ resources });
  const loader = T.createPackLoader(2, 1);
  const first = loader.load('missing.json');
  const next = loader.load('next.json');
  await assert.rejects(first, T.NotFound);
  await next;
  resources['../browse/missing.json'] = '{"ok":true}';
  assert.equal((await loader.load('missing.json')).ok, true);
  assert.equal(fetches.length, 3);
});

test('clear detaches pending packs so a late completion cannot replace fresh data', async () => {
  let release;
  const gate = new Promise(resolve => { release = resolve; });
  const resources = { '../browse/a.json': '{"id":"fresh"}' };
  let count = 0;
  const { T } = loadCore({ resources, onFetch: () => ++count === 1 ? gate : undefined });
  const loader = T.createPackLoader(1, 2);
  const old = loader.load('a.json');
  loader.clear();
  const fresh = loader.load('a.json');
  assert.equal((await fresh).id, 'fresh');
  resources['../browse/a.json'] = '{"id":"old"}';
  release();
  assert.equal((await old).id, 'old');
  assert.equal(loader.load('a.json'), fresh);
});

test('meta triptych-data-base configures cross-origin dataBaseUrl with credentials omit', async () => {
  const { T, fetches } = loadCore({
    metaDataBase: 'https://data.mystago.gy/browse/',
    resources: { 'https://data.mystago.gy/browse/index.json': '{"v":1}' },
  });
  assert.equal(T.dataRoot, 'https://data.mystago.gy/browse');
  assert.deepEqual(structuredClone(await T.loadJSON('index.json')), { v: 1 });
  assert.equal(fetches[0].options.credentials, 'omit');
});

test('loadChapter reads gzipped book packs when bibles.json declares book-gzip mode', async () => {
  const pack = gzipSync(Buffer.from(JSON.stringify({
    schema: 'triptych-bible-book-pack/v1',
    chapters: {
      '1': { book: 'Gen', chapter: 1, verses: { '1': 'In the beginning' } },
      '2': { book: 'Gen', chapter: 2, verses: { '1': 'So the heavens' } },
    },
  }), 'utf8'));
  const { T, fetches } = loadCore({
    resources: {
      '../browse/bibles.json': JSON.stringify({
        chapter_pack_mode: 'book-gzip',
        bibles: [{ id: 'douay-rheims', numbering: 'vulgate' }],
      }),
      '../browse/douay-rheims/books/Gen.json.gz': pack,
    },
  });
  const ch1 = await T.loadChapter('douay-rheims', 'Gen', 1);
  const ch2 = await T.loadChapter('douay-rheims', 'Gen', 2);
  const ch9 = await T.loadChapter('douay-rheims', 'Gen', 9);
  assert.deepEqual(structuredClone(ch1), { ok: true, verses: { '1': 'In the beginning' } });
  assert.deepEqual(structuredClone(ch2), { ok: true, verses: { '1': 'So the heavens' } });
  assert.equal(ch9.ok, false);
  assert.match(ch9.problem, /Gen 9/);
  // One fetch for bibles.json and only ONE fetch for Gen.json.gz across three chapter reads.
  assert.deepEqual(fetches.map((item) => item.url), [
    '../browse/bibles.json',
    '../browse/douay-rheims/books/Gen.json.gz',
  ]);
});

test('loadChapter reads only the group of chapters a passage needs', async () => {
  const pack = (chapters) => gzipSync(Buffer.from(JSON.stringify({
    schema: 'triptych-bible-book-pack/v1',
    chapters: Object.fromEntries(chapters.map((n) => [n, { verses: { '1': 'Psalm ' + n } }])),
  }), 'utf8'));
  const { T, fetches } = loadCore({
    resources: {
      '../browse/bibles.json': JSON.stringify({
        chapter_pack_mode: 'chapter-group-gzip', chapter_pack_size: 10,
        bibles: [{ id: 'douay-rheims', numbering: 'vulgate' }],
      }),
      '../browse/douay-rheims/books/Ps/1.json.gz': pack([1, 10]),
      '../browse/douay-rheims/books/Ps/11.json.gz': pack([11, 20]),
    },
  });
  for (const chapter of [1, 10, 11, 20]) {
    assert.deepEqual(structuredClone(await T.loadChapter('douay-rheims', 'Ps', chapter)),
      { ok: true, verses: { '1': 'Psalm ' + chapter } });
  }
  const absent = await T.loadChapter('douay-rheims', 'Ps', 21);
  assert.equal(absent.ok, false);
  assert.match(absent.problem, /Ps 21 \(douay-rheims\/books\/Ps\/21\.json\.gz\)/);
  assert.deepEqual(fetches.map((item) => item.url), [
    '../browse/bibles.json',
    '../browse/douay-rheims/books/Ps/1.json.gz',
    '../browse/douay-rheims/books/Ps/11.json.gz',
    '../browse/douay-rheims/books/Ps/21.json.gz',
  ]);
});

test('loadChapter falls back to per-chapter JSON when chapter_pack_mode is absent', async () => {
  const { T, fetches } = loadCore({
    resources: {
      '../browse/bibles.json': JSON.stringify({
        bibles: [{ id: 'douay-rheims', numbering: 'vulgate' }],
      }),
      '../browse/douay-rheims/chapters/Gen/1.json': JSON.stringify({
        book: 'Gen', chapter: 1, verses: { '1': 'Legacy chapter' },
      }),
    },
  });
  const manifest = await T.loadBibles();
  assert.equal(manifest.ok, true);
  const ch1 = await T.loadChapter('douay-rheims', 'Gen', 1);
  assert.deepEqual(structuredClone(ch1), { ok: true, verses: { '1': 'Legacy chapter' } });
  assert.deepEqual(fetches.map((item) => item.url), [
    '../browse/bibles.json',
    '../browse/douay-rheims/chapters/Gen/1.json',
  ]);
});
