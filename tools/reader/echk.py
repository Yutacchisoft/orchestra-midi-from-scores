# ワルキューレ: 書き起こしと印刷の玉を1音ずつ照らし合わせる。wchk.py 頁… → sc/w/<頁>.json（見えない音）
import sys,json,os,random; RND=random.Random(1); MUT=os.environ.get('MUT'); from elgarp import parse,INS
from bisect import bisect_left
BOT=dict(G=30,F=18,T=22,A=24)
ORD='Pc Fl Ob Cl BCl Fg CFg H12 H34 Tp Co Tb12 Tu Pk GC Tri Dr Sch'.split(); STR='Vn1 Vn2 Va Vc Cb'.split(); HA='Ha1 Ha2 Ha3 Ha4'.split(); ORG='Org1 Org2 Org3'.split()
def order(n): return ORD+{23:[],27:HA,30:HA+ORG}[n]+STR
ALIAS={'Gl':'Sch','H1':'H12','H3':'H34','Tb1':'Tb12','Tb':'Tb12','Org':'Org1','Vn':'Vn1'}
def rowsof(p,ns):
    B=[o for o in parse() if o[0]==p]; nm=order(ns); R=[]; n0=B[0][1]; bl=[x for o in B for x in o[2]]; D={k:[] for k in nm}; base=0
    for _,_,b,rows in B:
        for row in rows:
            k=row[0][0]+row[0][1]; k=k if k in D else ALIAS.get(k); assert k in D,(p,row[0][:2])
            for part in row: D[k].append((part[0],part[1],part[2],[('G',[],[])]*base+list(part[3])+[('G',[],[])]*(len(bl)-base-len(b))))
        base+=len(b)
    return n0,bl,[D[k] or None for k in nm]
def load(p):
    S=[]
    for l in open(f'sc/w/{p}.txt'):
        w=l.split()
        if w[0]=='staff': S.append(dict(t=float(w[2]),sp=float(w[3]),a=int(w[4]),b=int(w[5])))
        elif w[0]=='cols': S[-1]['cols']=[tuple(map(int,q.split('-'))) for q in w[1:]]
        elif w[0]=='heads': S[-1]['h']=[(float(a),int(b),float(d)) for a,b,c,d in (q.split(':') for q in w[1:])]
        elif w[0]=='raw': S[-1]['raw']=[(float(a),int(b),float(c)) for a,b,c in (q.split(':') for q in w[1:])]
    return S
