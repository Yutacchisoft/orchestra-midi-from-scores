from pms import *
RG={'Picc':(74,108),'Fl':(59,98),'Ob':(58,91),'CA':(52,82),'Cl':(49,96),'Fg':(34,75),'Cfg':(22,58),'Hn':(35,77),'Tp':(52,84),'Tb':(36,77),'Tu':(26,65),'Tim':(36,60),'Vn1':(55,103),'Vn2':(55,98),'Va':(48,91),'Vc':(36,84),'Cb':(24,67)}
d=sys.argv[1]
for k in map(int,sys.argv[2:]):
    R=perform(movements(P+f'dl_{d}/s.pdf')[k-1]); bad=[(n.bar.no,n.bar.page,n.uid,n.m,n.i) for n in R.ev if n.part in RG and not RG[n.part][0]<=n.m<=RG[n.part][1]]
    print(k,'音域の外',len(bad),bad[:14]); print('  順',len(R.order),R.rep[2])
    S0=[ (next(b.no for b in R.B if b.t<=t<=b.t+b.len),w) for t,w,y in R.words if re.search('tempo|rit|vivo|string|tranq|string|allegro|andante|moderato|presto|= ?\d|acc|rall|largo|lento|poco|piu|meno|mosso',w.lower())]; print('  速さ',sorted(set(S0)))
    print('  フェルマータ',sorted({next(b.no for b in R.B if b.t<=t<=b.t+b.len) for t,x,si in R.fer}))
