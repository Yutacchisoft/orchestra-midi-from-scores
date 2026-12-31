# 玉が見つからなかった所のうち、説明のつかない玉が同じ小節の同じ段にある所: ninnone.py 楽章 最初 最後 段 部品
import sys,json,importlib; from cmpp import *
k,a,z,names=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','); R=importlib.import_module(sys.argv[5]).written(int(k)); G=json.load(open(f'sc/nin_{k}_geo.json')); T={(s.page,round(g.t)):g for s in load('nin',a,z,len(names)) for g in s.G}
E=defaultdict(set); [E[n.bar.no,n.part].add(n.h.let[1]*7+n.h.let[0]) for n in R.ev]; o=[]
for b,s in json.load(open('ninimg/none.json')):
    p,l,r,t,sp=G[str(b)]; g=T[p,round(t[names.index(s)])]; e=E[b,s]; H=[h for h in g.H if l+.5*sp<h[0]<r-.4*sp and h[3]>.9 and -7<=h[1]<=15]
    best=min((sum(1 for h in H if h[1] not in {q-BOT[c]+d for q in e}),(c,d)) for c in CL(s) for d in(0,7,-7) if any(True for q in e))
    if best[0]: o.append((b,s))
print('説明のつかない玉がある',len(o)); json.dump(o,open('ninimg/none2.json','w'))
