# 怒りの日: どの音も、別の段の楽器がその時に同じ名前の音を鳴らしているかを全部の音で確かめ、低音と旋律の重なりを別に突き合わせる
from vdies import *
EV=[x for x in E() if 'g' not in x[7]]
def grp(p): return PART.get(p,p)
n=0; BAD=[]
by=defaultdict(list)
for p,vi,b,x,d,K_,t,m in EV:
    for k in K_: by[b].append((x,d,grp(p),k%12,k,p))
FAM={'Picc':'Fl','Cb':'Vc'} # 段が同じ・いつも同じ譜を弾く組は、別の楽器と数えない
for b in sorted(by):
    for x,d,g,c,k,p in sorted(set(by[b])):
        n+=1
        if not any(c==c2 and x2<=x<x2+d2 and FAM.get(g2,g2)!=FAM.get(g,g) for x2,d2,g2,c2,k2,p2 in by[b]): BAD.append((b,float(x),p,k))
def L(p,b,top=0,at=None):
    D=defaultdict(set)
    for q_,vi,c_,x,d,K_,t,m in EV:
        if q_==p and c_==b and (at is None or x in at): D[x]|=set(K_)
    return [(x,(max(K_) if top>0 else min(K_),) if top else tuple(sorted(K_))) for x,K_ in sorted(D.items())]
m_=bad=0
def cmp(p,q_,b,k,tp=0,tq=0,at=None):
    global m_,bad; m_+=1; x=[(t,tuple(i+k for i in z)) for t,z in L(p,b,tp,at)]; y=L(q_,b,tq,at)
    if x!=y or not x: bad+=1; print('違う',p,q_,b,x,y)
B4=(0,2,4,6)
for b in(3,4,13,14): cmp('Vn2','Vc',b,-12,-1,-1,at=(1,2,3,4,5,6,7)); cmp('Cb','Vc',b,12,-1,-1,at=(1,2,3,4,5,6,7)); cmp('T','B',b,-12); cmp('Tb','T',b,0,1,0,at=(4,Q(15,2)) if b in(3,13) else (0,Q(7,2),4,6)); cmp('Of','B',b,0,at=(4,Q(15,2)) if b in(3,13) else None)
for b in(5,6,7,8,15,16,17,18): cmp('Ob2','S2',b,0); cmp('Ob2','Cl2',b,0); cmp('Fg','A2',b,0); cmp('HnE2','HnC2',b,0); cmp('HnE2','Fg',b,0); cmp('HnE','HnC',b,0); cmp('Cl','Ob',b,0)
for b in(21,22,23,24,25,26,27,28):
    cmp('Fl','Cl',b,-12 if b not in(23,27) else 0,1,1,at=None if b not in(24,28) else [1+Q(i,4) for i in range(21)]) ; cmp('Fg','Of',b,0 if b not in(21,22,25,26) else 0,-1,0,at=(0,4,6) if b in(23,27) else (0,)) 
    cmp('Fg','Vc',b,0,-1,-1,at=(6,)) if b not in(24,28) else None; cmp('Tb','Fg',b,0,1,1,at=(2,6) if b not in(24,28) else (0,6))
for b in(29,30): cmp('Fg','B',b,0); cmp('Vc','B',b,0,at=B4 if 0 else (0,4,6)); cmp('Vn2','T',b,0,at=(0,) if b==29 else (0,4,6))
for b in(31,33,35): cmp('S','Fl',b,12,0,1); cmp('Cl','Ob',b,0); cmp('HnE','S',b,12); cmp('Tp','S',b,-12,-1,0) if 0 else cmp('S','Tp',b,-12,0,-1); cmp('B','Vc',b,0,at=(0,4,6)); cmp('B','Of',b,-12); cmp('B','Fg',b,0,0,-1); cmp('B','Tb',b,0,0,-1); cmp('S','Fg',b,-12,0,1)
for b in(32,34,36): cmp('Fl','Cl',b,-12); cmp('Fg','Tb',b,0,1 if 0 else 1,1,at=(2,3,4,5,6)); cmp('Fg','Of',b,0,-1,0,at=(2,3,4,5,6)) if b!=99 else None; cmp('Vc','B',b,0 if b==99 else (12 if b==32 else 12),at=(0,)) if 0 else None; cmp('Vn1','S',b,0,1,0,at=(0,)); cmp('Vn2','Va',b,0,1,1,at=(3,4)) if 0 else None
for b in(40,41,42,43,44): cmp('Va','Ob2',b,0) if b!=44 else cmp('Va','Ob2',b,0,at=(0,2,4)); cmp('Cl','Vn1',b,0,at=None if b!=44 else (0,2,4)); cmp('Fg','Vc',b,0); cmp('Vn1','B',b,0 if b!=44 else 0,-1,0) if b in(43,) and 0 else None
for b in(46,48,50,52): cmp('Fl','S',b,-12); cmp('Ob','S',b,0) if b!=52 else cmp('Ob','S',b,0); cmp('Cl','S',b,0); cmp('HnC','T',b,0) if b!=52 else cmp('HnC','T',b,0,-1 if 0 else 0) if 0 else None; cmp('Tb','T',b,0); cmp('Fg','T',b,0); cmp('Vc','T',b,0,at=(0,4,6)); cmp('Vn1','S',b,-12,at=(0,4,6)); cmp('Ob2','Cl2',b,0)
for b in(47,49,51): cmp('Ob','Cl',b,0); cmp('Fl','Ob',b,-12); cmp('Ob2','Cl2',b,0); cmp('Tb','Fg',b,0,1,1); cmp('Vn1','S',b,-12,at=(0,4)); cmp('Vc','T',b,0,at=(0,4)); cmp('HnE','HnC',b,-0 if 0 else 0,at=(6,)) if b!=51 else None; cmp('Tp','Ob',b,0,at=[Q(i,2) for i in range(10,16)])
for b in(54,56,58,60): cmp('Vn1','A',b,0,at=(0,4,6)); cmp('Vc','B',b,0,at=(0,4,6))
for b in(55,57,59,61): cmp('Vn1','A',b,0,at=(0,4)); cmp('Vc','B',b,0,at=(0,4)); 
for b in(55,57): cmp('Vn2','T',b,0,at=(0,4))
for b in(59,61): cmp('Va','T',b,0,at=(0,4))
for b in range(74,89): cmp('Fg','Va',b,12); cmp('Va','Cb',b,-12); cmp('Cl','Va',b,0); cmp('Fl','Ob',b,0); cmp('Ob','HnE' if b<82 else 'HnC',b,-12)
if __name__=='__main__':
    print(m_,'組の小節を突き合わせて違い',bad); print(n,'音のうち、ほかの楽器に同じ名前の音が無いもの',len(BAD))
    o=defaultdict(list)
    for b,x,p,k in BAD: o[b,p].append(f'{x:g}:{k}')
    for z,l in o.items(): print(*z,' '.join(l[:16]))
