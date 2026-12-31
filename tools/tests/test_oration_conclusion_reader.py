"""Actual dated groups use sourced conclusions atomically in both readers."""
import json
import subprocess
import unittest
from pathlib import Path

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]


class OrationConclusionReaderTests(unittest.TestCase):
    def test_actual_group_projection_and_intermediate_drift(self):
        script = r"""
const fs=require('fs'),zlib=require('zlib'),assert=require('assert/strict'),path=require('path');
const A=require('./src/web/browser/liturgy/reader-state-adapters'),M=require('./src/web/browser/liturgy/assembly-model');
const data=process.argv[1],read=p=>{let f=path.join(data,p);if(!fs.existsSync(f)&&f.endsWith('.json')&&fs.existsSync(f+'.gz'))f+='.gz';const b=fs.readFileSync(f);return JSON.parse(b.length>=2&&b[0]===0x1f&&b[1]===0x8b?zlib.gunzipSync(b).toString('utf8'):b.toString('utf8'));};
const structure=read('structure/propers/roman-1962.json'),rubrics=read('structure/rubrics/roman-1962.json'),year=read('structure/calendar/roman-1962/2026.json');
assert.ok(structure.masses.some(m=>m.propers.some(p=>p.conclusion_execution?.length)), 'prepare activated conclusion products');
// Since 2026-11-13 an open choice of Mass stays open until the reader makes it. On 27 March 2026
// the Seven Sorrows may be said where its devotions are held, so the feria is named here.
const feria={selectedReadableFormulary:{id:'passion-friday'}};
function project(date,language,owner=structure,chosen={}){
 const request={schema:'triptych-liturgy-reader-state/v1',entrance:'day',civilDate:date,edition:{id:'roman-1962'},calendar:{id:'roman-1962'},
 bible:{id:'douay-rheims',numbering:'vulgate'},languages:{orations:language},requestedMode:'read',options:{ordinary:false,legitimate:{}},coverage:[],unresolvedChoices:[],sourceHooks:[],...chosen};
 return A.adaptDay({request,derived:M.derive({date,rubrics,year}),structure:owner,rubrics});
}
for(const language of ['en','la']){
 const positive=project('2026-03-27',language,structure,feria),event=positive.events.find(e=>e.editionSlotLabel==='Postcommunion');
 const group=event.conclusionGroups.find(g=>g.conclusion_group===2).languages[language];
 assert.equal(group.state,'source-derived-complete');assert.deepEqual(group.members.map(m=>m.role),['petition','conclusion-provider']);
 assert.equal(group.response.provider_id,group.members[1].id);
 assert.equal(event.orationGroups.filter(g=>g.conclusion_group===2).flatMap(g=>g.execution.unresolved).length,0);
 const canute=project('2026-01-19',language).events.find(e=>e.editionSlotLabel==='Postcommunion');
 const canuteGroup=canute.conclusionGroups.find(g=>g.conclusion_group===2).languages[language];
 assert.equal(canuteGroup.state,language==='la'?'source-derived-complete':'unresolved');
 if(language==='la')assert.equal(canuteGroup.execution_extent.method_id,'missal-finite-oration-conclusion-execution-20261112-v2');
 const missing=structuredClone(structure),canuteOwner=missing.masses.find(m=>m.key==='comm-s-canuti-regis-martyris');
 canuteOwner.propers.forEach(p=>delete p.conclusion_execution);
 const negative=project('2026-01-19',language,missing).events.find(e=>e.editionSlotLabel==='Postcommunion');
 assert.equal(negative.conclusionGroups.find(g=>g.conclusion_group===2).languages[language].state,'unresolved');
 assert.ok(negative.orationGroups.filter(g=>g.conclusion_group===2).every(g=>g.members.every(m=>!m.conclusionExecution?.languages[language])));
 const changed=structuredClone(structure),first=changed.masses.find(m=>m.key==='s-ioannis-damasceni-confessoris-ecclesiae-doctoris').propers.find(p=>p.name==='Postcommunion');
 if(language==='la')first.text+=' ';else first.translations.find(t=>t.lang==='en').text+=' ';
 const refused=project('2026-03-27',language,changed,feria).events.find(e=>e.editionSlotLabel==='Postcommunion');
 assert.equal(refused.conclusionGroups.find(g=>g.conclusion_group===2).languages[language].state,'unresolved');
 assert.ok(refused.orationGroups.filter(g=>g.conclusion_group===2).every(g=>!g.members[0].conclusionExecution?.languages[language]));
}
console.log('PASS source-owned groups and changed-intermediate refusal');
"""
        done = subprocess.run(["node", "-e", script, str(browser_data_root(ROOT))], cwd=ROOT,
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_terminal_uses_the_same_derived_text_and_separate_response(self):
        requests = [{"id": index, "adapter": "liturgy", "fn": "day", "args": [
            "roman-1962", "2026-03-27", {"orations": language, "mass": "passion-friday"}]} for index, language in enumerate(("en", "la"))]
        done = subprocess.run(["node", str(ROOT / "scripts/lectern/bridge.js"), str(browser_data_root(ROOT))],
            input="".join(json.dumps(row) + "\n" for row in requests), capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        for line in done.stdout.splitlines():
            reply = json.loads(line)
            self.assertTrue(reply["ok"], reply)
            event = next(row for row in reply["value"]["rows"][0]["events"] if row.get("slot") == "Postcommunion")
            blocks = event["blocks"]
            self.assertTrue(any("conclusion-execution" in block["classes"] for block in blocks))
            self.assertTrue(any("conclusion-response" in block["classes"] for block in blocks))
            self.assertTrue(any("conclusion-source-quotation" in block["classes"] for block in blocks))

    def test_terminal_requires_the_same_authorized_mass_choice(self):
        # Since 2026-11-24 the commemorated Saint's own formulary may be read by
        # name, but only as commemorated: it neither becomes the day's Mass nor
        # settles the open choice. A Mass foreign to the day is still refused.
        damascene = "s-ioannis-damasceni-confessoris-ecclesiae-doctoris"
        requests = [{"id": index, "adapter": "liturgy", "fn": "day", "args": [
            "roman-1962", "2026-03-27", {"orations": "en", **options}]} for index, options in enumerate((
                {}, {"mass": damascene}, {"mass": "advent-1"}))]
        done = subprocess.run(["node", str(ROOT / "scripts/lectern/bridge.js"), str(browser_data_root(ROOT))],
            input="".join(json.dumps(row) + "\n" for row in requests), capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        replies = [json.loads(line) for line in done.stdout.splitlines()]
        self.assertTrue(all(reply["ok"] for reply in replies), replies)
        opened, commemorated, foreign = (reply["value"]["rows"][0] for reply in replies)
        self.assertIsNone(opened["resolved"])
        self.assertIsNone(opened["mass"])
        self.assertEqual(opened["events"], [])
        self.assertEqual(opened["primaryDayChoice"], "seven-sorrows-where-devotions-are-held")
        self.assertEqual(commemorated["resolved"], {
            "edition": "roman-1962", "formulary": damascene, "standing": "commemorated"})
        self.assertEqual(commemorated["mass"]["key"], damascene)
        self.assertEqual(commemorated["calendarResult"]["winner"], "passion-friday")
        self.assertTrue(commemorated["events"])
        self.assertFalse(foreign.get("resolved") or foreign.get("mass") or foreign.get("events"), foreign)
        for row in (opened, commemorated):
            choice = next(item for item in row["unresolvedChoices"]
                          if item["id"] == "seven-sorrows-where-devotions-are-held")
            self.assertEqual([item["id"] for item in choice["options"]], [
                "passion-friday", "comm-septem-dolorum-beatae-mariae-virginis"])

    def test_terminal_read_has_sourced_proper_rite_without_ordinary_frame(self):
        requests = [{"id": index, "adapter": "liturgy", "fn": "day", "args": [
            "roman-1962", "2024-02-20", {"orations": language}]} for index, language in enumerate(("en", "la"))]
        done = subprocess.run(["node", str(ROOT / "scripts/lectern/bridge.js"), str(browser_data_root(ROOT))],
            input="".join(json.dumps(row) + "\n" for row in requests), capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        for line in done.stdout.splitlines():
            reply = json.loads(line)
            self.assertTrue(reply["ok"], reply)
            row = reply["value"]["rows"][0]
            events = row["events"]
            self.assertFalse(any(event.get("kind") == "ordinary-element" for event in events))
            event = next(event for event in events if event.get("slot") == "Oratio super populum")
            blocks = event["blocks"]
            self.assertTrue(any("conclusion-execution" in block["classes"] for block in blocks))
            self.assertEqual(sum("conclusion-response" in block["classes"] for block in blocks), 1)
            text = " ".join(run["text"] for block in blocks for run in block["runs"])
            self.assertIn("The ending is written out in full.", text)
            self.assertIn("The prayer as the book prints it", text)

    def test_spaced_proper_name_uses_exact_nested_coverage_identity(self):
        script = r"""
const fs=require('fs'),zlib=require('zlib'),path=require('path'),assert=require('assert/strict');
const A=require('./src/web/browser/liturgy/reader-state-adapters');
const read=p=>{let f=path.join(process.argv[1],p);if(!fs.existsSync(f)&&f.endsWith('.json')&&fs.existsSync(f+'.gz'))f+='.gz';const b=fs.readFileSync(f);return JSON.parse(b.length>=2&&b[0]===0x1f&&b[1]===0x8b?zlib.gunzipSync(b).toString('utf8'):b.toString('utf8'));};
const structure=read('structure/propers/roman-1962.json'),ordinary=read('structure/ordinary/roman-1962.json');
const request={schema:'triptych-liturgy-reader-state/v1',entrance:'propers',civilDate:null,
 edition:{id:'roman-1962'},formulary:{id:'ash-wednesday'},bible:{id:'douay-rheims',numbering:'vulgate'},
 languages:{orations:'en'},requestedMode:'read',options:{ordinary:false,legitimate:{}},coverage:[],unresolvedChoices:[],sourceHooks:[]};
function project(source){return A.adaptPropers({request,structure:source,ordinary}).events.find(e=>e.properRite);}
const complete=project(structure);assert.ok(complete);for(const language of ['en','la'])assert.equal(complete.properRiteExecution.languages[language].state,'source-derived-complete');
const mass=structure.masses.find(m=>m.key==='ash-wednesday'),index=mass.propers.findIndex(p=>p.name==='Oratio super populum'),original=mass.propers[index];
assert.ok(original.coverage.target_id.includes('Oratio%2520super%2520populum'));
for(const target_id of [decodeURIComponent(original.coverage.target_id),original.coverage.target_id.replace('ash-wednesday','foreign-mass'),original.coverage.target_id.replace('Oratio%2520super%2520populum','Collect')]){
 const proper=structuredClone(original);proper.coverage.target_id=target_id;
 const source={...structure,masses:structure.masses.map(m=>m===mass?{...mass,propers:mass.propers.map((p,i)=>i===index?proper:p)}:m)};
 const held=project(source);for(const language of ['en','la']){assert.equal(held.properRiteExecution.languages[language].state,'unresolved');assert.equal(held.conclusionExecution.languages[language].member,null);}
}
console.log('PASS exact nested identity and three foreign/malformed refusals');
"""
        done = subprocess.run(["node", "-e", script, str(browser_data_root(ROOT))], cwd=ROOT,
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
