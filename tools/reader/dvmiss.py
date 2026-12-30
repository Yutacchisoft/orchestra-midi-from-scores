# 初版にあって打ち直し版で空の段／打ち直し版にあって初版に無さそうな段を探す
import sys,json; from collections import defaultdict,Counter; import dvw; from cmpp import load,BOT,CL
k=int(sys.argv[1]); a,z=((5,28),(29,38),(39,54),(55,80))[k-1]
names=('Fl,Ob,Cl,Fg,Hna,Hnb,Tp,Tim,Tri,Vn1,Vn2,Va,Vc,Cb' if k==3 else 'Fl,Ob,Cl,Fg,Hna,Hnb,Tp,A,Tbb,Tim,Vn1,Vn2,Va,Vc,Cb').split(',')
G=json.load(open(f'sc/dvo9_{k}_geo.json')); SY=load('dvo9',a,z,len(names)); R=dvw.written(k); E=defaultdict(list)
for n in R.ev: E[n.bar.no,n.part].append(n)
for b in range(1,len(R.B)+1):
    pg,x0,x1,T,sp=G[str(b)]; s=next(s for s in SY if s.page==pg and abs(s.G[0].t-T[0])<1)
    for i,p in enumerate(names):
        if p in('Tri',): continue
        H=[h for h in s.G[i].H if x0+.8*sp<h[0]<x1-.8*sp and h[3]>.95 and -4<=h[1]<=13 and not(h[1]==4 and h[2]==2)]; L=E.get((b,p),[])
        if not L and len(H)>=2: print(b,p,'打ち直し版は空・初版の玉',len(H),[(h[1],h[2]) for h in H][:8])
        if L and p!='Tim':
            ex={n.h.let[1]*7+n.h.let[0] for n in L}; RW={h[1] for h in s.G[i].RW if x0-.3*sp<h[0]<x1-.2*sp}
            hit=max(sum(q-BOT[c]+o in RW for q in ex) for c in(CL(p) if p not in('A',) else ['C3','C4','G']) for o in(0,7,-7)); 
            if hit<.4*len(ex): print(b,p,'ほとんど合わない',hit,'/',len(ex),'初版の玉',len(H))
