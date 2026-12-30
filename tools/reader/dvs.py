# dvs.py 楽章 小節 [パート,...]: 記譜の音名（移調前）と実音を並べる
from dvp import *
nn=lambda m:'C Db D Eb E F Gb G Ab A Bb B'.split()[m%12]+str(m//12-1)
k=int(sys.argv[1]); R=load(k)
for a in sys.argv[2:]:
    r,_,ps=a.partition(':'); x=[int(v) for v in r.split('-')]
    for no in range(x[0],x[-1]+1):
        D=defaultdict(list)
        for n in R.ev:
            if n.bar.no==no and (not ps or n.part in ps.split(',')): D[n.uid].append(f"{float(n.t-n.bar.t):.3g}:{nn(n.m)}({'CDEFGAB'[n.h.let[0]]}{n.h.acc or ''}{n.h.let[1]})/{n.d}{'~' if n.tie else ''}")
        for u,v in sorted(D.items()): print(no,u[0]+str(u[1]+1),' '.join(v[:14]))
