# 見比べの絵: dvsh.py 楽章 出力の頭 [小節:段 ...]（なければ候補の一覧から）。左=打ち直し版 右=初版1894
import sys,json,os,subprocess
from collections import defaultdict,OrderedDict
from PIL import Image,ImageDraw
import dvw
k=int(sys.argv[1]); out=sys.argv[2]; R=dvw.written(k); M=R.SY; G=json.load(open(f'sc/dvo9_{k}_geo.json'))
names=('Fl,Ob,Cl,Fg,Hna,Hnb,Tp,Tim,Tri,Vn1,Vn2,Va,Vc,Cb' if k==3 else 'Fl,Ob,Cl,Fg,Hna,Hnb,Tp,A,Tbb,Tim,Vn1,Vn2,Va,Vc,Cb').split(',')
BD=json.load(open(f'sc/dvo9_{k}_bad.json')); W=OrderedDict()
if len(sys.argv)>3:
    for a in sys.argv[3:]: n,p=a.split(':'); W[int(n),p]=[]
else:
    for b in BD:
        n,p,pg,x0,x1,t,sp,c,o,e,g,hx,w,s,f0,f1,at,who=b
        if p=='Tri' or not -1<=e<=9 or abs(f0-f1)>.07: continue
        W.setdefault((n,p),[]).append((e,g,at,who[0]))
print(k,'候補の小節',len(W)); st=defaultdict(set); ba={b.no:b for b in R.B}
for n in R.ev: st[n.bar.no,n.part].add((n.si,n.i))
def ren(pdf,pre,z,pp):
    pp=[p for p in sorted(pp) if not os.path.exists(f'{pre}_{p}.png')]
    ch=[pp[i::6] for i in range(6)]; P=[subprocess.Popen(['./render',pdf,pre,str(z)]+list(map(str,c)),stdout=subprocess.DEVNULL) for c in ch if c]; [p.wait() for p in P]
os.makedirs('dvimg',exist_ok=True); ren('../dl_dvo9/s.pdf','dvimg/n3',3,{ba[n].page for n,p in W}); ren('../dl_dvo9_print/s.pdf','dvimg/o',2,{G[str(n)][0] for n,p in W})
import functools
@functools.lru_cache(8)
def im(f): return Image.open(f).convert('L')
C=[]
for (n,p),L in W.items():
    b=ba[n]; a=im(f'dvimg/n3_{b.page}.png'); S=M[b.sys]; I=sorted({i for si,i in st[n,p] if si==b.sys}) or [0]; 
    q=[]
    for i in I:
        s=S.S[i]; y1=a.size[1]-(s.b-4*S.sp)*3; y0=a.size[1]-(s.b+(8)*S.sp)*3; q.append(a.crop((int(b.x0*3-6),int(y0),int(b.x1*3+6),int(y1))))
    A=Image.new('L',(max(x.size[0] for x in q),sum(x.size[1] for x in q)),255); y=0
    for x in q: A.paste(x,(0,y)); y+=x.size[1]
    pg,x0,x1,T,sp=G[str(n)]; o=im(f'dvimg/o_{pg}.png'); t=T[names.index(p)]; h=.5
    B=o.crop((int(x0*h-6),int((t-4.5*sp)*h),int(x1*h+6),int((t+8*sp)*h))); B=B.resize((int(B.size[0]*1.5),int(B.size[1]*1.5)))
    C.append((n,p,L,A,B))
wd=950; x=y=0; pages=[]; cur=Image.new('L',(wd*2,2000),255); d=ImageDraw.Draw(cur); col=0; ys=[0,0]
for n,p,L,A,B in C:
    if A.size[0]+B.size[0]+20>wd: f=(wd-20)/(A.size[0]+B.size[0]); A=A.resize((int(A.size[0]*f),int(A.size[1]*f))); B=B.resize((int(B.size[0]*f),int(B.size[1]*f)))
    h=max(A.size[1],B.size[1])+20; col=0 if ys[0]<=ys[1] else 1
    if ys[col]+h>2000: pages.append(cur); cur=Image.new('L',(wd*2,2000),255); d=ImageDraw.Draw(cur); ys=[0,0]; col=0
    y=ys[col]; X=col*wd; d.text((X+4,y+2),f'{n} {p} '+' '.join(f'{e}>{g}@{at}{w}' for e,g,at,w in L)[:120],fill=0,font_size=15); cur.paste(A,(X,y+20)); cur.paste(B,(X+A.size[0]+15,y+20)); d.line((X,y,X+wd,y),fill=120); ys[col]+=h
pages.append(cur)
for i,q in enumerate(pages): q.save(f'{out}_{i}.png')
print('絵',len(pages))
