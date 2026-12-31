# 小節ごとに、割り当てが前後にずれていないか調べる: barchk.py 楽章 最初 最後 段,…  (環境 MOD)
import sys,json,os; from cmpp import *
k,a,z,names=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
R=__import__(os.environ.get('MOD','nin1')).written(k); G=json.load(open(f'sc/nin_{k}_geo.json')); T={(s.page,round(g.t)):g for s in load('nin',a,z,len(names)) for g in s.G}
E=defaultdict(set)
for q in R.ev: E[q.bar.no,q.part].add(q.h.let[1]*7+q.h.let[0])
HP={}
for b,(p,l,r,tops,sp) in G.items():
    HP[int(b)]=[{h[1] for h in T[p,round(t)].RW if l-.3*sp<h[0]<r-.2*sp} for t in tops]
def sc(b,o):
    t=m=0
    for i,nm in enumerate(names):
        e=E.get((b+o,nm))
        if e and nm!='Tim': t+=len(e); m+=max(sum(1 for q in e if q-BOT[c] in HP[b][i]) for c in CL(nm))
    return round(m/t,2) if t else None
for b in sorted(HP):
    s0=sc(b,0); L={o:sc(b,o) for o in(-2,-1,1,2)}; best=max((v,o) for o,v in {**L,0:s0}.items() if v is not None) if any(v is not None for v in[*L.values(),s0]) else None
    if s0 is not None and s0<.8: print(b,'p',G[str(b)][0],s0,L,round(G[str(b)][2]-G[str(b)][1]))
