import sys,json,zlib
from perform import *
LV={'pppp':20,'ppp':28,'ffff':120,'pp':38,'p':52,'mp':62,'mf':74,'f':90,'ff':106,'fff':114}
def upper(n):
    l,o=n.h.let; l2=(l+1)%7; o2=o+(l==6); a=n.trl[1]; k=n.h.kk.get(l2,0) if a in(None,'wav') else AC[a]
    return n.m+(12*(o2+1)+STP[l2]+k)-n.h.nom
SH={'S%d'%i:'CA' for i in range(1,6)}   # チャンネルを共用するパート
def snapdyn(R):
    # 強弱記号は符頭とわずかにずれて印刷される。鳴っている音の出だし（または次の音の出だし）に合わせる
    on=defaultdict(dict)
    for n in R.ev: on[n.uid][n.t]=max(on[n.uid].get(n.t,0),n.d)
    for u,L in R.dyn.items():
        O=sorted(on[u].items()); o=[]
        for t,k in L:
            p=[q for q in O if q[0]<=t]; x=[q for q in O if q[0]>t]
            if p and t<p[-1][0]+p[-1][1]:
                a,d=p[-1]; z=a+d; f=(t-a)/d
                if f<=Q(2,5) or t-a<=Q(1,3): t=a
                elif f>=Q(7,10) and x and x[0][0]==z: t=z
            elif x and x[0][0]-t<=Q(1,2): t=x[0][0]
            o.append((t,k))
        R.dyn[u]=o
def expression(curves,notes):
    # 音の途中の強弱。同じチャンネルで別に鳴っている音があれば付けない。戻すのは次の音の出だし
    ch=defaultdict(list); out=[]
    for a,d,p,k,v in notes: ch[SH.get(p,p)].append((a,a+d))
    G=defaultdict(list)
    for t,d,p,c in curves: G[SH.get(p,p),t].append((d,c))
    import bisect
    for p,L in ch.items(): L.sort()
    mx={p:max(z-a for a,z in L) for p,L in ch.items()}
    for (p,t),L in sorted(G.items(),key=lambda q:(q[0][0],q[0][1])):
        d=max(x for x,_ in L); N=ch[p]; e=Q(1,50)
        i=bisect.bisect_left(N,(t-mx[p],)); ov=[]
        while i<len(N) and N[i][0]<t+d-e:
            if N[i][1]>t+e: ov.append(N[i])
            i+=1
        if any(abs(a-t)>e for a,z in ov): continue
        M=max(len(c) for _,c in L); C=[]
        full=[c for x,c in L if x==d]
        if any(max(c[j]/f[j],f[j]/c[j])>1.15 for f in full[:1] for c in full for j in range(len(f))): continue
        n=len(full[0]); cur=1.0
        for j in range(n):
            w=sum(c[j] for c in full)/len(full); w=min(cur*1.09,max(cur/1.09,w)); cur=w; C.append((t+d*Q(j,n),p,max(1,min(127,round(100*w)))))
        out+=C; nx=bisect.bisect_right(N,(t+e,10**9)); x=N[nx][0] if nx<len(N) else t+d+4
        if (p,x) not in G: out.append((x,p,100))
        else: out.append((x,p,100))
    o=[];last={}
    for t,p,v in sorted(set(out)):
        if last.get(p,100)!=v: o.append((t,p,v)); last[p]=v
    return o
