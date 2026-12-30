# 威風堂々 第1番: elgar_src.py -> elgar.score
import json,zlib,sys; from elgarp import *
from echk import ALIAS
from walk import lerp
U=480; PT={'Pc':'Picc','BCl':'Cl','CFg':'Fg','H':'Hn','Co':'Tp','Tu':'Tb','Pk':'Tim','GC':'Dr','Tri':'Dr','Sch':'Dr'}
VEL=dict(pp=40,p=52,mf=68,f=84,ff=100,fff=108); ACC=('sf','rf')
BAL=dict(Picc=-14,Fl=-8,Ob=-8,Cl=-8,Fg=-4,Hn=0,Tp=0,Tb=2,Tim=-4,Dr=-12,Gl=-4,Ha=2,Org=-14,Vn1=0,Vn2=-2,Va=0,Vc=2,Cb=0)
PERC={'Tri':81,'Dr':38,'Sch':54}
SEQ=list(range(1,49))+list(range(11,48))+list(range(49,276)) # 11〜48をくり返し、2度目は48の代わりに49
RAMP={8:(116,100),9:(98,84),72:(114,106),73:(104,98),74:(96,92),75:(90,86),76:(84,82),77:(82,80),105:(78,74),106:(72,68),107:(66,62),145:(74,70),146:(68,62),147:(60,56),219:(112,102),220:(100,94),221:(92,86),222:(84,78),251:(76,74),252:(74,72),253:(72,70),254:(70,68),255:(68,66),256:(66,64),257:(64,62),258:(62,60),259:(60,60),260:(60,58),261:(58,56),262:(54,48),275:(44,40)}
BASE=((1,116),(27,124),(42,116),(78,80),(118,76),(148,116),(175,124),(190,116),(223,76),(263,116),(267,130))
def bpm(b): return RAMP.get(b) or (([q for a,q in BASE if a<=b][-1],)*2)
def build():
    E={}; D={}; P={}; nb=0; lead={}
    for pg,n0,bl,rows in parse():
        assert all(b==8 for b in bl) and n0==nb+1,(pg,n0,nb); nb=n0+len(bl)-1
        for r,row in enumerate(rows):
            for v,(p,dg,tr,vs) in enumerate(row):
                st=row[0][0]+row[0][1]; st=ALIAS.get(st,st) if row[0][0] not in('Gl',) else 'Gl'; me=(st,v)
                for i,(cl,N,DD) in enumerate(vs):
                    b=n0+i; c0=cl; g=[]
                    for x,w in DD:
                        if w in('pizz','arco'): P.setdefault(b,[]).append((x,st,w)); continue
                        for q in ([me] if v else [(st,k) for k in range(3)]): D.setdefault(b,[]).append((x,q,w))
                    for t,d,c,m in N:
                        if m=='clef': c0=c; continue
                        if m=='gl': g.append(c); continue
                        k=tr+(12 if p=='H' and c0=='F' else 0); a=Q(len(g),2)
                        for j,z in enumerate(g):
                            for s,n in z: E.setdefault(b,[]).append((t-a-a+Q(j,2),Q(1,2),n+k,'g',p,dg,me,pg))
                        for s,n in c: E.setdefault(b,[]).append((t-a,d+a,n+k,m,p,dg,me,pg))
                        g=[]
    return E,D,P,nb
def inst(p,dg): return PT.get(p) or (p+dg if p=='Vn' else p)
def level(L,t):
    cur=66; ramp=None; L=[z for z in L if z[1] not in ACC]
    for k,(x,w) in enumerate(L):
        if x>t: break
        if w in VEL: cur=VEL[w]; ramp=None; continue
        assert w in('cr','dim'),w
        nx=next(((y,VEL[u]) for y,u in L[k+1:] if u in VEL and y>x),None); base=cur if ramp is None else lerp(ramp,x); up=w=='cr'; near=nx and nx[0]-x<=48
        ramp=(x,base,nx[0] if near else x+24,max(36,min(106,nx[1] if near and (nx[1]>base)==up else base+(14 if up else -14))))
    return lerp(ramp,t) if ramp else cur
