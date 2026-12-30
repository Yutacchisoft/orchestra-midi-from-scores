# 楽譜データの全部の音(赤)を印刷譜の本来の位置に重ねる: beetd.py 楽章 出力 [小節:段 …]（省くと疑わしい小節すべて）
from pms import *
import json,subprocess,os; from PIL import Image,ImageDraw,ImageFont

def TOP(im,x,t,sp):
    y0=max(0,int(t-3*sp)); c=im.crop((max(0,int(x-3*sp)),y0,int(x+3*sp),int(t+8*sp))).point(lambda v:255 if v<128 else 0); r=[v/255 for v in c.resize((1,c.height),Image.BOX).tobytes()]; H=len(r)
    r=[sum(r[max(0,i-2):i+3])/5 for i in range(H)]; best=(-1,t)
    for j in range(-28,29):
        d=j*.05; v=sum(r[min(H-1,max(0,int(round(t+d*sp+i*sp-y0))))] for i in range(5))-.15*abs(d)
        if v>best[0]: best=(v,t+d*sp)
    return best[1]
_LF={}
def LINE(im,key,t,sp,a,b):
    if key not in _LF:
        X=[a+(b-a)*i/24 for i in range(1,24)]; Y=[(x,TOP(im,x,t,sp)) for x in X]; best=(9e9,0,t)
        for sl in range(-60,61):
            s_=sl*.0005
            for c0 in range(-14,15):
                c=t+c0*.1*sp; e=sum(min(abs(y-(c+s_*(x-a))),.4*sp) for x,y in Y)+abs(c0)*.02*sp
                if e<best[0]: best=(e,s_,c)
        _LF[key]=(best[1],best[2],a)
    s_,c,a0=_LF[key]; return lambda x:c+s_*(x-a0)
def EXT(G,pg,T0):
    v=[g for g in G.values() if g[0]==pg and g[3][0]==T0]; return min(g[1] for g in v),max(g[2] for g in v)
k=int(sys.argv[1]); NM='Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',') if k<4 else 'Picc,Fl,Ob,Cl,Fg,Cfg,Hn,Tp,Tim,Tba,Tbt,Tbb,Vn1,Vn2,Va,Vc,Cb'.split(',')
G=json.load(open(f'sc/beet5_{k}_geo.json')); bad=json.load(open(f'sc/beet5_{k}_bad.json')); d=defaultdict(list)
for b in bad:
    if b[13]>.94 and abs(b[15])<.06: d[b[0],b[1]].append(b)
import importlib; mod=os.environ.get('MOD'); R=importlib.import_module(mod).written(k) if mod else perform(movements(P+'dl_beet5/s.pdf')[k-1]); E=defaultdict(list); A=defaultdict(list)
for q in R.ev: E[q.bar.no,q.part].append(q); A[q.bar.no].append(q)
BOT={'G':30,'F':18,'C3':24,'C4':22}
C=[(int(a.split(':')[0]),a.split(':')[1]) for a in sys.argv[3:]] or sorted(d); ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',13); I=[]
for c in C:
    pg,l,r,T,sp=G[str(c[0])]; f=f'img/bt_{pg}.png'
    if not os.path.exists(f): subprocess.run(['./render','../dl_beet5_print/s.pdf','img/bt','4',str(pg)],capture_output=True)
    m=Image.open(f).convert('RGB'); g_=m.convert('L'); D=ImageDraw.Draw(m); t=T[NM.index(c[1])]
    L=E[c]; cl,o=(d[c][0][7],d[c][0][8]) if d.get(c) else ('F' if c[1] in('Fg','Cfg','Vc','Cb','Tbb') else 'C3' if c[1] in('Va','Tba') else 'C4' if c[1]=='Tbt' else 'G',0)
    lo=min([n.x for n in A[c[0]]]); hi=L[0].bar.x1 if L else 1; x0=l+1.8*sp
    for q in L:
        e=q.h.let[1]*7+q.h.let[0]-BOT[cl]+o; x=x0+(q.x-lo)/max(hi-lo,1)*(r-x0); y=LINE(g_,(pg,t),t,sp,*EXT(G,pg,T[0]))(x)+(8-e)*sp/2; D.ellipse((x-4,y-4,x+4,y+4),fill=(255,0,0))
    m=m.crop((int(l-1*sp),int(t-4.5*sp),int(r+1*sp),int(t+8*sp))); s=float(os.environ.get("SZ","8.5"))/sp; m=m.resize((int(m.width*s),int(m.height*s))); o=Image.new('RGB',(max(m.width,90)+8,m.height+16),(255,255,255)); o.paste(m,(0,16)); ImageDraw.Draw(o).text((1,1),f'{c[0]} {c[1]}',(0,0,200),font=ft); I.append(o)
W=1950; x=y=0; z=Image.new('RGB',(W,4000),(220,220,220))
for i in I:
    if x+i.width>W: x=0; y+=i.height+3
    z.paste(i,(x,y)); x+=i.width+3
z.crop((0,0,W,y+I[-1].height+3)).save(sys.argv[2]); print(k,len(C),y)
