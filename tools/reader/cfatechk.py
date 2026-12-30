# 運命の主題: 同じ旋律を受け持つ楽器どうしと、高さを変えてくり返す所を突き合わせる
from cfate import *
X=E(); n=bad=0
def L(p,b): return sorted((x,d,k,t) for q,vi,c,x,d,K,t,m in X if q==p and c==b for k in K)
def cmp(p,a,q,b,k,top=False):
    global n,bad
    x=[(t,d,z+k,y) for t,d,z,y in L(p,a)]; y=L(q,b); n+=1
    if top: x,y=x[-1:],y[-1:]
    if x!=y: bad+=1; print('違う',p,a,q,b,x,y)
for b in range(3,28):
    for p in('Cl','Tp','Fg'): cmp(p,b,'Vc',b,0)
MAP=[(3,11),(4,12),(5,13),(6,14),(7,15),(8,16),(9,17),(10,18)] # 短3度上でくり返す
for a,b in MAP:
    cmp('Vc',a,'Vc',b,3)
    for p in('Vn1','Vn2','Va'):
        if a>4: cmp(p,a,p,b,3,True)
for p in('Tb',): cmp(p,8,p,16,3); cmp(p,9,p,17,3); cmp(p,10,p,18,3)
for a in(19,20):
    for p in('Vc','Vn1','Vn2','Va','Cb','Tb'): cmp(p,a,p,a+2,2)
for b in range(19,26): cmp('Tb',b,'Cb',b,-12)
print(n,'か所を比べて違い',bad)
