# 第九 第2〜4楽章で共通: 2つの版の違いを、印刷譜で決めたとおりに版1へ当てる
import json,os
from nin1 import *
from hunfix import Fix
from ninfix1 import mm
HERE=os.path.dirname(os.path.abspath(__file__))
class Arb:
    def __init__(s,k,auto,eye,custom,known=()):
        s.k=k; s.R,s.S=rd(1,k),rd(2,k); s.F=Fix(s.R); s.puts=defaultdict(set); W={}
        for q,z in json.load(open(os.path.join(HERE,auto))).items(): b,v=q.split(' '); W[int(b),v]=z
        E={}
        for z,L in eye.items():
            for w in L.split():
                b,v=re.match(r'(\d+)(\w+)$',w).groups()
                for q in(['Tp1','Tp2'] if v=='Tp' else [v]): assert (int(b),q) not in E,w; E[int(b),q]=z
        left=sorted(q for q,z in W.items() if not z and q not in E and q not in custom)
        if left: print('決めていない所',left)
        W.update(E)
        for (b,v),z in sorted(W.items()):
            if z==2 and (b,v) not in custom: s.take(b,v)
        for (b,v),L in custom.items():
            old={n.t-n.bar.t:n for n in s.g(s.R,b,v)}; s.put(b,v,L,old.items())
    def g(s,R,b,v): return sorted((n for n in R.ev if n.bar.no==b and n.v==v),key=lambda n:(n.t,n.m))
    def put(s,b,v,E,like=()):
        F=s.F; u=s.R.uid[v]; s.puts[v].add(b); F.drop(b,u); N=F.add(b,u,E); lk=dict(like)
        for n in N:
            n.v=v; m=lk.get(n.t-n.bar.t)
            if m: n.tr,n.alt,n.leg,n.gr,n.after,n.trl=m.tr,m.alt,m.leg,list(m.gr),list(m.after),m.trl
        F.bars.add(b); return N
    def take(s,b,v):
        a,z=s.g(s.R,b,v),s.g(s.S,b,v); s.F.bars.add(b); s.F.n+=1
        if [n.t for n in a]==[n.t for n in z] and [n.d for n in a]==[n.d for n in z]:
            for n,m in zip(a,z): s.F.setm(n,m.m) if n.m!=m.m else None
            return
        o=defaultdict(list)
        for n in z: o[n.t-n.bar.t,n.d].append(n)
        s.put(b,v,[(t,d,[n.m for n in L],L[0].art) for (t,d),L in sorted(o.items())],[(t,L[0]) for (t,d),L in sorted(o.items())])
    def dur(s,b,V,T,d):
        for v in V.split():
            L=[n for n in s.g(s.R,b,v) if n.t-n.bar.t==T]; assert L,(b,v,T)
            for n in L: n.d=Q(d)
        s.F.bars.add(b); s.F.n+=1
    def dy(s,b,V,t,k,old=None):
        for v in V.split(): s.F.dyn(b,s.R.uid[v],Q(t),k,old)
    def retie(s): # 書きかえた小節で切れたつなぎ(タイ)を、別の版のとおりにつなぎ直す。高さが変わって合わなくなったものは外す
        R,S=s.R,s.S; I={}; c=[0,0]; O={}
        for n in R.ev: I.setdefault((n.v,n.t,n.m),n)
        for n in R.ev:
            if n.tie is not None and (n.tie.m!=n.m or n.tie.t!=n.t+n.d or I.get((n.v,n.tie.t,n.m)) is None): n.tie=None; c[1]+=1; O[n.bar.no,n.v]='外す'
            elif n.tie is not None and not any(n.tie is q for q in (I[n.v,n.tie.t,n.m],)): n.tie=I[n.v,n.tie.t,n.m]
        for m in S.ev:
            if m.tie is None: continue
            n=I.get((m.v,R.B[m.bar.no-1].t+m.t-m.bar.t,m.m)); z=I.get((m.v,R.B[m.tie.bar.no-1].t+m.tie.t-m.tie.bar.t,m.m))
            if n and z and n is not z and n.tie is None and n.t+n.d==z.t and {m.bar.no,m.tie.bar.no}&s.puts.get(m.v,set()): n.tie=z; c[0]+=1; O[n.bar.no,n.v]='つなぐ'
        s.tied=c,O
    def check(s): # 小節をはみ出す音・同じ声部で重なる音
        R=s.R; O={}; ix=defaultdict(list)
        for n in R.ev: ix[n.bar.no,n.v].append(n)
        for (b,v),L in ix.items():
            for n in L:
                if n.t+n.d>n.bar.t+n.bar.len: print('はみ出し',b,v,n.t-n.bar.t,n.d)
            on=sorted({n.t for n in L})
            for t,t2 in zip(on,on[1:]):
                x=max(n.t+n.d for n in L if n.t==t)
                if x>t2: O.setdefault((b,v),[]).append((str(t-L[0].bar.t),str(x-t2)))
        print('重なり',O)
    def durdiff(s):
        a,b=[{(n.bar.no,n.v,n.t-n.bar.t,n.m):n for n in R.ev} for R in(s.R,s.S)]; D=defaultdict(list)
        for k in sorted(set(a)&set(b)):
            if a[k].d!=b[k].d: D[k[:2]].append(f'{k[2]}:{a[k].d}/{b[k].d}')
        print('長さの違い',len(D)); [print(' ',k,' '.join(x)) for k,x in D.items()]
