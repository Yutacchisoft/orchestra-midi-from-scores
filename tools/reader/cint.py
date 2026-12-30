# ビゼー カルメン 間奏曲（第3幕への間奏曲）: IMSLP #416883（シューダン社、1885年）18〜21ページを見て書き起こし。cint.py 出力先.score
# 1小節=8（8分音符=1）。長さ省略=1。書かれた音のまま（移調は TR）。^=次の音へタイ (x,y)=前の飾り {n}=3連の3つで長さn %=前の小節と同じ
import re,sys,json,zlib
from fractions import Fraction as Q
from collections import defaultdict
TR={'Cl':(-2,'F'),'CA':(-7,'Bb'),'Hn':(-9,'C'),'Hn3':(-9,'C'),'Cb':(-12,'Eb'),'Tim':(0,'C')}
KEY={'Eb':dict(B=-1,E=-1,A=-1),'F':dict(B=-1),'Bb':dict(B=-1,E=-1),'C':{}}
ST=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); AC={'#':1,'b':-1,'n':0}
H1='Eb2 Bb2 G3 Bb3 Eb4+G4 Bb3 G3 Bb2'; H6='Eb2 Bb2 Ab3 Bb3 D4+Ab4 Bb3 Ab3 Bb2'; H9='Eb2 C3 G3 Bb3 C4+G4 Bb3 G3 C3'
H10='F2 Eb3 An3 Eb4+An4 G2 D3 Bb3 D4+Bb4'; H11='C2 C3 G3 Bb3 Eb4+G4 Bb3 G3 C3'; H12='F2 F3 An3 Eb4+An4 Bb2 F3 Ab3 D4+Ab4'
H33='Eb3 G3 Bb3+Eb4+G4 Bb4 D3 G3 Bb3+Eb4+G4 Bb4'; H34='C3 G3 Bb3+Eb4+G4 Bb4 Bb2 Ab3 Bb3+D4+Ab4 Bb4'
def rows(n,*b): return {n+i:x for i,x in enumerate(b)}
S=[('Fl',{**rows(3,'Eb5:3 F5 Ab5 G5 F5 Eb5','Bb5:2 {2}C6,G5,C6 Bb5:2 r Bb5','C6 D6 Eb6:2^ Eb6 D6 C6 G5','G5 Bb5 (F5,G5)F5:3/2 Eb5:1/2 F5:2 Bb4:2',
 'Eb5:3 F5 Ab5 G5 F5 Eb5','Bb5:2 {2}C6,G5,C6 Bb5:2 r Bb5','C6 D6 Eb6:2^ Eb6 G6 F6 Eb6','D6 C6 C6 D6 C6 Bb5 C6 D6','Eb6:2 F6 G6 Bb6 G6 F6 Eb6','D6 F6 C6 D6 (C6,D6)C6 Bb5 F5 G5',
 'Eb5:2 Bb4:4 Eb5:2^','Eb5 F5 G5 Ab5 Bb5:2 C6 D6','Eb6 F6 G6 Eb6 Bb5:3 C6','D6:3 C6 Bb5 Ab5 F5 G5','Eb5:2 Bb4:4 Eb5:2^','Eb5 F5 G5 Ab5 Bb5:2 C6 D6','Eb6 F6 G6 F6 Eb6:3 G5',
 'An5:3 F6 Eb6 D6 Eb6 F6','G6:2 F6:2 Eb6:3 G5','An5:4T Bb5:2 Ab5:2','G5 r7'),
 **rows(27,'C5:3 Dn5 F5 Eb5 Dn5 C5','An5:2 {2}Bb5,C5,Bb5 An5:2^ An5 r'),32:'Bb5:2 {2}C6,F5,C6 Bb5:2^ Bb5 r',**rows(35,'Eb5:3 F5 Ab5 G5 F5 Eb5','Bb5:4^ Bb5 r3'),**rows(40,'Bb5:3 C6 Eb6 D6 C6 Bb5','G6:8^','G6:8^','G6 r7')}),
('Fl2',rows(39,'Eb5:3 F5 Ab5 G5 F5 Eb5','Bb5 r7','Bb5:8^','Bb5:8^','Bb5 r7')),
('Ob',{**rows(33,'Eb4:3 F4 Ab4 G4 F4 Eb4','Bb4:4^ Bb4 r3'),**rows(41,'G5:8^','G5:8^','G5 r7')}),
('CA',{**rows(23,'Bb4:3 C5 Eb5 D5 C5 Bb4','F5:2 {2}G5,Bb4,G5 F5:2^ F5 r','Eb4:3 F4 Ab4 G4 F4 Eb4','Bb4:2 {2}C5,G4,C5 Bb4:2^ Bb4 r'),
 **rows(29,'Bb4:3 C5 Eb5 D5 C5 Bb4','F5:2 {2}G5,Bb4,G5 F5:2^ F5 r','C5:2 {2}D5,G4,D5 C5:2^ C5 r','F5:2 {2}G5,C5,G5 F5:2^ F5 r','Bb4:3 C5 Eb5 D5 C5 Bb4','F5:4^ F5 r3'),
 **rows(38,'F5:3 G5 Bb5 A5 G5 F5','Bb5 r7'),**rows(41,'F5:8^','F5:8^','F5 r7')}),
('Cl',{**rows(13,'F4:3 G4 Bb4 A4 G4 F4','C5:2 {2}D5,A4,D5 C5:2 r C5','D5 E5 F5:2^ F5 E5 D5 A4','A4 C5 (G4,A4)G4:3/2 F4:1/2 G4:2 C4:2','F4:3 G4 Bb4 A4 G4 F4','C5:2 {2}D5,A4,D5 C5:2 r C5','D5 E5 F5:2^ F5 A5 G5 F5',
 'E5 D5 D5 E5 D5 C5 D5 E5','F5:2 G5 A5 C6 A5 G5 F5','E5 G5 D5 E5 (D5,E5)D5 C5 G4 A4','F4:2 r6'),**rows(25,'Bb4:3 C5 Eb5 D5 C5 Bb4','F5:2 {2}G5,D5,G5 F5:2^ F5 r','D4:3 En4 G4 F4 En4 D4','Bn4:2 {2}C5,D4,C5 Bn4:2^ Bn4 r'),
 **rows(31,'G5:2 {2}A5,D5,A5 G5:2^ G5 r','C5:2 {2}D5,G4,D5 C5:2^ C5 r'),**rows(35,'F4:3 G4 Bb4 A4 G4 F4','C5:4^ C5 r3','F4:3 G4 Bb4 A4 G4 F4','C5 r7'),**rows(41,'F4+F5:8^','F4+F5:8^','F4+F5 r7')}),
('Fg',{**rows(23,'Eb3:3 F3 Ab3 G3 F3 Eb3','Bb3:2 {2}C4,Eb3,C4 Bb3:2^ Bb3 r','Gb3+Ab3:8','Gb3+Ab3:8','F3+An3 r7'),**rows(29,'Eb3:3 F3 Ab3 G3 F3 Eb3','Bb3:2 {2}C4,Eb3,C4 Bb3:2^ Bb3 r','F4:2 {2}G4,C4,G4 F4:2^ F4 r','Bb3:2 {2}C4,F3,C4 Bb3:2^ Bb3 r','Eb3:3 F3 Ab3 G3 F3 Eb3','Bb3:4^ Bb3 r3')}),
('Hn',{**rows(23,'Bb4+C5:8^','Bb4+C5:8','A4+C5 r7'),**rows(27,'C5+D5:8^','C5+D5:8','C5+E5:4 G4+C5:4','E4+G4:4 G4+C5:4','D5:4 A4:4','G4:4 D5:4','C5:8^','C5:4 B4:4','C5:8^','C5:4 B4:4','C5 r7')}),
('Hn',{**rows(31,'C5:8','B4:8')|rows(33,*(['G4:8^']*8+['G4 r7']))}),
('Hn3',{**rows(29,'G4:4 E4:4','C4:4 E4:4','G3+F4:8^','G3+F4:8','E4:8^','E4:4 F4:4','E4:8^','E4:4 F4:4','E4:8^','E4:8^','E4:8^','E4:8^','E4 r7')}),('Hn3',{33:'C4 r7'}),
('Tim',rows(31,'Bb2:8R','Bb2:8R','Eb3 r7')),
('Ha',rows(1,*([H1]*5+[H6,H1,H1,H9,H10,H11,H12,H1,H1,H1,H6,H1,H1,H9,H10,H11,H12]+['Eb2 Eb3 G3 Bb3 Db4+Eb4+G4 Bb3 G3 Eb3']*2+['Ab2 Eb3 Gb3 Ab3 C4+Gb4+Ab4 Ab3 Gb3 Eb3']*2+['F2 Eb3 F3 An3 Eb4+F4+An4 An3 F3 Eb3']*2+['Bb2 Eb3 G3 Bb3 Eb4+G4+Bb4 Bb3 G3 Eb3']*2
 +['Bb2 F3 Ab3 C4 Eb4+F4+C5 C4 Ab3 F3','Bb2 F3 Ab3 Bb3 F4+Ab4+Bb4 Bb3 Ab3 F3',H33,H34,H33,H34]+[H1]*4+['Eb2 Bb2 G3 Bb3 Eb4+G4 r3']*2))),
('Vn1',{**rows(13,*(['Bb3:8^']*6+['Bb3:8','An3:4 Bb3:4^','Bb3:8','An3:4 Ab3:4','G3 r Db5:4 Bb4:3/2 Ab4:1/2','Ab4:4 G4:2 r2','r2 Eb5:4 Db5:3/2 C5:1/2','Bb4:4 Ab4:2 r2',
 'r2 Eb5:2^ Eb5 Bn4 C5 Dn5','F5:2 Eb5 Dn5 Eb5 F5 G5 An5','An5:2 Bb5:2 D6:3 C6','Bb5 An5 Ab5 G5 F5 Eb5 G4 Bb4','D5:3 C5 Bb5 Ab5 G5 F5','D5 C5 Ab4 F4 C4:3 D4','Eb4:8^','Eb4 F4 G4 Ab4 Bb4:2 D5 F5','Eb5:8^','Eb5 F5 G5 Ab5 Bb5:2 D6 F6',
 'Eb6:4 D6:4','Bb5:4 C6:4','Bb5:4 Eb5:4','F5:4 G5:4','Eb5:8^','Eb5 r7','Eb4 r7']))}),
('Vn2',rows(13,'G3:8^','G3:8^','G3:8','Ab3:8','G3:8^','G3:8','C4:8','Eb4:4 D4:4','Eb4:8^','Eb4:4 D4:4','Db4 r3 Eb4+G4 r3',*[f'r4 {x} r3' for x in('Eb4+G4','Gb4+Ab4','Gb4+Ab4','F4+An4','F4+An4','G4+Bb4','G4+Bb4','F4+C5','Ab4+Bb4')],
 *['r G3 Bb3+Eb4+G4 Bb4 r G3 Bb3+Eb4+G4 Bb4','r G3 Bb3+Eb4+G4 Bb4 r Ab3 Bb3+D4+Ab4 Bb4']*2)|{43:'Eb4 r7'}),
('Va',rows(13,'Eb3:8^','Eb3:8^','Eb3:8','D3:8','Eb3:8^','Eb3:8','G3:8','Eb3:4 D3:4','G3:8','F3:8','Eb3 r G3 Bb3 Db4 Bb3 G3 Eb3','r Eb3 G3 Bb3 Db4 Bb3 G3 Eb3','r Eb3 Gb3 Ab3 C4 Ab3 Gb3 Eb3','%','r Eb3 F3 An3 Eb4 An3 F3 Eb3','%','r Eb3 G3 Bb3 Eb4 Bb3 G3 Eb3','%',
 'r F3 Ab3 C4 Eb4 C4 Ab3 F3','r F3 Ab3 Bb3 F4 Bb3 Ab3 F3','Eb3 r Eb3:6^','Eb3 F3 G3 Ab3 Bb3:2 D4 F4','Eb4:8^','Eb4 F4 G4 Ab4 Bb4:2 D5 F5','Eb5:4 D5:4','Bb4:4 C5:4','Bb4:4 Eb4:4','F4:4 G4:4','Eb4:8^','Eb4 r7','Eb3 r7')),
('Vc',rows(13,*(['Bb2:8^']*5+['Bb2:8','C3:8','F3:4 Bb2:4','C3:8','F2:4 Bb2:4^','Bb2 r Db4:4 Bb3:3/2 Ab3:1/2','Ab3:4 G3:2 r2','r2 Eb4:4 Db4:3/2 C4:1/2','Bb3:4 Ab3:2 r2','r2 Eb4:2^ Eb4 Bn3 C4 Dn4','F4:2 Eb4 Dn4 Eb4 F4 G4 An4','An4:2 Bb4:2 D5:3 C5','Bb4 An4 Ab4 G4 F4 Eb4 G3 Bb3','D4:3 C4 Bb4 Ab4 G4 F4','D4 C4 Ab3 F3 C3:3 D3',
 'Eb3:4 D3:4','C3:4 Bb2:4','Eb3:4 D3:4','C3:4 Bb2:4','Eb3 r7']+['Eb2:2 r6']*5+['Eb3 r7']))),
('Vc',rows(13,*(['Eb2:8^']*6+['Eb2:8','F2:4 G2:4','C2:8','F2:4 Bb2:4','Eb2 r7']))),
('Cb',rows(13,*(['Eb3:2 r6']*7+['F3:2 r2 G3:2 r2','C3:2 r6','F3:2 r2 Bb3:2 r2','Eb3:2 r6','Eb3:2 r6','Ab2:2 r6','Ab2:2 r6','F2:2 r6','F2:2 r6']+['Bb2:2 r6']*4+['Eb3:2 r2 D3:2 r2','C3:2 r2 Bb2:2 r2']*2+['Eb3:2 r6']))|{43:'Eb3 r7'})]
# 強弱（小節の頭からの時刻, 強さ）。間は直線
G={'Fl':[(1,42),(13,42),(22,46),(23,40),(27,54),(28.8,72),(32,84),(35,68),(36.9,48),(39,42),(40,44),(40.9,36),(41,32),(43,28)],'Ob':[(33,82),(34.9,56),(41,32),(43,28)],
'CA':[(23,56),(29,80),(31,82),(31.9,92),(32,94),(33,86),(34.9,60),(38,56),(39,52),(41,32),(43,28)],'Cl':[(13,50),(23,46),(25,46),(27,50),(28.9,66),(31,68),(31.9,80),(32,82),(35,54),(36.9,44),(37,42),(39,40),(41,32),(43,28)],
'Fg':[(23,46),(25,42),(27,46),(29,56),(30.9,72),(31,76),(32,86),(33,80),(34.9,56)],'Hn':[(23,42),(27,48),(31,74),(32,80),(33,74),(34.9,56),(35,52),(36.9,44),(37,42),(41,32)],'Tim':[(31,44),(32,54),(33,62)],
'Ha':[(1,46),(13,50),(23,46),(27,52),(31,74),(32,80),(33,76),(34.9,60),(35,58),(36.9,52),(37,50),(40.9,40),(41,38),(43,34)],
'Vn1':[(13,40),(22.9,42),(23,50),(27,54),(31,78),(32,84),(33,76),(34.9,60),(35,56),(36.9,48),(37,46),(40.9,36),(41,32),(43,32)]}
for p in('Vn2','Va','Vc','Cb'): G[p]=G['Vn1']
BAL=dict(Fl=0,Ob=-4,CA=0,Cl=0,Fg=-4,Hn=-8,Tim=-6,Ha=0,Vn1=0,Vn2=-4,Va=-2,Vc=0,Cb=0)
PZ=[('Cb',13,0,'pizz'),('Vn2',23,2,'pizz'),('Va',23,1.5,'pizz'),('Va',33,1.5,'arco'),('Vc',38,-.5,'pizz'),('Vn1',43,-.5,'pizz'),('Va',43,-.5,'pizz')]
def pitch(w,k):
    m=re.fullmatch(r'([A-G])([#bn]?)(\d)',w); assert m,w; a=AC[m[2]] if m[2] else k.get(m[1],0); return 12*(int(m[3])+1)+ST[m[1]]+a
