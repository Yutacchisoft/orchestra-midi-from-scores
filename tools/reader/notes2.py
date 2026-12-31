import sys
from omr import *
RV['R64']=Q(1,16)
from collections import defaultdict,Counter
HW=1.18
CL={'G':(2,4),'F':(6,3),'C':(None,0),'G8a':(2,4),'G8b':(2,4),'F8a':(6,3),'F8b':(6,3)}   # 基準の段と音名(ト=4 ヘ=3 ハ=0)
DROP=Counter()
def build(systems,kind):
    full={'rad':13,'tell':9.5}.get(kind)
    meter=Q(4) if kind!='tell' else Q(3); barno=0; allbars=[]; rep=[]
    for si,S in enumerate(systems):
        sp=S.sp; st=S.S; bl=S.bl; full=full if kind!='ms' else 4*sp; hd={'rad':13.34,'tell':9.96}.get(kind,4*sp)
        def near(y): return min(range(len(st)),key=lambda i:max(st[i].b-y,y-st[i].t,0) if True else 0)
        led=[(min(l[0],l[2]),max(l[0],l[2]),l[1]) for l in S.LN if abs(l[1]-l[3])<.05 and .9*sp<abs(l[2]-l[0])<8*sp]
        top=st[0].t+16*sp; bot=st[-1].b-16*sp
        up=[t for t in systems if t.page==S.page and t is not S]
        for t in up:
            if t.S[0].b>st[0].t: top=min(top,(t.S[-1].b+st[0].t)/2)
            else: bot=max(bot,(t.S[0].t+st[-1].b)/2)
        gl=[g for g in S.gl if bot<g.y<top]
        heads=[g for g in gl if g.k in('H1','H2','H4')]
        nst=len(st)
        def hasled(i,h):
            s=st[i]; 
            if s.n==1: return abs(h.y-s.b)<1.2*sp
            n=0
            if h.y>s.t+.8*sp:
                k=1
                while s.t+k*sp<=h.y+.3*sp:
                    if not any(abs(l[2]-(s.t+k*sp))<.25*sp and l[0]<h.x+.8*sp and l[1]>h.x+.3*sp for l in led): return False
                    k+=1
            elif h.y<s.b-.8*sp:
                k=1
                while s.b-k*sp>=h.y-.3*sp:
                    if not any(abs(l[2]-(s.b-k*sp))<.25*sp and l[0]<h.x+.8*sp and l[1]>h.x+.3*sp for l in led): return False
                    k+=1
            return True
        for h in heads:
            h.small=h.s<full*.85
            c=sorted(range(nst),key=lambda i:max(st[i].b-h.y,h.y-st[i].t,0))[:2]
            ok=[i for i in c if hasled(i,h)]
            h.st=ok[0] if ok else c[0]
            if not ok and not h.small: rep.append((S.page,barno,'加線なし',round(h.x),round(h.y)))
            s=st[h.st]; p=(h.y-s.b)/(sp/2); h.pos=round(p); h.acc=None; h.dots=0
            if s.n==5 and abs(p-h.pos)>.3: rep.append((S.page,barno,'段の間',round(h.x),round(h.y),round(p,2)))
        isbar=lambda v:any(abs(v[0]-x)<.6 for x in bl) and any(v[1]<=s.b+.4 and v[2]>=s.t-.4 for s in st if s.n==5)
        stems=[Obj(x=v[0],y0=v[1],y1=v[2],h=[]) for v in S.V if bot<v[1]<top and not isbar(v) and v[0]>S.x0+2]
        for h in heads:
            w=HW*sp*(h.s/hd)
            if h.k=='H1': continue
            L=[t for t in stems if min(abs(t.x-h.x),abs(t.x-h.x-w))<.33*sp and t.y0-.45*sp<=h.y<=t.y1+.45*sp]
            for t in L: t.h.append(h)
            h.stems=L
            if not L: rep.append((S.page,barno,'棒なし',round(h.x),round(h.y),h.k,h.small))
        ch=[]
        if kind=='ms':
            for t in stems: # 大きい符頭と小さい符頭が同じ棒に付いたら、別の棒も持つ小さいほうを外す
                if len({h.small for h in t.h})>1:
                    big=[h for h in t.h if not h.small]; sm=[h for h in t.h if h.small]
                    g=lambda h:min(abs(t.x-h.x),abs(t.x-h.x-HW*sp*(h.s/hd)))
                    if all(len(h.stems)>1 for h in sm+big): t.h=big if min(map(g,big))<=min(map(g,sm))+.02*sp else sm
                    elif all(len(h.stems)>1 for h in sm): t.h=big
                    elif all(len(h.stems)>1 for h in big): t.h=sm
        if kind=='ms': # 詰まった音符で、隣の音符の棒にも触れてしまった玉を外す（棒の正しい側に付く棒が別にあるとき）
            def good(t,h):
                w=HW*sp*(h.s/hd); up=(t.y1-max(q.y for q in t.h))>(min(q.y for q in t.h)-t.y0); return abs(t.x-h.x-w)<.33*sp if up else abs(t.x-h.x)<.33*sp
            drop=[(t,h) for t in stems for h in t.h if len(t.h)>1 and not good(t,h) and any(good(u,h) for u in h.stems if u is not t) and any(good(t,q) for q in t.h)]
            for t,h in drop: t.h=[q for q in t.h if q is not h]; h.stems=[u for u in h.stems if u is not t]
            DROP[S.page,barno]+=len(drop)
        for t in stems:
            if not t.h: continue
            t.h=sorted(t.h,key=lambda h:h.y); lo,hi=t.h[0].y,t.h[-1].y
            t.up=(t.y1-hi)>(lo-t.y0); w=HW*sp*(t.h[0].s/hd)
            ch.append(Obj(x=t.x-w if t.up else t.x,sx=t.x,h=t.h,up=t.up,y0=t.y0,y1=t.y1,small=t.h[0].small,k=t.h[0].k,st=t.h[0].st,kind='n',beam=[]))
            if len({h.st for h in t.h})>1:
                c=Counter(h.st for h in t.h).most_common(1)[0][0]
                for h in t.h: h.st=c; h.pos=round((h.y-st[c].b)/(sp/2))
        wh=sorted([h for h in heads if h.k=='H1'],key=lambda h:(h.st,h.x)); 
        for h in wh:
            for c in ch:
                if c.k=='H1' and c.st==h.st and abs(c.x-h.x)<1.6*sp: c.h.append(h); c.y0=min(c.y0,h.y); c.y1=max(c.y1,h.y); break
            else: ch.append(Obj(x=h.x,sx=h.x+HW*sp/2,h=[h],up=None,y0=h.y,y1=h.y,small=h.small,k='H1',st=h.st,kind='n',beam=[]))
        for q in S.FL:
            X=[a for a,b in q];Y=[b for a,b in q]
            if max(X)-min(X)<.3*sp or max(X)-min(X)>150*sp or not bot<min(Y)<top: continue
            for c in ch:
                if c.k=='H1' or not min(X)-.2*sp<=c.sx<=max(X)+.2*sp: continue
                xx=min(max(c.sx,min(X)+.01),max(X)-.01); ys=[]
                for (a,b),(d,e) in zip(q,q[1:]+q[:1]):
                    if a!=d and min(a,d)<=xx<=max(a,d): ys.append(b+(e-b)*(xx-a)/(d-a))
                if not ys: continue
                m=(min(ys)+max(ys))/2
                if max(ys)-min(ys)<.9*sp and c.y0-.4*sp<=m<=c.y1+.4*sp and all(abs(m-o[0])>.4*sp for o in c.beam): c.beam.append((m,id(q),min(X),max(X)))
        for c in ch: c.fl=0; c.tr=0; c.art=set(); c.dots=0; c.tril=False
        full_ch=[c for c in ch]
        for g in gl:
            if g.k in('fl1','fl2','fl3','fl4'):
                c=min((c for c in ch if c.k=='H4'),key=lambda c:min(abs(c.sx-g.x),9)*3+min(abs(c.y0-g.y),abs(c.y1-g.y)))
                c.fl=int(g.k[2]); 
                if abs(c.sx-g.x)>.6*sp: rep.append((S.page,barno,'はた',round(g.x),round(g.y)))
            elif g.k=='dot':
                L=[h for h in heads if abs(h.y-g.y)<.65*sp and .8*sp<g.x-h.x<3.6*sp]
                R=[r for r in gl if r.k[0]=='R' and .4*sp<g.x-r.x<(2.6 if kind!='ms' else 3.8)*sp and abs(g.y-r.y)<1.3*sp]
                if L:
                    h=max(L,key=lambda h:(h.x,-abs(h.y-g.y)))
                    if kind=='ms' and any(abs(x-g.x)<.5*sp for x in getattr(h,'dl',[])):
                        f=[q for q in L if q.k==h.k and abs(q.x-h.x)<1.6*sp and not any(abs(x-g.x)<.5*sp for x in getattr(q,'dl',[]))]
                        if f: h=min(f,key=lambda q:abs(q.y-g.y))
                    g.own=h; h.dl=getattr(h,'dl',[])+[g.x]
                elif R: r=max(R,key=lambda r:r.x); r.dl=getattr(r,'dl',[])+[g.x]
                else: rep.append((S.page,barno,'点',round(g.x),round(g.y)))
            elif g.k[:4]=='trem':
                n=int(g.k[4]); L=[c for c in ch if abs(c.sx-g.x)<(1.9 if c.k=='H1' else 1.3)*sp and c.y0-(5 if c.k=='H1' else 2.8)*sp<g.y<c.y1+(5 if c.k=='H1' else 2.8)*sp]
                if L: c=min(L,key=lambda c:abs(c.sx-g.x)+.2*abs(g.y-(c.y0+c.y1)/2)); c.tr+=n
                else: rep.append((S.page,barno,'トレモロ',round(g.x),round(g.y)))
            elif g.k in('st','wed','acc','ten','marc'):
                L=[c for c in ch if not c.small and abs(c.x-g.x)<1.4*sp and (c.y0-2.6*sp<g.y<c.y1+2.6*sp)]
                if L: min(L,key=lambda c:min(abs(h.y-g.y) for h in c.h)).art.add(g.k)
        for c in ch:
            if c.small: continue
            c.dots=max(len(set(round(x,1) for x in getattr(h,'dl',[]))) for h in c.h)
            c.alt=len(c.beam) if c.k=='H2' else 0; b={'H1':Q(4),'H2':Q(2),'H4':Q(1)}[c.k]/2**(max(len(c.beam),c.fl) if c.k=='H4' else (1 if c.alt else 0)); c.b=b; c.d=b*(2-Q(1,2**c.dots))
        # 調号と音部記号
        S.clef=[];S.key=[]
        for i,s in enumerate(st):
            cg=sorted([g for g in gl if g.k in CL and s.b-2*sp<g.y<s.t+2*sp],key=lambda g:g.x)
            cl=[]
            for g in cg:
                p=round((g.y-s.b)/(sp/2)); ref=CL[g.k][1]; cl.append((g.x,g.k,p))
            S.clef.append(cl)
            ks=[]
            if cl and cl[0][0]<S.x0+4*sp:
                ac=sorted([g for g in gl if g.k in('#','b') and s.b-1.5*sp<g.y<s.t+1.5*sp and g.x>cl[0][0]+1.5*sp],key=lambda g:g.x)
                last=cl[0][0]+3.4*sp
                for g in ac:
                    if g.x-last>1.35*sp: break
                    let=letter(cl[0],round((g.y-s.b)/(sp/2)))[0]
                    n=len(ks); 
                    if ks and ks[0][1]!=g.k: break
                    if n>6 or let!=([3,0,4,1,5,2,6] if g.k=='#' else [6,2,5,1,4,0,3])[n]: break
                    ks.append((let,g.k)); g.used=1; last=g.x
            S.key.append(ks)
        S.kch=[[] for _ in st]
        if not __import__('os').environ.get('OLDTR'):
         for g in gl: # トリルやターンのすぐ上下・左の臨時記号は、玉のものでも調の変わり目のものでもない
            if g.k in('#','b','n') and any(q.k in('tr','mor','turn') and -2.2*sp<g.x-q.x<2.6*sp and abs(g.y-q.y)<3.2*sp for q in gl) and not any(abs(h.y-g.y)<.3*sp and .5*sp<h.x-g.x<2.3*sp for h in heads): g.used=2
        if kind=='ms':
            for i,s in enumerate(st):
                if s.n!=5 or not S.clef[i]: continue
                for bx in S.bars+[None]:
                    if bx is None: continue
                    c=sorted([g for g in gl if g.k in('#','b','n') and not hasattr(g,'used') and s.b-1.5*sp<g.y<s.t+1.5*sp and bx+.1*sp<g.x<bx+14*sp],key=lambda g:g.x)
                    grp=[];last=bx+.8*sp
                    for g in c:
                        if g.x-last>1.6*sp: break
                        if any(abs(h.y-g.y)<.3*sp and .5*sp<h.x-g.x<2.3*sp for h in heads): break
                        grp.append(g); last=g.x
                    if not grp: continue
                    cl=[q for q in S.clef[i] if q[0]<grp[0].x][-1]; L=[(letter(cl,round((g.y-s.b)/(sp/2)))[0],g.k) for g in grp]
                    nk=[q for q in L if q[1]!='n']; ty=nk[0][1] if nk else None; od=[3,0,4,1,5,2,6] if ty=='#' else [6,2,5,1,4,0,3]
                    if nk and [q[0] for q in nk]!=od[:len(nk)]:
                        if len(grp)>1: rep.append((S.page,barno,'調の変化',i,round(bx),L))
                        continue
                    for g in grp: g.used=1
                    S.kch[i].append((bx,nk))
                    if bx>=S.bars[-1]-1: S.kch[i].pop()
        for g in gl:
            if g.k in('#','b','n','x','bb') and not hasattr(g,'used'):
                L=[h for h in heads if abs(h.y-g.y)<.3*sp and .5*sp<h.x-g.x<5.5*sp]
                if not L and kind=='ms': L=[h for h in heads if abs(h.y-g.y)<.48*sp and .5*sp<h.x-g.x<2.3*sp]
                if L: h=min(L,key=lambda h:h.x); h.acc=g.k
                elif g.x<S.bars[-1]: rep.append((S.page,barno,'臨時記号',g.k,round(g.x),round(g.y)))
        # 拍子
        T=sorted([g for g in gl if g.k in('2','3','4','8','c','6','9','12','cut')],key=lambda g:(round(g.x),-g.y)); mt={}
        for g in T:
            if g.x>S.bars[-1]: continue
            j=sum(1 for x in S.bars if x<g.x-.5*sp)
            if g.k in('c','cut'): mt[j]=Q(4)
            else:
                o=[h for h in T if h is not g and abs(h.x-g.x)<1 and 0<g.y-h.y<2.6*sp]
                if o: mt[j]=Q(int(g.k)*4,int(o[0].k))
                if g.k=='2' and any(h.k=='1' and 0<g.x-h.x<4 and abs(h.y-g.y)<.5*sp for h in gl): # 12/8 の 12 は、2つの数字がくっついている
                    o=[h for h in T if h.k=='8' and abs(h.x-g.x)<4 and 0<g.y-h.y<2.6*sp]
                    if o: mt[j]=Q(6)
        L=S.x0
        for j,x in enumerate(S.bars):
            meter=mt.get(j,meter); barno+=1
            B=Obj(no=barno,page=S.page,sys=si,x0=L,x1=x,len=meter,ev=[[] for _ in st],rep=[None]*nst,S=S)
            for c in ch:
                if L<c.x+.3*sp<=x: B.ev[c.st].append(c)
            for g in gl:
                if g.k in RV and L<g.x+.3*sp<=x:
                    i=min(range(nst),key=lambda i:abs((st[i].t+st[i].b)/2-g.y)); 
                    n=len(set(round(a,1) for a in getattr(g,'dl',[]))); B.ev[i].append(Obj(kind='r',x=g.x,k=g.k,b=RV[g.k],d=RV[g.k]*(2-Q(1,2**n)),y=g.y,small=g.s<full*.85,up=None,ry=(g.y-(st[i].t+st[i].b)/2)/sp,beam=[]))
                if g.k in('%','%%') and L<g.x+(1.2*sp)<=x+3*sp:
                    i=near(g.y); B.rep[i]=g.k
            B.nums=[g for g in gl if g.k in('t2','t3','t4','t5','t6','t7','t9','t10','t11','t12') and L<g.x<=x]
            for e in B.ev: e.sort(key=lambda c:c.x)
            allbars.append(B); L=x
    return allbars,rep
