# 改訂版(#105370)を目で読んで書き起こしたピアノ。FIX[小節]={'R':[(時刻,長さ,音..,印)],'L':[..]} 実音。印: a=下から順に鳴らす
from fractions import Fraction as Q
import re
ST=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def P(s): m=re.fullmatch(r'([A-G])(bb|b|#|n)?(\d)',s); assert m,s; return 12*(int(m[3])+1)+ST[m[1]]+{'bb':-2,'b':-1,'#':1,'n':0,None:0}[m[2]]
def H(s,o=0): # "時刻/長さ:音+音 ..."  印は末尾 a / 時刻省略=前の続き
    r=[]; t=Q(0)
    for w in s.split():
        m=re.fullmatch(r'(?:@([\d/]+);)?([\d/]+):([^!]+?)(!a)?',w); assert m,w
        if m[1]: t=Q(m[1])
        d=Q(m[2])
        if m[3]!='r': r.append((t,d,sorted(P(x)+o for x in m[3].split('+')),m[4] and 'a' or ''))
        t+=d
    return r
FIX={}; ADD={}
def fx(b,R,L): FIX[b]={'R':H(R),'L':H(L)}
A=("1:F3+Ab3+Db4+F4 1:F4+Ab4+Db5+F5 1:F6+Ab6+Db7+F7","1:Db1+Ab1+Db2 1:Db3+Ab3+Db4 1:Db5+Ab5+Db6")
for b in(6,7,8,9,14,16): fx(b,*A)
for b in(10,11): fx(b,"1:Eb3+Gb3+Bb3+Eb4 1:Eb4+Gb4+Bb4+Eb5 1:Eb6+Gb6+Bb6+Eb7","1:Db1+Db2 1:Bb2+Eb3+Gb3+Bb3 1:Bb4+Eb5+Gb5+Bb5")
for b in(12,13): fx(b,"1:Ab3+C4+Eb4+Ab4 1:Ab4+C5+Eb5+Ab5 1:Ab6+C7+Eb7+Ab7","1:Db1+Ab1+Db2 1:Eb3+Ab3+C4+Eb4 1:Eb5+Ab5+C6+Eb6")
fx(15,"1:Eb3+Ab3+C4+Eb4 1:Ab5+C6+Eb6+Ab6 1:Ab4+C5+Eb5+Ab5","1:Ab1+Ab2 1:Eb4+Ab4+C5+Eb5 1:Eb3+Ab3+C4+Eb4")
fx(17,"1:F3+Ab3+Db4+F4 1:F4+Ab4+Db5+F5 1:F6+Ab6+Db7+F7","1:F1+F2 1:Db3+Ab3+Db4 1:Db5+Ab5+Db6")
fx(18,"1:Eb3+Bb3+Db4+Eb4 1:Eb4+Bb4+Db5+Eb5 1:Eb6+Bb6+Db7+Eb7","1:Gb1+Gb2 1:Bb2+Eb3+Gb3+Bb3 1:Bb4+Eb5+Gb5+Bb5")
fx(19,"1:Gb3+Bb3+C4+Gb4 1:Gb4+Bb4+Eb5+Gb5 1:Gb6+Bb6+Eb7+Gb7","1:Eb1+Eb2 1:C3+Gb3+Bb3+C4 1:C5+Gb5+Bb5+C6")
fx(20,"1:F5+A5+C6+F6!a 1:F5+Ab5+Bb5+F6!a 1:Eb5+G5+Bb5+Eb6!a","1:F3+C4+F4+A4!a 1:Bb3+D4+Ab4+Bb4!a 1:Eb3+Bb3+Eb4+G4!a")
fx(21,"1:Eb5+Gb5+Ab5+Eb6!a 1:Db5+F5+Ab5+Db6!a 1:Bb4+Db5+F5+Bb5!a","1:Ab3+C4+Eb4+Ab4!a 1:Db3+Ab3+Db4+F4!a 1:G2+Db3+F3+Bb3!a")
fx(22,"1:Ab4+Db5+F5+Ab5!a 1:Ab5+Db6+F6+Ab6!a 1:F5+Ab5+Db6+F6!a","1:Ab2+Db3+F3+Ab3!a 1:F4+Ab4+Db5+F5!a 1:Db4+F4+Ab4+Db5!a")
fx(23,"1:Eb5+G5+Bb5+Eb6!a 1:G4+Bb4+Eb5+G5!a 1:Gb4+Ab4+Eb5+Gb5!a","1:Bb3+Eb4+G4+Bb4!a 1:Eb3+G3+Bb3+Eb4!a 1:Ab2+Eb3+Ab3+C4!a")
fx(24,"1:F4+Ab4+Db5+F5!a","1:Db3+Ab3+Db4!a")
fx(37,"1/3:F5+Ab5+C6+F6 1/3:Db5+Db6 1/3:C5+C6 1/3:B4+B5 1/3:C5+C6 1/3:Ab4+Ab5 1/3:G4+G5 1/3:Ab4+Ab5 1/3:F4+F5 @1;1:F5+Ab5 @2;1:C5",
      "1/3:F3+Ab3+C4+F4 1/3:Db3+Db4 1/3:C3+C4 1/3:B2+B3 1/3:C3+C4 1/3:Ab2+Ab3 1/3:G2+G3 1/3:Ab2+Ab3 1/3:F2+F3 @1;1:F3+Ab3 @2;1:C3")
fx(38,"1/3:Db4+F4+Ab4+Db5 1/3:C4+C5 1/3:B3+B4 1/3:C4+C5 1/3:Ab3+Ab4 1/3:G3+G4 1/3:F3+F4 1/3:Db4 1/3:C4","1/3:Db2+F2+Ab2+Db3 1/3:C2+C3 1/3:B1+B2 1/3:C2+C3 1/3:Ab2 1/3:G2 1/3:F2 1/3:Db2+Db3 1/3:C2+C3")
fx(39,"1/2:B3 1/2:C4 @2;2:F3+Ab3+Bb3+F4","1/2:B1+B2 1/2:C2+C3 1/2:Ab1+Ab2+Ab3 1/2:G1+G2+G3 1/2:F1+F2 1/2:Eb1+Eb2")
fx(40,"@1;1/2:Ab4+Bb4+F5+Ab5!a 1/2:Bb3 1/2:Ab3 1/2:Gb3","1:D1+D2 1/2:D3+Ab3+Bb3+F4!a")
dim=lambda names,lo,n: None
def run(first,cls,n): # firstから、音の種類 cls（半音の集まり）を順に n 個のぼる
    k=P(first); o=[]
    while len(o)<n:
        if k%12 in cls: o.append(k)
        k+=1
    return o
def bar_run(b,L0,r0,l0,cls,n,topR,topL,tail):
    d=Q(1,2)/n; S={x%12 for x in map(P,cls.split())}
    R=[(Q(1,2)+i*d,d,[k],'') for i,k in enumerate(run(r0,S,n))]; L=[(Q(1,2)+i*d,d,[k],'') for i,k in enumerate(run(l0,S,n))]
    FIX[b]={'R':R+[(Q(1),Q(1,2),[P(topR)],'')]+[(Q(3,2)+i*Q(1,2),Q(1,2),[P(x)],'') for i,x in enumerate(tail.split())],'L':H('1/2:'+L0)+L+[(Q(1),Q(1,2),[P(topL)],'')]}
D1='D4 F4 Ab4 B4'; D2='G4 Bb4 Db5 E5'
bar_run(41,'D1+D2+Ab2+B2+F3','F3','Ab2',D1,14,'B6','D6','D4 B3 Bb3')
bar_run(42,'F1+F2+B2+D3+Ab3','Ab3','B2',D1,14,'D7','F6','F4 D4 Db4')
fx(43,"@1/2;1/2:D4+F4+B4+D5!a 1/2:F4+B4+D5+F5!a 1/2:B4+D5+F5+B5!a 1/2:D4+F4+B4+D5+F5+B5+D6!a 1/2:D4+F4+B4+F5+B5+D6+F6!a","1/2:Ab1+Ab2+D3+F3+B3 1/2:Ab2+D3+F3+B3!a 1/2:Ab2+D3+F3+B3!a 1/2:Ab2+D3+F3+B3!a 1/2:Ab3!a 1/2:Ab3!a")
bar_run(44,'G3+Db4+E4+Bb4','E3','G2',D2,16,'E7','G6','Db4 Bb3 Ab3'); FIX[44]['R']=H('1/2:E5+G5+Db6+E6')+FIX[44]['R']
bar_run(45,'E1+E2+Bb2+Db3+G3','G3','Bb2',D2,14,'Db7','E6','E4 Db4 C4')
bar_run(46,'G1+G2+Db3+E3+Bb3','Bb3','Db3',D2,14,'E7','G6','G4 E4 Db4')
fx(47,"1/2:Db4 1/2:E4+G4+Db5+E5!a 1/2:G4+Db5+E5+G5!a 1/2:Db5+E5+G5+Db6!a 1/2:E5+G5+Db6+E6!a 1/2:G5+Db6+E6+G6!a","1/2:Bb1+Bb2+E3+G3 1/2:Bb2+E3+G3+Db4!a 1/2:Bb2+E3+G3+Db4!a 1/2:Bb2+E3+G3+Db4!a 1/2:Bb3+E4+G4+Db5!a 1/2:Bb3+E4+G4+Db5!a")
# 48小節: 和音3つ（3つめはのばす）→ カデンツァ → 20連 → 締め。時刻は CAD の表で別に並べる
CAD0=dict(R=H("1/2:Db6+E6+G6+Db7!a 1/2:E6+G6+Db7+E7!a 1/2:G6+Db7+E7+G7!a"),L=H("1/2:Bb3+E4+G4+Db5!a 1/2:Bb4+E5+G5+Db6!a 1/2:Bb4+E5+G5+Db6!a"))
RU=[('E','Gb','G','Bb'),('Db','Eb','E','G'),('Bb','C','Db','E'),('G','Ab','Bb','Db')]; LD=[('G','Gb','E','Db'),('E','Eb','Db','Bb'),('Db','C','Bb','G'),('Bb','Ab','G','E')]
def cad():
    s=Q(1,6); R=[]; L=[]; o=7; lo=6
    for i in range(18):
        t=Q(i,2); a=RU[i%4]; c=LD[i%4]; q=i//4
        r0=P(a[0]+str({0:7,1:7,2:6,3:6}[i%4]-q)); up=[r0+(P(x+'4')-P(a[0]+'4'))%12 for x in a[:3]]; low=r0-(P(a[0]+'4')-P(a[3]+'4'))%12
        l0=P(c[0]+str({0:6,1:6,2:6,3:5}[i%4]-q)); dn=[l0-(P(c[0]+'4')-P(x+'4'))%12 for x in c[:3]]; ll=l0-(P(c[0]+'4')-P(c[3]+'4'))%12
        R+=[(t+j*s,s,[k],'') for j,k in enumerate(up)]+[(t,Q(1,2),[low],'')]; L+=[(t+j*s,s,[k],'') for j,k in enumerate(dn)]+[(t,Q(1,2),[ll],'')]
    return R,L
