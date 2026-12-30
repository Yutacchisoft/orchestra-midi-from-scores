# zz.py 出力 曲:楽章:段(実):小節a-b ... その小節の系まるごと
import sys,json,os,subprocess
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18); C=[]
for a in sys.argv[2:]:
    i,k,b=a.split(':'); b0,b1=b.split('-'); g=json.load(open(f'sc/sea{i}_geo.json'))[k]; u=g[b0]; v=g.get(b1,u); q=next(iter(u.values())); r=next(iter(v.values()))
    if r[0]!=q[0] or abs(r[3]-q[3])>3*q[4]: r=q
    f=f'img/seap{i}_{q[0]}.png'
    if not os.path.exists(f): subprocess.run(['./render',f'../dl_sea{i}_print/s.pdf',f'img/seap{i}','4',str(q[0])],capture_output=True)
    sp=q[4]; m=Image.open(f).convert('L').crop((int(q[1]-9*sp),int(q[3]-6*sp),int(r[2]+2*sp),int(max(c[3] for c in u.values())+9*sp))); s=11/sp; m=m.resize((int(m.width*s),int(m.height*s))); C.append((a+' '+' '.join(u),m))
W=1900; z=Image.new('L',(W,5000),255); d=ImageDraw.Draw(z); x=y=h=0
for t,m in C:
    if x and x+m.width>W: x=0; y+=h+30; h=0
    d.text((x,y),t,0,font=ft); z.paste(m,(x,y+22)); x+=m.width+15; h=max(h,m.height)
z.crop((0,0,W,y+h+30)).save(sys.argv[1])
