# 書き起こし(elise.py)と、打ち直し版(IMSLP #11471)を機械で読んだ音を、小節ごと・段ごと・横の並び順に突き合わせる
from draw import *; from elise import R,L,blen; from piano import bar
P=os.environ.get('SCORE_DIR','.')+'/'; p=PDF(P+'dl_eli/s.pdf'); NM='C C# D Eb E F F# G G# A Bb B'.split(); nm=lambda m:NM[m%12]+str(m//12-1)
BASE=[0,2,4,5,7,9,11]; BS=[]
for n,k in enumerate(p.pages()):
    G,LN,FL,CV=draw(p,k); G=[g for g in G if 'Emmentaler' in g[2] and 'Brace' not in g[2]]
    hl=[]
    for y in sorted({round(l[1],1) for l in LN if abs(l[1]-l[3])<.1 and l[2]-l[0]>200},reverse=True):
        if not hl or hl[-1]-y>1: hl.append(y)
    assert len(hl)%10==0,(n,len(hl)); V=[(l[0],min(l[1],l[3]),max(l[1],l[3])) for l in LN if abs(l[0]-l[2])<.1]
    for s in range(0,len(hl),10):
        t1,b1,t2,b2=hl[s],hl[s+4],hl[s+5],hl[s+9]; u=(t1-b1)/8
        top=(hl[s-1]+t1)/2+4 if s else 999; bot=(hl[s+10]+b2)/2+4 if s+10<len(hl) else -99
        q=[]
        for x in sorted({a for a,b,c in V if abs(c-t1)<1.5 and any(abs(a2-a)<1 and abs(b3-b2)<1.5 for a2,b3,c3 in V) and any(abs(a2-a)<1 and b3<t2+1 and c3>b1-1 for a2,b3,c3 in V)}):
            if not q or x-q[-1]>6: q.append(x)
        clef=[None,None]
        for a,z in zip(q,q[1:]):
            pair=[]
            for h,(t,b) in enumerate(((t1,b1),(t2,b2))):
                g=sorted((x for x in G if a-1<x[0]<z-1.5 and (abs(x[1]-(t1+b1)/2)<=abs(x[1]-(t2+b2)/2))==(h==0) and bot<x[1]<top),key=lambda x:x[0]); st={}; N=[]
                it=[]
                for x in g:
                    w=x[5].split('@')[-1]; it.append((x[0],0 if 'clef' in w else 1 if 'accid' in w else 2,w,round((x[1]-b)/u*1.0),'20' not in x[2]))
                last=max([i[0] for i in it if 'noteheads' in i[2]] or [0])
                for x,o,w,pos,small in sorted(it):
                    if 'clefs.G' in w: clef[h]=30
                    elif 'clefs.F' in w: clef[h]=18
                    elif 'accid' in w:
                        d=pos+clef[h]; st[d]=1 if 'sharp' in w and 'flat' not in w else -1 if 'flat' in w else 0
                    elif 'noteheads' in w: d=pos+clef[h]; N.append((x,d//7*12+12+BASE[d%7]+st.get(d,0),small))
                N.sort(); co=[]
                for x,m,sm in N:
                    if co and x-co[-1][0]<(7.6 if not sm else 2): co[-1][1].add(m)
                    else: co.append([x,{m}])
                pair.append([c[1] for c in co])
            if any(pair) : BS.append((n+1,pair))
print('読んだ小節',len(BS)); assert len(BS)==106; bad=0; tot=0
for i,(pgn,pr) in enumerate(BS):
    for h,S in enumerate((R,L)):
        E=[]
        for e in bar(S[i],blen(i),i):
            for g in e['g']: E.append(set(g) if isinstance(g,(list,tuple,set)) else {g})
            if e['n']: E.append(set(e['n']))
        tot+=sum(map(len,E))
        if E!=pr[h]: bad+=1; f=lambda Z:' '.join('+'.join(nm(m) for m in sorted(c)) for c in Z); print('小節',i,'ページ',pgn,'右左'[h],'\n  書き起こし',f(E),'\n  打ち直し版',f(pr[h]))
print('比べた音',tot,'違う段',bad)
