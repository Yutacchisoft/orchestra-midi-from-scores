from draw import *; import air_src; from canon_src import V; import re
from fractions import Fraction as Q
def parse(t):
    out=[]
    for b in t.replace('\n','|').split('|'):
        L=[];d=None;x=Q(0)
        for w in b.split():
            n,du,ti=re.fullmatch(r'(r|[A-G]#?\d)(?::([\d.]+))?(~?)',w).groups()
            if du: d=Q(du)
            if n!='r': L.append((n,x,d,bool(ti)))
            x+=d
        assert x==16,(len(out)+3,b,x); out.append(L)
    assert len(out)==55,len(out); return out
B=parse(V); BA=['D3 A2 B2 F#2'.split(),'G2 D2 G2 A2'.split()]
def voice(i,m): # 声部 i(0-2) の m 小節(1〜)
    k=m-3-2*i
    if m==57: return [B[54],[B[52][0]],[B[50][0]]][i]
    return B[k] if k>=0 else []
if __name__=='__main__':
    P=__import__('os').environ.get('SCORE_DIR','.')+'/'; p=PDF(P+'dl_canon/s.pdf'); pg=list(p.pages()); L=dict(C=0,D=1,E=2,F=3,G=4,A=5,B=6); m=1; tot=bad=0
    for n in range(5):
        G,LN,FL,CV=draw(p,pg[n]); hl=sorted({round(l[1],1) for l in LN if abs(l[1]-l[3])<.1 and abs(l[2]-l[0])>200},reverse=True); o=[]
        for y in hl:
            if not o or o[-1]-y>1: o.append(y)
        assert len(o)%20==0,(n,len(o))
        for s in range(0,len(o),20):
            if m>57: break
            st=[(o[s+i],o[s+i+4]) for i in range(0,20,5)]; bl=sorted({round(l[0]) for l in LN if abs(l[0]-l[2])<.1 and max(l[1],l[3])>=st[0][0]-.5 and min(l[1],l[3])<=st[3][1]+.5}); 
            if not bl: bl=sorted({round(l[0]) for l in LN if abs(l[0]-l[2])<.1 and abs(max(l[1],l[3])-st[0][0])<.5 and abs(min(l[1],l[3])-st[0][1])<.5})
            q=[bl[0]]
            for x in bl[1:]:
                if x-q[-1]>8: q.append(x)
            for a,z in zip(q,q[1:]):
                if m>57: break
                for i in range(4):
                    t,b=st[i]; u=(t-b)/8; bt=(30 if i<3 else 18)
                    g=[round((y-b)/u) for x,y,f,c,_,_2 in sorted(G) if f=='Helsinki' and c in(5,10) and a<x<z and b-5.5*u<y<t+7*u and (c==5)]
                    w=[int(v[0][-1])*7+L[v[0][0]]-bt for v in voice(i,m)] if i<3 else [int(v[-1])*7+L[v[0]]-bt for v in (BA[(m-1)%2] if m<57 else ['D3'])]
                    tot+=len(w)
                    if g!=w: bad+=1; print('小節',m,'段',i+1,'書き起こし',w,'楽譜',g)
                m+=1
    print('小節',m-1,'音',tot,'違う所',bad)
