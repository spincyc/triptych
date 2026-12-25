"""Install the stage into a small private root and run the repository's own validators there. One group of books at a time, so that only their passages and shards are loaded.
Usage: validate.py Job,1Kings [--dated]     (or no argument: every book, group by group, each in its own process)"""
import sys, os, shutil, pathlib, subprocess, importlib.util, importlib.machinery, hashlib, tomllib, json, collections
sys.dont_write_bytecode = True
import yaml
R = pathlib.Path('.'); H = pathlib.Path(__file__).resolve().parent; M = H/'work/roots'/(sys.argv[1].replace(',', '-') if len(sys.argv) > 1 else 'all'); Lo = yaml.CSafeLoader
W = 'src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary'; C = 'src/sources/commentary/'
STEPS = ('install', 'rows', 'library')  # each in its own process, so that memory is given back between them
GROUPS = 'Job,1Kings 2Kings,3Kings,4Kings 1Par,2Par,1Esd 2Esd,Tob,Jdt,Esth Prov,Eccles,Cant,Wis Ecclus,1Mach,2Mach Gen Ex,Lev Num,Deut Jos,Judg,Ruth Ps Is,Jer,Lam,Bar Ezech,Dan,Os,Joel,Amos,Abd,Jon,Mich,Nah,Hab,Soph,Agg,Zach,Mal Matt,Mark,Luke,John,Acts Rom,1Cor,2Cor,Gal,Eph,Phil,Col,1Thess,2Thess,1Tim,2Tim,Tit,Philem,Heb,James,1Pet,2Pet,1John,2John,3John,Jude,Apoc'.split()
if len(sys.argv) < 2 or sys.argv[1].startswith('--'): sys.exit(max(subprocess.run([sys.executable, __file__, g, *sys.argv[1:]]).returncode for g in GROUPS))
if not sys.argv[-1] in STEPS: 
    print('==', sys.argv[1], flush=True)
    for x in STEPS:  # a failed step stops the group: the later ones would report on a broken root
        if subprocess.run([sys.executable, __file__, *sys.argv[1:], x]).returncode: print('FAILED at', x, flush=True); sys.exit(1)
    shutil.rmtree(M); print('PASSED', sys.argv[1], flush=True); sys.exit()
step = sys.argv.pop()
bad = 0; BOOKS = sys.argv[1].split(','); extra = ['--books', sys.argv[1], *sys.argv[2:]]
if step == 'install':
    if M.exists(): shutil.rmtree(M)
    shutil.copytree(R/W, M/W); D = 'src/sources/works/english-college-of-douay/douay-rheims-bible/work.toml'; (M/D).parent.mkdir(parents=True); shutil.copy2(R/D, M/D); (M/C/'fragment-loci').mkdir(parents=True); [shutil.copy2(R/C/f'fragment-loci/{b}.yaml', M/C/f'fragment-loci/{b}.yaml') for b in BOOKS]
    for f in (C+'held-passage-review.yaml', C+'fragment-loci.yaml', C+'work-aliases.yaml'): shutil.copy2(R/f, M/f)
    (M/'src/sources/inventories').mkdir(parents=True)
    for f in ('artifact-store-v1.toml', 'author-standing-v1.toml'):
        if (R/'src/sources/inventories'/f).exists(): shutil.copy2(R/'src/sources/inventories'/f, M/'src/sources/inventories'/f)
    os.environ['SLOT_HELD'] = '1'
    for x in (['--check'], [], []): r = subprocess.run([sys.executable, str(H/'apply.py'), '--root', str(M), *x, *extra], capture_output=True, text=True); bad += bool(r.returncode); print(x, r.stdout.strip(), r.stderr.strip()[-1500:])
    b = [f for f in (R/W).rglob('*') if f.is_file() and f.name != 'work.toml' and (M/f.relative_to(R)).read_bytes() != f.read_bytes()]; print('existing records changed', b); bad += len(b)
