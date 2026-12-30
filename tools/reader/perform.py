import sys,math
from notes import *
import os; P=os.environ.get('SCORE_DIR','.')+'/'
STP=[0,2,4,5,7,9,11]; AC={'#':1,'b':-1,'n':0,'x':2}
RAD=[('Picc',12),('Fl',0),('Ob',0),('Cl',-3),('Fg',0),('Hn',-7),('Hn',-7),('Tp',-3),('Tb',0),('Tu',0),('Dr',0),('Vn1',0),('Vn2',0),('Va',0),('Vc',0),('Cb',-12)]
def tellparts(S,labs):
    out=[];n=len(S.S); solo=0
    for i,l in enumerate(labs):
        l2=l.replace('Hn','').replace('Tbn','').replace('.','').replace('Tbne','').replace('Tbe','')
        if l.startswith('Picc'): r=('Picc',12)
        elif l.startswith('Fl'): r=('Fl',0)
        elif l in('Ob.',) or 'Oboe' in l: r=('Ob',0)
        elif l.startswith('C.A'): r=('CA',-7)
        elif l.startswith('Cl') or 'Clar' in l: r=('Cl',-3)
        elif l.startswith('Bn') or 'Bassoon' in l: r=('Fg',0)
        elif '(G)' in l or l=='G12': r=('Hn',-5)
        elif '(E)' in l and 'Tr' not in l or 'Horns' in l: r=('Hn',-8)
        elif l.startswith('Tr.') or 'Trumpet' in l: r=('Tp',4)
        elif l in('12','3','Tbn.3','Tbne.3','3Trombones3'): r=('Tb',0)
        elif l.startswith('Timp'): r=('Tim',0)
        elif l.startswith('Tri'): r=('Tri',0)
        elif l.startswith('Cym'): r=('Cym',0)
        elif l in('B.D.','BassDrum'): r=('BD',0)
        elif l in('Vln.I','ViolinI'): r=('Vn1',0)
        elif l in('Vln.II','ViolinII'): r=('Vn2',0)
        elif l.startswith('Vla') or l=='Viola': r=('Va',0)
        elif l in('Vc.','Violoncelliripieni'): r=('Vc',0)
        elif l in('Cb.','Contrabass'): r=('Cb',-12)
        elif l in('','Vc.Soli','VioloncelloSoli'): solo+=1; r=('S%d'%solo,0)
        else: raise Exception(l)
        out.append(r)
    return out
def labels(S):
    o=[]
    for i,s in enumerate(S.S):
        m=(s.t+s.b)/2; t=[g for g in S.tx if g[0]<S.x0-2 and abs(g[1]-m)<16 and g[1]<S.S[0].t+10 and min(range(len(S.S)),key=lambda j:abs((S.S[j].t+S.S[j].b)/2-g[1]))==i]
        t.sort(key=lambda g:(-round(g[1]),g[0])); o.append(''.join(g[5] for g in t).replace(' ',''))
    return o
def words(S,kind):
    G=[g for g in S.tx if g[0]>S.x0+8]; G.sort(key=lambda g:(-round(g[1]),g[0])); out=[];cur=None
    for g in G:
        if cur and abs(cur[1]-g[1])<.5 and g[0]-cur[3]<g[4]*1.1: cur[2].append(g[3]); cur[3]=g[0]
        else: cur=[g[0],g[1],[g[3]],g[0]]; out.append(cur)
    RW={(26,2,33,33,37):'pizz.',(14,15,3,4):'arco',(2,3,4,5,2,6):'cresc.',(3,4,5,2,6):'cresc.'}
    return [(c[0],c[1],RW.get(tuple(c[2]),'') if kind=='rad' else ''.join(map(chr,c[2])).strip()) for c in out]
