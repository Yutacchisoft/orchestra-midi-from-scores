# 書き起こしと打ち直し版(IMSLP #711045)の玉の高さ・臨時記号を、小節ごと・段ごとに突き合わせる
from draw import *; from noc_src import R,L; from collections import Counter
P=__import__('os').environ.get('SCORE_DIR','.')+'/'; p=PDF(P+'dl_noc/s.pdf'); pg=list(p.pages()); N=dict(C=0,D=1,E=2,F=3,G=4,A=5,B=6)
HE=set(); key={6:-1,2:-1,5:-1}
def step(n): return int(n[-1])*7+N[n[0]]
def acc(n): return n[1:-1].count('#')-n[1:-1].count('b')
def exp(ms):
    st={};H=[];A=[]
    for e in ms:
        for g in e['g']: H.append(step(g))
        for q in e['n']:
            s=step(q); H.append(s); a=acc(q); c=st.get(s,key.get(s%7,0))
            if a!=c: A.append((s,a)); st[s]=a
        for g in e['a']: H.append(step(g))
    return H,A
m=0; tot=bad=0
for n in (5,6,7):
    G,LN,FL,CV=draw(p,pg[n]); hl=sorted({round(l[1],1) for l in LN if abs(l[1]-l[3])<.1 and l[2]-l[0]>200},reverse=True); o=[]
    for y in hl:
        if not o or o[-1]-y>1: o.append(y)
    o=[y for y in o if any(abs(abs(y-w)-4.48)<.2 for w in o)]; assert len(o)%10==0,(n,len(o),o)
    v=[(min(a[0] for a in f),min(a[1] for a in f),max(a[1] for a in f),max(a[0] for a in f)) for f in FL]+[(l[0],min(l[1],l[3]),max(l[1],l[3]),l[2]) for l in LN]
    v=[(a,b,c) for a,b,c,d in v if d-a<2]
    for s in range(0,len(o),10):
        t1,b1,t2,b2=o[s],o[s+4],o[s+5],o[s+9]; u=(t1-b1)/8
        if n==5 and s==0 and len(o)>30: pass
        bl=sorted({round(a) for a,b,c in v if c>=t1-.7 and c<t1+3 and b<=b1+1 and b>b1-60 and any(abs(a2-a)<1 and b22<=b2+1 and c22>=t2-1 for a2,b22,c22 in v)})
        q=[]
        for x in bl:
            if not q or x-q[-1]>5: q.append(x)
        SY.append((n,s//10,t1,b1,t2,b2,u,q)) if 'SY' in globals() else globals().__setitem__('SY',[(n,s//10,t1,b1,t2,b2,u,q)])
if __name__=='__main__':
    m=0; SM=Counter()
    for n,_,t1,b1,t2,b2,u,q in SY:
        if n==5 and t1>500 or n==7 and t1<200: continue
        q=sorted(x for x in q if (n,x)!=(7,489)); 
        if q[0]>71: q=[28]+q
        if (n,round(t1))==(7,445): q=[28,583]
        if (n,round(t1))==(7,300) : q=[338,486,590]; tail=True
        G=[g for g in draw(p,pg[n])[0] if 'Emmentaler' in g[2] and 'Brace' not in g[2]]
        for a,z in zip(q,q[1:]):
            for h,(t,b,base) in enumerate(((t1,b1,30),(t2,b2,18))):
                y0=b-(26 if h else 9); y1=t+(18 if h else 45); g=[]
                for x in G:
                    if not (a-1<x[0]<z-2 and y0<x[1]<y1): continue
                    small='13' in x[2]; c=x[3]; k=round((x[1]-b)/u)+base
                    kind={0:'n',1:'n',4:'a0',3:'a-1',5:'a1',15:'a-2'}.get(c) if not small else {0:'n',1:'n',2:'n'}.get(c)
                    if small: SM[(n,c)]+=1
                    g.append((x[0],k,kind,c,small))
                g.sort(); S=[(R,L)[h][m][0]][0]; H,A=exp(S)
                if h and m==32: H=H[:6] # 途中でト音記号に変わる
                gn=[k for x,k,kd,c,_ in g if kd=='n']; E,F=Counter(H),Counter(gn); tot+=len(H)
                ga=[(k,int(kd[1:])) for x,k,kd,c,_ in g if kd and kd[0]=='a' and not (x<a+45 and a<30)]
                if E!=F or Counter(A)!=Counter(ga): bad+=1; f=lambda C:' '.join('CDEFGAB'[k%7]+str(k//7)+('x%d'%v if v>1 else '') for k,v in sorted(C.items())); print('小節',m,'右左'[h],'| 書き起こしだけ',f(E-F),'| 楽譜だけ',f(F-E),'| 臨時 書',f(Counter(A)-Counter(ga)),'楽',f(Counter(ga)-Counter(A)),'| 他',[(c,round(x),'CDEFGAB'[k%7]+str(k//7)) for x,k,kd,c,sm in g if kd is None and not sm and c not in(14,7,8,112,102,10,11,2,6,9,21,25,16,49,50,56)][:14]) if False else print('小節',m,'右左'[h],'| 書だけ',f(E-F),'| 楽だけ',f(F-E),'| 臨時 書',sorted((Counter(A)-Counter(ga)).elements()),'楽',sorted((Counter(ga)-Counter(A)).elements()),'| 他',[(c,'CDEFGAB'[k%7]+str(k//7)) for x,k,kd,c,sm in g if kd is None and not sm and c not in(14,7,8,112,102,10,11,2,6,9,21,25,16,49,50,56)][:14])
            m+=1
    print(SM); print('小節',m,'音',tot,'違う段',bad)
