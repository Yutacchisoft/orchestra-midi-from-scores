# モーツァルト アイネ・クライネ・ナハトムジーク K.525。打ち直し版(IMSLP #730535)を読み、印刷譜2種(#01776 旧全集、#914565)と違う所は印刷譜に直す
from pms import *; import copy
TT=['','1 アレグロ','2 ロマンツェ','3 メヌエット','4 ロンド']
r=lambda a,b:list(range(a,b+1))
def names(l): return ('Vc',0) if 'Contrabass' in l else part(l)
# (小節, パート, 小節の頭からの拍) -> 直した高さ
FIX={2:{(24,'Vn2',Q(3,2)):62},4:{(53,'Vn1',Q(0)):71,(88,'Vn2',Q(7,2)):60,(144,'Vn2',Q(1)):69,(144,'Vn2',Q(2)):67,(144,'Vn2',Q(3)):66,(155,'Vn2',Q(5,2)):71,(155,'Vn2',Q(3)):71,(155,'Vn2',Q(7,2)):71}}
ORDER={3:r(1,9)*2+r(10,18)*2+r(19,27)*2+r(28,40)*2+r(1,18),4:r(1,9)+r(2,8)+r(10,57)+r(2,8)+r(10,56)+r(58,131)+r(59,166)}
TEMPO={1:138,2:74,3:136,4:264}
def make(k,out):
    R=perform(movements(P+'dl_ekn/s.pdf')[k-1],names); done=[]
    for n in R.ev:
        q=(n.bar.no,n.part,n.t-n.bar.t)
        if q in FIX.get(k,{}): done.append((q,n.m,FIX[k][q])); n.m=FIX[k][q]
    assert len(done)==len(FIX.get(k,{})),done
    if k==2: # ビオラ ラララ♯ソ.. は印刷譜では シ・ラ♯・シ・レ
        c=[b for b in R.B if [n.m for n in sorted(R.ev,key=lambda n:n.t) if n.bar is b and n.part=='Va']==[57,57,56,56,57,57,62,62]]; assert len(c)==1,[b.no for b in c]
        for n,m in zip(sorted([n for n in R.ev if n.bar is c[0] and n.part=='Va'],key=lambda n:n.t),[59,59,58,58,59,59,62,62]): n.m=m
        done.append(('Va',c[0].no))
    if k==3: # 第2バイオリンの16分休符は、印刷譜では ラ
        n=[n for n in R.ev if n.bar.no==8 and n.part=='Vn2']; x=min(n,key=lambda n:n.t); assert [(q.t-q.bar.t,q.m) for q in sorted(n,key=lambda n:n.t)][:2]==[(0,71),(Q(3,4),71)]; y=copy.copy(x); y.t=x.bar.t+Q(1,2); y.d=Q(1,4); y.m=69; y.trl=None; y.gr=[]; y.after=[]; y.tie=None; R.ev.append(y); done.append('Vn2 8')
    new=[]
    for n in R.ev: # 前打音は拍の頭から弾く。8分音符の前なら16分音符2つに分ける（当時の弾き方）
        g=sorted({x:tuple(q) for x,q in n.gr}.items())
        if len(g)==1:
            a=n.d/2 if k==3 or n.d<=Q(1,2) else Q(1,4); y=copy.copy(n); y.m=g[0][1][0]; y.d=a; y.trl=None; y.tie=None; y.gr=[]; y.leg=True; y.art=set(); new.append(y); n.t+=a; n.d-=a; n.gr=[]
        else: assert not g,(k,n.bar.no,g)
    R.ev+=new
    for n in [n for n in R.ev if n.part=='Vc']: pass
    order=ORDER.get(k,R.order); D=play(R,'ms',order,[(Q(0),TEMPO[k])],'モーツァルト アイネ・クライネ・ナハトムジーク K.525 '+TT[k],[])
    v=[(a,d,'Cb',m-12 if m-12>=28 else m,max(12,q-6)) for a,d,p,m,q in D['notes'] if p=='Vc']; D['notes']=sorted(D['notes']+v,key=lambda n:(n[0],n[2],n[3])); D['ctl']=sorted(D['ctl']+[(a,'Cb',q) for a,p,q in D['ctl'] if p=='Vc'])
    T=D['length']; f=TEMPO[k]; e=2 if k!=2 else 3
    D['tempo']+=[(T-e*2+i*Q(e,2),f*(1-.07*(i+1))) for i in range(4)] # 終わりを少しゆるめる
    J=pack(D,out+f'/ekn{k}.score'); N=J['notes']; print(k,len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'小節',len(order),'分',round(sum(float(b.len) for o in order for b in R.B[o-1:o])/f,2),'直した所',done,'前打音',len(new))
if __name__=='__main__':
    for k in 1,2,3,4: make(k,sys.argv[1])
