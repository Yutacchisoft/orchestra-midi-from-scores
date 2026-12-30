# ヴェルディ レクイエム「怒りの日」（Dies irae の冒頭、Tuba mirum の頭の音まで）: IMSLP #984085（オイレンブルク E.E.4864 の総譜）PDF 22〜44ページを見て書き起こし。vdies.py 出力先.score
# 書き方は suite.py。ほかに X/2=16分音符、足りない分は休み。4/4拍子（8分8つ）。小節番号は印刷どおり（1〜91）
import sys
from suite import *
BAR=8
TR={'Cl':(-2,2),'Cl2':(-2,2),'Tp':(0,2),'Tp2':(0,2),'Tim':(0,2),'Cb':(-12,0),'Picc':(12,0)}
for a in('HnE','HnE2'): TR[a]=(-9,2)
for a in('HnC','HnC2'): TR[a]=(-12,2)
key=lambda b: -2
def fit(d):
    out={}
    for b,s in d.items():
        s=re.sub(r'([A-G][A-Gnb#+\d]*)/2',r'\1:1/2',s); s=re.sub(r'\br/2',r'r1/2',s); x=Q(0)
        for w in s.split():
            m=re.match(r'r([\d/]*)$',w)
            if m: x+=Q(m[1] or 1); continue
            w=re.sub(r'^\([^)]*\)','',w); m=re.search(r':([\d/]+)',w); x+=Q(m[1]) if m else 1
        r=BAR-x; assert r>=0,(b,s,str(x)); out[b]=s+(f' r{r}' if r else '')
    return out
def dn(s,k=1): return re.sub(r'([A-G][#bn]?)(\d)',lambda m: m[1]+str(int(m[2])-k),s) # kオクターブ下
def s16(n,j=''): return ' '.join(f'{x}:1/2{j}' for x in n.split())
def s32(n): return ' '.join(f'{x}:1/4' for x in n.split())
def t32(n): return ' '.join(f'{x}:1/6' for x in n.split())
def tm(x,y,n=8): return ' '.join([f'{x}:1/2~ {y}:1/2~']*n)              # 2つの音を細かく交互に。n=8分音符の数
def kz(*a): return ' '.join(' '.join([f'{x}:1/2']*(2*n)) for x,n in zip(a[::2],a[1::2])) # 16分きざみ
def K(s): return ' '.join(' '.join([(w.split(':')[0])+':1/2']*(2*int((w.split(':')+['1'])[1]))) for w in s.split()) # 'D4:4 C4:2' を16分きざみに
def e8(s): return ' '.join(' '.join([w.split(':')[0]]*int((w.split(':')+['1'])[1])) for w in s.split())             # 8分きざみ
def tr32(x,n): return ' '.join([f'{x}:1/4']*(4*n))
def two(x): return f'{x}:2 r2 {x}:2 r2'
def t43(*n): return ' '.join(f'{x}:4/3~' for x in n)
ALLP='Fl Picc Ob Ob2 Cl Cl2 Fg Fg2 HnE HnE2 HnC HnC2 Tp Tp2 Tb Tb2 Of Tim S A T B Vn1 Vn2 Va Vc Cb'.split()
M={p:{} for p in ALLP}
def put(b,**k):
    for p,s in k.items(): assert b not in M[p],(p,b); M[p][b]=s
def copy(a,b,*skip):
    for p in ALLP:
        if a in M[p] and p not in skip: M[p][b]=M[p][a]
# 1〜3
for b in(1,2): put(b,Fl=two('Bb5'),Picc=two('G6'),Ob=two('Bb4+G5'),Cl=two('C5+E5'),Fg=two('G2+D3+G3+Bb3'),HnE=two('G4+E5'),HnC=two('G4+D5'),Tp=two('G4+Bb4+D5'),Tb=two('D3+G3+Bb3'),Of=two('G2'),Tim=two('G2'),Vn1=two('D4+Bb4+G5'),Vn2=two('G3+G4+D5'),Va=two('G3+D4+Bb4'),Vc=two('G2+D3+Bb3'),Cb=two('G2+G3'))
run='G6 F6 Eb6 D6 C6 Bb5 A5 G5'
put(3,Fl=s16(run+' '+run,'~'),Picc=s16(run+' '+run,'~'),Ob=s16(dn(run+' '+run),'~'),Cl=s16('A5 G5 F5 E5 D5 C5 B4 A4 '*2,'~'),Fg=s16('G2 A2 Bb2 C3 D3 En3 F#3 G3 '*2,'~'),
 HnE='G4+E5:2 G4+E5:2> r2 G4+E5:2>',HnC='G4+D5:2 Bb4+D5:2> r2 Bb4+Eb5:2>',Tp='G4+Bb4+D5:3/2 G3+G4/2 G3+G4:2>^ G3+G4:3/2 G3+G4/2 G3+G4:2>^',Tb='D3+G3+Bb3:2 r2 Eb3+Eb4:7/2> Eb3+Eb4/2',Of='G2:2 r2 Eb3:7/2> Eb3/2',Tim='G2:2 G2:2> r2 G2:2>',
 T='r4 Eb4:7/2> Eb4/2',B='r4 Eb3:7/2> Eb3/2',Vn1='D4+Bb4+G5:2 (Bb3,A3)G3:2> Eb4+Bb4+G5:2 (Bb3,A3)G3:2>',Vn2='G3+G4+D5 '+K('G3 Bb3 D4 Eb4 G3 Bb3 Eb4'),Va='G3+D4+Bb4 '+K('G3 Bb3 D4 Eb4 G3 Bb3 Eb4'),Vc='G2+D3+Bb3 '+K('G2 Bb2 D3 Eb3 G2 Bb2 Eb3'),Cb='G2+G3 G2 Bb2 D3 Eb3 G2 Bb2 Eb3')
fl4='Bb6+G6/2 G6+En6/2 En6+C#6/2 C#6+Bb5/2 Bb5+G5 r1/2 '+s32('G5 G#5')+' A5 r1/2 '+t32('A5 Bn5 C#6')+' D6 r1/2 '+t32('D6 En6 F#6')
put(4,Fl=fl4,Picc='G6/2 En6/2 C#6/2 Bb5/2 G5'+fl4[fl4.index(' r1/2'):],Ob=dn(fl4),Cl='A5+F#5/2 F#5+D#5/2 D#5+C5/2 C5+A4/2 F#4 r1/2 '+s32('A4 A#4')+' B4 r1/2 '+t32('B4 C#5 D#5')+' E5 r1/2 '+t32('E5 F#5 G#5'),
 Fg='C#3/2~ En3/2~ G3/2~ Bb3/2~ C#4:2> Fn3+A3:2> F#3+D4:2>',HnE='r2 G4+E5:2> r2 B4:2>',HnC='r2 C#5+En5:2> r2 D5:2>',Tp='G3+G4:3/2 G3+G4/2 G3+G4:2> A3+A4:2> D4+D5:2>',Tb='En3+En4:7/2> En3+En4/2 F3+F4:2> F#3+F#4:2>',Of='En3:7/2> En3/2 F3:2> F#3:2>',Tim='r2 G2:2> r2 D3:2>',
 T='En4:7/2> En4/2 F4:2> F#4:2>',B='En3:7/2> En3/2 F3:2> F#3:2>',Vn1='En4+Bb4+G5:2 (Bb3,A3)G3:2> A4+A5:2> A4+D6:2>',Vn2=K('En4 G3 Bb3 En4 F4 G3 F#4 G3'),Va=K('En4 G3 Bb3 En4 F4 G3 F#4 G3'),Vc=K('En3 G2 Bb2 En3 F3 G2 F#3 G2'),Cb='En3 G2 Bb2 En3 F3 G2 F#3 G2')
