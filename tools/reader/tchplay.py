# チャイコフスキー ピアノ協奏曲第1番 第1楽章: 読み取った総譜(#930777)のオーケストラ + 改訂版(#105370)に合わせたピアノ -> 演奏データ。tchplay.py 出力ファイル
from tchd import *
import tchfix as F, bisect, copy
from tomidi import play,pack
CH={'BTb':'Tb','PnX':'PnR'}
SCALE={'Fl':.92,'Ob':.86,'Cl':.8,'Fg':.92,'Hn':.94,'Tp':.95,'Tb':.98,'Tim':.95,'Vn1':.96,'Vn2':.93,'Va':.95,'Vc':1.0,'Cb':1.0}
E8=Q(1,2)
# 打ち直し版のオーケストラの誤りと見て、改訂版(#105370)に合わせた所: 小節, パート, 番号, 時刻, もとの音, 直した音
ORC=[(19,'Hn',1,0,'A3','Bb3'),(22,'Hn',2,0,'A3','Ab3'),(297,'Vc',0,0,'Bb2','B2'),(397,'Vn2',0,0,'C4','Db4'),(397,'Vn2',0,2,'C4','B3'),(410,'Fg',0,4,'Bb3','A3'),(410,'Fg',0,5,'B3','Bb3'),(410,'Cl',0,3,'Gb5','G5'),(411,'Cl',0,0,'Gb5','G5'),
 (437,'Tp',1,0,'D5','Db5'),(623,'Ob',0,1,'Eb4','D4'),(648,'Fl',0,0,'C6','D6'),(648,'Fl',1,0,'A5','Bb5'),(614,'Fl',0,3,'Eb6','F6'),(614,'Fl',1,3,'Eb6','C6'),(614,'Fl',0,Q(7,2),'A6',None),(614,'Fl',1,Q(7,2),'Eb6',None)]+[(b,'Hn',1,0,'B3','Bb3') for b in(620,628)]+[(b,'Hn',0,0,'C4','Db4') for b in(620,628)]+[(b,'Cb',0,0,'Bb1','B1') for b in range(390,413)]
def mk(part,b,t,d,m,ar=0): return Obj(part=part,uid=(part,0),i=0,si=0,bar=b,t=b.t+t,d=d,m=m,h=None,e=None,x=0,tie=None,gr=[],after=[],trl=None,art=set(),tr=0,alt=0,leg=True,oc=0,arp=ar)
def cad48():
    R=[];L=[]
    for o,h in((R,'R'),(L,'L')):
        c=F.CAD0[h]; o+=c[:2]+[(c[2][0],Q(3,2),c[2][2],'a')]
    for o,c in((R,F.CAD1[0]),(L,F.CAD1[1])): o+=[(t+3,d,K,m) for t,d,K,m in c]
    for o,c,n,x,z in((R,F.CAD2[0],F.CAD3[0],F.CAD3[2],F.CAD4[0]),(L,F.CAD2[1],F.CAD3[1],F.CAD3[3],F.CAD4[1])):
        o+=[(t+12,Q(1,2),K,m) for t,d,K,m in c]+[(Q(25,2)+i*Q(1,10),Q(1,10),[k],'') for i,k in enumerate(n)]+[(Q(29,2),Q(2),[F.P(x)],'')]+[(t+Q(33,2),d,K,m) for t,d,K,m in z]
    return Q(18),R,L
