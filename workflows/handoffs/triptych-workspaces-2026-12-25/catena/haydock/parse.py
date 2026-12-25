"""Lines -> books, chapters and notes (structure only; no judgement)."""
import sys; sys.dont_write_bytecode = True
import re, collections
import normalize
HEAD = re.compile(r'(?:\.+ ?\d+ )?([1-4] )?([A-Z][A-Z ]+?) (\d+)$')
VER = re.compile(r'Ver\.? ?(\d+)(?: ?(?:,|-|–|&|and|to) ?(?:ver\. ?)?(\d+))*')
class Line:
    __slots__ = 'n text it src book chap kind'.split()
    def __init__(s, n, t, it, src): s.n, s.text, s.it, s.src = n, t, it, src; s.book = s.chap = s.kind = None
def lines(which):
    rows = getattr(normalize, which)(); out = []; book = chap = None
    for n, (t, it, src) in enumerate(rows, 1):
        l = Line(n, t, it, src); m = HEAD.fullmatch(t)
        if m: book, chap = ((m[1] or '')+m[2]).strip(), int(m[3]); l.kind = 'head'
        elif re.fullmatch(r'[_=—\-]{4,}', t): l.kind = 'rule'
        elif re.match(r'(?:CHAPTER [IVXLC]+\. )?\[?Ver\.? ?\d', t): l.kind = 'ver'
        elif re.match(r'\[\d+\]', t): l.kind = 'foot'
        else: l.kind = 'other'
        l.book, l.chap = book, chap; out.append(l)
    return out
if __name__ == '__main__':
    for w in ('ot', 'nt'):
        L = lines(w); c = collections.Counter(l.kind for l in L); print(w, c)
        ch = collections.OrderedDict()
        for l in L:
            if l.kind == 'head': ch.setdefault(l.book, []).append(l.chap)
        for b, v in ch.items():
            miss = sorted(set(range(1, max(v)+1))-set(v)); print(b, len(v), max(v), 'MISSING' if miss else '', miss or '', 'DUP' if len(v) != len(set(v)) else '')
        o = [l for l in L if l.kind == 'other' and l.book]
        pat = collections.Counter(re.sub(r'[IVXLC]+\.$', 'R', re.sub(r'\d+', 'N', l.text[:22])) for l in o); print(pat.most_common(25))