CAD1=cad()
CAD2=(H('1/2:Gb2+Eb3'),H('1/2:A1+Db2')) # ff の和音のあと20連
S3={P(x)%12 for x in('A4','Db4','Eb4','Gb4')}; CAD3=(run('A2',S3,20),run('Db2',S3,20),'A7','Db7'); CAD4=(H('1/2:A3 1/2:Gb3 1/2:E3'),H('1/2:A1+A2 1/2:Gb1+Gb2 1/2:E1+E2'))
fx(49,"@1;1/2:Db4+Gb4+A4+Db5+Gb5+A5!a 1/2:Db4 1/2:A3 1/2:Ab3","1/2:Eb1+Eb2+Eb3 @1;1/2:Eb3+A3!a 1/2:Db2+Db3 1/2:A1+A2 1/2:Ab1+Ab2")
fx(50,"@1;1/2:C5+Eb5+A5+C6!a 1/2:Eb4 1/2:C4 1/2:Bb3","1/2:Gb1+Gb2+Gb3 @1;1/2:G3+C4+Eb4+A4!a 1/2:Eb2+Eb3 1/2:C2+C3 1/2:Bb1+Bb2".replace('G3+C4','Gb3+C4'))
# 62〜77: 低音のオクターブ（ADDは、読み取りの小節頭の低音を置き換える）
for b in(62,63,64,65,66,67,69,77): ADD[b]=[(Q(0),Q(1,4),[P('Db1'),P('Db2')])]
ADD[70]=[(Q(0),Q(1,4),[P('F1'),P('F2')])]; ADD[75]=[(Q(0),Q(1,4),[P('Ab1'),P('Ab2')])]
T5=[(Q(3,8),Q(1,8)),(Q(1,2),Q(3,8)),(Q(7,8),Q(1,8)),(Q(1),Q(3,8)),(Q(11,8),Q(1,8)),(Q(3,2),Q(3,8)),(Q(15,8),Q(1,8)),(Q(2),Q(3,8)),(Q(19,8),Q(1,8)),(Q(5,2),Q(1,2))]
def five(s): # 5つの和音を、付点の形で2回ずつ
    return [(t,d,[P(x) for x in s.split()[i//2].split('+')],'') for i,(t,d) in enumerate(T5)]
LO=lambda *a:[(Q(0),Q(1,4),[P(x) for x in a],'')]
FIX[71]={'R':five('Db4+Eb4+Bb4+Db5 Eb4+Bb4+Db5+Eb5 Bb4+Db5+Eb5+Bb5 Db5+Eb5+Bb5+Db6 Eb5+Bb5+Db6+Eb6'),'L':LO('Gb1','Gb2')+five('Db3+Eb3+Gb3+Bb3 Eb3+Gb3+Bb3+Db4 Gb3+Bb3+Db4+Eb4 Db4+Eb4+Gb4+Bb4 Eb4+Gb4+Bb4+Db5')}
FIX[72]={'R':five('C4+Gb4+Bb4+C5 Gb4+Bb4+C5+Gb5 Bb4+C5+Gb5+Bb5 C5+Gb5+Bb5+C6 Gb5+Bb5+C6+Gb6'),'L':LO('Eb1','Eb2')+five('C3+Eb3+Gb3+Bb3 Eb3+Gb3+Bb3+C4 Bb3+C4+Eb4+Gb4 C4+Eb4+Gb4+Bb4 Eb4+Gb4+Bb4+C5')}
two=lambda *c:' '.join(f'@{2*i+0}/2;1/2:r @{8*i+3}/8;1/8:{x} 1/2:{x}' for i,x in enumerate(c))
lw=lambda *c:' '.join(f'1/2:{a} 1/2:{b}' for a,b in c)
fx(73,two('F5+A5+C6+F6','F5+Ab5+D6+F6','Eb5+G5+Bb5+Eb6'),lw(('F1+F2','A3+C4+F4+A4'),('Bb1+Bb2','Bb3+D4+Ab4+Bb4'),('Eb2+Eb3','G3+Bb3+Eb4+G4')))
fx(74,two('Eb5+Gb5+C6+Eb6','Db5+F5+Ab5+Db6','Bb4+Db5+F5+Bb5'),lw(('Ab1+Ab2','Ab3+C4+Gb4+Ab4'),('Db2+Db3','F3+Ab3+Db4+F4'),('G1+G2','G3+Bb3+Db4+F4')))
fx(76,"@3/8;1/8:Eb4+G4+Bb4+Eb5+G5+Bb5+Eb6 3/8:Eb4+G4+Bb4+Eb5+G5+Bb5+Eb6 1/8:Eb4+G4+Bb4+Eb5+G5+Bb5 3/8:Eb4+G4+Bb4+Eb5+G5+Bb5 1/8:G4+Bb4+Eb5+G5 1/2:G4+Bb4+Eb5+G5 @19/8;1/8:Gb4+Ab4+Eb5+Gb5 1/2:Gb4+Ab4+Eb5+Gb5",
      "1/4:Eb1+Eb2 @3/8;1/8:Bb3 3/8:Bb3 1/8:G3+Bb3 3/8:G3+Bb3 1/8:Eb3+G3+Bb3+Eb4 1/2:Eb3+G3+Bb3+Eb4 1/2:Ab1+Ab2 1/2:Gb3+Ab3+C4+Eb4")
fx(78,"@1/3;1/3:D6+Ab6+D7 1/3:B5+B6 1/3:Ab5+B5+Ab6 1/3:Ab5+F6 1/3:F5+B5 1/3:B4+Ab5 1/3:Ab4+F5 1/3:D4+Ab4+B4","@1/3;1/3:Ab5+B5 1/3:F5+Ab5 1/3:B4+F5 1/3:Ab4+F5 1/3:F4+B4 1/3:B3+Ab4 1/3:Ab3+F4 1/3:D3+Ab3+B3")
fx(80,"@1/3;1/3:C6+Gb6+C7 1/3:A5+A6 1/3:Gb5+C6+Gb6 1/3:Gb5+Eb6 1/3:Eb5+C6 1/3:C5+Gb5 1/3:Gb4+Eb5 1/3:Eb4+Gb4+C5","@1/3;1/3:Gb5+A5 1/3:C5+Gb5 1/3:C5+Eb5 1/3:Gb4+Eb5 1/3:Eb4+C5 1/3:Gb3+C4 1/3:Gb3+Eb4 1/3:Eb3+Gb3+C4".replace('1/3:Gb3+C4 1/3:Gb3+Eb4','1/3:Gb4+C4 1/3:Gb3+Eb4'))
# ---- 118〜266小節
def oc(s): # 1つの音をオクターブで重ねる: "C5" → C5+C6
    return s+'+'+re.sub(r'\d$',lambda m:str(int(m[0])+1),s)
def ocs(d,s,t0='0'): return f'@{t0};'+' '.join(f'{d}:'+(x if x=='r' else oc(x)) for x in s.split())
def sx(*g,d='1/4'): # 4つずつの組（1拍）。先頭からの続き
    return ' '.join(f'{d}:{x}' for w in g for x in w.split())
def tr2(*c): return ' '.join(f'1/3:{a} 1/3:{b} 1/3:r' for a,b in c) # 3連の最初の2つ
def mel(*b): # 1拍ずつ "旋律音/長さ 16分3つ" 旋律は拍頭、伴奏は1/4から
    o=[]
    for i,w in enumerate(b):
        for x in w.split('|'):
            x=x.strip()
            if not x: continue
            m=re.fullmatch(r'(\S+)=([\d/]+)',x)
            if m: o.append(f'@{i};{m[2]}:{m[1]}')
            else:
                y=x.split(); o.append(f'@{4*i+4-len(y)}/4;'+' '.join('1/4:'+z for z in y))
    return ' '.join(o)
fx(118,tr2(('Bb4+Bb5','C5+C6'),('Db5+Db6','C5+C6'),('Eb5+Eb6','Db5+Db6'),('C5+C6','Bb4+Bb5')),tr2(('Bb3','C4'),('Db4','C4'),('Eb4','Db4'),('C4','Bb3')))
fx(122,tr2(('G4+G5','Ab4+Ab5'),('Db5+Db6','Ab4+Ab5'),('Gb4+Gb5','F4+F5'),('Eb4+Eb5','Db4+Db5')),tr2(('G3','Ab3'),('Db4','Ab3'),('Gb3','F3'),('Eb3','Db3')))
fx(130,"1/3:B5 1/3:C6 @1;1/3:B4 1/3:C5+C6 @2;1/3:B4 1/3:C5 @3;1/3:B3 1/3:C4+C5","")
fx(131,"1/3:B3 1/3:C4","@1;1/3:B2 1/3:C3+C4 @2;1/3:B2 1/3:C3 @3;1/3:B1 1/3:C2+C3")
fx(132,"",tr2(('B1','C2'),('B1','C2'),('D#2','E2'),('F#2','G2')))
fx(133,"",tr2(('B2','C3'),('D#3','E3'),('F#3','G3'),('B3','C4')))
for b in(139,141): fx(b,"@1;"+sx('A4 G4 F5+G5 G4')+" @3;"+sx('F#5 G5 F6+G6 G5'),sx('D3 F3 G3 D4')+" @2;"+sx('D4 F4 G4 D5'))
def st(o,first): # 142〜144
    R=f"@1;{sx('F#%d G%d C%d+E%d+G%d G%d'%(o,o,o+1,o+1,o+1,o))} @5/2;{sx('G%d+C%d+E%d E%d'%(o,o+1,o+1,o))} @7/2;{sx('E%d+G%d+C%d C%d'%(o,o,o+1,o))}"
    p=o-1
    L=f"{sx(first)} @2;{sx('F#%d+E%d G%d+C%d'%(p,o,p,o))} @3;{sx('D#%d+C%d E%d+G%d'%(p,o,p,p))}"
    return R,L
fx(142,*st(6,'C5 E5 G5 C6')); fx(143,*st(5,'G4 C5 E5 F5')); fx(144,*st(4,'G3 C4 E4 F4'))
fx(145,"@1/2;1/4:C4+E4+G4 1/4:G3 @3/2;1/4:G3+C4+E4 1/4:E3 @5/2;1/4:E3+G3+C4 1/4:C3 @7/2;1/4:C3+E3+G3 1/4:G2","1/4:B2+G3 1/4:C3+E3 @1;1/4:F#2+E3 1/4:G2+C3 @2;1/4:D#2+C3 1/4:E2+G2 @3;1/4:B1+G2 1/4:C2+E2")
W=('E3+A3+Eb4+E4','F3+A3+Eb4+F4'); V=('Gb3+A3+Eb4+Gb4','F3+A3+Eb4+F4'); X='F2+A2+Eb3'
up=lambda s:re.sub(r'\d',lambda m:str(int(m[0])+2),s)
fx(155,tr2(tuple(map(up,W)),tuple(map(up,V))),tr2(*[(up(X),up(X))]*2))
fx(156,tr2(W,V,W,V),tr2(*[(X,X)]*4))
fx(157,tr2(W,W,*[('F3+A3+B3','F3+A3+C4')]*2),tr2((X,X),(X,X),*[('F2+A2+B2','F2+A2+C3')]*2))
def alt(low,b,o): # 左が拍頭、右が16分遅れて上のオクターブ
    s=low.split(); fx(b,' '.join(f'@{2*i+1}/4;1/4:{o(x)}' for i,x in enumerate(s)),' '.join(f'@{i}/2;1/4:{x}' for i,x in enumerate(s)))
u1=lambda x:re.sub(r'\d',lambda m:str(int(m[0])+1),x)
alt('E1 F1 E1 F1 G#1 A1 G#1 A1',160,u1)
for b in(180,182):
    lo='A0+A1 Bb0+Bb1 E1 F1 '*2 if b==180 else 'A1 Bb1 E1 F1 '*2
    alt(lo,b,lambda x:u1(x.split('+')[-1]))
alt('A0+A1 Bb0+Bb1 E1 F1 '*2,178,lambda x:u1(x.split('+')[-1])); alt('Gb1 F1 '*4,183,u1)
for b in(179,181): fx(b,'1/2:Bb2','1/2:Bb0+Bb1')
fx(184,'1/2:Bb2','1/2:Bb1')
fx(194,"@0;2:Bb4+Db5 @0;1:Ab4+Ab5 1:G4+G5 @2;1:G4+Bb4+Eb5+Bb5!a 1:Ab4+Bb4+F5+Ab5","2:F3+Bb3+Db4+F4 @2;2:Eb3 @2;1:Bb3+Eb4 1:Bb3+D4")
fx(203,"@0;2:Gb3 3:Eb4 1:D4 @2;2:F3".replace('@0;2:Gb3 3:Eb4 1:D4','@0;2:Gb3 @0;3:Eb4 1:D4'),"@0;2:G2+D3 @0;1:A3 1:C4 @2;2:G3 @2;1:A#3 1:B3")
for b,x in((220,'F2'),(228,'F2')): fx(b,mel('Ab5=1|Db5 Bb4 Ab4','G5=1','Bb5=1|Db5 Bb4 Ab4','Ab5=1'),f"1/2:{x} @5/4;1/4:F4 1/4:Db4 1/4:Bb3 @2;1/2:E3 @13/4;1/4:E4 1/4:Db4 1/4:Bb3")
for b in(221,229): fx(b,mel('G5=1|Db5 Bb4 G4','F5=1|Db5 Bb4 F4','Eb5=1|A4 Gb4 Eb4','Bb4=1|Eb4 D4 Db4 Bb3'),"1/2:Eb3 1/4:Bb3 1/4:Eb4 1/2:F3 1/4:Bb3 1/4:Db4 1/2:Gb3 1/4:A3 1/4:C4 1/2:G2 1/2:Eb3")
fx(222,"1:C5 @1;1:C5 @5/4;1/4:C4 1/4:Eb4 1/4:Ab4 @2;2:F5 @13/4;1/4:F4 1/4:A4 1/4:Db5","1/4:Ab2 1/4:Eb3 1/4:Ab3 1/4:Eb4 @2;"+sx('Db3 F3 A3 C4 Db4'))
fx(225,"1:C5 @1;2:A4 @3;1/2:Bb4 @5/4;"+sx('C4 D4 Eb4 Gb4 Eb4 D4 C4')+" @7/2;1/4:D4 1/4:Eb4",sx('Eb2 C3 Eb3 F#3 A3')+" @3;1/2:Eb3+Db4 @3;1/4:G3 1/4:Bb3")
fx(230,mel('C5=1|Ab4 Eb4 C4','C5=1|Ab4 F4 D4','G5=1|Eb5 C5 G4','Eb5=1|C5 G4 Eb4'),"1/2:Ab2 1/2:Ab3 1/2:F2 1/2:D3 1:G2+C3+Eb3+G3!a 1:A3")
for b in(231,233): fx(b,mel('D5=1|D4 Eb4 G4','C5=1|Eb5 G5 C6','D6 B5 F5','B4 F5 B5 D6'),"1:B3 1:C4 1:G3+D4+F4+Ab4 1:G4")
fx(232,sx('D7 B6 F6 D6 D6 B5 F5 B4')+' '+mel('','','G5=1|Eb5 C5 G4','Eb5=1|C5 G4 Eb4'),"1:F#4 1:G4 1:G2+C3+Eb3+G3 1:A3")
fx(234,sx('D7 B6 F6 D6 D6 B5 F5 B4')+' '+mel('','','G4=1|G5 Eb5 C5','Eb4=1|Eb5 C5 G4'),"1:F#4 1:G4 @2;2:G1 @2;1:G2 1:A2")
def dn(b,g,L): # 旋律（拍頭・4分）＋上の3つ
    fx(b,mel(*[f'{x.split()[0]}=1|'+' '.join(x.split()[1:]) for x in g]),L)
dn(235,('D4 D5 G4 Eb4','C4 C5 G4 Eb4','C5 C6 Ab5 F5','Ab4 Ab5 F5 C5'),"@0;2:G1 @0;1:B2 1:C3 @2;2:F2+Ab2 @2;1:C3 1:D3")
dn(236,('G4 G5 C5 Ab4','F4 F5 C5 Ab4','F5 F6 Db6 Bb5','Db5 Db6 Bb5 F5'),"@0;2:F2+Ab2+C3 @0;1:E3 1:F3 @2;2:Db3+F3 @2;1:G3 1:Ab3")
dn(237,('C5 C6 F5 Db5','Bb4 Bb5 F5 Db5','Ab5 Ab6 Eb6 C6','Eb5 Eb6 C6 Ab5'),"@0;2:Db3+F3 @0;1:A3 1:Bb3 @2;2:F3+Ab3 @2;1:B3 1:C4")
dn(238,('D5 D6 Ab5 F#5','C5 C6 Ab5 F#5','B4 B5 Ab5 F#5','C5 C6 Ab5 F#5'),"@0;2:Ab3+C4 @0;1:D4 1:Eb4 @2;2:F#4+Ab4 @2;1:D5 1:Eb5")
dn(239,('B3 B4 Ab4 F#4','C4 C5 Ab4 F#4','B2 B3 Ab3 F#3','C3 C4 Ab3 F#3'),"@0;2:F#3+Ab3 @0;1:D4 1:Eb4 @2;2:F#2+Ab2 @2;1:D3 1:Eb3")
def ch(b,R,L,r0=0,l0='1/4',pre=('','')): # 右=8分ごと 左=16分遅れ
    R=R.split(); L=L.split(); l0=Q(l0)
    FIX[b]={'R':H(pre[0])+[(Q(r0)+Q(i,2),Q(1,4),sorted(P(y) for y in x.split('+')),'') for i,x in enumerate(R)],'L':H(pre[1])+[(l0+Q(i,2),Q(1,4),sorted(P(y) for y in x.split('+')),'') for i,x in enumerate(L)]}
ch(240,'C3+Eb3+G3 D3+Eb3+G3 Eb3+G3+C4 F3+G3+C4 G3+C4+Eb4 Ab3+C4+Eb4','Eb2+G2+B2 Eb2+G2+B2 Eb2+G2+C3 G2+C3+D3 G2+C3+Eb3 C3+Eb3+F#3 C3+Eb3+G3',1,'3/4',('1/2:C3+Eb3+G3','1/2:G1+C2+Eb2+G2'))
ch(241,'C4+Eb4+G4 D4+Eb4+G4 G3+C4+Eb4 Ab3+C4+Eb4 C4+Eb4+G4 D4+Eb4+G4 Eb4+G4+C5 F4+G4+C5','Eb3+G3+B3 Eb3+G3+C4 C3+Eb3+F#3 C3+Eb3+G3 Eb3+G3+B3 Eb3+G3+C4 G3+C4+D4 G3+C4+Eb4')
ch(242,'G4+C5+Eb5 Ab4+C5+Eb5 Eb4+G4+C5 F4+G4+C5 G4+C5+Eb5 Ab4+C5+Eb5 C5+Eb5+G5 D5+Eb5+G5','C4+Eb4+F#4 C4+Eb4+G4 G3+C4+D4 G3+C4+Eb4 C4+Eb4+F#4 C4+Eb4+G4 Eb4+G4+B4 Eb4+G4+C5')
ch(243,'Eb5+G5+C6 F5+G5+C6 C5+Eb5+G5 D5+Eb5+G5 Eb5+G5+C6 F5+G5+C6 G5+C6+Eb6 Ab5+C6+Eb6','G4+C5+D5 G4+C5+Eb5 Eb4+G4+B4 Eb4+G4+C5 G4+C5+D5 G4+C5+Eb5 C5+Eb5+F#5 C5+Eb5+G5')
for b,(a,e,c) in{244:('G','Eb','C'),245:('Ab','Eb','C'),246:('A','E','C#')}.items():
    fx(b,f"1/3:{c}6+{e}6+{a}6 1/3:{a}5 1/3:{c}5+{e}5+{a}5 1/3:{a}4 @2;1/3:{c}4+{e}4+{a}4 1/3:{a}3",f"@4/3;1/3:{c}4+{e}4 1/3:G3 @8/3;1/3:{c}3+{e}3 1/2:G2")
def q3(b,*g): # 1拍=3連: 和音 単音 左の和音
    fx(b,' '.join(f'@{i};1/3:{x.split()[0]} 1/3:{x.split()[1]}' for i,x in enumerate(g)),' '.join(f'@{3*i+2}/3;1/3:{x.split()[2]}' for i,x in enumerate(g)))
q3(247,'D6+F6+Bb6 Bb5 D4+F4','D5+F5+Bb5 Bb4 D4+F4','D6+F6+B6 B5 D4+F4','D5+F5+B5 B4 D4+F4')
q3(248,'Eb6+F#6+C7 C6 Eb5+F#5','Eb5+F#5+C6 C5 Eb4+F#4','E6+G6+C#7 C#6 E5+G5','E5+G5+C#6 C#5 E4+G4')
q3(249,'F6+G#6+D7 D6 F5+G#5','F5+G#5+D6 D5 F4+G#4','F#6+A6+Eb7 Eb6 F#5+A5','F#5+A5+Eb6 Eb5 F#4+A4')
q3(250,'G6+Bb6+E7 E6 G5+Bb5','G#6+B6+F7 F6 G#5+B5','A6+C7+F#7 F#6 A5+C6','B6+D7+G7 G6 B5+D6')
def uo(b,s): # 両手オクターブの3連。右のオクターブ下が左
    dw=lambda x,k:re.sub(r'\d$',lambda m:str(int(m[0])-k),x)
    s=s.split(); fx(b,ocs('1/3',' '.join(s)),ocs('1/3',' '.join('r' if x=='r' else dw(x,2) for x in s)))
uo(252,'D5 F4 G4 Ab4 D4 Eb4 F4 F3 Ab3 B3 D4 F4'); uo(254,'Eb5 F#4 G#4 A4 Eb4 F4 F#4 F#3 A3 C4 Eb4 F#4')
uo(255,'r F4 G#4 B4 D5 F5 r Ab4 B4 Db5 F5 Ab5'); uo(256,'r Ab4 C5 F5 Ab5 C6 r Ab4 D5 F5 Ab5 D6'); uo(257,'r C5 D5 F#5 C6 D6 Eb6 D6 C6 Ab5 G5 F5')
fx(258,ocs('1/3','Eb5 D5 C5 Ab4 G4 F4')+' '+ocs('1/2','Eb4 D4 C4 Ab3','2'),ocs('1/3','Eb3 D3 C3 Ab2 G2 F2')+' '+ocs('1/2','Eb2 D2 C2 Ab1','2'))
fx(260,"2/3:D4+D5 2/3:Eb4+Eb5 2/3:G4+G5 1:Bb4+Bb5 1:Ab4+Ab5 @2;2:C5+Eb5","@2;2:G3+C4+Eb4+G4")
fx(261,"2:G4+D5+F5+G5!a 2:Ab4+D5+F5+Ab5!a","2:G2+D3+F3+B3+F4!a 2:G2+D3+F3+B3+F4!a"); fx(262,"2:A4+D5+F5+A5!a 2:B4+D5+F5+B5!a","2:G2+D3+F3+B3+F4!a 2:G2+D3+F3+B3+F4!a")
ADD[263]=[(Q(0),Q(2,3),[P('C1'),P('C2')])]
# ---- 281〜389小節
fx(285,sx('A6 E6 C6 A5 E5 C5 A4 E4 C4 E4 A4 C5'.replace('A','Ab').replace('E','Eb'))+' @3;'+sx('Eb5 Ab5 C6 Eb6 Ab6',d='1/5'),sx('C6 Ab5 Eb5 C5 Ab4 Eb4 C4 Ab3 Eb3 Ab3 C4 Eb4')+' @3;'+sx('Ab4 C5 Eb5 Ab5 C6',d='1/5'))
fx(281,sx('B5+D6 G#5 E5 D5')+' @2;'+sx('B5+D6 G#5 E5 B4'),'@1;'+sx('B4 G#4 E4 D4')+' @3;'+sx('G#4 E4 D4 B3'))
FIX[283]=FIX[281]
for b in(350,351): fx(b,ocs('1/2','C6 Bb5 Ab5 G5 Ab5 G5 F5 Eb5'),ocs('1/2','C4 Bb3 Ab3 G3 Ab3 G3 F3 Eb3'))
fx(353,ocs('1/2','Ab5 G5 E5 D5 E5 Eb5 B4 A4'),ocs('1/2','Ab3 G3 E3 D3 E3 Eb3 B2 A2'))
fx(356,"2/3:Ab3+Ab4 2/3:G3+G4 2/3:Eb3+Eb4 2/3:B3 2/3:Bb3 2/3:G3","2/3:Ab1+Ab2 2/3:G1+G2 2/3:Eb2 2/3:B1+B2 2/3:Bb1+Bb2 2/3:G1+G2")
fx(361,"@1;2:A5 1:Bb5 @1;3:G5","1:Eb2 3:Eb4+Db5")
fx(375,"@2/3;2/3:C5+G5+C6 2/3:D5+G5+D6 4/3:Eb5+G5+C6+Eb6 2/3:D5+D6","4/3:F3+G3+C4+F4 1:Eb3+G3+C4+Eb4")
fx(376,"1:C#5+G5+Bb5+C#6 3:G4+C#5+G5","2/3:D2+D3 2/3:G3+G4 2/3:A3+A4 4/3:Bb3+Bb4 2/3:A3+A4")
for b in(377,379): fx(b,"@2/3;2/3:C#5+G5+Bb5+C#6 2/3:D5+G5+Bb5+D6 4/3:G5+Bb5+G6 2/3:F5+Bb5+F6","1:G3+G4 1:F3+G3+F4 1:Eb3+G3+Eb4 1:D3+G3+D4")
fx(378,"1:Eb5+G5+Bb5+Eb6 1:D5+G5+Bb5+D6 2/3:D4+D5 2/3:Bb4 2/3:A4","2/3:D2+D3 2/3:C#3+C#4 2/3:D3+D4 @8/3;2/3:Bb3 2/3:A3")
fx(381,"2/3:Bb5+Bb6 2/3:F#5+Bb5+F#6 2/3:G5+Bb5+G6 @8/3;4/3:G5 @8/3;2/3:C#5+C#6 2/3:D5+D6","1:Eb4+G4+Eb5 1:D4+G4+D5 1:Bb3+Bb4 1:A3+A4")
fx(383,"2/3:Bb4+Bb5 2/3:F#4+Bb4+F#5 2/3:G4+Bb4+G5 @8/3;4/3:G4 @8/3;2/3:C#4+C#5 2/3:D4+D5","1:Eb3+G3+Eb4 1:D3+G3+D4 1:Bb2+Bb3 1:A2+A3")
for b in(386,387): fx(b,"2:G4+Bb4 @0;2/3:E4+E5 2/3:D4+D5 2/3:Eb4+Eb5","1:G2+Bb2+G3 1:C#2+C#3")
# ---- 419〜445小節
fx(419,"@1;1/3:G#3 1/3:C#4 1/3:G#4 @3;1/3:G#5 1/3:C#6 1/3:G#6","1/3:C#2 1/3:G#2 1/3:C#3 @2;1/3:C#4 1/3:G#4 1/3:C#5")
fx(425,"@1;1/3:C4 1/3:Db4 1/3:C4 @1;1/2:Bb3 @3;1/3:Db3 1/3:B2 1/3:C3 @3;1/2:Ab2","1/3:Bb4 1/3:Ab4 1/3:G4 @0;1/2:C5 @2;1/3:B3 1/3:C4 1/3:Db4 @2;1/2:F3+Ab3")
fx(427,"@1;1/3:D4 1/3:Eb4 1/3:D4 @1;1/2:C4 @3;1/3:Eb3 1/3:C#3 1/3:D3 @3;1/2:Bb2","1/3:C5 1/3:Bb4 1/3:A4 @0;1/2:D5 @2;1/3:C#4 1/3:D4 1/3:Eb4 @2;1/2:G3+Bb3")
def r3(b,s,L): # 1拍 = 16分休み＋16分3つ
    fx(b,' '.join(f'@{4*i+1}/4;'+' '.join('1/4:'+y for y in x.split()) for i,x in enumerate(s)),L)
def hh(a,t,u,c,v,w): return f"@0;1:{a} @1;1:{t} @1;1/2:{u} @2;1:{c} @3;1:{v} @3;1/2:{w}".replace(',',' 1/2:')
r3(428,('Eb4 Eb5 Bb4','Eb5 Bb5+Eb6 Eb5','Ab4 Ab5 Eb5','Ab5 Eb6+Ab6 Ab5'),hh('Db3+Eb3+Db4','Db4+Eb4','Ab4,G4','C3+Eb3+C4','C4+Eb4','G4,Ab4'))
r3(429,('F4 F5 C5','F5 C6+F6 F5','Bb4 Bb5 F5','Bb5 F6+Bb6 Bb5'),hh('Eb3+F3+Eb4','Eb4+F4','Bb4,A4','Db3+F3+Db4','Db4+F4','Ab4,Bb4'))
r3(432,('F#4 F#5 C#5','F#5 C#6+F#6 F#5','B4 B5 F#5','B5 F#6+B6 B5'),hh('E3+F#3+E4','E4+F#4','B4,A#4','D#3+F#3+D#4','D#4+F#4','A#4,B4'))
r3(433,('G4 G5 D5','G5 D6+G6 G5','C5 C6 G5','C6 G6+C7 C6'),hh('F3+G3+F4','F4+G4','C5,B4','E3+G3+E4','E4+G4','B4,C5'))
def o2(b,a,x,c,y,L): # 8分休み＋16分2つ。2・4拍めは1オクターブ上
    f=lambda n,k:re.sub(r'\d$',lambda m:str(int(m[0])+k),n)
    fx(b,' '.join(f'@{2*i+1}/2;1/4:{f(p,k)}+{f(p,k+1)} 1/4:{f(q,k)}' for i,(p,q,k) in enumerate(((a,x,0),(a,x,1),(c,y,0),(c,y,1)))),' '.join(f'@{i};1/2:{z}' for i,z in enumerate(L.split())))
o2(430,'A#4','F#5','B4','F#5','F#3+A#3+F#4 F#4+F#5 F#3+B3+F#4 F#4+F#5')
o2(431,'B4','G5','C5','G5','G3+B3+G4 G4+G5 G3+C4+G4 G4+G5')
o2(434,'C#5','A5','D5','A5','A3+C#4+A4 A4+A5 A3+D4+A4 A4+A5')
o2(435,'D5','Bb5','Eb5','Bb5','Bb3+D4+Bb4 Bb4+Bb5 Bb3+Eb4+Bb4 Bb4+Bb5')
for b,x,L in((436,'E','Gb4+Bb4+Db5+Gb5 Gb3+Bb3+Db4+Gb4 Gb2+Bb2+Db3+Gb3'),(437,'F','F4+Bb4+Db5+F5 F3+Bb3+Db4+F4 F2+Bb2+Db3+F3')):
    q=lambda o:f"1/4:Bb{o} 1/4:Db{o+1} 1/4:{x}{o+1} 1/4:Bb{o+1}+{x}{o+2} 1/4:{x}{o+1} 1/4:Bb{o}+{x}{o+1} 1/4:{x}{o}"
    fx(b,f"@1/4;{q(5)} @9/4;{q(4)}",' '.join(f'@{i};1/2:{z}' for i,z in enumerate(L.split())))
def r4(b,R,L): r3(b,[f"{x.split()[0]} {x.split()[1]} {x.split()[0]}" for x in R],' '.join(f'@{i};1/2:{z}' for i,z in enumerate(L.split())))
r4(438,('F6 Bb6+Db7+F7','Db6 F6+Bb6+Db7','Bb5 Db6+F6+Bb6','F5 Bb5+Db6+F6'),'Db5+F5+Bb5+Db6 Bb4+Db5+F5+Bb5 F4+Bb4+Db5+F5 Db4+F4+Bb4+Db5')
r4(439,('Db5 F5+Bb5+Db6','Bb4 Db5+F5+Bb5','F4 Bb4+Db5+F5','Db4 F4+Bb4+Db5'),'Bb3+Db4+F4+Bb4 F3+Bb3+Db4+F4 Db3+F3+Bb3+Db4 Bb2+Db3+F3+Bb3')
r4(440,('Bb3 Db4+F4+Bb4','F3 Bb3+Db4+F4','Db3 F3+Bb3+Db4','Bb2 Db3+F3'),'F2+Bb2+Db3+F3 Db2+F2+Bb2+Db3 Bb1+Db2+F2+Bb2 F1+Bb1+Db2+F2')
r4(441,('Bb2 Db3+E3','Bb2 Db3+F3')*2,'Gb1+Bb1+Db2+Gb2 F1+Bb1+Db2+F2 '*2)
r4(442,('E2 Bb2+C3','F2 Bb2+Db3')*2,'Gb1+Bb1+C2 F1+Bb1+Db2 '*2)
alt('G#1 A1 G#1 A1 B1 C2 B1 C2',445,lambda x:u1(x)+'+'+u1(u1(x)))
# ---- 467〜537小節
alt('B1 C2 F#1 G1 B1 C2 F#1 G1',467,u1); alt('B1 C2 Ab1 G1 B1 C2 Ab1 G1',469,u1); alt('Ab1 G1 '*4,470,u1)
def s4(t,x): # 拍 t から16分を順に。r は休み
    return ' '.join(f'@{Q(t)+Q(i,4)};1/4:{n}' for i,n in enumerate(x.split()) if n!='r')
def mm(x): # 'C5=1 …' 旋律
    t=Q(0); o=[]
    for y in x.split():
        n,d=y.split('='); d=Q(d); 
        if n!='r': o.append(f'@{t};{d}:{n}')
        t+=d
    return ' '.join(o)
def bb(b,m,R,L): # 旋律, 右の16分(拍ごと | 区切り), 左(mm の形 と 16分を / で)
    r=mm(m)+' '+' '.join(s4(i,x) for i,x in enumerate(R.split('|')) if x.strip())
    g=re.match(r'((?:[^\s=|]+=\d+(?:/2)?(?: |$|(?=/)))*)/?(.*)$',L); a,c=g[1],g[2]; l=mm(a)+' '+' '.join(s4(i,x) for i,x in enumerate(c.split('|')) if x.strip())
    fx(b,r,l)
for b in(492,500): bb(b,'Eb5=1 B4=2 C5=1','r C5 G4 Eb4|r G4 Eb4 D4| |r G4 Eb4 C4','Bb2=1 r=2 Bb2=1/2/||C4 G3 Eb3 C3|')
for b in(493,501): bb(b,'G5=1 D5=2 Eb5=1','r Eb5 C5 G4|r C5 G4 Eb4| |r C5 G4 Eb4','A2=1 r=2 A2=1/||C4 G3 Eb3 C3|')
bb(494,'Bb5=1 A5=1 C6=1 Bb5=1','r Eb5 C5 Bb4||r Eb5 C5 Bb4|','G2=1/2 r=3/2 Gb3=1/2/|r G4 Eb4 C4||r Gb4 Eb4 C4')
bb(495,'A5=1 G5=1 F5=1 C5=1','r Eb5 C5 A4|r Eb5 C5 G4|r B4 Ab4 F4|r E4 Eb4 C4','F3=1/2 r=1/2 G3=1/2 r=1/2 Ab3=1/2 r=1/2 A2=1/2 F3=1/2/r r C4 F4|r r C4 Eb4|r r B3 D4|')
bb(496,'D5=1 D5=1 G5=2','|r D4 F4 Bb4||r G4 B4 Eb5','r=1/Bb2 F3 Bb3 F4||Eb3 G3 B3 D4|Eb4')
bb(497,'G5=1 D5=1 G5=1 A4=1','r Eb5 B4 G4|r B4 G4 D4|r Eb5 C5 G4|r G4 Eb4 A3','r=1 G3+B3+D4=1/2 r=1/2 Eb3+G3+C4=1/2 r=1/2 Eb3=1')
bb(498,'D5=1 Bb4=1 F#4=1 G4=1','r Bb4 F#4 D4|r F#4 D4 C4|r D4 C4 F#3|r D4 G4 Bb4','D3=1 E3=1 G2+D3+A3=1 Bb3=1')
fx(499,mm('D5=1 B4=2 C5=1/2')+' '+s4(1,'r D4 E4 F4 Ab4 F4 E4 D4')+' @3;1/2:Eb4 '+s4(3,'r r E4 F4'),'1/2:F2 '+s4(0,'r D3 F3 Ab3 B3')+' @3;1/2:F3 '+s4(3,'A3 C4'))
bb(502,'A4=0 Bb4+Bb5=1 A4+A5=1 D5+D6=1 C5+C6=1'.replace('A4=0 ',''),'r r Eb5 C5||r r A5 D5|','G2=1/2 r=3/2 F#2+F#3=1/2/|r G4 Eb4 C4||r D4 A3 F#3')
bb(503,'r=1','Bb4+Bb5 G5 D5 Bb4|F#4+F#5 D5 A4 F#4|G4+G5 Eb5 D5 G4|D4+D5 Ab4 G4 D4','G3=1/2 G2+D3=1/2 A3=1/2 A2+D3=1/2 Bb3=1/2 Bb2+D3=1/2 B3=1/2 B2+D3=1/2')
bb(504,'Eb4+G4+Eb5=1 Eb5=1 A4+C5+A5=1 G5=1','|r G4 C5 Eb5||G4 C5 Eb5 G5','C3=1 Eb4=1/2 r=1/2 Bb2=1 C4+Eb4=1/2/r Eb3 G3 C4||r C3 Eb3 Bb3')
def w5(b,h,L): bb(b,h+'=1/2','F4 r r A4|C5 F5 A5 C6|F6 C#6 A5 F5|F5 C#5 A4 F4','r=1/'+L+'|C4 F4 A4 r|F5 C#5 A4 F4|F4 C#4 A3 F3')
w5(505,'C5+F5','A2 C3 F3 A3'); w5(507,'Eb5+F5','C3 Eb3 F3 A3')
bb(506,'D5+F5=1 F5=1 A4+D5+A5=1 G5=1','|F4 Bb4 D5 F5||G4 D5 F5 G5','r=1 D4=1/2 r=3/2 D4+F4=1/2/Bb2 D3 F3 Bb3||B2 D3 G3 B3|')
for b,x,y,l,m in((508,'F4+F5 D5 Bb4 F4','G4+G5 F5 D5 G4','Bb2 F3 Bb3 D4','B2 F3 G3 D4'),(509,'G4+G5 E5 C5 G4','A4+A5 G5 E5 A4','C3 G3 C4 E4','C#3 G3 A3 E4'),
 (510,'A4+A5 F5 D5 A4','Bb4+Bb5 Ab5 F5 Bb4','D3 A3 D4 F4','D3 Ab3 Bb3 F4'),(511,'Bb4+Bb5 G5 Eb5 Bb4','C5+C6 Bb5 G5 C5','Eb3 Bb3 Eb4 G4','E3 Bb3 C4 G4')):
    bb(b,'r=1','|'+x+'||'+y,'r=1/'+l+'||'+m+'|')
bb(512,'r=1','r r C#5+C#6 F5+Bb5|r r D5+D6 F5+Bb5|r r Eb5+Eb6 Bb5+C6|r r C#5+C#6 E5+Bb5','r=1/F3+F4 Bb3+C#4|Bb3+Bb4 D4+F4|G3+Eb4 Bb3+C4|Gb3+E4 Bb3+C#4')
bb(513,'D5+F5+Bb5+D6=1/2','|F4+F5 D5 Bb4 F4||G4+G5 F5 D5 G4','F3+F4=1/2/r r Bb3 D4||F2 D3 F3 Bb3|')
bb(514,'r=1','|Bb4+Bb5 F5 D5 Bb4|C#6 Bb5 F5 C#5|D6 Bb5 F5 D5','r=1/F3 Bb3 D4 F4||C#5 Bb4 F4 C#4|D5 Bb4 F4 D4')
bb(515,'r=1','|G4+G5 D5 B4 G4||B4+B5 G5 D5 B4','F3+F4=1/2/r r B3 D4||F2 D3 G3 B3|')
bb(516,'r=1','|B4+B5 G5 D5 B4|C#6 B5 G5 C#5|D6 B5 G5 D5','r=1/F3 B3 D4 G4||C#5 B4 G4 C#4|D5 B4 G4 D4')
bb(517,'r=1','|G4+G5 Eb5 C5 G4||C5+C6 G5 Eb5 C5','F3+F4=1/2/r r C4 Eb4||F2 C3 Eb3 G3|')
bb(518,'r=1','|D5+D6 C6 G5 D5|D5 C5 G4 D4|Eb5+Eb6 C6 G5 Eb5','r=1/F3 C4 Eb4 G4')
t_='|Eb5+Eb6 C#6 G5 Eb5|Eb4+Eb5 C#5 G4 Eb4|'
bb(519,'r=1','Eb4+Eb5 C#5 G4 Eb4'+t_+'E5+E6 C#6 G5 E5','r=1')
for b in(520,521): bb(b,'r=1','E4+E5 C#5 G4 E4'+t_+'E5+E6 C#6 G5 E5','r=1')
bb(522,'r=3 E4+G4+C#5=1/2','E4+E5 C#5 G4 E4'+t_+'E6 C#6 G5 E5','r=1')
def q12(b,R,L=''): # 3連12個
    g=lambda s:' '.join(f'@{Q(i,3)};1/3:{n}' for i,n in enumerate(s.split()) if n!='r')
    fx(b,g(R),g(L))
for b,x,y in((523,'Bb5+D6+F6 F5 Bb4+D5+F5 F4 Bb3+D4 r Bb3+D4+F4','F3 Bb2+D3'),(524,'B5+D6+G6 G5 B4+D5+G5 G4 B3+D4 r B3+D4+G4','G3 B2+D3'),
 (525,'C6+Eb6+Ab6 Ab5 C5+Eb5+Ab5 Ab4 C4+Eb4 r C4+Eb4+Ab4','Ab3 C3+Eb3'),(526,'C#6+E6+A6 A5 C#5+E5+A5 A4 C#4+E4 r C#4+E4+A4','A3 C#3+E3')):
    q12(b,x,'r r r r r F3 r '+y+' F2')
q12(527,'D6+F6+Bb6 Bb5 D4+F4 D5+F5+Bb5 Bb4 D4+F4 D#6+F#6+B6 B5 D#4+F#4 D#5+F#5+B5 B4 D#4+F#4')
q12(528,'E6+G6+C7 C6 E4+G4 E5+G5+C6 C5 E4+G4 F6+Ab6+Db7 Db6 F4+Ab4 F5+Ab5+Db6 Db5 F4+Ab4')
# ---- カデンツァ 538〜605
fx(543,mm('r=1 F#5=2 B4=1')+' '+mm('E4=2 D4=2'),' '.join(['1/2:B2 1/2:F#3 1/2:B3 1/2:F#2']*2))
fx(544,mm('r=1 F#4=2 B4=1')+' '+mm('C#4=2 D4=2'),'1/2:B2 1/2:F#3 1/2:B3 1/2:F#2 1/2:B2 1/2:F#3 1/2:B3 1/2:G2')
fx(555,mm('r=1 C#6=2 E6=1')+' '+mm('Bb4=2 C#5=2'),'1/2:G3 1/2:Bb3 1/2:E4 1/2:E3 1/2:Bb3 1/2:C#4 1/2:G4 1/2:G3')
fx(556,mm('r=1 G6=2 Bb6=1')+' '+mm('E5=2 G5=2'),'1/2:C#4 1/2:E4 1/2:Bb4 1/2:Bb3 1/2:E4 1/2:G4 1/2:C#5 1/2:C#4')
fx(557,mm('r=1 C#7=2 E7=1')+' '+mm('Bb5=2 C#6=2'),'1/2:G4 1/2:Bb4 1/2:E5 1/2:E4 1/2:Bb4 1/2:C#5 1/2:G5 1/2:G4')
bb(567,'G6=1/2 r=1/2 A6=1/2 r=1/2 E6=1/2 r=1/2 G6=1/2','|'.join(['r G5 A5 G5']*4),'B4=1/2 C5=1/2 E5=1/2 G4=1/2 B4=1/2 C5=1/2 E5=1/2 G4=1/2')
bb(571,'G6=1/2 r=1/2 A6=1/2 r=1/2 D6=1/2 r=1/2 E6=1/2','r G5 A5 G5|r G5 A5 G5|r D5 E5 D5|r D5 E5 D5','E4=1/2 A4=1/2 E5=1/2 C4=1/2 D4=1/2 F#4=1/2 A4=1/2 B3=1/2')
bb(572,'F#6=1/2 r=1/2 G6=1/2 r=1/2 C6=1/2 r=1/2 D6=1/2','r D5 E5 D5|r G5 A5 G5|r C5 D5 C5|r C5 D5 C5','D4=1/2 G4=1/2 B4=1/2 Bb3=1/2 C4=1/2 E4=1/2 G4=1/2 A3=1/2')
bb(574,'D6=1/2 r=1/2 Eb6=1/2 r=1/2 Eb5=1/2 r=1/2 E5=1/2','r Bb4 C5 Bb4|r Bb4 C5 Bb4|r Bb4 C5 Bb4|r Gb4 Ab4 Gb4','Bb3=1/2 Eb4=1/2 G4=1/2 Gb3=1/2 Bb3=1/2 Db4=1/2 Gb4=1/2 E3=1/2')
bb(574.1,'C5=1/2 r=1/2 Db5=1/2 r=1/2 A4=1/2 r=1/2 Bb4=1/2','r Gb4 Ab4 Gb4|r E4 Gb4 E4|r E4 Gb4 E4|r C4 Eb4 Db4','Gb3=1/2 Bb3=1/2 E4=1/2 Db3=1/2 E3=1/2 Gb3=1/2 Db4=1/2 Bb2=1/2')
bb(574.2,'r=1','E4 A3 B3 Bb3|Db4 F3 Ab3 Gb3|Bb3 C3 Eb3 Db3|E3 A2 B2 Bb2','Db3=1/2 E3=1/2 Gb3=1/2 E2=1/2 Gb2=1/2 Bb2=1/2 Db3=1/2')
bb(574.3,'r=1','','r=1/Db3 F2 Ab2 Gb2|Bb2 C2 Eb2 Db2|E2 A1 B1 Bb1|Db2 F1 G1 F1')
bb(574.4,'r=1','','r=1/'+'|'.join(['Gb1 F1 G1 F1']*4))
def meno(b,h,L,run,e): # 分散和音、駆け上がり(1/2拍目から半拍)、2分+4分
    r=run.split(); d=Q(1,2*len(r))
    fx(b,h+' '+' '.join(f'@{Q(1,2)+i*d};{d}:{x}' for i,x in enumerate(r))+' '+mm('r=1 '+e),L)
meno(575,'1/2:Bb3+E4+Gb4!a @0;1:Eb5','1/2:Gb1','Gb2 Db3 E3 Gb3 Bb3 E4 Gb4','C5=2 Db5=1')
meno(577,'1/2:F#4+B4+D#5+G#5!a','1/2:F#3+B3+D#4!a','F#2 B2 D#3 F#3 B3 D#4 F#4 B4','F5=2 F#5=1')
meno(579,'1/2:C4+F#4+G#4!a @0;1:E5','1/2:G#1+G#2','G#2 D#3 F#3 G#3 C4 F#4 G#4','D5=2 D#5=1')
meno(582,'1/2:G#4+C#5+E5+A5!a','1/2:G#3+C#4+E4!a','G#2 C#3 E3 G#3 C#4 E4 G#4 C#5','G5=2 G#5=1'); FIX[580]={'R':[],'L':[]}
def o3(s,k=1): # 3連のオクターブ。[ ] は和音そのまま
    f=lambda n:n[1:] if n[0]=='=' else n+'+'+u1(n)
    return ' '.join(n if n=='r' else f(n) for n in s.split())
q12(576,o3('r =Gb4+E5+Gb5 G4 Ab4 A4 Bb4 r =A4+G5+A5 Bb4 B4 C5 Db5'),o3('r =Bb2+Db3+Bb3 A2 Ab2 F2 Gb2 r =D3+E3+D4 Db3 B2 A2 Bb2'))
q12(578,o3('r =G#4+F#5+G#5 A#4 B4 D5 D#5 r =B4+G#5+B5 C#5 D#5 F5 F#5'),o3('r =D#3+F#3+D#4 C#3 B2 A#2 B2 r =F#3+G#3+F#4 E3 D#3 D3 D#3'))
q12(581,o3('r =G#4+F#5+G#5 A4 A#4 B4 C5 r =A#4+G#5+A#5 C5 C#5 D5 D#5'),o3('r =C3+D#3+C4 B2 A#2 G2 G#2 r =E3+F#3+E4 D#3 C#3 B2 C3'))
q12(583,o3('r =A#4+G#5+A#5 C5 C#5 D#5 E5 r =C#5+G#5+C#6 D#5 E5 G5 G#5'),o3('r =E3+G#3+E4 D#3 C#3 C3 C#3 r =G#3+E4+G#4 F#3 E3 D#3 E3'))
fx(584,'@1/3;1/3:C4+E4 1/3:C#4 1/3:D#4+A4+C#5 1/3:E4 1/3:A4+C#5+E5 1/3:A4+C#5+E5+A5 @3;1:G4+E5+G5','1:A2+A3 4/3:G2+G3 1/3:F#2+F#3 1/3:G2+G3 1/3:C#3+C#4 1/3:B2+B3 1/3:C3+C4')
q12(585,'G#4+D#5+G#5 G4 G#4 C#5+E5 G5 G#5 C#6+E6 G5 G#5 C#6+E6 G6 G#6+C#7+E7','C3+C4 E4 G#3 C#3 E5 G#4 C#4 E4 G#4 C#5+E5')
fx(586,'@1/3;1/3:D4+Gb4 1/3:Eb4 1/3:F4+B4+Eb5 1/3:Gb4 1/3:B4+Eb5+Gb5 1/3:B4+Eb5+Gb5+B5 @3;1:A4+Gb5+A5','1:B2+B3 4/3:A2+A3 1/3:G#2+G#3 1/3:A2+A3 1/3:Eb3+Eb4 1/3:C#3+C#4 1/3:D3+D4')
q12(587,'Bb4+F5+Bb5 A4 Bb4 Eb5+Gb5 A5 Bb5 Eb6+Gb6 A5 Bb5 Eb6+Gb6 A6 Bb6+Eb7+Gb7','D3+D4 Gb4 Bb3 Eb3 Gb5 Bb4 Eb4 Gb4 Bb4 Eb5+Gb5')
q12(588,'r F4 F#4 C#5+E5 F5 F#5 C#6+E6 F#5 E5 C#5+E5 F#4 E4'); FIX[588]['L']=H('1:B2+C#3+B3 2:A2+C#3+A3 1:A#2+C#3+A#3')
q12(590,'r G4 G#4 D#5+F#5 G5 G#5 D#6+F#6 G#5 F#5 D#5+F#5 G#4 F#4'); FIX[590]['L']=H('1:C#3+D#3+C#4 2:B2+D#3+B3 1:C3+D#3+C4')
q12(589,'',o3('r C#2 D2 G#2 G2 G#2 C#3 D3 C#3 E3 D3 D#3')); FIX[589]['R']=H('1:G#4+B4+G#5 2:F4+B4+F5 1:F#4+B4+F#5')
q12(591,'',o3('r D#2 E2 A#2 A2 A#2 D#3 E3 D#3 F#3 D#3 E3')); FIX[591]['R']=H('1:A4+C#5+A5 2:G4+C#5+G5 1:G#4+C#5+G#5')
q12(592,o3('r C#4 D4 E4 F#4 G4'),o3('r r r r r r r G2 F2 F#2 F2 F#2')); FIX[592]['R']+=H('@2;1/2:B4+C#5+B5 @3;1:A4+D5+A5'); FIX[592]['L']+=H('1/2:B2+C#3+B3 @1;4/3:A2+C#3+A3')
q12(593,o3('r D4 E4 F#4 G4 A4'),o3('r r r r r r r A2 G2 G#2 G2 G#2')); FIX[593]['R']+=H('@2;1/2:C5+D#5+C6 @3;1:B4+E5+B5'); FIX[593]['L']+=H('1/2:C3+D3+C4 @1;4/3:B2+D#3+B3')
def c4(b,R,M,L): # 右の和音4つ, 右の8分3つ×2, 左の8分3つ×2 と低音
    fx(b,' '.join(f'@{i};1/2:{x}' for i,x in enumerate(R.split()))+' '+M,L)
fx(594,'1/2:C5+E5+G5+C6 @1;1/2:C5+F5 @2;1/2:D5+F#5+A5+D6 @3;1/2:D5+G5 @1;1/3:F4 1/3:G4 1/3:A4 @3;1/3:G4 1/3:A4 1/3:B4','1/2:Bb2+E3+G3 @0;1/3:C4 1/3:D4 1/3:E4 1/2:A2+A3 @2;1/2:C3+F#3+A3 @2;1/3:D4 1/3:E4 1/3:F#4 1/2:B2+B3')
fx(595,'1/2:E5+G#5+B5+E6 @1;1/2:E5+A5 @2;1/2:F5+A5+C6+F6 @3;1/2:F5+Bb5 @1;1/3:A4 1/3:B4 1/3:C5 @3;1/3:Bb4 1/3:C5 1/3:D5','1/2:D3+G#3+B3 @0;1/3:E4 1/3:F#4 1/3:G#4 1/2:C3+C4 @2;1/2:Eb3+A3+C4 @2;1/3:F4 1/3:G4 1/3:A4 1/2:D3+D4')
h_=['Bb4+Db5+Gb5','Bb4+Db5+Gb5+Bb5','Db5+Gb5+Bb5+Db6','Gb5+Bb5+Db6+Gb6']; l_='E3+Bb3+Db4+Gb4'
fx(596,' '.join('1/2:'+x for x in [h_[3]]+h_+[u1(x) for x in h_[:3]]),' '.join('1/2:'+x for x in [l_]*5+[u1(l_)]*3)); FIX[596]['R'][0]=FIX[596]['R'][0][:3]+('a',); FIX[596]['L'][0]=FIX[596]['L'][0][:3]+('a',)
# 598 以降は拍子どおりに弾かないので、CADZ に (拍の長さ, 右, 左) で置く
CADZ={}
def cz_(k,total,R,L=''): CADZ[k]=(Q(total),H(R),H(L))
def seq(t,d,x): return ' '.join(f'@{Q(t)+i*Q(d)};{Q(d)}:{n}' for i,n in enumerate(x.split()))
cz_(598,'14','@4;4:Db3+Bb3+Db4 '+seq(10,'1/4','F4 A4 Bb4 Db5 F5')+' @45/4;2:Ab5 @53/4;3/4:Gb5',
  '3/2:E1+Bb1+Db2+Gb2+Bb2+Db3+Gb3 '+seq('3/2','1/2','A1 Bb1 C2 Db2 C2 Eb2 Db2 C2 Bb1')+' '+seq(6,'1/3','Ab1 Gb1 E1')+' '+seq(7,'3/13','F1 Bb1 Db2 F2 A2 Bb2 Db3 F3 A3 Bb3 C4 Db4 E4'))
cz_(599,4,mm('F5=1 B4=2 C5=1')+' @1;1:Eb4+A4 '+s4(3,'r C4 Eb4 A4'),mm('r=1 F3+A3=1')+' '+s4(2,'r F2 C3 Eb3 A3'))
cz_(599.1,4,mm('Db5=1 A4=2 Bb4=1')+' @1;1:F4 '+s4(3,'r Bb3 Db4 F4'),mm('r=1 F3+Bb3+Db4=1')+' '+s4(2,'r F2 Bb2 Db3 F3'))
cz_(599.3,4,mm('Db4=1 A3=2 Bb3=1/2')+' @1;2:Eb3 1/2:Db3',mm('r=1 C3=2')+' '+s4(2,'r Gb2 E2 F2')+' @3;1/2:Gb2 '+s4(3,'Bb2 C3 Db3 F3'))
up='F4 Gb4 A4 Bb4 C5 Db5 F5 Gb5|A4 Bb4 C5 Db5 F5 Gb5 A5 Bb5|C5 Db5 F5 Gb5 A5 Bb5 C6 Db6'.split('|')
run=' '.join(up+[up[0].replace('5','6').replace('4','5')]+[u1(up[1]),u1(up[2]),'F6 Gb6 A6 Bb6 C7 Db7 F7'])
dn_=' '.join(re.sub(r'\d',lambda m:str(int(m[0])+k),'Gb4 D4 Eb4 C4 Db4 A3 Bb3 F3') for k in(3,2,1))+' Gb4 D4 Eb4 C4'
cz_(600,'15',seq('9/4','1/4','Gb4 A4 Bb4 C5')+' @13/4;5/4:Db5 '+seq('9/2','1/8',run)+' '+seq(Q('9/2')+Q(55,8),'1/8',dn_),seq(0,'1/4','Gb3 F3 Gb3 A3 Bb3 C4 Db4 F4'))
cz_(601,'9/2',seq(0,'3/8','Db4 A3 Bb3 Db4 F4')+' @15/8;7/4:Ab4 1/2:Gb4')
cz_(602,4,'1/3:F4 1/3:E4 5/3:F4 1/3:E4 5/3:F4 @1;1/2:G#3+D4 @3;1/2:A3+C4','@1;1/2:F2+B2+D3+F3 @3;1/2:F2+C3+Eb3+F3')
cz_(599.2,4,mm('Ab4=1 F4=2 Gb4=1')+' @1;1:Cb4+D4 '.replace('Cb4','B3')+s4(3,'r Bb3 D4 Eb4'),mm('r=1 Gb3+Ab3=1')+' '+s4(2,'r F2 Bb2 Eb3 Gb3'))
fx(603,'@1/3;1/3:E4 2/3:F4 '+' '.join(['1/3:E4 1/3:F4']*4),'')
# ---- 615〜654（改訂版で形が大きく変わっている終わりの部分）
T3=' @{};1/3:'
def me(x,d='1/2'): return ' '.join(f'@{i};{d}:{n}' for i,n in enumerate(x.split()) if n!='r')
def t12(s): return ' '.join(f'@{Q(i,3)};1/3:{n}' for i,n in enumerate(s.split()) if n!='r')
def d8(s): return ' '.join(f'@{Q(i,2)};1/2:{n}' for i,n in enumerate(s.split()) if n!='r')
l615='D3+D4 F3+Bb3 C#3+C#4 E3+Bb3 C3+C4 F#3+A3'; r615='F4 Bb4 D5 G4 Bb4 E5 A4 C5 Eb5'
fx(615,'1/2:Bb4 '+me('r F5 G5 A5')+' '+t12('r r r '+r615),d8('Bb3+D4 r '+l615))
fx(623,t12('r D5+F5+Bb5 Bb4 '+r615)+' '+me('r F5 G5 A5'),d8('Bb2+F3+Bb3 r '+l615))
for b in(616,624): fx(b,me('C6 Bb5 r E5')+' '+t12('C5 A5 D5 Bb4 G5 D5 D4+D5 G4 Bb4 E4 Bb4 C5'),d8('F#2+F#3 A2+D3 G2+G3 Bb2+D3')+' '+t12('r r r r r r G3 Bb2 G2 Gb3 Bb2 Gb2'))
for b in(617,625): fx(b,t12('F4+F5 A4 C5 G5 C5 G4 C5 G4 C4 G5 C5 G4'),t12('F3 A2 F2 E2 G2 E3 E3+G3 r r Eb2 G2 Eb3'))
for b in(618,626): fx(b,t12('C5 G4 C4 F5 B4 F4 B4 F4 B3 F5 B4 F4'),t12('Eb3+G3 r r D2 F2 D3 D3+F3 r r Db2 G2 Db3'))
for b in(619,627): fx(b,t12('B4 F4 B3 r E4+E5 G4+C5 r Eb4+Eb5 A4+C5 r D4+D5 G4+Bb4'),t12('Db3+G3 r r C3+C4 E3+G3 r F#2+F#3 C3+Eb3 r G2+G3 Bb2+D3 r'))
for b in(620,628): fx(b,t12('r A4+A5 C#5 r G4+G5 Bb4+C#5 r G#4+G#5 D5 r A4+A5 D5'),t12('E2+E3 G2+Bb2 r E3+C#4 G3+Bb3 r F2+F3 A2+D3 r F3+D4 A3 r'))
for b in(621,629): fx(b,t12('r D5+D6 A5 r A4+A5 D5 r A4+A5 D5 r Bb4+Bb5 D5'),t12('F#2+F#3 A2+D3 r F#3+D4 A3 r G2+G3 Bb2+D3 r G3+D4 Bb3 r'))
fx(622,t12('r G5+C6+Eb6 Eb5 r Eb5+G5+C6 C5 r C6+F6 F5 r Eb5+A5 A4'),'1:C3+C4 1:Bb2+C3+Bb3 1:A2+C3+A3 1:F2+C3+F3')
fx(630,t12('r Eb5+Eb6 Bb5 r Bb4+Bb5 Eb5 r B4+B5 Eb5+Ab5 r C5+C6 Eb5+Ab5'),me('G1+G2 G3+Bb3+Eb4+G4 Ab1+Ab2 Ab3+C4+Eb4+Ab4'))
fx(631,t12('r F5+F6 C6 r C5+C6 F5 r C#5+C#6 F5+Bb5 r D5+D6 F5+Bb5'),me('A1+A2 A3+C4+F4+A4 Bb1+Bb2 Bb3+D4+F4+Bb4'))
fx(632,t12('r G5+G6 D6 r D5+D6 G5 r G5+G6 C6+Eb6 r Eb5+Eb6 G5+C6'),me('B1+B2 B3+D4+G4+B4 C2+C3 C4+Eb4+G4+C5'))
fx(633,t12('r A5+A6 E6 r E5+E6 A5 r A5+A6 D6+F6 r F5+F6 A5+D6'),me('C#2+C#3 C#4+E4+A4+C#5 D2+D3 D4+F4+A4+D5'))
fx(634,t12('r Bb5+Bb6 F6 r F5+F6 Bb5 Bb5+Eb6+Gb6+Bb6 r r r Gb3 Bb3'),me('D2+D3 D4+F4+Bb4+D5')+' '+t12('r r r r r r Eb3+Gb3+Bb3+Eb4 Eb2 Gb2 Bb2 Eb3'))
for b in(635,637): fx(b,t12('Eb4+Gb4 r r r Eb4+Gb4 Bb4 Eb5+Gb5 Eb4 Gb4 Bb4 Eb5+Gb5 Bb5'),t12('r Eb3 Gb3 Bb3'))
for b in(636,638): fx(b,'1/2:Eb6+Gb6 '+t12('r r r r r r r r r r Gb3 Bb3'),t12('r r r r r r r Eb2 Gb2 Bb2 Eb3'))
fx(639,t12('Eb4+Gb4 r r r Eb4+Gb4 Bb4 Eb5+Gb5 r r Db4 Gb4+Bb4 Db5'),t12('r Eb3 Gb3 Bb3 r r r E3 Bb3'))
fx(640,t12('Gb5+Bb5 E4 Bb4 Db5 Gb5+Bb5 Db6 Gb6+Bb6 Db6 Bb5 Db6+Gb6 Bb5 Gb5'),'@3;1/2:E3+Bb3+Db4+Gb4')
fx(641,t12('F5+Bb5+D6+F6 r r r F6+Bb6+D7 D6 r D6+F6+Bb6 Bb5 r Bb5+D6+F6 F5'),t12('F3+Bb3+D4+F4 r r Bb4+D5+F5 Bb5 r F4+Bb4+D5 F5 r D4+F4+Bb4 D5'))
fx(642,t12('r F5+Bb5+D6 D5 r D5+F5+Bb5 Bb4 r Bb4+D5+F5 F4 r F4+Bb4+D5 D4'),t12('Bb3+D4+F4 Bb4 r F3+Bb3+D4 F4 r D3+F3+Bb3 D4 r Bb2+D3+F3 Bb3'))
for b,x in((643,'Bb'),(644,'A')): fx(b,t12(f'r C4+C5 F4+{x}4 r F4+F5 {x}4+C5 r C5+C6 F5+{x}5 r F5+F6 {x}5+C6'),me('F2+F3 C3+C4 F3+F4 C4+C5'))
for b,x,l in((645,'D5+F5+Bb5','Bb3+D4+F4+Bb4'),(647,'F4+Bb4+D5+F5','Bb2+D3+F3+Bb3')):
    fx(b,t12(x+' r r C4+C5 Eb4 Bb4 C5 Eb5 Bb5 C5+C6 Eb6 Bb6'),f'1/2:{l} @1;2:Gb2+Bb2+Gb3 1:Gb4+Bb4+Gb5')
for b,x,l in((646,'D6+F6+D7','Bb4+D5+F5+Bb5'),(648,'D6+F6+D7','Bb4+D5+F5+Bb5'),(649,'F4+Bb4+D5+F5','Bb2+D3+F3+Bb3'),(650,'F4+Bb4+D5+F5','Bb2+D3+F3+Bb3')):
    fx(b,t12(x+' r r Gb6+Db7+Gb7 Bb6 Gb6 Db6+Gb6 Bb5 Gb5 Db5+Gb5 Bb4 Gb4'),f'1/2:{l} @1;2:E3+Bb3+Db4+Gb4 1:E2+E3')
fx(651,'1/2:F4+Bb4+D5+F5','1/2:Bb2+D3+F3+Bb3')
fx(654,o3('F3 E3 F3 A3 Bb3 A3 Bb3 C#4') and d8(o3('F3 E3 F3 A3 Bb3 A3 Bb3 C#4')),d8('F2 E2 F2 A2 Bb2 A1+A2 Bb1+Bb2 C#2+C#3'))
# ---- 残りの小さな違い
fx(84,t12('r A5+C6 Gb5+A5 Eb5+Gb5 C5+Eb5 Gb4+C5 Eb4+Gb4 C4+Eb4 Gb3+C4'),t12('r Gb5 Eb5 C5 Gb4 Eb4 C4 Gb3 Eb3'))
fx(421,'@3;1/3:F6+Ab6+Bb6 1/3:Eb6 1/3:D6','')
fx(422,'@1;1/3:F4+Ab4+Bb4 1/3:Eb4 1/3:D4 @3;1/3:F2+Ab2+Bb2 1/3:Eb2 1/3:D2','1/3:F5+Ab5+Bb5 1/3:Eb5 1/3:D5 @2;1/3:F3+Ab3+Bb3 1/3:Eb3 1/3:D3')
fx(423,t12('r r r Bb3 Eb4 Bb4 r r r Bb5 Eb6 Bb6'),t12('Eb2 Bb2 Eb3 r r r Eb4 Bb4 Eb5'))
fx(424,'@3;1/3:G5+Bb5+C6 1/3:F5 1/3:E5',''); fx(426,'@3;1/3:A5+C6+D6 1/3:G5 1/3:F#5','')
for b,x in((645,'D5+F5+Bb5'),(647,'F4+Bb4+D5+F5')): FIX[b]['R']=H(t12(x+' r r C4+C5 Eb4 Bb4 C5 Eb5 Bb5 C6+C7 Eb6 Bb6'))
SUB=[(391,'R',3,'Gb5','Ab5'),(391,'R',5,'Gb5','Ab5'),(396,'R',1,'Gb4','F4'),(397,'R',5,'Eb6','Db6'),(398,'L',0,'C3','Db3')]
if __name__=='__main__':
    N='C Db D Eb E F Gb G Ab A Bb B'.split(); n=lambda k:N[k%12]+str(k//12-1)
    for b in(41,42,44,45,46,71,73): print(b,{h:' '.join('+'.join(map(n,e[2])) for e in FIX[b][h]) for h in 'RL'})
    print('cad R',' '.join('+'.join(map(n,e[2])) for e in CAD1[0])); print('cad L',' '.join('+'.join(map(n,e[2])) for e in CAD1[1]))
    print([n(k) for k in CAD3[0]],[n(k) for k in CAD3[1]])
    for b,F in FIX.items():
        for h in 'RL':
            for t,d,K,m in F[h]:
                assert 0<=t<4 and 21<=min(K) and max(K)<=108 and len(K)==len(set(K)),(b,h,t,K)
    for k,(T,R,L) in CADZ.items():
        for t,d,K,m in R+L: assert 0<=t<T and t+d<=T+2 and 21<=min(K) and max(K)<=108 and len(K)==len(set(K)),(k,t,d,K)
    for b,F in FIX.items():
        if b>=419:
            for h in 'RL':
                e=max([t+d for t,d,K,m in F[h]] or [0]); 
                if e>4: print('長い',b,h,e)