def build():
    M,R=load(); BB={b.no:b for b in R.B}; ins={48:[(48,)+cad48()],574:[(k,Q(4),F.FIX[k]['R'],F.FIX[k]['L']) for k in(574,574.1,574.2,574.3,574.4)],580:[],599:[(k,)+F.CADZ[k] for k in(599,599.1,599.2,599.3)]}
    for k in(598,600,601,602): ins[k]=[(k,)+F.CADZ[k]]
    O=Obj(B=[],ev=[],dyn=defaultdict(list),hair=[],prog=[],pos={}); T=Q(0); new={}
    for no in range(1,661):
        L=ins.get(no) 
        if L is None: L=[(no,BB[no].len,F.FIX[no]['R'],F.FIX[no]['L']) if no in F.FIX else (no,BB[no].len,None,None)]
        for k,l,r,h in L:
            b=copy.copy(BB[no]); b.t=T; b.no=len(O.B)+1; b.len=Q(l); b.src=k; O.B.append(b); O.pos[k]=T; new.setdefault(no,b); T+=l
            for part,c in(('PnR',r),('PnL',h)):
                if c is None: continue
                for t,d,K,m in c:
                    for j,q in enumerate(sorted(K)): O.ev.append(mk(part,b,t,d,q,(j,len(K)) if 'a' in m else 0))
    TB=[b.t for b in R.B]
    def mv(t):
        i=bisect.bisect_right(TB,t)-1; b=R.B[i]; k=b.no
        while k not in new: k+=1; t=b.t
        return new[k].t+min(t-b.t,new[k].len-Q(1,100))
    maps={}; cut=Counter(); used=set()
    for n in R.ev:
        no=n.bar.no; rel=t0=n.t-n.bar.t; pn=n.part in('PnR','PnL','PnX')
        if pn and (no in F.FIX or no in ins): continue
        if no==423 and n.part in('Tb','BTb') : cut['423小節のトロンボーン(空の段)']+=1; continue
        if pn and no in F.ADD and rel==0 and n.part=='PnL' and n.m<=min(max(F.ADD[no][0][2]),45): cut['低音の置きかえ']+=1; continue
        c=copy.copy(n); c.bar=new[no]; c.src=n; c.art=set(n.art); c.gr=list(n.gr); c.after=list(getattr(n,'after',[]) or []); c.tie=None; c.arp=0
        if no==339 and n.part=='Cl': c.d=Q(2,3)
        if 390<=no<=411 and n.part in('Hn','Cb','Tim'): c.d=n.d*Q(3,2) # 4/4 で書かれた段
        if no==411 and n.part=='Tb': rel=Q(9,2); c.d=Q(3,2)
        c.part=CH.get(n.part,n.part); c.t=c.bar.t+rel
        for b,h,t,x,y in F.SUB:
            if b==no and c.part=='Pn'+h and t==rel and c.m==F.P(x): c.m=F.P(y); cut['音の置きかえ']+=1; break
        z=next((q for q in ORC if q[0]==no and (q[1],q[2])==n.uid and q[3]==t0 and F.P(q[4])==n.m),None)
        if z: cut['オーケストラの直し']+=1; used.add(z)
        if z and z[5] is None: continue
        if z: c.m=F.P(z[5])
        maps[id(n)]=c; O.ev.append(c)
    for no,L in F.ADD.items():
        for t,d,K in L:
            for q in K: O.ev.append(mk('PnL',new[no],t,d,q))
    at=defaultdict(dict)
    for c in O.ev: at[c.part,c.m][c.t]=c
    for n in R.ev:  # タイ。片方が書き直した小節なら、同じ高さの音どうしをつなぐ
        x=n.tie
        if x is None: continue
        p=CH.get(n.part,n.part); a=maps.get(id(n)); z=maps.get(id(x))
        if a is None or z is None:
            if p[:2]!='Pn' or x.bar.no!=n.bar.no+1 or n.bar.no in ins or x.bar.no in ins: continue
            t=new[x.bar.no].t; z=at[p,x.m].get(t); a=a or next((c for q,c in at[p,x.m].items() if q<t and q+c.d==t),None)
            if a is None or z is None: continue
            cut['書き直した所のタイ']+=1
        if a is not z and a.t<z.t: a.tie=z
    print('使わなかった直し',set(ORC)-used)
    cb=sorted((c for c in O.ev if c.part=='Cb' and new[388].t<=c.t<=new[412].t),key=lambda c:c.t) # コントラバスの長いシ: 小節線ごとにタイ
    for a,z in zip(cb,cb[1:]):
        if a.m==z.m==35 and a.t+a.d==z.t: a.tie=z
    for u,L in R.dyn.items():
        for t,k in L: O.dyn[u].append((mv(t),k)); u[0]=='PnR' and O.dyn['PnL',0].append((mv(t),k))
    P=lambda b,x=0: O.pos[b]+x
    # 改訂版の強弱を足す
    for b,x,k in((48,0,'ff'),(48,8,'mf'),(48,12,'ff'),(108,0,'p'),(184,0,'mf'),(260,0,'f'),(263,0,'mf'),(292,0,'mf'),(419,0,'p'),(428,0,'mf'),(443,0,'f'),(538,0,'mf'),(574.1,0,'mp'),(574.3,0,'p'),(584,0,'f'),(598,0,'f'),(598,7,'mf'),(599,0,'pp'),(600,0,'pp'),(602,0,'p'),(606,0,'mf'),(608,0,'mf'),(623,0,'mf'),(653,0,'ff')):
        for h in('PnR','PnL'):
            t=P(b,x); O.dyn[h,0]=[q for q in O.dyn[h,0] if not t<=q[0]<t+Q(1,2)]+[(t,k)]
    for u,a,z,s in R.hair:
        for v in([('PnR',0),('PnL',0)] if u[0]=='PnR' else [u]): O.hair.append((v,mv(a),mv(z),s))
    O.prog=[(mv(t),u,w) for t,u,w in R.prog]
    O.cut=cut; O.R=R; return O