def ev(): # -> (部, 小節, 拍, 長さ, [高さ], タイ, 印)
    O=[]
    for vi,(p,B) in enumerate(S):
        tr,k=TR.get(p,(0,'Eb')); k=KEY[k]; prev=None
        for b in sorted(B):
            s=prev if B[b]=='%' else B[b]; prev=s; x=Q(0)
            for w in s.split():
                if re.fullmatch(r'r\d*',w): x+=int(w[1:] or 1); continue
                gr=[]
                if w[0]=='(': g,w=w[1:].split(')'); gr=g.split(',')
                m=re.fullmatch(r'\{(\d)\}(.+)',w)
                if m:
                    for q in m[2].split(','): O.append((p,vi,b,x,Q(int(m[1]),3),[pitch(q,k)+tr],'','')); x+=Q(int(m[1]),3)
                    continue
                m=re.fullmatch(r'([^:^TR]+)(?::([\d/]+))?([TR]?)(\^?)',w); assert m,(p,b,w); d=Q(m[2] or 1)
                for j,q in enumerate(gr): O.append((p,vi,b,x-Q(len(gr)-j,4),Q(1,4),[pitch(q,k)+tr],'','g'))
                O.append((p,vi,b,x,d,[pitch(q,k)+tr for q in m[1].split('+')],m[4],m[3])); x+=d
            assert x==8,(p,b,s,x)
    return O
