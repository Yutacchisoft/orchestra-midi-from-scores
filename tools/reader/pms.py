# MuseScore の総譜 -> 演奏データ。1楽章ずつ
from ms2 import *
from tomidi import play,pack,Q
import tomidi
STP=[0,2,4,5,7,9,11]; AC={'#':1,'b':-1,'n':0,'x':2,'bb':-2}
OLDHORN=True # 低音記号のホルンは1オクターブ低く書く古い習慣
KEYT={'C':0,'D':2,'E♭':3,'E':4,'F':5,'G':7,'A':9,'B♭':10,'B':11}
def part(l):
    """楽器名 -> (パート, 記譜から実音への移調)"""
    l=l.replace('♭','♭').strip(); l=re.sub(r'^Bb ','B♭ ',l); l=re.sub(r'^Eb ','E♭ ',l); l=l.replace('Bb alti','B♭ alti').replace('Cor.','Hn.')
    if l.startswith('Clarinet') and l.endswith('inB'): l='B♭ Cl.'
    w=l.lower()
    if w.startswith('bass') and ('cl.' in w or 'clarinet' in w): return 'BCl',-14
    if w.startswith('b cl'): return 'Cl',-2
    if w.startswith('b♭ hn') or 'b♭ alti' in w: return 'Hn',-2
    if w.startswith('tamb'): return 'Tamb',0
    if w.startswith('glock'): return 'Glk',24
    if w.startswith(('cell','vlc','vcs')): return 'Vc',0
    if w=='bass': return 'Cb',-12
    if w.startswith('tenor tr') or w.startswith('ten. tb'): return 'Tb',0
    if w.startswith('bass tr') or w.startswith('bass tb'): return 'BTb',0
    m=re.match(r'^(B♭|E♭|A♭|[A-G])\.? (Cl|Clarinet|Hn|Tpt|Trumpet)',l) or re.search(r'(?:in) (B♭|E♭|[A-G])\b',l); k=KEYT[m[1]] if m and m[1] in KEYT else None
    if w.startswith('picc'): return 'Picc',12
    if w.startswith('fl'): return 'Fl',0
    if 'english' in w or w.startswith('e. hn'): return 'CA',-7
    if w.startswith('ob'): return 'Ob',0
    if ' cl' in w or w.startswith('cl'): return 'Cl',{0:0,9:-3,10:-2,11:-2,3:3}[k if k is not None else 10]
    if w.startswith(('cbsn','contrabassoon')): return 'Cfg',-12
    if w.startswith('b') and ('bsn' in w or 'bassoon' in w): return 'Fg',0
    if 'hn' in w or 'horn' in w: return 'Hn',(k if k is not None else 5)-12
    if 'tpt' in w or 'trumpet' in w: return 'Tp',{0:0,2:2,3:3,4:4,5:5,10:-2,9:-3}[k or 0]
    if 'tbn' in w or 'trombone' in w: return 'Tb',0
    if w.startswith(('tba','tuba')): return 'Tu',0
    if w.startswith('timp'): return 'Tim',0
    if w.startswith('tri') or w.startswith('trgl'): return 'Tri',0
    if 'cym' in w: return 'Cym',0
    if 'drum' in w or 'b.d' in w: return 'BD',0
    if w.startswith(('vln','violin')) and not w.startswith(('violinc','violonc')): return ('Vn2' if re.search(r'[ns]\.? (2|ii)\b',w) else 'Vn1'),0
    if w.startswith(('vla','viola')): return 'Va',0
    if w.startswith(('vc','violonc')): return 'Vc',0
    if w.startswith(('cb','contrabass')): return 'Cb',-12
    raise Exception('楽器? '+l)
