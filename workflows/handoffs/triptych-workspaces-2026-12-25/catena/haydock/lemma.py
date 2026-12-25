"""Does each note's lemma stand in the verse it is printed against?"""
import sys; sys.dont_write_bytecode = True
import json, re, math, collections, pathlib, unicodedata
B = pathlib.Path('src/sources/bibles')
WIT = ('douay-rheims', 'douay-rheims-american-1899', 'clementine-vulgate')
def toks(s):
    s = unicodedata.normalize('NFKD', s.replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'Ae')).lower(); s = ''.join(c for c in s if not unicodedata.combining(c))
    o = []
    for w in re.findall(r'[a-z]+', s.replace("'s", '').replace('’s', '').replace('j', 'i')):
        for x in ('eth', 'est', 'ing', 'ed', 'es', 's', 'e', 'y'):
            if w.endswith(x) and len(w)-len(x) >= 3: w = w[:-len(x)]; break
        o.append(w)
    return o
V, CEIL, DF, NOW = {}, {}, {}, [None]
HERE = pathlib.Path(__file__).resolve().parent
def book(t):
    """the verses of one book in the three witnesses, as word sets; replaces the book held before"""
    V.clear(); CEIL.clear(); NOW[0] = t
    for i, b in enumerate(WIT):
        for f in (B/b/'chapters'/t).glob('*.json'):
            c = int(f.stem); vs = json.loads(f.read_text())['verses']
            for v, x in vs.items(): V.setdefault((t, c, int(v)), {})[i] = set(toks(x))
            CEIL[t, c] = max(CEIL.get((t, c), 0) if i else 0, max(map(int, vs)))
def counts():
    """in how many verses each word stands, over the whole Bible; counted once, book by book, and kept"""
    f = HERE/'work/df.json'
    if not f.exists():
        c, n = collections.Counter(), 0
        for t in sorted({p.name for b in WIT for p in (B/b/'chapters').iterdir()}):
            book(t); n += len(V)
            for d in V.values(): c.update(set().union(*d.values()))
        f.write_text(json.dumps([n, c]))
    n, c = json.loads(f.read_text()); DF.update(c); return n
NV = counts(); NOW[0] = None
idf = lambda t: math.log(1+NV/(1+DF.get(t, 0)))
def score(lt, t, c, a, b):
    tot = sum(idf(x) for x in lt) or 1; best = 0
    for i in range(len(WIT)):
        bag = set().union(*[V.get((t, c, v), {}).get(i, set()) for v in range(a, b+1)])
        best = max(best, sum(idf(x) for x in lt if x in bag)/tot)
    return best
def check(n):
    if NOW[0] != n.tok: book(n.tok)
    src = n.lemma or ''
    if len(toks(src)) == 0: src = ' '.join(n.lines[0].text[n.start:].split()[:10]); kind = 'opening'
    else: kind = 'lemma'
    lt = toks(src)[:14]
    a, b = n.v; s = score(lt, n.tok, n.chap, a, b if not n.etc else b+3)
    c = CEIL.get((n.tok, n.chap), 0); alt = max(((score(lt, n.tok, n.chap, v, v), -abs(v-a), v) for v in range(1, c+1)), default=(0, 0, 0))
    return kind, round(s, 2), alt[2], round(alt[0], 2), a <= c and b <= c, src
if __name__ == '__main__':
    import notes, random
    N, F, X = notes.build(); R = [check(n) for n in N]
    for k in ('lemma', 'opening'):
        r = [x for x in R if x[0] == k]; print(k, len(r), {t: sum(x[1] < t for x in r) for t in (.01, .3, .5, .7, .999)})
    print('outside chapter', [(n.tok, n.chap, n.v, n.label) for n, x in zip(N, R) if not x[4]])
    sus = [(n, x) for n, x in zip(N, R) if x[0] == 'lemma' and x[1] < .5]; print('low', len(sus), 'with better verse elsewhere', sum(x[3] >= .8 and x[2] != n.v[0] for n, x in sus))
    near = [(n, x) for n, x in sus if x[3] >= .8 and x[2] != n.v[0]]
    for n, x in near[:60]: print(n.tok, n.chap, n.v[0], '->', x[2], x[1], x[3], '|', n.text[:80])
