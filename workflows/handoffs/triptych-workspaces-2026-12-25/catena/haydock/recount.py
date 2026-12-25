"""Verses gaining a commentator, counted against the repository's own rows (not the built site); one book held at a time."""
import json, yaml, pathlib, collections, statistics
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]/'spincyc/triptych'; G = json.load(open(H/'groups.json')); T = collections.defaultdict(collections.Counter); out = {}; allw = collections.defaultdict(list)
for g in 'AB':
    for t in G[g]:
        rows = yaml.load(open(R/f'src/sources/commentary/fragment-loci/{t}.yaml'), Loader=yaml.CSafeLoader)['fragments']
        V = {(int(c.stem), int(v)) for c in (R/f'src/sources/bibles/clementine-vulgate/chapters/{t}').glob('*.json') for v in json.load(open(c))['verses'] if v.isdigit()}; who = collections.defaultdict(set); old = 0
        for r in rows:
            if r['work_id'].startswith('work.george-leo-haydock.'): old += 1
            for e in [r['extent'], *r.get('additional_extents', [])]:
                if e['token'] != t: continue
                a, b = (e['first_chapter'], e['first_verse']), (e['last_chapter'], e['last_verse'])
                for v in V:
                    if a <= v <= b: who[v].add(r['work_id'].split('.')[1])
        new = yaml.load(open(H/f'stage/append/{t}.yaml'), Loader=yaml.CSafeLoader); m = set()
        for r in new:
            for e in [r['extent'], *r.get('additional_extents', [])]: m |= {v for v in V if (e['first_chapter'], e['first_verse']) <= v <= (e['last_chapter'], e['last_verse'])}
        w = [r['words'] for r in json.load(open(H/f'work/parts/{t}.json'))['report']] if isinstance(json.load(open(H/f'work/parts/{t}.json')), dict) and 'report' in json.load(open(H/f'work/parts/{t}.json')) else []
        c = dict(verses=len(V), notes=len(new), commented=len(m), before=sum(bool(who[v]) for v in V), after=sum(bool(who[v]) or v in m for v in V), first=sum(not who[v] for v in m), second=sum(who[v] and who[v] <= {x for x in who[v]} and len(who[v]) == 1 and 'george-leo-haydock' not in who[v] for v in m)); out[t] = c; T[g].update(c); print(g, t, c, 'old rows', old)
for g in T: print(g, dict(T[g]))
json.dump(out, open(H/'work/recount.json', 'w'))
