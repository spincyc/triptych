"""Deterministic generator: pinned transcription of the 1859 Haydock -> stage/, one Bible book at a time.
Usage: python3 split.py (once), then python3 generate.py [Job Gen ...]   No book named: all. Unchanged files are not rewritten."""
import sys; sys.dont_write_bytecode = True
import collections, hashlib, json, pathlib, re, types
import yaml
import normalize, notes, lemma
HERE = pathlib.Path(__file__).resolve().parent; STAGE = HERE/'stage'; REPO = HERE.parents[3]/'spincyc/triptych'
W = 'george-leo-haydock.douay-rheims-with-haydock-commentary'; E = W+'.1859-dunigan-transcription'
EDDIR = 'src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary/editions/1859-dunigan-transcription'
DAY = '2026-12-23'; COMMIT = 'c35674e763ca715025650f920b2a9a7d1c6df3c4'
RAWURL = f'https://gitlab.com/johnblood/haydock/-/raw/{COMMIT}/public/sitebuildercontent/sitebuilderfiles/'
NODATE = 'Reference works put the writing at 1808–1814; no year has been accepted yet, and the 1859 title page dates only this printing.'
ORDER = 'Job 1Kings 2Kings 3Kings 4Kings 1Par 2Par 1Esd 2Esd Tob Jdt Esth Prov Eccles Cant Wis Ecclus 1Mach 2Mach'.split()
KEY = {'ot': {'B': 'Bristow', 'C': 'Calmet', 'Ch': 'Challoner', 'D': 'Du Hamel', 'E': 'Estius', 'M': 'Menochius', 'P': 'Pastorini', 'T': 'Tirinus', 'W': 'Worthington', 'Wi': 'Witham', 'H': 'Haydock, or a remark he could not trace'},
       'nt': {'A': 'additional note of this edition', 'B': 'Bristow', 'C': 'Calmet', 'Ch': 'Challoner', 'D': 'Du Hamel', 'E': 'Estius', 'J': 'Jansenius', 'M': 'Menochius', 'Po': 'Polus', 'P': 'Pastorini', 'T': 'Tirinus', 'V': 'Bible de Vence', 'W': 'Worthington', 'Wi': 'Witham'}}
# (book, chapter, printed verse) -> the verse whose words the note takes up
MOVE = {('Gen',27,30):33,('Gen',41,55):54,('Ex',14,1):2,('Lev',11,30):31,('Num',31,50):53,('Judg',3,27):26,('Judg',18,4):3,('1Kings',19,3):5,('1Par',22,6):5,('Ps',12,7):6,('Ps',17,44):34,('Ps',129,5):4,('Is',9,9):10,('Ezech',24,2):3,('John',16,29):30,('2Cor',5,12):13,('John',7,10):19}
DOUBT = {('Jos',17,17): 'The lemma “Iron” is not in verse 17, and stands in verses 16 and 18.'}
GUESS = ['If[It?]', '7.[8.?]', 'Jebarim[Jeabarim]', 'and[had]', 'xxi.[xxii.?]', '25.[l. 27-28.?]', 'There[They?]', 'xv. 5.[Heb. v. 5.?]']
TITLES = {('Ps',3): 1, ('Lam',1): 1}
NAMES = {}
def q(s): return json.dumps(s, ensure_ascii=False)
def tidy(s):
    """the transcriber's typing conventions -> the printed signs; drops the footnote signs and the transcriber's bracketed doubts"""
    s = re.sub(r'(?<=\S)\[\d+\]', '', s)
    for g in GUESS: s = s.replace(g, g[:g.index('[')])
    s = re.sub(r'\s*(?:-{3,}|—)\s*', '—', s); return re.sub(r' {2,}', ' ', s).strip()
