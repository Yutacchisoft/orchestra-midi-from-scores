# 第九 第2楽章を演奏データにする。ninplay2.py 出力ファイル
import sys,ninfix2
from ninfix2 import *
from tomidi import play,pack
def tempo(R):
    A,Z=348,232 # Molto vivace は付点二分音符=116、Presto は二分音符=116（印刷譜は全音符と書くが、2倍の速さになって吹けない）
    bt=lambda no,x=0:R.B[no-1].t+Q(x); T={Q(0):A}
    for b in(416,950): # stringendo il tempo: 8小節かけて速くする
        for i in range(8): T[bt(b+i)]=round(A*(1+.02*(i+1)))
        T[bt(b+8)]=Z
    for b in(176,407,722,941): T[bt(b,2)]=75; T[bt(b+1)]=A # フェルマータ（最後の拍）
    for x,q in((0,205),(1,185),(2,160),(3,60)): T[bt(546,x)]=q # poco rit. とフェルマータ
    T[bt(547)]=A; return sorted(T.items())
def data():
    R=ninfix2.apply(); R.T_=sum(b.len for b in R.B)
    D=play(R,None,R.order,tempo(R),'ベートーベン 交響曲第9番「合唱つき」第2楽章',[]); e=max(n[0]+n[1] for n in D['notes'])
    D['ctl']=[c for c in D['ctl'] if c[0]<=e]; return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    N=J['notes']; print('音',len(N),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'奏法',len(D['prog']),'速さ',len(tp),'小節',len(R.order))
    print('おかしな音',[n for n in N if n[0]<0 or n[1]<20 or not 24<=n[3]<=103][:10])
