"""Verses with a commentator before and after, by book; base rows from the repository, new rows from stage/append."""
import sys, json, pathlib, collections, statistics
sys.dont_write_bytecode = True
import yaml
R = pathlib.Path('.'); H = pathlib.Path(__file__).resolve().parent; Lo = yaml.CSafeLoader
sys.path.insert(0, str(R/'scripts')); sys.path.insert(0, str(H))
import _catena_scope as SC, notes, generate
import tomllib, re
works = {}  # only the works some row names
for f in (R/'src/sources/commentary/fragment-loci').glob('*.yaml'):
    for i in set(re.findall(r'(?m)^  work_id: (\S+)', f.read_text())):
        if i not in works: p = R/'src/sources/works'/i.split('.')[1]/i.split('.', 2)[2]/'work.toml'; works[i] = tomllib.loads(p.read_text()) if p.exists() else {}
S = SC.Scope(R, works=works); ok = {}
def elig(w):
    if w not in ok:
        try: ok[w] = bool(S.work_decision(w)['eligible'])
        except Exception as e: ok[w] = False
    return ok[w]
rep = json.load(open(H/'work/report.json')); rows = []; T = collections.Counter()
toks = list(notes.TOK.values()); toks = generate.ORDER+[t for t in toks if t not in generate.ORDER]
for t in toks:
    V = [(int(c.stem), int(v)) for c in (R/f'src/sources/bibles/clementine-vulgate/chapters/{t}').glob('*.json') for v in json.load(open(c))['verses'] if v.isdigit()]; VS = set(V)
    who = collections.defaultdict(set)
    def cover(e):
        if e['token'] != t: return []
        a, b = (e['first_chapter'], e['first_verse']), (e['last_chapter'], e['last_verse']); return [x for x in VS if a <= x <= b]
    for f in [R/f'src/sources/commentary/fragment-loci/{t}.yaml']:
        for r in yaml.load(open(f), Loader=Lo)['fragments']:
            if not elig(r['work_id']): continue
            for e in [r['extent'], *(r.get('additional_extents') or [])]:
                for x in cover(e): who[x].add(r['work_id'].split('.')[1])
    mine = set()
    for r in yaml.load(open(H/f'stage/append/{t}.yaml'), Loader=Lo):
        for e in [r['extent'], *(r.get('additional_extents') or [])]: mine |= set(cover(e))
    w = [x['words'] for x in rep if x['tok'] == t]
    before = sum(bool(who[x]) for x in VS); after = sum(bool(who[x]) or x in mine for x in VS); second = sum(len(who[x]) == 1 and x in mine for x in VS); first = after-before
    rows.append([t, len(VS), len(w), before, after, first, second, int(statistics.median(w)), max(w)]); print(*rows[-1], sep='\t', flush=True)
print('ALL', *[sum(r[i] for r in rows) for i in range(1, 7)], statistics.median(x['words'] for x in rep), max(x['words'] for x in rep), sep='\t')
json.dump(rows, open(H/'work/coverage.json', 'w'))
