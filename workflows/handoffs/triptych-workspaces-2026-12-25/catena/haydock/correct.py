"""Slips of the transcriber, corrected only where the facsimile's own OCR reads the printed word.
Class A: a form found at most twice in all the notes and never in the Douay Bible, where the OCR has a common word, one or
two letters away, between the same neighbours (three of the four nearest words agree exactly). Nothing is guessed: no reading in OCR, no change.
Class B (listed, not applied): two real words differ and all six nearest neighbours agree."""
import sys; sys.dont_write_bytecode = True
import json, re, collections, pathlib, time, unicodedata
import notes, normalize
normalize.RAW = True  # the uncorrected transcription
H = pathlib.Path(__file__).resolve().parent; REPO = H.parents[3]/'spincyc/triptych'
def fold(s): return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
def dist(a, b):
    p = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j]+1, q[-1]+1, p[j-1]+(x != y)))
        p = q
    return p[-1]
def main():
    pg = json.load(open(H/'work/ocrwords.json')); V = json.load(open(H/'work/verify.json')); N, F, X = notes.build(); t0 = time.time()
    oc = collections.Counter(w for p in pg for w in p); nc = collections.Counter()
    T = []
    for n in N:
        for l in n.lines:
            ms = [m for m in re.finditer(r'[^\W\d_]+', l.text)]; T.append((n, l, ms, [fold(m[0]) for m in ms])); nc.update(T[-1][3])
    c = H/'work/drwords.json'; dr = set(json.load(open(c))) if c.exists() else set()
    for p in () if dr else (REPO/'src/sources/bibles/douay-rheims/chapters').glob('*/*.json'): dr.update(re.findall(r'[a-z]+', fold(' '.join(json.load(open(p))['verses'].values()))))
    json.dump(sorted(dr), open(c, 'w')); print('ready', round(time.time()-t0), flush=True); q = H/'work/correct.part.json'; k0, A0, B0 = json.load(open(q)) if q.exists() else (0, [], [])
    ok = {id(n): v for n, v in zip(N, V)}; A, B = A0, B0; C = {}
    for k, (n, l, ms, w) in enumerate(T[k0:], k0):
        if time.time()-t0 > 75: json.dump([k, A, B], open(q, 'w')); print('so far', k, 'of', len(T)); return
        p = ok[id(n)][0]
        if p is None: continue
        if p not in C:
            g = pg[p]+(pg[p+1] if p+1 < len(pg) else []); ps = collections.defaultdict(list)
            for i, x in enumerate(g): ps[x].append(i)
            if len(C) > 6: C.clear()
            C[p] = g, ps, set(zip(g, g[1:]))
        g, ps, two = C[p]
        for i, x in enumerate(w):
            if len(x) < 3 or any('Ͱ' <= c <= '῿' for c in x): continue
            if (i and (w[i-1], x) in two) or (i+1 < len(w) and (x, w[i+1]) in two): continue
            odd = nc[x] <= 2 and x not in dr; nb = [d for d in (-3, -2, -1, 1, 2, 3) if 0 <= i+d < len(w)]
            if len(nb) < 3: continue
            d0 = -1 if i else 1
            for j0 in ps.get(w[i+d0], ()):
                j = j0-d0
                if not 0 <= j < len(g) or g[j] == x: continue
                y = g[j]; hit = [d for d in nb if 0 <= j+d < len(g) and g[j+d] == w[i+d]]
                if len(y) < 3 or dist(x, y) > (2 if len(x) > 5 else 1): continue
                if odd and nc[y] >= 5 and oc[y] >= 5 and sum(d in hit for d in (-2, -1, 1, 2)) >= min(3, len([d for d in nb if abs(d) < 3])): A.append([l.src if hasattr(l, 'src') else '', n.file, l.n, ms[i].start(), ms[i][0], y, p]); break
                if not odd and nc[y] >= 5 and len(hit) == len(nb) == 6: B.append([n.file, l.n, ms[i].start(), ms[i][0], y, p, ' '.join(w[max(0, i-3):i+4])]); break
    json.dump([A, B], open(H/'work/correct.json', 'w')); print('A', len(A), 'B', len(B), 'words', sum(nc.values()), round(time.time()-t0))
    print('odd words', sum(c for x, c in nc.items() if c <= 2 and x not in dr))
    import random; random.seed(1859)
    for a in random.sample(A, min(60, len(A))): print(a[4], '->', a[5], end='; ')
    print()
    for a in random.sample(B, min(60, len(B))): print(a[3], '->', a[4], '|', a[6])
if __name__ == '__main__': main()
