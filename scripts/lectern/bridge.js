'use strict';
/*
 * The browser's own scripts, served to the terminal reader over stdin/stdout.
 *
 * The pages are assemblers: `browser-core.js` fetches, a page's model derives.
 * This process is one realm set up the way a page is — `window`, `location`,
 * and a `fetch` that answers from the checkout exactly as `tools/public-alpha`
 * lays the site's data root out — so each model runs unchanged, and nothing
 * here derives anything a model or the generator already decides.
 *
 * Requests, one per line: {"id", "adapter", "fn", "args"}. An adapter is a file
 * under adapters/ beside this one, which calls the page's model in the page's
 * order. Replies, one per line: {"id", "ok": true, "value"} or {"id", "ok":
 * false, "error"}.
 */
const fs = require('fs');
const path = require('path');
const readline = require('readline');
const vm = require('vm');
const zlib = require('zlib');

const ROOT = path.resolve(__dirname, '..', '..');
// The Python owner supplies immutable, index-verified records on demand.
// The explicit snapshot mode remains useful to independent product audits.
if (!process.argv[2]) throw new Error('a verified browser-product snapshot is required');
const INDEXED = process.argv[2] === '--indexed';
const DATA = INDEXED ? null : path.resolve(process.argv[2]);
const DATA_FD = INDEXED ? Number(process.argv[3]) : null;
if (INDEXED && (!Number.isSafeInteger(DATA_FD) || DATA_FD < 3)) {
  throw new Error('an owned indexed-reader response pipe is required');
}
const BIBLES = path.join(ROOT, 'src', 'sources', 'bibles');
const BROWSER = path.join(ROOT, 'src', 'web', 'browser');

function inside(base, file) {
  const relative = path.relative(base, file);
  return relative && !relative.startsWith('..') && !path.isAbsolute(relative);
}

let offered = null;
const headerBuf = Buffer.allocUnsafe(5);
function readExact(fd, target) {
  let offset = 0;
  while (offset < target.length) {
    const count = fs.readSync(fd, target, offset, target.length - offset, null);
    if (!count) throw new Error('the indexed-reader owner closed its response pipe');
    offset += count;
  }
}
function indexedText(relative) {
  process.stdout.write(JSON.stringify({reader_data: true, path: relative}) + '\n');
  readExact(DATA_FD, headerBuf);
  const status = headerBuf[0];
  const length = headerBuf.readUInt32BE(1);
  if (status === 0) return null;
  const payload = length ? Buffer.allocUnsafe(length) : Buffer.alloc(0);
  if (length) readExact(DATA_FD, payload);
  if (status === 2) throw new Error(payload.toString('utf8') || 'indexed data was refused');
  if (status !== 1) throw new Error(`unexpected indexed-reader response status: ${status}`);
  return payload.toString('utf8');
}
/* Only an edition the published manifest offers is served, as the deploy
 * copies only those (guidance/web-data.md, "Assembling the site"). */
function offeredEditions() {
  if (offered) return offered;
  const manifest = JSON.parse(fs.readFileSync(path.join(DATA, 'bibles.json'), 'utf8'));
  if (!Array.isArray(manifest.bibles)) throw new Error('published Bible manifest is invalid');
  offered = new Set(manifest.bibles.map((one) => one && one.id).filter(Boolean));
  return offered;
}

function onDisk(relative) {
  if (relative === 'bibles.json' || relative.startsWith('structure/')) {
    const file = path.resolve(DATA, relative);
    if (!inside(DATA, file)) return null;
    // A logical `.json` name also finds the packed file the site serves.
    return !fs.existsSync(file) && fs.existsSync(file + '.gz') ? file + '.gz' : file;
  }
  const match = /^([a-z0-9][a-z0-9-]*)\/chapters\/(.+)$/.exec(relative);
  if (match && offeredEditions().has(match[1])) {
    const base = path.join(BIBLES, match[1], 'chapters');
    const file = path.resolve(base, match[2]);
    return inside(base, file) ? file : null;
  }
  return null;
}

function readUtf8OrGz(file) {
  const raw = fs.readFileSync(file);
  if (raw.length >= 2 && raw[0] === 0x1f && raw[1] === 0x8b) {
    return zlib.gunzipSync(raw).toString('utf8');
  }
  return raw.toString('utf8');
}

