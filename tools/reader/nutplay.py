# くるみ割り人形 組曲を演奏データにする。nutplay.py 曲の番号 出力ファイル
from nutfix import *
import copy,bisect
from tomidi import play,pack,LV
r=lambda a,b:list(range(a,b+1))
NAME={1:'小さな序曲',2:'行進曲',3:'金平糖の精の踊り',4:'トレパーク（ロシアの踊り）',5:'アラビアの踊り',6:'中国の踊り',7:'葦笛の踊り',8:'花のワルツ'}
ORDER={8:r(1,85)+r(70,137)+r(122,273)+r(258,353)} # くり返しは楽譜どおり。ほかの7曲にくり返しは無い
SPEED={1:114,2:144,3:56,4:144,5:46,6:112,7:66,8:108} # 楽譜には「アレグロ・ジュスト」のような言葉だけで数字は無い。ふつうの演奏の速さから決めた
SHARE={'BTb':'Tb'}
def words(k): # 「cre - scen - do」と「poco cresc.」も、だんだん強く、として読む
    for s in load(k):
        for w in s.tx:
            t=w.t.lower().strip()
            if t in('cre','poco cresc.'): w.t='cresc.'
            elif t=='morendo': w.t='dim.'
def data(k):
    words(k); R=fixed(k); R.T_=sum(b.len for b in R.B); n_=R.log['cresc/dim']; bt=lambda no,x=0:R.B[no-1].t+Q(x)
    ons=defaultdict(set)
    for n in R.ev: ons[n.uid].add(n.t)
    H=R.hair[:-n_] if n_ else R.hair; X=R.hair[-n_:] if n_ else []
    for u,a,e,s in X: # 言葉の「だんだん強く・弱く」は、次の強弱記号の所まで（16拍まで）続ける
        nx=[t for t,q in R.dyn.get(u,[]) if q in LV and a+Q(1,2)<t<=a+16]; H.append((u,a,max(min(nx),a+Q(1,2)) if nx else e,s))
    R.hair=H
    for p in('Ha','Cel'):
        if (p,1) in R.U or any(n.uid==(p,1) for n in R.ev): R.dyn[p,1]=list(R.dyn.get((p,0),[])); R.hair+=[(('%s'%p,1),a,b,s) for u,a,b,s in R.hair if u==(p,0)]
    pg=[]
    for t,u,w in R.prog:
        if k==1 and u[1]==1: pg.append((t,({'Vn1':'Vn3','Vn2':'Vn4','Va':'Va2'}[u[0]],0),w))
        else: pg.append((t,u,w))
    R.prog=pg
    for n in R.ev:
        if n.part=='Glk': n.part='Gl'
        if k==1 and n.uid[1]==1 and n.part in('Vn1','Vn2','Va'): n.part={'Vn1':'Vn3','Vn2':'Vn4','Va':'Va2'}[n.part]
        if n.part=='BTb': n.part='Tb'
    q=SPEED[k]; T=[(Q(0),q)]; ramp=lambda a,z,x,y,n:[(a+(z-a)*j/n,round(x+(y-x)*(j+1)/n)) for j in range(n)]
    if k==1: T+=[(bt(182,1),q/2)]
    if k==4: T+=ramp(bt(71),bt(81),144,172,10)+[(bt(81),184)]
    if k==5: T+=[(bt(99),44),(bt(101),40),(bt(102),32)]
    if k==6: T+=[(bt(32,3),q/2)]
    if k==8: T+=[(bt(17),84),(bt(29),76),(bt(30),66),(bt(31),58),(bt(33),44),(bt(34),160),(bt(38),184),(bt(353,Q(3,2)),110)]
    D=play(R,None,ORDER.get(k,r(1,len(R.B))),T,f'チャイコフスキー くるみ割り人形 {k} {NAME[k]}',[])
    if k==8: # カデンツァの和音と波線: 下から順にはじく
        a0,z0=float(bt(29)),float(bt(34)); G=defaultdict(list); o=[]
        for n in D['notes']: (G[n[0]].append(n) if n[2]=='Ha' and a0<=n[0]<z0 else o.append(n))
        for t,L in G.items():
            L.sort(key=lambda n:n[3]); u=Q(1,20) if len(L)>=4 else 0; o+=[(t+u*j,max(d-u*j,Q(1,4)),p,m,v) for j,(_,d,p,m,v) in enumerate(L)]
        D['notes']=sorted(o,key=lambda n:(n[0],n[2],n[3]))
    dr={'Tri':81,'Cym':57,'Tam':54}; D['notes']=[(t,d,'Dr' if p in dr else p,dr.get(p,m),v-(12 if p in('Tam','Tri') else 0)) for t,d,p,m,v in D['notes']]; D['ctl']=[c for c in D['ctl'] if c[0]<=D['length'] and c[1] not in dr]
    for t,d,p,m,v in D['notes']: assert v>0
    return R,D
if __name__=='__main__':
    k=int(sys.argv[1]); R,D=data(k); J=pack(D,sys.argv[2],k==5); json_=__import__('json'); json_.dump(ORDER.get(k,r(1,len(R.B))),open(sys.argv[2]+'.bars.json','w')); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    N=J['notes']; print(k,'音',len(N),'分 %d:%02d'%divmod(int(s),60),dict(Counter(n[2] for n in N)),'強さ',min(n[4] for n in N),max(n[4] for n in N),'拍子',J['meter'][:4])
    print('  音域',{p:(min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in sorted({n[2] for n in N})}); print('  おかしな音',[n for n in N if n[0]<0 or n[1]<20][:8],'端のタイ',[(n.bar.no,n.uid) for n in R.ev if n.tie is not None and n.tie.t!=n.t+n.d][:8],'奏法',[(round(float(a),1),p,w) for a,p,w in D['prog']][:60])