# 5〜10
T_=dict(Fl=tm('G6','F#6'),Picc=tm('G6','F#6'),Ob=tm('G5','F#5'),Cl=tm('A5','G#5'),Fg2=tm('G3','F#3'),HnE=tm('E5','D#5'),HnC=tm('G5','F#5'),Tp=tm('G4+G5','F#4+F#5'),Vn1=tm('G6','F#6'),Vn2=tm('G5','F#5'),Va=tm('G5','F#5'),Vc=tm('G4','F#4'),Cb=tm('G4','F#4'))
put(5,**{**T_,'Vn2':'G4 G5/2~ F#5/2~ '+tm('G5','F#5',6),'Va':'G4 G5/2~ F#5/2~ '+tm('G5','F#5',6),'Vc':'G3 G4/2~ F#4/2~ '+tm('G4','F#4',6),'Cb':'G3 G4/2~ F#4/2~ '+tm('G4','F#4',6)},Ob2='G5:4~ F#5:2~ Fn5:2~',Cl2='A5:4~ G#5:2~ Gn5:2~',Fg='G4:4~ F#4:2~ Fn4:2~',HnE2='E5:4~ D#5:2~ Dn5:2~',HnC2='G5:4~ F#5:2~ Fn5:2~',Tb='G3+G4:4',Of='G3:4',Tim='G2:2')
q4=lambda *n: ' '.join(f'{x}:2~' for x in n)
put(6,**T_,Ob2=q4('En5','Eb5','D5','C5'),Cl2=q4('F#5','Fn5','E5','D5'),Fg=q4('En4','Eb4','D4','C4'),HnE2=q4('C#5','Cn5','B4','A4'),HnC2=q4('En5','Eb5','D5','C5'))
def low(b,o2,c2,f,he,hc):
    put(b,**T_,Ob2=o2,Cl2=c2,Fg=f,HnE2=he,HnC2=hc)
low(7,t43('D5','C5','Bb4','C5','D5','Eb5'),t43('E5','D5','C5','D5','E5','F5'),t43('D4','C4','Bb3','C4','D4','Eb4'),t43('B4','A4','G4','A4','B4','C5'),t43('D5','C5','Bb4','C5','D5','Eb5'))
w=lambda a,b_,c: t43(a,b_,c)+f' {b_}:7/2~ {a}/2'
low(8,w('D5','C5','Bb4'),w('E5','D5','C5'),w('D4','C4','Bb3'),w('B4','A4','G4'),w('D5','C5','Bb4'))
put(9,Fl='G6',Picc='G6',Ob='D5+G5',Cl='E5+A5',Fg='G3+D4',HnE='B4+E5',HnC='D5+G5',Tp='G4+G5',Cb='G4')
v9='G6 Fn6 Eb6 D6 C#6 D6 Cn6 Bb5 A5 Bb5 A5 G5 F#5 G5 Fn5 Eb5'
M['Vn1'][9]=s16(v9); M['Vn2'][9]=M['Va'][9]=s16(dn(v9)); M['Vc'][9]=s16(dn(v9,2))
put(10,Vn1=s16('D5 Eb5 D5 C5 Bb4 C5 Bb4 A4 G4 F4 Eb4 D4 C4 Bb3 A3 G3'),Vn2=s16('D4 Eb4 D4 C4 Bb3 C4 Bb3 A3 G4 F4 Eb4 D4 C4 Bb3 A3 G3'),Va=s16('D4 Eb4 D4 C4 Bb3 C4 Bb3 A3 G3 F3 Eb3 D3 C4 Bb3 A3 G3'),Vc=s16('D3 Eb3 D3 C3 Bb2 C3 Bb2 A2 G2 F2 Eb2 D2 C3 Bb2 A2 G2'),Cb='D4:3/2 C4/2 Bb3:3/2 A3/2 '+s16('G3 F3 Eb3 D3 C3 Bb2 A2 G2'))
# 合唱 5〜9。上の声は G をのばす（2声に分かれた声部は S2 A2 T2 に書く）
for p in('S2','A2','T2'): M[p]={}; ALLP.append(p)
for p,o in(('S',5),('A',4),('T',4)):
    for b in(5,6,7,8): M[p][b]=f'G{o}:8^'
    M[p][9]=f'G{o}'
    M[p+'2'].update({5:f'G{o}:4~ F#{o}:2~ Fn{o}:2~',6:q4(*[x+str(o) for x in('En','Eb','D','C')]),7:M['Ob2'][7] if o==5 else dn(M['Ob2'][7]),8:M['Ob2'][8] if o==5 else dn(M['Ob2'][8]),9:f'D{o}'})
for b in(5,6,7,8): M['B'][b]='G3:8^'
M['B'][9]='G3'
for a in range(1,11): copy(a,a+10)
for p in('S','A','T','B','S2','A2','T2'): M[p][19]+=':2'
# 21〜28
put(21,Fl='r '+s32('D6 En6 F6 G6')+' A6:2>^ '+s16('A6 F6 D6 A5')+' En6 A5',Ob='r '+s32('D5 En5 F5 G5')+' A5:2>^ '+s16('A5 F5 D5 A4')+' En5 A4',Cl='r '+s32('E5 F#5 G5 A5')+' B5:2>^ '+s16('B5 G5 E5 B4')+' F#5 B4',Fg='D2:2 D3+F3+A3+D4:4> C2+C3+En3+A3:2>',HnE='r2 D5:4> C#5:2>',HnC='r2 D5+F5:4> A4+E5:2>',Tp='r2 F4+A4+D5:2>^ F4+A4+D5/2 '+s16('A4 A4 A4')+' A4 A4',Tb='r2 F3+A3+D4:4> C3+En3+A3:2>',Of='D2:2 D3:4> C2:2>',Tim='r '+s32('D3 D3 D3 D3')+' D3:4> A2:2>',
 S='r2 F5:4 En5:2>',A='r2 A4:4 A4:2>',T='r2 F4:4 A4:2>',B='D4:6 A3:2>',Vn1='F4+D5 '+s16('D4 F4 A4 D5 F5 A5')+' D6:2 En4+A4:2>',Vn2='A3+F4+A4 '+s16('A3 D4 F4 A4 D5 F5')+' A5:2 En4+A4:2>',Va='D4+A4 '+s16('F3 A3 D4 F4 A4 D5')+' F5:2 C4+En4:2>',Vc='D3+A3 '+s16('D4 A3 F3 D3 A2 F2')+' D2:2 C2+C3:2>',Cb='D3:2 A3:4> C3:2>')
