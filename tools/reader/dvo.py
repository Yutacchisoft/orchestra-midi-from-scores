# 新世界の総譜(IMSLP の MuseScore 製)を読む。2音のトレモロと、1拍を3つ・6つに刻む略記をここで直す
import os,sys
from ms2 import *
import ms2
MV=0
FIXED={(3,295,'Vlas.'):[Q(3,5)]*5}
LOG=Counter(); WHERE=[]
def box(b,i,x,S): # その x のあたりで段 i の記号が占める縦の範囲
    st=S.S[i]; Y=[st.b,st.t]
    for e in b.ev[i]:
        if e.kind=='n' and abs(e.x-x)<2.5*S.sp: Y+=[h.y for h in e.h]+[y for y in(getattr(e,'y0',None),getattr(e,'y1',None)) if y is not None]
    return min(Y),max(Y)
def mine(b,i,x,y,S,far=4): # (x,y) の記号が、となりの段でなく段 i のものか
    D={}
    for j in(i-1,i,i+1):
        if 0<=j<len(S.S): lo,hi=box(b,j,x,S); D[j]=max(lo-y,y-hi,0)
    return D[i]<far*S.sp and D[i]==min(D.values())
def fix(b,M):
    S=M[b.sys]; sp=S.sp
    for i,E in enumerate(b.ev):
        N=[e for e in E if e.kind=='n' and not e.small]
        for e in N: # 1音に 3 や 6 が付いたトレモロ: 付点の長さの 2/3
            if not e.tr or not e.dots: continue
            g=[g for g in S.gl if g.k in('t3','t6') and abs(g.x-e.x)<1.6*sp and mine(b,i,e.x,g.y,S)]
            if g: e.d=e.d*Q(2,3); e.rep=int(g[0].k[1:]); LOG[g[0].k]+=1
        D=[e for e in N if e.tr and e.dots and not hasattr(e,'rep')]; tot=sum(e.d for e in E if not e.small)
        if D and tot-sum(e.d for e in D)/3==b.len: # 数字がとなりの段と等しい近さにあったもの
            for e in D: e.d=e.d*Q(2,3); e.rep=3*int(e.d); LOG['数字のふりわけ']+=1
        if FIXED.get((MV,b.no,S.lab[i])):
            for e,d in zip(N,FIXED[MV,b.no,S.lab[i]]): e.d=e.b=Q(d)
            LOG['手直し']+=1
        if MV==1 and b.no==17 and S.lab[i]=='Vlas.': # 4分音符どうしの2音のトレモロ（64分音符）
            for e in N: e.d=e.b=Q(1,2); e.quick=1
            LOG['17小節']+=1
        if N and all(e.k=='H2' and not e.dots for e in N) and len(N)%2==0 and sum(e.d for e in E if not e.small)==2*b.len: # 2音のトレモロ: 五線の間に離れて書いた太い線
            for a,c in zip(N[::2],N[1::2]):
                L=[]
                for q in S.FL:
                    X=[x for x,_ in q]; y=sum(y for _,y in q)/len(q)
                    if min(X)>a.x and max(X)<c.x+1.2*sp and max(X)-min(X)>.8*sp and mine(b,i,(a.x+c.x)/2,y,S,8): L.append(round(y,1))
                if not L: WHERE.append((b.no,b.page,S.lab[i],'線なし',str(b.len))); continue # 3連符などで、たまたま長さが2倍になっている
                LOG['2音',len(L)]+=1; WHERE.append((b.no,b.page,S.lab[i],len(L),L)) if len(L)!=2 else None
                a.alt=c.alt=len(L); a.d=c.d=Q(1); a.b=c.b=Q(1)
def run_(M):
    B,rep=build(M,'ms')
    if MV==3: # 60小節: 高い第1バイオリンの音が上のファゴットの段に入る
        b=B[59]; S=M[b.sys]; f,v=S.lab.index('Bsn. 1'),S.lab.index('Vlns. 1'); L=[e for e in b.ev[f] if e.kind=='n']; assert len(L)==1
        b.ev[f].remove(L[0]); L[0].st=v; b.ev[v].insert(0,L[0]); b.moved=(L[0],b.ev[v][1])
    for b in B: pickup(b); fix(b,M); solve(b)
    return B,rep
if __name__=='__main__':
    k=MV=int(sys.argv[1]); M=movements(P+'dl_dvo9/s.pdf')[k-1]; S=M[0]
    print({a:(len(v) if hasattr(v,'__len__') else v) for a,v in vars(S).items()})
    print(Counter(g.k for s in M for g in s.gl if g.k[0]=='t').most_common(12))
    B,rep=run_(M); print('楽章',k,'未解決',sum(len(b.bad) for b in B),LOG,rep[:30],'本数が2でない',WHERE[:45]); print([(a,str(v)[:40]) for a,v in vars(next(e for b in B for E in b.ev for e in E if e.kind=='n')).items()])
    for b in B:
        for i in b.bad: print(b.no,'p',b.page,M[b.sys].lab[i],' '.join(e.kind+str(e.k)+':'+str(e.d) for e in b.ev[i]))
