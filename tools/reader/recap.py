# 同じ音楽が2度出る所どうしを比べる
from pms import *
R=perform(movements(P+'dl_beet5/s.pdf')[int(sys.argv[1])-1]); C=defaultdict(list)
for q in R.ev: C[q.bar.no,q.uid].append((q.t-q.bar.t,int(q.m),q.d))
f=lambda n,u:sorted(C.get((n,u),[])); U=sorted({u for _,u in C})
for a in sys.argv[2:]:
    r,o=a.split('+'); x,y=map(int,r.split('-')); print(a)
    for n in range(x,y+1):
        d=[(u[0]+str(u[1]+1),[f'{t}:{m}' for t,m,_ in f(n,u) if (t,m) not in [(z[0],z[1]) for z in f(n+int(o),u)]],[f'{t}:{m}' for t,m,_ in f(n+int(o),u) if (t,m) not in [(z[0],z[1]) for z in f(n,u)]]) for u in U if [z[:2] for z in f(n,u)]!=[z[:2] for z in f(n+int(o),u)]]
        if d: print(' ',n,n+int(o),str(d)[:420])
