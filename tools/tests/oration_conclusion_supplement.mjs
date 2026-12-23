import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
const root = path.resolve(process.argv[2]);
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const conclusions = createRequire(import.meta.url)(root + '/src/web/browser/liturgy/oration-conclusions.js');
for (const {api, context, expected} of input.cases) {
  assert.deepEqual(JSON.parse(JSON.stringify(conclusions[api](context))), expected);
}
process.stdout.write(JSON.stringify({cases: input.cases.length}));
