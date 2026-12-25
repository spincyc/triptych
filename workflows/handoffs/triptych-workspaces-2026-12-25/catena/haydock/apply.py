"""Install the staged Haydock notes into a Triptych checkout. Idempotent; refuses on any unexpected target.

usage: python3 apply.py [--root PATH] [--check] [--moved-base] [--dated] (--group A|B|AB | --books Job,1Kings,...)
Passage rows are appended to a shared file only if it still begins with the bytes this stage was built against, or, with
--moved-base, if it has changed since but holds none of these rows. --dated also writes the proposed composition date
into the work record and leaves the "unestablished" line out of the rows. Group A is Job, 1 Kings to Esther, the Wisdom
books and Machabees; group B is Deut, Judg, Apoc, Num, Jos, Ex, Bar, Gen, Lam. Each installs alone, in either order.
PROPOSAL-standing.toml is never installed by this script: the owner accepts it by hand."""
import sys; sys.dont_write_bytecode = True
import argparse, hashlib, json, os, pathlib, re, tomllib
HERE = pathlib.Path(__file__).resolve().parent; STAGE = HERE/'stage'
REPO = pathlib.Path('.')
ap = argparse.ArgumentParser(); ap.add_argument('--root', type=pathlib.Path, default=REPO)
for o in ('--check', '--moved-base', '--dated'): ap.add_argument(o, action='store_true')
ap.add_argument('--books', default=''); ap.add_argument('--group', choices=('A', 'B', 'AB'), default=''); a = ap.parse_args(); root = a.root
BASE = json.loads((HERE/'base.json').read_text()); C = 'src/sources/commentary/'
WORK = 'src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary/work.toml'
OLD = r"locus_pattern = '[1-5]?[A-Z][A-Za-z]*\.[1-9][0-9]*(?:\.[1-9][0-9]*)?(?:-[1-9][0-9]*)?'"
NEW = r"locus_pattern = '[1-5]?[A-Z][A-Za-z]*\.(?:Introduction|[1-9][0-9]*(?:\.[1-9][0-9]*)?(?:-[1-9][0-9]*)?)'"
OLDD = 'A locus is BookToken.chapter.verse."'; NEWD = 'A locus is BookToken.chapter.verse, or BookToken.Introduction for the introduction to a book."'
MARK = '\nschema: triptych-commentary-fragment-loci/v1\n'
ALIAS = "- source_library: George Leo Haydock, compiler\n  harvest: George Leo Haydock\n  reason: One person. The work record adds his office, compiler, to the name the harvest uses. Both name the priest of Ugthorpe\n    who died in 1849 and whose annotated Douay Bible is this work.\n"
GROUPS = json.loads((HERE/'groups.json').read_text()); books = [b for b in a.books.split(',') if b]+[b for g in a.group for b in GROUPS[g]]
if not books: sys.exit('name what to install: --group A, --group B, --group AB, or --books Job,Gen')
writes, copies, bad = {}, [], []  # copies: read again when written, never all held at once
known = {f.stem for f in (STAGE/'append').glob('*.yaml')}-{'held-passage-review'}
if set(books)-known: sys.exit(f'no such book: {sorted(set(books)-known)}')
low = {b.lower() for b in books}
for f in sorted((STAGE/'src').rglob('*')):
    if not f.is_file(): continue
    if low and f.parent.name == 'passages' and f.name.split('-')[0] not in low: continue
    if 'Apoc' not in books and f.parent.name.startswith(('new-testament-notes-', 'rtf-delivery-')): continue  # its text serves only Apocalypse
    rel = f.relative_to(STAGE); t = root/rel; new = f.read_bytes()
    if t.exists():
        if t.read_bytes() != new: bad.append(f'{rel}: exists with other content')
    else: copies.append((t, f))
t = root/WORK; s = t.read_text()
if s.count(NEW) == 1 and s.count(NEWD) == 1: pass
elif s.count(OLD) == 1 and s.count(OLDD) == 1: s = s.replace(OLD, NEW).replace(OLDD, NEWD)
else: bad.append(f'{WORK}: locus_pattern or description is not the one expected')
if a.dated:
    d = tomllib.loads((HERE/'PROPOSAL-date.toml').read_text()); have = tomllib.loads(s)
    if 'composed' not in have: s = s.rstrip('\n')+'\n'+''.join(f'{k} = {json.dumps(d[k], ensure_ascii=False)}\n' for k in ('composed', 'composed_basis'))
    elif have['composed'] != d['composed']: bad.append(f'{WORK}: holds another composition date')
if s != t.read_text(): writes[t] = s.encode()
t = root/(C+'fragment-loci.yaml'); s = t.read_text()
if ALIAS in s: pass
elif 'George Leo Haydock' in s: bad.append(f'{C}fragment-loci.yaml: names Haydock in another form')
elif s.count(MARK) == 1 and s.startswith('author_aliases:\n'): writes[t] = s.replace(MARK, '\n'+ALIAS.rstrip('\n')+MARK).encode()
else: bad.append(f'{C}fragment-loci.yaml: author_aliases is not where it was')
def entries(b): return re.split(r'(?m)^(?=- passage_id: )', b)[1:]
for f in sorted((STAGE/'append').glob('*.yaml')):
    held = f.stem == 'held-passage-review'; rel = C+f.name if held else C+'fragment-loci/'+f.name; new = f.read_text()
    if held and low: new = ''.join(e for e in entries(new) if e.split('\n')[0].rsplit('.', 1)[1].split('-')[0] in low)
    elif low and f.stem not in books: continue
    if a.dated and not held: new = ''.join(re.sub(r'(?m)^  composition_date_unestablished: .*\n(?:    .*\n)*', '', e) for e in entries(new))
    if not new: continue
    t = root/rel; old = t.read_bytes(); n, h = BASE[rel]; nb = new.encode()
    if nb in old: continue
    present = set(re.findall(r'(?m)^- passage_id: (\S+)$', old.decode())); ids = set(re.findall(r'(?m)^- passage_id: (\S+)$', new))
    if ids & present:
        if held and ids-present: nb = ''.join(e for e in entries(new) if e.split('\n')[0].split(': ')[1] not in present).encode()
        elif held: continue
        else: bad.append(f'{rel}: holds some of these rows in another form'); continue
    if hashlib.sha256(old[:n]).hexdigest() != h and not a.moved_base:
        bad.append(f'{rel}: no longer begins with the text this stage was built against (review, then --moved-base)'); continue
    writes[t] = (old.endswith(b'\n'), nb, len(old))
if bad: sys.exit('refused, nothing written:\n  '+'\n  '.join(bad[:40]))
def put(t, b):
    t.parent.mkdir(parents=True, exist_ok=True); tmp = t.with_name(t.name+'.tmp-haydock'); tmp.write_bytes(b); os.replace(tmp, t)
if not a.check:
    for t, f in copies: put(t, f.read_bytes())
    for t, b in writes.items():
        if isinstance(b, tuple):
            old = t.read_bytes()
            if len(old) != b[2]: sys.exit(f'{t} changed while this ran; run again')
            b = old+(b'' if b[0] else b'\n')+b[1]
        put(t, b)
n = len(writes)+len(copies); print(('would write' if a.check else 'wrote'), n, 'files' if n else 'files; already installed')
