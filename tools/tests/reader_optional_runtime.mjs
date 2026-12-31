#!/usr/bin/env node
/* Validated mode dependencies, independently controlled at the script boundary. */
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';
import vm from 'node:vm';
import test from 'node:test';

const ROOT = resolve(process.env.TRIPTYCH_REVIEW_ROOT || resolve(import.meta.dirname, '../..'));
const MODULE_ROOT = resolve(process.env.TRIPTYCH_OPTIONAL_RUNTIME_MODULE_ROOT || ROOT);
function source(file) {
  const candidate = resolve(MODULE_ROOT, file);
  return readFileSync(existsSync(candidate) ? candidate : resolve(ROOT, file), 'utf8');
}
const LITURGY = 'src/web/browser/liturgy/';
const identities = {
  'day.js': ['TriptychOrdinaryRenderer', 'render'],
  'day-compare.js': ['TriptychDayCompare', 'present'],
  'propers-compare.js': ['TriptychPropersCompare', 'present'],
  'reader-comparison.js': ['LiturgyReaderComparison', 'compare'],
  'reader-compare-view.js': ['LiturgyReaderCompareView', 'render'],
  'reader-study-view.js': ['LiturgyReaderStudyView', 'attach']
};
const COMPARE_SHEET = 'reader-compare-view.css', STUDY_SHEET = 'reader-study-view.css';
const COMPARE = ['day-compare.js','reader-comparison.js','reader-compare-view.js'];
function harness(globals = {}, entrance = 'day', page = {}) {
  const scripts = [], sheets = [];
  const shared = {before(link){sheets.push(link);}};
  const document = {
    currentScript: {src:'https://example.test/nested/liturgy/reader-optional-runtime.js'},
    createElement(tag) {
      assert.match(tag, /^(?:script|link)$/);
      return {tag,removed:false,remove(){this.removed=true;}};
    },
    querySelector(selector) {
      if (selector === '[data-reader-shell]') return {dataset:{entrance}};
      if (selector === 'link[href="reader-share-print.css"]') return shared;
      const sheet = /^link\[href\$="(.+)"\]$/.exec(selector);
      if (sheet) return sheets.find(link=>!link.removed&&link.href.endsWith(sheet[1])) || null;
      return page[selector] || null;
    },
    getElementById(id) { return page['#'+id] || null; },
    head: {appendChild(script){scripts.push(script);}}
  };
  const context = vm.createContext({document,URL,Promise,Map,...globals});
  context.window = context;
  vm.runInContext(source(LITURGY+'reader-optional-runtime.js'), context);
  const fileOf = script => new URL(script.src).pathname.split('/').at(-1);
  function requested() { return scripts.map(fileOf); }
  function dress(file) {
    const sheet = sheets.findLast(link=>link.href.endsWith(file)&&!link.removed);
    assert.ok(sheet, 'a sheet must be asked for: '+file); sheet.onload();
  }
  function latest(file) { return scripts.findLast(script=>fileOf(script)===file&&!script.removed); }
  function finish(file, api) {
    const script = latest(file); assert.ok(script, 'a request must exist for '+file);
    const [name,method] = identities[file];
    context[name] = api || {[method](){}};
    script.onload();
  }
  return {context,scripts,sheets,requested,latest,finish,dress,runtime:context.TriptychReaderOptionalRuntime};
}
const state = (mode,ordinary=false) => ({requestedMode:mode,options:{ordinary}});
async function stillPending(promise) {
  let complete = false; promise.then(()=>{complete=true;},()=>{complete=true;});
  await Promise.resolve(); await Promise.resolve();
  assert.equal(complete,false);
}

test('validated Read and Missal do not fetch shared mode code; Ordinary remains state-owned',async()=>{
  const held = harness();
  assert.equal(await held.runtime.forState(state('read')),null);
  assert.deepEqual(held.requested(),[]);
  const missal = held.runtime.forState(state('missal',true));
  assert.deepEqual(held.requested(),['day.js']);
  held.finish('day.js'); assert.equal(await missal,held.context.TriptychOrdinaryRenderer);
  assert.equal(await held.runtime.forState(state('read')),null);
  assert.deepEqual(held.requested(),['day.js']);
});

test('direct validated Compare awaits its entrance assembler, shared modules and sheet without changing state',async()=>{
  for(const [entrance,assembler] of [['day','day-compare.js'],['propers','propers-compare.js']]) {
    const held=harness({},entrance), request=state('compare'), before=JSON.stringify(request);
    const direct=held.runtime.forState(request);
    assert.deepEqual(held.requested(),[assembler,...COMPARE.slice(1)]);
    for(const asked of [...held.scripts.map(one=>one.src),...held.sheets.map(one=>one.href)])
      assert.ok(asked.startsWith('https://example.test/nested/liturgy/'));
    held.finish(assembler); held.finish('reader-compare-view.js'); held.dress(COMPARE_SHEET); await stillPending(direct);
    held.finish('reader-comparison.js'); assert.equal(await direct,null);
    assert.equal(JSON.stringify(request),before);
  }
});