copy(21,22); M['Fg'][22]=M['Fg'][21].replace('D2:2','D2+D3:2')
a4=lambda *n: ' '.join(f'{x}:2>' for x in n)
put(23,Fl='(Bb5)A5:4T Bb5:2> Gn5:2>',Ob='(Bb5)A5:4T Bb5:2> Gn5:2>',Ob2='(Bb4)A4:4T Bb4:2> Gn4:2>',Cl='(C6)B5:4T C6:2> A5:2>',Cl2='(C5)B4:4T C5:2> A4:2>',Fg=a4('D2+D3+F3+D4','C2+C3+En3+A3','G2+D3+G3+Bb3','En2+En3+Bb3+D4'),HnE=a4('D5','C#5','B4','B4+E5'),HnC=a4('D5+F5','A4+E5','Bb4+D5','Bb4+D5'),Tp='r '+s16('A4 A4 A4 A4 A4 A4')+' D4+G4+Bb4:2> En4+G4+Bb4+D5:2>',Tb=a4('F3+A3+D4','C3+En3+A3','D3+G3+Bb3','G3+Bb3+D4'),Of=a4('D2','C2','G2','En2'),Tim='r D3 r D3 r D3 r D3',
 S='r4 D5:2> En5:2>',A='r4 F4:2> Bb4:2>',T=a4('F4','En4','D4','D4'),B=a4('D4','A3','Bb3','G3'),Vn1=a4('F4+D5','En4+A4','D4+Bb4','Bb3+G4'),Vn2=a4('F4+A4','En4+A4','Bb3+G4','Bb3+D4'),Va=a4('D4+F4','C4+En4','G3+D4','En3+G3+D4'),Vc='D3+A3 D4 C3 C4 G2 G3 En2 En3',Cb=a4('D3','C3','G2','En3'))
def up24(a): return a[0]+' '+s32(' '.join(a[1:5]))+f' {a[5]} {a[5]}:1/2 '+s32(a[6]+' '+a[7])
f24='A5 '+s32('A4 Bn4 C#5 D5')+' En5 En5/2 '+s32('F#5 G#5')+' A5 '+s32('A5 Bn5 C#6 D6')+' En6'
put(24,Fl=f24,Ob='A4+A5'+f24[2:f24.index(' A5 A5:')]+' A5 '+s32('A4 Bn4 C#5 D5')+' En5',Cl='B4+B5 '+s32('B3 C#4 D#4 E4')+' F#4 F#4/2 '+s32('G#4 A#4')+' B4 '+s32('B4 C#5 D#5 E5')+' F#5',Fg='A2+En3+A3+C#4:6 A3+C#4+En4>',HnE='A#4+C#5:6 A#4+C#5>',HnC='C#5+E5:6 C#5+E5>',Tp='En4+A4+C#5:6 A4+C#5+En5>',Tb='En3+A3+C#4:6 A3+C#4+En4>',Of='A2:6 A2>',Tim=tr32('A2',6)+' A2>',
 S='En5:6 A5>',A='A4:6 C#5>',T='C#4:6 En4>',B='A3:6 A3>',Vn1='En4+A4'+f24[2:],Vn2='C#4 '+s32('A3 Bn3 C#4 D4')+' En4 En4/2 '+s32('F#4 G#4')+' A4 '+s32('A4 Bn4 C#5 D5')+' En5',Va='A3 '+s32('A3 Bn3 C#4 D4')+' En4 En4/2 '+s32('F#4 G#4')+' A4 '+s32('A4 Bn4 C#5 D5')+' En5')
M['Vc'][24]=dn(M['Va'][24]); M['Cb'][24]=M['Vc'][24]
for a in range(21,25): copy(a,a+4)
M['B'][28]='A3:6 A2>'
# 29・30
a3=lambda a,b_,c,s='>': f'{a}:4 {b_}:2{s} {c}:2{s}'
put(29,Fg=a3('C4','Bb3','A3',''),HnC='C5+D5:8>',T='D4:8>',T2='C4:8>',B=a3('C4','Bb3','A3',''),Vn2=kz('D4',8),Va=kz('C4',8),Vc=kz('C4',4,'Bb3',2,'A3',2))
put(30,Fg=a3('Ab3','G3','F#3',''),HnE=a3('D5','C5','B4'),HnC=a3('F5','Eb5','D5'),HnC2='C5:8',T=a3('F4','Eb4','D4',''),T2='C4:8',B=a3('Ab3','G3','F#3',''),Vn2=kz('F4',4,'Eb4',2,'D4',2),Va=kz('C4',8),Vc=kz('Ab3',4,'G3',2,'F#3',2))
# 31〜36: 同じ形が2小節ずつ、1音ずつ下がる
def pr(b,tl,up,ob_,cl,cu,fg,he,hc,tp,tb,of,tim,s,a,t,b_,v,v2,va,ba):
    g,n=tl; f=lambda L,x,z='>': a3(*(f'{x}+{y}' for y in L),z)
    put(b,Picc=f'({g}){n}:8T',Fl=f(up,n),Ob=dn(f(up,n)),Cl=f(cu,cl),Fg=a3(*fg),HnE=a3(*he),HnC=a3(hc,hc,hc),Tp=a3(*tp),Tb=a3(*tb),Of=a3(*of),Tim=tim,S=a3(*s),A=f'{a}:6 {a}:2',T=f'{t}:6 {t}:2',B=a3(*b_))
    n4=dn(n); put_=f'{n4}+{dn(up[0])} {n4}+{dn(up[0])}:2> {n4}+{dn(up[0])}:2> {n4}+{dn(up[1])}:2> '
    put(b+0,Vn1=put_+v,Vn2=put_+v2,Va=f'{va} {va}:2> {va}:2> {va}:2> {va}',Vc=a4(ba[0],ba[0],ba[1],ba[2]),Cb=a4(ba[0],ba[0],ba[1],ba[2]))
c=lambda lo,ch: tuple(f'{x}+{ch}' for x in lo)
pr(31,('C6','Bn5'),('Ab6','G6','F6'),0,'C#5',('Bb5','A5','G5'),('F3+Bn3+D4+Ab4','G3+Bn3+D4+G4','Ab3+Bn3+D4+F4'),('F5','E5','D5'),'Bn4+D5',c(('Ab4','G4','F4'),'Bn4+D5'),c(('F3','G3','Ab3'),'Bn3+D4'),('F2','G2','Ab2'),'r2 '+s16('D3 D3 D3 D3')+' G2:2 D3:2',('Ab5','G5','F5'),'Bn4','D4',('F3','G3','Ab3'),'F5','D5','D4+Bn4',('F3','G3','Ab3'))
pr(33,('Bb5','An5'),('Gb6','Fn6','Eb6'),0,'Bn4',('Ab5','Gn5','Fn5'),('Eb3+An3+C4+Gb4','F3+An3+C4+F4','Gb3+An3+C4+Eb4'),('Eb5','D5','C5'),'A4+C5',c(('Gb4','F4','Eb4'),'A4+C5'),c(('Eb3','F3','Gb3'),'An3+C4'),('Eb2','F2','Gb2'),'r2 '+s16('D3 D3 D3 D3')+' D3:2 D3:2',('Gb5','F5','Eb5'),'An4','C4',('Eb3','F3','Gb3'),'Eb5','C5','C4+An4',('Eb3','F3','Gb3'))
pr(35,('Ab5','G5'),('Fb6','Eb6','Db6'),0,'A4',('Gb5','Fn5','Eb5'),('Db3+G3+Bb3+Fb4','Eb3+G3+Bb3+Eb4','Fb3+G3+Bb3+Db4'),('Db5','C5','Bb4'),'G4+Bb4',c(('Fb4','Eb4','Db4'),'G4+Bb4'),c(('Db3','Eb3','Fb3'),'G3+Bb3'),('Db2','Eb2','Fb2'),'r2 '+s16('G2 G2 G2 G2')+' G2:2 G2:2',('Fb5','Eb5','Db5'),'G4','Bb3',('Db3','Eb3','Fb3'),'Db5','Bb4','Bb3+G4',('Db3','Eb3','Fb3'))
def an(b,fl,cl,fg,he,hc,tp,tb,of,tim,s,a,t,b_,v1,v2,va,ba):
    f=lambda L: (lambda n: f'{n[0]} {n[1]}/2 {n[2]}/2 '+s16(' '.join(n[3:]),'~'))(L.split())
    x,y=tp; w=lambda h,o,m: f'{h}:2 '+' '.join(o.split())+f' {m}:2>'
    put(b,Fl=f(fl),Picc=f(fl),Ob=dn(f(fl)),Cl=f(cl),Fg=w(*fg),HnE=he+':4',HnC=hc+':4',Tp=f'{x} {y}/2 {y}/2 {y}:3> '+s16(' '.join([y]*6)),Tb=w(*tb),Of=w(*of),Tim=tim,S=f'{s[0]}:4 {s[1]}',A=f'{a[0]}:7/2 {a[1]}/2 {a[2]}',T=f'{t[0]}:4 {t[1]}',B=f'{b_[0]}:4 {b_[1]}',Vn1=v1,Vn2=v2,Va=va,Vc=ba,Cb=ba)
