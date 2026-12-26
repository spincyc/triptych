"""Printed notes with their address, lemma and credits."""
import sys; sys.dont_write_bytecode = True
import re, json, pathlib
import parse
TOK = {'GENESIS':'Gen','EXODUS':'Ex','LEVITICUS':'Lev','NUMBERS':'Num','DEUTERONOMY':'Deut','JOSUE':'Jos','JUDGES':'Judg','RUTH':'Ruth','1 KINGS':'1Kings','2 KINGS':'2Kings','3 KINGS':'3Kings','4 KINGS':'4Kings','1 PARALIPOMENON':'1Par','2 PARALIPOMENON':'2Par','1 ESDRAS':'1Esd','2 ESDRAS':'2Esd','TOBIAS':'Tob','JUDITH':'Jdt','ESTHER':'Esth','JOB':'Job','PSALM':'Ps','PROVERBS':'Prov','ECCLESIASTES':'Eccles','CANTICLE OF CANTICLES':'Cant','WISDOM':'Wis','ECCLESIASTICUS':'Ecclus','ISAIAS':'Is','JEREMIAS':'Jer','LAMENTATIONS':'Lam','BARUCH':'Bar','EZECHIEL':'Ezech','DANIEL':'Dan','OSEE':'Os','JOEL':'Joel','AMOS':'Amos','ABDIAS':'Abd','JONAS':'Jon','MICHEAS':'Mich','NAHUM':'Nah','HABACUC':'Hab','SOPHONIAS':'Soph','AGGEUS':'Agg','ZACHARIAS':'Zach','MALACHIAS':'Mal','1 MACHABEES':'1Mach','2 MACHABEES':'2Mach','MATTHEW':'Matt','MARK':'Mark','LUKE':'Luke','JOHN':'John','ACTS':'Acts','ROMANS':'Rom','1 CORINTHIANS':'1Cor','2 CORINTHIANS':'2Cor','GALATIANS':'Gal','EPHESIANS':'Eph','PHILIPPIANS':'Phil','COLOSSIANS':'Col','1 THESSALONIANS':'1Thess','2 THESSALONIANS':'2Thess','1 TIMOTHY':'1Tim','2 TIMOTHY':'2Tim','TITUS':'Tit','PHILEMON':'Philem','HEBREWS':'Heb','JAMES':'James','1 PETER':'1Pet','2 PETER':'2Pet','1 JOHN':'1John','2 JOHN':'2John','3 JOHN':'3John','JUDE':'Jude','APOCALYPSE':'Apoc'}
ROMTAIL = re.compile(r'(?:[1-4] )?[A-Z][A-Z .]*? ?[IVXLC]+\.?$|(?:PSALM|CHAPTER)\b.*|\.+ ?\d+$|\[PSALM .*|PREFACE\.$')
LAB = re.compile(r'(?:CHAPTER [IVXLC]+\. )?\[?Ver\.? ?(?P<a>\d+)(?:(?P<sep> ?[-–] ?|, ?|\. ?& ?| & | or )(?P<b>\d+))?\.?(?:,? ?&c\.?)?(?: ?\[or (?P<alt>\d+)\.?\])?\.?\]? ?(?:\[\d+\] ?)?')
MID = re.compile(r'(?<=[.)"] )Ver\. ?\d+\. (?=[A-Z])')
# the e-book's own section titles, set between the last note of a book and the next introduction
NAV = re.compile(r'(?:[1-4] )?[A-Z][a-z]+(?: \((?:[1-4] )?[A-Z][a-z]+(?: of Songs)?\))?|Canticle of Canticles \(Song of Songs\)|On the (?:Apocrypha|Prophets)|N\.B\. The Third and Fourth Book of Machabees.*')
TAIL = set()  # lines between the last note of a book and the next heading
class Note:
    def __init__(s, w, l): s.file, s.lines, s.book, s.chap = w, [l], l.book, l.chap; s.tok = TOK[l.book]; s.other = []
