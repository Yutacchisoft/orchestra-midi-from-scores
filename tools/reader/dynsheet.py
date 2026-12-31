# 強弱の違う所を印刷譜から切り抜き、2つの版の記号を書き添える
import re,json,nin4; from PIL import Image,ImageDraw,ImageFont
G=json.load(open('sc/nin_4_geo.json')); ft=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',12); W=1560; f=.66; I={}
fl=lambda s:' '.join(f'{float(eval(x.split(":")[0])):.2g}:{x.split(":")[1]}' for x in s.split())
items=[]
for l in open('ninimg/dyn4.txt'):
    m=re.match(r'(\d+) 1\[(.*?)\] 2\[(.*?)\] (\S+)$',l)
    if not m: continue
    b=int(m[1]);N=nin4.names(b);S=[]
    for v in m[4].split(','):
        s=nin4.staff4(v,N)
        if s!='なし' and s not in S: S.append(s)
    for s in ([S[0],S[-1]] if len(S)>3 else S[:1]):
        p,l_,r,t,sp=G[str(b)]
        if p not in I: I[p]=Image.open(f'ninimg/p_{p}.png').convert('L')
        y=t[N.index(s)]; c=I[p].crop((int(l_-.6*sp),int(y-2.2*sp),int(r+.4*sp),int(y+8.6*sp))); c=c.resize((int(c.size[0]*f),int(c.size[1]*f)),Image.LANCZOS)
        items.append((f'{b}{s}',f'1[{fl(m[2])}] 2[{fl(m[3])}]',c))
rows=[[]];w=0
for it in items:
    x=max(it[2].size[0],int(ft.getlength(it[1])))+10
    if w+x>W and rows[-1]: rows.append([]);w=0
    rows[-1].append((*it,w)); w+=x
i=0;n=11
for k in range(0,len(rows),n):
    R=rows[k:k+n]; H=sum(max(q[2].size[1] for q in r)+34 for r in R); im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); y=0
    for r in R:
        for a,b,c,x in r: d.text((x+2,y),a,fill=0,font=ft); im.paste(c,(x,y+15)); d.text((x+2,y+15+c.size[1]),b,fill=0,font=ft)
        y+=max(q[2].size[1] for q in r)+34
    im.save(f'ninimg/dynx_{i}.png'); print(i,im.size); i+=1
