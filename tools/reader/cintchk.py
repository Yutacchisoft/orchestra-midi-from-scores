# 間奏曲: 同じ旋律・伴奏が別の楽器や別の小節に出る所を突き合わせる
from cint import *
E=[e for e in ev()]
def L(p,b,vi=None): return [(str(x),str(d),tuple(K),m) for q,v,c,x,d,K,t,m in E if q==p and c==b and (vi is None or v==vi)]
def cmp(p,a,q,b,k,n=1):
    for i in range(n):
        x=[(t,d,tuple(z+k for z in K),m) for t,d,K,m in L(p,a+i)]; y=L(q,b+i); print('同じ' if x==y else '違う',p,a+i,q,b+i,k,'' if x==y else (sorted(set(x)-set(y)),sorted(set(y)-set(x))))
cmp('Fl',3,'Cl',13,-12,4); cmp('Fl',7,'Cl',17,-12,6); cmp('CA',23,'Fg',23,-12,2); cmp('CA',25,'Cl',25,12,2); cmp('Fl',27,'Cl',27,-12,2); cmp('CA',29,'Fg',29,-12,2); cmp('CA',31,'Fg',31,0,1); cmp('CA',31,'Cl',31,12,1); cmp('CA',32,'Fg',32,-12,1); cmp('CA',32,'Cl',32,0,1); cmp('CA',33,'Fg',33,-12,2); cmp('Ob',33,'CA',33,0,2)
cmp('Fl',35,'Cl',35,-12,2); cmp('Vn1',24,'Vc',24,-12,9); cmp('Vn1',36,'Va',36,-12,5); cmp('Vn1',33,'Va',34,-12,0); cmp('Vn1',34,'Va',34,-12,1); cmp('Vn1',34,'Vn1',36,12,1); cmp('Fl',13,'Fl',17,0,2)
