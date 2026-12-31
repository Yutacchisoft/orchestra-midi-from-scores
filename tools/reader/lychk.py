# LilyPond で打ち直された楽譜(PDF)を機械で読み、小節ごとの (横の位置, 高さ) を返す。書き起こしと突き合わせる
from draw import *; from piano import bar; from collections import Counter,defaultdict
NM='C C# D Eb E F F# G G# A Bb B'.split(); nm=lambda m:NM[m%12]+str(m//12-1); BASE=[0,2,4,5,7,9,11]
NF={'œ':'noteheads','Ï':'noteheads','ú':'noteheads','˙':'noteheads','w':'noteheads','&':'clefs.G','?':'clefs.F','#':'sharp accid','n':'accid','b':'flat accid','‹':'doublesharp accid','\ue0a4':'noteheads','\ue0a3':'noteheads','\ue0a2':'noteheads','\ue050':'clefs.G','\ue062':'clefs.F','\ue260':'flat accid','\ue261':'natural accid','\ue262':'sharp accid','\ue263':'doublesharp accid','\ue264':'flatflat accid'} # 別の楽譜ソフト（Norfolk、Engraver の字形）
NF.update({chr(0xf000+ord(c)):NF[c] for c in 'Ïúw&?#nb'}) # 記号の番号が 0xF000 ずれている字形（Allemande-Sibelius）
KG=7 # 調号の記号どうしの間（これより離れていれば、ただの臨時記号とみなす）
def read(fn,pages=None):
    p=PDF(fn); OUT=[]
    for n,k in enumerate(p.pages(),1):
        if pages and n not in pages: continue
        G,LN,FL,CV=draw(p,k); G=[g for g in G if 'Emmentaler' in g[2] and 'Brace' not in g[2]] or [tuple(g[:5])+('@'+NF[g[5]],)+tuple(g[6:]) for g in G if g[2] in('NorfolkStd','EngraverFontSet','FinaleMaestro','OpusStd','Allemande-Sibelius') and g[5] in NF]; big=max((float(g[4]) for g in G),default=0)
        H=[l for l in LN if abs(l[1]-l[3])<.1 and l[2]-l[0]>150]+[(min(a[0] for a in f),(min(a[1] for a in f)+max(a[1] for a in f))/2,max(a[0] for a in f),0) for f in FL if max(a[0] for a in f)-min(a[0] for a in f)>150 and max(a[1] for a in f)-min(a[1] for a in f)<1]
        hl=[]
        for y in sorted({round(l[1],1) for l in H},reverse=True):
            if not hl or hl[-1]-y>1: hl.append(y)
        g5=[]; i=0
        while i<len(hl)-4: # 等しい間の5本だけを五線とみなす
            dd=[hl[i+j]-hl[i+j+1] for j in range(4)]
            if max(dd)-min(dd)<.35 and max(dd)<7: g5+=hl[i:i+5]; i+=5
            else: i+=1
        hl=g5
        assert len(hl)%10==0,(n,len(hl),hl[:12])
        V=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.1]+[(min(a[0] for a in f),min(a[1] for a in f),max(a[1] for a in f)) for f in FL if max(a[0] for a in f)-min(a[0] for a in f)<4]
        for s in range(0,len(hl),10):
            t1,b1,t2,b2=hl[s],hl[s+4],hl[s+5],hl[s+9]; u=(t1-b1)/8; top=(hl[s-1]+t1)/2+4 if s else 999; bot=(hl[s+10]+b2)/2+4 if s+10<len(hl) else -99
            q=[]
            for x in sorted({a for a,b,c in V if abs(c-t1)<1.5 and any(abs(a2-a)<1 and abs(b3-b2)<1.5 for a2,b3,c3 in V) and any(abs(a2-a)<1 and b3<t2+1 and c3>b1-1 for a2,b3,c3 in V)}):
                if not q or x-q[-1]>6: q.append(x)
            clef=[None,None]; key={}
            for a,z in zip(q,q[1:]):
                N=[]
                for h,(t,b) in enumerate(((t1,b1),(t2,b2))):
                    g=sorted((x for x in G if a-1<x[0]<z-1.5 and (abs(x[1]-(t1+b1)/2)<=abs(x[1]-(t2+b2)/2))==(h==0) and bot<x[1]<top),key=lambda x:x[0]); st={}
                    # 調号: 最初の玉より前の、音部記号のすぐ後に並ぶ臨時記号
                    heads=[x for x in g if 'noteheads' in x[5]]; x0=heads[0][0] if heads else 1e9
                    ks=[]
                    seq=[(x,x[5].split('@')[-1]) for x in g]
                    for i,(x,w) in enumerate(seq):
                        if 'clefs' in w and x[0]<a+30 and a==q[0]:
                            j=i+1; px=x[0]+12
                            while j<len(seq) and 'accid' in seq[j][1] and seq[j][0][0]-px<(14 if j==i+1 else KG): ks.append(seq[j][0]); px=seq[j][0][0]; j+=1
                    for x in g:
                        w=x[5].split('@')[-1]; pos=round((x[1]-b)/u)
                        if 'clefs.G' in w: clef[h]=30
                        elif 'clefs.F' in w: clef[h]=18
                        elif 'accid' in w:
                            v=2 if 'doublesharp' in w or 'sharpsharp' in w else -2 if 'flatflat' in w else 1 if 'sharp' in w else -1 if 'flat' in w else 0
                            if x in ks: key[(pos+clef[h])%7]=v
                            else: st[pos+clef[h]]=v
                        elif 'noteheads' in w:
                            d=pos+clef[h]; N.append((x[0],d//7*12+12+BASE[d%7]+st.get(d,key.get(d%7,0)),h,float(x[4])<big*.85))
                if N: OUT.append((n,sorted(N)))
    return OUT
def check(BS,bars,R,L,blen,show=60,skip=()):
    """bars: 楽譜に出てくる順の小節番号。音の集まりと、横の並び順を比べる"""
    print('読んだ小節',len(BS),'書き起こし',len(bars)); bad=tot=0
    for (pg,N),b in zip(BS,bars):
        E=set()
        for S in(R,L):
            for v in S[b].split('|'):
                for e in bar(v.replace('!',' '),blen(b),b):
                    for j,g in enumerate(e['g']):
                        for k in g: E.add((e['t']-Q(1,50)*(len(e['g'])-j),k))
                    for k in e['n']: E.add((e['t'],k))
                    for j,k in enumerate(e['a']): E.add((e['t']+e['d']-Q(1,100)*(len(e['a'])-j),k))
        P=[]
        for x,m,h,sm in N:
            if not any(m==m2 and abs(x-x2)<7 for x2,m2 in P): P.append((x,m))
        A=Counter(k for t,k in E); B=Counter(m for x,m in P); tot+=len(E); msg=''
        if A!=B: msg='書き起こしだけ '+' '.join(nm(k)+(f'x{v}' if v>1 else '') for k,v in sorted((A-B).items()))+' | 打ち直しだけ '+' '.join(nm(k)+(f'x{v}' if v>1 else '') for k,v in sorted((B-A).items()))
        else:
            w=defaultdict(list); c=Counter()
            for x,m in sorted(P): w[m].append(x)
            col=defaultdict(list)
            for t,k in sorted(E): col[t].append(w[k][c[k]]); c[k]+=1
            ts=sorted(col); y=[sorted(col[t])[len(col[t])//2] for t in ts]
            for i in range(1,len(ts)):
                if y[i]<=y[i-1]+1: msg+=f'並び {float(ts[i-1]):.2f}→{float(ts[i]):.2f} '
            for t in ts:
                if max(col[t])-min(col[t])>14: msg+=f'縦のずれ {float(t):.2f} '
        if msg:
            bad+=1
            if bad<=show: print('小節',b,'ページ',pg,msg)
    print('比べた音',tot,'違う小節',bad)
from fractions import Fraction as Q
