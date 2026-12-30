# 初版(Simrock 1894, IMSLP #405834)と見比べて見つけた、打ち直し版の間違いの直し
# (小節, パート, 番号(1から, 0=全員), 拍, もとの音, 正しい音)。音は MIDI の番号、None は消す
from fractions import Fraction as Q
T3=Q(1,3)
FX={
1:[(108,'Vn2',0,1,74,75),(155,'Fl',0,Q(4,3),67,66),(361,'Va',0,0,53,52)]+[(299,p,0,0,a,a-2) for p,a in(('Vn1',70),('Vn2',70),('Va',58))],
2:[(1,'Hn',1,2,57,58),(1,'Hn',2,2,57,58),(71,'Vn1',0,1,None,'+1')]+[(56,'Vn1',0,Q(17+2*i,8),69,68) for i in range(4)]+[(56,'Vn1',0,3,64,66)],
3:[(3,'Va',0,0,60,59),(179,'Fl',0,2,78,79),(185,'Fl',0,Q(3,2),78,76)]+[(b,'Vn2',0,2,78,79) for b in(56,57,58)]
  +[(b,'Va',0,t,55,m) for b0 in(99,103) for i,L in enumerate(((56,56,56),(56,56,56),(57,57,54),(59,56,56))) for b in[b0+i] for t,m in enumerate(L)],
4:[(5,'Vn1',0,Q(1,2),79,78),(12,'Cl',2,0,72,71),(33,'Vn2',0,3,75,71),(91,'Vc',0,4*T3,55,54),(91,'Vc',0,5*T3,59,57),(91,'Vc',0,Q(11,4),59,60),
   (106,'Vn1',0,2,67,71),(109,'Vn1',0,2,67,71),(218,'Vn2',0,0,71,67),(219,'Vn2',0,0,71,67),(343,'Vc',0,3,46,44),(267,'Vn2',0,0,76,None),(267,'Vn2',0,0,68,64),
   (250,'Hn',1,0,64,63),(250,'Fl',0,2,80,78),(250,'Ob',1,0,68,71),(250,'Ob',2,0,68,69),(250,'Ob',0,2,68,None)]
  +[(250,'Vn2',0,t,68,69) for t in(1,3)]+[(250,'Va',0,t,64,63) for t in(1,3)]
  +[(b,'Tp',2,t,66,65) for b in(337,338,339) for t in(1,3)]+[(187,'Ob',1,Q(i,2),m,76) for i,m in enumerate((78,76,79,78,76,79,78,76)) if m!=76],
}
# 打ち直し版に段ごと無い所。初版から書き起こした (小節, 拍, 長さ, 音(実音), 次へつなぐか)
Q4=Q(1,4); H8=Q(1,2)
BR=[(0,Q(3,4),(65,61),1),(Q(3,4),Q4,(68,65),1),(1,1,(68,65),0),(2,H8,(65,61),1),(Q(5,2),H8,(63,56),1),(3,1,(61,53),0)]
B44=[(o+t,d,m,l) for o in(0,2) for t,d,m,l in BR[:3]]
ADD={1:[(112,'Fg',0,t,d,m,l) for t,d,m,l in((0,H8,56,1),(H8,H8,59,1),(1,Q4,59,1),(Q(5,4),Q4,58,1),(Q(3,2),H8,56,0))],
 2:[(b,'Hn',i,t,d,m[i],l) for b,L in((42,BR),(43,BR),(44,B44)) for t,d,m,l in L for i in(0,1)]+[(45,'Hn',0,0,Q(3,4),65,1),(45,'Hn',0,Q(3,4),Q4,68,1),(45,'Hn',0,1,3,68,0),(45,'Hn',1,0,1,61,0)]}
def add(R,k):
    import copy
    B={b.no:b for b in R.B}
    for b,p,i,t,d,m,l in ADD.get(k,[]):
        n=copy.copy(next(n for n in R.ev if n.uid==(p,i))); n.bar=B[b]; n.t=B[b].t+t; n.d=Q(d); n.m=m; n.tie=None; n.gr=[]; n.after=[]; n.trl=None; n.art=set(); n.tr=0; n.alt=0; n.leg=bool(l); R.ev.append(n)
    if k==1: R.dyn['Fg',0].append((B[112].t,'mp')); R.dyn['Fg',0].sort()
    if k==2:
        for i in(0,1):
            R.dyn['Hn',i]+=[(B[42].t,'p')]+([(B[45].t+1,'pp')] if i==0 else []); R.dyn['Hn',i].sort(); R.hair+=[(('Hn',i),B[42].t+Q(1,2),B[42].t+3,1),(('Hn',i),B[44].t+1,B[45].t+(1 if i==0 else 0),-1)]
    print('  初版から書き足した音',len(ADD.get(k,[])))
def apply(R,k):
    add(R,k)
    n_=0; touched=[]; dele=set()
    for b,p,u,t,a,z in FX[k]:
        H=[n for n in R.ev if n.bar.no==b and n.part==p and (not u or n.uid[1]==u-1) and n.t-n.bar.t==t and (a is None or n.m==a) and id(n) not in touched]
        if not H: raise SystemExit(f'直す音が見つからない {k,b,p,u,t,a,z}')
        for n in H:
            n_+=1
            if z is None: dele.add(id(n)); continue
            n.m=n.m+1 if z=='+1' else z; touched.append(id(n))
            if k==4 and b==250 and p=='Ob': n.d=Q(4)
    by={id(n):n for n in R.ev}
    for n in R.ev: # 高さの変わった音へのタイを切る
        if n.tie is not None and (id(n.tie) in dele or n.tie.m!=n.m): print('  タイを切る',n.bar.no,n.uid); n.tie=None
    R.ev=[n for n in R.ev if id(n) not in dele]; print('  初版に合わせて直した音',n_); return R