def tempo(O):
    P=lambda b,x=0: O.pos[b]+Q(x); T={}
    def s(b,q,x=0): T[P(b,x)]=q
    def ramp(b,x,c,y,q0,q1,n=6):
        a,z=P(b,x),P(c,y)
        for i in range(n): T[a+(z-a)*Q(i,n)]=q0+(q1-q0)*(i+.5)/n
    s(1,106); ramp(28,0,36,0,106,114,4); ramp(36,0,37,0,110,98,3); s(37,94)
    for b in(41,42,44,45,46): s(b,84); s(b,40,Q(1,2)); s(b,84,1)
    s(43,88); s(47,88); s(48,76); ramp(48,3,48,8,80,112,5); ramp(48,8,48,12,112,84,4); s(48,66,12); s(48,84,Q(25,2)); s(48,66,Q(29,2)); s(48,60,Q(33,2))
    s(49,88); s(51,106); s(61,108); ramp(100,0,108,0,104,86,8)
    s(108,132); ramp(182,0,184,0,132,108,4); s(184,104); ramp(203,0,204,0,100,84,4); s(204,106); s(218,132); ramp(259,0,260,0,126,104,4); s(260,86); s(261,72); s(263,72); s(264,84); ramp(266,0,266,2,78,58,4); s(266,38,2); s(266,96,3)
    s(267,104); ramp(290,0,291,2,104,84,4); s(291,46,2); s(291,100,3); s(292,116); ramp(318,0,328,0,118,134,6); s(328,136); ramp(356,0,357,0,122,96,4); s(357,122); ramp(365,0,388,0,122,132,8)
    s(390,198); s(412,132); ramp(466,0,471,0,130,108,5); s(471,92); ramp(487,0,491,0,96,120,4); s(491,132); ramp(532,2,533,2,118,100,3); s(533,100,2); ramp(536,0,537,0,98,84,3); s(537,80)
    s(538,96); ramp(560,0,563,0,94,80,5); s(563,88); ramp(574.1,0,574.3,0,88,80,4); s(574.3,78); ramp(574.4,0,575,0,76,64,3)
    for b in(575,577,579,582): s(b,78)
    for b in(576,578,581,583): ramp(b,0,b,4,82,102,4)
    s(584,104); s(588,110); ramp(594,0,596,0,110,104,2); ramp(596,0,597,4,96,72,6)
    s(598,60); s(598,84,Q(3,2)); s(598,72,4); s(598,116,7); s(598,60,10); s(598,72,Q(21,2)); s(598,44,Q(45,4)); s(598,50,Q(53,4))
    s(599,50); s(600,56); s(600,48,Q(13,4)); s(600,66,Q(9,2)); ramp(600,Q(27,2),600,15,60,46,3); s(601,50); s(601,36,Q(15,8)); s(601,46,4)
    s(602,72); ramp(603,0,606,0,80,126,6); s(606,132); s(630,136); s(645,140); ramp(657,0,660,0,132,112,4); s(660,80)
    return sorted(T.items())
