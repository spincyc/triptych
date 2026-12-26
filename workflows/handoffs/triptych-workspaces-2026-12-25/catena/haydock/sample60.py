import sys,random,json; sys.dont_write_bytecode=True; sys.path.insert(0,'.')
import notes,lemma,generate
N,_,_=notes.build(); random.seed(73); pool=[k for k in range(len(N))]; pick=[]
while len(pick)<60:
    k=random.choice(pool); n=N[k]; r=lemma.check(n)
    if n.lemma and r[1]<.5 or k in pick: continue
    pick.append(k)
json.dump(sorted(pick),open('work/sample60.json','w'))
for k in sorted(pick):
    n=N[k]; key=(n.tok,n.chap,n.v[0]); v=generate.MOVE.get(key,n.v[0])
    t=json.load(open(generate.REPO/f'src/sources/bibles/douay-rheims/chapters/{n.tok}/{n.chap}.json'))['verses'].get(str(v),'?')
    print(f'{k} {n.tok} {n.chap}:{v} «{t[:150]}» || {generate.tidy(n.text)[:210]}')