def play(R,kind,order,tempo,title,progs):
    bars={b.no:b for b in R.B}; snapdyn(R)
    def qpm(t): 
        v=tempo[0][1]
        for a,b in tempo:
            if a<=t: v=b
        return v
    # 強弱の線
    ks={n.uid for n in R.ev}; cur={}
    for u in ks:
        D={}
        for t,k in sorted(R.dyn.get(u,[])):
            if k in LV: D[t]=LV[k]
            elif k in('ffz','fffz'): D[t]=LV[k[:-1]]
            elif k in('fp','ffp','ffpp','sfp'): D[t]=LV['pp' if k.endswith('pp') else 'p' if k!='sfzp' else 'p']; R.sfx=getattr(R,'sfx',set())|{(u,t)}
        d=sorted(D.items()); base=lambda t,d=d:([v for a,v in d if a<=t] or [d[0][1] if d else 70])[-1]
        H=[]
        for q,a,b,s in sorted((h for h in R.hair if h[0]==u),key=lambda h:h[1]):
            nx=[(x,v) for x,v in d if x>a+Q(1,4) and x<=b+Q(3,2)]; st=base(a)
            if nx and (nx[0][1]-st)*s>0: H.append((a,nx[0][0],st,nx[0][1]))
            else: H.append((a,min([b]+[x for x,v in nx]),st,max(34,min(116,st+14*s))))
        cur[u]=(base,H)
    def lev(u,t,hold=None):
        base,H=cur[u]; v=base(t)
        for a,b,s,e in H:
            if a<=t<=b: return s+(e-s)*float((t-a)/(b-a)) if b>a else e
            if b<t and (t<=b+2 or hold is not None and hold<=b+2) and base(t)==base(b): v=e
        return v
    sfs={(u,t) for u,L in R.dyn.items() for t,k in L if 's' in k or 'z' in k or k in('fp','ffpp')}
    def sf(n): return any((n.uid,t) in sfs for t in ()) or any(u==n.uid and abs(t-n.t)<Q(1,3) for u,t in sfsby.get(n.bar.no,()))
    sfsby=defaultdict(list)
    for u,t in sfs:
        for b in R.B:
            if b.t-Q(1,3)<=t<b.t+b.len+Q(1,3): sfsby[b.no].append((u,t))
    tied={id(n.tie) for n in R.ev if n.tie is not None}
    out=[]  # (bar,相対時刻,長さ,part,鍵,強さ)
    pairs=defaultdict(list)
    for n in R.ev:
        if n.alt: pairs[n.uid,n.bar.no,n.t].append(n)
    def emit(n,t,d,m,v): out.append((n.bar.no,t-n.bar.t,d,n.part,m,max(12,min(124,round(v)))))
    cc=[]
    for n in R.ev:
        if id(n) in tied and not n.trl and not n.tr: continue
        d=n.d;m=n
        while m.tie is not None and not m.trl and not m.tr and not m.tie.trl and not m.tie.tr: m=m.tie; d+=m.d
        v=lev(n.uid,n.t); ms=lambda u:float(u)*60000/qpm(n.t)
        if n.art&{'acc','marc'}: v+=12
        if sf(n): v+=16
        if n.t==n.bar.t: v+=2
        part=n.part; mk=n.m; drum=part in('Dr','Tri','Cym','BD')
        keys=[mk]
        if part=='Dr': keys=[38] if n.m>3 else [36,49]
        if part=='Tri': keys=[81]
        if part=='Cym': keys=[49]
        if part=='BD': keys=[36]
        # 装飾音
        gr=sorted({x:tuple(k) for x,k in n.gr}.items())
        if gr and n.h is max(n.e.h,key=lambda h:h.y):
            tr=n.m-n.h.w; g=Q(max(1,round(75/ms(Q(1,32)))),32); 
            if len(gr)>1: g=Q(max(1,round(55/ms(Q(1,32)))),32)
            if getattr(n,'after',None): n.d-=0
            for j,(x,k) in enumerate(gr):
                for w in k: emit(n,n.t-g*(len(gr)-j),g*Q(9,10),w,v-10)
        aft=sorted(set(getattr(n,'after',[])))
        if aft and n.h is max(n.e.h,key=lambda h:h.y): # トリルの終わりに付く小さい音
            g=min(d/(len(aft)+2),Q(max(1,round(75/ms(Q(1,32)))),32))
            for j,(x,k) in enumerate(aft):
                for w in k: emit(n,n.t+d-g*(len(aft)-j),g*Q(9,10),w,v-8)
            d-=g*len(aft); n.d=d
        if n.trl or n.tr:
            if n.trl and n.trl[0]=='turn': # ターン: 上・元・下・元。長い音では後ろ半分で回す
                l,o=n.h.let; ac,low=n.trl[1],n.trl[2]; l2=(l+1)%7;o2=o+(l==6);l0=(l-1)%7;o0=o-(l==0); K=lambda a,b,use:12*(b+1)+STP[a]+(AC[ac] if ac and use else n.h.kk.get(a,0)); u_=n.m+K(l2,o2,not low)-n.h.nom; d_=n.m+K(l0,o0,low)-n.h.nom
                if not low and n.m-d_==2 and u_-n.m>=1 and not n.h.kk.get(l0,0) and False: d_+=1
                u=Q(1,8)
                while ms(u)<70: u*=2
                while ms(u)>130: u/=2
                if n.d>=6*u: emit(n,n.t,n.d-4*u,n.m,v); t0=n.t+n.d-4*u
                else: u=min(u,n.d/4); t0=n.t
                for j,k in enumerate((u_,n.m,d_,n.m)): emit(n,t0+j*u,u if j<3 else max(u,n.t+n.d-t0-3*u),k,v-3)
                continue
            if n.trl and part not in('Tim','Tri') and (n.trl[0]=='mor' or n.d<=1):
                u=Q(1,8) if ms(Q(1,8))>45 else Q(1,4); up=upper(n)
                if n.d<=2*u: emit(n,n.t,n.d/2,up,v); emit(n,n.t+n.d/2,n.d/2,n.m,v-4); continue # 3音入らないほど短い所は、上・元の2音
                emit(n,n.t,u,n.m,v); emit(n,n.t+u,u,up,v-6); emit(n,n.t+2*u,n.d-2*u,n.m,v); continue
            if n.tr:
                u=getattr(n,'tru',None) or Q(1,2**(n.tr+max(len(n.e.beam),n.e.fl))); lim=40 if drum else 58
                while ms(u)<lim: u*=2
            else:
                u=Q(1,16)
                while ms(u)<(52 if part in('Tim','Tri') else 70): u*=2
            N=max(1,int(n.d/u)); 
            for j in range(N):
                t=n.t+u*j; w=lev(n.uid,t)+(v-lev(n.uid,n.t) if j==0 else -(6 if n.tr else 10)); 
                kk=keys if not n.trl or part in('Tim','Tri') else [n.m if j%2==0 or j==N-1 and N%2 else upper(n)]
                for k in kk: emit(n,t,u*Q(9,10) if j<N-1 else n.d-u*j-u*Q(1,10),k,w)
            continue
        if n.alt:
            a=[q for q in pairs if q[0]==n.uid and q[1]==n.bar.no]; rel=n.t-n.bar.t; first=rel%2==0; t0=n.t if first else n.t-1; u=Q(1,2**n.alt)
            for j in range(int(2/u)):
                if (j%2==0)==first: emit(n,t0+u*j,u*Q(95,100),n.m,v-3)
            continue
        if drum: g=d*Q(9,10)
        elif 'wed' in n.art: g=min(d*Q(2,5),Q(1,2))
        elif 'st' in n.art: g=d*Q(1,2)
        elif m.leg or 'ten' in n.art: g=d*Q(99,100)
        else: g=d*(Q(9,10) if d<1 else Q(93,100))
        for k in keys: emit(n,n.t,g,k,(v*.8 if k==49 and part=='Dr' else v)-(8 if drum else 0))
        if not drum and d>=1:
            K=max(8,int(d*8)); a=lev(n.uid,n.t,n.t); c=[lev(n.uid,n.t+d*Q(j,K),n.t)/a for j in range(K)]
            if max(abs(x-1) for x in c)*a>3: cc.append((n.bar.no,n.t-n.bar.t,d,part,tuple(c)))
    byb=defaultdict(list)
    for o in out: byb[o[0]].append(o)
    cb=defaultdict(set)
    for o in cc: cb[o[0]].add(o)
    ons=defaultdict(list)
    for n in R.ev: ons[n.part].append(n.t)
    t=Q(0); notes=[]; ctl=[]; tm=[]; pg=[]; meter=[]; tp=sorted(tempo); last=None; lp={}
    for i,no in enumerate(order):
        b=bars[no]
        for a,q in tp:
            if b.t<=a<b.t+b.len: tm.append((t+a-b.t,q))
        if i and order[i-1]!=no-1: tm.append((t,qpm(b.t)))
        if b.len!=last: meter.append((t,b.len)); last=b.len
        for _,r,d,p,k,v in byb[no]: notes.append((t+r,d,p,k,v))
        for a,u,w in R.prog:
            if b.t<=a<b.t+b.len and u[1]==0:
                x=min((o for o in ons[u[0]] if o>=a-Q(3,4)),default=a,key=lambda o:abs(o-a)); pg.append((t+x-b.t,u[0],w))
        for a,p,w in progs:
            if a==no: pg.append((t,p,w))
        for _,r,d,p,c in cb[no]: ctl.append((t+r,d,p,c))
        t+=b.len
    # 同じパートの同じ高さの重なりを整理
    g=defaultdict(dict)
    for a,d,p,k,v in notes:
        a=max(a,Q(0)); o=g[p,k].get(a); g[p,k][a]=(max(d,o[0]),max(v,o[1])) if o else (d,v)
    N=[]
    for (p,k),h in g.items():
        L=sorted(h.items())
        for (a,(d,v)),nx in zip(L,L[1:]+[(None,0)]):
            if nx[0] is not None: d=min(d,(nx[0]-a)*Q(97,100))
            N.append((a,d,p,k,v))
    N.sort(key=lambda n:(n[0],n[2],n[3]))
    return dict(title=title,notes=N,ctl=expression(ctl,N),tempo=sorted(set(tm)),prog=sorted(set(pg)),meter=meter,length=t)
