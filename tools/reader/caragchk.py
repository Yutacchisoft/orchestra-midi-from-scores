# アラゴネーズ: くり返しと、同じ旋律を受け持つ楽器どうしを突き合わせる
from carag import *
X=E(); n=bad=0
def L(p,b,top=False): 
    return sorted((x,d,max(K) if top else tuple(sorted(K)),t) for q,vi,c,x,d,K,t,m in X if q==p and c==b and 'g' not in m)
def cmp(p,a,q,b,k,top=False,tie=False):
    global n,bad; n+=1
    f=lambda r,s: [(x,d,(z+s if top else tuple(i+s for i in z)))+((t,) if tie else ()) for x,d,z,t in r]
    x,y=f(L(p,a,top),k),f(L(q,b,top),0)
    if x!=y or not x: bad+=1; print('違う',p,a,q,b,[str(i[0])+':'+str(i[2]) for i in x if i not in y],[str(i[0])+':'+str(i[2]) for i in y if i not in x] if y else '音がない')
for b in range(1,5):
    for p in('Picc','Fl','Ob','Cl','Fg','Vn1','Vn2','Va','Vc','Cb','Tb','Tp'): cmp(p,b,p,b+4,0,tie=True)
for b in range(1,10):
    cmp('Picc',b,'Fl',b,-12); cmp('Fl',b,'Vn1',b,0,True); cmp('Tp',b,'Fl',b,12); cmp('Tb',b,'Ob',b,12,True); cmp('Vn2',b,'Ob',b,0,True)
    if b<9: cmp('Cb',b,'Vc',b,12)
for a,c in((18,34),(18,82),(18,124),(34,140),(18,140)):
    for i in range(4): cmp('Ob',a+i,'Ob',c+i,0,tie=True)
for b in range(22,25): cmp('Ob',b,'Ob',b+64,0); cmp('Ob',b,'Ob',b+106,0)
for b in range(38,41): cmp('Ob',b,'Ob',b+106,0)
for b in range(82,93): cmp('Ob',b,'Cl',b,0)
for i in range(7):
    cmp('Picc',26+i,'Cl',26+i,-24); cmp('Picc',26+i,'Vn1',90+i,-12); cmp('Picc',132+i,'Cl',132+i,-24)
    if i<3 or i==6: cmp('Picc',26+i,'Fl',90+i,0)
    if 2<i<6: cmp('Picc',26+i,'Picc',90+i,0)
for b in range(50,65): cmp('Picc',b,'Fg',b,-24)
for b in range(51,65): cmp('Picc',b,'Cl',b,-12,True) # 1番クラリネットはピッコロの1オクターブ下
for b in(51,52,53,54):
    for p in('Vn1','Vn2','Va','Vc','Cb','Ha','Tp','Tb','Tim','Hn' if 0 else 'HnF'): cmp(p,b,p,b+8,0)
for b in range(73,82): cmp('Vn1',b,'Picc',b,0)
for b in range(99,111):
    cmp('Vn1',b,'Vn2',b,0); cmp('Vn1',b,'Va',b,-12); cmp('Vn1',b,'Vc',b,-12)
    if b in(99,100,101,102,107,108,109,110): cmp('Fl',b,'Ob',b,0); cmp('Fl',b,'Fg',b,-12)
    if b>106: cmp('Fl',b,'Vn1',b,0); cmp('Cl',b,'Vn1',b,0)
for b in(*range(10,50),*range(116,140)): cmp('Ha',b,'Vc',b,0)
for b in range(111,115): cmp('Vn1',b,'Vc',b,-12); cmp('Cl',b,'Tp',b,0); cmp('Tb',b,'Fg',b,0); cmp('Cb',b,'Vc',b,12)
print(n,'か所を比べて違い',bad)
