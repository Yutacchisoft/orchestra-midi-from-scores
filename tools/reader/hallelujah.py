# ヘンデル「ハレルヤ」（メサイア）: hallelujah.py 出力ファイル。打ち直し版 IMSLP #47305（英語の原曲どおり）の205〜226ページ。#377700 と旧全集 #17693 の266〜277ページで突き合わせ
import os,pickle
from pms import *
import ms
NM='Tp Tim Vn1 Vn2 Va S A T B Bc'.split()
def names(l): return {'Bc':('Vc',0),'T':('T',-12)}.get(l,(l,0))
def movs():
    S=ms.read_ms(P+'dl_hal2/s.pdf',set(range(205,227)))
    for s in S: s.lab=list(NM); s.tx=[]
    return S
def get(): return perform(movs(),names)
def written():
    R=get()
    for n in R.ev:
        if n.part=='T': a=n.h.let[1]*7+n.h.let[0]-7; n.h.let=(a%7,a//7)
    return R
def make(out):
    from tomidi import play,pack
    R=get(); done=0
    # 28小節の第2バイオリンは第1バイオリンと同じ音に、66小節の第1バイオリンは高さが違って打たれている。もう1つの打ち直し版と印刷譜に合わせる
    L=sorted([n for n in R.ev if n.bar.no==28 and n.part=='Vn2'],key=lambda n:n.t); m=[78,78,81,78,73,73,76,73]; assert len(L)==8
    for n,k in zip(L,m): n.m=k; n.h.w=n.h.nom=k
    L=[n for n in R.ev if n.bar.no==66 and n.part=='Vn1' and n.t-n.bar.t==1]; assert len(L)==1 and L[0].m==78; L[0].m=74
    at=lambda b,x=0:R.B[b-1].t+x
    for u in {n.uid for n in R.ev}: R.dyn[u]=[(at(1),'mf'),(at(4),'f'),(at(33,3),'mp'),(at(37,3),'ff'),(at(41,Q(3,2)),'f'),(at(69),'f'),(at(81),'ff')]
    f=96; D=play(R,'ms',R.order,[(Q(0),f)],'ヘンデル 「メサイア」より ハレルヤ・コーラス',[])
    bal=dict(S=8,A=6,T=6,B=7,Tp=-14,Tim=-16,Vn1=-10,Vn2=-14,Va=-14,Vc=-14)
    N=[(a,d,p,m,max(20,min(118,v+bal[p]))) for a,d,p,m,v in D['notes']]
    D['notes']=sorted(N+[(a,d,'Cb',m-12 if m-12>=28 else m,max(20,v-6)) for a,d,p,m,v in N if p=='Vc' and m<=62],key=lambda n:(n[0],n[2],n[3]))
    D['ctl']=[]
    e=at(92,3); D['tempo']+=[(e,56),(at(94),50)] # 最後の「ハレルヤ」は、習慣どおりゆっくり
    J=pack(D,out); N=J['notes']; print(len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N))
if len(sys.argv)>1 and sys.argv[1].endswith('.score'): make(sys.argv[1]); sys.exit()
if __name__=='__main__':
    M=movs(); B,rep=run(M); print(len(B),'未解決',[(b.no,b.page,NM[i],[(x.kind,x.k,str(x.d),round(x.x),[round(h.y) for h in getattr(x,'h',[])]) for x in b.ev[i]]) for b in B for i in b.bad]); print(Counter(r[2] for r in rep),rep[:10])
    if not any(b.bad for b in B):
        R=get(); c=Counter(n.part for n in R.ev); print({p:(k,min(n.m for n in R.ev if n.part==p),max(n.m for n in R.ev if n.part==p)) for p,k in c.items()},R.log)
        import hal
        key=lambda n:(n.bar.no,n.part,n.t-n.bar.t,n.m); a=Counter(map(key,R.ev)); b=Counter(map(key,hal.get().ev))
        f=lambda c:[(x[0],x[1],str(x[2]),x[3]) for x in sorted(c)]
        for p in 'Tp Tim Vn1 Vn2 Va S A T B Vc'.split(): print(p,'こちらだけ',[(x[0],)+x[2:] for x in f(a-b) if x[1]==p][:70]); print('   あちらだけ',[(x[0],)+x[2:] for x in f(b-a) if x[1]==p][:70])
