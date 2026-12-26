import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
// The browser's projection against the hash-checked one, case by case. Drift that
// only a hash can see is refused before publication (test_oration_conclusions.py).
const root = path.resolve(process.argv[2]);
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const C = createRequire(import.meta.url)(root + '/src/web/browser/liturgy/oration-conclusions.js');
const plain = value => JSON.parse(JSON.stringify(value));
input.cases.forEach((context, index) => assert.deepEqual(plain(C.executeGroup(context)), input.expected[index]));
(input.displays || []).forEach(({context, readings}) => {
  const members = plain(C.executeDisplayGroup(context)).members;
  assert.ok(members.some(member => member.display_correction));
  for (const member of members.filter(one => one.display_correction)) {
    assert.equal(member.display_correction.state, 'applied');
    assert.equal(member.display_text, readings[member.role]);
  }
});
let refusals = 0;
for (const context of input.cases.slice(0, input.controls)) {
  for (const change of [
    c => { c.calendar = 'postconciliar'; },
    c => { c.rule = 'unsourced'; },
    c => { c.massCategory = 'votive'; },
    c => { c.groups[0].members[0].text += ' '; },
    c => { c.groups[0].members[0].target[0] = 'other'; },
    c => { c.groups[c.groups.length - 1].members[0].source = null; },
    c => { c.groups[c.groups.length - 1].conclusion_final = false; },
    c => { c.groups[0].members[0].source.languages.en.cue_start += 1;
      c.groups[0].members[0].source.languages.la.cue_start += 1; }
  ]) {
    const candidate = plain(context); change(candidate);
    const result = plain(C.executeGroup(candidate));
    assert.equal(result.state, 'unresolved'); assert.deepEqual(result.members, []); refusals++;
  }
}
process.stdout.write(JSON.stringify({cases: input.cases.length, displays: (input.displays || []).length, refusals}));
