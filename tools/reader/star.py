# スーザ「星条旗よ永遠なれ」: 合衆国海兵隊バンドの打ち直し総譜(IMSLP #474541)を読む
from pms import *
import pms
NM='Picc Fl Ob EsCl Cl1 Cl2 ACl BCl Fg ASx TSx BSx EsCor Cor0 Cor1 Cor2 Hn1 Hn3 Tb BTb Eu Tu Dr HpR HpL'.split()
TRN={'Picc':12,'EsCl':3,'Cl1':-2,'Cl2':-2,'ACl':-9,'BCl':-14,'ASx':-9,'TSx':-14,'BSx':-21,'EsCor':3,'Cor0':-2,'Cor1':-2,'Cor2':-2,'Hn1':-7,'Hn3':-7,'Bl':0}
pms.OLDHORN=False
def names(l): return l,TRN.get(l,0)
def movs():
    S=read_ms(P+'dl_star/s.pdf'); S=[s for s in S if len(s.S)>=25]
    for s in S:
        s.lab=list(NM) if len(s.S)==25 else NM[:23]+['Bl']+NM[23:]
        s.cue=[g for g in s.gl if getattr(g,'cue',False)]; s.gl=[g for g in s.gl if not getattr(g,'cue',False) and g.k not in('rdot','gsl','H1x','perc')]
        s.tx=[w for w in s.tx if w.f not in('OpusStd','OpusSpecialStd','OpusText') and 'Opus' not in w.f]
    return [S]
run0=pms.run
def run(M): # ハープの分散和音: 右手が前半4つ、左手が後半4つ
    B,rep=run0(M)
    global KCH; KCH=[]
    for s in M:
        for i,L in enumerate(s.kch):
            for x,k in L: # 取り違えた記号を、すぐ右の同じ高さの音に戻す
                st=s.S[i]; ac=[g for g in s.gl if g.k in('#','b','n') and abs(g.x-x)<4*s.sp and st.b-8*s.sp<g.y<st.t+8*s.sp]
                for g in ac:
                    H=[h for b in B if b.S is s for e in b.ev[i] if e.kind=='n' for h in e.h if abs(h.y-g.y)<.3*s.sp and .5*s.sp<h.x-g.x<4.5*s.sp]
                    if H: h=min(H,key=lambda h:h.x); KCH.append((s.page,s.lab[i],round(g.x),g.k,h.pos,h.acc)); h.acc=g.k
    for s in M: s.kch=[[] for _ in s.S] # 曲の途中で調が変わるのは54小節の行の頭だけ。和音の前の♮を調の変わり目と取り違えないようにする
    for b in B:
        for i in(23,24) if len(b.ev)==25 else (24,25):
            E=[e for e in b.ev[i] if not e.small]
            if len(E)==4 and all(e.kind=='n' and e.d==Q(1,2) for e in E) :
                t=Q(0) if i==len(b.ev)-2 else Q(2); b.out[i]=[(e,t+j*Q(1,2),e.d) for j,e in enumerate(E)]
                for L in(b.bad,b.fix): 
                    if i in L: L.remove(i)
    b=B[18]; E=[e for e in b.ev[15] if not e.small]; assert len(E)==7 and E[1].x-E[0].x<4 # 19小節の第2・第3コルネット: 棒を左右に分けて書いた和音
    b.out[15]=[(E[0],Q(0),Q(1)),(E[1],Q(0),Q(1))]+[(e,Q(1)+j*Q(1,2),e.d) for j,e in enumerate(E[2:])]
    return B,rep
pms.run=run
def get():
    R=perform(movs()[0],names); k=0
    for n in R.ev: # 104小節の3番ホルンの最後の音。ほかの全パートは102小節と同じで、この音だけ和音から外れる
        if n.part=='Hn3' and n.bar.no==104 and n.t-n.bar.t==3 and n.m==63: n.m-=2; n.h.w-=2; n.h.nom-=2; k+=1
    assert k==1; return R
if __name__=='__main__':
    M=movs()[0]; print(Counter(g.k for s in M for g in s.gl)); B,rep=run(M)
    print(len(B)); print('未解決',[(b.no,b.page,M[b.sys].lab[i],str(sum(e.d for e in b.ev[i] if not e.small)),str(b.len)) for b in B for i in b.bad])
    print('位置',[(b.no,M[b.sys].lab[i]) for b in B for i in b.fix]); print(Counter(r[2] for r in rep)); print([r for r in rep if r[2]!='点'][:30])
    print('長さ',{str(b.len) for b in B})
