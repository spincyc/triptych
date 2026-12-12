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
      if (onFetch) onFetch(String(url), options);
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

test('meta triptych-data-base configures cross-origin dataBaseUrl with credentials omit', async () => {
  const { T, fetches } = loadCore({
    metaDataBase: 'https://data.mystago.gy/browse/',
    resources: { 'https://data.mystago.gy/browse/index.json': '{"v":1}' },
  });
  assert.equal(T.dataRoot, 'https://data.mystago.gy/browse');
  assert.deepEqual(structuredClone(await T.loadJSON('index.json')), { v: 1 });
  assert.equal(fetches[0].options.credentials, 'omit');
});