def build():
    out, foot, loose = [], [], []
    for w in ('ot', 'nt'):
        L = parse.lines(w); last = {b: max(l.chap for l in L if l.book == b and l.kind == 'head') for b in {l.book for l in L if l.book}}
        cur = None; infoot = False; tail = False
        for l in L:
            if l.kind == 'head': tail = False
            if not tail and l.book and l.chap == last[l.book] and l.kind in ('other', 'foot') and (NAV.fullmatch(l.text) if w == 'ot' else l.text in TOK): tail = True
            if tail: loose.append(l); TAIL.add((w, l.n)); continue
            if l.kind == 'head': cur = None; infoot = False; continue
            if l.kind == 'rule':
                infoot = w == 'nt'; continue
            if l.kind == 'ver':
                pre = re.match(r'CHAPTER [IVXLC]+\. (?=Ver)', l.text); cuts = [pre.end() if pre else 0]+[m.start() for m in MID.finditer(l.text) if m.start() > 15]+[len(l.text)]; infoot = False
                for a, z in zip(cuts, cuts[1:]):
                    x = l
                    if len(cuts) > 2 or pre:
                        x = parse.Line(l.n, l.text[a:z].rstrip(), [[max(p-a, 0), min(q, z)-a] for p, q in l.it if q > a and p < z], l.src); x.book, x.chap, x.kind = l.book, l.chap, 'ver'
                    cur = Note(w, x); out.append(cur)
                continue
            if l.kind == 'foot': foot.append(l); infoot = True; continue
            if not l.book: loose.append(l); continue
            if ROMTAIL.fullmatch(l.text): continue
            if infoot: foot.append(l); continue
            if cur is None or l.chap == last[l.book] and (l.text.isupper() or cur.other): 
                loose.append(l)
                if cur is not None: cur.other.append(l)
                continue
            cur.lines.append(l)
    for n in out:
        m = LAB.match(n.lines[0].text)
        if not m: raise SystemExit(n.lines[0].text[:80])
        a = int(m['a']); b = int(m['b']) if m['b'] else None
        n.label = re.sub(r' ?\[\d+\]', '', m[0]).strip(); n.start = m.end(); n.alt = int(m['alt']) if m['alt'] else None; sep = m['sep'] or ''
        n.v = (a, a); n.extra = None
        if b is not None:
            if '-' in sep or '–' in sep:
                if b < a: b = int(str(a)[:len(str(a))-len(str(b))]+str(b))
                n.v = (a, b)
            elif 'or' in sep: n.alt = b
            elif b == a+1: n.v = (a, b)
            else: n.extra = b
        if n.alt: n.v = (max(a, n.alt),)*2
        n.etc = '&c' in n.label
        x = n.lines[0]; t = x.text
        sp = [q for q in x.it if q[1] > n.start]
        n.lemma = t[max(sp[0][0], n.start):sp[0][1]] if sp and sp[0][0] <= n.start+2 else ''
        n.text = '\n'.join(y.text for y in n.lines)
    return out, foot, loose
if __name__ == '__main__':
    N, F, X = build(); import collections, random
    print(len(N), 'notes', len(F), 'foot lines', len(X), 'loose'); print('no lemma', sum(not n.lemma for n in N), 'multi-line', sum(len(n.lines) > 1 for n in N), 'words', sum(len(n.text.split()) for n in N))
    print(collections.Counter(n.lines[0].text[:n.start] for n in N if not re.fullmatch(r'Ver\. \d+\. ', n.lines[0].text[:n.start])).most_common(12))
    dup = collections.Counter((n.tok, n.chap, n.v) for n in N); print('same address', sum(c > 1 for c in dup.values()))
    random.seed(4)
    for l in random.sample(X, 40): print(l.n, l.book, l.chap, l.text[:90])
    print([ (n.tok,n.chap,n.v,n.extra,n.label) for n in N if n.extra][:20])
