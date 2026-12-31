# 伴奏のない弦楽器1本の曲の共通部分: 1段の楽譜の突き合わせ（read1, check1）と、演奏データ作り（play）
from draw import *; from piano import bar,curve; from lychk import NF,BASE,nm
from collections import Counter,defaultdict
from fractions import Fraction as Q
import re,json,zlib
def clean(t): return re.sub(r'[\[\]&]','',t)
def slurs(t):
    """スラーの始まりから、最後の音の1つ前まで=次の音へつなぐ音の番号"""
    on=False; r=set()
    for i,w in enumerate(t.split()):
        if '[' in w: on=True
        if ']' in w: on=False
        if on: r.add(i)
        if '&' in w: on=False # 次の小節までつなぐ
    assert not on,t; return r
TEX={'\x07':'noteheads','\x08':'noteheads','\t':'noteheads','4':'sharp accid','\\':'sharp accid','^':'accid','6':'accid','G':'clefs.G'} # MusiXTeX の字体
def read1(fn,pages=None,clef0=18,nkey=1,tex=False,join=False):
    """tex: MusiXTeX で作った楽譜。join: 行の終わりに小節線が無いとき、次の行の頭とつなぐ"""
    p=PDF(fn); OUT=[]; carry=None
    for n,k in enumerate(p.pages(),1):
        if pages and n not in pages: continue
        G,LN,FL,CV=draw(p,k)
        if tex: G=[tuple(g[:5])+('@'+TEX[g[5]],)+tuple(g[6:]) for g in G if g[2]=='TeXMUSIX20-Regular' and g[5] in TEX]
        else: G=[tuple(g[:5])+('@'+NF[g[5].replace('\uf03f','?')],)+tuple(g[6:]) for g in G if g[5].replace('\uf03f','?') in NF and g[2] in('EngraverFontSet','Opus','Maestro','NorfolkStd','OpusStd')]
        big=max((float(g[4]) for g in G),default=0)
        H=[(min(l[0],l[2]),l[1],max(l[0],l[2])) for l in LN if abs(l[1]-l[3])<.1 and abs(l[2]-l[0])>150]+[(min(a[0] for a in f),(min(a[1] for a in f)+max(a[1] for a in f))/2,max(a[0] for a in f)) for f in FL if max(a[0] for a in f)-min(a[0] for a in f)>150 and max(a[1] for a in f)-min(a[1] for a in f)<1]
        hl=[]
        for y in sorted({round(l[1],1) for l in H},reverse=True):
            if not hl or hl[-1]-y>1: hl.append(y)
        assert len(hl)%5==0,(n,len(hl))
        V=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.1]+[(min(a[0] for a in f),min(a[1] for a in f),max(a[1] for a in f)) for f in FL if max(a[0] for a in f)-min(a[0] for a in f)<6]
        for s in range(0,len(hl),5):
            t,b=hl[s],hl[s+4]; u=(t-b)/8; top=(hl[s-1]+t)/2 if s else 999; bot=(hl[s+5]+b)/2 if s+5<len(hl) else b-40
            q=[min(l[0] for l in H if abs(l[1]-t)<1)-1]
            for x in sorted({a for a,lo,hi in V if abs(hi-t)<.8 and abs(lo-b)<.8}): # 五線と同じ長さの符尾（音符の棒）は小節線とみなさない
                if tex:
                    if not any(a==x and abs(hi-t)<.15 and -.35<lo-b<-.1 for a,lo,hi in V) or any('noteheads' in g[5] and abs(g[1]-t)<3 and -.3<x-g[0]<.4 for g in G): continue # この版の小節線は五線より下へ少しだけ出る
                elif any('noteheads' in g[5] and bot<g[1]<top and -.8<x-g[0]<7 for g in G): continue
                if x-q[-1]>6: q.append(x)
            e=max(l[2] for l in H if abs(l[1]-t)<1)
            opened=e-q[-1]>20
            if opened: q.append(e+2) # 小節の途中で行が変わる所
            key={}; clef=clef0; k0=len(OUT)
            for a,z in zip(q,q[1:]):
                g=sorted((x for x in G if a-1<x[0]<z-1.5 and bot<x[1]<top),key=lambda x:x[0]); fresh=len(OUT)==k0; st=dict(carry[1]) if fresh and carry else {}; N=[]; heads=[x for x in g if 'noteheads' in x[5]]
                c=[x for x in g if 'clefs' in x[5]]; ks=[]
                if c:
                    px=c[0][0]+16
                    for x in g:
                        if 'accid' in x[5] and x[0]-px<10 and x[0]<(heads[0][0] if heads else 1e9)-0 and x[0]<c[0][0]+(24 if not ks else 60) and len(ks)<nkey: ks.append(x); px=x[0]
                for x in g:
                    w=x[5]; pos=round((x[1]-b)/u)
                    if 'clefs.G' in w: clef=30
                    elif 'clefs.F' in w: clef=18
                    elif 'accid' in w:
                        v=2 if 'doublesharp' in w else 1 if 'sharp' in w else -1 if 'flat' in w else 0
                        if x in ks: key[(pos+clef)%7]=v
                        else: st[pos+clef]=v
                    elif 'noteheads' in w:
                        d=pos+clef; N.append((x[0],d//7*12+12+BASE[d%7]+st.get(d,key.get(d%7,0))))
                if N and fresh and carry: OUT[-1]=(OUT[-1][0],OUT[-1][1]+[(x+1000,m) for x,m in sorted(N)]); k0=-1; carry=None
                elif N: OUT.append((n,sorted(N)))
                if join and N and opened and z==q[-1]: carry=(1,st)
    return OUT
def check1(BS,S,blen,name=''):
    bars=list(S); bars=bars if 'u' not in S else [b for b in S if b!='u']
    if 'u' in S: i=next(i for i,b in enumerate(bars) if b and blen(b)<blen(1)); bars.insert(i+1,'u')
    print(name,'読んだ小節',len(BS),'書き起こし',len(bars)); bad=tot=0
    for (pg,N),b in zip(BS,bars):
        E=[]
        for v in S[b].split('|'):
            for e in bar(clean(v),blen(b),b):
                E+=[(e['t']-Q(1,50),k) for g in e['g'] for k in g]+[(e['t'],k) for k in e['n']]
        E=sorted(set(E)); P=[]
        for x,m in N:
            if not any(m==m2 and abs(x-x2)<4 for x2,m2 in P): P.append((x,m))
        A=Counter(k for t,k in E); B=Counter(m for x,m in P); tot+=len(E); msg=''
        if A!=B: msg='書き起こしだけ '+' '.join(nm(k) for k in sorted((A-B).elements()))+' | 別の版だけ '+' '.join(nm(k) for k in sorted((B-A).elements()))
        else:
            w=defaultdict(list); c=Counter(); col={}
            for x,m in P: w[m].append(x)
            for t,k in E: col.setdefault(t,[]).append(w[k][c[k]]); c[k]+=1
            y=[min(col[t]) for t in sorted(col)]
            if any(q<=r+1 for r,q in zip(y,y[1:])): msg='並びが違う'
        if msg: bad+=1; print(' 小節',b,'ページ',pg,msg)
    print(' 比べた音',tot,'違う小節',bad); return bad
def play(fn,title,S,blen,order,dy,tp,part,meter,sec=.085,roll=.05,pad=0,compound=0,beat=1,shape=None,trim={}):
    """order: 弾く順の小節。dy,tp: (弾く順の番号1〜, 拍, 強さ/速さ)。sec: トリルの1音の秒数、roll: 和音を下から順に弾くときの1音の間（秒）、pad: 出だしの前の休み、trim: {鍵:倍率} 録音素材でその鍵だけ大きく鳴るときの加減"""
    BT=[Q(pad)]
    for b in order: BT.append(BT[-1]+blen(b))
    P=lambda i,x: float(BT[i-1])+float(x)
    D=[(P(i,x),v) for i,x,v in dy]; T=[(P(i,x),f) for i,x,f in tp]
    if T[0][0]>0: T.insert(0,(0.,T[0][1]))
    sp=lambda t: [f for x,f in T if x<=t+1e-9][-1]
    out=[]; ties={}; low={}
    def put(t,d,k,v): out.append([float(t),max(float(d),.05),k,v]); return out[-1]
    for i,b in enumerate(order):
        EV=[(vi,j,e,j in sl) for vi,v in enumerate(S[b].split('|')) for sl in [slurs(v)] for j,e in enumerate(bar(clean(v),blen(b),b))]
        at=defaultdict(set)
        for vi,j,e,s in EV:
            for k in e['n']: at[e['t']].add(k)
        L0=[min(at[t]) for t in sorted(at)]; mean=sum(L0)/len(L0); inside=set()
        for vi,j,e,s in EV:
            if s: inside.add((vi,j+1))
        for vi,j,e,s in EV:
            if not e['n']: continue
            t=BT[i]+e['t']; d=e['d']; f=sp(float(t)); ch=sorted(at[e['t']]); v=curve(D,float(t))
            v+=(5 if e['t']==0 and blen(b)>1 else 3 if e['t']%beat==0 else 0)+max(-6,min(6,(max(e['n'])-mean)*.3))
            pre=[k for vi2,j2,e2,s2 in EV for k in e2['n'] if vi2==vi and j2 in(j-1,j+1)]
            if pre and max(e['n'])<min(pre)-4: v+=5 # 低いほうへ跳ぶ音は、低音の流れとして少し強く
            if (vi,j) in inside: v-=4
            if shape: v+=shape(b,float(e['t']),e['n'])
            l=float(d)*(.5 if e['sta'] else 1.03 if s else .93 if d<1 else .97)
            if e['g']:
                u=sec*f/60*1.3
                for x in out[-3:]:
                    if x[0]+x[1]>float(t)-u*len(e['g'])>x[0]: x[1]=float(t)-u*len(e['g'])-x[0]
                for q,g in enumerate(e['g']):
                    for k in g: put(float(t)-u*(len(e['g'])-q),u,k,v-8)
            for k in e['n']:
                if k in ties and abs(ties[k][2]-float(t))<1e-6:
                    x=ties.pop(k)[0]; x[1]=float(t)+l-x[0]
                    if e['tie']: ties[k]=(x,None,float(t+d))
                    continue
                a=ch.index(k)*roll*f/60 if len(ch)>2 else 0; tt=float(t)+a; w=v-(0 if k==max(ch) else 7)
                if e['k'] and k==max(e['n']):
                    m=k; o=e['v'][0]; u=sec*f/60
                    if e['k']=='m': seq=[(m,u),(o,u),(m,l-a-2*u)]
                    else: # バッハの時代の弾き方: 上の音から始めて、最後は書いてある音で止まる
                        n=max(2,int((l-a)*.72/u)); n-=n%2; seq=[(o if q%2==0 else m,u) for q in range(n)]; seq[-1]=(m,l-a-u*(n-1)) if l-a-u*(n-1)>u else (m,u)
                    y=tt
                    for q,(kk,uu) in enumerate(seq): put(y,uu*1.03 if q<len(seq)-1 else uu,kk,w-(0 if q==0 else 7)); y+=uu
                    continue
                x=put(tt,l-a,k,w)
                if e['tie']: ties[k]=(x,None,float(t+d))
    U=1920; J=[]; seen={}
    for t,d,k,v in sorted(out):
        a=round(t*U); z=round(d*U); v=max(24,min(114,round(v*trim.get(k,1))))
        if (a,k) in seen: seen[a,k][1]=max(seen[a,k][1],z); seen[a,k][4]=max(seen[a,k][4],v); continue
        x=[a,z,part,k,v]; seen[a,k]=x; J.append(x)
    nx={}
    for x in sorted(J,key=lambda q:-q[0]): x[1]=min(x[1],nx.get(x[3],1<<60)-x[0]-20); nx[x[3]]=x[0]
    assert not ties and all(x[1]>0 for x in J)
    tm=[[round(x*U),round(f,3)] for x,f in T]; assert tm==sorted(tm) and len({q[0] for q in tm})==len(tm)
    j=dict(title=title,ppq=U,notes=J,tempo=tm,meter=meter,ctl=[],prog=[],length=round(float(BT[-1])*U))
    if compound: j['compound']=1
    open(fn,'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    s=sum(((tm[i+1][0] if i+1<len(tm) else j['length'])-a)/U*60/f for i,(a,f) in enumerate(tm))
    print(title,len(J),'音','強さ',min(n[4] for n in J),max(n[4] for n in J),'秒',round(s)); return j
