# ハバネラ: 同じ旋律や伴奏を受け持つ楽器どうしを突き合わせる（2番は1番を写した所が多いので、突き合わせは1番で行う）
from chab import *
X=E(); n=bad=0
def L(p,b,top,at): return sorted((x,(max if top>0 else min)(K) if top else tuple(sorted(K))) for q,vi,c,x,d,K,t,m in X if q==p and c==b and 'g' not in m and (at is None or x in at))
def cmp(p,a,q,b,k,tp=0,tq=0,at=None): # k=高さの差 tp,tq=1:一番上の音 -1:一番下の音 at=比べる拍
    global n,bad; n+=1
    x=[(t,z+k if tp else tuple(i+k for i in z)) for t,z in L(p,a,tp,at)]; y=L(q,b,tq,at)
    x=[(t,z if isinstance(z,tuple) else (z,)) for t,z in x]; y=[(t,z if isinstance(z,tuple) else (z,)) for t,z in y]
    if x!=y or not x: bad+=1; print('違う',p,a,q,b,[f'{t}:{z}' for t,z in x if (t,z) not in y],[f'{t}:{z}' for t,z in y if (t,z) not in x])
Z=(0,2,3)
for b in range(13,20): cmp('Fl',b,'Vn1',b,0); cmp('Vn1',b-8,'Vn1',b,0); cmp('Vn2',b-8,'Vn2',b,0); cmp('Va',b-8,'Va',b,0); cmp('S',b,'Vn1',b,0,at=(2,3))
for b in range(5,12): cmp('S',b,'Vn1',b,0,at=Z)
for b in range(20,28): cmp('Fl',b,'Vn1',b,0,at=(2,3)); cmp('Fl2',b,'A',b,0,at=(2,3)); cmp('Vn1',b,'Va',b,-12,at=(2,3)); cmp('Fl',b,'Fl2',b,-12,at=(2,3)); cmp('Cl',b,'Fg',b,-12); cmp('T',b,'Fg',b,0,0,1,at=(2,3) if b not in(24,25,26) else ()) if b not in(24,25,26,27) else None; cmp('T2',b,'Fg',b,0,0,-1,at=(2,3)) if b not in(24,25,26,27) else None
for b in range(29,36): cmp('Vn1',b,'Vn2',b,0); cmp('S',b,'Vn1',b,0,at=Z); cmp('Vn1',b,'Vn1',b+16,12) if b<36 else None
for a in(36,40,52,56):
    r=(Q(3,2),2,3); cmp('Fl',a,'Vn1',a,0,at=r); cmp('Fl2',a,'Vn2',a,0,at=r) if a in(40,56) else None; cmp('Vn1',a,'Va',a,-12,at=r); cmp('Vn1',a,'A',a,-12,1,1,at=(2,3)); cmp('Vn2',a,'B',a,-24,at=r); cmp('Ob',a,'A',a,0,0,0,at=(2,3)) if a in(40,56) else None
    cmp('A',a,'Cl',a,0,0,0,at=(2,3)); cmp('A',a,'Fg',a,-12,0,0,at=(2,3)); cmp('A',a,'HnD',a,-12,0,0,at=(2,3)) if a in(36,52) else None; cmp('Vn1',a,'T',a,-24,at=(2,3)); cmp('Vn2',a+1,'B',a+1,-24,at=(0,)); cmp('Vn1',a+1,'Va',a+1,-12,at=(0,)); cmp('Fl',a+1,'Vn1',a+1,0,at=(0,))
for b in range(44,52):
    cmp('Fl',b,'Fl2',b,0); cmp('Vn1',b,'Fl',b,0,at=(2,3) if b==44 else Z); cmp('Vn2',b,'Ob',b,0,at=(2,3) if b==44 else Z); cmp('Ob',b,'Fg',b,-12); cmp('Vn1',b,'Va',b,-12,at=(2,3) if b==44 else Z); cmp('A',b,'Vn1',b,12,at=Z if b>44 else (2,3)); cmp('T',b,'Fg',b,0,at=(0,2,3) if b>44 else (2,3)); cmp('Cl',b,'A',b,0)
for b in(37,38,39,41,42): cmp('Vn1',b,'Vn2',b,0,at=(2,3)); cmp('Vn1',b,'Vn1',b+16,0,at=(2,3)); cmp('Va',b,'Va',b+16,0,at=(2,3)); cmp('S',b,'Vn1',b,0,at=(2,3)); cmp('S',b,'S',b+16,0) if b!=39 else None
print(n,'か所を比べて違い',bad)
