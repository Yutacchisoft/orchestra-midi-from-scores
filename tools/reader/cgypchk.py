# ジプシーの歌: 同じ旋律や低音を受け持つ楽器どうしと、同じ和音を鳴らす楽器の集まりどうしを突き合わせる
from cgyp import *
X=E(); n=bad=0
def L(p,b,top,at): return sorted((x,((max if top>0 else min)(K),) if top else tuple(sorted(K))) for q,vi,c,x,d,K,t,m in X if q==p and c==b and 'g' not in m and (at is None or x in at))
def cmp(p,a,q_,b,k,tp=0,tq=0,at=None): # k=高さの差 tp,tq=1:一番上の音 -1:一番下の音 at=比べる位置
    global n,bad; n+=1
    x=[(t,tuple(i+k for i in z)) for t,z in L(p,a,tp,at)]; y=L(q_,b,tq,at)
    if x!=y or not x: bad+=1; print('違う',p,a,q_,b,[f'{t}:{z}' for t,z in x if (t,z) not in y],[f'{t}:{z}' for t,z in y if (t,z) not in x])
def pcs(P,b,at): return {k%12 for q_,vi,c,x,d,K,t,m in X if q_ in P and c==b and 'g' not in m and at[0]<=x<at[1] for k in K}
def har(A,B,b,at=(0,6)): # A の音の名前が B の中にそろっているか
    global n,bad; n+=1; x,y=pcs(A,b,at),pcs(B,b,at)
    if not x or not x<=y: bad+=1; print('和音',A,b,at,sorted(x),'相手',sorted(y))
Z=(0,2,4); ON=(1,3,5); STR=('Vn1','Vn2','Va','Vc')
for b in range(1,15): cmp('Vc',b,'Ha2',b,0,at=Z)
for b in[16,18,19,34,36,*range(21,33),*range(37,47)]: cmp('Vc',b,'Ha2',b,0,at=Z)
for b in(15,17,33,35): cmp('Vc',b,'Ha2',b,0,at=(0,2)); cmp('Vc',b,'Ha2',b,-12,at=(4,)) # ハープの3つめは印刷でも1オクターブ下
for b in[39,43]: cmp('Ob',b,'Cl',b,0); cmp('Ob2',b,'Cl2',b,0); cmp('Ob',b,'Fg',b,-12); cmp('Ob2',b,'Fg2',b,-12); cmp('Ob',b+1,'Cl',b+1,0); cmp('Ob',b+1,'Fg',b+1,-12); cmp('Ob2',b+1,'Cl2',b+1,0); cmp('Ob2',b+1,'Fg2',b+1,-12)
for b in range(47,58): cmp('Vc',b,'Ha2',b,0,at=Z) if b not in(51,52,53,54,56,57) else None
for b in range(68,85): cmp('Ha',b,'Vc',b,0,at=Z); cmp('Vc',b,'Cb',b,-12,at=Z)
for b in(56,57,96,97,98): cmp('Ob',b,'Ob',b+80 if b<90 else b+40,0)
for b in(96,97,98): cmp('Ob',b,'Fg',b,-12)
for b in(136,137,138): cmp('Fl',b,'Ob',b,-12); cmp('Fl',b,'Fg',b,-24)
for b in(130,132,134,140,142): har(('Fl','Picc'),('Cl','Cl2'),b,(0,4)); har(('Tp','Tim'),STR,b)
for b in range(48,55): cmp('S',b,'S',b+40,0); cmp('S',b,'S',b+80,0) if b!=50 else None
for b in range(69,76): cmp('Vn1',b,'Vn1',b+8,0); cmp('Vn2',b,'Vn2',b+8,0); cmp('Va',b,'Va',b+8,0); cmp('Vc',b,'Vc',b+8,0); cmp('Ha',b,'Ha',b+8,0) # トラララの1回目と2回目
# 2回目と3回目のトラララ: 木管・分散する弦・歌・ホルンの和音
for b in range(117,124): har(('Cl','Cl2','Fg'),STR[:3]+('S',),b); har(('Va',),('Cl','Cl2','Fg'),b) if b!=123 else None; har(('Vn1',),('Va','Vn2'),b)
for b in range(157,163): har(('Cl','Cl2'),('Ob','Ob2'),b); har(('Cl','Cl2'),('Vn1',),b); har(('Fg',),('Ob','Ob2','Vn1'),b)
for b in range(149,156): har(('Vn2','Va'),('Vn1','Fg'),b)
for i in range(7): har(('Ob','Ob2'),('Cl','Cl2','Fg','Vn1'),157+i); har(('Cl','Cl2'),('Ob','Ob2','Fg','Vn1'),157+i) if i<6 else None
for b in range(149,157): har(('Fg',),('Vn1','Vn2','Va'),b)
for b in(164,165,166,167): cmp('Ob',b,'Cl',b,L('Cl',b,0,None)[0][1][0]-L('Ob',b,0,None)[0][1][0]); cmp('S',b,'Ob',b,0,at=(0,)); har(('Fg','HnC'),('Vn1','Vn2','Ob'),b); har(('Va','Vc'),('Vn1','Vn2'),b,(0,4))
for b in(168,169): har(('Ob','Ob2','Cl','Cl2','Fg','HnC'),STR,b); har(('Tp',),STR,b)
for b in range(170,182): cmp('Fl',b,'Vn1',b,0); cmp('Picc',b,'Vn2',b,-12); cmp('Vc',b,'Ha2',b,0,0,1,Z); cmp('Tb',b,'Ha',b,0,1); cmp('Vc',b,'Cb',b,-12,0,0,Z); har(('HnE','HnC','Tp'),(*STR,'Tb'),b); har(('Va',),('HnE','HnC','Tp'),b)
for b in range(182,188): cmp('Tb2',b,'Ha2',b,0 if b!=186 else 0,0,1,at=None if b!=186 else Z); cmp('Tb2',b,'Cb',b,-12)
for b in(182,183,184,185): har(('Tp','Tb','Tb2'),STR+('HnC','HnE'),b,(0,4)); har(('Tp','Tb','HnC'),STR,b,(4,6)); cmp('Va',b,'Va',b-167,0,at=(0,1,2,3,4,5)); cmp('Vc',b,'Vc',b-167,0,at=(0,1,2,3,4,5)); har(('Vc',),('HnE','HnC','Tp','Tb'),b)
for b in(186,): cmp('Vn1',b,'Va',b,-24); cmp('Vn2',b,'Vc',b,-24)
for b in(188,): cmp('Vn1',b,'Va',b,-24); cmp('Vn2',b,'Vc',b,-24)
har(('HnE','HnC','Tp','Tb','Tb2','Fg','ClA','Ob'),STR,190)
n+=1; bad+=0 if pcs(('Cl','Cl2'),163,(0,6))<=pcs(('Vn1','Va'),155,(0,6)) else 1 # 163小節は、同じ和音の155小節の弦と比べる
print(n,'か所を比べて違い',bad)
