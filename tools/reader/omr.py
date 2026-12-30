# 総譜の描画データ -> 小節ごとの音符。拍数が合わない小節は bad に入れて報告する
import sys,json,re
from fractions import Fraction as Q
from draw import *
NK={('N',1):'cut',('N',2):'G',('N',3):'#',('N',4):'R1',('N',5):'b',('N',6):'F',('N',7):'st',('N',8):'%',('N',9):'n',('N',10):'perc',('N',11):'C',('N',12):'H4',('N',13):'fl1',('N',14):'R8',('N',15):'R4',('N',16):'R2',('N',17):'fl1',('N',18):'H2',('N',19):'acc',('N',20):'H1',('N',21):'two',('N',22):'tr',('N',23):'tr',('N',24):'mor',('N',25):'marc',
 ('S',3):'dot',('S',4):'trem3',('S',5):'8va',('S',6):'%%',('S',7):'8va',('S',8):'8va',('I',1):'8end',('K',1):'f',('K',2):'p',('K',3):'m',('O',1):'p',('O',2):'m',('O',3):'f'}
def nk(f):
    return {'NorfolkStd':'N','NorfolkSpecialStd':'S','NorfolkSpecialIIStd':'I','NorfolkTextStd':'K','OpusTextStd':'O'}.get(f)
TK={('B',1):'3',('B',2):'4',('B',3):'G',('B',4):'#',('B',5):'R1',('B',6):'F',('B',7):'C',('B',8):'H4',('B',9):'fl1',('B',10):'R8',('B',11):'H2',('B',12):'fl1',('B',13):'R4',('B',14):'n',('B',15):'tr',('B',16):'wav',('B',17):'st',('B',18):'c',('B',19):'R2',('B',20):'fl2',('B',21):'fl2',('B',22):'H1',('B',23):'b',('B',24):'wed',('B',25):'wed',('B',26):'x',('B',27):'8',('B',28):'R32',('B',29):'ten',('B',30):'2',('B',31):'acc',('B',32):'R16',
 ('E',4):'dot',('E',6):'trem1',('E',7):'tie7',('E',8):'tie8',('D',2):'p',('D',5):'f',('D',6):'s',('D',8):'p',('D',3):'t3',('D',9):'t6',('D',10):'t7'}
def tk(f): return {'TTE1DB93C8t00':'B','TTE1DE7ED0t00':'E','TTE1E0C968t00':'D'}.get(f)
STEP=[0,2,4,5,7,9,11]
RV={'R1':Q(4),'R2':Q(2),'R4':Q(1),'R8':Q(1,2),'R16':Q(1,4),'R32':Q(1,8)}
class Obj: 
    def __init__(self,**k): self.__dict__.update(k)
    def __repr__(s): return str(s.__dict__)
def read(fn,kind,labels,barlen):
    p=PDF(fn); K,kf=(NK,nk) if kind=='rad' else (TK,tk); full=13 if kind=='rad' else 9.5
    systems=[]; bad=[]
    for pn,pg in enumerate(p.pages(),1):
        G,LN,FL,CV=draw(p,pg)
        gl=[Obj(k=K[(kf(g[2]),g[3])],x=g[0],y=g[1],s=g[4]) for g in G if (kf(g[2]),g[3]) in K]
        tx=[g for g in G if kf(g[2]) is None]
        # 五線
        H=sorted([l for l in LN if abs(l[1]-l[3])<.05 and abs(l[2]-l[0])>150 and l[4]<.45],key=lambda l:-l[1])
        ys=[]
        for l in H:
            a,b=min(l[0],l[2]),max(l[0],l[2])
            if not ys or ys[-1][0]-l[1]>.3: ys.append([l[1],a,b])
        st=[];i=0
        while i<len(ys):
            if i+4<len(ys) and all(1.9<ys[i+j][0]-ys[i+j+1][0]<3.8 for j in range(4)): st.append(Obj(t=ys[i][0],b=ys[i+4][0],x0=ys[i][1],x1=ys[i][2],n=5)); i+=5
            else: st.append(Obj(t=ys[i][0],b=ys[i][0],x0=ys[i][1],x1=ys[i][2],n=1)); i+=1
        five=[s for s in st if s.n==5]; sp=sum((s.t-s.b)/4 for s in five)/len(five)
        V=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.05 and abs(l[1]-l[3])>.8*sp]
        # 系(システム): 左端の長い縦線
        sysl=[]
        for s in st:
            for v in V:
                if abs(v[0]-s.x0)<1.2 and v[1]<=s.b+.5 and v[2]>=s.t-.5 and v[2]-v[1]>12*sp:
                    if not any(abs(v[1]-u[1])<2 and abs(v[2]-u[2])<2 for u in sysl): sysl.append(v)
        sysl=[u for u in sysl if not any(w is not u and w[1]<=u[1]+1 and w[2]>=u[2]-1 for w in sysl)]
        sysl.sort(key=lambda v:-v[2])
        PG=(gl,tx,LN,FL,CV,V)
        for ui,u in enumerate(sysl):
            hi=(sysl[ui-1][1]+u[2])/2 if ui else 1e9; lo=(sysl[ui+1][2]+u[1])/2 if ui+1<len(sysl) else -1e9
            ded={}
            for g in PG[0]:
                if lo<g.y<hi: ded.setdefault((g.k,round(g.x,1),round(g.y,1)),g)
            gl=list(ded.values()); tx=[g for g in PG[1] if lo<g[1]<hi]; LN=[l for l in PG[2] if lo<(l[1]+l[3])/2<hi]
            FL=[q for q in PG[3] if lo<q[0][1]<hi]; CV=[q for q in PG[4] if lo<q[0][1]<hi]; V=[v for v in PG[5] if lo<(v[1]+v[2])/2<hi]
            S=[s for s in st if s.b>=u[1]-1 and s.t<=u[2]+1]; F=[s for s in S if s.n==5]
            xs={}
            for v in V:
                c=sum(1 for s in F if v[1]<=s.b+.4 and v[2]>=s.t-.4 and v[0]>s.x0+3)
                if c: 
                    k=next((q for q in xs if abs(q-v[0])<.6),v[0]); xs[k]=xs.get(k,0)+c
            bl=sorted(x for x,c in xs.items() if c>=.75*len(F))
            bars=[]
            for x in bl:
                if bars and x-bars[-1]<2.5*sp: bars[-1]=x if False else bars[-1]; continue
                bars.append(x)
            systems.append(Obj(page=pn,S=S,bars=bars,sp=sp,gl=gl,V=V,FL=FL,CV=CV,tx=tx,LN=LN,x0=F[0].x0,x1=F[0].x1,bl=bl))
    return systems
if __name__=='__main__':
    import os; P=os.environ.get('SCORE_DIR','.')+'/'
    for k,f in(('rad','dl_score_radetzky_typeset/radetzky.pdf'),('tell','dl_score_tell_typeset/tell.pdf')):
        t=0
        for s in read(P+f,k,None,None):
            nums=''.join(g[5] for g in sorted(s.tx,key=lambda g:g[0]) if 'Times-Italic' in g[2] and abs(g[1]-s.S[0].t)<14 and g[0]<s.x0+15 and g[5].isdigit())
            n=len(s.bars)-(1 if False else 0); end=s.bars and s.x1-s.bars[-1]
            print(k,s.page,'staves',len(s.S),''.join(str(q.n) for q in s.S),'bar1=',t+1,'printed',nums,'n',n,'tail',round(end or 0,1)); t+=n
