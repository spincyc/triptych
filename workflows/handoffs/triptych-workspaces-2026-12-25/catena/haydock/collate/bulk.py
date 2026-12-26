"""Align every note with the OCR of the 1859 facsimile. Writes work/bulk.json: page, share of words found, longest
run of note words the OCR lacks, longest run of OCR words the note lacks (between matched neighbours)."""
import sys; sys.dont_write_bytecode=True
import pathlib; H=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(H))
import notes,gzip,json,re,collections,difflib,unicodedata
def W(s):
    s=re.sub(r'[Ͱ-Ͽἀ-῿]+',' ',s).replace('æ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    s=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',s); s=unicodedata.normalize('NFKD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.findall(r'[a-z]+',s.lower())
T=gzip.open(H/'dl/ia-loreto/st.gz').read().decode('utf-8'); PI=json.load(gzip.open(H/'dl/ia-loreto/pi.gz'))
G=[]; at=[]
for p,(a,b,*_) in enumerate(PI):
    w=W(T[a:b]); G+=w; at+=[p]*len(w)
ix=collections.defaultdict(list)
for i in range(len(G)-2): ix[(G[i],G[i+1],G[i+2])].append(i)
N,F,X=notes.build(); out=[]
for k,n in enumerate(N):
    w=W(n.text); votes=collections.Counter(); L=len(w)
    for i in range(L-2):
        h=ix.get((w[i],w[i+1],w[i+2]),())
        if len(h)<40:
            for x in h: votes[(x-i)//60]+=1
    if not votes: out.append([k,None,0,L,0]); continue
    c=max(votes,key=lambda b: votes[b]+votes.get(b+1,0)+votes.get(b-1,0)); lo=max(0,c*60-80); hi=min(len(G),c*60+L+200+L//3)
    g=G[lo:hi]; sm=difflib.SequenceMatcher(None,w,g,autojunk=False); bl=[b for b in sm.get_matching_blocks() if b.size>=2 or b.size and b.a in(0,L-1)]
    got=sum(b.size for b in bl); miss=extra=0; ex=''
    for x,y in zip(bl,bl[1:]):
        da=y.a-x.a-x.size; db=y.b-x.b-x.size; miss=max(miss,da-db)
        if db-da>extra: extra=db-da; ex=' '.join(g[x.b+x.size-3:y.b+3])
    head=bl[0].a if bl else L; tail=L-(bl[-1].a+bl[-1].size) if bl else 0
    out.append([k,at[lo+bl[0].b] if bl else None,round(got/max(L,1),3),max(miss,head,tail),extra,ex[:300]])
json.dump(out,open(H/'work/bulk.json','w'))
import statistics
sc=[o[2] for o in out]; tot=sum(len(W(N[o[0]].text)) for o in out)
print(len(out),'words',tot,'found',round(sum(o[2]*len(W(N[o[0]].text)) for o in out)/tot,4),'median',statistics.median(sc))
for t in (.95,.9,.8,.6,.4): print('<',t,sum(s<t for s in sc))
print('note run absent from OCR >=6:',sum(o[3]>=6 for o in out),' OCR run absent from note >=6:',sum(o[4]>=6 for o in out))
