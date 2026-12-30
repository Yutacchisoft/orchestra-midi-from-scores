# 闘牛士の歌: 別々に読んだ段どうし（低音、旋律の重なり、和音）と、戻ってくる所を突き合わせる。小節は印刷の番号
from ctor import *
HN_=('HnF_','HnF','HnF2','HnC_','HnC','HnC2')
X=[(p,vi,SEQ[b-1],x,d,K,t,m) for p,vi,b,x,d,K,t,m in E() if b<=60 or b>=118]
n=bad=0
ALONE={(('Tb',),1),(('Tb',),59),(('Tb',),70),(HN_,36),(HN_,37),(HN_+('Tp',),69)} # その音を1つの楽器だけが受け持つ所（印刷を見て確認。数に入れない）
def L(P_,b,top,at): 
    D=defaultdict(set)
    for p,vi,c,x,d,K,t,m in X:
        if p in P_ and c==b and 'g' not in m and (at is None or x in at): D[x]|=set(K)
    return sorted((x,((max if top>0 else min)(K),) if top else tuple(sorted(K))) for x,K in D.items())
def cmp(p,a,q_,b,k,tp=0,tq=0,at=None):
    global n,bad; n+=1; p=p if isinstance(p,tuple) else (p,); q_=q_ if isinstance(q_,tuple) else (q_,)
    x=[(t,tuple(i+k for i in z_)) for t,z_ in L(p,a,tp,at)]; y=L(q_,b,tq,at)
    if x!=y or not x: bad+=1; print('違う',p,a,q_,b,[f'{t}:{z_}' for t,z_ in x if (t,z_) not in y],[f'{t}:{z_}' for t,z_ in y if (t,z_) not in x])
def pcs(P_,b,x0): # その時に鳴り始めるか、鳴っている音の名前
    return {k%12 for p,vi,c,x,d,K,t,m in X if p in P_ and c==b and 'g' not in m and (x==x0 or x<=x0<x+d) for k in K}
def har(A,B,b,at):
    global n,bad
    for t in at:
        a=pcs(A,b,t)
        if not a: continue
        y=pcs(B,b,t)
        if not a<=y and (A,b) in ALONE: continue
        n+=1
        if not a<=y: bad+=1; print('和音',A,b,float(t),sorted(a),'相手',sorted(y))
