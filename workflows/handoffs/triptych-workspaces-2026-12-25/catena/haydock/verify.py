"""Collate every note with the OCR of the 1859 facsimile (Internet Archive, haydock-douay-rheims-catholic-bible).
A note's words are looked for as three-word runs on the page where it stands and the next one, so column and page
breaks do not matter. work/verify.json: [facsimile page, share of words confirmed, longest unconfirmed run, bracket words seen]."""
import sys; sys.dont_write_bytecode = True
import time, gzip, json, re, collections, unicodedata, pathlib
import notes, normalize
normalize.RAW = True  # the uncorrected transcription
H = pathlib.Path(__file__).resolve().parent
def W(s):
    s = re.sub(r'[Ͱ-Ͽἀ-῿]+', ' ', s); s = re.sub(r'(\w)[-¬]\s*\n\s*(\w)', r'\1\2', s)
    for a, b in (('æ', 'ae'), ('œ', 'oe'), ('Æ', 'Ae'), ('Œ', 'Oe')): s = s.replace(a, b)
    s = ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)); return re.findall(r'[a-z]+', s.lower())
def near(a, b):
    """one letter wrong, missing or extra: how this OCR usually errs"""
    if a == b: return True
    if abs(len(a)-len(b)) > 1 or min(len(a), len(b)) < 4: return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return a[i+1:] == b[i+1:] or a[i:] == b[i+1:] or a[i+1:] == b[i:]
def main():
    T = gzip.open(H/'dl/ia-loreto/st.gz').read().decode('utf-8'); PI = json.load(gzip.open(H/'dl/ia-loreto/pi.gz'))
    t0 = time.time(); c = H/'work/ocrwords.json'
    if not c.exists(): json.dump([W(T[a:b]) for a, b, *_ in PI], open(c, 'w')); print('words of the facsimile stored', time.time()-t0); return
    pg = json.load(open(c)); ix = collections.defaultdict(set)
    for p, w in enumerate(pg):
        for x in zip(w, w[1:], w[2:]): ix[x].add(p)
    N, F, X = notes.build(); q = H/'work/verify.part.json'; out = json.load(open(q)) if q.exists() else []; memo = {}
    for n in N[len(out):]:
        if time.time()-t0 > 70: json.dump(out, open(q, 'w')); print('so far', len(out), 'of', len(N)); return
        t = re.sub(r'\[\d+\]', ' ', n.text); w = W(t); vote = collections.Counter()
        for x in zip(w, w[1:], w[2:]):
            h = ix.get(x, ())
            if len(h) < 12:
                for p in h: vote[p] += 1
        if not vote: out.append([None, 0, len(w), 0]); continue
        p = max(vote, key=lambda q: vote[q]+vote.get(q+1, 0)); g = pg[p]+pg[p+1]+(pg[p+2] if p+2 < len(pg) and len(w) > 900 else [])
        pos = collections.defaultdict(list)
        for i, x in enumerate(g): pos[x].append(i)
        ok = [False]*len(w)
        for i, x in enumerate(w):
            for j in pos.get(x, ()):
                k = sum(0 <= i+d < len(w) and 0 <= j+d < len(g) and near(w[i+d], g[j+d]) for d in (-2, -1, 1, 2))
                if k >= 2 or k >= 1 and len(w) < 6: 
                    for d in (-1, 0, 1):
                        if 0 <= i+d < len(w) and 0 <= j+d < len(g) and near(w[i+d], g[j+d]): ok[i+d] = True
                    break
        run = best = 0
        for v in ok: run = 0 if v else run+1; best = max(best, run)
        out.append([p, round(sum(ok)/max(1, len(w)), 3), best, 0])
    json.dump(out, open(H/'work/verify.json', 'w')); L = [len(W(n.text)) for n in N]
    print('words', sum(L), 'confirmed', round(sum(o[1]*l for o, l in zip(out, L))/sum(L), 4))
    for t in (.95, .9, .85, .8, .7, .5): print('<', t, sum(o[1] < t for o in out), end='; ')
    print(); print('unconfirmed run >=8', sum(o[2] >= 8 for o in out))
if __name__ == '__main__': main()
