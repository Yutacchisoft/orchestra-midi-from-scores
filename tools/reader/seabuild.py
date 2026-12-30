# ヴィヴァルディ「四季」全12楽章: seabuild.py 曲 楽章 出力.score
# A版(Mutopia)で作り、B版(H. Sawano)と違う所を印刷譜(Eulenburg/Kalmus #747617 #747627 #747634 #747644)で判定した
import os; os.environ['BADOK']='1'
from sea import *; import copy
from tomidi import play,pack
B_={ # 印刷譜がB版と同じだった所
(1,1):[(77,'Vn1')],(1,2):[(17,'So')],
(1,3):[(17,'So'),(45,'So'),(47,'So'),(61,'Va'),(62,'So'),(62,'Vc'),(62,'Vn1'),(63,'Va'),(63,'Vc'),(63,'Vn2'),(80,'So'),(80,'Vn1'),(80,'Vn2'),(81,'So'),(81,'Vn1'),(81,'Vn2')],
(2,1):[(25,'Vc')],(2,2):[(8,'Va'),(9,'Va')],(2,3):[(64,'Vc'),(65,'Vc'),(66,'Vc'),(85,'Vn1'),(112,'So')],
(3,1):[(2,'So'),(2,'Vn1'),(2,'Vn2'),(20,'So'),(59,'Vc'),(60,'Vn2'),(69,'Vn2'),(70,'So')],
(3,3):[(38,'So')]+[(b,'So') for b in range(62,69)]+[(78,'So'),(94,'Va'),(94,'Vn1'),(95,'Va'),(95,'Vn1'),(96,'Vn1')],
(4,2):[(6,'Vn2'),(8,'Vn2'),(9,'Vn1'),(9,'Vn2'),(15,'Vn2')],
(4,3):[(70,'Vn1'),(85,'So')]+[(b,'So') for b in range(73,80)]}
ONE={(4,3):[(89,'Va',Q(0),59),(126,'So',Q(5,4),82)]}
# チェロ独りの所: B版のコントラバスの段が休みで、しかも独奏の区間（そのほかは印刷譜どおり「チェロとコントラバス」）
CB={(1,1):[(5,6),(12,14),(33,40),(46,55),(81,83)],(1,3):[(4,12),(28,28),(31,33),(62,70),(87,89)],(2,1):[(1,30),(52,57),(171,173)],(3,1):[(4,6),(12,13)],(4,1):[(1,11)],(4,3):[(25,41),(48,50)]}
T={ # 速さ（4分音符の数/分）。楽譜には言葉しか無いので、よくある演奏の速さにした
(1,1):[(1,0,100)],(1,2):[(1,0,44)],(1,3):[(1,0,126)],
(2,1):[(1,0,44),(31,0,104),(52,0,52),(90,0,62),(116,0,44),(155,0,64)],(2,2):[(1,0,44),(3,2,112),(5,0,44),(8,2,112),(10,0,44),(16,0,112),(17,2,44),(20,0,112),(21,2,44)],(2,3):[(1,0,144)],
(3,1):[(1,0,100),(89,2,58),(106,0,116)],(3,2):[(1,0,46)],(3,3):[(1,0,96)],
(4,1):[(1,0,84)],(4,2):[(1,0,48)],(4,3):[(1,0,92),(25,0,72),(48,0,96),(101,0,56),(120,0,104)]}
NAME={1:'春',2:'夏',3:'秋',4:'冬'}
def merged(i,k):
    A=get('a',i,k); B=get('b',i,k); ab={b.no:b for b in A.B}; cell=defaultdict(list); cb=defaultdict(list); uid={}
    for n in A.ev: cell[n.bar.no,n.part].append(n); uid.setdefault(n.part,n.uid)
    for n in B.ev: cb[n.bar.no,n.part].append(n)
    f=lambda L:sorted((n.t-n.bar.t,n.m) for n in L)
    for c in B_.get((i,k),[]):
        a,b=cell[c],cb[c]; assert b and f(a)!=f(b),(c,f(a),f(b))
        a=sorted(a,key=lambda n:(n.t,n.m)); q=sorted(b,key=lambda n:(n.t-n.bar.t,n.m))
        if [n.t-n.bar.t for n in a]==[n.t-n.bar.t for n in q] and all(x.d==y.d for x,y in zip(a,q)):
            for x,y in zip(a,q): x.m=y.m
        else:
            dead={id(n) for n in a}; A.ev=[n for n in A.ev if id(n) not in dead]
            for n in A.ev:
                if n.tie is not None and id(n.tie) in dead: n.tie=None
            for y in q:
                n=copy.copy(y); n.bar=ab[c[0]]; n.t=n.bar.t+y.t-y.bar.t; n.uid=uid[c[1]]; n.tie=None; A.ev.append(n)
        cell[c]=[n for n in A.ev if (n.bar.no,n.part)==c]
    for b,p,t,m in ONE.get((i,k),[]):
        x=[n for n in cell[b,p] if n.t-n.bar.t==t]; assert len(x)==1; x[0].m=m
    if (i,k)==(3,3): # 60・61小節の和音も「segue」=前と同じ分散和音（印刷譜 59小節の形）
        for n in A.ev:
            if n.part=='So' and 60<=n.bar.no<=68: n.tr=0; n.trl=False
        for b in (60,61):
            for n in cell[b,'So']: A.ev.remove(n)
            for j in range(18):
                y=[n for n in cell[62,'So'] if n.t-n.bar.t==Q(j,12)]; assert len(y)==1
                n=copy.copy(y[0]); n.bar=ab[b]; n.t=n.bar.t+Q(j,12); n.tie=None; n.m=[86,77,67,55,67,77][j%6] if b==60 else [86,76,67,55,67,76][j%6]; A.ev.append(n)
    if (i,k)==(1,3):
        for y in B.ev:
            if y.bar.no==3 and (y.tr or y.trl):
                for n in cell[3,y.part]:
                    if n.t-n.bar.t==y.t-y.bar.t: n.tr=y.tr; n.trl=y.trl
    A.ev.sort(key=lambda n:n.t); return A,B,uid
