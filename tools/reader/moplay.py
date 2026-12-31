# スメタナ『モルダウ』を演奏データにする。moplay.py 出力ファイル
from mofix import *
from swplay import share,ramp
from tomidi import play,pack
import json,sys
ORDER=list(range(1,80))+list(range(55,428)) # 印刷譜の55小節と79小節にくり返し記号がある（打ち直し版は書き落とし）
VC2={b for b in range(1,428)}
def data():
    R,f=fixed(); assert not f.bad,f.bad; R.order=ORDER; bt=lambda no,x=0:R.B[no-1].t+Q(x); no_=lambda t:next(b.no for b in reversed(R.B) if b.t<=t+Q(1,8))
    # 「チェロ2とコントラバス」が1つの段の所は、コントラバスも弾く（書かれた高さの1オクターブ下が鳴る）
    J={n.bar.no for n in R.ev if R.M[n.si].lab[n.i].startswith('VC.2')}; pg={b.no for b in R.B if R.M[b.sys].page in VCB}; new={}
    for n in list(R.ev):
        if n.part=='Vc' and R.M[n.si].lab[n.i].startswith('VC.2'): q=copy.copy(n); q.part='Cb'; q.uid=('Cb',0); q.m-=12; q.art=set(n.art); q.gr=list(n.gr); q.after=[]; new[id(n)]=q; R.ev.append(q)
    for a,q in new.items():
        if q.tie is not None: q.tie=new.get(id(q.tie)) or next((x for x in R.ev if x.part=='Cb' and x.t==q.t+q.d and x.m==q.m),None)
    for n in R.ev: # 段が分かれる所をまたぐタイ
        if n.part=='Cb' and n.tie is not None and n.tie.part!='Cb': n.tie=None
    have={(t,k) for t,k in R.dyn['Cb',0]}
    R.dyn['Cb',0]+=[(t,k) for t,k in R.dyn['Vc',1] if no_(t) in pg and (t,k) not in have]; R.hair+=[(('Cb',0),*h[1:]) for h in R.hair if h[0]==('Vc',1) and no_(h[1]) in pg]
    # 別々に読まれた ff+f は fff、pp+p は ppp
    for u,L in R.dyn.items():
        o=[]
        for t,k in sorted(L):
            if o and t-o[-1][0]<Q(1,2) and (o[-1][1],k) in(('ff','f'),('pp','p')): o[-1]=(o[-1][0],o[-1][1]+k)
            else: o.append((t,k))
        R.dyn[u]=o
    def setd(u,no,k,x=0): t=bt(no,x); R.dyn[u]=[q for q in R.dyn[u] if abs(q[0]-t)>=Q(1,2)]+[(t,k)]
    # 印刷譜の強弱（打ち直し版で別の記号になっている所）
    for u in(('Fl',0),('BTb',0)): setd(u,271,'fp')
    for u in(('Vc',1),('Cb',0)): setd(u,271,'fp'); setd(u,279,'fp')
    for u in(('Fg',0),('BTb',0),('Tim',0)): setd(u,279,'fp')
    setd(('Vn2',0),271,'ff'); setd(('Vn2',0),295,'ff'); setd(('BTb',0),275,'f')
    setd(('BD',0),271,'p'); setd(('BD',0),279,'p'); setd(('BD',0),321,'f'); setd(('BD',0),359,'ff')
    # 飾り: 打ち直し版の「tr」のうち、フルートの3つは「8」（1オクターブ上）の見まちがい。大太鼓の tr は連打
    for n in R.ev:
        if n.part=='Fl': n.trl=None
        if n.part in('BD','Tri') and n.trl is not None: n.trl=None; n.tr=3 if n.part=='BD' else 0
        if n.part in('Tim','Tri','BD') and n.tr: n.tr=3; n.tru=Q(1,8) if n.part!='BD' else Q(1,6)
        if n.bar.no in(125,133,149) and n.t-n.bar.t==Q(3,2) and n.part in('Fl','Ob','Cl','Vn1','Vn2'): # 〰: すぐ上の音にさっと触れる
            if n.part!='Cl' and n.part not in('Fl','Ob') or n.h.y==max(h.y for h in n.e.h): n.trl=('mor',None)
    # ビオラ 95〜97小節: 2つの音を速く行き来する
    E=[n for n in R.ev if n.part=='Va' and n.bar.no in(95,96,97)]; new=[]; u=Q(1,6)
    for b in(95,96,97):
        for h0 in(Q(0),Q(3,2)):
            L=sorted([n for n in E if n.bar.no==b and n.t-n.bar.t==h0],key=lambda n:n.x); assert len(L)>=2,(b,len(L)); xs=sorted({round(n.x) for n in L}); A=[n for n in L if round(n.x)==xs[0]]; B_=[n for n in L if round(n.x)!=xs[0]] or A
            for j in range(9):
                for n in(A if j%2==0 else B_): q=copy.copy(n); q.t=n.bar.t+h0+u*j; q.d=u; q.tie=None; q.gr=[]; q.after=[]; q.tr=0; q.leg=True; q.art=set() if j else set(n.art); new.append(q)
    R.ev=[n for n in R.ev if n not in E]+new
    R.prog+=[(bt(80),('Cb',0),'arco'),(bt(271),('Cb',0),'arco')]
    if not any(p[1]==('Cb',0) and p[0]==bt(73) for p in R.prog): R.prog.append((bt(73),('Cb',0),'pizz')) # 印刷譜 73小節
    # 弦の細かい刻みは、1秒に約10回にする
    for n in R.ev:
        if n.tr and n.part in('Vn1','Vn2','Va','Vc') and n.tr+max(len(n.e.beam),n.e.fl)>=3 and n.d>Q(1,2): n.tru=Q(1,6)
    share(R)
    # 速さ: 楽譜は言葉だけ。ふつうの演奏の速さから決めた（♩=1分間の数。8分の6は付点4分の1.5倍）
    T=[(bt(1),108)]+ramp(bt(116),bt(118),106,84,6)+[(bt(118),80)]+ramp(bt(173),bt(181),80,70,6)+[(bt(181),72),(bt(185),78)]+ramp(bt(237),bt(239),80,100,6)+[(bt(239),108)]+ramp(bt(269),bt(271),108,114,4)+[(bt(271),116),(bt(333),146),(bt(359),138),(bt(375),146)]+ramp(bt(422),bt(425),140,84,9)+[(bt(425),50),(bt(426),92)]
    D=play(R,None,R.order,T,'スメタナ モルダウ',[])
    # 大太鼓とシンバル: 印刷譜の段の名前どおり（271〜280・311〜316小節は大太鼓だけ、303小節はシンバルだけ、あとは両方）
    out=[]; pos=[];t=Q(0)
    for b in ORDER: pos.append((t,b)); t+=R.B[b-1].len
    import bisect
    at=lambda x:pos[bisect.bisect_right(pos,(x+Q(1,50),999))-1][1]
    # 月の光の所のハープの和音は、下から順にはじく（波線は最初の2つだけに書いてあり、あとも同じように続ける）
    G=defaultdict(list); o=[]
    for n in D['notes']: (G[n[0]] if n[2]=='Ha' and 189<=at(n[0])<=228 else o).append(n)
    for t,L in G.items():
        L.sort(key=lambda n:n[3]); u=Q(1,18) if len(L)>=5 else 0; o+=[(t+u*j,max(d-u*j,Q(1,4)),p,m,v) for j,(_,d,p,m,v) in enumerate(L)]
    D['notes']=o
    for t,d,p,m,v in D['notes']:
        if p=='Tri': out.append((t,d,'Dr',81,max(20,v-14)))
        elif p=='BD':
            b=at(t); 
            if b!=303: out.append((t,d,'Dr',36,v))
            if b==303 or b>=323: out.append((t,max(d,Q(2)),'Dr',57,v-8))
            elif b in(321,322) and t.denominator in(1,2): out.append((t,d,'Dr',57,max(30,v-34)))
        else: out.append((t,d,p,m,v))
    D['notes']=sorted(out,key=lambda n:(n[0],n[2],n[3])); D['ctl']=[c for c in D['ctl'] if c[0]<=D['length'] and c[1] not in('Tri','BD')]
    return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1],True); json.dump(ORDER,open(sys.argv[1]+'.bars.json','w')); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    N=J['notes']; print('音',len(N),'分 %d:%02d'%divmod(int(s),60),dict(Counter(n[2] for n in N)),'強さ',min(n[4] for n in N),max(n[4] for n in N),'拍子',J['meter'])
    print('音域',{p:(min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in sorted({n[2] for n in N})}); print('おかしな音',[n for n in N if n[0]<0 or n[1]<20][:8],'端のタイ',[(n.bar.no,n.uid,str(n.t+n.d-n.tie.t)) for n in R.ev if n.tie is not None and n.tie.t!=n.t+n.d][:20],'奏法',[(round(float(a),1),p,w) for a,p,w in D['prog']])
    z=[]; t=Q(0)
    import bisect
    sec=lambda x:sum(float(min(x,b)-a)*60/q for (a,q),b in zip(tp,[y[0] for y in tp[1:]]+[D['length']]) if a<x)
    for b in ORDER:
        if b in(40,55,80,118,181,239,271,333,359,426): z.append((b,'%d:%02d'%divmod(int(sec(t)),60)))
        t+=R.B[b-1].len
    print(z)
