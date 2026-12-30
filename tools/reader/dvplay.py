# 新世界: 第k楽章を演奏データにする。dvplay.py 楽章 出力ファイル
from dvp import *
import copy,json,dvfix
from tomidi import play,pack
def expand(R):
    """1拍を3つ・6つに刻む略記と、4分音符どうしの2音のトレモロを、1つずつの音にほどく"""
    ev=[]; tied={id(n.tie) for n in R.ev if n.tie is not None}; c=Counter()
    for n in R.ev:
        rep=getattr(n.e,'rep',0)
        if rep:
            N=rep*2**(n.tr-1); u=n.d/N
            for j in range(N):
                q=copy.copy(n); q.t=n.t+u*j; q.d=u; q.tr=0; q.tie=None; q.art=set(n.art) if j==0 else set(); q.gr=n.gr if j==0 else []; q.after=[]; q.trl=None; q.leg=False; ev.append(q)
            c['刻み']+=1
        elif getattr(n.e,'quick',0):
            r=(n.t-n.bar.t)%1; first=r==0; t0=n.t-r; u=Q(1,16)
            for j in range(16):
                if (j%2==0)==first: q=copy.copy(n); q.t=t0+u*j; q.d=u; q.tr=0; q.tie=None; ev.append(q)
            c['2音']+=1
        else: ev.append(n)
    ids={id(n) for n in ev}
    for n in ev:
        if n.tie is not None and id(n.tie) not in ids: n.tie=None; c['切れたタイ']+=1
    R.ev=ev; print(' ほどいた',dict(c)); return R
def bt(R,no,x=0): return R.B[no-1].t+Q(x)
def ramp(T,R,a,z,q0,q1,step=1): # a から z の手前まで、少しずつ
    n=int((z-a)/step)
    for i in range(n): T[a+step*i]=round(q0+(q1-q0)*(i+1)/n,1)
def tempo(R,k):
    T={}; b=lambda no,x=0:bt(R,no,x)
    if k==1:
        T[0]=63; T[b(24)]=136; ramp(T,R,b(20),b(24),63,58,2) if False else None
    if k==2:
        T[0]=52; T[b(46)]=72; ramp(T,R,b(52),b(54),72,56); T[b(54)]=66; T[b(64)]=72; T[b(77)]=66; T[b(101)]=52; ramp(T,R,b(118),b(119),52,42); T[b(119)]=52; ramp(T,R,b(124),b(125),50,34); T[b(125)]=36
    if k==3:
        T[0]=240; T[b(68)]=150; T[b(99)]=240
    if k==4:
        T[0]=152; T[b(214)]=134; T[b(227)]=152; T[b(251)]=138; ramp(T,R,b(271),b(275),138,152); T[b(275)]=152; ramp(T,R,b(320),b(325),148,112,2); T[b(325)]=152; T[b(326)]=142; T[b(331)]=152
    return sorted(T.items())
ORDER={3:lambda R:R.order[:R.order.index(248)+1]+list(range(1,142))+list(range(249,301))}
NAME={1:'第1楽章',2:'第2楽章',3:'第3楽章',4:'第4楽章'}
def data(k):
    R=expand(dvfix.apply(load(k),k)); T=tempo(R,k); T=pms.fermata(R,T,.5) if R.fer else T; order=ORDER.get(k,lambda R:R.order)(R)
    D=play(R,None,order,T,'ドヴォルザーク 交響曲第9番「新世界より」'+NAME[k],[])
    D['notes']=[(t,d,p,57 if p=='Cym' else m,v) for t,d,p,m,v in D['notes']]
    D['ctl']=[c for c in D['ctl'] if c[0]<=D['length']] # 最後の音のあとに残る、音量を戻す指示は要らない
    return R,D,order
if __name__=='__main__':
    k=int(sys.argv[1]); R,D,order=data(k); J=pack(D,sys.argv[2]); json.dump(order,open(sys.argv[2]+'.bars.json','w')); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    print(k,'小節',len(order),'音',len(J['notes']),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in J['notes'])); print(' 速さ',[(float(a),q) for a,q in tp][:24])