an(32,'C6 Bn5 C6 Db6 Dn6 Eb6 En6 F6 F#6 G6 Ab6 An6 Bb6 Bn6 C7','D5 C#5 D5 Eb5 En5 F5 F#5 G5 G#5 A5 Bb5 Bn5 Cn6 C#6 D6',('C3+C4+Eb4+G4','Eb3+Eb4 G2+G3 C3+C4 Eb2+Eb3','G2+G3'),'C5','C5+G5',('Eb4+C5+G5','C4+C5'),('C3+C4+Eb4','Eb4 G3 C4 Eb3','G3'),('C2','Eb3 G2 C3 Eb2','G2'),'r G2/2 G2/2 G2:2',('G5','C5'),('C5','G4','Eb4'),('Eb4','G4'),('C4','C3'),'C5+G5 '+s32('C5 D5 Eb5 F5')+' G5','Eb5 r2 '+s32('G4 F4 Eb4 D4')+' C4','Eb4+C5 r2 '+s32('G4 F4 Eb4 D4')+' C4','C3:2 Eb4:2> r G3/2 '+s32('An3 Bn3')+' C4 C3')
an(34,'Bb5 An5 Bb5 Cb6 Cn6 Db6 Dn6 Eb6 En6 F6 F#6 Gn6 Ab6 An6 Bb6','C5 Bn4 C5 C#5 D5 Eb5 En5 F5 F#5 G5 G#5 An5 Bb5 Bn5 Cn6',('Bb2+Bb3+Db4+F4','Db3+Db4 F2+F3 Bb2+Bb3 Db2+Db3','F2+F3'),'Bb4','Bb4+F5',('Db4+Bb4+F5','Bb3+Bb4'),('Bb2+Bb3+Db4','Db4 F3 Bb3 Db3','F3'),('Bb2','Db3 F2 Bb2 Db2','F2'),'D3 D3/2 D3/2 D3:2',('F5','Bb4'),('Bb4','F4','Db4'),('Db4','F4'),('Bb3','Bb2'),'Bb4+F5 '+s32('Bb4 C5 Db5 Eb5')+' F5','Db5 r2 '+s32('F4 Eb4 Db4 C4')+' Bb3','Db4+Bb4 r2 '+s32('F4 Eb4 Db4 C4')+' Bb3','Bb2:2 Db4:2> r F3/2 '+s32('Gn3 An3')+' Bb3 Bb2')
an(36,'Ab5 G5 Ab5 An5 Bb5 Bn5 C6 Db6 Dn6 Eb6 En6 F6 Gb6 Gn6 Ab6','Bb4 A4 Bb4 Bn4 C5 C#5 D5 Eb5 En5 F5 F#5 G5 Ab5 An5 Bb5',('Ab2+Ab3+Cb4+Eb4','Cb3+Cb4 Eb2+Eb3 Ab2+Ab3 Cb2+Cb3','Eb2+Eb3'),'Ab4','Ab4+Eb5',('Cb4+Ab4+Eb5','Ab3+Ab4'),('Ab2+Ab3+Cb4','Cb4 Eb3 Ab3 Cb3','Eb3'),('Ab2','Cb3 Eb2 Ab2 Cb2','Eb2'),'r G2/2 G2/2 G2:2',('Eb5','Ab4'),('Ab4','Eb4','Cb4'),('Cb4','Eb4'),('Ab3','Ab2'),'Ab4+Eb5 '+s32('Ab4 Bb4 Cb5 Db5')+' Eb5','Cb5 r2 '+s32('Eb4 Db4 Cb4 Bb3')+' Ab3','Cb4+Ab4 r2 '+s32('Eb4 Db4 Cb4 Bb3')+' Ab3','Ab2:2 Cb4:2> r Eb3/2 '+s32('F3 G3')+' Ab3 Ab2')
# 37・38（36小節の第1バイオリンの Db5 は印刷に♭が無い）
EC=dict(Picc='En6',Fl='G#5+En6',Ob='En5+Bn5',Cl='Db5+Bb5',Fg='En3+G#3+Bn3',HnE='Db5+F5',HnC='Bn4+En5',Tp='G#4+Bn4+En5',Tb='G#3+Bn3+En4',Of='En2')
CE=dict(S='Fb5',A='Cb5',T='Ab4',B='Fb3')
put(37,**{p:x+':8^' for p,x in EC.items()},**{p:f'{x}:4 {x}:4^' for p,x in CE.items()},Tim=tr32('G2',8),Vn1='G#4+Bn4+En5 '+s16('En4 G#4 G#4 Bn4 Bn4 En5 En5 G#5 G#5 Bn5 Bn5 En6 En6 G#6'),Vn2='G#4+Bn4+En5 '+s16('Bn3 En4 En4 G#4 G#4 Bn4 Bn4 En5 En5 G#5 G#5 Bn5 Bn5 En6'),Va='G#3+En4 '+s16('G#3 Bn3 Bn3 En4 En4 G#4 G#4 Bn4 Bn4 En5 En5 G#5 G#5 Bn5'),Vc='En3 '+s16('En4 Bn3 Bn3 G#3 G#3 En3 En3 Bn2 Bn2 G#2 G#2 En2 En2 En3'),Cb='En3:8')
h38=lambda x,y=None: f'{x}:2 {y or x}:4> {y or x}:2'
put(38,**{p:h38(x) for p,x in {**EC,**CE}.items()},Tim=h38('G2'),Vn1=h38('G#6','Bn4+En5'),Vn2=h38('En6','G#4+Bn4'),Va=h38('Bn5','En4+G#4'),Vc=h38('En3','En3+Bn3'),Cb=h38('En3'))
put(39,Picc='Eb6:2',Fl='C6+Eb6:2',Ob='Eb5+C6:2',Ob2='r4 Ab4:2> Ab4:2>',Cl='Dn5+Fn5:2 r2 G4+Eb5:2> F4+D5:2>',Fg='Ab2+Ab3+C4:2 r2 F3:2> F#3:2>',HnE='C5:2',HnC='C5+Eb5:2',Tp='Eb4+C5+Eb5 '+s16('Ab4 Ab4 Ab4 Ab4 Ab4 Ab4')+' Ab4:2',Tb='Ab3+C4+Eb4:2',Of='Ab2:2',Tim='G2:2',S='Eb5:2 Ab4:2',A='C5:2 Ab4:2',T='Ab4:2 Ab3:2',B='Ab3:2 Ab3:2 Db4:2> C4:2>',Vn1='Ab4+Eb5:2 r2 F4+Db5:2> Eb4+C5:2>',Vn2='Eb4+C5:2 r2 F4+Db5:2> Eb4+C5:2>',Va='Eb4+C5:2 r2 Ab4:2> Ab4:2>',Vc='Ab3:2 r2 F3:2> F#3:2>',Cb='Ab3:2 r2 F3:2> F#3:2>')
sig=lambda a,b_: f'{a}/2 {b_}/2 {a}/2 {b_}/2 {a}'
SG=dict(Picc=sig('G6','F#6'),Fl=sig('G5+G6','F#5+F#6'),Ob=sig('G5','F#5'),HnE=sig('E5','D#5'),HnC=sig('G5','F#5'),Tp=sig('G4+G5','F#4+F#5'),Tb=sig('G4','F#4'),S='G5:2 G5:2',A='G4:2 G4:2',T='G4:2 G4:2',Tim='(G2,G2)G2:2>')
ba40=a4('G3','Eb3','Fn3','F#3'); v40=a4('Dn4+Bn4','Eb4+C5','F4+Db5','Eb4+C5')
for b in(40,41,42): put(b,**SG,Ob2=a4('G4','G4','Ab4','Ab4'),Cl=a4('En4+C#5','F4+D5','G4+Eb5','F4+D5'),Fg=ba40,Vc=ba40,Cb=ba40,B=a4('Bn3','C4','Db4','C4'),Vn1=v40,Vn2=v40,Va=a4('G4','G4','Ab4','Ab4'))
ba43=a4('G3','Bb2','C3','Eb3'); v43=a4('Dn4+Bn4','D4+Bb4','C4+Ab4','Bb3+G4')
put(43,Ob2=a4('G4','F4','Eb4','Eb4'),Cl=a4('En4+C#5','En4+Cn5','D4+Bb4','C4+A4'),Fg=ba43,Vc=ba43,Cb=ba43,B=a4('Bn3','Bb3','Ab3','G3'),Vn1=v43,Vn2=v43,Va=a4('G4','F4','Eb4','Eb4'))
ba44=a4('Gb3','An2','C3','D3'); v44=a4('Bb3+Gb4','An3+F4','Gn3+Eb4','C4+D4')
put(44,Ob2=a4('Db4','C4','C4','C4'),Cl=a4('C4+Ab4','Bn3+G4','An3+F4','G#3+E4'),Fg=ba44,Vc=ba44,Cb=ba44,B=a4('Gb3','F3','Eb3','D3'),Vn1=v44,Vn2=v44,Va=a4('Db4','C4','C4','F#3'))
u45='G4 A4 Bn4 C5 D5 En5 F#5 G5 A5 Bn5 C6 D6 En6 F#6 G6'
put(45,Fl='r1/2 '+s16(u45,'~'),Picc='r1/2 '+s16(u45,'~'),Ob2='Bn3',Ob='r4 '+s16('G4 A4 Bn4 C5 D5 En5 F#5 G5','~'),Cl='A3+E4',Fg='G2',B='D3:2> G2:2',Vn1='Bn3+D4/2 '+s16(u45),Vn2='Bn3+D4/2 '+s16(dn(u45)),Va='G3 '+s16('A3 Bn3 C4 D4 En4 F#4 G4 A4 Bn4 C5 D5 En5 F#5 G5'),Vc='G3',Cb='G2')
# 46〜53
a3n=lambda a,b_,c: f'{a}:4 {b_}:2 {c}:2'
def tut(b,L,H,C,he,he2,hc,hc2,tp,tp2,fg,fg2,tb,tb2,of,tim,s,a,t,b_,v,va,vc,cb,ob2,cl2,flt,z=''):
    put(b,Fl=a3n(*[x+str(o) for x,o in L]),Picc=flt,Ob=a3n(*[x+str(o-1) for x,o in L]),Ob2=a3n(ob2,ob2,ob2),Cl=a3n(*C),Cl2=a3n(cl2,cl2,cl2),Fg=a3n(*fg),Fg2=a3n(fg2,fg2,fg2),HnE=a3n(*he),HnE2=a3n(he2,he2,he2),HnC=a3n(*hc),HnC2=a3n(hc2,hc2,hc2),Tp=tp,Tp2=tp2,Tb=a3n(*tb),Tb2=a3n(tb2,tb2,tb2),Of=a3n(of,of,of),Tim=tr32(tim,8),S=a3n(*s),A=a3n(a,a,a),T=a3n(*t),B=a3n(b_,b_,b_),Vn1=K(a3n(*v)),Vn2=K(dn(a3n(*v))),Va=kz(va,8),Vc=K(a3n(*vc)),Cb=cb)
