# バッハ BWV147 コラール: MuseScore で打ち直された総譜(1段1声部) -> 演奏データ
import sys,os,json,zlib
from fractions import Fraction as Q
from collections import Counter,defaultdict
from draw import *
D=os.environ.get('SCORE_DIR','.')
K={1:'#',2:'H4',3:'G',4:'C',5:'F',10:'R8',11:'R4',12:'R1',13:'dot',16:'H2',17:'R16',18:'fl2',19:'n',20:'b',21:'fl1',22:'tr',23:'fl2',24:'fer'}
STP=[0,2,4,5,7,9,11]; REF={'G':32,'F':24,'C':28}; AC={'#':1,'b':-1,'n':0}; NN='C C# D D# E F F# G G# A A# B'.split()
def readscore():
    p=PDF(D+'/dl_score_bach_typeset/bach.pdf'); pg=list(p.pages()); bars=[]; warn=[]
    for n in range(3,13):
        G,LN,FL,CV=draw(p,pg[n-1]); gl=[(K[g[3]],g[0],g[1]) for g in G if 'MScore' in g[2] and g[3] in K]
        ys=sorted({round(l[1],1) for l in LN if abs(l[1]-l[3])<.05 and abs(l[4]-.35)<.03 and abs(l[2]-l[0])>20},reverse=True); sp=4.4
        o=[]
        for y in ys:
            if not o or o[-1]-y>1: o.append(y)
        assert len(o)%40==0,(n,len(o)); ST=[(o[i],o[i+4]) for i in range(0,len(o),5)]
        for s0 in range(0,len(ST),8):
            S=ST[s0:s0+8]; hi=S[0][0]+25; lo=S[-1][1]-25; x0=min(min(l[0],l[2]) for l in LN if abs(l[1]-S[0][0])<.2)
            V=[(l[0],min(l[1],l[3]),max(l[1],l[3]),l[4]) for l in LN if abs(l[0]-l[2])<.05]
            bl=Counter()
            for v in V:
                for t,b in S:
                    if v[1]<=b+.6 and v[2]>=t-.6 and v[0]>x0+5: bl[round(v[0],1)]+=1
            xs=[]
            for x in sorted(x for x,c in bl.items() if c>=8):
                if not xs or x-xs[-1]>8: xs.append(x)
            stems=[v for v in V if not any(abs(v[0]-x)<.3 for x in bl if bl[x]>=8)]
            L=x0
            clef=[];
            for t,b in S:
                c=min((g for g in gl if g[0] in 'GCF' and b-5<g[2]<t+5 and g[1]<x0+20),key=lambda g:g[1]); clef.append((c[0],round((c[2]-b)/(sp/2))))
            for x in xs:
                B=[]
                for i,(t,b) in enumerate(S):
                    mid=(t+b)/2; near=lambda y:min(range(8),key=lambda j:abs((S[j][0]+S[j][1])/2-y))==i
                    g=sorted([q for q in gl if L-(0 if L>x0 else 0)<q[1]<x and near(q[2])],key=lambda q:q[1]); E=[]
                    for k,gx,gy in g:
                        if k in('H4','H2'):
                            st=[v for v in stems if min(abs(v[0]-gx),abs(v[0]-gx-5.3))<1.3 and v[1]-2<=gy<=v[2]+2]
                            if len(st)!=1: warn.append((n,len(bars)+1,i,'棒',k,round(gx),len(st))); 
                            v=st[0]; bm=set()
                            for q in FL:
                                X=[a for a,_ in q];Y=[c for _,c in q]
                                if max(X)-min(X)<3 or max(Y)-min(Y)>30: continue
                                if min(X)-.6<=v[0]<=max(X)+.6:
                                    xx=min(max(v[0],min(X)+.02),max(X)-.02); yy=[c+(e-c)*(xx-a)/(d-a) for (a,c),(d,e) in zip(q,q[1:]+q[:1]) if a!=d and min(a,d)<=xx<=max(a,d)]
                                    if yy and v[1]-3<sum(yy)/len(yy)<v[2]+3: bm.add(round(sum(yy)/len(yy)))
                            bb=sorted(bm); nb=sum(1 for j,y in enumerate(bb) if j==0 or y-bb[j-1]>1.2)
                            E.append(dict(k=k,x=gx,y=gy,pos=round((gy-b)/(sp/2)),b=nb,fl=0,dot=0,acc=None,sx=v[0],tr=0))
                        elif k in('R1','R4','R8','R16'): E.append(dict(k=k,x=gx,y=gy,dot=0))
                    for k,gx,gy in g:
                        if k=='dot':
                            c=[e for e in E if 0<gx-e['x']<14 and abs(gy-e['y'])<4.6]; 
                            if c: max(c,key=lambda e:e['x'])['dot']=1
                            else: warn.append((n,len(bars)+1,i,'点'))
                        elif k in('fl1','fl2'): 
                            c=[e for e in E if 'sx' in e and abs(e['sx']-gx)<1.5]; c[0]['fl']=int(k[2])
                        elif k in('#','n','b'):
                            c=[e for e in E if 'pos' in e and 0<e['x']-gx<12 and abs(e['y']-gy)<1.2]
                            if c: c[0]['acc']=k
                            elif not(L==x0 and gx<x0+30): warn.append((n,len(bars)+1,i,'臨時記号',k))
                        elif k=='tr':
                            min((e for e in E if 'pos' in e),key=lambda e:abs(e['x']-gx))['tr']=1
                    B.append(E)
                sl=[(min(q[0],q[1]),max(q[0],q[1])) for q in CV]
                bars.append(dict(ev=B,clef=clef,page=n,sl=sl,x0=L,x1=x,S=S)); L=x
    return bars,warn
