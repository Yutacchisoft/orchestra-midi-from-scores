# 組曲の書き起こしに使う共通の道具。文字で書いた楽譜を、拍数・タイを確かめながら演奏データ（.score）にする
# 書き方: 長さ省略=1（8分音符） r=休み ^=次の音へタイ ~=次の音へなめらかに (x,y)=前の飾り {n}a,b,c=長さnの中に3連 T=トリル >=強く %=前の小節と同じ
import re,json,zlib
from bisect import bisect_right
from fractions import Fraction as Q
from collections import defaultdict
ST=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); AC={'#':1,'b':-1,'n':0}
KEYS={-4:'BEAD',-3:'BEA',-2:'BE',-1:'B',0:'',1:'F',2:'FC',3:'FCG',4:'FCGD',5:'FCGDA'}
def pitch(w,fl):
    m=re.fullmatch(r'([A-G])([#bn]?)(\d)',w); assert m,w
    a=AC[m[2]] if m[2] else (m[1] in KEYS[fl])*(1 if fl>0 else -1); return 12*(int(m[3])+1)+ST[m[1]]+a
class Bars: # 途中で拍子が変わる曲の小節。BAR の代わりに渡す。L=各小節の8分音符の数
    def __init__(s,L): s.L=L; s.T=[Q(0)]; [s.T.append(s.T[-1]+x) for x in L]
def start(BAR,b): return BAR.T[b-1] if isinstance(BAR,Bars) else (b-1)*BAR # 小節の頭の時刻
def size(BAR,b): return BAR.L[b-1] if isinstance(BAR,Bars) else BAR
def where(BAR,t): # 時刻→(小節, 小節の中の位置)
    if not isinstance(BAR,Bars): return int(t//BAR)+1,t%BAR
    b=min(len(BAR.L),max(1,bisect_right(BAR.T,t))); return b,t-BAR.T[b-1]
def rows(n,*b): return {n+i:x for i,x in enumerate(b)}
def events(S,TR,keysig,BAR): # S: [(パート,{小節:文字})] TR: {パート:(半音,調号の増減)} keysig(小節)=実音の調号
    O=[]
    for vi,(p,B) in enumerate(S):
        tr,dk=TR.get(p,(0,0)); prev=None
        for b in sorted(B):
            s=prev if B[b]=='%' else B[b]; prev=s; x=Q(0); k=keysig(b)+dk
            for w in s.split():
                if re.fullmatch(r'r[\d/]*',w): x+=Q(w[1:] or 1); continue
                gr=[]
                if w[0]=='(': g,w=w[1:].split(')'); gr=g.split(',')
                m=re.fullmatch(r'\{(\d)\}([^~]+)(~?)',w)
                if m:
                    L=m[2].split(',')
                    for i,q in enumerate(L): O.append((p,vi,b,x,Q(int(m[1]),3),[pitch(q,k)+tr],'','~' if i<2 or m[3] else '')); x+=Q(int(m[1]),3)
                    continue
                m=re.fullmatch(r'([A-G#bn\d+]+)(?::([\d/]+))?([T>]*)([~^]?)',w); assert m,(p,b,w); d=Q(m[2] or 1)
                for j,q in enumerate(gr): O.append((p,vi,b,x-Q(len(gr)-j,4),Q(1,4),[pitch(q,k)+tr],'','g'))
                O.append((p,vi,b,x,d,[pitch(q,k)+tr for q in m[1].split('+')],'^' if m[4]=='^' else '',m[3]+('~' if m[4]=='~' else ''))); x+=d
            assert x==size(BAR,b),(p,b,s,str(x))
    return O
def level(L,b): # [(小節,強さ)]。間は直線、同じ小節に2つ書けば急に変わる
    r=None
    for (a,u),(c,v) in zip(L,L[1:]):
        if a<=b<c: r=u+(v-u)*(b-a)/(c-a)
    return r if r is not None else (L[0][1] if b<L[0][0] else L[-1][1])
def perform(E,PART,G,BAL,BAR,TRILL,short=.6): # TRILL: {(パート,小節):(半音の幅, 終わりの飾り[高さ])}
    at=defaultdict(dict); name={}; N=[]; gt=defaultdict(set)
    for p,vi,b,x,d,K,tie,m in E:
        name[vi]=p; t=start(BAR,b)+x
        if 'g' in m: gt[PART.get(p,p)].add(t)
        for k in K: at[vi,k][t]=[d,tie,m]
    for (vi,k),L in at.items():
        p=PART.get(name[vi],name[vi]); dead=set(); T0=0
        for t in sorted(L):
            if t in dead: continue
            d,tie,m=L[t]; tb=[(t,d)]
            while tie:
                y=L.get(t+d); assert y,('タイの相手がない',p,where(BAR,t),k); dead.add(t+d); tb.append((t+d,y[0])); d+=y[0]; tie,m=y[1],m+y[2]
            wb,wx=where(BAR,t); v=level(G[p],float(wb+Q(wx)/size(BAR,wb)) if isinstance(BAR,Bars) else float(t/BAR)+1)+BAL.get(p,0)+(3 if wx==0 else 0)+(8 if '>' in m else 0)
            if 'T' in m:
                wide,end=TRILL[name[vi],wb]; n=int(d*4)-len(end); a=[k if j%2==0 else k+wide for j in range(n)]+end
                for j,z in enumerate(a): N.append((t+Q(j,4),Q(1,4),p,z,v-(4 if j%2 else 0)))
                continue
            if 'g' in m: N.append((t,d,p,k,v-8)); continue
            N.append((t,d if '~' in m else d*Q(97,100) if d>1 else d*Q(int(short*100),100),p,k,v))
    out=[]
    for t,d,p,k,v in N:
        for g in sorted(gt[p]):
            if t<g<t+d: d=g-t; break
        out.append((t,d,p,k,v))
    return sorted(out)
def save(path,title,N,tempo,meter,prog,end,U=960):
    J=[[round(t*U),max(60,round(d*U*Q(99,100))),p,k,max(16,min(120,round(v)))] for t,d,p,k,v in N]
    j=dict(title=title,ppq=1920,notes=J,tempo=[[round(t*U),float(q)] for t,q in tempo],meter=[[round(t*U),n] for t,n in meter] if isinstance(meter,list) else [[0,meter]],ctl=[],prog=sorted([round(t*U),p,w] for t,p,w in prog),length=round(end*U))
    open(path,'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9)); return J
def clashes(N,BAR,least=1): # 半音でぶつかる音（和音の読み違いを探す手がかり）
    R=set()
    for i,a in enumerate(N):
        for c in N[i+1:]:
            if c[0]>=a[0]+a[1]: break
            if min(a[0]+a[1],c[0]+c[1])-c[0]>=least and (a[3]-c[3])%12 in(1,11): R.add((where(BAR,c[0])[0],float(where(BAR,c[0])[1]),*sorted([(a[2],a[3]),(c[2],c[3])])))
    return sorted(R)
