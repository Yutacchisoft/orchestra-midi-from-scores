# 印刷譜(Breitkopf & Härtel, IMSLP #914053)と全部の段を見比べて見つけた、打ち直し版(#203696)の間違いの直し
import copy
from fractions import Fraction as Q
from hun import *
H_=Q(1,2)
def U(R,p,k=0): # 奏者の番号。k は同じ楽器の何段目か
    return sorted({n.uid for n in R.ev if n.part==p})[k]
class Fix:
    def __init__(s,R): s.R=R; s.bars=set(); s.n=0
    def get(s,b,u): return [n for n in s.R.ev if n.bar.no==b and n.uid==u]
    def at(s,b,u,t,m=None):
        L=[n for n in s.get(b,u) if n.t-n.bar.t==t and (m is None or n.m==m)]
        if not L: raise SystemExit(f'直す音が見つからない {b,u,t,m}')
        return L
    def pitch(s,b,u,t,a,z):
        for n in s.at(b,u,t,a): s.setm(n,z)
        s.bars.add(b); s.n+=1
    def setm(s,n,z): # 音の高さと、五線の上での位置（印刷譜との照合に使う）
        d=z-n.m; n.h=copy.copy(n.h); n.m=z; n.h.w+=d; n.h.nom+=d; c=[]
        for l in range(7):
            for v in(-1,0,1):
                q=n.h.nom-v-(0,2,4,5,7,9,11)[l]
                if q%12==0: c.append((v!=n.h.kk.get(l,0),v!=0,abs(v),(l,q//12-1)))
        n.h.let=min(c)[3]
    def rhythm(s,b,u,T): # 音の高さはそのままで、始まりと長さだけ直す
        L=s.get(b,u); on=sorted({n.t for n in L}); assert len(on)==len(T),(b,u,on)
        for n in L: t,d=T[on.index(n.t)]; n.t,n.d=n.bar.t+Q(t),Q(d)
        s.bars.add(b); s.n+=1
    def drop(s,b,u,f=lambda n:True):
        k={id(n) for n in s.get(b,u) if f(n)}; s.R.ev=[n for n in s.R.ev if id(n) not in k]
        for n in s.R.ev:
            if n.tie is not None and id(n.tie) in k: n.tie=None
    def add(s,b,u,E): # E: (始まり, 長さ, 音の高さ…, 記号)
        B=next(x for x in s.R.B if x.no==b); o=[]
        K=defaultdict(list) # 横の位置は、同じ拍にあるほかの段の音に合わせる
        for n in s.R.ev:
            if n.bar is B: K[n.t-B.t].append(n.x)
        K={t:sorted(x)[len(x)//2] for t,x in K.items()}; K[B.len]=B.x1
        def X(t):
            if t in K: return K[t]
            p=max((q for q in K if q<t),default=min(K)); r=min(q for q in K if q>t); return K[p]+(K[r]-K[p])*float((t-p)/(r-p)) if p<r else K[r]
        for t,d,M,art in E:
            q=min((n for n in s.R.ev if n.uid==u),key=lambda n:(abs(n.bar.no-b),n.t)); e=copy.copy(q.e); e.h=[]
            for i,m in enumerate(M):
                n=copy.copy(q); n.h=copy.copy(q.h); n.e=e; n.bar=B; n.t=B.t+Q(t); n.d=Q(d); n.tie=None; n.gr=[]; n.after=[]; n.trl=None; n.tr=0; n.alt=0; n.leg=False; n.art=set(art); n.h.y=i; n.x=X(Q(t)); s.setm(n,m); e.h.append(n.h); s.R.ev.append(n); o.append(n)
        s.bars.add(b); s.n+=1; return o
    def put(s,b,u,E): s.drop(b,u); return s.add(b,u,E)
    def dyn(s,b,u,t,k,old=None): # 強弱の記号を足す。old があれば、その小節にある old を置きかえる
        B=next(x for x in s.R.B if x.no==b); L=s.R.dyn[u]
        if old:
            c=[q for q in L if q[1]==old and B.t-Q(1,2)<=q[0]<B.t+B.len]; assert c,(b,u,old,L)
            for q in c: L.remove(q)
        if k: L.append((B.t+Q(t),k))
        L.sort(); s.bars.add(b); s.n+=1
def apply(R):
    F=Fix(R); u=lambda p,k=0:U(R,p,k); Fl1,Fl2,Cl1,Cl2,Hn1,Hn3=u('Fl'),u('Fl',1),u('Cl'),u('Cl',1),u('Hn'),u('Hn',1); Pi,Ob,Fg,Tp,Tb,BT,Ti,V1,V2,Va,Vc,Cb=map(u,'Picc Ob Fg Tp Tb BTb Tim Vn1 Vn2 Va Vc Cb'.split())
    long=[(0,Q(3,2)),(Q(3,2),H_)]
    n0=(set(F.bars),F.n)
    # ここから3行は打ち直し版の間違いではなく、読み取りの直し（32小節: くり返しの点を付点と読んだ。48小節: 5連符。86小節）
    for n in [n for n in R.ev if n.bar.no==32]:
        r=n.t-n.bar.t; n.t=n.bar.t+(Q(1) if r==Q(3,4) else r); r=n.t-n.bar.t; n.d=Q(1)-r if r<1 and r+n.d in(Q(3,4),) else n.d
    for x in(Pi,Fl1,Ob,Cl1,V1): F.rhythm(48,x,[(Q(i,5),Q(1,5)) for i in range(5)]+[(1,H_)])
    for n in F.at(86,Tb,1): n.d=H_
    for b in(32,86):
        for n in F.at(b,Hn3,H_): n.d=H_
    for n in F.at(48,Ob,0,72): n.d=Q(1)
    F.bars,F.n=n0
    for b,x in((2,Cl1),(72,Cl1),(17,Fl2),(18,Pi),(18,Fl1),(18,V2),(26,Fl1)): F.rhythm(b,x,long)
    for b in(3,73): F.rhythm(b,V1,[(0,Q(3,2)),(Q(3,2),Q(1,4)),(Q(7,4),Q(1,4))])
    for b in(4,74): F.rhythm(b,Cb,[(0,H_),(1,H_)])
    F.put(9,Tp,[(0,Q(3,2),[62],()),(Q(3,2),H_,[62],()),(Q(3,2),Q(1,4),[67],()),(Q(7,4),Q(1,4),[70],())])
    F.put(17,BT,[(0,H_,[43],()),(1,H_,[50],())]); F.put(17,Hn3,[(H_,H_,[55,58],()),(Q(3,2),H_,[55,58],())])
    a=F.at(30,Fg,1,50)[0]; a.tie=F.at(31,Fg,0,50)[0]; F.bars.add(31); F.n+=1
    for t in(H_,Q(3,2)): F.pitch(31,Hn1,t,56,57)
    for n in F.at(32,Hn1,1,67): n.d=H_
    F.bars.add(32); F.n+=1
    for b in(32,48,102):
        for n in F.at(b,Ti,0): n.tr=3
        F.bars.add(b); F.n+=1
    for n in F.at(85,Ti,0): n.tr=3
    F.dyn(31,Ti,0,'p') # 楽譜には無いが、まわりに合わせる（85小節の打ち直し版にならう）
    F.add(32,Cb,[(0,H_,[43],())])
    for b in(36,90):
        F.put(b,Hn1,[(H_,H_,[60,63],()),(Q(3,2),H_,[60,63],())])
        F.drop(b,Ob,lambda n:n.m!=75); N=F.add(b,Ob,[(Q(i,4),Q(1,4),[m],()) for i,m in enumerate((74,72,71,74))]+[(1,H_,[72],())])
        for n in N[:-1]: n.leg=True
        assert all(n.d==Q(3,2) for n in F.at(b,Ob,0,75))
    for b in(40,94): F.pitch(b,Pi,H_,94,93)
    F.dyn(51,Tp,H_,'mf','f')
    F.put(61,Cb,[(Q(i,2),H_,[m],('st',)) for i,m in enumerate((31,36,38,38))])
    F.put(65,Pi,[(Q(i,2),H_,[m],('st',)) for i,m in enumerate((95,95,96,96))]); F.dyn(65,Pi,0,'p')
    F.pitch(66,Va,1,72,71)
    for b in range(66,71):
        for x in(Hn1,Hn3):
            for n in F.get(b,x): F.setm(n,n.m-7)
        if b!=69: F.bars.add(b); F.n+=1
    for x in(Hn1,Hn3):
        for n in F.at(70,x,H_): n.tie=F.at(70,x,1,n.m)[0]
    F.pitch(70,Ob,0,71,67)
    for x in(Hn1,Hn3,Va):
        for b in(72,74): F.dyn(b,x,0,None,'sf')
        for n in F.get(74,x): n.art=set()
    for t,a,z in((0,60,63),(Q(3,2),62,65),(Q(7,4),63,67)): F.pitch(75,Cl2,t,a,z)
    F.pitch(76,Cl2,0,58,62)
    for t,a,z in((0,74,70),(Q(3,4),79,74),(1,82,79)): F.pitch(79,Fl2,t,a,z)
    for n in F.at(79,Ti,0): n.d=H_
    F.dyn(79,Ti,0,'f','mf')
    for x in(Pi,Fl1,Fl2,Ob,Cl1,Cl2,V1,V2): F.dyn(80,x,0,'ff')
    F.put(81,Vc,[(Q(i,2),H_,[m],()) for i,m in enumerate((55,60,48,60))]); F.put(82,Vc,[(Q(i,2),H_,[m],()) for i,m in enumerate((55,58,50,58))])
    F.dyn(83,Hn1,0,'p'); F.pitch(84,V2,Q(3,2),74,70); F.pitch(84,V2,Q(3,2),65,62); F.pitch(84,Vc,Q(3,2),58,53); F.pitch(85,Ob,Q(7,4),70,74)
    N=F.put(86,Hn1,[(0,1,[67],()),(1,H_,[67],()),(H_,H_,[58],()),(1,H_,[58],())]); N[0].tie=N[1]; N[2].tie=N[3]
    N=F.put(86,Tp,[(H_,H_,[62,67],()),(1,H_,[62,67],())]); N[0].tie=N[2]; N[1].tie=N[3]; F.dyn(86,Tp,1,'sf')
    F.pitch(86,Vc,0,45,43); F.pitch(86,Va,0,57,58)
    for x in(Tp,Tb): F.dyn(87,x,0,'f','ff')
    for x in(Pi,Fl1,Fl2,Ob,Cl1,Cl2,Fg,Hn1,Hn3,Tp,Tb,BT,Ti,V1,V2,Va,Vc,Cb): F.dyn(99,x,0,'ff','f')
    F.add(99,Fg,[(0,H_,[50],())])
    F.put(101,Ob,[(0,H_,[67],()),(H_,1,[62,70],('acc',)),(Q(3,2),H_,[62,70],())]); F.put(102,Ob,[(0,1,[63,72],('acc',)),(1,H_,[62,70],())])
    for x in(Fl1,Vc):
        for n in F.at(103,x,1): n.d=H_
    F.pitch(103,Cl1,1,73,74); F.pitch(103,Cl2,0,68,69); F.pitch(103,Cl2,1,68,69)
    for _,_,b,_,_ in R.grace: # 斜め線つきの小さい音: どれも次の音の1つ上（ラ→ソ）
        pass
    for b in(47,101):
        for x in(Pi,Fl1,Fl2,Ob,Cl1,Cl2,V1):
            for n in F.at(b,x,0): assert n.m%12==7; n.gr=[(n.x-5,(n.m+2,))]
    n0=(set(F.bars),F.n) # 読み取りの直し: となりの段に付いた強弱の記号を、印刷譜どおりの段へ
    F.dyn(33,Fl1,0,'ff'); F.dyn(87,Fl1,0,'ff'); F.dyn(16,V1,1,'sf'); F.dyn(17,Vc,0,'f'); F.dyn(9,Tp,0,'f')
    for b in(43,97): F.dyn(b,Fl2,0,None,'p'); F.dyn(b,Ob,H_,'p'); F.dyn(b,Hn1,H_,'p')
    F.bars,F.n=n0
    print('  直した小節',len(F.bars),sorted(F.bars),'所',F.n); return R
if __name__=='__main__':
    R=apply(load()); D=defaultdict(set)
    for n in R.ev: D[n.bar.no,n.uid].add((float(n.t-n.bar.t),float(n.d),n.m))
    us=sorted({n.uid for n in R.ev})
    for a,b,k in((1,71,8),(33,87,16),(29,83,4),(26,80,3)): # 同じ音楽がもう一度出てくる所どうしを比べる
        for i in range(k):
            for x in us:
                p,q=D.get((a+i,x),set()),D.get((b+i,x),set())
                if p!=q: print(a+i,b+i,x,'前だけ',sorted(p-q),'後だけ',sorted(q-p))
    for b in R.B: # 小節からはみ出す音・同じ奏者の重なり
        for x in us:
            for t,d,m in D.get((b.no,x),()):
                if t+d>2: print('はみ出し',b.no,x,t,d,m)