def perform(fn,kind):
    SY=read(fn,kind,None,None); B,_=build(SY,kind); log=Counter()
    for b in B: solve(b); assert not b.bad,(b.no,b.bad)
    T=Q(0)
    for b in B: b.t=T; T+=b.len
    ev=[]   # 1音ごと
    dyn=defaultdict(list); hair=[]; prog=[]; ties_open={}
    curves=0; tieN=0
    for si,S in enumerate(SY):
        sp=S.sp; st=S.S; parts=RAD if kind=='rad' else tellparts(S,labels(S)); S.parts=parts
        bs=[b for b in B if b.sys==si]
        uid=[]; c0=Counter()
        for q,(p,_t) in enumerate(parts):
            k=(p,_t)
            if kind=='tell' and p=='Hn': u=0 if _t==-5 else (9 if S.page==17 and q==5 else 1)
            elif kind=='tell' and p=='Tb': u=1 if '3' in labels(S)[q] else 0
            else: u=c0[p]
            uid.append((p,u)); c0[p]+=1
        def tof(x):
            for b in bs:
                if x<=b.x1:
                    A=sorted({(t,e.x) for o in b.out if o not in(None,'rep') for e,t,d in o}); 
                    if not A or x<=A[0][1]: return b.t
                    for (t0,x0),(t1,x1) in zip(A,A[1:]+[(b.len,b.x1)]):
                        if x0<=x<x1 or (t1==b.len and x>=x0): return b.t+t0+(t1-t0)*Q(round(1000*(x-x0)/(max(x1-x0,.1))),1000) if t1>t0 else b.t+t0
                    return b.t
            return bs[-1].t+bs[-1].len
        def staffof(y): # 記号が属する段 (下に書く)
            c=[i for i in range(len(st)) if st[i].t>y-1]; return max(c) if c else 0
        # 高さ
        oct_=[]
        g8=sorted([g for g in S.gl if g.k=='8va'],key=lambda g:g.x); used=[]
        for g in g8:
            if any(abs(g.y-u.y)<5 and g.x-u.x<12 for u in used): continue
            used.append(g); e=[h for h in S.gl if h.k=='8end' and abs(h.y-g.y)<9 and h.x>g.x]
            i=min(range(len(st)),key=lambda i:abs(st[i].t-g.y)+(100 if st[i].t>g.y else 0)); oct_.append((i,g.x-(20 if g.x<S.x0+35 else 1),e[0].x+3 if e else S.x1))
        trs=[]
        for g in S.gl:
            if g.k in('tr','mor') and not any(abs(g.x-u.x)<12 and abs(g.y-u.y)<8 for u in trs): trs.append(g)
        wav=[g for g in S.gl if g.k=='wav']
        staffnotes=[[] for _ in st]
        for b in bs:
            for i in range(len(st)):
                part,tr=parts[i]
                if b.out[i]=='rep' or (i in getattr(b,'empty',[]) ): continue
                acc={}; clefs=S.clef[i]; key=dict((l,AC[k]) for l,k in S.key[i])
                tm={id(e):(t,d) for e,t,d in b.out[i]}
                E=[e for e in b.ev[i] if e.kind=='n']
                hs=sorted([(h.x,h,e) for e in E for h in e.h],key=lambda z:(z[0],-z[1].y)); done=set()
                for x,h,e in hs:
                    if id(h) not in done:
                        done.add(id(h))
                        if part in('Dr','Tri','Cym','BD'): h.m=h.pos
                        else:
                            c=[c for c in clefs if c[0]<x][-1]; l,o=letter(c,h.pos); h.let=(l,o)
                            if h.acc: acc[l,o]=AC[h.acc]
                            h.nom=12*(o+1)+STP[l]+acc.get((l,o),key.get(l,0)); h.w=h.nom+(12 if any(j==i and a<=x<=z for j,a,z in oct_) else 0); h.m=h.w+tr; h.kk=key; h.hasacc=bool(h.acc)
                main=[e for e in E if not e.small]; gr=[e for e in E if e.small]
                for e in main:
                    t,d=tm[id(e)]
                    if d==0: continue
                    for h in {id(h):h for h in e.h}.values():
                        n=Obj(part=part,uid=uid[i],i=i,si=si,bar=b,t=b.t+t,d=d,m=h.m,h=h,e=e,x=h.x,tie=None,isl=False,gr=[],trl=None,art=e.art,tr=e.tr,alt=e.alt if e.k=='H2' else 0,leg=False,cont=False)
                        staffnotes[i].append(n); ev.append(n)
                for g in gr:
                    nx=[e for e in main if e.x>g.x]; 
                    if nx: tg=min(nx,key=lambda e:e.x)
                    else: tg=None
                    if tg is None:
                        nb=[q for q in bs if q.no==b.no+1]; log['次の小節への装飾音']+=1
                        if nb and b.out[i]!='rep': b.pend=getattr(b,'pend',[])+[(i,g)]
                        continue
                    for n in staffnotes[i]:
                        if n.e is tg: n.gr.append((g.x,[h.m for h in g.h]))
        for b in bs:
            for i,g in getattr(b,'pend',[]):
                c=[n for n in staffnotes[i] if n.bar.no==b.no+1 and n.t==b.t+b.len]
                for n in c: n.gr.append((g.x,[h.m for h in g.h]))
        # 曲線: タイかスラーか
        seen=set()
        for q in S.CV:
            a,z=q[0],q[1]
            if a[0]>z[0]: a,z=z,a
            k=(round(a[0]),round(a[1]),round(z[0]),round(z[1]))
            if k in seen or z[0]-a[0]<1.2*sp: continue
            seen.add(k); 
            if not st[-1].b-16*sp<a[1]<st[0].t+16*sp: continue
            curves+=1
            def cand(pt,side):
                r=[]
                for L in staffnotes:
                    for n in L:
                        dx=pt[0]-(n.h.x+.6*sp); dy=abs(pt[1]-n.h.y)
                        if (-.6*sp<dx<2.3*sp if side=='a' else -2.3*sp<dx<.6*sp) and dy<1.7*sp: r.append((dy+.25*abs(dx),id(n),n))
                return [n for _,_,n in sorted(r)]
            A=cand(a,'a'); Z=cand(z,'z'); ok=False
            for n in A[:2]:
                for m in Z[:2]:
                    if n.i==m.i and n.h.pos==m.h.pos and m.t==n.t+n.d and not({'st','wed'}&(n.art|m.art)) and (not m.h.hasacc or m.m==n.m if n.part!='Dr' else True):
                        n.tie=m; ok=True; break
                if ok: break
            if ok: tieN+=1; continue
            if A and z[0]>S.x1-2.2*sp and A[0].t+A[0].d==bs[-1].t+bs[-1].len:
                ties_open.setdefault(A[0].uid,[]).append(A[0]); 
            if Z and a[0]<bs[0].x1 and Z[0].t==bs[0].t and a[0]<Z[0].h.x-.5*sp and all(n.t>=bs[0].t for n in Z[:1]) and not A:
                for n in ties_open.get(Z[0].uid,[]):
                    for m in Z[:2]:
                        if n.si==si-1 and n.h.pos==m.h.pos and n.tie is None and not m.h.hasacc and n.h.let==m.h.let: n.tie=m; tieN+=1; ok=True; break
                    if ok: break
            if ok: continue
            i=(A or Z or [None])[0]
            if i is not None:
                L=[n for n in staffnotes[i.i] if a[0]-.8*sp<n.h.x+.6*sp<z[0]-.6*sp]
                for n in L: n.leg=True
        # トリル
        for g in trs:
            c=[n for L in staffnotes for n in L if abs(n.x-g.x)<2.2*sp and n.i==min(range(len(st)),key=lambda i:0 if st[i].b-3*sp<g.y<st[i].t+(11 if st[i].n==5 else 9)*sp and all(not(st[j].b-2*sp<g.y<st[j].t+7*sp) for j in range(len(st)) if j!=i and abs(st[j].t-g.y)<abs(st[i].t-g.y)) else 1+abs(st[i].t+4*sp-g.y))]
            if not c: log['トリル不明']+=1; print('トリル不明',S.page,g.x,g.y); continue
            xm=min(c,key=lambda n:abs(n.x-g.x)).e; c=[n for n in c if n.e is xm]
            up=[h for h in S.gl if h.k in('#','n','b') and 0<h.y-g.y<4*sp and abs(h.x-g.x)<2.5*sp]
            for n in (c if g.k=='tr' else c[-1:]): n.trl=(g.k,up[0].k if up else None)
        for L in staffnotes:
            for n in L:
                if n.trl is None and wav:
                    s=st[n.i]
                    if any(abs(g.x-n.x-1.5*sp)<2*sp and s.t<g.y<s.t+11*sp and not any(st[j].b-1<=g.y+0 and st[j].t<g.y and st[j].t>s.t for j in range(len(st))) for g in wav): n.trl=('tr','wav')
        # 強弱
        D=sorted([g for g in S.gl if g.k in('p','f','s','m')],key=lambda g:(round(g.y),g.x)); cl=[]
        for g in D:
            if cl and abs(cl[-1][1]-g.y)<1 and g.x-cl[-1][3]<3.2*sp: cl[-1][2]+=g.k; cl[-1][3]=g.x
            else: cl.append([g.x,g.y,g.k,g.x])
        for x,y,k,_x in cl:
            if x<S.x0: continue
            dyn[uid[staffof(y)]].append((tof(x+1.0*sp),k)); log['強弱 '+k]+=1
        for x,y,w in words(S,kind):
            i=staffof(y); t=tof(x)
            if w.lower().startswith(('pizz','div. pizz','arco')):
                j=min(range(len(st)),key=lambda j:abs(st[j].t+3.5*sp-y)); prog.append((t,uid[j],'pizz' if 'pizz' in w else 'arco'))
            elif w in('sotto voce',): dyn[uid[i]].append((t,'pp'))
            elif w.startswith('tutta forza'): dyn[uid[i]].append((t,'ff'))
            elif w.startswith('dolce'): dyn[uid[i]].append((t,'p'))
            elif w.startswith(('cresc','rinforz')): hair.append((uid[i],t,t+8,1))
            elif w.startswith('smorz'): hair.append((uid[i],t,t+6,-1))
        sl=[l for l in S.LN if 2*sp<abs(l[2]-l[0]) and .15<abs(l[1]-l[3])<2*sp and st[-1].b-12*sp<l[1]<st[0].t+3*sp]
        sl=[(l if l[0]<l[2] else (l[2],l[3],l[0],l[1])) for l in sl]
        for a in range(len(sl)):
            for c in range(a+1,len(sl)):
                p,q=sl[a],sl[c]
                if abs(p[0]-q[0])<.5 and abs(p[2]-q[2])<.5 and (abs(p[1]-q[1])<.3)!=(abs(p[3]-q[3])<.3):
                    up=abs(p[1]-q[1])<.3; hair.append((uid[staffof(p[1])],tof(p[0]),tof(p[2]),1 if up else -1)); log['松葉']+=1
    inn={id(n.tie) for n in ev if n.tie is not None}
    for n in ev:
        if id(n) in inn or n.tie is None: continue
        while n.tie is not None:
            if n.tie.m!=n.m: log['タイで引き継いだ臨時記号']+=1; n.tie.m=n.m; n.tie.h.w=n.h.w
            n=n.tie
    for n in ev: # 打ち直し版が書き落とした波線（印刷譜 27ページ）
        if kind=='tell' and n.part=='Tri' and 220<=n.bar.no<=225 and n.d>1 and not n.trl: n.trl=('tr','wav'); log['印刷譜で補った連打']+=1
    log['曲線']=curves; log['タイ']=tieN
    return Obj(B=B,ev=ev,dyn=dyn,hair=hair,prog=prog,log=log,T=T,SY=SY)
if __name__=='__main__':
    for k,f in(('rad','dl_score_radetzky_typeset/radetzky.pdf'),('tell','dl_score_tell_typeset/tell.pdf')):
        R=perform(P+f,k); print(k,len(R.ev),dict(R.log)); r=defaultdict(list)
        for n in R.ev: r[n.part].append(n.m)
        print({p:(min(v),max(v),len(v)) for p,v in r.items()}); print(sorted(R.prog,key=lambda z:z[0])[:60]); print('装飾音',sum(1 for n in R.ev if n.gr),'トリル',Counter((n.part,n.trl) for n in R.ev if n.trl))
