# 小節と次の小節を続けて切り抜く: ninpair.py 楽章 段の並び 出力の頭 小節:段:名札 …
import sys,json; from PIL import Image,ImageDraw
k,names,out=int(sys.argv[1]),sys.argv[2].split(','),sys.argv[3]; G=json.load(open(f'sc/nin_{k}_geo.json')); W=1540; f=.75
S=[]; C={}
def crop(b,s,b2):
    p,l,r,t,sp=G[str(b)]; r=G[str(b2)][2]
    if p not in C: C[p]=Image.open(f'ninimg/p_{p}.png').convert('L')
    a=C[p]; y=t[names.index(s)]; c=a.crop((int(l-sp),int(y-4.5*sp),int(r+.6*sp),int(y+8*sp))); return c.resize((int(c.size[0]*f),int(c.size[1]*f)))
for q in sys.argv[4:]:
    b,s,n=q.split(':'); b=int(b); e=G.get(str(b+1))
    if e and e[0]==G[str(b)][0] and e[1]>G[str(b)][1]: S.append((q,crop(b,s,b+1)))
    else:
        S.append((q,crop(b,s,b)));
        if e: S.append(('  →次',crop(b+1,s,b+1)))
rows=[]; row=[]; w=0
for q,c in S:
    if row and w+c.size[0]+8>W: rows.append(row); row=[]; w=0
    row.append((q,c)); w+=c.size[0]+8
rows.append(row); pg=0; y=0; I=Image.new('L',(W,1500),255)
for r in rows:
    h=max(c.size[1] for q,c in r)+14
    if y+h>1500: I.crop((0,0,W,y)).save(f'{out}_{pg}.png'); pg+=1; y=0; I=Image.new('L',(W,1500),255)
    x=0; d=ImageDraw.Draw(I)
    for q,c in r: d.text((x+2,y),q,fill=0); I.paste(c,(x,y+13)); x+=c.size[0]+8
    y+=h
I.crop((0,0,W,y)).save(f'{out}_{pg}.png'); print('枚',pg+1)
