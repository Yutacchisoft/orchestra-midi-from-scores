# 印刷に玉が見えない(青)うえに、ほかのパートと隣り合う高さでぶつかる音／1パートだけ半音違う音（経過音は除く）を挙げる
import fate,json; from fractions import Fraction as Q; from collections import defaultdict
BOT={'G':30,'F':18,'C3':24,'C4':22}
for k in 1,2,3,4:
    R=fate.written(k); O={(o[0],o[1]):o for o in json.load(open(f'sc/beeta_{k}.json'))}; D=defaultdict(list); V=defaultdict(list); out=defaultdict(set)
    for n in R.ev:
        if n.uid[0]!='Tim': D[n.bar.no].append(n); V[n.uid].append(n)
    nb={}
    for L in V.values():
        L.sort(key=lambda n:(n.t,n.m))
        for a,n,c in zip([None]+L,L,L[1:]+[None]): nb[id(n)]=[abs(n.m-q.m) for q in(a,c) if q is not None]
    for b,L in D.items():
        for n in L:
            o=O.get((b,n.uid[0])); blue=o and o[2] in BOT and n.h.let[1]*7+n.h.let[0]-BOT[o[2]] in o[3]
            S=[q for q in L if q.t<n.t+n.d and n.t<q.t+q.d and q.uid!=n.uid]; W=lambda ds:{q.uid[0] for q in S if (q.m-n.m)%12 in ds}
            same=W((0,)); h=W((1,11)); w=W((2,10)); passing=n.d<=Q(1,2) and nb[id(n)] and all(x in(1,2) for x in nb[id(n)])
            if blue and not same and len(h|w)>=1: out[b].add((n.uid[0],'青'))
            if len(h)>=2 and not same-{n.uid[0]} and not passing: out[b].add((n.uid[0],'半'))
    L=sorted((b,*q) for b,S in out.items() for q in S); print(k,len(L),' '.join(f'{b}:{p}{c}' for b,p,c in L))
