# 第九 第3楽章を演奏データにする。ninplay2.py 出力ファイル
import sys,ninfix3
from ninfix3 import *
from tomidi import play,pack
def tempo(R):
    bt=lambda no,x=0:R.B[no-1].t+Q(x); T={Q(0):60} # Adagio molto e cantabile は四分音符=60、Andante moderato は63
    T.update({bt(25):63,bt(43):60,bt(65):63,bt(83):60,bt(99):90}) # 99小節からの 8分の12拍子は「速さは同じ」で、付点四分音符=60
    T[bt(42,1)]=40; T[bt(42,2)]=26 # フェルマータ
    T[bt(82,2)]=54; T[bt(24,3)]=54; T[bt(64,3)]=54; T[bt(157,3)]=78 # 次の速さへ移る前と終わりを少しゆっくりにする
    return sorted(T.items())
def data():
    R=ninfix3.apply(); R.T_=sum(b.len for b in R.B)
    D=play(R,None,R.order,tempo(R),'ベートーベン 交響曲第9番「合唱つき」第3楽章',[]); e=max(n[0]+n[1] for n in D['notes'])
    D['ctl']=[c for c in D['ctl'] if c[0]<=e]; return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    N=J['notes']; print('音',len(N),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'奏法',len(D['prog']),'速さ',len(tp),'小節',len(R.order))
    print('おかしな音',[n for n in N if n[0]<0 or n[1]<20 or not 24<=n[3]<=103][:10])