FL2={}                                                                       # 第2フルート（ピッコロと同じ段）
ALLP.append('Fl2'); M['Fl2']=FL2
cg='G2 '+' '.join(['G3']*7); cd=' '.join(['D3']*8)
tut(46,(('Ab',6),('G',6),('Fn',6)),0,('Bb5','A5','G5'),('D5','C5','B4'),'E4',('F5','Eb5','D5'),'G4','G4+Bn4:4 G4+Bn4:4','G4:4 G4:4',('F4','Eb4','D4'),'G2+Bn3',('F4','Eb4','D4'),'G3+Bn3','G2','G2',('Ab5','G5','F5'),'Bn4',('F4','Eb4','D4'),'G3',('Ab6','G6','Fn6'),'Bn3+Bn4',('F4','Eb4','D4'),cg,'Bn4','C#5','(C6)Bn5:8T^')
tut(48,(('F',6),('Eb',6),('D',6)),0,('G5','Fn5','E5'),('B4','A4','G#4'),'E4',('D5','C5','B4'),'G4','F5:4 G4:4','G4:4 G4:4',('D4','C4','Bn3'),'G2+G3',('D4','C4','Bn3'),'G3','G2','G2',('F5','Eb5','D5'),'G4',('D4','C4','Bn3'),'G3',('F6','Eb6','D6'),'G3+G4',('D4','C4','Bn3'),cg,'G4','A4','(Ab5)Gn5:8T^')
tut(50,(('Eb',6),('D',6),('Cn',6)),0,('F5','E5','D5'),('A4','G4','F#4'),'A4',('C5','Bb4','A4'),'F#4','Eb5:4 D5:2 C5:2','F#4:4 F#4:4',('C4','Bb3','A3'),'D2+D3+F#3',('C4','Bb3','A3'),'D3','D2','D3',('Eb5','D5','C5'),'F#4',('C4','Bb3','A3'),'D3',('Eb6','D6','C6'),'F#3+F#4',('C4','Bb3','A3'),cd,'F#4','G#4','(G5)F#5:8T^')
del M['HnE2'][50] # 第1・2ホルンは同じ音
tut(52,(('C',6),('Bb',5),('An',5)),0,('D5','Cn5','B4'),('B4','B4','B4'),'B4',('F#4','G4','A4'),'F#4','C5:4 Bb4:2 A4:2','D4:4 D4:4',('A3','G3','F#3'),'D2+D3',('A3','G3','F#3'),'D3','D2','D3',('C5','Bb4','An4'),'D4',('A3','G3','F#3'),'D3',('C6','Bb5','An5'),'D4',('A3','G3','F#3'),cd,'D4','E4','(Eb5)D5:8T^')
for p in('HnE2','HnC2'): del M[p][52]
c6=lambda a,b_: a+' '+s16(b_,'~')
put(47,Fl='Ab6:4 G6 '+s16('Bn5 C6 C#6 D6 Eb6 En6','~'),Picc='Bn5:4T C6',Ob='Ab5:4 G5 '+s16('Bn4 C5 C#5 D5 Eb5 En5','~'),Ob2='Bn4:4~ C5',Cl='Bb5:4 A5 '+s16('C#5 D5 D#5 E5 F5 F#5','~'),Cl2='C#5:4 D5',Fg='G2+Bn3+F4:4 G2+C4+Eb4:2 (F#4)G4:2>',Fg2='r6 (F#3)G3:2>',HnE='D5:4 C5:2 (D#5)E5:2>',HnE2='E4:6',HnC='F5:4 Eb5:2 (F#5)G5:2>',HnC2='G4:6',Tp='Bn4:4 C5 '+s16('Bn4 C5 C#5 D5 Eb5 En5','~'),Tp2='G4+Bn4:4 G4+C5:2 (F#4)G4:2>',Tb='G3+Bn3+F4:4 G3+C4+Eb4:2 (F#4)G4:2>',Tb2='r6 (F#3)G3:2>',Of='G2:4 G2:2 r2',Tim=tr32('G2',8),S='Ab5:4 G5:2',A='Bn4:4 C5:2',T='F4:4 Eb4:2',B='G3:4 G3:2',Vn1=K('Ab6:4 G6:4'),Vn2=K('Ab5:4 G5:4'),Va=K('Bn3+Bn4:4 C4+C5:4'),Vc=K('F4:4 Eb4:4'),Cb=cg)
put(49,Fl='F6:4 Eb6 '+s16('G5 A5 Bn5 C6 C#6 D6','~'),Picc='G5:4T C6',Ob='F5:4 Eb5 '+s16('G4 A4 Bn4 C5 C#5 D5','~'),Ob2='Bn4:4~ C5',Cl='G5:4 F5 '+s16('A4 B4 C#5 D5 D#5 E5','~'),Cl2='C#5:4~ D5',Fg='G2+Bn3+D4:4 G2+C4:2 (F#4)G4:2>',Fg2='r6 (F#3)G3:2>',HnE='B4:4 A4:2 (D#5)E5:2>',HnE2='E4:4 E4:2 (D#4)E4:2>',HnC='D5:4 C5:2 (F#5)G5:2>',HnC2='G4:4 G4:2 (F#4)G4:2>',Tp='Bn4:4 C5 '+s16('G4 A4 Bn4 C5 C#5 D5','~'),Tp2='G4+Bn4:4 G4+C5:2 (F#4)G4:2>',Tb='G3+Bn3+D4:4 G3+C4:2 (F#4)G4:2>',Tb2='r6 (F#3)G3:2>',Of='G2:4 G2:2 (F#3)G3:2>',Tim=tr32('G2',8),S='F5:4 Eb5:2',A='Bn4:4 C5:2',T='D4:4 C4:2',B='G3:4 G3:2',Vn1=K('F6:4 Eb6:4'),Vn2=K('F5:4 Eb5:4'),Va=K('Bn3+Bn4:4 C4+C5:4'),Vc=K('D4:4 C4:4'),Cb=cg)
put(51,Fl='Eb6:4 D6 '+s16('F#5 G5 G#5 A5 Bb5 Bn5','~'),Picc='F#5:4T G5',Ob='Eb5:4 D5 '+s16('F#4 G4 G#4 A4 Bb4 Bn4','~'),Ob2='F#4:4~ G4',Cl='F5:4 E5 '+s16('G#4 A4 A#4 B4 C5 C#5','~'),Cl2='G#4:4~ A4',Fg='D2+D3+F#3+C4:4 D2+D3+G3+Bb3:2 (C#4)D4:2>',Fg2='r6 (C#3)D3:2>',HnE='A4:4 G4:2 (A#4)B4:2>',HnC='C5:4 Bb4:2 (C#5)D5:2>',HnC2='F#4:4 G4:2',Tp='Eb5:4 D5 '+s16('F#4 G4 G#4 A4 Bb4 Bn4','~'),Tp2='F#4:4 G4:2 (C#5)D5:2>',Tb='D3+F#3+C4:4 D3+G3+Bb3:2 (C#4)D4:2>',Of='D2:4 D2:2 (C#3)D3:2>',Tim=tr32('D3',8),S='Eb5:4 D5:2',A='F#4:4 G4:2',T='C4:4 Bb3:2',B='D3:4 D3:2',Vn1=K('Eb6:4 D6:4'),Vn2=K('Eb5:4 D5:4'),Va=K('F#3+F#4:4 G3+G4:4'),Vc=K('C4:4 Bb3:4'),Cb=cd)
for b in(46,47,48,49,50,51,52): FL2[b]=M['Picc'][b]
put(53,Fl='C6:4 Bn5:4',Picc='D5:4T Fn5',Fl2='D5:4T Fn5',Ob='C5:4 Bn4 '+s16('D4 Eb4 En4 F4 F#4 G4','~'),Ob2='Fn4:4^ Fn4',Cl='D5:4 C#5 '+s16('E4 F4 F#4 G4 G#4 A4','~'),Cl2='G4:4^ G4',Fg='G2+D3+G3:4^ G2+D3+G3',HnE='D5:4^ D5',HnC='G4+D5:4^ G4+D5',Tp='C5:4~ Bn4',Tp2='D4+Fn4:4^ D4+Fn4',Tb='G3:4^ G3',Of='G2:4^ G2',Tim=tr32('G2',8),S='C5:4 Bn4:2',A='Fn4:4 Fn4:2',T='D4:4 D4:2',B='G2:4 G2:2',Vn1=K('C6:4 Bn5:4'),Vn2=K('C5:4 Bn4:4'),Va=kz('G3+Fn4',8),Vc=kz('G3',8),Cb=e8('G2:8'))
# 54〜62
put(54,Fl='(C5)Bn4:8T^',Ob='Ab4:2',Cl='Bb4:2',HnC='G3:8^',Tim=tr32('G2',8),A=a3n('Ab4','G4','F4'),T=a3n('Bn3','Bn3','Bn3'),B=a3n('F3','Eb3','D3'),Vn1=K(a3n('Ab4','G4','F4')),Vn2=kz('Bn3',8),Va=kz('G3',8),Vc=K(a3n('F3','Eb3','D3')),Cb='G2:8^')
put(55,Fl='Bn4:4T C5',Ob='r5 '+s16('Bn3 C4 C#4 D4 Eb4 En4','~'),Cl='r5 '+s16('C#4 D4 D#4 E4 F4 F#4','~'),HnC='G3:8^',Tp='r3 G3/2 G3/2 G3:2',Tim=tr32('G2',8),S='r4 G4:3 G4',A='Ab4:4 G4:2',T='Bn3:4 C4:2',B='F3:4 Eb3:2',Vn1=K('Ab4:4 G4:4'),Vn2=K('Bn3:4 C4:4'),Va=kz('G3',8),Vc=K('F3:4 Eb3:4'),Cb='G2:8^')
put(56,Ob='F4:2',Cl='G4:2',HnC='G3:8^',Tim=tr32('G2',8),S='G4:4 G4:2',A=a3n('F4','Eb4','D4'),T=a3n('G3','G3','G3'),B=a3n('D3','C3','Bn2'),Vn1=K(a3n('F4','Eb4','D4')),Vn2=kz('G3',8),Va=kz('G3',8),Vc=K(a3n('D3','C3','Bn2')),Cb='G2:8^')
put(57,Cl='r5 '+s16('A3 B3 C#4 D4 D#4 E4','~'),HnC='G3:8',Tp='r3 G3/2 G3/2 G3:2',Tim=tr32('G2',8),S='r4 G4:3 G4',A='F4:4 Eb4:2',T='Bn3:4 C4:2',B='D3:4 C3:2',Vn1=K('F4:4 Eb4:4'),Vn2=K('Bn3:4 C4:4'),Va=kz('G3',8),Vc=K('D3:4 C3:4'),Cb='G2:8')
put(58,Fl='(G4)F#4:8T^',Cl='F4:2',Fg='D2:8^',Tim=tr32('D3',8),S='F#4:4 F#4:2',A=a3n('Eb4','D4','C4'),T=a3n('F#3','F#3','F#3'),B=a3n('C3','Bb2','A2'),Vn1=K(a3n('Eb4','D4','C4')),Va=kz('F#3',8),Vc=K(a3n('C3','Bb2','A2')),Cb='D3:8^')
put(59,Fl='F#4:4T G4:2',Cl='r5 '+s16('G#3 A3 Bb3 Bn3 C4 C#4','~'),Fg='D2:8^',Tb='r3 D3/2 D3/2 D3:2',Tim=tr32('D3',8),S='r4 D4:3 D4',A='Eb4:4 D4:2',T='F#3:4 G3:2',B='C3:4 Bb2:2',Vn1=K('Eb4:4 D4:4'),Vn2=K('A3:4')+' D4:2',Va=K('F#3:4 G3:4'),Vc=K('C3:4 Bb2:4'),Cb='D3:8^')
put(60,Fl='(Eb4)D4:8T^',Cl='D4:2',Fg='D2:8~',Tim=tr32('D3',8),S='D4:4 D4:2',A=a3n('C4','Bb3','A3'),T=a3n('D3','D3','D3'),B=a3n('A2','G2','F#2'),Vn1=K(a3n('C4','Bb3','A3')),Va=kz('D3',8),Vc=K(a3n('A2','G2','F#2')),Cb='D3:8')
put(61,Fl='D4:4T Fn4:2',Cl='r5 '+s16('E3 F3 F#3 G3 G#3 A3','~'),Fg='G2:8',Tb='r3 D3/2 D3/2 D3:2',Tim=tr32('G2',8),S='r4 D4:3 D4',A='C4:4 Bn3:2',T='Fn3:4 F3:2',B='G2:4 G2:2',Vn1=K('C4:4 Bn3:4'),Vn2=kz('G3',8),Va=kz('Fn3',8),Vc=kz('G2',8),Cb=kz('G2',8))
put(62,Cl='Bb3:2',S='D4:4 D4:2',Vn1=kz('Bn3',8),Vn2='Bn3:2',Va=K(a3n('Ab3','G3','F3')),Vc=K(a3n('F3','Eb3','D3')),Cb=kz('G2',8))
# 63〜73
def st(b,v1,v2,va,vc,cb,**k): put(b,**{p:K(s) for p,s in(('Vn1',v1),('Vn2',v2),('Va',va),('Vc',vc),('Cb',cb)) if s},**k)
st(63,'Bn3:4 C4:4','','Ab3:4 G3:4','F3:4 Eb3:4','G2:8',Fg='r5 '+s16('G2 A2 Bb2 Bn2 C3 C#3','~'))
st(64,'F4:4 Eb4:2 D4:2','Bn3:4 C4:2 D4:2','G3:8','D3:4 C3:2 Bn2:2','G2:8',Fg='D3:2',T='G3:6 G3:2')
st(65,'F4:4 En4:4','G3:8','C4:8','C3:8','C3:8',Cl='r5 '+s16('A3 Bb3 Bn3 C4 C#4 D4','~'),T='G3:4 G3:4')
st(66,'En4:8','Db4:4 C4:2 Bb3:2','Bb3:4 Ab3:2 G3:2','C3:8','C3:8',Cl='Eb4:2')
st(67,'En4:4 F4:4','Db4:4 C4:4','Bb3:4 Ab3:4','C3:8','C3:8',Fg='r5 '+s16('C3 D3 Eb3 En3 F3 F#3','~'))
st(68,'Bb4:4 Ab4:2 G4:2','En4:4 F4:2 G4:2','C4:8','G3:4 F3:2 En3:2','C3:8',Fg='G3:2',A='C4:6 C4:2')
st(69,'Bb4:4 An4:4','C4:8','Eb4:8','F3:8','F3:8',Cl='r5 '+s16('D4 Eb4 En4 F4 F#4 G4','~'),A='C4:4 C4:4')
st(70,'A4:8','Gb4:4 F4:2 Eb4:2','Eb4:4 Db4:2 C4:2','F3:8','F3:8',Cl='Ab4:2')
st(71,'A4:4 Bb4:4','Gb4:4 F4:4','Eb4:4 Db4:4','F3:8','F3:8',Fg='r5 '+s16('F3 G3 Ab3 An3 Bb3 Bn3','~'))
st(72,'Eb5:4 Db5:2 C5:2','A4:4 Bb4:2 C5:2','F4:8','C4:4 Bb3:2 A3:2','F3:8',Fg='C4:2',S='F4:6 F4:2')
st(73,'Eb5:4 D5:4','F4:4 F4:4','Ab4:4 Ab4:4','Bb3:4 Bb3:4','Bb3:4 Bb3:4',Cl='r5 '+s16('E4 F4 G4 A4 Bb4 C5','~'),Fg='r5 '+s16('D3 Eb3 F3 G3 Ab3 Bb3','~'),S='F4:4 F4:4')
# 74〜88: ひそひそ声の所
gr=lambda g,n: f'r2 ({g}){n}:2 r2 ({g}){n}:2'
def wh(b,last,g,n,hp,hg,hn,cl,fg,low,tb,tim,v,vn): # cl・fg はそれぞれ (上の声 3つ, 下の声 3つ)
    f=lambda a: [f'{a[0]}:2 r2 {a[1]}:2 {a[2]}:2',f'{a[0]}:2 r2 {a[1]}:2']; ch=lambda P: [f'{y}+{x}' for x,y in zip(*P)]
    for i in range(last):
        A_=lambda P: f(P[0] if i<2 else ch(P))[i%2]; va=tuple([re.sub(r'\d',lambda m: str(int(m[0])+1),x) for x in z] for z in fg)
        put(b+i,Picc=gr(g,n),Fl=gr(g,n),Ob=gr(g,n),**{hp:gr(hg,hn)},Cl=A_(cl),Fg=A_(fg),Va=A_(va),Cb=A_(va),Tim=f'r3 {tim}/2 {tim}/2 {tim}',Vn1=s16(f'{v} {vn} {v} {vn}','~')+f' {v}',Vn2=s16(f'{v} {vn} {v} {vn}','~')+f' {v}',Vc='r4 '+s16(dn(f'{v} {vn} {v} {vn}'),'~')+f' {dn(v)}')
    M['Fg2'][b]=low+':8'; M['Tb'][b]=tb+':8'