PART={'Fl2':'Fl','Hn3':'Hn'}
def lev(p,t):
    L=G[p]; b=float(t)/8+1
    for (a,u),(c,v) in zip(L,L[1:]):
        if a<=b<c: return u+(v-u)*(b-a)/(c-a)
    return L[0][1] if b<L[0][0] else L[-1][1]
def notes():
    E=ev(); N=[]; at=defaultdict(dict)
    for p,vi,b,x,d,K,tie,m in E:
        for k in K: at[vi,k][(b-1)*8+x]=[d,tie,m]
    for (vi,k),L in at.items():
        p=PART.get(S[vi][0],S[vi][0]); dead=set()
        for t in sorted(L):
            if t in dead: continue
            d,tie,m=L[t]
            while tie: y=L.get(t+d); assert y,('タイの相手がない',S[vi][0],float(t/8+1),k); dead.add(t+d); d+=y[0]; tie=y[1]
            if m=='T': # トリルは32分音符、終わりの2つは印刷の飾り（ソ・ラ）
                a=[k,k+1]*7+[k-2,k]
                for j,z in enumerate(a): N.append((t+Q(j,4),Q(1,4),p,z,lev(p,t)+(0 if j%2==0 else -4)))
                continue
            if m=='R':
                for j in range(int(d*4)): N.append((t+Q(j,4),Q(1,4),p,k,lev(p,t+Q(j,4))-(4 if j%2 else 0)+BAL[p]))
                continue
            N.append((t,d,p,k,lev(p,t)+BAL[p]-(8 if m=='g' else 0)+(2 if t%8==0 else 0)))
    # 飾りの音の分だけ前の音を短く
    gt=defaultdict(list)
    for p,vi,b,x,d,K,tie,m in E:
        if m=='g': gt[PART.get(p,p)].append((b-1)*8+x)
    out=[]
    for t,d,p,k,v in N:
        for g in sorted(gt[p]):
            if t<g<t+d: d=g-t; break
        out.append((t,d,p,k,v))
    return sorted(out)