function siteFetch(url, options) {
  const relative = String(url).replace(/^\.\.\/browse\//, '').split('#')[0].split('?')[0];
  const reply = (status, body) => ({
    status: status,
    ok: status >= 200 && status < 300,
    text: () => Promise.resolve(Buffer.isBuffer(body) ? (body.length >= 2 && body[0] === 0x1f && body[1] === 0x8b ? zlib.gunzipSync(body).toString('utf8') : body.toString('utf8')) : body),
    arrayBuffer: () => {
      const buf = Buffer.isBuffer(body) ? body : Buffer.from(body || '', 'utf8');
      return Promise.resolve(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength));
    },
    json: () => Promise.resolve(JSON.parse(Buffer.isBuffer(body) ? (body.length >= 2 && body[0] === 0x1f && body[1] === 0x8b ? zlib.gunzipSync(body).toString('utf8') : body.toString('utf8')) : body)),
  });
  if (INDEXED) {
    try {
      const text = indexedText(relative);
      return Promise.resolve(reply(text === null ? 404 : 200,
        options && options.method === 'HEAD' ? '' : text || ''));
    } catch (error) { return Promise.reject(error); }
  }
  const file = onDisk(relative);
  if (!file) return Promise.resolve(reply(404, ''));
  try {
    const head = options && options.method === 'HEAD';
    return Promise.resolve(reply(200, head ? '' : fs.readFileSync(file)));
  } catch (error) {
    if (error.code === 'ENOENT' || error.code === 'ENOTDIR') return Promise.resolve(reply(404, ''));
    return Promise.reject(error);
  }
}

/* The realm. `runInThisContext` leaves no `module` in scope, so each UMD
 * script takes its browser branch and sets its global, exactly as on a page;
 * a script run in a separate vm context would parse JSON whose prototypes the
 * models refuse. */
const dom = require('./dom.js');
globalThis.window = globalThis;
globalThis.self = globalThis;
globalThis.document = dom.document;
globalThis.location = { search: '', hash: '', pathname: '/' };
globalThis.history = { replaceState() {}, pushState() {} };
globalThis.addEventListener = () => {};
globalThis.fetch = siteFetch;

const loaded = new Set();
function script(relative) {
  if (loaded.has(relative)) return;
  const file = path.resolve(BROWSER, relative);
  if (!inside(BROWSER, file)) throw new Error(`outside src/web/browser: ${relative}`);
  vm.runInThisContext(fs.readFileSync(file, 'utf8'), { filename: file });
  loaded.add(relative);
}

function read(relative) {
  if (INDEXED) {
    const text = indexedText(relative);
    return text === null ? undefined : JSON.parse(text);
  }
  const file = onDisk(relative);
  if (!file || !fs.existsSync(file)) return undefined;
  return JSON.parse(readUtf8OrGz(file));
}

const realm = { ROOT, script, read, dom };
const adapters = new Map();
function adapter(name) {
  if (!/^[a-z][a-z-]*$/.test(name)) throw new Error(`no adapter named ${name}`);
  if (!adapters.has(name)) adapters.set(name, require(path.join(__dirname, 'adapters', name + '.js'))(realm));
  return adapters.get(name);
}

async function answer(request) {
  const api = adapter(request.adapter);
  // Only what the adapter itself exports: never an inherited name such as
  // `constructor`, which every object answers to.
  const fn = Object.prototype.hasOwnProperty.call(api, request.fn) ? api[request.fn] : undefined;
  if (typeof fn !== 'function') throw new Error(`the ${request.adapter} adapter has no ${request.fn}`);
  return fn.apply(api, request.args || []);
}

/* Requests are answered strictly in order, one at a time. */
let queue = Promise.resolve();
const lines = readline.createInterface({ input: process.stdin, terminal: false });
lines.on('line', (line) => {
  if (!line.trim()) return;
  queue = queue.then(async () => {
    let request;
    try {
      request = JSON.parse(line);
      const value = await answer(request);
      process.stdout.write(JSON.stringify({ id: request.id, ok: true, value: value === undefined ? null : value }) + '\n');
    } catch (error) {
      process.stdout.write(JSON.stringify({
        id: request && request.id, ok: false, error: String((error && error.message) || error),
      }) + '\n');
    }
  });
});
