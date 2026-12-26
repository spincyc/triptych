"""Pinned deliveries -> two plain texts, one printed paragraph per line. Nothing is spelled, joined or corrected.

OT: HaydockCommentary01.epub in reading order.  NT: OriginalHaydockNewTest02.rtf, Symbol-font runs as Greek letters.
Also returns, for each line, the character spans set in italics (used only to find lemmas)."""
import sys; sys.dont_write_bytecode = True
import hashlib, html, json, pathlib, re, zipfile
from html.parser import HTMLParser
import rtf
HERE = pathlib.Path(__file__).resolve().parent
PUB = HERE/'dl/johnblood-c35674e7/x/public/sitebuildercontent/sitebuilderfiles'
EPUB, RTF = PUB/'HaydockCommentary01.epub', PUB/'OriginalHaydockNewTest02.rtf'
PIN = {EPUB: '2627e0b9c04528004bdda75e24d9501821ac45977956a269f53f9dfae90404c2', RTF: 'dfe8cc30c1b9c5f003a871bf135ad6599eadc45f828471460a4281d233dc3649'}
def pinned(p):
    b = p.read_bytes(); h = hashlib.sha256(b).hexdigest()
    if PIN[p] and h != PIN[p]: raise SystemExit(f'{p}: not the pinned bytes')
    return b, h
def squeeze(chars):
    """[(char, italic)] -> text and italic spans, whitespace collapsed"""
    out = []
    for c, i in chars:
        if c.isspace():
            if out and out[-1][0] != ' ': out.append((' ', i))
        else: out.append((c, i))
    while out and out[-1][0] == ' ': out.pop()
    t = ''.join(c for c, _ in out); sp = []
    for k, (_, i) in enumerate(out):
        if i:
            if sp and sp[-1][1] == k: sp[-1][1] = k+1
            else: sp.append([k, k+1])
    return t, sp
class P(HTMLParser):
    BLOCK = {'p', 'div', 'h1', 'h2', 'h3', 'h4', 'blockquote', 'body', 'li', 'tr', 'table'}
    def __init__(s): super().__init__(convert_charrefs=True); s.out = []; s.b = []; s.i = 0; s.on = False
    def flush(s):
        t, sp = squeeze(s.b); s.b = []
        if t: s.out.append((t, sp))
    def handle_starttag(s, t, a):
        if t == 'body': s.on = True
        if t in s.BLOCK: s.flush()
        elif t == 'br': s.b.append((' ', False))
        elif t in ('i', 'em'): s.i += 1
    def handle_endtag(s, t):
        if t in s.BLOCK: s.flush()
        elif t in ('i', 'em'): s.i = max(0, s.i-1)
    def handle_data(s, d):
        if s.on: s.b += [(c, s.i > 0) for c in d]
def ot():
    raw, _ = pinned(EPUB); z = zipfile.ZipFile(EPUB); opf = z.read('content.opf').decode()
    items = {b: a for a, b in re.findall(r'<item href="([^"]+)" id="([^"]+)"', opf)}
    rows = []
    for x in re.findall(r'<itemref idref="([^"]+)"', opf):
        f = items.get(x, '')
        if 'split' not in f: continue
        p = P(); p.feed(z.read(f).decode('utf-8')); p.flush()
        rows += [(t, sp, f) for t, sp in p.out]
    a = next(k for k, r in enumerate(rows) if r[0] == 'OLD TESTAMENT'); b = next(k for k, r in enumerate(rows) if r[0] in ('NEW TESTAMENT', 'New Testament'))
    return fixed(rows[a:b], 'ot')
def nt():
    raw, _ = pinned(RTF); rows = [(t, sp, '') for t, sp in map(squeeze, rtf.paragraphs(raw.decode('cp1252'))) if t]
    a = next(k for k, r in enumerate(rows) if r[0].startswith('The additional Notes in this Edition'))
    return fixed(rows[a:], 'nt')
def fixed(rows, which):
    """corrections.json: [file, line, offset, transcriber's word, printed word, facsimile page]; italic spans follow the shift"""
    f = HERE/'corrections.json'
    if RAW or not f.exists(): return rows
    by = {}
    for w, n, a, old, new, p in json.loads(f.read_text()):
        if w == which: by.setdefault(n, []).append((a, old, new))
    for n, c in by.items():
        t, sp, src = rows[n-1]; sp = [list(x) for x in sp]
        for a, old, new in sorted(c, reverse=True):
            if t[a:a+len(old)] != old: raise SystemExit(f'{which} {n}: {old!r} is not at {a}')
            t = t[:a]+new+t[a+len(old):]; d = len(new)-len(old)
            for x in sp:
                for k in (0, 1):
                    if x[k] > a+(k == 0)*0 and x[k] >= a+len(old): x[k] += d
        rows[n-1] = (t, sp, src)
    return rows
RAW = False
if __name__ == '__main__':
    for n, f in (('ot', ot), ('nt', nt)):
        r = f(); s = '\n'.join(x[0] for x in r)+'\n'; (HERE/'work').mkdir(exist_ok=True); (HERE/f'work/{n}.txt').write_text(s)
        print(n, len(r), len(s.encode()), hashlib.sha256(s.encode()).hexdigest())
