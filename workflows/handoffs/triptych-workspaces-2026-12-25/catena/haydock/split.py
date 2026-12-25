"""The parsed notes, one small file per Bible book (work/books/), so that every later step holds one book at a time.
Run again only when the source, the parser or corrections.json changes."""
import sys; sys.dont_write_bytecode = True
import json, pathlib, itertools
import notes
H = pathlib.Path(__file__).resolve().parent
if __name__ == '__main__':
    N, F, X = notes.build(); D = H/'work/books'; D.mkdir(exist_ok=True); order = []
    for t, g in itertools.groupby(enumerate(N), key=lambda x: x[1].tok):
        g = list(g); order.append([t, g[0][1].file, g[0][1].lines[0].n, g[-1][1].lines[0].n])
        (D/f'{t}.json').write_text(json.dumps([dict(k=k, file=n.file, tok=n.tok, chap=n.chap, v=n.v, alt=n.alt, extra=n.extra, etc=n.etc, label=n.label, start=n.start, lemma=n.lemma, lines=[[l.n, l.text] for l in n.lines]) for k, n in g], ensure_ascii=False))
    loose = {}
    for l in X:
        w = 'ot' if l.src else 'nt'; tk = notes.TOK[l.book] if l.book else None; tail = (w, l.n) in notes.TAIL
        own = tk if tk and not tail else next((t for t, f, a, b in order if f == w and b > l.n and a > l.n), tk)
        loose.setdefault(own or 'none', []).append([w, l.n, l.text, l.chap, bool(tk and not tail)])
    (D/'loose.json').write_text(json.dumps(loose, ensure_ascii=False)); print(len(order), 'books', len(N), 'notes', sum(map(len, loose.values())), 'loose lines')
