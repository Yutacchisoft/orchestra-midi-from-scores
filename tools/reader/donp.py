# don_src.py を読んで検査する。parse() -> [(頁,最初の小節,[小節の長さ],[段=[(名,移調,[(音部,音,強弱)…])…]])]。実行すると機械が読んだ玉と突き合わせる
import re,sys,importlib
from fractions import Fraction as Q
DEG='CDEFGAB'; ST=[0,2,4,5,7,9,11]; AC={'#':1,'b':-1,'n':0,'x':2,'bb':-2}
KS={'C':'','G':'F#','D':'F#C#','A':'F#C#G#','E':'F#C#G#D#','B':'F#C#G#D#A#','F':'Bb','Bb':'BbEb','Eb':'BbEbAb','Ab':'BbEbAbDb'}
INS=[('Fl','G','A',0),('Ob','G','A',0),('Cl','G','A',0),('Fg','F','A',0),('Ha','G','A',0),('Hb','F','A',0),('H','G','C',-7),('Tp','G','C',5),('Tb','F','A',0),('Tu','F','A',0),('Pk','F','C',0),('Tri','G','C',0),('Sz','G','C',0),('GT','G','C',0),('Vn','G','A',0),('Va','A','A',0),('Vc','F','A',0),('Kb','F','A',-12)]
def kd(k): s=KS[k]; return {s[i]:AC[s[i+1]] for i in range(0,len(s),2)}
def parse(S=None):
    S=S or importlib.import_module('don_src').S; out=[]; state={}
    for blk in S.split('@')[1:]:
        L=[l for l in blk.strip().split('\n') if l.strip()]; h=L[0].split(); pg,n0=tuple(int(x) for x in (h[0]+'+0').split('+')[:2]),int(h[1]); rows=[]; bl=None
        for l in L[1:]:
            nm,rest=l.split(' ',1); same=nm[0]=='&'; nm=nm.lstrip('&'); _,clef,key,tr=next(i for i in INS if nm.startswith(i[0])); B=rest.split('|')
            if bl is None: bl=[Q(x) for x in h[2].split(',')] if len(h)>2 else [Q(12)]*len(B)
            assert len(B)==len(bl),(pg,nm,len(B),len(bl)); sk={'Tri':'Sz','GT':'Sz'}.get(nm,nm); st=dict(snap) if same else state.setdefault(sk,dict(clef=clef,key=kd(key),tr=tr)); snap=dict(st); vs=[]; pv=None
            for i,t in enumerate(B):
                w0=t.split()
                if '=' in w0: t=' '.join(pv if w=='=' else w for w in w0)
                acc={}
                def P(s,acc=acc):
                    o=[]
                    for q in s.split('+'):
                        z=re.fullmatch(r'([A-G])(bb|[#bnx]?)(-?\d)',q); assert z,(pg,n0+i,nm,s); k=z[1]+z[3]
                        if z[2]: acc[k]=AC[z[2]]
                        a=acc.get(k,st['key'].get(z[1],0)); j=DEG.index(z[1]); o.append((int(z[3])*7+j,12*(int(z[3])+1)+ST[j]+a+st['tr']))
                    return o
                P0=P
                x=Q(0); N=[]; D=[]; c0=st['clef']
                for w in t.split():
                    if g:=re.fullmatch(r'\[([FTAG])\]',w): st['clef']=g[1]; N.append((x,0,[],'clef'+g[1])); continue
                    if g:=re.fullmatch(r'\[K=(\w+)\]',w): st['key']=kd(g[1]); continue
                    if g:=re.fullmatch(r'\[T=(-?\d+)\]',w): st['tr']=int(g[1]); continue
                    if w[0]=='{': D.append((x,w[1:-1])); continue
                    if w=='-': x=bl[i]; continue
                    if w=='r': x+=4; continue
                    if g:=re.fullmatch(r'r([\d./]+)',w): x+=Q(g[1]); continue
                    if re.fullmatch(r"[A-G#bnx\d,]+,[A-G#bnx\d,]+",w): # 3連符など
                        q=w.split(','); N+=[(x+Q(2*j,len(q)),Q(2,len(q)),P0(z),'',[]) for j,z in enumerate(q)]; x+=2; continue
                    gr=[]
                    if g:=re.match(r'\(([^)]*)\)',w): gr=g[1].split(','); w=w[g.end():]
                    g=re.fullmatch(r"([A-G#bnx\d+~]+)(?::([\d./]+))?((?:[t'>^]|%[\d./]+)*)(?::([\d./]+))?((?:[t'>^]|%[\d./]+)*)",w); assert g,(pg,n0+i,nm,w)
                    d=Q(g[2] or g[4] or 4); m=(g[3] or '')+(g[5] or '')
                    ga={}; G=[P(q,ga) for q in gr]
                    if '~' in g[1]: # 2つの音の交代（%k の速さ）
                        z=[P(q) for q in g[1].split('~')]; k=Q(re.search(r'%([\d./]+)',m)[1]); n=int(d/k); N+=[(x+k*j,k,z[j%2],'l',G if j==0 else []) for j in range(n)]
                    else: N.append((x,d,P(g[1]),m,G))
                    x+=d
                assert x==bl[i],(f'頁{pg} 小節{n0+i} {nm} 長さ{x}≠{bl[i]}',t); vs.append((c0,N,D)); pv=t
            if same: rows[-1].append((nm,vs))
            else: rows.append([(nm,vs)])
        out.append((pg,n0,bl,rows))
    for (p,n,b,_),(q,m,_,_) in zip(out,out[1:]): assert n+len(b)==m,(q,'最初の小節',n+len(b),m)
    return out
