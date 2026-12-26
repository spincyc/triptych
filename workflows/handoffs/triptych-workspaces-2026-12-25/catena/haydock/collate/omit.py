import sys; sys.dont_write_bytecode=True
import pathlib; H=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(H))
import json,glob,random,collections,re
sys.argv=['x']; exec(open(H/'collate/bulk.py').read().split('T=gzip')[0])
N,F,X=notes.build(); B=json.load(open(H/'work/bulk.json'))
K=collections.Counter()
def add(s):
    w=W(s)
    for x in zip(w,w[1:]): K[x]+=1
for n in N: add(n.text)
for l in F+X: add(l.text)
R=pathlib.Path('src/sources/bibles/douay-rheims/chapters')
for f in R.glob('*/*.json'):
    for t in json.load(open(f))['verses'].values(): add(t)
for f in (H/'work/ot.txt',H/'work/nt.txt'): add(f.read_text())
res=[]
for o in B:
    if o[4]<5: continue
    w=o[5].split(); core=w[3:-3]
    if len(core)<4: continue
    run=best=0; 
    for x in zip(core,core[1:]):
        if K[x]==0 : run+=1
        else: run=0
        best=max(best,run)
    unk=sum(K[x]==0 for x in zip(core,core[1:]))/max(1,len(core)-1)
    good=[c for c in core if len(c)>2]
    res.append((unk,len(core),o[0],o[1],o[5]))
print(len(res)); c=[r for r in res if r[0]>.45 and r[1]>=6]; print('candidates',len(c))
json.dump(c,open(H/'work/omit.json','w'))
random.seed(2)
for r in random.sample(c,min(30,len(c))): n=N[r[2]]; print(f'{r[0]:.2f} {n.tok} {n.chap}:{n.v[0]} p{r[3]} | {r[4][:210]}')
