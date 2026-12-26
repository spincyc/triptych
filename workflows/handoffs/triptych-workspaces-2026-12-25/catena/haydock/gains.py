"""Per book, from the site's published rows and the staged extents: verses covered before and after, and verses that gain a second commentator."""
import json, gzip, pathlib, collections, re, statistics
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]/'spincyc/triptych'; S = R/'.scratch/overlay/browse/structure/catena/chapters'
REP = collections.defaultdict(list); [REP[r['tok']].append(r) for r in json.load(open(H/'work/report.json'))]; PUB = json.load(open(H/'work/published.json')); out = []
FIRST = 'Job 1Kings 2Kings 3Kings 4Kings 1Par 2Par 1Esd 2Esd Tob Jdt Esth Prov Eccles Cant Wis Ecclus 1Mach 2Mach'.split()
for d in sorted(S.iterdir()):
    who = collections.defaultdict(set); t = None; rows = {}
    for f in d.glob('*.json.gz'):
        x = json.loads(gzip.open(f).read()); t = x['token']
        for r in x['fragments']:
            for e in [r['extent'], *r.get('additional_extents', [])]:
                if e['token'] == t: rows[r['id'], str(e)] = (x['sources'][r['source']]['person'], e)
    V = {(int(c.stem), int(v)) for c in (R/f'src/sources/bibles/clementine-vulgate/chapters/{t}').glob('*.json') for v in json.load(open(c))['verses'] if v.isdigit()}
    for p, e in rows.values():
        a, b = (e['first_chapter'], e['first_verse']), (e['last_chapter'], e['last_verse'])
        for v in V:
            if a <= v <= b: who[v].add(p)
    m = {(r['ch'], v) for r in REP[t] for v in [*range(r['v'][0], r['v'][1]+1), *([r['extra']] if r['extra'] else [])]} & V
    w = [r['words'] for r in REP[t]]; page = PUB[t]['chapters']+PUB[t]['parts']; second = sum(len(who[v]) == 1 for v in m); first = sum(not who[v] for v in m)
    out.append(dict(t=t, verses=len(V), notes=len(w), words=sum(w), before=sum(bool(who[v]) for v in V), first=first, second=second, one=sum(len(who[v]) == 1 for v in V), page=page, median=statistics.median(w), max=max(w), early=t in FIRST))
json.dump(out, open(H/'work/gains.json', 'w')); out.sort(key=lambda o: (not o['early'], FIRST.index(o['t']) if o['early'] else 0, -(o['second']+o['first'])))
run = 0
for o in out: run += o['page']; print(o['t'], o['verses'], o['notes'], o['words'], '| before', o['before'], 'first', o['first'], 'second', o['second'], '| KB', round(o['page']/1000), 'sum', round(run/1000), 'med', o['median'], 'max', o['max'])
