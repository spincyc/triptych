"""Fixed-seed collation sample: one note from each of 48 books, 25-90 words, located on the scan by word overlap."""
import sys; sys.dont_write_bytecode=True
import pathlib; H=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(H))
import parse,random,gzip,json,re,collections
T=gzip.open(H/'dl/ia-loreto/st.gz').read().decode('utf-8'); PI=json.load(gzip.open(H/'dl/ia-loreto/pi.gz'))
print(len(T),len(PI),PI[700])
W=lambda s: re.findall(r'[a-z]{3,}',s.lower())
pages=[W(T[a:b]) for a,b,*_ in PI]; bi=collections.defaultdict(collections.Counter)
for p,w in enumerate(pages):
    for x in zip(w,w[1:],w[2:]): bi[x][p]+=1
notes=collections.OrderedDict()
for t in ('ot','nt'):
    for l in parse.lines(t):
        if l.kind=='ver' and 25<=len(l.text.split())<=90: notes.setdefault(l.book,[]).append((t,l))
rng=random.Random(1859); books=list(notes); keep=sorted(rng.sample(range(len(books)),48)); out=[]
for i in keep:
    t,l=rng.choice(notes[books[i]]); w=W(l.text); s=collections.Counter()
    for x in zip(w,w[1:],w[2:]):
        for p in bi.get(x,()): s[p]+=1
    top=s.most_common(2); out.append(dict(book=l.book,chap=l.chap,file=t,line=l.n,text=l.text,page=top[0][0] if top else None,score=f'{top}/{len(w)-2}'))
json.dump(out,open(H/'collate/sample.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['book'],o['chap'],o['text'][:40],o['page'],o['score'])