def credits(text, w):
    K = KEY[w]; alt = '|'.join(sorted(K, key=len, reverse=True)); out = collections.OrderedDict(); bare = 0
    for s in re.split(r'—|\n+', text):
        s = s.strip()
        if not s: continue
        m = re.search(rf'(?:^|(?<=[\s(]))((?:(?:{alt})\.(?:,? ?&c\.)?[\s,]*)+)\)?\.?$', s); hit = re.findall(rf'({alt})\.', m[1]) if m else []
        at = [(m.start(1)+x.start(), x[1]) for x in re.finditer(rf'({alt})\.', m[1])] if m else []
        for x in re.finditer(rf'\(((?:(?:{alt})\.[\s,]*(?:&c\.)?)+)\)', s): at += [(x.start(1)+y.start(), y[1]) for y in re.finditer(rf'({alt})\.', x[1])]
        # a credit in the middle, followed by a reference: "M. Jud. xix." (but "C. xix." is a chapter)
        at += [(x.start(1), x[1]) for x in re.finditer(rf'(?<=[.!?,"”)] )({alt})\. (?=(?:[1-4] )?[A-Z][a-z]*\. ?[ivxlc]+\.|v\. \d)', s)]
        for _, k in sorted(at): out[k] = 1
        bare += not hit
    return list(out), bare
def credline(text, w):
    c, bare = credits(text, w)
    if not c: return 'The note prints no credit from the edition’s key.'
    return 'Credits printed: '+'; '.join(f'“{k}.” {KEY[w][k]}' for k in c)+'.'+(' Part of the note has no closing credit.' if bare else '')
def manifest(name, art, sha, locus, ctx, segs, paras, note, seen):
    st = ['cataloged', 'acquired']+(['inspected'] if seen else [])+['verified']; ln = []
    for n, _ in segs:
        if ln and n <= ln[-1][1]+1: ln[-1][1] = max(n, ln[-1][1])
        else: ln.append([n, n])
    o = ['schema = 2', 'record_type = "passage"', f'id = "passage.{E}.{name}"', f'edition_id = "edition.{E}"', f'artifact_id = "{art}"', f'artifact_sha256 = "{sha}"',
         f'locus = {q(locus)}', f'states = {q(st)}', f'context = {q(ctx)}', f'physical_line_ranges = {json.dumps(ln)}', f'verified_on = "{DAY}"', f'text = {q((chr(10)*2).join(paras))}']
    if note: o.append(f'notes = {q(note)}')
    return '\n'.join(o+['transcription_segments = [']+[f'  {{ line = {n}, text = {q(s)} }},' for n, s in segs]+[']', ''])
def put(p, s):
    b = s if isinstance(s, bytes) else s.encode()
    if p.exists() and p.read_bytes() == b: return 0
    p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b); return 1
dump = lambda x: yaml.dump(x, Dumper=yaml.CSafeDumper, sort_keys=False, allow_unicode=True, width=120)
fields = lambda d: '\n'.join(f'{k} = {q(v) if not isinstance(v, bool) else str(v).lower()}' for k, v in d.items())+'\n'
PB = 'Published in New York in 1859; public domain in the United States. The compiler died in 1849. The file is a letter-for-letter transcription, in which its transcriber claims no right.'
PROV = f'Fetched {DAY} from the public GitLab archive of johnblood/haydock at commit {COMMIT}. Neither the repository, the site nor the file states a licence or claims a right in the transcription. No model supplied source wording.'
EDITION = dict(schema=1, record_type='edition', id=f'edition.{E}', work_id=f'work.{W}', title='The notes of Haydock’s Catholic Family Bible and Commentary, 1859, in a letter-for-letter transcription', language='en',
    publication='New York: Edward Dunigan and Brother, 1859; transcribed by “Todd” for haydock1859.tripod.com, now johnblood.gitlab.io/haydock (Git commit '+COMMIT[:8]+')', date='1859',
    notes='The notes are a compilation. The Old Testament key reads: B. Bristow, C. Calmet, Ch. Challoner, D. Du Hamel, E. Estius, M. Menochius, P. Pastorini or Walmesley, T. Tirinus, W. Worthington, Wi. Witham; Haydock’s “original observations, or such, at least, as he could not easily trace to their real authors”, are marked H. The New Testament key adds A. for the additional notes of this edition, J. Jansenius, Po. Polus and V. Bible de Vence. Every initial is kept where it is printed, and each passage names those it carries. The website’s own page text is not used: it expands abbreviations and rewrites credits. The e-book gives the better Old Testament and the original-text file the better New Testament when each is compared with the OCR of the 1859 facsimile. Greek is in Latin letters in the Old Testament and without accents in the New.')
