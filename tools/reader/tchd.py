# 総譜の全パートを音の一覧にする（ピアノは PnR / PnL）
import os
os.environ['BADOK']='1'
import tchp; from tchp import *
import pms; from pms import perform,part
LOG=Counter()
def run_(M):
    B,rep=build(M,'ms')
    for b in B: solve(b)
    for b in B: joint(b,M,LOG)
    return B,rep
pms.run=run_
def nm(l): return (l,0) if l.startswith('Pn') and l in('PnR','PnL','PnX') else part(l)
pms.OLDHORN=False
_p=tchp.pno
def getM():
    M=get()
    for s in M:
        k=_p(s)
        if k: 
            s.lab[k[0]]='PnR'; s.lab[k[-1]]='PnL'
            for j in k[1:-1]: s.lab[j]='PnX'
    return M
tchp.pno=lambda S:[i for i,l in enumerate(S.lab) if l.startswith('Pn') and l in('PnR','PnL','PnX')]
NN='C Db D Eb E F Gb G Ab A Bb B'.split()
nn=lambda m:NN[m%12]+str(m//12-1)
def load():
    f='cache_tch.pkl'; import pickle; sys.setrecursionlimit(200000) # TCHC
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    M=getM(); sys.setrecursionlimit(100000); OC=[]
    for si,S in enumerate(M):
        k=[i for i,l in enumerate(S.lab) if l in('PnR','PnL','PnX')]
        for g in [g for g in S.gl if g.k in('8va','8vb')]:
            S.gl.remove(g)
            L=[l for l in S.LN if abs(l[1]-l[3])<.05 and abs(l[1]-g.y)<2.5*S.sp and 0<min(l[0],l[2])-g.x<7]
            e=max([max(l[0],l[2]) for l in L] or [g.x+8]); r,l_=S.S[k[0]],S.S[k[-1]]
            i=k[0] if g.y>r.b else k[-1]; OC.append((si,i,g.x-1.5*S.sp,e+1,S.page,len(L)))
    R=perform(M,nm)
    for n in R.ev:
        n.oc=sum(12 for si,i,a,z,_,_ in OC if n.si==si and n.i==i and a<=n.x<=z); n.m+=n.oc
    R.OC=OC
    try: pickle.dump((M,R),open(f,'wb'))
    except Exception as e: print('控えなし',e); os.path.exists(f) and os.remove(f)
    return M,R
if __name__=='__main__':
    M,R=load(); print(LOG,len(R.ev),[k for k in R.__dict__])
    D=defaultdict(list); G=defaultdict(list)
    for n in R.ev:
        if n.part in('PnR','PnL','PnX'): D[n.bar.no,n.part].append(n)
    bad={(b.no) for b in R.B if any(M[b.sys].lab[i][:2]=='Pn' for i in b.bad)} if hasattr(R,'B') else set()
    with open('tch_piano.txt','w') as f:
        for no in range(1,661):
            for p in('PnR','PnX','PnL'):
                L=D.get((no,p))
                if not L: continue
                T=defaultdict(list)
                for n in L: T[n.t-n.bar.t,n.d].append(n)
                f.write(f"{no}{'★' if no in bad else ''} p{L[0].bar.page} {p[-1]} "+' | '.join(f"{t}:{'+'.join(nn(n.m) for n in sorted(v,key=lambda n:n.m))}/{d}"+('~' if v[0].tie else '')+(''.join('g('+'+'.join(nn(m) for m in q[1])+')' for q in v[0].gr)) for (t,d),v in sorted(T.items()))+'\n')
    print([o for o in R.OC if o[5]!=1])
