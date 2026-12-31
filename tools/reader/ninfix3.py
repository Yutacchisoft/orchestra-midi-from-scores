# 第九 第3楽章: もとの版(#929852)に、別の版(#929853)と違う所を印刷譜(#516486)で決めた結果を当てる
import sys
from ninarbk import *
from nintie import ties
EYE={1:'19Fg2 71Ob2 78Cb 79Cb 104Vn1 121Fl1 121Fl2 122Fl1 128Cb 132Fl1 149Tim',
 2:'''11Cl1 11Vc 12Hn1 12Hn2 12Hn4 14Vc 21Vn2 22Vn2 33Cl1 36Cb 36Cl1 36Cl2 42Fg1 42Fg2 42Va 48Va 49Va 51Va 53Va 54Va 57Va 58Va 62Va 62Vn2 72Fg1 82Fg1 83Cl2 84Cl1 85Cl1 86Cl1 86Vn1 87Cl2 87Vn1 89Cl1 89Hn4 90Hn4
 92Fg1 93Fg1 94Cl1 94Fg1 99Cb 99Vn2 107Cl2 111Hn4 112Hn4 112Ob2 117Fg2 118Fg2 135Cl1 145Cl2 145Hn1 145Hn2 146Cl2 146Fg1 146Fl1 146Hn1 146Hn2'''}
# 2つの版で違うタイ・飾りの音のうち、別の版が正しい所
LIKE2='''21Va 21Vn2 22Va 22Hn2 23Vn1 24Fg1 24Fg2 24Va 24Vn1 28Fg1 29Fg1 32Va 39Vn1 43Vn1 45Cl1 45Cl2 47Va 62Hn2 64Vn2 72Fg1 72Fg2 72Hn1 72Hn2 81Fg1 81Fg2 98Cl1 98Fg2 111Vn1 117Vn1 119Vn1 120Vn1 125Vn1 126Vn1 136Cb 136Vc 138Vn1 149Vn1 156Hn2'''
def apply():
    X=Arb(3,'ninver3.json',EYE,{}); R=X.R; S=X.S; X.dur(147,'Va',0,1)
    k=lambda n:(n.t-n.bar.t,n.m)
    nxt=lambda n:next((m for m in R.ev if m.v==n.v and m.m==n.m and m.t==n.t+n.d),None)
    for w in LIKE2.split():
        b,v=re.match(r'(\d+)(\w+)$',w).groups(); b=int(b); D={k(m):m for m in X.g(S,b,v)}
        for n in X.g(R,b,v):
            m=D.get(k(n))
            if not m: continue # 高さはもとの版が正しい音
            n.gr,n.after,n.trl=list(m.gr),list(m.after),m.trl
            n.tie=nxt(n) if m.tie else None
            if m.tie and n.tie is None: print('つなぐ先なし',w,k(n))
        X.F.bars.add(b); X.F.n+=1
    L=[n for n in X.g(R,53,'Va') if n.t-n.bar.t==3]; assert len(L)==2; R.ev=[n for n in R.ev if n is not L[1]] # 同じ音が2つの声部で重なっている
    X.puts['Va'].add(53); X.retie(); ties(R,'','22Vn2@1/2')
    for n in X.g(R,126,'Vn1'): # 飾りの音: 2つの版とも違う。印刷譜は五線のいちばん上の線
        if n.t==n.bar.t: n.gr=[(n.gr[0][0],(mm('F5'),))]
    # 強弱: 印刷譜にあって、もとの版に無いもの
    for b,V,t,k_ in((33,'Cl1 Cl2',0,'p'),(41,'Cl2',0,'p'),(42,'Cl2',0,'pp'),(153,'Vn1',0,'pp')): X.dy(b,V,t,k_)
    X.dy(33,'Fg1 Fg2',0,'p','mp'); X.dy(94,'Fl1',3,'p','pp')
    R.X=X; return R
def written(k=3):
    R=apply()
    for n in R.ev: n.part=staff(n.v)
    return R
if __name__=='__main__':
    R=apply(); X=R.X; print('直した所',X.F.n,'小節',len(X.F.bars),'音',len(R.ev)); print(R.X.tied); X.durdiff(); X.check()
    f=lambda R:{(n.bar.no,n.v,n.t-n.bar.t,n.m):(n.tie is not None,tuple(tuple(sorted(g[1])) for g in n.gr),n.trl) for n in R.ev}; a,b=f(R),f(X.S)
    print('残る違い',[(q,a.get(q),b.get(q)) for q in sorted(set(a)|set(b)) if a.get(q)!=b.get(q) and (q[0],q[1]) not in {(int(re.match(r'\d+',w)[0]),re.sub(r'^\d+','',w)) for w in EYE[1].split()}])