def pack(D,fn,compound=False):
    q=lambda x:round(float(x)*1920)
    J=dict(title=D['title'],ppq=1920,notes=[[q(a),max(1,q(d)),p,k,v] for a,d,p,k,v in D['notes']],ctl=[[q(a),p,v] for a,p,v in D['ctl']],tempo=[[q(a),b] for a,b in D['tempo']],prog=[[q(a),p,w] for a,p,w in D['prog']],meter=[[q(a),int(l*2)] for a,l in D['meter']],length=q(D['length']))
    if compound: J['compound']=1 # 6/8 など。8分音符で数える
    s=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); open(fn,'wb').write(zlib.compress(s,9)); return J
def tellmap(R):
    b={x.no:x.t for x in R.B}; tp=[(b[1],54),(b[48],216),(b[176],38),(b[226],152)]
    return tp+[(b[399]+i*2,152+min(24,i*1.5)) for i in range(0,17)]
if __name__=='__main__':
    w=sys.argv[1]
    if w=='rad':
        R=perform(P+'dl_score_radetzky_typeset/radetzky.pdf','rad'); r=lambda a,b:list(range(a,b+1))
        D=play(R,'rad',r(1,64)+r(57,62)+r(65,82)+r(67,81)+[83]+r(1,52),[(Q(0),216)],'ヨハン・シュトラウス1世 ラデツキー行進曲 作品228',[])
    else:
        R=perform(P+'dl_score_tell_typeset/tell.pdf','tell'); r=lambda a,b:list(range(a,b+1))
        D=play(R,'tell',r(1,422)+r(399,453),tellmap(R),'ロッシーニ 歌劇「ウィリアム・テル」序曲',[])
    J=pack(D,f'{w}.score'); N=J['notes']; print(w,len(N),'音 拍',J['length']/1920,'cc',len(J['ctl']),D['tempo'][:6],[(float(a),p,q) for a,p,q in D['prog']][:20]); print(Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N)); print(len(open(f'{w}.score','rb').read()))