def source(w, corr):
    """one Testament's plain text and its two artifact records; returns artifact id, sha256 and lines"""
    path = {'ot': normalize.EPUB, 'nt': normalize.RTF}[w]; mt, nm = {'ot': ('application/epub+zip', 'epub'), 'nt': ('application/rtf', 'rtf')}[w]; f = HERE/f'work/{w}.lines.json'
    key = hashlib.sha256(b''.join((HERE/x).read_bytes() for x in ('normalize.py', 'rtf.py', 'corrections.json'))+repr((GUESS, mt)).encode()).hexdigest()
    have = json.loads(f.read_text()) if f.exists() else [None]
    if have[0] != key:
        have = [key, ['' if t.startswith(("Transcriber's Note:", 'Modern Psalms 1 thru')) else tidy(t) for t, _, _ in getattr(normalize, w)()]]; f.write_text(json.dumps(have, ensure_ascii=False))
    body = have[1]; data = ('\n'.join(body)+'\n').encode(); sha = hashlib.sha256(data).hexdigest(); slug = f'{ {"ot": "old", "nt": "new"}[w]}-testament-notes-{sha[:8]}'; aid = f'artifact.{E}.{slug}'
    b, h = normalize.pinned(path); did = f'artifact.{E}.{nm}-delivery-{h[:8]}'; common = dict(schema=1, record_type='artifact', edition_id=f'edition.{E}', retrieved=DAY, rights_jurisdiction='United States', provenance=PROV)
    ed = STAGE/EDDIR; nc = sum(c[0] == w for c in corr)
    put(ed/'artifacts'/f'{nm}-delivery-{h[:8]}'/'artifact.toml', fields({**common, 'id': did, 'artifact_type': nm if nm == 'epub' else 'digital-text', 'media_type': mt, 'storage': 'restricted', 'rights_status': 'restricted',
        'rights_basis': 'The delivery adds the transcriber’s own front matter and formatting, for which no grant is stated. The historical text has its own public-domain basis in the retained derivative.', 'source_url': RAWURL+path.name, 'sha256': h, 'byte_size': len(b), 'indexable': False}))
    put(ed/'artifacts'/slug/'source.txt', data)
    put(ed/'artifacts'/slug/'artifact.toml', fields({**common, 'id': aid, 'artifact_type': 'normalized-text', 'media_type': 'text/plain', 'storage': 'tracked', 'rights_status': 'public-domain', 'rights_basis': PB, 'sha256': sha, 'byte_size': len(data),
        'path': f'{EDDIR}/artifacts/{slug}/source.txt', 'indexable': True, 'encoding': 'utf-8', 'derived_from': did,
        'transformation': f'One printed paragraph to a line, in reading order. Typed “---” becomes the printed dash, footnote signs are dropped from the notes, and the transcriber’s own remarks are left out. {nc} slips of the transcriber are corrected, each only where the facsimile of the 1859 edition, read by OCR or by eye, has the printed word in the same place; every one is stated in its passage.'}))
    for x in (ed/'artifacts').iterdir():
        if x.name.startswith(slug[:3]) and x.name != slug: [y.unlink() for y in x.iterdir()]; x.rmdir()
    return aid, sha, body
