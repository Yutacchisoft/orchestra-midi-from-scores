# 第九 第4楽章を演奏データにする。ninplay4.py 出力ファイル
import sys,ninfix4
from ninfix4 import *
from tomidi import play,pack
VO={'S','A','T','Bs','T1','T2','sS','sA','sT','sBs'} # 歌はチャンネルが足りないので1つにまとめる
def tempo(R):
    bt=lambda no,x=0:R.B[no-1].t+Q(x)
    T={Q(0):198, # Presto: 印刷譜の「付点二分音符=96」は写し間違いとされる数字なので、別の版(#929853)の66を使う
     bt(9):165,bt(17):198,bt(25):165,bt(31):88,bt(39):165,bt(45,1):120,bt(46):84,bt(48,2):40,bt(49):348,bt(56,2):150,bt(57):165,bt(63):120,bt(64):60,bt(66):165,bt(78):160,bt(82):165,bt(93):160,
     bt(204):130,bt(205,3):60,bt(206,Q(7,2)):160,bt(209):198,bt(217):112,bt(230):150,bt(231):112,bt(236):90,bt(237):132,bt(238):160,bt(331):52,bt(332):126,bt(595,1):50,bt(596):144,bt(629):120,bt(656,4):60,
     bt(657):252,bt(765,3):90,bt(766):240,bt(813):60,bt(817):240,bt(835):60,bt(844,2):50,bt(845):36,bt(854):264,bt(918,3):180,bt(919):60,bt(923):264}
    for i in range(16): T[bt(846+i//2,i%2*2)]=160+i*6.5 # 846小節から8小節かけてだんだん速く
    return sorted(T.items())
def data():
    R=ninfix4.apply(); R.T_=sum(b.len for b in R.B)
    for n in R.ev: n.part='S' if n.v in VO else {'Cfg':'Fg','BTb':'Tb'}.get(n.part,n.part)
    R.prog=[x for x in R.prog if not(x[1]==R.uid['Cb'] and x[2]=='pizz' and x[0]<R.B[56].t)] # 49小節の指はじきの指示は、コントラバスが休みの所
    D=play(R,None,R.order,tempo(R),'ベートーベン 交響曲第9番「合唱つき」第4楽章',[]); e=max(n[0]+n[1] for n in D['notes'])
    D['notes']=[(a,d,p,57 if p=='Cym' else k,v) for a,d,p,k,v in D['notes']] # シンバルはオーケストラ用の打楽器の組の鍵
    D['ctl']=[c for c in D['ctl'] if c[0]<=e]; return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); tp=D['tempo']; s=0; at={}
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): at[a]=s; s+=float(z-a)*60/q
    N=J['notes']; print('音',len(N),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'奏法',len(D['prog']),'速さ',len(tp),'小節',len(R.order))
    no=lambda t:next(b.no for b in R.B if b.t<=t<b.t+b.len); print(' '.join('%d=%d:%02d'%(no(a),*divmod(int(x),60)) for a,x in at.items()))
    print('奏法',[(no(a),p,w) for a,p,w in D['prog']]); print('おかしな音',[n for n in N if n[0]<0 or n[1]<20 or not 24<=n[3]<=103][:10])