def words(i,k,R):
    out=defaultdict(list); no=0
    for s in movements(P+f'dl_sea{i}/s.pdf')[k-1]:
        for w in s.tx:
            t=w.t if hasattr(w,'t') else str(w); l=t.lower()
            m='p' if 'piano' in l or 'pianiss' in l else 'f' if 'forte' in l or 'tutti' in l or 'solo' in l and 'tasto' not in l else None
            if 'più piano' in l or 'pianiss' in l: m='pp'
            if not m or 'gir forte' in l or 'correr' in l: continue
            j=sum(1 for x in s.bars if x<=w.x+3)+no+1; u=min(range(len(s.S)),key=lambda u:abs((s.S[u].t+s.S[u].b)/2-w.y))
            out[u].append((j,w.x,m,'solo' in l))
        no+=len(s.bars)
    return out
def make(i,k,out):
    R,B,uid=merged(i,k); ps=['So','Vn1','Vn2','Va','Vc']; W=words(i,k,R); tb={b.no:b for b in R.B}; n0=len(R.B)
    V={'p':'p','f':'f','pp':'pp'}; al=defaultdict(list)
    for u,L in W.items():
        for j,x,m,solo in L:
            c=[n for n in R.ev if n.bar.no==j and n.part==ps[u]] or [n for n in R.ev if n.bar.no==j]
            t=min(c,key=lambda n:abs(n.x-x)).t if c else tb[j].t; al[t].append((ps[u],m,solo))
    first='f' if (i,k) not in {(1,2),(2,1),(2,2),(3,2),(4,2)} else 'pp' if (i,k)==(2,1) else 'p'; R.dyn=defaultdict(list)
    for p in ps:
        if p in uid: R.dyn[uid[p]]=[(Q(0),'f' if p=='So' and k==2 and i in(1,2,4) or (i,k)==(1,2) and p=='Va' or (i,k)==(4,2) and p in('Vn1','Vn2') else first)]
    for t,L in sorted(al.items()):
        for p,m,solo in L:
            if p in uid and t>0: R.dyn[uid[p]]=[q for q in R.dyn[uid[p]] if q[0]!=t]+[(t,m)]
    if (i,k)==(1,2): R.dyn={u:q[:1] for u,q in R.dyn.items()}
    tp=[(tb[b].t+x,q) for b,x,q in T[i,k]]; qp=lambda t:[q for a,q in tp if a<=t][-1]; L=R.B[-1].t+R.B[-1].len; t0=list(tp)
    for t in sorted({n.t for f in R.fer for n in [min((n for n in R.ev if n.d>=Q(1,2)),key=lambda n:abs(n.t-f[0]))]}): # フェルマータは長めに
        if t<L-R.B[-1].len: e=max(n.t+n.d for n in R.ev if n.t==t); q=[v for x,v in t0 if x<=t][-1]; tp=[a for a in tp if not t<=a[0]<e]+[(t,q*.6)]+([] if any(a[0]==e for a in tp) else [(e,q)]); tp.sort()
    q=qp(L); z=R.B[-1]
    if (i,k)!=(2,3): tp+=[(L-z.len-(R.B[-2].len/2),q*.92),(z.t,q*.75)]
    tp=list(dict(tp).items()) # 同じ時刻の速さは1つだけ（後から足したゆっくりが優先）
    D=play(R,'ms',R.order,sorted(tp),f'ヴィヴァルディ「四季」より {NAME[i]} 第{k}楽章',[])
    bal=dict(So=10,Vn1=-4,Vn2=-8,Va=-6,Vc=-6)
    N=[(a,d,p,m,max(20,min(118,v+bal[p]))) for a,d,p,m,v in D['notes']]
    has={n.bar.no for n in B.ev if n.part=='Cb'}|{b for a,z in CB.get((i,k),[]) for b in range(a,z+1)}; bar=lambda t:[b.no for b in R.B if b.t<=t+Q(1,1000)][-1]
    N+=[(a,d,'Cb',m-12 if m-12>=28 else m,max(20,v-10)) for a,d,p,m,v in N if p=='Vc' and bar(a) in has]
    D['notes']=sorted(N,key=lambda n:(n[0],n[2],n[3])); D['ctl']=[]
    if (i,k)==(4,2): D['prog']=[(Q(0),'Vn1','pizz'),(Q(0),'Vn2','pizz')]
    J=pack(D,out,compound=False) if (i,k)!=(1,3) else pack(D,out,compound=True)
    N=J['notes']; sec=0; x=sorted(J['tempo']); E=J['length'] if 'length' in J else float(L)*1920
    for (a,q),b in zip(x,x[1:]+[[E,0]]): sec+=(b[0]-a)/1920*60/q
    print(i,k,len(N),'音',dict(Counter(n[2] for n in N)),'強さ',min(n[4] for n in N),max(n[4] for n in N),f'{sec:.0f}秒',); return R
if __name__=='__main__': make(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
