# 両手にまたがるピアノの音形: 2段を合わせて拍を決める。どの段がピアノかは名前（ほかは名前つき）で分かる
from tch import *
import itertools
def pno(S):
    L=S.lab
    k=[i for i,l in enumerate(L) if l=='' or 'Pno' in l or 'Piano' in l]
    return k
def joint(b,M,log):
    k=pno(M[b.sys]); k=[i for i in k if i<len(b.ev)]
    if len(k)!=2 or not any(i in b.bad for i in k): return
    sp=b.S.sp; E=[(e,i) for i in k for e in b.ev[i] if not e.small and not(e.kind=='r' and e.k=='R1')]
    E.sort(key=lambda z:z[0].x); own={id(e):i for e,i in E}; ev=[e for e,i in E]
    y0=min(b.S.S[i].b for i in k); y1=max(b.S.S[i].t for i in k); nums=[g for g in b.nums if y0-9*sp<g.y<y1+9*sp]
    A=defaultdict(list)
    for i,o in enumerate(b.out):
        if i in k or o in(None,'rep') : continue
        for e,t,d in o: A[t].append(e.x)
    an={t:sorted(v)[len(v)//2] for t,v in A.items()}
    single=lambda V:all(q.x-p.x>.55*sp for p,q in zip(V,V[1:]))
    def tr(V):
        if not V or not single(V): return None
        if sum(e.d for e in V)==b.len and not nums:
            t=Q(0);o=[]
            for e in V: o.append((e,t,e.d)); t+=e.d
            return o
        if len(V)>40: return None
        c,r=dp(V,b.len,an,sp,nums); return None if r is None or c>1.2*len(V)+1 else [(V[j],t,d) for j,t,d in r]
    notes=[e for e in ev if e.kind=='n']; rs=[e for e in ev if e.kind=='r']; res=None; how=''
    r=tr(ev)
    if r: res=r;how='一声'
    if not res:
        up=[e for e in notes if e.up is True];dn=[e for e in notes if e.up is False];w=[e for e in notes if e.up is None]+rs
        best=None
        if len(w)<=7:
            for a in itertools.product((1,2),repeat=len(w)):
                U=sorted(up+[f for f,q in zip(w,a) if q==1],key=lambda e:e.x);D=sorted(dn+[f for f,q in zip(w,a) if q==2],key=lambda e:e.x)
                u=tr(U); d=tr(D) if u else None
                if u and d: best=u+d; break
        if best: res=best;how='上下'
    if not res:
        # 横位置が同じ音をまとめ、一番短い音をつなぐ
        c=[]
        for e in ev:
            if c and e.x-c[-1][0].x<.7*sp: c[-1].append(e)
            else: c.append([e])
        if sum(min(e.d for e in q) for q in c)==b.len:
            t=Q(0);o=[]
            for q in c:
                o+=[(e,t,e.d) for e in q]; t+=min(e.d for e in q)
            if all(t+d<=b.len for e,t,d in o): res=o;how='つなぎ'
    if res:
        for i in k:
            b.out[i]=[z for z in res if own[id(z[0])]==i]
            if i in b.bad: b.bad.remove(i)
        log[how]+=1
def prep():
    M=get(); B,rep=build(M,'ms'); log=Counter()
    for b in B: solve(b) # 独奏の小節を「短い小節」と取り違えないよう pickup は使わない
    for b in B: joint(b,M,log)
    return M,B,rep,log
if __name__=='__main__':
    M,B,rep,log=prep(); print(log)
    P_=[(b.no,b.page,[(i,str(sum(e.d for e in b.ev[i] if not e.small))) for i in b.bad],str(b.len),len([g for g in b.nums])) for b in B if b.bad]
    print(len(P_)); print(P_); print('短い',[(b.no,b.page,str(b.len)) for b in B if hasattr(b,'short')])
