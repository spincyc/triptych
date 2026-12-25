"""Crop each sampled note from its page image, using the OCR word boxes to find it. Stacks crops into sheets."""
import json,re,html,pathlib,sys,collections
from PIL import Image, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
H=pathlib.Path(__file__).resolve().parent.parent; P=H/'dl/ia-loreto/pages'
CUT={13:260,14:420}
S=json.load(open(H/'collate/sample.json')); W=lambda s: re.findall(r'[a-z]+',s.lower())
for i,o in enumerate(S):
    j,h=P/f"{o['page']}.jpg",P/f"{o['page']}.html"
    if not(j.exists() and h.exists() and j.stat().st_size>1e5) or (H/f'collate/c{i:02}.png').exists(): continue
    if h.stat().st_size<5000: continue
    s=h.read_text(errors='replace'); im=Image.open(j); pb=[int(x) for x in re.search(r'ocr_page.*?bbox (\d+) (\d+) (\d+) (\d+)',s,re.S).groups()]; k=im.size[0]/pb[2]
    ws=[(list(map(int,m[1].split())),W(html.unescape(re.sub('<[^>]+>','',m[2])))) for m in re.finditer(r'ocrx_word.*?bbox ([\d ]+).*?>(.*?)</span>',s,re.S)]
    f=[(b,t) for b,w in ws for t in w]; n=W(o['text']); tri=collections.Counter(zip(n,n[1:],n[2:])); hit=[x for x in range(len(f)-2) if (f[x][1],f[x+1][1],f[x+2][1]) in tri]
    if not hit: print(i,'no hit'); continue
    best=max(hit,key=lambda a: sum(a<=x<a+len(n)+10 for x in hit)); bx=[f[x][0] for x in hit if best<=x<best+len(n)+15]
    x0,y0,x1,y1=min(b[0] for b in bx),min(b[1] for b in bx),max(b[2] for b in bx),max(b[3] for b in bx)
    c=im.crop((int(max(0,x0*k-45)),int(max(0,y0*k-40)),int(min(im.size[0],x1*k+45+CUT.get(i,0))),int(min(im.size[1],y1*k+45)))).convert('L'); c.save(H/f'collate/c{i:02}.png'); print(i,o['book'],c.size)