def letter(cl,pos):
    x,k,p=cl; ref={'G':4+7*4,'F':3+7*3,'C':0+7*4}[k[0]]+{'a':7,'b':-7}.get(k[2:],0); d=ref+pos-p; return d%7,d//7
# ---- 時間の割り付け ----
TUP=((3,2,'t3'),(6,4,'t6'),(7,4,'t7'),(7,8,'t7'),(5,4,'t5'),(2,3,'t2'),(4,3,'t4'),(9,8,'t9'),(10,8,'t10'),(11,8,'t11'),(12,8,'t12'))
def dp(ev,T,anch,sp,nums,maxt=6):
    """1声部。3連符などを含めて拍数ぴったりになる割り付けを返す"""
    n=len(ev); best={}
    ax=lambda e,t:0 if not anch else (lambda a:min(3,abs(a-e.x)/sp) if a is not None else .3)(anch.get(t))
    import heapq
    INF=1e9; memo={}
    def go(i,t):
        if t>T: return INF,None
        if i==n: return (0,()) if t==T else (INF,None)
        if (i,t) in memo: return memo[i,t]
        memo[i,t]=(INF,None); e=ev[i]
        c,r=go(i+1,t+e.d); num0=any(e.x-1*sp<g.x<e.x+1.5*sp for g in nums) and False
        res=(c+ax(e,t),((i,t,e.d),)+r) if r is not None else (INF,None)
        for j in range(i+2,min(n,i+12)+1):
            tot=sum((q.d for q in ev[i:j]),Q(0)); f=None
            lo,hi=ev[i].x,ev[j-1].x+1.2*sp
            for num,den,g in TUP:
                m=[q for q in nums if q.k==g and lo<q.x<hi and abs(q.x-(lo+hi)/2)<1.6*sp]
                if g!='t3' and not m: continue
                nt=tot*Q(den,num); 
                z=tot/num
                if z.numerator!=1 and z not in(1,2): continue
                if z.denominator not in(1,2,4,8,16): continue
                if nt.denominator>8 or (t/ nt).denominator not in(1,2): continue
                a=t; o=[]; cost=0.6 if not m else -1.5
                for k in range(i,j): o.append((k,a,ev[k].d*Q(den,num))); cost+=ax(ev[k],a); a+=ev[k].d*Q(den,num)
                c,r=go(j,a)
                if r is not None and c+cost<res[0]: res=(c+cost,tuple(o)+r)
        memo[i,t]=res; return res
    return go(0,Q(0))
