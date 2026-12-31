# ムソルグスキー（ラヴェル編）「展覧会の絵」プロムナード: 1929年版の再版(#918958)と Muzyka 版(#01260)を見て書き起こした全パート
# 使い方: python3 prom.py 出力.score    書き方: 音は書いてある高さのまま。何もなし=4分, a,b=8分2つ, :h 2分 :d 付点2分 :e 8分 :s 16分, +=重音, ~=次へタイ, .=短く, r R=4分・2分休み
import re,json,zlib,sys
from fractions import Fraction as Q
from collections import defaultdict
METER=[5,6,5,6,5,6,5,6,6,6,5,6]+[6]*12
ST=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); LEN=dict(h=Q(2),d=Q(3),e=Q(1,2),s=Q(1,4)); BB={'B':-1,'E':-1}
# 名前: (音色, 移調, 調号, {小節: 楽譜})
S={}
def P(name,inst,tr,key,txt):
    d={}
    for l in txt.strip().split('\n'):
        a,b=l.split('|',1); d[int(a)]=b.strip()
    S[name]=(inst,tr,key,d)
P('Picc','Picc',12,BB,'''13|F5,G5 A5,C6 B5,A5 G5,B5 A5,F5 G5.
14|R R A5 D5.
15|R R F5 D5.''')
P('Fl1','Fl',0,BB,'''13|C6,En6 F6 G6,F6 E6 F6 E6.
14|A5,En5 F5 A5 D5. C6 B5.
15|F5,C5 D5 F5 D5. A5 B5.
17|C5 A4 C5 F5. R
19|F6 E6,D6 C6,B5 C6 D6 F6
20|G6 F6 G6 F6 R
21|G6,B6 F6 G6 F6 R
23|R r G5 F5 B5
24|C6,F6 D6 B5 E6 C6 B5''')
P('Fl2','Fl',0,BB,'''13|A5,C6 C6 D6,C6 C6 D6 C6.
14|C5 D5 C5 B4. A5 En5.
15|A4 B4 A4 B4. F5 F5.
17|G4 F4 G4 F4. R
19|F6 B5 A5,F5 C6 D6 F6
20|E6 F6 G6 F6 R
21|En6 F6 G6 F6 R
23|R r G5 F5 B5
24|C6,F6 D6 B5 E6 C6 B5''')
P('Fl3','Fl',0,BB,'''19|F5 G5 F5,D5 F5 F5 A5
20|B5 F6 G6 F6 R
21|B5 F6 G6 F6 R
23|R r D5 C5 F5
24|A5 B5 G5 C6 A5 F5''')
P('Ob1','Ob',0,BB,'''10|Db5,E5 F5,Ab5 Gb5,F5 E5,G5 F5,D5 E5
12|C5 Dn5 C5 D5,F5 G5,D5 C5
13|F5,G5 A5,C6 B5,A5 G5,B5 A5,F5 G5.
14|A5,En5 F5 A5 D5. R
15|F5,C5 D5 F5 D5. R
16|C5 A4 B4 R r
17|C5 A4 C5 F5. R
18|R r G5,B5 F5 G5
19|F5 E5,D5 C5,B4 C5 D5 F5
20|G5,B5 F5 G5 F5 R
21|G5,B5 F5 G5 F5 R
23|R r G5 F5 B5
24|C6,F6 D6 D6 E6 C6 B5''')
P('Ob2','Ob',0,BB,'''10|Ab4,C5 Db5,F5 E5,D5 C5 D5 C5
12|C4 Dn4 C4 D4,F4 G4,D4 C4
13|C5,En5 F5 G5,F5 E5 F5 E5.
14|C5 D5 C5 B4. R
15|A4 B4 A4 B4. R
16|G4 F4 F4 R r
17|G4 F4 G4 F4. R
19|F4 B4 A4,F4 C5 D5 C5
20|E5 F5 G5 F5 R
21|En5 F5 G5 F5 R
23|R r D5 C5 F5
24|A5 B5 B5 C6 A5 F5''')
P('Ob3','Ob',0,BB,'''13|A4,C5 C5 D5,C5 C5 D5 C5.
14|A4 F4 A4 En4. R
15|F4 F4 F4 F4. R
16|E4,En4 F4 D4 R r
17|En4 D4 E4 F5 B4 A4,F4
18|F4 F4 C5 E5 F4 G4
19|F4 G4 F4,D4 C4 D4 A4
20|B4 F4 G4 F4 R
21|B4 F4 G4 F4 R
23|R r B4 A4 D5
24|F5 F5 D5 G5 F5 D5''')
P('Cl1','Cl',-2,{},'''10|G4,Bb4 B4,Eb5 C5,B4 B4 C5 B4
12|D5 En5 D5 E5,G5 A5,E5 D5
13|G5,A5 B5,D6 C6,B5 A5,C6 B5,G5 A5.
14|B5,F#5 G5 B5 E5. R
15|G5,D5 E5 G5 E5. R
17|D5 B4 D5 G5 F5,E5 D5,C5
18|D5 E5 G5 C5 G5 A5
19|G5 F5,E5 D5,C5 D5 E5 G5
20|A5,C6 G5 A5 G5 R
21|A5,C6 G5 A5 G5 R
23|R r A5 G5 C6
24|D6,G6 E6 C6 F6 D6 C6''')
P('Cl2','Cl',-2,{},'''10|Eb4,F4 G4,Bb4 Ab4,G4 F4,A4 G4,E4 F4
12|D4 En4 D4 E4,G4 A4,E4 D4
13|G4,A4 B4,D5 C5,B4 A4,C5 B4,G4 A4.
14|B4 G4 B4 F#4. R
15|G4 G4 G4 G4. R
17|F#4 G4 F4 G4 A4 G4,E4
18|D4 E4 B4 A4 G4 A4
19|G4 A4 G4,E4 D4 E4 B4
20|C5 G5 A5 G5 R
21|C5 G5 A5 G5 R
23|R r C5 B4 E5
24|G5 G5 E5 A5 G5 E5''')
P('BCl','Cl',-14,{},'''13|B3,A3 G3 A3,B3 D4 E4 D4.
14|B4 C5 G4 A4. R
15|E4 A4 E4 A4. R
17|D4 D5 D4 G5 F5,E5 D5,C5
18|D5 E5 G5 A4 G4 A4
19|G5 F5,E5 D5,C5 D5 E5 G5
20|A3 G3 A3 G3 R
21|D4 G3 A3 G3 R
23|R r A4 G4 C5
24|D5,G5 E5 C5 F5 D5 C5''')
P('Fg1','Fg',0,BB,'''10|F3,E3 Db3 E3,F3 Ab3 B3 A3
12|B2:h An2 B2:h B3
13|A3,G3 F3 G3,A3 C4 D4 C4.
14|A3 B3 F3 G3. R
15|D3 G3 D3 G3. R
16|C3 F3 G3 R r
17|C3 C4 C3 F3 G2 A2,B2
18|A2 B2 A2 G2 F2 G2
19|F3 G2 A2,B2 A2 B2 A2
20|G2 F2 G2 F2 R
21|C3 F2 G2 F2 E3 F3
22|D3 C3 B2 A2 G2 G3
23|C3 En3 F3 B2 A2 G2
24|F2 B2 G3 C3 F3 B2''')
P('Fg2','Fg',0,BB,'''10|F2,E2 Db2 E2,F2 Ab2 B2 A2
13|A2,G2 F2 G2,A2 C3 D3 C3.
14|A2 B2 F2 G2. R
15|D2 G2 D2 G2. R
16|C2 F2 G2 R r
17|C2 F2 C2 F2 G2 A2,B2
18|A2 B2 A2 G2 F2 G2
19|F2 G2 A2,B2 A2 B2 A2
20|G2 F2 G2 F2 R
21|C3 F2 G2 F2 E3 F3
22|D3 C3 B2 A2 G2 G3
23|C3 En3 F3 B2 A2 G2
24|F2 B2 G3 C3 F3 B2''')
P('Cfg','Fg',-12,BB,'''12|B2:h An2 B2:h B3
13|A3,G3 F3 G3,A3 C4 D4 C4.
14|A3 B3 F3 G3. R
15|D3 G3 D3 G3. R
17|R r F2 G2 A2,B2
18|A2 B2 A2 G2 F2 G2
19|F2 G2 A2,B2 A2 B2 A2
20|G2 F2 G2 F2 R
21|C3 F2 G2 F2 E3 F3
22|D3 C3 B2 A2 G2 G3
23|C3 En3 F3 B2 A2 G2
24|F2 B2 G3 C3 F3 B2''')
P('Hn1','Hn',-7,{},'''3|D5 C5 F5 G5 A5
4|G5 A5 F5 G5 D5 C5
6|R C5 C5 C5 C5
8|R Eb5 E5 E5 E5
12|D5:d D5:d
13|C5,D5 E5 F5,E5 D5 C5 D5
16|R r Bb4,Bn4 C5 A4.
17|R r C5:h~ C5:e C5:s C5:s
18|C5:d D5 C5 D5
19|C5:h~ C5:e C5:s C5:s C5:d
20|D5 C5 D5 C5 R
21|D5 C5 D5 C5 D5 C5
22|C5 C5 C5 C5 C5 C5
23|D5 D5 C5 D5 C5 C5
24|C5 C5 D5 D5 C5 C5''')
P('Hn2','Hn',-7,{},'''3|F4 E4 A4 C5 C5
4|C5 C5 A4 B4 D4 E4
6|R C4 F4 D4 C4
8|R Eb4 Ab4 F4 E4
13|E4,D4 C4 D4,C4 G4 A4 G4
19|C4:h~ C4:e C4:s C4:s C4:d
20|F4 C4 D4 C4 R
21|F4 C4 D4 C4 F4 E4
22|F4 E4 F4 E4 F4 F4
23|G4 G4 E4 D4 E4 F4
24|E4 F4 F4 G4 E4 F4''')
P('Hn3','Hn',-7,{},'''3|A4 G4 D5 E5 E5
4|E5 F5 D5 D5 G4 G4
13|C5,G4 C5 D5,C5 D5 C5 D5
17|R r C5:h~ C5:e C5:s C5:s
18|C5:d D5 C5 D5
19|C5:h~ C5:e C5:s C5:s C5:d
20|Bb4 C5 D5 C5 R
21|Bn4 C5 D5 C5 Bb4 G4
22|A4 G4 A4 G4 A4 A4
23|Bn4 B4 G4 A4 G4 A4
24|G4 A4 A4 Bb4 G4 A4''')
P('Hn4','Hn',-7,{},'''3|D4 C4 F4 G4 A4
4|G4 A4 F4 G4 B3 C4
13|E4,D4 C4 D4,C4 G4 A4 G4
19|C4:h~ C4:e C4:s C4:s C4:d
20|D4 C4 D4 C4 R
21|D4 C4 D4 C4 D4 C4
22|C4 C4 C4 C4 C4 D4
23|G3 B3 C4 D4 C4 D4
24|C4 C4 D4 D4 C4 C4''')
P('Tp1','Tp',0,{},'''1|G4 F4 Bb4 C5,F5 D5
2|C5,F5 D5 Bb4 C5 G4 F4
3|G4 F4 Bb4 C5,F5 D5
4|C5,F5 D5 Bb4 C5 G4 F4
5|F4 G4 D4 F4,G4 C4
6|G4,A4 F4 F5 D5 C5,Bb4 F4
7|F4 G4 D4 F4,G4 Eb4
8|Bb4,C5 Ab4 Ab5 F5 Eb5,Db5 A4
13|F5,G5 A5 Bb5,A5 G5 F5 G5
20|R R G4 F4
21|R R G4 F4
22|Bb4 C5,F5 D5 C5,F5 D5 B4
23|C5 G4 F4 G4 F4 Bb4
24|C5,F5 D5 Bb4 Eb5 C5 B4''')
P('Tp2','Tp',0,{},'''3|D4 C4 D4 A4 A4
4|A4 Bb4 G4 G4 C4 C4
6|R F4 F4 F4 F4
8|R Ab4 A4 A4 A4
13|A4,C5 F5 G5,F5 C5 D5 C5
21|R R Eb4 C4
22|F4 A4 Bb4 A4 B4 F4
23|G4 En4 C4 D4 C4 F4
24|A4 Bb4 G4 C5 A4 F4''')
P('Tp3','Tp',0,{},'''3|Bb3 A3 B3 C4 F4
4|C4 F4 D4 E4 G3 A3
21|R R Bb3 A3
22|D4 F4 F4 F4 F4 D4
23|En4 C4 A3 G3 A3 D4
24|F4 F4 D4 G4 F4 D4''')
P('Tb1','Tb',0,BB,'''20|R R G3 F3
21|R R G3 F3
22|B3 C4,F4 D4 C4,F4 D4 B3
23|C4 G3 F3 G3 F3 B3
24|C4,F4 D4 B3 E4 C4 B3''')
P('Tb2','Tb',0,BB,'''3|G3 F3 G3 F3 D3
4|F3 B3 G3 C3 En3 F3
6|R F3 B3 G3 F3
8|R Ab3 Db4 B3 A3
21|R R E3 F3
22|D3 C3 B2 A2 G2 G3
23|C3 En3 F3 B2 A2 G2
24|F2 B2 G3 C3 F3 B2''')
P('Tu','Tu',0,BB,'''3|G2 A2 G2 F2 D2
4|F2 B2 G2 C2 En2 F2
6|R F2 B2 G2 F2
8|R Ab2 Db3 B2 A2
21|R R E2 F2
22|D2 C2 B1 A1 G1 G2
23|C2 En2 F2 B1 A1 G1
24|F1 B1 G2 C2 F2 B1''')
P('Vn1','Vn1',0,BB,'''9|Ab4 B4 A4 B4,C5 E5,B4 A4
10|Db5,E5 F5,Ab5 Gb5,F5 E5,G5 F5,D5 E5
11|Ab4 B4 A4 B4,C5 E5,B4
12|C5 Dn5 C5 D5,F5 G5,D5 C5
13|F5,G5 A5,C6 B5,A5 G5,B5 A5,F5 G5.
14|R R A5 D5.
15|R R F5,C5 D5.
16|R r C5 A4 B4,D5
17|R r F5 E5,D5 C5,B4
18|C5 D5 F5 G5,B5 F5 G5
19|F5 E5,D5 C5,B4 C5 D5 F5
20|G5,B5 F5 G5 F5 R
21|G5,B5 F5 G5 F5 R
23|R r G5+D5 F5+C5 B5+F5
24|C6,F6 D6+B5+F5 B5+G5+D5 E6+C6+G5 C6+A5+F5 B5+F5+D5''')
P('Vn1b','Vn1',0,BB,'''20|B4:e r:e r R R
21|B4:e r:e r R R
24|A5+F5 r R R''')
P('Vn2','Vn2',0,BB,'''9|Ab3 B3 A3 B3,C4 E4,B3 A3
10|Db4,E4 F4,Ab4 Gb4,F4 E4,G4 F4,D4 E4
11|Ab3 B3 A3 B3,C4 E4,B3
12|C4 Dn4 C4 D4,F4 G4,D4 C4
13|C5+A4,En5+C5 F5+C5 G5+D5,F5+C5 E5+C5 F5+D5 E5+C5.
14|R R C5 B4.
15|R R A4 B4.
16|R r G4 C4 F4.
17|R r F5+F4 B4+G4 A4+F4,F4+D4
18|F4 F4 C5 E5+B4 F4 G4
19|F4 E4+G3,D4+G3 C4,B3 C4 D4 A4+F4
20|G4,B4 F4 G4 F4 R
21|G4,B4 F4 G4 F4 R
23|R r G4+D4 A4+F4+C4 B4+F4
24|C5,F5 D5+B4+F4 B4+G4+D4 E5+C5+G4 C5+A4+F4 B4+F4+D4''')
P('Vn2b','Vn2',0,BB,'''24|A4+F4 r R R''')
P('Va','Va',0,BB,'''9|E4:d E4:d
10|Ab4+F4,C5+A4 Db5+A4 E5+B4,D5+A4 C5+A4 D5+B4 C5+A4
11|E4:d E4~ E4:e r:e
12|Gn4:d G4:d
13|F4,G4 A4,C5 B4,A4 G4,B4 A4,F4 G4.
14|R R A4 En4.
15|R R F4 F4.
16|R r C3 F3 G3.
17|R r F4 E4,D4 C4,B3
18|C4 D4 A4+F4 G4+G3 F3 G4+G3
19|F4 B4 A4,F4 F4 F4 C5
20|E5 F3 G3 F3 R
21|En5 F3 G3 F3 R
23|R r G3 A3 B3
24|C4,F4 D4 B3 E4 C4 B3''')
VC='''9|Gb2:h F2 G2 G2 Gb3
10|F3,E3 Db3 E3,F3 Ab3 B3 A3
11|Gb2:h F2 G2 Gb3:e r:e
12|B2:h An2 B2 B2 B3
13|A3,G3 F3 G3,A3 C4 D4 C4.
'''
LOW='''18|A2 B2 A2 G2 F2 G2
19|F2 G2 A2,B2 A2 B2 A2
20|G2 F2 G2 F2 R
21|C3 F2 G2 F2 R
23|R r B2 A2 G2
24|F2 B2 G3 C3 F3 B2'''
P('Vc','Vc',0,BB,VC+'''14|R R F3 G3.
15|R R D3 G3.
16|R r C2 F2 G2
17|R r F2 G2 A2,B2
'''+LOW)
P('Cb','Cb',-12,BB,VC+'''14|A3 B3 F3 G3 F3 G3.
15|D3 G3 D3 G3 D3 G3.
16|C3 F3 G3 R r
17|C3 F3 C3 F2 G2 A2,B2
'''+LOW)
PIZZ={'Vc':[(10,0,11,0),(16,0,17,3)],'Cb':[(10,0,11,0),(14,0,14,4),(15,0,15,4),(16,0,17,3)]}
T0=[0]
for m in METER: T0.append(T0[-1]+m)
def notes():
    """-> [(時刻,長さ,段,音色,実音,印,小節,拍)]"""
    out=[]
    for nm,(inst,tr,key,bars) in S.items():
        for b,txt in bars.items():
            x=Q(0); acc={}; tie={}
            def pitch(w):
                g=re.fullmatch(r'([A-G])([#bn]?)(-?\d)',w); assert g,(nm,b,w); l,a,o=g.groups(); o=int(o)
                if a: acc[l]=dict(zip('#bn',(1,-1,0)))[a]   # 小節の中では、同じ名前の音に続く（書き起こしの約束。音の高さが違ってもかける）
                return 12*(o+1)+ST[l]+acc.get(l,key.get(l,0))+tr
            for w in txt.split():
                t='~' in w; w=w.replace('~',''); st=w.endswith('.'); w=w.rstrip('.'); d=Q(1)
                if ':' in w: w,z=w.split(':'); d=LEN[z]
                if w=='R': x+=2; continue
                if w=='r': x+=d; continue
                G=w.split(','); d=d/len(G)
                for i,c in enumerate(G):
                    for q in c.split('+'):
                        k=pitch(q)
                        if k in tie: j=tie.pop(k); o=out[j]; out[j]=(o[0],o[1]+d)+o[2:]; 
                        else: out.append((T0[b-1]+x,d,nm,inst,k,('.' if st else '')+('(' if len(G)>1 and i==0 else ''),b,x)); j=len(out)-1
                        if t: tie[k]=j
                    x+=d
            assert x==METER[b-1],(nm,b,x)
    return sorted(out,key=lambda n:(n[0],n[2],n[4]))
