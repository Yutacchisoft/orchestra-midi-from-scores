# 段まるごとに重ねる: beets.py 楽章 出力 小節a-b（同じ系の中） [幅]
from pms import *
import json,subprocess,os; from PIL import Image,ImageDraw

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
    s_,c,a0=_LF[key]; k3=(key,'loc')
    if k3 not in _LF:
        X=[a+(b-a)*(i+.5)/40 for i in range(40)]; Z=[]
        for x in X:
            y=c+s_*(x-a0); y0=max(0,int(y-2*sp)); g=im.crop((max(0,int(x-2.5*sp)),y0,int(x+2.5*sp),int(y+7*sp))).point(lambda v:255 if v<128 else 0); r=[v/255 for v in g.resize((1,g.height),Image.BOX).tobytes()]; H=len(r)
            q=[(sum(r[min(H-1,max(0,int(round(y+d*sp+i*sp-y0))+o))] for i in range(5) for o in (-1,0,1)),-abs(d),d) for d in [j*.04 for j in range(-14,15)]]; Z.append(max(q)[2])
        _LF[k3]=[sorted(Z[max(0,i-2):i+3])[len(Z[max(0,i-2):i+3])//2] for i in range(40)]
    Zs=_LF[k3]; return lambda x:c+s_*(x-a0)+Zs[min(39,max(0,int((x-a)/(b-a)*40)))]*sp
def EXT(G,pg,T0):
    v=[g for g in G.values() if g[0]==pg and g[3][0]==T0]; return min(g[1] for g in v),max(g[2] for g in v)
k=int(sys.argv[1]); NM='Fl,Ob,Cl,Fg,Hn,Tp,Tim,Vn1,Vn2,Va,Vc,Cb'.split(',') if k<4 else 'Picc,Fl,Ob,Cl,Fg,Cfg,Hn,Tp,Tim,Tba,Tbt,Tbb,Vn1,Vn2,Va,Vc,Cb'.split(',')
G=json.load(open(f'sc/beet5_{k}_geo.json')); import importlib; mod=os.environ.get('MOD'); R=importlib.import_module(mod).written(k) if mod else perform(movements(P+'dl_beet5/s.pdf')[k-1])
E=defaultdict(list); A=defaultdict(list)
for q in R.ev: E[q.bar.no,q.part].append(q); A[q.bar.no].append(q)
BOT={'Fg':18,'Vc':18,'Cb':18,'Cfg':18,'Tbb':18,'Va':24,'Tba':24,'Tbt':22}
a,b=map(int,sys.argv[3].split('-')); pg=G[str(a)][0]; f=f'img/bt_{pg}.png'
if not os.path.exists(f): subprocess.run(['./render','../dl_beet5_print/s.pdf','img/bt','4',str(pg)],capture_output=True)
m=Image.open(f).convert('RGB'); g_=m.convert('L'); D=ImageDraw.Draw(m)
for n in range(a,b+1):
    _,l,r,T,sp=G[str(n)]; D.line((r,T[0]-4*sp,r,T[-1]+5*sp),fill=(0,0,255),width=3); D.text((l+10,T[0]-6*sp),str(n),fill=(0,0,255),font_size=36)
    if not A[n]: continue
    lo=min(q.x for q in A[n]); hi=A[n][0].bar.x1
    for i,nm in enumerate(NM):
        for q in E[n,nm]:
            e=q.h.let[1]*7+q.h.let[0]-BOT.get(nm,30); x=l+1.8*sp+(q.x-lo)/max(hi-lo,1)*(r-l-1.8*sp); y=LINE(g_,(pg,T[i]),T[i],sp,*EXT(G,pg,T[0]))(x)+(8-e)*sp/2; D.ellipse((x-6,y-6,x+6,y+6),fill=(255,0,0))
_,l,_,T,sp=G[str(a)]; r=G[str(b)][2]; m=m.crop((int(l-8*sp),int(T[0]-7*sp),int(r+sp),int(T[-1]+8*sp))); w=int(sys.argv[4]) if len(sys.argv)>4 else 1950; m.resize((w,int(m.height*w/m.width)),Image.LANCZOS).save(sys.argv[2])
