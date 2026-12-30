# アルカラの竜騎兵: 同じ旋律・伴奏が別の楽器や別の小節に出る所を突き合わせる
from cdrag import *
X=E(); n=bad=0
def L(ps,b,half=None): return sorted((x,d,k) for p,vi,c,x,d,K,t,m in X if p in ps and c==b and 'g' not in m for k in K if half is None or (x>=2)==half)
def cmp(ps,a,qs,b,k,half=None):
    global n,bad
    x=[(t,d,z+k) for t,d,z in L(ps,a,half)]; y=L(qs,b,half); n+=1
    if x!=y: bad+=1; print('違う',ps,a,qs,b,[str(i[0])+':'+str(i[2]) for i in sorted(set(x)-set(y))],[str(i[0])+':'+str(i[2]) for i in sorted(set(y)-set(x))])
ST4=('Vn1','Vn2','Va','Vc'); W=('Fl','Cl')
for a in range(28,36): cmp(ST4,a,W,a+8,12,None if a not in(28,) else True) # 弦 → 8小節後の木管（1オクターブ上）
for a in(33,34): cmp(W,a,ST4,a+8,-12)
for a,b in((46,44),(47,45),(48,46)): 
    if b!=46: cmp(ST4,b,ST4,a,0,b==44)
cmp(W,45,W,47,0); cmp(W,46,W,48,0)
for i in range(27): cmp(('Fg',),1+i,('Cl',),52+i-(0),12) if i<16 else cmp(('Fg',),1+i,('Cl',),52+i,12)
for a,b in((79,80),(79,82),(79,83),(79,84),(81,85)): cmp(('Vn1','Vn2','Va','Vc','Cb'),a,('Vn1','Vn2','Va','Vc','Cb'),b,0)
for b in(1,2,3): cmp(('Fg',),b,('Fl',),b+78,24) if b!=3 else None
for b in(5,6,7): cmp(('Fg',),b,('Ob',),b+78,12)
for i in range(6): cmp(('Vc','Cb'),21+i,('Vc','Cb'),72+i,0)
print(n,'か所を比べて違い',bad)