if __name__=='__main__':
    U=960; N=notes(); J=[[round(t*U),max(60,round(d*U*Q(98,100))),p,k,max(20,min(118,round(v)))] for t,d,p,k,v in N]
    T=lambda b,x=0:round(((b-1)*8+x)*U); tp=[(0,88),(T(12,6),84),(T(13),88),(T(40),84),(T(41),80),(T(42),70),(T(42,4),62),(T(43),62)]
    j=dict(title='ビゼー 「カルメン」間奏曲',ppq=1920,notes=J,tempo=[[a,float(q)] for a,q in tp],meter=[[0,8]],ctl=[],prog=sorted([T(b,x),p,w] for p,b,x,w in PZ),length=T(44))
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9))
    print(len(J),'音',{p:(sum(n[2]==p for n in J),min(n[3] for n in J if n[2]==p),max(n[3] for n in J if n[2]==p)) for p in BAL})
    # 半音でぶつかる音（1拍以上重なる）
    R=set()
    for i,a in enumerate(N):
        for c in N[i+1:]:
            if c[0]>=a[0]+a[1]: break
            o=min(a[0]+a[1],c[0]+c[1])-max(a[0],c[0])
            if o>=1 and (a[3]-c[3])%12 in(1,11): R.add((int(max(a[0],c[0])//8+1),float(max(a[0],c[0])%8),a[2],a[3],c[2],c[3],float(o)))
    for r in sorted(R): print(*r)