HN=('HnF_','HnF','HnF2','HnC_','HnC','HnC2'); ST=('Vn1','Vn2','Va','Vc','Cb'); CLA=('Cl','Cl2','ClC','ClD'); BR=('Tp','Tb','Tb2'); FGG=('Fg','Fg2'); Z4=(0,2,4,6)
W=('Fl','Picc','Ob','Ob2')+CLA+FGG
# 低音どうし
for b in(9,10,11,18,19): cmp('Vc',b,'Cb',b,-12); cmp('Vc',b,'Fg',b,-12 if b in(9,10) else -12,0,-1,at=(0,)); cmp('Vc',b,'Fg',b,0 if b in(11,19) else -12,0,-1,at=(6,))
for b in(1,2,3,59): cmp('Cb',b,'Tb2',b,12); cmp('Cb',b,'Fg',b,0,0,-1,at=(0,)); cmp('Cb',b,'Fg',b,12 if b==3 else 0,0,-1,at=(6,)); cmp('Tim',b,'Fg',b,0,0,-1,at=(0,)); cmp('Tim',b,'Tb2',b,0,at=(6,))
for b in(5,6,13,14,21,22): cmp('Cb',b,'Fg' if b<13 else 'Fg2',b,0 if b<13 else 12,0,-1)
for b in(5,6): cmp('Cb',b,'Tb',b,12,0,-1); 
for b in(5,6,13,14,21,22): cmp(('Vn1',),b,('Va',),b,-12,at=(0,1,3,4,Q(9,2),5)); cmp('Vn1',b,'Va',b,-24 if b in(21,22) else -12,at=(6,7)); cmp(('Vn2',),b,('Vc',),b,-12,at=(0,1,3,4,Q(9,2),5)); cmp('Vn1' if b<13 else 'Vn2',b,'Cl',b,0,at=(0,1,3,4,Q(9,2),5)) if b in(6,21,22) else None
for b in(13,14): cmp('Vn1',b,'Cl2',b,-12,at=(0,1,3,4,Q(9,2),5)); cmp('Vn2',b,'Fg',b,-12); cmp('Vn2',b,'Cl',b,0,at=(0,1,3,4,Q(9,2),5))
for b in(21,22): cmp('Vc',b,'Fg',b,0,at=(0,1,3,4,Q(9,2),5)); cmp('Va',b,'Cl2',b,0,at=(0,1,3,4,Q(9,2),5))
for b in(5,6): cmp('Tp',b,'Vn1',b,12 if 0 else (0 if 0 else 12),1,0,at=(0,1,3,4,Q(9,2),5)); cmp('Tp',b,'Vn2',b,12,-1,0,at=(0,1,3,4,Q(9,2),5)) 
cmp('Vn2',7,'Vc',7,-24); cmp('Vn2',15,'Vc',15,-24); cmp('Vn2',15,'Cl2',15,-12); cmp('Vn1',15,'Cl',15,-12); cmp('Vn2',7,'Cl2',7,-12); cmp('Vn1',7,'Cl',7,-12)
# 決まったリズムの和音: 管と弦
R5=(1,Q(3,2),2,3,4)
for b in(1,2,3,4,59): har(HN,('Tb','Tp','Cl','Vn1'),b,(2,3,4)); har(('Tb',),HN+('Tp','Cl','Vn1'),b,(2,3,4)); har(('Tp',),HN+('Tb','Cl','Vn1','Ob'),b,(2,3,4)) if b!=4 else None 
for b in(17,18,19,20): cmp('Cl',b,'Tp',b,0) if b!=17 else cmp('Cl',b,'Tp',b,0,at=R5)
for b in(9,10,11,12): cmp('Cl',b,'Tp',b,0,at=R5)
for b in(25,26,27,28): har(HN,('Cl',)+FGG+ST,b,(0,)) if b!=25 else None
for b in(29,31): har(HN,('Cl','Ob','Fg')+ST,b,(0,)); cmp('Tb',b,'Cb',b,-12); har(('Vn1','Vn2','Va','Vc'),HN+FGG+('Cl','Ob'),b,(1,2,3,4)); har(('Cl','Ob','Fg'),ST+HN,b,(0,))
cmp('Tb',30,'Cb',30,-12); har(HN,ST+('S',),30,(1,2))
for b in(12,20,28,30): cmp('Vn1',b,'Va',b,-12,at=[5+Q(i,3) for i in range(9)]); cmp('Vn1',b,'ClD',b,-12,at=[5+Q(i,3) for i in range(9)])
# だんだん大きくなる所
for b in(32,33): har(('Cl',),ST+FGG,b,(0,1,3,4,5,7)); har(FGG,ST,b,(0,1,3,4,5,7)); har(('Ob',),('Cl',)+ST,b,(3,4,5,7)); cmp('Vc',b,'Cb',b,-12); har(HN,FGG+ST+('Cl',),b,(1,3,4,7)) if b==33 else None
har(W+HN+BR,ST,34,(0,)); har(('Cl',),FGG+ST,34,(4,)); har(FGG,('Cl',)+ST,34,(4,)); har(('Vn1','Vn2','Va','Cb'),('Cl',)+FGG+HN+('Vc',),34,(4,)); har(ST,('Cl',)+FGG+HN,35,(0,4)); har(('Cl',)+FGG,ST+HN,35,(0,4))
# くり返しの節
for b in(36,37): har(('Cl',),FGG+HN+('Vn1',),b,Z4); har(HN,('Cl',)+FGG,b,Z4[1:])
for b in(38,39): har(HN,('Cl',)+FGG+HN[:1]+('HnC2','Tp','SE') if 0 else W+HN[3:]+('SE',)+HN[1:3],b,Z4); [cmp(p,b,p2,b+12,0,1,1,at=(0,2,4)) for p,p2 in(('Cl','Cl'),)] if b==39 else None; har(('Cl',),HN+FGG,b,Z4)
for b in range(48,52): har(W,ST+BR+HN,b,Z4); har(HN,W+ST+BR,b,Z4); har(BR,ST+W+HN,b,Z4); har(ST,W+HN+BR,b,Z4); cmp('Vc',b,'Cb',b,-12,at=(2,4,6)); cmp('Vc',b,'Fg',b,-12,0,-1,at=(2,4) if b in(48,51) else Z4 if b==50 else (0,2,4,6)); cmp('Tb',b,'Vc',b,0,-1,0,at=(2,4) if b!=50 else (0,4,6))
for b in range(48,51): cmp('Fl',b,'Vn1',b,0,0,1) if b!=50 else cmp('Fl',b,'Vn1',b,0,0,1)
for b in range(48,52): cmp('Cl',b,'Tp',b,0) if b!=50 else None
# 52〜58: 声・木管・弦
for b in range(52,57): cmp('Fg',b,'Va',b,0); cmp('Tb',b,'Vc',b,0); cmp('BS',b,'Vc',b,0); cmp('Vc',b,'Cb',b,-12); har(('Cl',),ST,b,Z4); har(ST,('Cl','Fg','Tb')+HN+SING,b,Z4)
for b in range(52,58): har(('MN','ZU'),ST+('Cl',),b,(0,)) 
har(W+HN,ST,58,(6,)); har(ST,W+HN,58,(6,)); har(ST,W,57,(0,))
cmp('Vn1',62,'Vn1',62,0)
# 63・64
for b in(63,64): har(HN+FGG+('Cl','Ob','Fl'),ST,b,(2,4,6)); har(('SF','SM','SC','MN','SE','ZU','TN','BS'),ST,b,(2,4,6)) if b==63 else har(('SF','SM','SC','MN','SE','ZU','TN','BS'),ST,b,(2,4))
har(('SF','SM','SC','MN','SE','ZU','TN','BS'),ST+BR,65,(0,)); har(W[:8]+BR,ST,65,(0,)); har(W+BR+HN,ST+BR,66,(0,)); har(ST,W+BR+HN,66,(0,)); har(('SF','SM','SC','MN','SE','ZU','TN','BS'),W+BR+ST,66,(0,))
for b in(67,68): har(BR+HN,('Vn1','Vn2','Va','Vc','Tb','Tp','Fg'),b,(0,)); har(HN+('Tp',),('Tb','Vc'),b,(0,4)); cmp('Va',b,'Cb',b,-12); cmp('Fg',b,'Tim',b,0) if 0 else None; cmp('Vc',b,'Fg',b,0,-1,-1)
for b in(69,70): har(HN+('Tp',),('Tb',)+ST+W+(('HnF','HnC') if 0 else ()),b,Z4[:3]) if b==70 else har(HN+('Tp',),W+ST+BR[1:],b,Z4[:3]); har(('Tb',),HN+('Tp',)+ST+W,b,Z4[:3]); har(W,('Tb','Tp')+ST,b,(0,2,4)); cmp('Vc',b,'Cb',b,0 if b==70 and 0 else -12,-1 if 0 else 1,0)
cmp('Vc',69,'Fg',69,0,-1,-1,at=(0,2))
# 旋律: 独唱(36〜39)・合唱(48〜51)・終わり(67〜69)
for b in(37,38,39): cmp('SE',b,'SF',b+12,12); cmp('SE',b,'MN',b+12,0)
cmp('SE',36,'SF',48,12,at=(0,2,Q(7,2),4)); cmp('SF',48,'Fl',67,12,at=(0,2,4)); cmp('SF',50,'Fl',69,12,at=(0,2,Q(7,2),4)); cmp('SF',49,'Fl',68,12,at=(0,2,Q(7,2),4))
for b in(9,10,11): cmp('SE',b,'Vn1',b-8,24,at=(0,1,2,5) if b!=10 else (0,1,2)) # 歌い出しと前奏
if __name__=='__main__': print(n,'か所を比べて違い',bad)