def perform(M,name=part):
    B,_=run(M); log=Counter(); T=Q(0); B0=B
    import os
    assert os.environ.get('BADOK') or not any(b.bad for b in B),[(b.no,b.bad) for b in B if b.bad]
    for b in B: b.t=T; T+=b.len
    ev=[];dyn=defaultdict(list);hair=[];prog=[];words=[];fer=[];open_=defaultdict(list);curves=0;U={};cres=[]
    for si,S in enumerate(M):
        sp=S.sp; st=S.S; parts=[name(l) for l in S.lab]; bs=[b for b in B if b.sys==si]; uid=[]
        for (p,_t),l in zip(parts,S.lab):
            q=(p,''.join(re.findall(r'\d',l.split('(')[0])) or '1'); U.setdefault(p,[]); 
            if q not in U[p]: U[p].append(q)
            uid.append((p,U[p].index(q)))
        def tof(x):
            for b in bs:
                if x<=b.x1:
                    A=sorted({(t,e.x) for o in b.out if o not in(None,'rep') for e,t,d in o})
                    if not A or x<=A[0][1]: return b.t
                    for (t0,x0),(t1,x1) in zip(A,A[1:]+[(b.len,b.x1)]):
                        if x0<=x<x1 or (t1==b.len and x>=x0): return b.t+t0+(t1-t0)*Q(round(1000*(x-x0)/(max(x1-x0,.1))),1000) if t1>t0 else b.t+t0
                    return b.t
            return bs[-1].t+bs[-1].len
        def staffof(y): # 段の下に書く記号
            c=[i for i in range(len(st)) if st[i].t>y-1]; i=max(c) if c else 0
            if i+1<len(st) and y-st[i+1].t<3*sp and st[i].b-y>7*sp: return i+1
            return i
        def above(y): return min(range(len(st)),key=lambda j:abs(st[j].t+3.5*sp-y) if y>st[j].b else 1e9)
        oct_=[]
        for g in S.gl:
            if g.k in('8va','8vb'):
                i=above(g.y) if g.k=='8va' else staffof(g.y); L=[l for l in S.LN if abs(l[1]-l[3])<.05 and abs(l[1]-g.y)<2.5*sp and max(l[0],l[2])>g.x and min(l[0],l[2])>g.x-1 and abs(l[0]-l[2])<S.x1]
                nx=min([h.x for h in S.gl if h.k in('8va','8vb') and h.x>g.x+1 and abs(h.y-g.y)<2.5*sp] or [1e9]); L=[l for l in L if min(l[0],l[2])<nx-1] # 同じ段に続けて次の記号があるときは、その手前まで
                if L: y8=min(L,key=lambda l:min(l[0],l[2]))[1]; L=[l for l in L if abs(l[1]-y8)<.3] # 点線と同じ高さの線だけ（加線を外す）
                L=[l for l in L if not any(abs(l[1]-(s.b+q*sp))<.1 for s in st for q in range(5))]; oct_.append((i,g.x-1.5*sp,max([max(l[0],l[2]) for l in L] or [g.x+4*sp]),12 if g.k=='8va' else -12)); log['オクターブ']+=1
        trs=[]
        for g in S.gl:
            if g.k in('tr','mor','turn') and not any(abs(g.x-u.x)<1*sp and abs(g.y-u.y)<1*sp for u in trs): trs.append(g)
        wav=[g for g in S.gl if g.k=='wav']; SN=[[] for _ in st]
        for b in bs:
            for i in range(len(st)):
                pt,tr=parts[i]
                if b.out[i]=='rep' or i in getattr(b,'empty',[]): continue
                acc={}; clefs=S.clef[i]; ks=S.key[i]
                for bx,nk in S.kch[i]:
                    if bx<=b.x0+1: ks=nk
                key=dict((l,AC[k]) for l,k in ks); tm={id(e):(t,d) for e,t,d in b.out[i]}; E=[e for e in b.ev[i] if e.kind=='n']
                done=set()
                for x,h in sorted([(h.x,h) for e in E for h in e.h],key=lambda z:(z[0],-z[1].y)):
                    if id(h) in done: continue
                    done.add(id(h))
                    if pt in('Dr','Tri','Cym','BD','Tamb'): h.m=h.w=h.nom=60; h.hasacc=False; h.let=(0,4); h.kk={}; continue
                    c=[c for c in clefs if c[0]<x][-1]; l,o=letter(c,h.pos); h.let=(l,o)
                    if h.acc: acc[l,o]=AC[h.acc]
                    h.nom=12*(o+1)+STP[l]+acc.get((l,o),key.get(l,0)); h.w=h.nom+sum(v for j,a,z,v in oct_ if j==i and a<=x<=z); h.m=h.w+tr+(12 if pt=='Hn' and c[1]=='F' and OLDHORN else 0); h.kk=key; h.hasacc=bool(h.acc)
                main=[e for e in E if not e.small]; gr=[e for e in E if e.small]; allm=sorted([e for e in b.ev[i] if not e.small],key=lambda e:e.x)
                for e in main:
                    t,d=tm[id(e)]
                    if d==0: continue
                    for h in {id(h):h for h in e.h}.values():
                        n=Obj(part=pt,uid=uid[i],i=i,si=si,bar=b,t=b.t+t,d=d,m=h.m,h=h,e=e,x=h.x,tie=None,gr=[],after=[],trl=None,art=e.art,tr=e.tr,alt=e.alt if e.k=='H2' else 0,leg=False); SN[i].append(n); ev.append(n)
                for g in gr:
                    nx=[e for e in allm if e.x>g.x+.1*sp]; pv=[e for e in main if e.x<=g.x+.1*sp]; k=(g.x,tuple(h.m for h in g.h)); last=max([q.x for q in gr if q.x>=g.x and (not nx or q.x<nx[0].x)]+[g.x])
                    if pv and (not nx or nx[0].kind=='r') :
                        for n in SN[i]:
                            if n.e is pv[-1]: n.after.append(k)
                        log['後ろの小さい音']+=1; continue
                    if nx:
                        for n in SN[i]:
                            if n.e is nx[0] or (n.e.kind=='n' and abs(n.e.x-nx[0].x)<.9*sp and n.e.up==g.up and len(main)>1): n.gr.append(k)
                    else: b.pend=getattr(b,'pend',[])+[(i,k)]; log['次の小節への装飾音']+=1
        for b in bs:
            for i,k in getattr(b,'pend',[]):
                for n in SN[i]:
                    if n.bar.no==b.no+1 and n.t==b.t+b.len: n.gr.append(k)
        seen=set()
        for q in S.CV:
            a,z=q[0],q[1]
            if a[0]>z[0]: a,z=z,a
            k=(round(a[0]),round(a[1]),round(z[0]),round(z[1]))
            if k in seen or z[0]-a[0]<1.0*sp: continue
            seen.add(k); curves+=1
            def cand(pt,side):
                r=[]
                for L in SN:
                    for n in L:
                        dx=pt[0]-(n.h.x+.6*sp); dy=abs(pt[1]-n.h.y)
                        if (-.7*sp<dx<2.5*sp if side=='a' else -2.5*sp<dx<.7*sp) and dy<1.8*sp: r.append((dy+.25*abs(dx),id(n),n))
                return [n for _,_,n in sorted(r)]
            A=cand(a,'a'); Z=cand(z,'z'); ok=False
            for n in A[:3]:
                for m in Z[:3]:
                    if n.i==m.i and n.h.pos==m.h.pos and m.t==n.t+n.d and not({'st','wed'}&n.art) and (not m.h.hasacc or m.m==n.m) and n.tie is None: n.tie=m; ok=True; break
                if ok: break
            if ok: log['タイ']+=1; continue
            if A and z[0]>S.x1-2.5*sp:
                for n in A[:2]:
                    if n.t+n.d==bs[-1].t+bs[-1].len: open_[n.uid].append(n)
            if Z and not A:
                for m in Z[:2]:
                    if m.t!=bs[0].t: continue
                    for n in open_.get(m.uid,[]):
                        if n.si==si-1 and n.h.pos==m.h.pos and n.tie is None and (not m.h.hasacc or m.m==n.m) and n.h.let==m.h.let: n.tie=m; log['タイ']+=1; ok=True; break
                    if ok: break
            if ok: continue
            i=(A or Z or [None])[0]
            if i is not None:
                for n in SN[i.i]:
                    if a[0]-.8*sp<n.h.x+.6*sp<z[0]-.6*sp: n.leg=True
        for g in trs:
            c=[(abs(n.x-g.x)+.12*max(0,g.y-st[n.i].t)+(0 if g.y>st[n.i].b else 50),id(n),n) for L in SN for n in L if abs(n.x-g.x)<2.4*sp and st[n.i].b-6*sp<g.y<st[n.i].t+13*sp]
            c=[q for q in c if not any(st[j].t<g.y and st[j].t>st[q[2].i].t for j in range(len(st)))]
            cn=[(abs(n.h.y-g.y),id(n),n) for L in SN for n in L if abs(n.x-g.x)<1.2*sp and abs(n.h.y-g.y)<3.2*sp] # すぐ上下に玉があれば、それに付ける
            if cn and g.k=='tr' and not __import__('os').environ.get('OLDTR'): c=cn
            if not c: log['トリル不明']+=1; print('トリル不明',S.page,g.x,g.y); continue
            e=min(c)[2].e; c=[n for L in SN for n in L if n.e is e]; up=[h for h in S.gl if h.k in('#','n','b') and (.5*sp<abs(h.y-g.y)<4*sp or getattr(h,'used',0)==2 and h.x<g.x-.5*sp and abs(h.y-g.y)<1*sp) and abs(h.x-g.x)<1.6*sp and getattr(h,'used',2)==2 and not any(n.h.acc and abs(n.h.y-h.y)<.3*sp for n in c)]
            for n in c: n.trl=(g.k,up[0].k if up else None)+((bool(up) and up[0].y<g.y,g.x-n.x) if g.k=='turn' else ())
        for g in wav: # 波線がかかる音
            for i,L in enumerate(SN):
                if not(st[i].t<g.y<st[i].t+11*sp) or any(st[j].t<g.y and st[j].t>st[i].t for j in range(len(st))): continue
                for n in L:
                    if n.x-.5*sp<=g.x and tof(g.x)<n.t+n.d and tof(g.x)>=n.t and n.trl is None and n.x<g.x: n.trl=('tr','wav')
        dc=[]
        for g in sorted(S.dy,key=lambda g:(round(g.y),g.x)): # 隣り合う文字は一つの記号（ff + z = ffz）
            if dc and abs(dc[-1][1]-g.y)<.4 and 0<g.x-dc[-1][3]<3.2*sp and g.k in('z','f','p','fp') and dc[-1][2]+g.k in('ffz','fffz','sfz','fz','sf','rf','rfz','fp','mf','mp','sfp','ffp','pp','ff','sffz'): dc[-1][2]+=g.k; dc[-1][3]=g.x
            else: dc.append([g.x,g.y,g.k,g.x])
        for x,y,k,_x in dc: dyn[uid[staffof(y)]].append((tof(x+1.0*sp),k)); log['強弱 '+k]+=1
        for g in S.gl:
            if g.k=='fer': fer.append((tof(g.x+.3*sp),g.x,si))
        for w in S.tx:
            y=w.t.lower().strip('()'); t=tof(w.x+.6*sp); words.append((t,w.t,round(w.y)))
            if y.startswith(('pizz','arco')): prog.append((t,uid[above(w.y)],'pizz' if 'pizz' in y else 'arco'))
            elif y.startswith(('cresc','dim','decresc')) :
                L=[l for l in S.LN if abs(l[1]-l[3])<.05 and abs(l[1]-w.y)<1.2*sp and min(l[0],l[2])>w.x and max(l[0],l[2])-min(l[0],l[2])>0]
                e=w.x1
                for l in sorted(L,key=lambda l:min(l[0],l[2])):
                    if min(l[0],l[2])-e<4*sp: e=max(e,l[0],l[2])
                cres.append((uid[staffof(w.y)],t,tof(e) if e>w.x1+2*sp else None,1 if y[0]=='c' else -1,w.t[0]=='(',e>S.x1-6*sp,si))
        sl=[l if l[0]<l[2] else(l[2],l[3],l[0],l[1]) for l in S.LN if 2*sp<abs(l[2]-l[0]) and .12<abs(l[1]-l[3])<2*sp]; hh=set()
        for a in range(len(sl)):
            for c in range(a+1,len(sl)):
                p,q=sl[a],sl[c]
                if abs(p[0]-q[0])<.5 and abs(p[2]-q[2])<.5 and abs(p[1]-q[1])<2.6*sp and abs(p[3]-q[3])<2.6*sp and abs(abs(p[1]-q[1])-abs(p[3]-q[3]))>.5*sp:
                    k=(round(p[0]),round(p[2]),round(p[1]+q[1])); 
                    if k in hh: continue
                    hh.add(k); up=abs(p[1]-q[1])<abs(p[3]-q[3]); hair.append((uid[staffof((p[1]+q[1])/2)],tof(p[0]),tof(p[2]),1 if up else -1)); log['松葉']+=1
    cres.sort(key=lambda c:(c[0],c[1])); done=set()
    for i,c in enumerate(cres):
        if i in done or c[4]: continue
        e=c[2] if c[2] is not None else c[1]+8; j=i; full=c[5]
        while full and j+1<len(cres) and cres[j+1][0]==c[0] and cres[j+1][4] and cres[j+1][6]==cres[j][6]+1: j+=1; done.add(j); e=cres[j][2] or e; full=cres[j][5]
        hair.append((c[0],c[1],e,c[3])); log['cresc/dim']+=1
    inn={id(n.tie) for n in ev if n.tie is not None}
    for n in ev:
        if id(n) in inn or n.tie is None: continue
        while n.tie is not None:
            if n.tie.m!=n.m: log['タイで引き継いだ臨時記号']+=1; n.tie.m=n.m; n.tie.h.w=n.h.w
            n=n.tie
    # 繰り返し
    N=len(B); rs=set();re_=set();v1={};
    for S in M:
        bs=[b for b in B if b.S is S]; sp=S.sp
        for g in S.gl:
            if g.k!='rep': continue
            for b in bs:
                if 0<b.x1-g.x<2.6*sp: re_.add(b.no)
                elif 0<=g.x-b.x0<3*sp or (b is bs[0] and 0<g.x-b.x0<30*sp): rs.add(b.no)
        for w in S.tx:
            if w.t in('1.','2.') and w.y>S.S[0].t+.5*sp:
                for b in bs:
                    if b.x0-1<=w.x<b.x0+(30 if b is bs[0] else 5)*sp: v1.setdefault(b.no,w.t)
    order=[];a=1
    for r_ in sorted(re_):
        s=max([x for x in rs if x<=r_ and x>=a] or [a]); f=[x for x,t in v1.items() if t=='1.' and s<=x<=r_]; order+=list(range(a,r_+1))+list(range(s,(min(f) if f and v1.get(r_+1)=='2.' else r_+1))); a=r_+1
    order+=list(range(a,N+1)); log['曲線']=curves
    R=Obj(B=B,ev=ev,dyn=dyn,hair=hair,prog=prog,log=log,T=T,SY=M,words=words,fer=fer,order=order,rep=(sorted(rs),sorted(re_),v1),U=U); return R
