# セギディーリャ: 同じ旋律や低音を受け持つ楽器どうしと、くり返しで戻ってくる所を突き合わせる
from cseg import *
X=E(); n=bad=0
def L(p,b,top,at): return sorted((x,((max if top>0 else min)(K),) if top else tuple(sorted(K))) for q,vi,c,x,d,K,t,m in X if q==p and c==b and 'g' not in m and (at is None or x in at))
def cmp(p,a,q,b,k,tp=0,tq=0,at=None): # k=高さの差 tp,tq=1:一番上の音 -1:一番下の音 at=比べる位置
    global n,bad; n+=1
    x=[(t,tuple(i+k for i in z)) for t,z in L(p,a,tp,at)]; y=L(q,b,tq,at)
    if x!=y or not x: bad+=1; print('違う',p,a,q,b,[f'{t}:{z}' for t,z in x if (t,z) not in y],[f'{t}:{z}' for t,z in y if (t,z) not in x])
Z=(0,)
for b in range(13,25): cmp('S',b,'S',b+149,0); cmp('S',b,'S',b+69,0)
for b in range(1,5): cmp('Fl',b,'Fl',b+4,-12) if b<3 else None
for b in(1,2): cmp('Fl',b+4,'S',b+12,0); cmp('Vn1',b,'Vn1',b+4,-12); cmp('Vn2',b,'Vn2',b+4,-12); cmp('Vc',b,'Vc',b+4,-12)
for b in range(9,29): cmp('Ha',b,'Vc',b,0) if b<26 else None
for b in[26,27,28,29,95,96]: cmp('Ha',b,'Cb',b,-12)
for b in[*range(38,61),*range(68,76)]: cmp('Ha',b,'Vc',b,0,at=Z)
for b in range(82,90): cmp('Vc',b,'Cb',b,-12,-1,0) if b!=89 else None; cmp('Vc',b,'Vc',b+80,0); cmp('Vn1',b,'Vn1',b+80,0,at=(1,2)) ; cmp('Vn2',b,'Vn2',b+80,0,at=(1,2)); cmp('Va',b,'Va',b+80,0); cmp('Vn1',b-69,'Vn1',b,0); cmp('Vn2',b-69,'Vn2',b,0); cmp('Va',b-69,'Va',b,0); cmp('Vc',b-69,'Vc',b,0)
for b in range(90,94): cmp('S',b,'Vn1',b,0,at=(0,1,2)); cmp('Vn1',b,'Vn2',b,0); cmp('Vn1',b,'Va',b,-12); cmp('Va',b,'Vc',b,0); cmp('Vc',b,'Vc',b-69,0); cmp('Vc',b,'Fg',b+80,0)
for b in range(30,37): cmp('Ob',b,'Fg',b,-12); cmp('Fl',b,'Cl',b,-12)
for b in(99,100,101): cmp('Fl',b,'Cl',b,-12); cmp('Fl',b,'Fg',b,-24); cmp('Ob',b,'HnD',b,-12); cmp('Fl',b,'Fl',b-69,0); cmp('Ob',b,'Ob',b-69,0)
for i in range(4): cmp('Fl',68+i,'Cl',72+i,0); cmp('Vn1',68+i,'Vn1',72+i,0); cmp('Vc',68+i,'Vc',72+i,0); cmp('Ob',76+i,'Fg',76+i,-12); cmp('Ob',76+i,'Vn1',76+i,0,at=(2,))
for b in(97,98,181,182): cmp('Fl',b,'Vn1',b,0,at=(0,2) if b>98 else Z); cmp('Vc',b,'Fg',b,0,0,1,at=(0,2) if b>98 else Z); cmp('Vc',b,'Cb',b,-12,at=(0,2) if b>98 else Z)
for b in(120,121): cmp('Fl',b,'Ob',b,-12); cmp('Ob',b,'Cl',b,-12); cmp('Vn1',b,'Vn2',b,-12)
for b in(145,146): cmp('Fl',b,'Vn1',b,0,at=(0,4) if b==145 else Z); cmp('Vn1',b,'Va',b,-12,0,-1,at=(0,4) if b==145 else Z); cmp('Vc',b,'Cb',b,0 if b==145 else -12,at=(0,4) if b==146 else Z)
for i in range(1,8): cmp('Fl',148+i,'Fg',148+i,-12,1,1,at=(1,))if i in(6,7) else None
for b in range(174,181): cmp('Ha',b,'Fg',b,0)
for b in(166,167,168): cmp('Vc',b,'Cb',b,-12,-1,0)
print(n,'か所を比べて違い',bad)
