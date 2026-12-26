"""Two exclusions, both by script: notes that only repeat a published Challoner note, and bare cross-references."""
import sys; sys.dont_write_bytecode = True
import re, tomllib, pathlib, collections, difflib, yaml, json
REPO = pathlib.Path('.'); HERE = pathlib.Path(__file__).resolve().parent
def ch():
    """published Challoner notes: [(token, c, v1, v2, id, text)], cached"""
    c = HERE/'work/challoner.json'
    if c.exists(): return json.loads(c.read_text())
    out = []; L = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
    for f in sorted((REPO/'src/sources/commentary/fragment-loci').glob('*.yaml')):
        t = f.read_text()
        if 'richard-challoner' not in t: continue
        d = yaml.load(t, L); d = d.get('fragments', d) if isinstance(d, dict) else d
        for r in d:
            p = r['passage_id']
            if not p.startswith('passage.richard-challoner.'): continue
            _, a, w, e, s = p.split('.', 4); x = tomllib.loads((REPO/f'src/sources/works/{a}/{w}/editions/{e}/passages/{s}.toml').read_text())
            q = r['extent']; out.append([q['token'], q['first_chapter'], q['first_verse'], q['last_verse'], p, x['text']])
    c.write_text(json.dumps(out, ensure_ascii=False)); return out
AB = {'ch': '', 'viz': '', 'ie': 'that is', 'c': 'chap', 'v': 'ver', 's': 'st', 'ss': 'sts', 'shew': 'show', 'shewn': 'shown', 'shews': 'shows', 'shewed': 'showed', 'thro': 'through'}
def words(s):
    s = re.sub(r'\[\d+\]', '', s).replace('&c', 'etc').replace('æ', 'ae').replace('œ', 'oe'); s = re.sub(r'\bi\. ?e\.', 'ie', s)
    o = []
    for w in re.findall(r"[a-z0-9]+", re.sub(r"['’]", '', s.lower())): o += AB.get(w, w).split()
    return [re.sub('our$', 'or', w) for w in o]
CRED = re.compile(r'(?:\(?(?:A|B|C|Ch|D|E|H|J|M|P|Po|T|V|W|Wi)\.(?:,? ?&c\.)?\)? ?)+$')
def same(n, rows):
    """best published Challoner note at this verse: (id, word similarity, words that differ)"""
    tail = lambda t: words(CRED.sub('', t.replace('\n', ' ').rstrip(' —-')))
    body, after = tail(n.text[n.start:]), tail(n.text[n.start+len(n.lemma):]); best = ('', 0, 999)
    for t, c, a, b, p, x in rows:
        x = re.sub(r'^Ver\. ?\d+\.? ?', '', x)
        for mine, his in ((body, words(x)), (after, words(x.split('....', 1)[-1]))):
            m = difflib.SequenceMatcher(None, mine, his, autojunk=False); r = m.ratio()
            if r > best[1]: best = (p, r, sum(max(i2-i1, j2-j1) for o, i1, i2, j1, j2 in m.get_opcodes() if o != 'equal'))
    return best
BK = r'(?:[1-4] ?|I{1,3}V? |[1-4]\. )?(?:Gen|Ex|Exod|Lev|Num|Deut?|Jos|Josue|Judg|Ruth|K|Kings?|Reg|Par|Paral|Paralip|Esd|Tob|Judith|Est|Esther|Job|Ps|Psal|Prov|Ec|Eccl|Eccles|Cant|Wisd?|Eccli|Ecclus|Is|Isai|Isa|Jer|Jerem|Lam|Bar|Ezec?|Ezech|Dan|Os|Osee|Joel|Amos|Abd|Jon|Mic|Mich|Nah|Hab|Habac|Soph|Agg|Zac|Zach|Mal|Mac|Mach|Mat|Matt|Mark|Mar|Lu|Luke|Jo|John|Acts?|Rom|Cor|Gal|Eph|Ephes|Phil|Philip|Col|Coloss|Thess|Tim|Tit|Philem|Heb|James|Jam|Pet|Jude|Apoc|Paralipom|Machab)\.?'
REFW = re.compile(rf'\b(?:{BK})(?=[ .,;)]|$)|\b[ivxlcIVXLC]+\b\.?|\d+|\b(?:See|see|C|c|chap|Chap|Ver|v|ver|vv|Supra|supra|Infra|infra|Sup|Inf|Ibid|ibid|and|with|also|note|notes|above|below|the|on|in|of|this|place|for|ff|seq|n|S|to|v|Compare|compare|Conf|As|as|St|last|preceding|following|foregoing|chapter|verse|Matt|MATT|Annotations?|gospel|Gospel|here|again|or|more)\b\.?|&c?\.?|[\s.,;:()\[\]\-—–"“”/\'!?]+')
def crossref(n):
    b = n.text[n.start+len(n.lemma):] if n.lemma else n.text[n.start:]
    b = re.sub(r'\[\d+\]', '', b); b = CRED.sub('', b.strip()); 
    if not re.search(r'\d|\b[ivxlc]+\b|[Ss]ee\b', b) : return False
    return REFW.sub('', b).strip() == ''
if __name__ == '__main__':
    import notes
    N, F, X = notes.build(); C = ch(); by = collections.defaultdict(list)
    for r in C:
        for v in range(r[2], r[3]+1): by[(r[0], r[1], v)].append(r)
    print('published Challoner', len(C)); rep = []; near = []
    for k, n in enumerate(N):
        rows = by.get((n.tok, n.chap, n.v[0]), []) + by.get((n.tok, n.chap, n.v[0]-1), []) + by.get((n.tok, n.chap, n.v[0]+1), [])
        if not rows: continue
        p, r, d = same(n, rows)
        if r >= .8: (rep if d <= 4 and r >= .93 else near).append((k, p, round(r, 3), d))
    print('repeat', len(rep), 'near', len(near)); json.dump([rep, near], open(HERE/'work/rep.json', 'w'))
    for k, p, r, d in near[:25]: print(r, d, N[k].tok, N[k].chap, N[k].v[0], '|', N[k].text[-110:].replace('\n', '/'))
    x = [k for k, n in enumerate(N) if crossref(n)]; print('crossref', len(x)); json.dump(x, open(HERE/'work/xref.json', 'w'))
    import random; random.seed(6)
    for k in random.sample(x, min(30, len(x))): print(N[k].tok, N[k].chap, N[k].v[0], '|', N[k].text)
