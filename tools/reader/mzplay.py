# モーツァルト 交響曲第40番を演奏データにする。mzplay.py 楽章 出力ファイル
from mzfix import *
from tomidi import play,pack
r=lambda a,b:list(range(a,b+1))
ORDER={1:r(1,100)*2+r(101,299),2:r(1,53)*2+r(54,125)*2,3:r(1,15)*2+r(16,44)*2+r(45,63)*2+r(64,88)*2+r(1,44),4:r(1,125)*2+r(126,310)*2} # 楽譜のくり返しどおり。メヌエットは最後に頭へもどる
SPEED={1:208,2:54,3:152,4:264} # 楽譜に数字はない。ふつうの演奏の速さから決めた
def data(k):
    R=fixed(k); R.T_=sum(b.len for b in R.B); e=R.B[{1:299,2:125,3:44,4:310}[k]-1]; q=SPEED[k]; T=[(Q(0),q)]
    for n in R.ev: n.part={'HnB':'Hn','HnG':'Hn'}.get(n.v,n.v)
    D=play(R,None,ORDER[k],T,f'モーツァルト 交響曲第40番 第{k}楽章',[])
    if k==2: L=D['length']; D['tempo']=[(Q(0),q),(L-Q(5,2),round(q*.92)),(L-1,round(q*.8))] # おしまいだけ少しゆっくり
    D['ctl']=[c for c in D['ctl'] if c[0]<=D['length']]; return R,D
if __name__=='__main__':
    k=int(sys.argv[1]); R,D=data(k); J=pack(D,sys.argv[2],k==2); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    print(k,'音',len(J['notes']),'分 %d:%02d'%divmod(int(s),60),dict(Counter(n[2] for n in J['notes'])),'強さ',min(n[4] for n in J['notes']),max(n[4] for n in J['notes']),'奏法',D['prog'],'速さ',tp[:6],'拍子',J['meter'][:6])
    print('  おかしな音',[n for n in J['notes'] if n[0]<0 or n[1]<20 or not 24<=n[3]<=103][:10],'端のタイ',[(n.bar.no,n.v) for n in R.ev if n.tie is not None and n.tie.t!=n.t+n.d][:8])