a_=(('Bb3','Ab3','G3'),('G3','F3','E3')),(('Ab2','Gb2','F2'),('F2','Eb2','D2'))
wh(74,4,'A4','Bb4','HnE','F#4','G4',*a_,'Bb1','Ab2+Bb2','Bb2','Bb3','A3'); wh(78,4,'A4','Bb4','HnE','F#4','G4',*a_,'Bb1','Ab2+Bb2','Bb2','Bb3','A3')
wh(82,4,'Bn4','C5','HnC','B4','C5',(('C4','Bb3','An3'),('A3','G3','F#3')),(('Bb2','Ab2','Gn2'),('G2','F2','En2')),'C2','Bb2+C3','C3','C4','Bn3')
wh(86,3,'C#5','D5','HnC','C#5','D5',(('D4','C4','Bn3'),('B3','A3','G#3')),(('C3','Bb2','An2'),('A2','G2','F#2')),'D2','C3+D3','D3','D4','C#4')
for p,o in(('S',3),('A',3),('T',2),('B',2)):
    x,y,z=f'Bb{o}',f'C{o+1}',f'D{o+1}'
    M[p].update({78:f'{x}:2 r5 {x}',79:f'{x}:2 {x}:2',80:f'{x}:2 r5 {x}',81:f'{x}:2 {x}:2',82:f'r4 {y}:3 {y}',83:f'{y}:7 {y}',84:f'{y}:7 {y}',85:f'{y}:2 {y}:2',86:f'r4 {z}:3 {z}',87:f'{z}:7> {z}',88:f'{z}:7> {z}'})
    e=f'Eb{o+1}'; M[p].update({89:e+':8^',90:e+':8~',91:e+':2'})