def bars(S,nb,p):
    lf=sorted(s['a'] for s in S)[len(S)//2]; rt=sorted(s['b'] for s in S)[len(S)//2]; Z=[]
    for th in (.6,.5,.45,.4,.35,.3,.25,.2,.7,.8):
        D=[q for q in bars_(S,th) if q-lf>150 and rt-q>90]; Z.append(D)
        if len(D)==nb-1: return [lf]+D+[rt],0
    return [lf]+Z[0]+[rt],0
def bars_(S,th):
    W=max(s['b'] for s in S)+60; v=[0]*W
    for s in S:
        z=set()
        for a,b in s['cols']:
            if b-a<=12: z.update(range(max(0,a-3),min(W,b+4)))
        for x in z: v[x]+=1
    C=[];x=0
    while x<W:
        if v[x]>=th*len(S):
            e=x
            while e<W and v[e]>=th*len(S): e+=1
            C.append(((x+e)/2,max(v[x:e]))); x=e
        else: x+=1
    # 二重線はまとめる
    D=[]
    for q in C:
        if D and q[0]-D[-1][0]<60: D[-1]=(D[-1][0],max(D[-1][1],q[1]))
        else: D.append(q)
    return [d[0] for d in D]
def run(p):
    S=load(p); n0,bl,rows=rowsof(p,len(S)); nb=len(bl); assert len(rows)==len(S),(p,len(rows),len(S))
    B,W=bars(S,nb,p); right=sorted(s['b'] for s in S)[len(S)//2]
   
    if len(B)!=nb+1: print('頁',p,'小節線',[int(b) for b in B],'要る',nb+1,'右',right); return
    out=[]; tot=ok=0; G=4
    for i in range(nb):
        l,r=B[i]+8,B[i+1]-6
        if i==0: l+=130
        E=[] # (段,t,e,任意,前打音)
        for j,row in enumerate(rows):
            if row is None: continue
            for part in row:
                cl,N,D=part[3][i]; bot=BOT[cl]; pr=[]; first=True
                for k,(t,d,c,m) in enumerate(N):
                    if m=='clef': bot=BOT[c]; continue
                    key=tuple(sorted(s for s,_ in c)); opt=key in pr[-1:] or (len(pr)>1 and key==pr[-2]) ; pr.append(key)
                    if '%' in m and 'l' in m and len(pr)%2==0: opt=True
                    if 'g' in m: continue
                    for s in key: E.append((j,float(t),s-bot+(MUT and RND.random()<.05 and RND.choice([-1,1]) or 0),opt,part[0]+part[1],float(d),m))
        T=sorted({e[1] for e in E if not e[3]}); 
        if not T: continue
        n=int((r-l)/G)+1; H={}
        def tab(j,e):
            if (j,e) not in H:
                a=[0.]*(n+1); s=S[j]
                for x,q,sc in s['h']+s['raw']:
                    if q==e and l-15<x<r+15:
                        for z in range(max(0,int((x-l-9)/G)),min(n,int((x-l+9)/G)+1)+1): a[z]=max(a[z],sc-.004*abs(l+z*G-x))
                H[j,e]=a
            return H[j,e]
        cost=[]; by={}
        for e in E:
            if not e[3]: by.setdefault(e[1],[]).append(e)
        for t in T:
            c=[0.]*(n+1)
            for e in by[t]:
                a=tab(e[0],e[2]); b=tab(e[0],e[2]-7) if e[2]>=5 else a
                for z in range(n+1): c[z]+=max(a[z],b[z]*.9)
            cost.append([q-abs((z*G)/(r-l)-(t/float(bl[i])*.95+.02))*1.2 for z,q in enumerate(c)])
        # 時刻の順に x が増える並びで、玉の一致が最大のもの
        prev=cost[0][:]; bk=[]
        for k in range(1,len(T)):
            gap=max(1,int(min((T[k]-T[k-1]),1)*13/G)); best=[-9e9]*(n+1); arg=[0]*(n+1); m=-9e9; mi=0
            for z in range(n+1):
                if z-gap>=0 and prev[z-gap]>m: m=prev[z-gap]; mi=z-gap
                best[z]=m+cost[k][z]; arg[z]=mi
            bk.append(arg); prev=best
        z=max(range(n+1),key=lambda q:prev[q]); X=[z]
        for a in reversed(bk): X.append(a[X[-1]])
        X=dict(zip(T,reversed(X)))
        for t in T:
            z=X[t]; J={}
            for e in by[t]: J.setdefault(e[0],[]).append(e)
            for j,L in J.items():
                seen=lambda e,j=j:max(tab(j,e)[max(0,z-2):z+3])
                for sh in (0,7):
                    miss=[e for e in L if seen(e[2]-sh)<.8]
                    if not miss: break
                miss=[e for e in L if seen(e[2])<.8 and (seen(e[2]-7)<.8 or e[2]<5)]; tot+=len(L); ok+=len(L)-len(miss)
                near=sorted({(q,round(sc,2)) for x,q,sc in S[j]['h'] if abs(x-l-z*G)<13 and q not in [e[2] for e in L] and sc>.85})
                for e in miss: out.append(dict(p=p,bar=n0+i,row=j,part=e[4],t=t,e=e[2],near=near,x=round(l+z*G),y=round(S[j]['t']),d=e[5],m=e[6],nm=len(miss),nl=len(L)))
                if not miss and any(sc>.93 and -4<q<13 for q,sc in near) and len(L)>=1: out.append(dict(p=p,bar=n0+i,row=j,part=L[0][4],t=t,e=None,near=near,x=round(l+z*G),y=round(S[j]['t']),d=0,m='',nm=0,nl=len(L)))
    MUT or json.dump(out,open(f'sc/w/{p}.json','w')); M=[o for o in out if o['e'] is not None]; print('頁',p,'音',tot,'見えた',ok,f'{ok/max(tot,1):.3f}','見えない',len(M),'うち別の高さに玉',sum(1 for o in M if o['near']),'余り',len(out)-len(M))
if __name__=='__main__':
    for p in map(int,sys.argv[1:]): run(p)
