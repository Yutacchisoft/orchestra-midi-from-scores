from star import *
import star
from fig import clash
R=get(); print('戻した記号',star.KCH)
# 使われなかった臨時記号
u=[]
for s in R.SY:
    bs=[b for b in R.B if b.S is s]
    H=[(h.x,h.y,h.acc) for b in bs for ev in b.ev for e in ev if e.kind=='n' for h in e.h]
    for g in s.gl:
        if g.k in('#','b','n') and getattr(g,'used',0)!=1 and not any(a==g.k and abs(y-g.y)<.3*s.sp and .5*s.sp<x-g.x<5.6*s.sp for x,y,a in H): u.append((s.page,g.k,round(g.x),round(g.y)))
print('どの音にも付かなかった記号',u)
R.ev=[n for n in R.ev if n.part!='Dr']
SH={'EsCl':2,'Cl1':-1,'Cl2':-1,'ACl':-5,'BCl':-8,'ASx':-5,'TSx':-8,'BSx':-12,'EsCor':2,'Cor0':-1,'Cor1':-1,'Cor2':-1,'Hn1':-4,'Hn3':-4}
c=Counter((k[0],)+tuple(sorted([k[2],k[4]])) for k in clash(R,SH)); print('食い違い',c)
N='C D♭ D E♭ E F G♭ G A♭ A B♭ B'.split(); o=defaultdict(list)
for b in R.B:
    E=[n for n in R.ev if n.bar is b]
    for n in E:
        if not any(m.part!=n.part and m.m%12==n.m%12 and max(m.t,n.t)<min(m.t+m.d,n.t+n.d) and {m.part,n.part}!={'HpL','HpR'} for m in E): o[b.no].append((n.part,str(n.t-b.t),N[n.m%12],n.m))
print('ほかに同じ音を鳴らす楽器が無い音',sum(map(len,o.values()))); 
for k,v in o.items(): print(k,v)
