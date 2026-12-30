# ピアノ曲の書き起こしを、印刷譜から見つけた玉の高さと小節ごとに比べる: pianochk.py 曲モジュール 印刷譜 最初 最後 [小節の順]
import sys,re,importlib,os; from cmpp import load
import contextlib,io
mod,d,a,z=sys.argv[1:5]; out='/dev/null'; keep=sys.argv; sys.argv=[mod,out]
with contextlib.redirect_stdout(io.StringIO()): M=importlib.import_module(mod)
SKIP=set(map(int,os.environ.get('SKIP','').split(','))) if os.environ.get('SKIP') else set()
N='CDEFGAB'; bars=[b for b in sorted(M.R) if b not in SKIP]; st=lambda s:N.index(s[0])+7*int(s[-1])
def steps(l): # 音ごとの候補（楽譜の8vaがあるかもしれないので、1オクターブ下も）
    r=[]; dn=0
    for w in re.sub(r'[|!]|\([^()]*\)(?=[A-Go])|[tTma]\([^)]*\)',' ',l).split():
        if w=='<8': dn=0; continue
        for q in re.findall(r'(o?)([A-G][#b]*\d)',w.split(':')[0]):
            s=st(q[1]); r.append(s); 
            if q[0]: r.append(s+7)
    return r
from cmpp import BOT
SY=load(d,int(a),int(z),2); CNT=list(map(int,os.environ['CNT'].split(','))); assert len(CNT)==len(SY) and sum(CNT)==len(bars),(len(SY),len(CNT),sum(CNT),len(bars))
def look(s,b,x0,x1):
    r=[]
    for h,S in ((0,M.R),(1,M.L)):
        E=steps(S[b]); D=[q[1] for q in s.G[h].H if x0<q[0]<x1]; RW={q[1] for q in s.G[h].RW if x0<q[0]<x1}|set(D)
        c=lambda e: any(e-BOT[c_]-o in RW for c_ in 'GF' for o in ((0,7) if h==0 else (0,)))
        r.append((E,[N[e%7]+str(e//7) for e in E if not c(e)],[N[(p+BOT['GF'[h]])%7]+str((p+BOT['GF'[h]])//7) for p in D if not any(p+BOT[c_]+o in E for c_ in 'GF' for o in(0,7))]))
    return r
i=tot=hit=nx=0; Z0=[(s,k) for s,k in zip(SY,CNT) if k]; SY=[s for s,k in Z0]; CNT=[k for s,k in Z0]
for s,k in zip(SY,CNT):
    B=bars[i:i+k]; i+=k; sp=s.sp; end=max(g.b for g in s.G); X=sorted({round((x+y)/2) for g in s.G for x,y in g.C if y-x<sp*1.3}); X=[x for x in X if s.x0+9*sp<x<end-3*sp]; lo=s.x0+5*sp; best={lo:(0,[lo])}
    mx={}
    for j,b in enumerate(B):
        nb={}
        for x0,(sc,pa) in best.items():
            for x1 in ([end] if j==k-1 else [x for x in X if x>x0+6*sp]):
                r=look(s,b,x0-.2*sp,x1+.1*sp); v=sc-sum(len(q[1])+.6*len(q[2]) for q in r)
                if x1 not in nb or v>nb[x1][0]: nb[x1]=(v,pa+[x1])
        best=nb
    v,pa=max(best.values())
    for j,b in enumerate(B):
        for h,(E,ms,ex) in enumerate(look(s,b,pa[j]-.2*sp,pa[j+1]+.1*sp)):
            tot+=len(E); hit+=len(E)-len(ms); nx+=len(ex)
            if ms or ex: print('小節',b,'右左'[h],'見つからない',' '.join(ms),'| 印刷だけ',' '.join(ex))
print('見つかった',hit,'/',tot,'余り',nx)