def build():
    bars,warn=readscore(); N=[[] for _ in range(8)]
    for bi,b in enumerate(bars):
        for i,E in enumerate(b['ev']):
            t=Q(0); acc={}; R=[]
            for e in E:
                d={'H4':Q(1),'H2':Q(2),'R4':Q(1),'R8':Q(1,2),'R16':Q(1,4),'R1':Q(3)}[e['k']]
                if e['k']=='H4': d/=2**max(e['b'],e['fl'])
                if e['dot']: d*=Q(3,2)
                e['d']=d
            s=sum(e['d'] for e in E); f=Q(1)
            if i==0 and s==Q(9,2): f=Q(2,3)
            elif s!=3: warn.append((b['page'],bi+1,i,'拍数',str(s),[(e['k'],str(e['d'])) for e in E]))
            for e in E:
                d=e['d']*f
                if 'pos' in e:
                    c,cp=b['clef'][i]; a=REF[c]+e['pos']-cp; l,o=a%7,a//7
                    if e['acc']: acc[a]=AC[e['acc']]
                    m=12*(o+1)+STP[l]+acc.get(a,1 if l==3 else 0)
                    N[i].append(dict(bar=bi+1,t=bi*3+t,d=d,m=m,x=e['x'],y=e['y'],tr=e['tr'],pos=a,page=b['page'],leg=False,tie=None,acc=e['acc'],S=b['S'],up=12*((a+1)//7+1)+STP[(a+1)%7]+(1 if (a+1)%7==3 else 0)))
                t+=d
    # タイとスラー
    ties=0
    for bi,b in enumerate(bars):
        for (ax,ay),(zx,zy) in set(b['sl']):
            for i,(t,bb) in enumerate(b['S']):
                pass
    for i,L in enumerate(N):
        pages=defaultdict(list)
        for b in bars: pages[b['page']]=b['sl']
        for a,z in {(p,)+c for p,cs in pages.items() for c in map(tuple,cs)} and [((p,)+tuple(c[0]),(p,)+tuple(c[1])) for p,cs in pages.items() for c in set(cs)]:
            G=[n for n in L if n['page']==a[0]]
            A=[n for n in G if -3<a[1]-n['x']<9 and abs(a[2]-n['y'])<11]; Z=[n for n in G if -4<z[1]-n['x']<9 and abs(z[2]-n['y'])<11]
            if A and Z:
                u=min(A,key=lambda n:abs(a[1]-n['x']-2.6)+.3*abs(a[2]-n['y'])); v=min(Z,key=lambda n:abs(z[1]-n['x']-2.6)+.3*abs(z[2]-n['y']))
                if v['t']==u['t']+u['d'] and v['pos']==u['pos']: u['tie']=v; v['m']=u['m']; ties+=1
                elif u['t']<v['t']:
                    for n in L:
                        if u['t']<=n['t']<v['t']: n['leg']=True
            elif Z and not A and a[1]<Z[0]['x']-3:  # 段の頭へ続く線
                v=min(Z,key=lambda n:abs(z[1]-n['x']-2.6)); k=L.index(v)
                if k and L[k-1]['pos']==v['pos'] and L[k-1]['page']==v['page']-1 and L[k-1]['t']+L[k-1]['d']==v['t'] and not v['acc']: L[k-1]['tie']=v; v['m']=L[k-1]['m']; ties+=1
    return bars,N,warn,ties
if __name__=='__main__':
    bars,N,warn,ties=build(); print('小節',len(bars),'音',[len(n) for n in N],'タイ',ties,'注意',warn[:20])
    print('音域',[(min(n['m'] for n in L),max(n['m'] for n in L)) for L in N],'tr',[(n['bar'],i) for i,L in enumerate(N) for n in L if n['tr']])
    print('タイ',[(i,n['bar'],NN[n['m']%12]) for i,L in enumerate(N) for n in L if n['tie']])
    for i,L in enumerate(N):
        o=defaultdict(list)
        for n in L: o[n['bar']].append(NN[n['m']%12]+str(n['m']//12-1)+('' if n['d']==1 or i<1 else ':'+str(n['d'])))
        if '-v' in sys.argv: print('段',i); [print('  ',b,' '.join(v)) for b,v in o.items()]
