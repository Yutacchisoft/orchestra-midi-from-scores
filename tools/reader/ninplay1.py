# 第九 第1楽章を演奏データにする。ninplay1.py 出力ファイル
import ninfix1
from ninfix1 import *
from tomidi import play,pack
def tempo(R):
    A=88; bt=lambda no,x=0:R.B[no-1].t+Q(x); T={Q(0):A} # ♩=88 は楽譜にある数字（作曲者のメトロノーム）
    for b in(195,213,506,510): # ritard. は小節の後ろ、次の小節で a tempo
        for x,k in((Q(5,4),.92),(Q(3,2),.84),(Q(7,4),.74)): T[bt(b,x)]=round(A*k)
        T[bt(b+1)]=A
    T[bt(511,1)]=A
    return sorted(T.items())
def data():
    R=ninfix1.apply(); R.T_=sum(b.len for b in R.B)
    D=play(R,None,list(range(1,548)),tempo(R),'ベートーベン 交響曲第9番「合唱つき」第1楽章',[])
    D['ctl']=[c for c in D['ctl'] if c[0]<=D['length']]; return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    print('音',len(J['notes']),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in J['notes']),'強さ',min(n[4] for n in J['notes']),max(n[4] for n in J['notes']),'奏法',D['prog'],'速さ',len(tp))
    O=[n for n in J['notes'] if n[0]<0 or n[1]<20 or not 24<=n[3]<=103]; print('おかしな音',O[:10]); Z=defaultdict(int)
    for t,d,p,k,v in J['notes']: Z[t//1920//2//8]+=1
    print('8小節ごとの音の数',[Z[i] for i in range(max(Z)+1)])