def solve(B):
    sp=B.S.sp; n=len(B.ev); B.out=[None]*n; anch={}; B.bad=[]
    A=defaultdict(list)
    def nums(i):
        s=B.S.S[i]; return [g for g in B.nums if s.b-7*sp<g.y<s.t+7*sp]
    def anchors():
        return {t:sorted(v)[len(v)//2] for t,v in A.items()}
    todo=[]
    for i,ev in enumerate(B.ev):
        E=[e for e in ev if not e.small]
        if B.rep[i]: B.out[i]='rep'; continue
        if not E: B.out[i]=[] if B.rep[i] is None else 'rep'; B.empty=getattr(B,'empty',[])+[i]; continue
        if len(E)==1 and E[0].kind=='r' and E[0].k=='R1': B.out[i]=[]; continue
        if all(e.kind=='r' and e.k=='R1' for e in E): B.out[i]=[]; continue
        N=[e for e in E if not(e.kind=='r' and e.k=='R1')]
        if N and len(N)<len(E): # もう一方の声部が丸ごと休み
            if all(b.x-a.x>.9*sp for a,b in zip(N,N[1:])) and sum(e.d for e in N)==B.len: E=N
            else:
                for e in E:
                    if e.kind=='r' and e.k=='R1': e.d=B.len
        todo.append((i,E))
    single=lambda E:all(b.x-a.x>.9*sp for a,b in zip(E,E[1:]))
    left=[]
    for i,E in todo:
        if single(E) and sum(e.d for e in E)==B.len and not nums(i):
            t=Q(0); o=[]
            for e in E: o.append((e,t,e.d)); A[t].append(e.x); t+=e.d
            B.out[i]=o
        else: left.append((i,E))
    for rnd in(0,1):
        l2=[]
        for i,E in left:
            if single(E):
                c,r=dp(E,B.len,anchors(),sp,nums(i))
                if r is not None:
                    o=[(E[k],t,d) for k,t,d in r]; B.out[i]=o; B.tup=getattr(B,'tup',[])+[(i,round(c,1))]
                    for e,t,d in o: A[t].append(e.x)
                    continue
            l2.append((i,E))
        left=l2
    an=sorted(anchors().items())
    for i,E in left:
        # 2声部: 声部ごとに分け、共有の休符・位置は他の段の音の位置で決める
        ups=[e for e in E if e.kind=='n' and e.up is True]; dn=[e for e in E if e.kind=='n' and e.up is False]; wh=[e for e in E if e.kind=='n' and e.up is None]
        rs=[e for e in E if e.kind=='r']
        def tryv(V):
            V=sorted(V,key=lambda e:e.x); 
            if not V: return []
            if not single(V): return None
            c,r=dp(V,B.len,anchors(),sp,nums(i))
            return None if r is None or c>1.2*len(V)+1 else [(V[k],t,d) for k,t,d in r]
        import itertools
        best=None
        fl=rs+wh
        if len(fl)<=8:
            for ass in itertools.product((1,2,3),repeat=len(fl)):
                U=ups+[f for f,a in zip(fl,ass) if a&1]; D=dn+[f for f,a in zip(fl,ass) if a&2]
                pen=sum((1 if a==3 else 0)+(.5 if f.kind=='r' and ((a==1 and f.ry<-.6) or (a==2 and f.ry>.6)) else 0) for f,a in zip(fl,ass))
                if best and pen>=best[0]: continue
                u=tryv(U); 
                if u is None or not U: continue
                d=tryv(D)
                if d is None or not D: continue
                best=(pen,u,d)
        if best: B.out[i]=best[1]+[z for z in best[2] if not any(z[0] is y[0] for y in best[1])]; B.two=getattr(B,'two',[])+[i]
        else:
            # 3声部以上: 同じ向きの棒が重なるところを上下に分ける
            V=[]
            for g in(ups,dn):
                c=[]
                for e in sorted(g,key=lambda e:e.x):
                    if c and e.x-c[-1][0].x<.9*sp: c[-1].append(e)
                    else: c.append([e])
                m=max(map(len,c),default=0)
                for k in range(m): V.append([sorted(q,key=lambda e:-max(h.y for h in e.h))[min(k,len(q)-1)] for q in c if k<len(q) or m==1])
            rr=[]
            for e in sorted(rs+wh,key=lambda e:e.x):
                if not rr or e.x-rr[-1].x>.9*sp: rr.append(e)
            O=[]
            for v in V:
                u=None
                for ks in range(2**min(len(rr),6)):
                    u=tryv(v+[q for j,q in enumerate(rr) if ks>>j&1])
                    if u: break
                O.append(u)
            if len(V)>2 and all(O):
                o=[]
                for u in O: o+=[z for z in u if not any(z[0] is y[0] for y in o)]
                B.out[i]=o; B.two=getattr(B,'two',[])+[i]
            else: B.bad.append(i)
    # 休符を省いた2声部: 同じ横位置で一番短い音をつなぐと小節がちょうど埋まるなら、ほかの音は横位置で時刻が決まる
    for i in list(B.bad):
        c=[]
        for e in sorted(dict(left)[i],key=lambda e:e.x):
            if c and e.x-c[-1][0].x<.9*sp: c[-1].append(e)
            else: c.append([e])
        if sum(min(e.d for e in q) for q in c)==B.len and any(len(q)>1 for q in c):
            t=Q(0); o=[]
            for q in c:
                o+=[(e,t,e.d) for e in q]; t+=min(e.d for e in q)
            if all(t+d<=B.len for e,t,d in o): B.out[i]=o; B.bad.remove(i); B.two=getattr(B,'two',[])+[i]
    # 残りは他の段の位置から
    B.fix=[]
    for i in list(B.bad):
        E=dict(left)[i]; o=[]; ok=True
        for e in E:
            c=sorted((abs(x-e.x),t) for t,x in an)
            if c and c[0][0]<.8*sp and (len(c)<2 or c[1][0]>1.0*sp): o.append((e,c[0][1],e.d))
            else:
                ok=False
                if __import__('os').environ.get('BADOK'): o.append((e,min(c[0][1],B.len-Q(1,8)) if c else Q(0),min(e.d,Q(1,8))))
        if ok and all(t+d<=B.len for e,t,d in o): B.out[i]=o; B.bad.remove(i); B.fix.append(i)
        else: B.out[i]=o
if __name__=='__main__':
    P=__import__('os').environ.get('SCORE_DIR','.')+'/'
    for k,f in(('rad','dl_score_radetzky_typeset/radetzky.pdf'),('tell','dl_score_tell_typeset/tell.pdf')):
        S=read(P+f,k,None,None); B,rep=build(S,k)
        for b in B: solve(b)
        tot=sum(1 for b in B for o in b.out if o not in([],'rep'))
        print(k,'小節',len(B),'音のある段',tot,'未解決',sum(len(b.bad) for b in B),'位置で決定',sum(len(b.fix) for b in B),'2声部',sum(len(getattr(b,'two',[])) for b in B),'連符',sum(len(getattr(b,'tup',[])) for b in B))
        print('記号の警告',Counter(r[2] for r in rep)); print(rep[:25])
        print([(b.no,b.page,b.bad) for b in B if b.bad][:60]); print('位置',[(b.no,b.page,b.fix) for b in B if b.fix][:40]); print('空',[(b.no,b.empty) for b in B if hasattr(b,'empty')][:30])
