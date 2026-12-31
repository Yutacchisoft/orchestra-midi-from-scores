# モーツァルト 交響曲第40番: #955212 を読んだ音を、#25866 と突き合わせて違った所だけ、1880年の全集 #492601 で確かめて直す
import os; os.environ.setdefault('BADOK','1')
import copy
from mz import *
from hunfix import Fix
class F(Fix):
    def u(s,p): return s.U[p]
    def p(s,b,p,t,a,z): s.pitch(b,s.u(p),Q(t),a,z)
    def take(s,b,p): # その小節のそのパートを、#25866 の音に入れかえる
        u=s.u(p); src={'Vc':'Bs','Cb':'Bs'}.get(p,p); B=s.R.B[b-1]; B2=s.G.B[b-1]; L=[n for n in s.G.ev if n.bar.no==b and n.v==src]; ts=sorted({n.t-n.bar.t for n in L})
        G=defaultdict(list)
        for n in L:
            d=n.d
            if getattr(n,'trem',0): raise SystemExit(f'交互 {b,p}')
            G[n.t-n.bar.t,d,frozenset(n.art),n.tr,n.leg].append(n.m-(12 if p=='Cb' else 0))
        s.drop(b,u)
        for (t,d,a,tr,leg),M in sorted(G.items(),key=lambda z:(z[0][0],z[0][1],min(z[1]))):
            for n in s.add(b,u,[(t,d,sorted(M),a)]): n.v=p; n.part=p; n.tr=tr; n.leg=leg
DY={1:[(185,'Va',0,'p'),(237,'Ob',1,'p'),(241,'Cl',0,'p'),(273,'Va',0,'f'),(273,'Vn2',0,'f'),(291,'Cl',3,'p')],
2:[(45,'HnB',0,'f'),(45,'HnG',0,'f'),(106,'HnB',0,'f'),(125,'Fl',0,'p'),(125,'Fg',0,'p'),(125,'Cl',0,'p')],3:[(39,'Cl',2,'p'),(84,'Fg',0,'p')],
4:[(b,p,3,'f') for b in(7,11) for p in('Fl','Ob','Cl')]+[(279,'Ob',0,'f')]+[(292,p,0,'f') for p in('Fl','Fg','HnG','HnB')]}
def dynamics(f,k): # 片方の楽譜だけにある強弱のうち、1880年の全集にもあるもの
    for b,p,t,x in DY[k]: f.dyn(b,f.u(p),Q(t),x)
def trem(R): # 2つの音を交互にひく略した書き方を、8分音符に書き直す
    L=[n for n in R.ev if getattr(n,'trem',0)]; I={id(n) for n in L}; W=defaultdict(list)
    for n in L: W[n.bar.no,n.uid].append(n)
    R.ev=[n for n in R.ev if id(n) not in I]
    for n in R.ev:
        if n.tie is not None and id(n.tie) in I: n.tie=None
    for (b,u),X in W.items():
        ts=sorted({n.t for n in X}); assert len(ts)%2==0,(b,u,ts)
        for a,z in zip(ts[::2],ts[1::2]):
            for j in range(int((z-a)*4)):
                for n in X:
                    if n.t==(z if j%2 else a): m=copy.copy(n); m.t=a+j*Q(1,2); m.d=Q(1,2); m.alt=0; m.trem=0; m.tie=None; m.leg=False; m.tr=0; m.art=set(); R.ev.append(m)
def fixed(k,G=None):
    R=rd('A',k); f=F(R); f.G=G or rd('G',k); f.U={n.v:n.uid for n in R.ev}
    sh=lambda b,p,t,d: [f.setm(n,n.m+d) for n in f.at(b,f.u(p),Q(t))]
    if k==1:
        for b in(8,171):
            for t in('1','3/2'): f.p(b,'Va',t,72,69)
        f.p(45,'Va',0,53,57); f.p(45,'Vc',0,57,53); f.take(54,'Cl'); f.p(114,'Vn2',2,58,59)
        f.p(155,'Ob',0,83,82); f.p(155,'Ob',1,83,82); f.p(158,'Ob',1,83,82); f.p(158,'Ob',2,83,82); f.take(201,'Cl'); f.p(206,'Vn1','3/2',72,75); f.p(216,'Ob',0,82,79)
        f.p(228,'Fl','7/2',83,82); f.p(228,'Ob','7/2',71,70); f.take(228,'Fg'); f.take(229,'Fg')
        for n in f.get(245,f.u('Vn1')):
            if n.m==81: f.setm(n,80)
        for b in(262,263):
            for n in f.get(b,f.u('Cl')): f.setm(n,n.m+12)
        f.take(273,'Vn2')
        for b in range(273,277): f.take(b,'Va')
        f.p(274,'Vn2',0,63,63); f.p(282,'Vn2','7/4',68,69); f.p(282,'Vn2',2,68,69)
    if k==2:
        for n in R.ev:
            if n.v=='HnG' and n.m%12 in(4,11) and not(n.bar.no==106 and n.m==64): f.setm(n,n.m-1) # 2番ホルンの段には調号がない。変ホ長調のフラットを付ける
        for b in(95,96,97):
            for n in f.get(b,f.u('HnG')):
                if n.m==46: f.setm(n,39)
        f.p(32,'Cl','21/8',67,66); f.take(34,'Cl'); f.p(48,'Fl','3/2',81,80)
        for p in('Fl','Ob','Fg','Vn1','Vn2','Va','Vc','Cb'): f.take(53,p)
        for b in(62,69,70,75,91,92): f.take(b,'Cl')
        for t in('1/2',2): f.p(98,'Ob',t,74,77)
        for t in(1,'5/2'): f.p(98,'Ob',t,75,79)
    if k==3:
        for p in('Ob','Cl'):
            for b in range(17,24):
                for n in f.get(b,f.u(p)):
                    if n.m in(71,83,76): f.setm(n,n.m-1)
        f.take(52,'Ob'); f.p(60,'Va',0,64,67)
    if k==4:
        f.take(41,'HnB'); f.p(41,'HnB',2,61,62); f.take(41,'HnG')
        for b in(126,127,128):
            for n in f.get(b,f.u('Cl')): f.setm(n,n.m-12) if not(b==128 and n.m<80) else 0
        f.p(163,'Vn2',3,64,63); f.p(182,'Cl',0,82,81); f.p(192,'Cl',0,82,81); f.p(200,'Fg',0,58,59)
        f.put(187,f.u('Ob'),[(0,1,(74,76),()),(2,1,(73,76),())])
        for n in f.get(187,f.u('Ob')): n.v=n.part='Ob'
        f.take(215,'HnG'); f.take(239,'HnB'); f.take(279,'Ob'); f.take(302,'Vn1'); f.take(302,'Vn2')
    dynamics(f,k); trem(R)
    R.ev.sort(key=lambda n:(n.t,n.uid)); R.fx=f; return R
