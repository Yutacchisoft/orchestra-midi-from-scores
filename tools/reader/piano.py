# ピアノ曲の共通部分: 書き起こした文字の楽譜（4分音符=1）を演奏データにする
# 音 Bb4+D5:長さ  oX=Xと1オクターブ上  g(..)=前打音  a(..)=トリルの後の飾り  T(上)=トリル t(上,下)=ターン m(上)=プラルトリラー  ^=アルペジオ ~=タイ '=短く
import re,json,zlib
from fractions import Fraction as Q
N0=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def midi(s): return 12*(int(s[-1])+1)+N0[s[0]]+s[1:-1].count('#')-s[1:-1].count('b')
def ks(n,o=0):
    r=[]
    for x in n.split('+'):
        if x[0]=='o': k=midi(x[1:]); r+=[k+o,k+12+o]
        else: r.append(midi(x)+o)
    return sorted(set(r))
W=re.compile(r"(?:g\(([^)]*)\))?([A-Go][#b\d+A-Go]*|r)(?::([\d./]+))?(?:([tmT])\(([^)]*)\))?(?:a\(([^)]*)\))?([\^~']*)$")
def bar(l,want,tag):
    x=Q(0);d=Q(1);o=0;L=[]
    for w in l.split():
        if w=='<8': o=12; continue
        if w=='8>': o=0; continue
        z=W.match(w); assert z,(tag,w); g,n,du,k,v,a,f=z.groups(); d=Q(du) if du else d
        L.append(dict(t=x,d=d,n=[] if n=='r' else ks(n,o),g=[ks(q,o) for q in g.split(',')] if g else [],k=k,v=[midi(q)+o for q in v.split(',')] if v else [],a=[midi(q)+o for q in a.split(',')] if a else [],tie='~' in f,arp='^' in f,sta="'" in f)); x+=d
    assert x==want,(tag,'長さ',x,'のはずは',want,l); return L
def curve(K,t):
    p=K[0]
    for q in K:
        if q[0]>t: return p[1]+(q[1]-p[1])*(t-p[0])/(q[0]-p[0]) if q[0]>p[0] else q[1]
        p=q
    return p[1]
def voices(S,order,blen,h):
    # 1つの段に声部がいくつかあるとき: 「|」で分ける。右手は最初の声部、左手は「!」の付いた声部が旋律
    for i,b in enumerate(order):
        for vi,t in enumerate(S[b].split('|')):
            m='!' in t; yield i,b,vi,(h=='R' and vi==0) or m,bar(t.replace('!',' '),blen(b),(h,b,vi))