test('direct validated Study loads only apparatus without Compare or Ordinary',async()=>{
  const held=harness(), direct=held.runtime.forState(state('study'));
  assert.deepEqual(held.requested(),['reader-study-view.js']);
  assert.deepEqual(held.sheets.map(one=>one.href.split('/').at(-1)),[STUDY_SHEET]);
  held.dress(STUDY_SHEET); await stillPending(direct); held.finish('reader-study-view.js');
  assert.equal(await direct,null);
});

test('Study and Ordinary start independently and readiness awaits both',async()=>{
  const held=harness(), direct=held.runtime.forState(state('study',true));
  assert.deepEqual(held.requested(),['day.js','reader-study-view.js']);
  held.dress(STUDY_SHEET); held.finish('reader-study-view.js'); await stillPending(direct);
  held.finish('day.js'); assert.equal(await direct,held.context.TriptychOrdinaryRenderer);
  const reverse=harness(), other=reverse.runtime.forState(state('study',true));
  reverse.dress(STUDY_SHEET); reverse.finish('day.js'); await stillPending(other);
  reverse.finish('reader-study-view.js'); await other;
});

test('concurrent mode requests deduplicate and completed modules reuse; Read does not wait for Compare',async()=>{
  const held=harness();
  const first=held.runtime.forState(state('compare'));
  const second=held.runtime.forState(state('compare'));
  assert.equal(await held.runtime.forState(state('read')),null);
  assert.deepEqual(held.requested(),COMPARE);
  COMPARE.forEach(file=>held.finish(file)); held.dress(COMPARE_SHEET);
  await Promise.all([first,second]); await held.runtime.forState(state('compare'));
  assert.equal(held.scripts.length,3); assert.equal(held.sheets.length,1);
});

test('mode network failure removes the failed script and permits retry while retaining the successful peer',async()=>{
  const held=harness(), first=held.runtime.forState(state('compare'));
  const rejected=assert.rejects(first,/reader-comparison\.js could not be loaded/);
  held.finish('day-compare.js'); held.finish('reader-compare-view.js'); held.dress(COMPARE_SHEET);
  const failed=held.latest('reader-comparison.js'); failed.onerror(); await rejected;
  assert.equal(failed.removed,true);
  const retried=held.runtime.forState(state('compare'));
  assert.deepEqual(held.requested(),[...COMPARE,'reader-comparison.js']);
  held.finish('reader-comparison.js'); await retried;
});

test('a mode without its sheet is refused, and the sheet is asked for again',async()=>{
  const held=harness(), first=held.runtime.forState(state('study'));
  const rejected=assert.rejects(first,/reader-study-view\.css could not be loaded/);
  held.finish('reader-study-view.js'); held.sheets[0].onerror(); await rejected;
  const second=held.runtime.forState(state('study')); assert.equal(held.sheets.length,2);
  held.dress(STUDY_SHEET); await second;
});

test('the first choice of Compare loads its form, binds it once and repeats the choice',async()=>{
  const listeners={}, note={textContent:'Choose two texts.'};
  const button={clicks:0,addEventListener(type,run){listeners[type]=run;},getClientRects:()=>[1],
    click(){this.clicks+=1;listeners.click();}};
  const setup={hidden:true,addEventListener(type,run){listeners[type]=run;}};
  const held=harness({},'propers',{'[data-mode="compare"]':button,'#compare-setup':setup,'#compare-setup-note':note});
  const controls={}, bound=[];
  held.runtime.bindCompare(controls);
  assert.deepEqual(held.requested(),[]);
  const submit={prevented:0,preventDefault(){this.prevented+=1;}}; listeners.submit(submit);
  assert.equal(submit.prevented,1,'an early submit must not leave the page');
  listeners.click();
  assert.deepEqual(held.requested(),['propers-compare.js']);
  assert.equal(setup.hidden,false); assert.equal(note.textContent,'Loading…');
  held.latest('propers-compare.js').onerror(); await new Promise(setImmediate);
  assert.match(note.textContent,/did not load\. Check the connection/);
  listeners.click(); listeners.click();
  held.finish('propers-compare.js',{present(){},bindControls(input){bound.push(input);}});
  await new Promise(setImmediate);
  assert.deepEqual(bound,[controls]); assert.equal(button.clicks,1);
  assert.equal(note.textContent,'Choose two texts.','the form must not go on saying that it loads');
  listeners.click(); await new Promise(setImmediate); assert.equal(bound.length,1);
});

