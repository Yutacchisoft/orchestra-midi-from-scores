# 管楽器の段の玉の高さ（五線のどこか）を、2つの版で小節ごとに比べる
from tchal import *
import json
M,R=load(); E=defaultdict(set)
for n in R.ev:
    if n.part[:2]!='Pn': E[n.bar.no,n.uid].add(n.h.let[1]*7+n.h.let[0])
MAP=json.load(open('tch_map.json')); W=[[('Fl',0)],[('Fl',1)],[('Ob',0),('Ob',1)],[('Cl',0),('Cl',1)],[('Fg',0),('Fg',1)],[('Hn',0),('Hn',1)],[('Hn',2),('Hn',3)],[('Tp',0),('Tp',1)],[('Tb',0),('Tb',1)],[('BTb',0),('Tb',0)]]
nmL=lambda q:'CDEFGAB'[q%7]+str(q//7)
a,z=map(int,sys.argv[1:3]); cnt=Counter()
for p,e,n0,nb,sc in MAP:
    if not a<=p<=z: continue
    S,sp=staves(p)
    if e!=18: print(f'p{p} 段{e} {n0}..{n0+nb-1} 一致{sc} 対象外'); continue
    if sc<.7: print(f'p{p} {n0} 一致度が低い {sc}'); continue
    g=S[e-7:e]; bl,x0=lines(g,sp); ed=[x0+6*sp]+bl
    for wi,us in enumerate(W):
        s=S[wi]; res=[]
        for j in range(nb):
            ex=set().union(*[E.get((n0+j,u),set()) for u in us]); A,B=ed[j]-.3*sp,ed[j+1]-.2*sp
            H=[h for h in s.H if A<h[0]<B]; RW=[h for h in s.RW if A<h[0]<B]; res.append((ex,H,RW))
        best=None
        for c in {'Fg':['F','T'] if 0 else ['F'],'Tb':list(BOT),'BTb':['F']}.get(us[0][0],['G']):
            bad=[];hit=0
            for j,(ex,H,RW) in enumerate(res):
                r={h[1]+BOT[c] for h in RW}; m=sorted(q for q in ex if q not in r); st={h[1]+BOT[c] for h in H if h[3]>.93}; x=sorted(q for q in st if q not in ex); hit+=len(ex)-len(m)
                if m or (x and ex): bad.append((n0+j,[nmL(q) for q in m],[nmL(q) for q in x]))
            k=(sum(len(b[1]) for b in bad)-hit,c,bad)
            if best is None or k[0]<best[0]: best=k
        for b in best[2]:
            if b[1]: print(f'p{p} {b[0]} {us[0][0]}{us[0][1]+1 if wi in(0,1,5,6) else ""} 打のみ{"/".join(b[1])} 印のみ{"/".join(b[2])}')
        cnt[us[0][0]]+=sum(len(r[0]) for r in res)
print(cnt)
