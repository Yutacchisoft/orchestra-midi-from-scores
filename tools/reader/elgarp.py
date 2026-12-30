# 書き起こし elgar_src.py を読む。parse() -> 小節の列 [(頁,小節番号,[段…])]、段=dict(names,voices)
import re
from fractions import Fraction as Q
from elgar_src import S
DEG='CDEFGAB'; ST=[0,2,4,5,7,9,11]; AC={'#':1,'b':-1,'n':0,'x':2,'bb':-2,'':None}
INS={'Pc':('G','D',12),'Fl':('G','D',0),'Ob':('G','D',0),'Cl':('G','F',-3),'BCl':('G','F',-15),'Fg':('F','D',0),'CFg':('F','D',-12),'H':('G','C',-7),'Tp':('G','C',5),'Co':('G','F',-3),'Tb':('T','D',0),'Tu':('F','D',0),'Pk':('F','C',0),'GC':('F','C',0),'Tri':('G','C',0),'Dr':('G','C',0),'Sch':('G','C',0),'Ha':('G','D',0),'Org':('G','D',0),'Gl':('G','C',24),'Vn':('G','D',0),'Va':('A','D',0),'Vc':('F','D',0),'Cb':('F','D',-12)}
KS={'C':{},'D':dict(F=1,C=1),'A':dict(F=1,C=1,G=1),'F':dict(B=-1),'E':dict(F=1,C=1,G=1,D=1),'B':dict(F=1,C=1,G=1,D=1,A=1),'G':dict(F=1),'Bb':dict(B=-1,E=-1),'Ab':dict(B=-1,E=-1,A=-1,D=-1),'Eb':dict(B=-1,E=-1,A=-1),'Fs':dict(F=1,C=1,G=1,D=1,A=1,E=1)}
def split(n): g=re.fullmatch(r'([A-Za-z]+?)(\d*)',n); return g[1],g[2]
def note(w,key):
    g=re.fullmatch(r'([A-G])(bb|[#bnx]?)(-?\d)',w); assert g,w
    a=AC[g[2]]; a=key.get(g[1],0) if a is None else a; i=DEG.index(g[1]); return (int(g[3])*7+i,12*(int(g[3])+1)+ST[i]+a)
def step(w,k):
    i=DEG.index(w[0])+7*int(w[-1])+k; return DEG[i%7]+str(i//7)
def bar(t,key,st):
    """-> [(時刻,長さ,[(段の位置,実音前の高さ)],記号)] と強弱"""
    x=Q(0); N=[]; D=[]; bl=st['len']
    if t.strip()=='-': return [],[],bl
    for w in t.split():
        if re.fullmatch(r'\[[FTAG]\]',w): st['clef']=w[1]; N.append((x,0,w[1],'clef')); continue
        if re.fullmatch(r'\[K=\w+\]',w): key.clear(); key.update(KS[w[3:-1]]); continue
        if w=='-': x=bl; continue
        if w[0]=='{': D.append((x,w[1:-1])); continue
        g=re.fullmatch(r'r(\d+(?:\.5)?)',w)
        if g: x+=Q(g[1]); continue
        gr=None
        if w[0]=='(': gr,w=w[1:].split(')',1)
        if '~' in w and "'" in w: w=w.replace("'",'')+"'" if ':' not in w else w.replace("'",'').replace(':',"':")
        g=re.fullmatch(r'([^:\'>^*%]+)([\'>*%]*)(?::([\d./]+))?(\^?)([\'>*]*)',w); assert g,(w,t); b,m1,d,tie,m2=g.groups(); d=Q(d) if d else Q(2); m=m1+m2+tie
        ch=lambda s:[note(q.strip("'"),key) for q in s.split('+')]
        if b[:2] in('u(','d('):
            s=1 if b[0]=='u' else -1; q=b[2:-1].split('+'); L=[[note(step(z,s*i),key) for z in q] for i in range(4)]
        elif '~' in b: a,z=map(ch,b.split('~')); L=[a if i%2==0 else z for i in range(int(d))]
        elif ',' in b: L=[ch(q) for q in b.split(',')]
        else: L=[ch(b)]
        if '~' in b and len(set(map(str,L)))==1: m+='R'
        for i,c in enumerate(L): N.append((x+d*i/len(L),d/len(L),c,m if len(L)==1 else m.replace('^','')+'l'))
        if gr:
            G=[ch(q) for q in gr.split(',')]; k=len(L); a=Q(1,2)*len(G); f=N[-k]; f0=f[0]; N[-k]=(f0+a,f[1]-a)+f[2:]
            for i,c in enumerate(G): N.insert(len(N)-k,(f0+Q(i,2),Q(1,2),c,'gl'))
        x+=d
    return N,D,x
KEYS=[]
def parse():
    out=[]; state={}
    for blk in S.split('@')[1:]:
        L=blk.strip().split('\n'); h=L[0].split(); pg,n0=int(h[0]),int(h[1]); nb=None; rows=[]
        for l in L[1:]:
            if not l.strip(): continue
            nm,rest=l.split(' ',1); same=nm[0]=='&'; nm=nm.lstrip('&'); p,dg=split(nm); clef,k,tr=INS[p]; B=rest.split('|')
            if nb is None: nb=len(B); bl=[Q(z) for z in h[2].split(',')] if len(h)>2 else [Q(8)]*nb
            assert len(B)==nb,(pg,nm,len(B),nb)
            st=state.setdefault(p+('' if p in('Vn',) and 0 else dg[:1]),dict(clef=clef,key=dict(KS[k]))); vs=[]; prev=None; c0=st['clef']; own='[K=' in rest; KB=KB if same else {}
            for i,t in enumerate(B):
                if '=' in t.replace('[K=',''): t=re.sub(r'(?<!K)=',re.sub(r'\{\w+\}|\[[FTAG]\]','',prev) if '{' in t else prev,t)
                st['len']=bl[i]; cl=st['clef']
                if same and not own: st['key'].clear(); st['key'].update(KB[i]) # 第2声部は、同じ段の第1声部と同じ調号
                N,D,x=bar(t,st['key'],st); assert x==bl[i],(f'頁{pg} 小節{n0+i} {nm} 長さ{x}',t); vs.append((cl,N,D)); prev=t
                if not same: KB[i]=dict(st['key'])
                KEYS.append((pg,n0+i,nm,tuple(sorted(st['key'].items()))))
            if same: rows[-1].append((p,dg,tr,vs))
            else: rows.append([(p,dg,tr,vs)])
        out.append((pg,n0,bl,rows))
    return out
if __name__=='__main__':
    O=parse(); print('頁',[o[0] for o in O],'小節',O[-1][1]+len(O[-1][2])-1,'音',sum(len(v[1]) for o in O for r in o[3] for p in r for v in p[3]),'段',[len(o[3]) for o in O])
