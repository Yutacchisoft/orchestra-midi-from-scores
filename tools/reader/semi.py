from carfix import *
R=fix(get()); N='C C# D D# E F F# G G# A A# B'.split()
for b in R.B:
    E=[n for n in R.ev if n.bar is b and n.part not in('Tri','BD','Cym')]
    for t in sorted({n.t for n in E}):
        S=[n for n in E if n.t<=t<n.t+n.d]; P=defaultdict(set)
        for n in S: P[n.m%12].add(n.part)
        c=[(p,(p+1)%12) for p in P if (p+1)%12 in P]
        if c: print(b.no,float(t-b.t),' '.join(f"{N[p]}{sorted(P[p])}" for p in sorted(P)))