BOT={'G':30,'F':18,'A':24,'T':22} # いちばん下の線の音（7*オクターブ+度）
def page(pg):
    S=[]
    for l in open(f'sc/don_{pg}.txt'):
        w=l.split()
        if w and w[0]=='staff': S.append(dict(y=float(w[2]),x0=int(w[4]),x1=int(w[5]),h=[],raw=[])); sp=float(w[3])
        elif w and w[0]=='cols': S[-1]['c']=[tuple(map(int,x.split('-'))) for x in w[1:]]
        elif w and w[0]=='heads': S[-1]['h']=[(int(a),int(b),int(c),float(d)) for a,b,c,d in (x.split(':') for x in w[1:])]
    return S
def walk(v):
    c=v[0]
    for n in v[1]:
        if n[3].startswith('clef'): c=n[3][4]
        else: yield c,n
def check(pgs=None,show=True):
    tot=[0,0]
    for pg,n0,bl,rows in parse():
        if pgs and pg[0] not in pgs: continue
        S=page(pg[0])[pg[1]:]; print('頁',pg[0],'段',len(rows),'/',len(S))
        if len(S)<len(rows): print('  段が足りない'); continue
        # 小節線: 半分以上の段で同じ x に縦線がある所
        from collections import Counter
        C=Counter(round((a+b)/2/12) for s in S for a,b in s.get('c',[])); xs=sorted(12*k for k in C if C[k]+C.get(k+1,0)+C.get(k-1,0)>=.6*len(S)); Z=[]
        for x in xs:
            if not Z or x-Z[-1][-1]>30: Z.append([x])
            else: Z[-1].append(x)
        Z=[sum(z)/len(z) for z in Z]; k=len(bl)+1
        if len(Z)<k: # 足りなければ、条件をゆるめる
            Z=[]
            for x in sorted(12*q for q in C if C[q]+C.get(q+1,0)+C.get(q-1,0)>=.35*len(S)):
                if not Z or x-Z[-1]>30: Z.append(x)
        if len(Z)<k: print('  小節線',len(Z),'足りない',Z); continue
        # 書き起こしの音がいちばん多く見つかる小節線の組を選ぶ
        W=[[{p-BOT[c] for vs in [v[i] for _,v in row] for c,n in walk(vs) for p,_ in n[2]} for i in range(len(bl))] for row in rows]
        def fit(a,b,i): return sum(len(W[r][i]&{h[1] for h in S[r]['h'] if a+4<h[0]<b-4})-.25*len({h[1] for h in S[r]['h'] if a+4<h[0]<b-4 and h[3]>.95}-W[r][i]) for r in range(len(rows)))
        best={(0,j):(0,[z]) for j,z in enumerate(Z)}
        for i in range(len(bl)):
            for j in range(len(Z)):
                c=[(best[i,q][0]+fit(Z[q],Z[j],i),best[i,q][1]+[Z[j]]) for q in range(j) if (i,q) in best]
                if c: best[i+1,j]=max(c)
        X=max(best[k-1,j] for j in range(len(Z)) if (k-1,j) in best)[1]
        for r,row in enumerate(rows):
            s=S[r]; bad=[]
            for i in range(len(bl)):
                want=set()
                for nm,vs in row:
                    cl,N,_=vs[i]
                    for n in N:
                        if n[3].startswith('clef'): cl=n[3][4]; continue
                        want|={p-BOT[cl] for p,_ in n[2]}
                got={h[1]:h[3] for h in sorted(s['h'],key=lambda h:h[3]) if X[i]+4<h[0]<X[i+1]-4}
                miss=[p for p in sorted(want) if p not in got and p<14]; ext=[p for p in sorted(got) if p not in want and -6<=p<=14 and got[p]>.955 and not any(abs(p-q)<=1 for q in want)]
                tot[0]+=len(want); tot[1]+=len(miss)
                if miss or ext: bad.append(f'{n0+i}:'+(f'無{miss}' if miss else '')+(f'余{ext}' if ext else ''))
            if bad and show: print('  ',row[0][0],' '.join(bad))
    print('高さの種類',tot[0],'機械が見つけない',tot[1])
if __name__=='__main__': check(set(map(int,sys.argv[1:])))
