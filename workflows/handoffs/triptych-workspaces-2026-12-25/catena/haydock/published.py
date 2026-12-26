"""Published cost, measured: Haydock's rows and words added to the site's own files for some books, packed with the site's own code.
usage: python3 published.py Job 1Kings ..."""
import sys, json, gzip, pathlib, shutil, tomllib, collections
sys.dont_write_bytecode = True
import yaml
R = pathlib.Path('.'); H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(R/'scripts'))
import _catena_products as CP, _catena_search as CS
SITE = R/'.scratch/overlay/browse/structure/catena'; P = H/'stage/src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary/editions/1859-dunigan-transcription/passages'
import os, re
BASIS = {'full': lambda b: b, 'short': lambda b: re.sub(r'^1859 edition, notes on (\S+ \d+), (“.*?”)\. .*$', r'1859 edition, \1, \2.', b)}[os.environ.get('BASIS', 'full')]
D = H/'work/pub'; tot = collections.Counter(); NOTDATED = '@'
if D.exists(): shutil.rmtree(D)
for v in ('base', 'with'): (D/v/'structure/catena').mkdir(parents=True); shutil.copy(SITE/'index.json', D/v/'structure/catena')
folder = {p.name: None for p in (SITE/'chapters').iterdir()}; tokens = {}
for n in folder: f = next((SITE/'chapters'/n).glob('*.json.gz')); tokens[json.loads(gzip.open(f).read())['token']] = n
NS = '--no-search' in sys.argv; PF = H/'work/published.json'; PER = json.loads(PF.read_text()) if NS and PF.exists() else {}
for t in [x for x in sys.argv[1:] if x[0] != '-']:
    if NS and t in PER: continue
    n = tokens[t]; rows = collections.defaultdict(list); c = collections.Counter()
    for r in yaml.load(open(H/f'stage/append/{t}.yaml'), Loader=yaml.CSafeLoader): rows[r['extent']['first_chapter']].append(r)
    for k in ('chapters', 'parts'):
        for v in ('base', 'with'): shutil.copytree(SITE/k/n, D/v/'structure/catena'/k/n)
    for ch, rs in rows.items():
        f = D/'with/structure/catena/chapters'/n/f'{ch:03d}.json.gz'; rec = json.loads(gzip.open(f).read()); src = rec['sources']; key = str(max([int(x) for x in src] or [0])+1)
        like = next((s for s in src.values() if s['person'] == 'richard-challoner'), next(iter(src.values())))
        src[key] = {**like, 'person': 'george-leo-haydock', 'author': 'George Leo Haydock, compiler', 'work': 'The Douay-Rheims Bible with a Comprehensive Catholic Commentary', 'language': 'en'}
        pf = sorted((D/'with/structure/catena/parts'/n).glob(f'{ch:03d}-*.json.gz'), key=lambda p: int(p.name.split('-')[1].split('.')[0])); part = pf[-1] if pf else D/'with/structure/catena/parts'/n/f'{ch:03d}-1.json.gz'
        words = json.loads(gzip.open(part).read()) if pf else {}; opening = {x['id']: x.pop('opening') for x in rec['fragments'] if 'opening' in x}
        for r in rs:
            d = tomllib.loads((P/(r['passage_id'].rsplit('.', 1)[1]+'.toml')).read_text()); i = d['id']
            rec['fragments'].append({'extent': r['extent'], 'id': i, 'locator': d['locus'], 'part': f'{n}/{part.name[:-8]}', 'relation': 'direct', 'review': 'verified', 'source': key, 'text_words': len(d['text'].split()), **({'additional_extents': r['additional_extents']} if 'additional_extents' in r else {})})
            opening[i] = CP.opening_words(d['text']); words[i] = {'basis': BASIS(r['basis']), 'composition_date_unestablished': r['composition_date_unestablished'], 'id': i, 'source_record': {'artifact_id': d['artifact_id'], 'artifact_sha256': d['artifact_sha256'], 'edition_id': d['edition_id'], 'physical_line_ranges': d['physical_line_ranges']}, 'text': d['text']}
            c['notes'] += 1; c['words'] += len(d['text'].split())
        f.write_bytes(CP.chapter_bytes(rec, opening)); part.write_bytes(CP.part_bytes(part.name, words.items()))
    for k in ('chapters', 'parts'): c[k] = sum((x.stat().st_size if v == 'with' else -x.stat().st_size) for v in ('base', 'with') for x in (D/v/'structure/catena'/k/n).iterdir())
    c['biggest chapter file'] = max(x.stat().st_size for x in (D/'with/structure/catena/chapters'/n).iterdir()); PER[t] = dict(c); PF.write_text(json.dumps(PER)); tot.update(c); shutil.rmtree(D/'base/structure/catena/chapters'/n) if '--no-search' in sys.argv else None; '--no-search' in sys.argv or print(t, dict(c))
if '--no-search' in sys.argv: sys.exit()
for v in ('base', 'with'):  # the search builder wants every row's words present: leave out rows whose words live in books not measured
    B = D/v/'structure/catena'; have = {f'{p.parent.name}/{p.name[:-8]}' for p in (B/'parts').glob('*/*.json.gz')}; shown = {}
    for f in (B/'chapters').glob('*/*.json.gz'):
        rec = json.loads(gzip.open(f).read()); rec['fragments'] = [x for x in rec['fragments'] if x['part'] in have]; f.write_bytes(gzip.compress(json.dumps(rec).encode())); shown.update((x['id'], x['part']) for x in rec['fragments'])
    for f in (B/'parts').glob('*/*.json.gz'):
        w = json.loads(gzip.open(f).read()); me = f'{f.parent.name}/{f.name[:-8]}'; f.write_bytes(gzip.compress(json.dumps({k: x for k, x in w.items() if shown.get(k) == me}).encode()))
S2 = {v: {k: len(b) for k, b in CS.build(D/v).items()} for v in ('base', 'with')}; print('words', *[sum(z for k, z in S2[v].items() if '/words/' in k) for v in S2], 'records', *[sum(z for k, z in S2[v].items() if '/words/' not in k) for v in S2]); s = {v: sum(S2[v].values()) for v in S2}; tot['search'] = s['with']-s['base']; print('all', dict(tot))
n = tot['notes']; print('per note: page', round((tot['chapters']+tot['parts'])/n), 'search', round(tot['search']/n)); print('per word: page', round((tot['chapters']+tot['parts'])/tot['words'], 3), 'search', round(tot['search']/tot['words'], 3))
