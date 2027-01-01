# ホルスト『木星』を演奏データにする。juplay.py 出力ファイル
from jufix import *
from swplay import share,ramp
import tomidi
from tomidi import play,pack
import json,sys,bisect
ALIAS=dict(Picc='Fl',CA='Ob',BCl='Cl',Cfg='Fg',BTb='Tb',TTu='Hn',Gl='Ha') # MIDIのチャンネルは16までなので、いっしょの席に座るパート
ROLL=('Tim','Tri','Tamb','Cym','BD')
def data():
    R,f=fixed(); assert not f.bad,f.bad; bt=lambda no,x=0:R.B[no-1].t+Q(x); R.order=[b.no for b in R.B]
    no_=lambda t:R.B[bisect.bisect_right([b.t for b in R.B],t)-1].no
    U={n.uid for n in R.ev}; P=lambda ps:[u for p in ps.split() for u in sorted(U) if (u[0]==p if not p[-1].isdigit() or p in('Vn1','Vn2') else 0)]
    for u,L in R.dyn.items(): # 別々に読まれた ff+f は fff、pp+p は ppp
        o=[]
        for t,k in sorted(L):
            if o and t-o[-1][0]<=Q(1,2) and {o[-1][1],k} in({'ff','f'},{'pp','p'}): o[-1]=(o[-1][0],max(o[-1][1],k,key=len)+min(o[-1][1],k,key=len))
            else: o.append((t,k))
        R.dyn[u]=o
    def setd(us,no,k,x=0):
        t=bt(no,x)
        for u in(P(us) if isinstance(us,str) else us): R.dyn[u]=[q for q in R.dyn.get(u,[]) if not t-Q(1,2)<=q[0]<t+Q(3,4)]+[(t,k)]
    # 印刷譜の強弱（打ち直し版で別の記号になっている所・書き落とし）
    setd([('Hn',j) for j in range(4)],29,'f'); setd('Vn2',54,'f'); setd('BCl',77,'f'); setd('Vc',96,'p'); setd('CA',100,'p'); setd('Vn1 Vn2 Va Vc Cb',108,'f')
    setd('Picc Fl Ob CA Cl BCl Fg Cfg Tp Tb BTb TTu Tu Cym Vn1 Vn2 Va Vc Cb',156,'fff'); setd('Hn',160,'fff'); setd('Tim',164,'fff',1)
    setd('Cfg',172,'p',1); setd('BCl',179,'p'); setd('Vn1 Vn2 Va Vc',192,'pp'); setd('Vn2',217,'f',2); setd('Vn1 Vn2',235,'pp'); setd('Tp',255,'mp')
    setd('Picc Fl Ob CA Cl Hn Tp Tri Cym Vn1 Vn2 Va Vc',259,'fff'); setd('BCl Fg Cfg Tp Tb BTb TTu Tu Tim Vc Cb',262,'fff'); setd('BCl Fg Cfg BTb',269,'p',1); setd('Vn1 Vn2',295,'mf'); setd('Cym',299,'p')
    setd('Cl',315,'mf',1); setd('Fg',329,'p'); setd('Tamb',356,'f'); setd([('Tim',1)],364,'mf'); setd([('Tim',0)],365,'mf')
    setd('Picc Fl Ob Cl Tp Vn1 Vn2 Tamb',395,'fff'); setd('Tb BTb TTu Tu Cb Va Vc BCl CA Cfg',395,'ff'); setd([('Tim',0)],395,'ff'); setd('Tb BTb Tim Cb',399,'fff'); setd([('Tp',3)],399,'fff'); setd('Hn TTu',403,'fff'); setd('Cym',407,'fff'); setd('BD',409,'fff')
    def hair(us,a,x,b,y,s): R.hair+=[(u,bt(a,x),bt(b,y),s) for u in P(us)]
    hair('Tp',256,0,259,0,1); hair('Tim',270,0,272,0,1); hair('Tb',302,0,304,0,1); hair('Vn1 Vn2',314,0,315,0,-1); hair('Tb BTb TTu Tu BD',393,0,395,0,1); hair('Tim',393,0,395,0,1); hair('Cym',299,0,304,1,1)
    setd('Cym',304,'f',1)
    d=sorted({q for u in P('Ha') for q in R.dyn.get(u,[])})
    for u in P('Ha'): R.dyn[u]=list(d)
    share(R)
    # 速さ: 楽譜は言葉と「前の音符＝次の音符」だけ。ふつうの演奏の速さから決めた（♩=1分間の数）
    T=[(bt(1),136)]+ramp(bt(61),bt(64,Q(3,2)),134,112,6)+[(bt(64,Q(3,2)),84),(bt(65),134),(bt(108),136)]+ramp(bt(132),bt(140),136,154,8)+[(bt(140),166),(bt(156),136)]+ramp(bt(232),bt(234),72,64,4)+[(bt(234),136),(bt(259),120),(bt(279),134)]+ramp(bt(300),bt(304,Q(3,2)),134,150,6)+[(bt(304,Q(3,2)),100),(bt(305),114)]+ramp(bt(307),bt(309),116,132,4)+[(bt(309),134),(bt(348),202),(bt(388),66)]+ramp(bt(393),bt(395),70,112,6)+[(bt(395),176)]
    T+=[(bt(194),72)]; T.sort(); qpm=lambda t:[q for a,q in T if a<=t][-1]
    R.ev=[n for n in R.ev]
    for n in R.ev:
        if n.part not in ROLL and n.trl: n.trl=None # 393小節のチューバに付いた tr は、すぐ下のティンパニのもの
        if n.alt: n.alt=2 # 2つの音の速い行き来は、1秒に約9回
        if n.part in ROLL and (n.trl or n.tr): n.trl=None; n.tr=3; n.tru=Q(1,int(60000/qpm(n.t)/(62 if n.part in('Tim','Tri') else 72 if n.part=='Tamb' else 90)))
        elif n.tr and n.part in('Vn1','Vn2','Va','Vc','Cb'): n.tru=Q(1,max(4,round(60000/qpm(n.t)/95))) if n.tr+max(len(n.e.beam),n.e.fl)>=3 else None # 弦の細かい刻みは1秒に約10回
    tomidi.SH.clear(); tomidi.SH.update(ALIAS)
    for n in R.ev:
        if n.part=='Glk': n.part='Gl'
    D=play(R,None,R.order,T,'ホルスト 木星（組曲『惑星』から）',[])
    out=[]
    for t,d,p,m,v in D['notes']:
        if p=='Tri': out.append((t,d,'Dr',81,max(20,v-14)))
        elif p=='Tamb': out.append((t,d,'Dr',54,max(20,v-10)))
        elif p=='Cym': b=no_(t); out.append((t,d if 299<=b<304 else max(d,Q(2)),'Dr',57,max(20,v-(30 if 299<=b<=304 and t<bt(304,1) else 6))))
        elif p=='BD': out.append((t,d,'Dr',36,v))
        else: out.append((t,d,p,m,v))
    D['notes']=sorted(out,key=lambda n:(n[0],n[2],n[3])); D['ctl']=[c for c in D['ctl'] if c[0]<=D['length'] and c[1] not in ROLL[1:]]
    return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); json.dump(R.order,open(sys.argv[1]+'.bars.json','w')); tp=D['tempo']
    ends=[x[0] for x in tp[1:]]+[D['length']]; sec=lambda x:sum(float(min(x,b)-a)*60/q for (a,q),b in zip(tp,ends) if a<x)
    N=J['notes']; print('音',len(N),'分 %d:%02d'%divmod(int(sec(D['length'])),60),dict(Counter(n[2] for n in N)),'強さ',min(n[4] for n in N),max(n[4] for n in N),'拍子',J['meter'])
    print('音域',{p:(min(n[3] for n in N if n[2]==p),max(n[3] for n in N if n[2]==p)) for p in sorted({n[2] for n in N})}); print('おかしな音',[n for n in N if n[0]<0 or n[1]<20][:8],'端のタイ',[(n.bar.no,n.uid,str(n.t+n.d-n.tie.t)) for n in R.ev if n.tie is not None and n.tie.t!=n.t+n.d][:20])
    no=lambda t:R.B[bisect.bisect_right([b.t for b in R.B],t)-1].no
    print('奏法',[(no(a),p,w) for a,p,w in D['prog']]); print('時刻',[(b,'%d:%02d'%divmod(int(sec(R.B[b-1].t)),60),float(R.B[b-1].t)) for b in(1,65,108,140,156,194,234,259,279,305,348,388,395)])
    for a in range(1,410,12): # 12小節ごとの平均の強さ
        G=defaultdict(list)
        for t,d,p,m,v in D['notes']:
            if a<=no(t)<a+12: G[p].append(v)
        print(a,{p:round(sum(v)/len(v)) for p,v in sorted(G.items())})