if step == 'rows':
    sys.path.insert(0, str(R/'scripts')); import _catena as K, _standing as ST, _catena_audit as A
    S = K.load_sources(M); ceil = K._chapter_ceiling(R); head = yaml.load(open(M/C/'fragment-loci.yaml'), Loader=Lo); al = yaml.load(open(M/C/'work-aliases.yaml'), Loader=Lo)
    err = []; eq = K._author_equivalences(head, 'fragment-loci', err); forms = K.book_forms(R); groups = {(str(g['author']), str(g['work'])): g for g in al['groups']}
    who = S.works['work.george-leo-haydock.douay-rheims-with-haydock-commentary']['responsible']; g = groups.get((eq.get(who), "Haydock's Catholic Bible Commentary"))
    print('alias', who, '->', eq.get(who), bool(g), repr(K.title_covers_group(g, forms))); rows = []; ids = collections.Counter()
    for f in sorted((M/C/'fragment-loci').glob('*.yaml')):
        d = yaml.load(open(f), Loader=Lo)['fragments']; ids.update(r['passage_id'] for r in d); rows += [r for r in d if r['work_id'].startswith('work.george-leo-haydock.')]
        for r in d:
            if r in rows[-1:] and r['extent']['token'] != f.stem: err.append(('wrong shard', r['passage_id']))
    print('rows', len(rows), 'all rows', sum(ids.values()), 'duplicates', sum(c > 1 for c in ids.values()))
    for r in rows:
        l = r['passage_id']; u = set(r)-K.FRAGMENT_FIELDS-K.OPTIONAL_FRAGMENT_FIELDS; m = K.FRAGMENT_FIELDS-set(r)
        if u or m: err.append((l, u, m))
        err += K._fragment_extent_errors(R, r, l, ceil)+K._date_errors(l, r, r['work_id'], S.works[r['work_id']])+K._passage_errors(S, l, l, r['work_id'], r, root=M)
    bad += len(err); print('catena row errors', len(err)); [print('  ', str(e)[:260]) for e in err[:15]]
    man = {}
    for f in (M/W).glob('editions/*/passages/*.toml'): b = f.read_bytes(); d = tomllib.loads(b.decode()); man[d['id']] = hashlib.sha256(b).hexdigest()
    mine = [r for r in yaml.load(open(M/C/'held-passage-review.yaml'), Loader=Lo)['reviews'] if r['passage_id'] in man]
    assert all(r['passage_sha256'] == man[r['passage_id']] and r['disposition'] in A.DISPOSITIONS for r in mine); idx = {r['passage_id'] for r in rows}
    print('held reviews', len(mine), 'passages with neither row nor review', len([k for k in man if k not in idx and k not in {r['passage_id'] for r in mine}]))
    p = M/'src/sources/inventories/author-standing-v1.toml'; t = p.read_text()
    q = M/'standing'; (q/'src/sources/inventories').mkdir(parents=True, exist_ok=True); (q/'src/sources/inventories/author-standing-v1.toml').write_text(t.rstrip('\n')+'\n\n'+(H/'PROPOSAL-standing.toml').read_text())
    if not (q/'src/sources/works').exists(): os.symlink(R/'src/sources/works', q/'src/sources/works')
    e = ST.validate(q); e0 = ST.validate(R); bad += len([x for x in e if x not in e0]); print('standing file with the proposal: errors', len(e), 'without', len(e0), [x for x in e if x not in e0][:5])
if step == 'library':
    loader = importlib.machinery.SourceFileLoader('sl', str(R/'tools/source-library')); sp = importlib.util.spec_from_loader('sl', loader); sl = importlib.util.module_from_spec(sp); sys.modules['sl'] = sl; loader.exec_module(sl)
    lib = sl.load_library(M, check_binding_fingerprints=False); import resource; import re
    def outside(e):  # true of this small root only: publications are not copied, nor works that the copied works point to
        m = re.search(r'references unknown related work id: work\.([\w-]+)\.([\w-]+)$', str(e)); return 'no publication root exists' in str(e) or bool(m and (R/'src/sources/works'/m[1]/m[2]/'work.toml').is_file())
    bad += sum(not outside(e) for e in lib.errors); print('source-library records', len(lib.records), 'errors', len(lib.errors))
    for e in lib.errors[:20]: print('  ', str(e)[:300])
import resource; print('  peak MB', step, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, flush=True)
sys.exit(1 if bad else 0)