def play():
    E,D,P,nb=build(); assert nb==275; ev=[]; dy={}; pr=set()
    for i,b in enumerate(SEQ):
        T=i*8
        for x,q,w in D.get(b,[]): dy.setdefault(q,[]).append((T+x,w))
        for x,st,w in P.get(b,[]): pr.add((T+x,st,w))
        for t,d,n,m,p,dg,me,pg in E.get(b,[]): ev.append(dict(t=T+t,d=d,n=n,m=m,p=p,i=inst(p,dg),me=me,b=b,pg=pg))
    for q in dy: dy[q]=sorted(set(dy[q]),key=lambda z:z[0])
    N=[]; lost=[]; ties=0; G={}
    for e in ev:
        L=dy.get(e['me'],[]); acc=any(x==e['t'] and w in ACC for x,w in L); m=e['m']
        e['v']=level(L,e['t'])+BAL[e['i']]+(12 if acc else 8 if '>' in m else 0)+(2 if e['t']%8==0 else 0)-(12 if m=='g' else 0); e['L']=L
        G.setdefault((e['p'],e['me'],e['n']),[]).append(e)
    for (p,me,n),L in G.items():
        L.sort(key=lambda e:e['t']); at={}; used=set()
        for e in L: at.setdefault(e['t'],[]).append(e)
        for e in L:
            if id(e) in used: continue
            d,x=e['d'],e; i=e['i']
            while '^' in x['m']:
                y=at.get(x['t']+x['d'],[])
                if not y: lost.append((x['pg'],x['b'],p,n)); break
                used.update(map(id,y)); y=max(y,key=lambda z:('^' in z['m'],z['d'])); d+=y['d']; x=y; ties+=1
            ns=[n]
            if i=='Dr': ns=[PERC[p]] if p!='GC' else [{48:36,55:49}[n]]
            if p=='Org' and me[0]=='Org3': ns=[n,n-12]
            if 'R' in e['m']: # 太鼓のロールは32分音符で打つ
                for k in range(int(d*2)): tt=e['t']+Q(k,2); N+=[[tt,Q(1,2),i,z,level(e['L'],tt)+BAL[i]-(7 if k%2 else 2)] for z in ns]
                continue
            g=Q(1,2) if "'" in e['m'] and d<=4 else Q(97,100)
            N+=[[e['t'],d*g,i,z,e['v']] for z in ns]
    N=[[round(t*U),max(60,round(d*U)),i,n,max(24,min(118,round(v)))] for t,d,i,n,v in N]; N.sort(key=lambda q:(q[0],q[2],q[3]))
    tp=[]; 
    for i,b in enumerate(SEQ):
        a,z=bpm(b)
        for k,q in enumerate((a,z)):
            if not tp or tp[-1][1]!=q: tp.append([(i*8+k*4)*U,float(q)])
    a=SEQ.index(267)*8*U # チャンネルの数が足りないので、グロッケンは267小節からオルガンのチャンネルを借りる（オルガンは267小節の1拍目で終わり、最後の275小節でまた出る）
    for z in N:
        if z[2]=='Org' and z[0]<a<z[0]+z[1]: z[1]=a-z[0]-60
        assert z[2]!='Org' or z[0]<a or z[0]>=SEQ.index(275)*8*U
    pr|={(SEQ.index(267)*8,'Gl','on'),(SEQ.index(275)*8,'Org','on')}
    pr=sorted([round(t*U),st,w] for t,st,w in pr)
    return N,nb,lost,ties,tp,pr
if __name__=='__main__':
    N,nb,lost,ties,tp,pr=play(); T=len(SEQ)*8*U; print(pr)
    j=dict(title='エルガー 威風堂々 第1番',ppq=1920,notes=N,tempo=tp,meter=[[0,4]],ctl=[],prog=pr,length=T)
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    print(len(N),'音',len(SEQ),'小節 つないだタイ',ties,'相手のないタイ',len(lost),sorted(set(lost))[:80])
    sec=sum((b[0]-a[0])/1920*60/a[1] for a,b in zip(tp,tp[1:]+[[T,0]])); print('秒',sec)
    for k in BAL:
        q=[z for z in N if z[2]==k]; print(k,len(q),min(z[3] for z in q),max(z[3] for z in q),end='; ')
    print(); I=list(BAL)
    for a in range(0,len(SEQ),12):
        w=[z for z in N if a*8*U<=z[0]<(a+12)*8*U]; print(SEQ[a],*(f"{k}{round(sum(z[4] for z in w if z[2]==k)/max(1,sum(z[2]==k for z in w)))}" for k in I if any(z[2]==k for z in w)))