M['Cl'][89]='A3+F4:4'; M['Fg'][89]='C2+C3:4'
for p,x in(('Vn1','Eb4'),('Vn2','G3'),('Va','C3+C4'),('Vc','C2'),('Cb','C3')): M[p].update({89:x+':8^',90:x+':8^',91:x+':2'})
# 大太鼓: x=打つ >=強く t=トレモロ
GCA={**{b:((2,'>'),(6,'>')) for b in(11,12)},**{b:((6,'>'),) for b in(21,22,25,26)}}
GCT=[(46,0,53,4)] # 46〜52小節と53の前半はトレモロ、最後に1つ
S=[(p,fit(d)) for p,d in M.items() if d]
SING=('S','A','T','B','S2','A2','T2')
PART=dict(Ob2='Ob',Cl2='Cl',Fg2='Fg',Fl2='Fl',HnE='Hn',HnE2='Hn',HnC='Hn',HnC2='Hn',Tp2='Tp',Tb2='Tb',Of='Tb',**{p:'S' for p in SING})
W_=[(1,104),(4,108),(5,100),(8.9,104),(9,108),(10.9,100),(11,108),(20.9,102),(21,96),(24,98),(24.9,106),(25,98),(28.9,106),(29,86),(30.9,96),(31,106),(38.9,106),(39,100),(39.3,70),(39.9,72),(40,94),(43,90),(44.9,86),(45,82),(45.9,108),(46,112),(52.9,112),(53,102),(53.9,78),(54,64),(55.9,60),(56,58),(57.9,50),(58,48),(59.9,42),(60,40),(62.9,36),(63,40),(73.9,46),(74,44),(88.9,44),(89,34),(91.9,32)]
S_=[(1,104),(4,108),(5,96),(8.9,102),(9,106),(10.9,102),(11,108),(20.9,104),(21,98),(24,98),(24.9,108),(25,100),(28.9,108),(29,78),(30.9,92),(31,106),(38.9,106),(39,100),(39.3,74),(39.9,76),(40,94),(43,92),(44.9,88),(45,82),(45.9,104),(46,104),(52.9,104),(53,96),(53.9,72),(54,60),(55.9,56),(56,54),(57.9,46),(58,46),(59.9,40),(60,40),(62.9,34),(63,38),(67,40),(72,46),(73.9,44),(74,48),(88.9,50),(89,44),(91.9,38)]
C_=[(3,108),(9.9,110),(13,108),(19.9,110),(21,104),(24.9,110),(25,104),(28.9,110),(29,92),(31,108),(38.9,108),(39,96),(39.4,82),(39.9,82),(40,98),(44.9,92),(45,92),(46,112),(52.9,112),(53,100),(53.9,84),(54,72),(57.9,62),(58,58),(60,52),(62.9,46),(64,48),(73.9,54),(78,52),(86,56),(88.9,56),(89,46),(91.9,40)]
G={p:W_ for p in('Fl','Picc','Ob','Cl','Fg','Hn','Tp','Tb','Tim')}; G.update({p:S_ for p in('Vn1','Vn2','Va','Vc','Cb')}); G['S']=C_
BAL={'HnE':-4,'HnE2':-4,'HnC':-4,'HnC2':-4,'Tp':-10,'Tp2':-10,'Tb':-9,'Tb2':-9,'Of':-8,'Picc':-12,'Tim':-2,'Vn2':-2,'Va':0,'Vc':2,'Cb':2,'T2':-3,'S2':-3,'A2':-3}
def conc(p,s): k,dk=TR.get(p,(0,0)); return pitch(s,-2+dk)+k
TRL={}
for b,p,e_ in[(31,('Picc',),('An5','Bn5')),(33,('Picc',),('G5','An5')),(35,('Picc',),('F#5','G5'))]+[(b,('Fl2','Picc'),x) for b,x in((46,('An5','Bn5')),(48,('F#5','G5')),(50,('En5','F#5')),(52,('C#5','D5')))]+[(54,('Fl',),('A#4','Bn4')),(58,('Fl',),()),(60,('Fl',),('C#4','D4'))]+[(b,(p,),x) for b in(23,27) for p,x in(('Fl',('G#5','A5')),('Ob',('G#5','A5')),('Ob2',('G#4','A4')),('Cl',('A#5','B5')),('Cl2',('A#4','B4')))]:
    for q_ in p: TRL[q_,b]=(1,[conc(q_,x) for x in e_])
