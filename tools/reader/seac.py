# 違う小節の印刷譜を切り抜いて並べる: seac.py 曲 楽章 [開始 個数]
import sys,re,json,subprocess,os
from PIL import Image,ImageDraw,ImageFont
i,k=sys.argv[1:3]; a=int(sys.argv[3]) if len(sys.argv)>3 else 0; n=int(sys.argv[4]) if len(sys.argv)>4 else 99
g=json.load(open(f'sc/sea{i}_geo.json'))[k]; L=[]
for l in open(f'rot/d{i}{k}.txt'):
    m=re.match(r"\((\d+), '(\w+)'\) (.*)",l)
    if m: L.append(m.groups())
L=L[a:a+n]; cells=[]; pg={}
ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',15)
for b,p,t in L:
    c=g.get(b,{}).get(p)
    if not c: cells.append((b,p,t,None)); continue
    q,l,r,top,sp=c
    if q not in pg:
        f=f'img/seap{i}_{q}.png'
        if not os.path.exists(f): subprocess.run(['./render',f'../dl_sea{i}_print/s.pdf',f'img/seap{i}','4',str(q)],capture_output=True)
        pg[q]=Image.open(f).convert('L')
    m=pg[q].crop((int(l-2.5*sp),int(top-5*sp),int(r+1.5*sp),int(top+9*sp))); s=10.5/sp; cells.append((b,p,t,m.resize((max(40,int(m.width*s)),int(m.height*s)))))
W=1500; z=Image.new('L',(W,3000),255); d=ImageDraw.Draw(z); x=y=0
for b,p,t,m in cells:
    A,B=t.split(' | '); w=max(m.width if m else 100,230); 
    if x+w>W: x=0; y+=200
    d.text((x,y),f'{b} {p}'+('' if m else ' 印刷なし'),0,font=ft); d.text((x+75,y),A[:44],0,font=ft); d.text((x+75,y+16),B[:44],0,font=ft)
    if m: z.paste(m,(x,y+36))
    x+=w+14
z.crop((0,0,W,y+200)).save('img/x.png'); print(len(cells),y)