def level(b,x,inst):
    x=float(x)
    if b<=8: return 90
    if b<=11: return 74
    if b==12: return 74+14*x/6
    if b==13: return 92
    if b==14: return 74
    if b==15: return 56
    if b==16: return 58-(x if x<3 else x-3)*5
    if b==17: return 74+16*min(1,x/3)
    return 92
def accent(b,x): return b in(19,20,24) or b==18 and x>=3 or b==21 and x<4 or b==23 and x>=3 or b==16 and x in(0,3)
BAL=dict(Picc=-14,Fl=-6,Ob=-6,Cl=-8,Fg=-4,Hn=0,Tp=2,Tb=2,Tu=-2,Vn1=0,Vn2=-3,Va=0,Vc=2,Cb=0)
if __name__=='__main__':
    U=480; N=[]; V=notes()
    for t,d,nm,i,k,m,b,x in V:
        a=accent(b,x) and x.denominator==1
        g=Q(1,2) if '.' in m else Q(1) if '(' in m else Q(9,10) if a else Q(24,25)
        N.append([round(t*U),round(d*g*U),i,k,max(24,min(118,round(level(b,x,i)+BAL[i]+(9 if a else 2 if x.denominator==1 else -2))))])
    N.sort(key=lambda q:(q[0],q[2],q[3]))
    me=[]
    for b,m in enumerate(METER):
        if not me or me[-1][1]!=2*m: me.append([T0[b]*U,2*m])
    e=T0[-1]; tempo=[[0,84]]+[[round((e-3+Q(i,2))*U),84-w] for i,w in enumerate((3,6,10,14,20,26))]
    prog=[]
    for p,L in PIZZ.items():
        for a,x,c,y in L: prog+=[[(T0[a-1]+x)*U,p,'pizz'],[(T0[c-1]+y)*U,p,'arco']]
    json_=dict(ppq=U,title='ムソルグスキー（ラヴェル編） 展覧会の絵 プロムナード',notes=N,tempo=tempo,meter=me,ctl=[],prog=sorted(prog),length=e*U)
    open(sys.argv[1],'wb').write(zlib.compress(json.dumps(json_,ensure_ascii=False,separators=(',',':')).encode(),9)); print('音',len(N),'拍',e)