VI={p:i for i,(p,_) in enumerate(S)}
def E(): return [(p,vi,b,x,d,K_,t,m if p not in SING or '~' in m or 'g' in m or d<=1 else m+'~') for p,vi,b,x,d,K_,t,m in events(S,TR,key,BAR)] # 歌はつなぐ
def notes():
    N=perform(E(),PART,G,BAL,BAR,TRL,.75); add=lambda b,x,d,v: N.append(((b-1)*BAR+Q(x),Q(d),'Dr',36,v))
    for b,L in GCA.items():
        for x,_ in L: add(b,x,2,120 if b<20 else 110)
    for b in range(46,54):
        n=32 if b<53 else 16
        for i in range(n): add(b,Q(i,4),Q(1,4),(74 if i%2 else 82)-(0 if b<53 else i))
    add(53,4,2,62)
    return sorted(N)
PZ=[(Q(0),p,'arco') for p in('Va','Cb')]+[(Q(73*BAR)-Q(1,8),p,'pizz') for p in('Va','Cb')]+[(Q(88*BAR)-Q(1,8),p,'arco') for p in('Va','Cb')]
T1=[(1,0,160),(44,0,150),(44,4,138),(44,6,126),(45,0,160),(89,0,152),(90,0,144)] # (小節, 位置, 4分音符の速さ)
TEMPO=[((b-1)*BAR+Q(x),v) for b,x,v in T1]; END=91*BAR
if __name__=='__main__':
    for p,d in S:
        if TR.get(p,(0,0))[1]==0:
            for b,s in d.items():
                pass
    N=notes(); J=save(sys.argv[1],'ヴェルディ レクイエム 怒りの日',N,TEMPO,BAR,PZ,END)
    from collections import Counter; print(len(J),'音',Counter(n[2] for n in J))
    if len(sys.argv)>2:
        for r in clashes(perform(E(),PART,G,BAL,BAR,{k:(0,[]) for k in TRL}),BAR,1): print(*r)
