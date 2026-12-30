# ワルキューレの騎行: walk_src.py -> walkure.score（walk.py 出力）。 build() は検査にも使う
import json,zlib,sys; from walkp import *
from fractions import Fraction as Q
PT={'Pc':'Picc','EH':'CA','BCl':'Cl','H':'Hn','BTp':'Tp','Pk':'Tim','Tu':'Tb'}; U=480
VEL=dict(p=52,mf=68,f=84,pf=92,ff=100,fp=60)
BAL=dict(Picc=-14,Fl=-8,Ob=-8,CA=-8,Cl=-10,Fg=-4,Hn=2,Tp=0,Tb=6,Tim=-4,Vn1=-2,Vn2=-4,Va=-2,Vc=0,Cb=-2,Dr=-14)
def digits(p,dg): return [p+c for c in dg] or [p]
def build():
    ev=[]; dy={}; nb=0  # dy: 奏者 -> [(時刻,印)]
    for pg,n0,bl,rows in parse():
        assert all(b==18 for b in bl) and n0==nb,(pg,n0,nb); nb=n0+len(bl)
        for r,row in enumerate(rows):
            for v,(p,dg,tr,vs) in enumerate(row):
                pl=digits(p,dg)
                for i,(cl,N,D) in enumerate(vs):
                    t0=(n0+i)*18; c0=cl
                    for x,w in D:
                        for q in (pl if v else pl+[z for o in row[1:] for z in digits(o[0],o[1])]): dy.setdefault(q,[]).append((t0+x,w))
                    for t,d,c,m in N:
                        if m=='clef': c0=c; continue
                        k=tr+(12 if p=='H' and c0=='F' else 0)
                        for s,n in c: ev.append(dict(t=t0+t,d=d,n=n+k,m=m,p=p,pl=pl[0],pg=pg,row=r,s=s,wr=n))
    for q in dy: dy[q]=sorted(set(dy[q]),key=lambda z:z[0])
    return ev,dy,nb
def level(L,t):
    v=66; i=0; cur=(0,66); ramp=None
    for k,(x,w) in enumerate(L):
        if x>t: break
        if w in VEL: cur=(x,VEL[w]); ramp=None
        elif ramp is None or 1:
            nx=next(((y,VEL[u]) for y,u in L[k+1:] if u in VEL),None); base=cur[1] if ramp is None else lerp(ramp,x); up=w=='cr'
            end=nx[0] if nx and nx[0]-x<=108 else x+54; tgt=(nx[1] if nx and nx[0]-x<=108 and (nx[1]>base)==up else base+(16 if up else -16)); ramp=(x,base,end,max(36,min(104,tgt)))
    return lerp(ramp,t) if ramp else cur[1]
def lerp(r,t): return r[1]+(r[3]-r[1])*float(min(1,max(0,Q(t-r[0])/max(1,r[2]-r[0]))))
def play():
    ev,dy,nb=build(); N=[]; ties=0; lost=[]
    ev.sort(key=lambda e:(e['t'],e['p'])); G={}
    for e in ev:
        inst=PT.get(e['p'],e['p']); a=None
        if e['p']=='Dr': inst='Dr'
        elif e['p']=='Vn': inst=e['pl'][:3]
        v=level(dy.get(e['pl'],[]),e['t'])+BAL[inst]+(9 if '>' in e['m'] else 0)+(2 if e['t']%6==0 else 0)-(3 if 'l' in e['m'] and e['t']%3 else 0)
        n=e['n']; roll=False
        if e['p']=='Dr': n={'Dr1':49,'Dr2':45,'Dr3':81,'Dr':49}[e['pl']]
        if '%' in e['m'] and 'l' not in e['m']: roll=True
        e2=dict(t=Q(e['t']),d=Q(e['d']),i=inst,n=n,v=v,tie='^' in e['m'],st="'" in e['m'],roll=roll,w=(e['p'],e['pl'],e['pg'],e['t']//18),lv=dy.get(e['pl'],[])); G.setdefault((e['p'],inst,n),[]).append(e2)
    for (p,inst,n),L in G.items():
        L.sort(key=lambda e:e['t']); at={}
        for e in L: at.setdefault(e['t'],[]).append(e)
        used=set()
        for e in L:
            if id(e) in used: continue
            t,d,x=e['t'],e['d'],e
            while x['tie']:
                y=[z for z in at.get(x['t']+x['d'],[])]
                if not y: 
                    if not e['roll']: lost.append(x['w']+(n,))
                    break
                for z in y: used.add(id(z))
                y=max(y,key=lambda z:(z['tie'],z['d'])); d+=y['d']; x=y; ties+=1
            if e['roll']:
                k=int(d*2)
                for q in range(k): tt=t+Q(q,2); N.append([tt,Q(1,2),inst,n,level(e['lv'],tt)+BAL[inst]-(6 if q%2 else 0)])
                continue
            g=Q(1,2) if e['st'] and d<=4 else Q(97,100)
            N.append([t,d*g,inst,n,e['v']])
    N=[[round(t*U),max(60,round(d*U)),i,n,max(24,min(116,round(v)))] for t,d,i,n,v in N]; N.sort(key=lambda q:(q[0],q[2],q[3]))
    return N,nb,lost,ties
if __name__=='__main__':
    N,nb,lost,ties=play(); T=nb*18*U; e=T-2*18*U
    from collections import Counter
    j=dict(title='ワーグナー ワルキューレの騎行',ppq=1920,notes=N,tempo=[[0,147.]],meter=[[0,9]],ctl=[],prog=[],length=T)
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    print(len(N),'音',nb,'小節 つないだタイ',ties,'相手のないタイ',len(lost)); print(lost[:60]); print({k:(sum(1 for q in N if q[2]==k),min(q[3] for q in N if q[2]==k),max(q[3] for q in N if q[2]==k)) for k in BAL if any(q[2]==k for q in N)})