PED=[(1,40),(49,77),(192,254),(260,266),(275,291),(357,389),(439,466),(491,574.4),(575,602),(630,660)]
def data():
    O=build(); tp=tempo(O); A={id(n):n.arp for n in O.ev}; qt=[t for t,_ in tp]
    qpm=lambda t:tp[max(0,bisect.bisect_right(qt,t)-1)][1]
    arp=defaultdict(dict)
    for n in O.ev:
        if n.arp: arp[n.t][n.part,n.m]=n.arp
    D=play(O,'ms',[b.no for b in O.B],tp,'チャイコフスキー ピアノ協奏曲第1番 第1楽章',[])
    out=[]; pf=[]
    for t,d,p,k,v in D['notes']:
        if p in('PnR','PnL'): pf.append([t,d,p,k,v])
        else: out.append((t,d,p,k,max(12,min(124,round(v*SCALE.get(p,1))))))
    top=defaultdict(int)
    for t,d,p,k,v in pf: top[t,p]=max(top[t,p],k)
    for n in pf:
        t,d,p,k,v=n; a=arp.get(t,{}).get((p,k))
        n[4]=v*(1.12 if p=='PnR' else 1.0)-(0 if k==top[t,p] or p=='PnL' else 7)
        if a:
            u=Q(round(.032*qpm(t)/60*960),960); x=min(a[0]*u,d*Q(1,2)); n[0]=t+x; n[1]=d-x
    # ペダル: 低い音が新しく鳴るまで、和音の音を残す。となりの高さの音が後で鳴れば、そこで切る
    pf.sort(key=lambda n:n[0]); st=[n[0] for n in pf]
    for a,z in PED:
        A0,Z0=O.pos[a],O.pos[z]+[b for b in O.B if b.src==z][0].len
        S=pf[bisect.bisect_left(st,A0):bisect.bisect_left(st,Z0)]; low=sorted({n[0] for n in S if n[2]=='PnL'}); m={t:min(n[3] for n in S if n[0]==t and n[2]=='PnL') for t in low}; pcs=defaultdict(set)
        for n in S: pcs[n[0]].add(n[3]%12)
        cur=set()
        ch=[]
        for i,t in enumerate(low):
            semi=any((x-y)%12 in(1,11) for x in pcs[t] for y in cur) # 半音でぶつかる和音に変わったら踏みかえる
            if not ch or t-ch[-1]>=4 or t-ch[-1]>=E8 and m[t]<=m[ch[-1]]+4 and m[t]<55 or semi: ch.append(t); cur=set()
            cur|=pcs[t]
        ch.append(Z0)
        for i,n in enumerate(S):
            j=bisect.bisect_right(ch,n[0]); e=ch[j] if j<len(ch) else Z0; e=min(e,n[0]+4)
            for q in S[i+1:]:
                if q[0]>=e: break
                if q[0]>n[0]+Q(1,50) and 0<abs(q[3]-n[3])<=2: e=q[0]; break
            if e-n[0]>n[1]: n[1]=(e-n[0])*Q(98,100)
    G=defaultdict(dict)
    for t,d,p,k,v in pf: o=G[k].get(t); G[k][t]=(max(d,o[0]),max(v,o[1])) if o else (d,v)
    for k,h in G.items():
        L=sorted(h)
        for t,nx in zip(L,L[1:]+[None]):
            d,v=h[t]
            if nx is not None: d=min(d,(nx-t)*Q(97,100))
            out.append((t,d,'Pf',k,max(14,min(124,round(v)))))
    D['notes']=sorted(out,key=lambda n:(n[0],n[2],n[3])); D['ctl']=[c for c in D['ctl'] if c[1] not in('PnR','PnL')]; return O,D
if __name__=='__main__':
    O,D=data(); J=pack(D,sys.argv[1]); N=J['notes']; tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[t for t,_ in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    print(len(N),'音',Counter(n[2] for n in N),'小節',len(O.B),'分',round(s/60,2),dict(O.cut)); sp=lambda t:[q for x,q in tp if x*1920<=t][-1]
    print('短い',[(n[2],n[3],round(n[0]/1920,2)) for n in N if n[1]/1920*60/sp(n[0])<.02][:10],'ctl',len(D['ctl'])); print({p:(min(n[4] for n in N if n[2]==p),max(n[4] for n in N if n[2]==p),min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in dict.fromkeys(n[2] for n in N)})
    json.dump([b.src for b in O.B],open(sys.argv[1]+'.bars.json','w'))