def build(fn,title,R,L,order,blen,dy,tp,ped,meter,lhk=.74,spb=60/72,compound=0,lim=0,vf=None,cut=0):
    """R,L: 小節番号->文字。order: 弾く順の小節。dy/tp: (弾く順の番号(1〜),拍,値)。ped(小節,拍)->その音を残す終わりの拍(None=残さない)"""
    BT=[Q(0)]
    for b in order: BT.append(BT[-1]+blen(b))
    P=lambda i,x: float(BT[i-1])+float(x)
    D=[(P(i,x),v) for i,x,v in dy]; out=[]
    def put(t,d,k,v,h): out.append([t,max(d,Q(1,20)),k,max(24,min(114,round(v))),h])
    for h,S in (('R',R),('L',L)):
        last=[]; ties={}
        for i,b,vi,mel,EV in voices(S,order,blen,h):
            for ei,e in enumerate(EV):
                t=BT[i]+e['t']; d=e['d']; n=e['n']
                if not n: last=[]; continue
                v=curve(D,float(t))+(3 if e['t']==0 else 0)
                if vf: v+=vf(b,float(e['t']),n,h,vi)
                if mel: v+=max(-5,min(6,(max(n)-74)*.3))
                elif h=='R': v=v*.7
                else: v=v*lhk+(4 if e['t']==0 else 0)
                pe=ped(b,e['t']) if h=='L' and not mel else None
                if pe is not None and lim: pe=min([pe]+[q['t'] for q in EV[ei+1:] if q['n']])
                l=d*(Q(1,2) if e['sta'] else Q(99,100)) if h=='L' or e['sta'] else d*Q(102,100)
                if h=='L' and pe is not None: l=max(l,(BT[i]+pe-t)*Q(99,100))
                if e['g']:
                    u=Q(1,10) if len(e['g'])>1 else Q(1,8)
                    for x in last:
                        if x[0]+x[1]>t-u*len(e['g'])>x[0]: x[1]=t-u*len(e['g'])-x[0]
                    out[:]=[x for x in out if not (any(x is y for y in last) and x[1]<Q(1,20))] # 飾りの音とぶつかって無くなる音は省く
                    for j,q in enumerate(e['g']):
                        for k in q: put(t-u*(len(e['g'])-j),u,k,v-12,h)
                if e['k']:
                    m=n[-1]; u=e['v']; un=Q(1,8)/Q(1) 
                    if e['k']=='t': sq=[(m,d*Q(2,5))]+[(k,d*Q(3,20)) for k in (u[0],m,u[1],m)]
                    elif e['k']=='m': s=min(Q(1,12),d/4); sq=[(m,s),(u[0],s),(m,d-2*s)]
                    else:
                        A=e['a']; r=d-Q(1,8)*len(A); c=max(3,int(r/Q(1,8))); c-=1-c%2; sq=[(m if j%2==0 else u[0],r/c) for j in range(c)]+[(k,Q(1,8)) for k in A]
                    x=t
                    for j,(k,q) in enumerate(sq): put(x,q*Q(21,20),k,v-(0 if j==0 else 9),h); x+=q
                    last=[out[-1]]; continue
                new=[]
                for j,k in enumerate(n):
                    if k in ties and abs(ties[k][0]+ties[k][1]-t)<Q(1,5): x=ties.pop(k); x[1]=t+l-x[0]
                    else:
                        a=Q(j,22) if e['arp'] else 0; q=v-(0 if k==max(n) or h=='L' else 8 if len(n)==2 else 11)
                        put(t+a,l-a,k,q,h); x=out[-1]
                    new.append(x)
                    if e['tie']: ties[k]=x
                last=new
    U=1920; J=[]; seen={}
    for t,d,k,v,h in sorted(out,key=lambda q:(q[0],-q[3])):
        a=round(float(t)*U); z=round(float(d)*U)
        if (a,k) in seen: seen[a,k][1]=max(seen[a,k][1],z); seen[a,k][4]=max(seen[a,k][4],v); continue
        x=[a,z,'Pf',k,v]; seen[a,k]=x; J.append(x)
    if cut: # 同じ鍵をもう一度打つ前に、前の音を必ず離す
        nx={}
        for x in sorted(J,key=lambda q:-q[0]): x[1]=min(x[1],nx.get(x[3],1<<60)-x[0]-20); nx[x[3]]=x[0]
    J.sort(key=lambda q:(q[0],q[3])); assert J[0][0]>=0; T=round(float(BT[-1])*U); tm=[[round(P(i,x)*U),round(f,3)] for i,x,f in tp]
    assert tm==sorted(tm,key=lambda q:q[0]) and len({q[0] for q in tm})==len(tm)
    j=dict(title=title,ppq=U,notes=J,tempo=tm,meter=meter,ctl=[],prog=[],length=T)
    if compound: j['compound']=1
    open(fn,'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    s=sum(((tm[i+1][0] if i+1<len(tm) else T)-a)/U*60/f for i,(a,f) in enumerate(tm))
    print(title,len(J),'音','強さ',min(n[4] for n in J),max(n[4] for n in J),'秒',round(s),'高さ',min(n[3] for n in J),max(n[3] for n in J),'同時',max(sum(1 for m in J if m[0]<=n[0]<m[0]+m[1]) for n in J[::3])); return j