def one(tok, src, cl, rep, xref, seen, loose):
    """every record of one book, written out before the next book is opened"""
    NS = [types.SimpleNamespace(**d) for d in json.loads((HERE/f'work/books/{tok}.json').read_text())]; w = NS[0].file; aid, sha, body = src
    rows, held, report, hr, used, moved, names, wrote = [], [], [], [], collections.Counter(), set(), set(), 0
    D = STAGE/EDDIR/'passages'
    def emit(ch, v, extra, lines, first, label, lem, k=None, note=()):
        nonlocal wrote
        a, b = v; base = f'{tok.lower()}-{ch}-{a}'+(f'-{b}' if b != a else ''); used[base] += 1; name = base if used[base] == 1 else f'{base}-n{used[base]}'; segs = []
        for i, (n, t) in enumerate(lines):
            s = tidy(t[first:] if i == 0 else t)
            if s not in body[n-1]: raise SystemExit(f'{tok} {ch}:{a}: not an exact piece of line {n}')
            segs.append((n, s))
        paras = [s for _, s in segs]; vv = f'{ch}:{a}'+(f'–{b}' if b != a else ''); note = list(note)
        for n, s in segs: note += [f'The transcription has “{o}”; “{z}” is the reading of the 1859 facsimile, leaf {p}.' for o, z, p in cl[w, n] if z in s]
        names.add(name+'.toml'); wrote += put(D/f'{name}.toml', manifest(name, aid, sha, f'{tok}.{ch}.{a}'+(f'-{b}' if b != a else ''), f'{tok} {vv}, printed under “{label}”. '+credline('\n'.join(paras), w), segs, paras, ' '.join(note), k in seen))
        ext = lambda x, y: dict(token=tok, first_chapter=ch, first_verse=x, last_chapter=ch, last_verse=y)
        row = dict(passage_id=f'passage.{E}.{name}', work_id=f'work.{W}', work_alias=dict(author='George Leo Haydock', work="Haydock's Catholic Bible Commentary"), numbering='vulgate', extent=ext(a, b))
        if extra: row['additional_extents'] = [ext(extra, extra)]
        row['basis'] = f'1859 edition, notes on {tok} {ch}, “{label}”. '+lem; row['composition_date_unestablished'] = NODATE; rows.append((ch, a, len(rows), row))
        report.append(dict(k=k, name=name, tok=tok, ch=ch, v=[a, b], extra=extra, words=sum(len(p.split()) for p in paras), chars=sum(map(len, paras)), first=paras[0][:80]))
    for n in NS:
        t = '\n'.join(x for _, x in n.lines); key = (tok, n.chap, n.v[0]); where = f'{tok} {n.chap}:{n.v[0]}'
        if n.k in rep: held.append((where, 'repeat', rep[n.k])); continue
        if n.k in xref: held.append((where, 'cross-reference', t)); continue
        if '[]' in t: held.append((where, 'unreadable', t[:120])); continue
        if key in DOUBT: held.append((where, 'verse in doubt', DOUBT[key])); continue
        v = n.v; note = []; lab = n.label.strip('[]').rstrip('. '); n.lines = [types.SimpleNamespace(n=a, text=x) for a, x in n.lines]
        kind, sc, *_ = lemma.check(n); lt = tidy(n.lemma).rstrip(' .,;:—')
        if key in MOVE and MOVE[key] != v[0]:
            nv = MOVE[key]; moved.add(key); v = (nv, nv); note.append(f'The edition prints “{lab}”; the words taken up are in verse {nv}.'); lem = f'The words “{lt}” are in verse {nv}, not in the verse printed.'
        elif n.lemma and sc >= .5: lem = f'The words “{lt}” open the note and stand in that verse.' if len(lt) < 90 else 'The words that open the note stand in that verse.'
        elif n.lemma: lem = f'The note opens “{lt[:90]}”; the printed number gives the verse.'
        else: lem = 'The printed number gives the verse.'
        if n.alt: note.append(f'The edition prints “{n.label.strip("[]")}”; the Vulgate number is {v[0]}.')
        if any(g in t for g in GUESS): note.append('A bracketed doubt of the transcriber is left out.')
        emit(n.chap, v, n.extra, [(l.n, l.text) for l in n.lines], n.start, lab, lem, n.k, note)
    if moved != {m for m in MOVE if m[0] == tok}: print('moves not found', tok, {m for m in MOVE if m[0] == tok}-moved)
    head = lambda t: t.upper() == t or len(t) < 60 and (notes.NAV.fullmatch(t) or t[-1] != '.'); intro = []
    for _, n, t, ch, inside in loose:
        if t.startswith(("Transcriber's Note:", 'Modern Psalms 1 thru', 'The additional Notes', 'The knowledge of many and great things')) or head(t): continue
        if inside and (tok, ch) in TITLES: emit(ch, (TITLES[tok, ch],)*2, None, [(n, t)], 0, 'title', 'The note is on the title, which the Vulgate counts in that verse.')
        elif inside: held.append((f'{tok} {ch}', 'chapter note', t[:120]))
        elif t.startswith('N.B. The Third'): held.append((f'{tok} {ch}', 'end note', t[:120]))
        else: intro.append((n, tidy(t)))
    if intro:
        name = f'{tok.lower()}-introduction'; lead = f'The edition’s introduction before the notes on {tok}. It introduces the book and takes up no verse.'
        m = manifest(name, aid, sha, f'{tok}.Introduction', lead+' '+credline('\n'.join(s for _, s in intro), w), intro, [s for _, s in intro], '', False); names.add(name+'.toml'); wrote += put(D/f'{name}.toml', m)
        hr.append(dict(passage_id=f'passage.{E}.{name}', passage_sha256=hashlib.sha256(m.encode()).hexdigest(), disposition='no-scripture-commentary', basis=lead))
    for f in D.glob(f'{tok.lower()}-*.toml'):
        if f.name not in names: f.unlink()
    wrote += put(STAGE/'append'/f'{tok}.yaml', dump([r for *_, r in sorted(rows, key=lambda x: x[:3])]))
    put(HERE/f'work/parts/{tok}.json', json.dumps([report, held, hr], ensure_ascii=False)); print(tok, len(report), 'notes', len(held), 'held', wrote, 'files written', flush=True)