test('missing or malformed mode initialization rejects precisely and retries; Ordinary errors still retry',async()=>{
  for(const value of [undefined,{attach:true}]) {
    const held=harness(), first=held.runtime.forState(state('study'));
    const rejected=assert.rejects(first,/reader-study-view\.js did not initialize/);
    if(value) held.context.LiturgyReaderStudyView=value;
    const failed=held.latest('reader-study-view.js'); failed.onload(); await rejected;
    assert.equal(failed.removed,true);
    held.dress(STUDY_SHEET);
    const second=held.runtime.forState(state('study')); held.finish('reader-study-view.js'); await second;
  }
  const held=harness(), ordinary=held.runtime.loadOrdinary();
  const ordinaryRejected=assert.rejects(ordinary,/Ordinary presenter could not be loaded/);
  held.latest('day.js').onerror(); await ordinaryRejected;
  const retry=held.runtime.loadOrdinary(); held.finish('day.js'); await retry;
  assert.equal(held.requested().filter(file=>file==='day.js').length,2);
});

test('existing eager globals satisfy all modes and retain the Ordinary API without requests',async()=>{
  const globals=Object.fromEntries(Object.values(identities).map(([name,method])=>[name,{[method](){}}]));
  const held=harness(globals);
  assert.equal(await held.runtime.loadOrdinary(),globals.TriptychOrdinaryRenderer);
  const compare=held.runtime.forState(state('compare')); held.dress(COMPARE_SHEET); await compare;
  const study=held.runtime.forState(state('study',true)); held.dress(STUDY_SHEET); await study;
  assert.deepEqual(held.requested(),[]);
});

test('Day Compare can initialize before shared modules and build using their later-loaded APIs',async()=>{
  const held=harness();
  vm.runInContext(source(LITURGY+'day-compare.js'),held.context);
  // Since 2026-12-23 Compare names a missal as the shared core does, which every Day page loads before the mode loader.
  Object.assign(held.context,{location:{search:'',hash:'',pathname:'/'},URLSearchParams,addEventListener(){}});
  Object.assign(held.context.document,{addEventListener(){},documentElement:{lang:'en'}});
  vm.runInContext(source('src/web/browser/shared/browser-core.js'),held.context);
  const day=held.context.TriptychDayCompare;
  held.runtime.compare();
  await assert.rejects(day.build({}),/semantic and view modules/);
  const ready=held.runtime.forState(state('compare'));
  let compared=null, presented=null;
  const view={schema:'synthetic-view'}, rendered={semanticIds:['compare/proper/gospel']};
  held.finish('reader-comparison.js',{compare(input){compared=input;return view;}});
  held.finish('reader-compare-view.js',{render(input){presented=input;return rendered;}});
  held.dress(COMPARE_SHEET); await ready;
  const derived={options:[{option:null}]};
  const request={...state('compare'),edition:{id:'primary'},calendar:{id:'primary'},bible:{id:'fixed'},
    comparison:{dimension:'recension',anchor:{civilDate:'2026-11-22',territorialContext:'universal'},
      sides:[{id:'primary',edition:{id:'primary'},calendar:{id:'primary'}},
        {id:'peer',edition:{id:'peer'},calendar:{id:'peer'}}]}};
  const built=await day.build({state:request,derived,isCurrent:()=>true,
    load:async()=>({}),Model:{derive:()=>derived},
    structures:{primary:{masses:[{key:'held'}]},peer:{masses:[{key:'held'}]}},
    Adapters:{dayPageRequest:state=>state,adaptDayPage({request}){return {request,resolved:{edition:request.edition.id,formulary:'held'}};}},
    bibles:[{id:'fixed'}],missals:[{id:'primary',edition:'Roman Missal, first edition',short:'First'},{id:'peer',label:'Peer missal'}],T:{citationsOf:()=>[],fetchFragments:async()=>({fragments:new Map()})}});
  assert.equal(built.view,view); assert.equal(built.rendered,rendered);
  assert.equal(compared.sides.length,2); assert.equal(presented.sides.length,2);
  assert.deepEqual(Array.from(presented.sides,side=>[side.label,side.shortLabel]),
    [['Roman Missal, first edition','First'],['Peer missal','Peer missal']]);
});

test('modern shells load no Compare code and no mode sheet; the loader owns them',()=>{
  const optional=source(LITURGY+'reader-optional-runtime.js');
  for(const file of ['day.html','day-reader.html','index.html','propers-reader.html']) {
    const page=source(LITURGY+file);
    for(const module of ['day-compare','propers-compare','reader-comparison','reader-compare-view','reader-study-view']) {
      assert.ok(!page.includes('<script src="'+module+'.js"></script>'),file+' '+module);
      assert.ok(optional.includes(module+'.js'));
    }
    const day=file.startsWith('day');
    for(const module of [day?'day-study':'propers-study','reader-state','reader-state-adapters'])
      assert.ok(page.includes('<script src="'+module+'.js"></script>'));
    assert.ok(!page.includes(COMPARE_SHEET)); assert.ok(!page.includes(STUDY_SHEET));
    assert.ok(page.includes('<link rel="stylesheet" href="reader-share-print.css">'),'the loader places a mode sheet before this one');
  }
  for(const file of ['reader-visual-reset-day.html','reader-visual-reset-propers.html']) {
    const oracle=source(LITURGY+file);
    assert.ok(oracle.includes('<script src="day.js"></script>'));
    assert.ok(!oracle.includes('<script src="reader-optional-runtime.js"></script>'));
  }
});
