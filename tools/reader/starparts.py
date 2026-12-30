from star import *
import difflib,star; run0=star.run0
PG={'Picc':[6,7],'Fl':[8,9],'Ob1':[10,11],'Ob2':[12,13],'EsCl':[14,15],'Cl1':[16,17],'Cl2a':[18,19],'Cl2b':[20,21],'ACl':[22,23],'BCl':[24,25],'Fg1':[26,27],'Fg2':[28,29],'ASx':[30,31],'TSx':[32,33],'BSx':[34,35],'EsCor':[36,37],'Cor0':[38,39],'Cor1':[40,41],'Cor2a':[42,43],'Cor2b':[44,45],'Hn1a':[46,47],'Hn1b':[48,49],'Hn3a':[50,51],'Hn3b':[52,53],'Tb1':[54,55],'Tb2':[56,57],'BTb':[58,59],'Eu':[60,61],'Tu':[64,65]}
from concurrent.futures import ProcessPoolExecutor
def seqs(bars,pick):
    o=[]
    for b in bars:
        for i in pick(b):
            for e in b.ev[i]:
                if e.kind=='n' and not e.small:
                    d={}
                    for h in e.h: d.setdefault(h.pos,h.acc) or d.__setitem__(h.pos,h.acc or d[h.pos])
                    c=[c for c in b.S.clef[i] if c[0]<e.x+3]; o.append((b.no,letter(c[-1],0) if c else None,sorted(d.items()),str(e.d)))
    return o
def one(nm):
    L=PG[nm]; base='BTb' if nm=='BTb' else nm[:-1] if nm in('Ob1','Ob2','Fg1','Fg2','Tb1','Tb2') else nm.rstrip('ab')
    side='hi' if nm in('Ob1','Fg1','Tb1') or nm[-1]=='a' else 'lo' if nm in('Ob2','Fg2','Tb2') or nm[-1]=='b' and nm!='BTb' else 'all'
    M=movs()[0]; B,_=build(M,'ms')
    ref=seqs(B,lambda b:[M[b.sys].lab.index(base)])
    M2=[s for s in read_ms(P+'dl_star_parts/p.pdf',L) if s.S]
    for s in M2: s.lab=[base]*len(s.S); s.gl=[g for g in s.gl if not getattr(g,'cue',False) and g.k not in('rdot','gsl','H1x','perc','%','%%')]
    B2,_=build(M2,'ms'); seq=seqs(B2,lambda b:range(len(b.ev)))
    pk=lambda v:v if side=='all' else [v[-1]] if side=='hi' else [v[0]]
    a=[(tuple(p for p,_ in pk(v)),d) for n,c,v,d in ref]; z=[(tuple(p for p,_ in v),d) for n,c,v,d in seq]
    sm=difflib.SequenceMatcher(None,a,z,False); D=[(ref[min(i1,len(ref)-1)][0],a[i1:i2][:4],z[j1:j2][:4]) for k,i1,i2,j1,j2 in sm.get_opcodes() if k!='equal']
    A=[]; n=0
    for i,j,l in sm.get_matching_blocks():
        for q in range(l):
            n+=1; x=[k for _,k in pk(ref[i+q][2])]; y=[k for _,k in seq[j+q][2]]
            if x!=y: A.append((ref[i+q][0],x,y))
    return nm,len(a),len(z),n,D[:10],A[:30]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        t=0
        for r in ex.map(one,(sys.argv[1:] or list(PG))): t+=r[3]; print(r[0],r[1:4],'位置と長さの違い',r[4],'記号の違い',r[5])
        print('合った音',t)