def main():
    order = [n for n in dict.fromkeys(notes.TOK.values())]; want = sys.argv[1:] or order
    if set(want)-set(order): raise SystemExit(f'no such book: {set(want)-set(order)}')
    corr = json.loads((HERE/'corrections.json').read_text()); seen = set(json.loads((HERE/'inspected.json').read_text())); xref = set(json.loads((HERE/'work/xref.json').read_text())); rep = {k: p for k, p, _, _ in json.loads((HERE/'work/rep.json').read_text())[0]}
    cl = collections.defaultdict(list); loose = json.loads((HERE/'work/books/loose.json').read_text())
    for w, n, a, old, new, p in corr: cl[w, n].append((old, new, p))
    put(STAGE/EDDIR/'edition.toml', fields(EDITION)); nt = order.index('Matt')
    for w, bs in (('ot', order[:nt]), ('nt', order[nt:])):
        bs = [b for b in bs if b in want]
        if not bs: continue
        src = source(w, corr)
        for b in bs: one(b, src, cl, rep, xref, seen, loose.get(b, [])+(loose.get('none', []) if b == bs[0] and b in ('Gen', 'Matt') else []))
    R, HE, HR = [], [], []
    for b in order:
        if not (HERE/f'work/parts/{b}.json').exists(): print('not generated yet', b); continue
        r, h, x = json.loads((HERE/f'work/parts/{b}.json').read_text()); R += r; HE += h; HR += x
    put(STAGE/'append/held-passage-review.yaml', dump(HR)); put(HERE/'work/report.json', json.dumps(R, ensure_ascii=False)); put(HERE/'work/held.json', json.dumps(HE, ensure_ascii=False, indent=0))
    print(len(R), 'mapped', len(HR), 'introductions; held', dict(collections.Counter(h[1] for h in HE)))
if __name__ == '__main__': main()