def fermata(R,tempo,f=.5):
    """フェルマータの音だけ遅くする"""
    q=lambda t:[b for a,b in sorted(tempo) if a<=t][-1]; add={}
    for t,x,si in R.fer:
        c=[n for n in R.ev if n.si==si and abs(n.x-x)<1.2*R.SY[si].sp and n.t<=t+Q(1,2)]
        if c: n=max(c,key=lambda n:n.t); add.setdefault(n.t,n.t+n.d)
    o=sorted(tempo)
    for a,z in sorted(add.items()): v=q(a); w=q(z); o=[e for e in o if not a<=e[0]<z]+[(a,v*f)]+([] if any(e[0]==z for e in o) or z>=R.T else [(z,w)]); o.sort()
    return o
if __name__=='__main__':
    d=sys.argv[1]
    for k in map(int,sys.argv[2:]):
        R=perform(movements(P+f'dl_{d}/s.pdf')[k-1]); r=defaultdict(list)
        for n in R.ev: r[n.part].append(n.m)
        print(d,k,'小節',len(R.B),'音',len(R.ev),dict(R.log)); print('  音域',{p:(min(v),max(v),len(v)) for p,v in r.items()}); print('  パート',R.U); print('  反復',R.rep,'演奏小節数',len(R.order)); print('  pizz/arco',[(next(b.no for b in R.B if b.t<=t<b.t+b.len),u,w) for t,u,w in sorted(R.prog,key=lambda z:z[0])][:40]); print('  トリル',Counter((n.part,n.trl) for n in R.ev if n.trl),'前',sum(1 for n in R.ev if n.gr),'後',sum(1 for n in R.ev if n.after),'フェルマータ',len(R.fer),'震',sum(1 for n in R.ev if n.tr))
