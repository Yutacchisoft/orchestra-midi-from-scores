# サティ ジュ・トゥ・ヴー（あなたが欲しい）ピアノ版: 印刷譜(IMSLP #08126)を見て書き起こし。「|」は声部の分かれ目、「!」は左の段に書かれた旋律
import sys; from piano import *
R={};L={}
def put(a,rs,ls):
    rs=[x.strip() for x in rs.strip().split('\n')]; ls=[x.strip() for x in ls.strip().split('\n')]; assert len(rs)==len(ls),(a,len(rs),len(ls))
    for i,(x,y) in enumerate(zip(rs,ls)): assert a+i not in R; R[a+i]=x; L[a+i]=y
def cp(a,b,n):
    for i in range(n): R[a+i]=R[b+i]; L[a+i]=L[b+i]
EG='r:1 E4+G4 E4+G4'; BF='r:1 B3+F4 B3+F4'
put(1,'''r:1 E4 G4
A3+D4:3
A3+A4:2^ E3+E4:1 | C4+E4:2^ r:1
G3+G4:3~^ | B3~:3 | E4:3
G3+G4:1 r r | B3+D4 r r''','''r:3
G2+F3:3
G2+E3:3
G2~+F3:3
G2+F3:1 r r | G1:1 r r | !r:1 E3 G3'''.replace('G2~+F3','G2+F3'))
R[4]='G3+G4:3~^ | E4:3 | B3:3~'
bs=lambda *n:'\n'.join('o'+x+':1 r r' for x in n)
put(6,f'''D4:3 | {EG}
C4:2 E4:1 | r E4+G4 r
B3:3 | {EG}
A3:3 | {EG}
B3:3 | {EG}
A3:2 r:1 | r E4+G4 r
B3:3~ | r F4+G4 F4+G4
B3:1 r r
G3:3~ | {BF}
G3:1 r r
A3:3~ | {BF}
A3:1 r r
G3:2 F3:1~ | r B3+F4 r
F3:1 G3:2 | r:1 r B3+F4
r:3
r:1 E4 G4''',bs('C2','G1','C2','G1','C2','G1')+' | !r:1 r E3\n'+bs('D2','G1')+' | !r:1 D3 E3\n'+bs('D2','G1')+' | !r:1 D3 E3\n'+bs('D2','G1')+' | !r:1 D3 E3\n'+bs('D2','G1')+'\n!E3+E4:3 | r:1 G3+C4 G3+C4 | oC2:1 r r\n!D3+D4:1 E3 G3 | oB1:1 r r')
put(22,f'''oD4:3 | {EG}
oC4:2 oE4:1 | r E4+G4 r
oB3:3 | {EG}
oA3:3 | {EG}
oB3:3 | {EG}
oA3:2 oG3:1 | r E4+G4 r
oA3:3 | r:1 C4+F4 C4+F4
D4:1 F4 G4
oA3:1 oB3 oC4
oD4:1 oE4 oF4
oG4:1 oE4 oC4
oA3:1 oC4 oE4
oG3:2 oF3:1 | r C4+E4 r
r:3
r:3
F#4:1 B4 C5''',bs('A1','G1','C2','G1','C2','G1')+'''
D2:1 r r
F2:1 r r
oG1:1 r r | r F3+A3 E3+G3
oF1:1 r r | r G3+B3 A3+C4
oE1:1 r r | r G3+C4 A3
oF#1:1 r r | r A3 C4 | r F#3:2
oG1:1 r oA1
!E3+E4:1 D3+D4:2 | oF1:1 oG1 r | r r F3+B3
!C3+C4:3~ | !r:1 D4 E4 | oC1:1 r r
C3+C4:1 r r | oD1:1 r oE1''')
put(38,'''E4:3~
E4:1 E4 F#4
D4:3~
D4:1 F#4 G4
oD4:2 oD4:1~ | r F#4+C5:2
oD4:1 oD4:2 | F#4+C5:2 F#4+C5:1
oE4:3 | r:1 G4+B4 G4+B4
oD4:1 oB3 oC4
E4:3~
E4:1 E4 F#4
D4:3~
D4:1 oB3 oG3
oF#3:2 oF#3:1~ | r A#3+E4:2
oF#3:1 oF#3:2 | A#3+E4:2 A#3+E4:1
oB3:3 | r:1 D4+F#4 D4+F#4
oD4:1 oB3 oC4 | r E4+G4:2
r:3
r:3
r:3
r:1 oF#3 oG3
oD4:2 oD4:1~ | r F#4+C5:2
oD4:1 oD4:2 | F#4+C5:2 F#4+C5:1
oF#4:3 | r:1 G4+B4 G4+B4
oE4:1 oD4 oB3
r:3
r:3
r:3
r:1 oG3 oF#3
oE3:1 oG3 oC4 | G3+C4:2 r:1
oD4:3 | r:1 F#4+C5 F#4+C5
oG4:3~ | r:1 F4+D5~ E4+E5
oG4:1/2 r r:1 r | F4+D5:1/2 r r:2''','''A2:1 r r | r F#3+C4 F#3+C4
D2:1 r r
G2:1 r r | r G3+B3 G3+B3
D2:1 r r
oA1:1 r r | r F#3+C4:2
oD2:1 r r | r F#3+C4:2
oG1:1 r r | r G3+B3:2
oD2:1 r r
A2:1 r r | r F#3+C4 F#3+C4
D2:1 r r
G2:1 r r | r G3+B3 G3+B3
D2:1 r r
oF#1:1 r r
oC#2:1 r r
oD2:1 r r
oC2:1 r oB1
!E3+E4:3~ | oA1:1 r r | r F#3+C4 F#3+C4
!E3+E4:1 E3+E4 F#3+F#4 | oD1:1 r r
!D3+D4:3~ | oG1:1 r r | r G3+B3 G3+B3
!D3+D4:1 r r | oD1:1 r r
oA1:1 r r | r F#3+C4:2
oD2:1 r r | r F#3+C4:2
oG1:1 r r | r G3+B3:2
oD2:1 r r
!E3+E4:3~ | oA1:1 r r | r F#3+C4 F#3+C4
!E3+E4:1 E3+E4 F#3+F#4 | oD1:1 r r
!D3+D4:3~ | oG1:1 r r | r G3+B3 G3+B3
!D3+D4:1 r r | oD1:1 r r
oA1:1 r r
oAb1:1 r r | r Ab3+C4:2
G2:3 | r:1 A3+C4 G3+B3
G2:1/2 r r:2 | G3+B3:1/2 r r:2 | !r:1 E3 G3''')
R[68]='oG4:3~ | r:1 F4+D5 E4+E5'
cp(70,6,30); R[100]='r:3'; L[100]='!C3+C4:3~ | oC1:1 r r | r E3+G3 E3+G3'; R[101]='C4:1/2 D4 E4 F4 G4 A4'; L[101]='C3+C4:1 r r'
X='{0}:1~ {0}:3/4 {1}:1/4 {2}:1'; c1='E4+Bb4+D5'; O='oC2:1 r r'
put(102,f'''{X.format(c1,c1,c1)}
r:1 G4~ G4:3/4 E4:1/4
{X.format('D4+A4+C5','Db4+A4+C5','C4+A4+C5')}
r:1 F4~ F4:3/4 D4:1/4
Bb4:2 Bb4:1~
Bb4:1 Bb4~ Bb4:3/4 Bb4:1/4
A4:1~ A4:3/4 G4:1/4 F4:1~
F4:3/4 D4:1/4 C4:1 E4:1/2 G4
{X.format(c1,c1,c1)}
r:1 G4~ G4:3/4 E4:1/4
{X.format('D4+A4+C5','Db4+A4+C5','C4+A4+C5')}
r:1 F4~ F4:3/4 D4:1/4
Bb4:1 A4 Bb4
A4:1 G4 Bb4
A4:2 G4:1
F4:1 E4:1/2 F4 G4 A4
F4:1~ F4:3/4 oF4:1/4 oF4:1''',f'''G2+G3:3 | r:1 Bb3+C4:2
{O}
F2+F3:3 | r:1 A3+C4:2
{O}
Gb3:3 | r:1 Db4+E4:2
G3:3 | r:1 C4+E4:2
F3:3 | r:1 A3+C4:2
{O}
G2+G3:3 | r:1 Bb3+C4:2
{O}
F2+F3:3 | r:1 A3+C4:2
{O}
Db3:1 r r | r Db4+F4 r
C3:1 r r | r D4+F4 D4+F4
C3:1 r r | r Bb3+E4:2
oF1:1 r r
oF1:1~ oF1:3/4 oF1:1/4 oF1:1''')
AE='r:1 A3+Eb4 A3+Eb4'
def D8(a,r5,l5):
    put(a,'\n'.join(['r:3 | r:1 Bb3+D4 r','r:3 | r:1 r Bb3+D4','r:1 r C4~ | r D4+F4 r','C4:1 D4:2 | r:1 r Bb3+F4']+r5),'\n'.join(['!F3:2 G3:1~ | Bb2:3','!G3:1 A3:2 | F2:1 r r','!Bb3:3 | Bb2:3','F2:1 r r']+l5))
e1=['F4:2 D4:1 | r A3+Eb4 r','C4:1 G3 A3',f'oF3:3~ | {AE}',f'oF3:2 r:1 | {AE}']; l1=['C3:3','F2:1 r r','oC2:3','oF1:1 r r']
D8(119,e1,l1); D8(127,['Bb4:2 A4:1 | r Bb3+Eb4+G4 r','G4:2 A4:1 | r Bb3+Eb4 r','G4:3 | r:1 Bb3+Eb4 Bb3+Eb4',f'F4:2 r:1 | {AE}'],l1); D8(135,e1,l1)
D8(143,['G4:2 Bb4:1 | r Bb3+C4 r','A4:2 oD4:1 | r A3+Eb4 r','oBb3:3~ | r:1 D4+F4 D4+F4','oBb3:2 r:1 | C4:1/2 D4 E4 F4 G4 A4'],['oEb1:1 r r','oF1:1 r r','oBb1:1 r r','oBb2:2 oA2:1'])
cp(151,102,15); R[166]='F4:1 E4 G4'; L[166]='oF1:1 r r | !r:1 E3 G3'
cp(167,6,64); R[230]='oG4:1/2 r E4:1 G4 | F4+D5:1/2 r r:2'
M=' | !r:1 oD3 oE3'
put(231,f'''oD4:3 | {EG}
oC4:2 oE4:1 | r E4+G4 r
oB3:3 | {EG}
oA3:3 | {EG}
oB3:3 | {EG}
oA3:2 r:1 | r C4+E4 r
oB3:3~ | r:1 F4+G4 F4+G4
oB3:1 r r
oG3:3~ | {BF}
oG3:1 r r
oA3:3~ | {BF}
oA3:1 r r
oG3:2 oF3:1~ | r B3+F4 r
oF3:1 oG3:2 | r:1 r B3+F4''',bs('C2','G1','C2','G1','C2','G1')+' | !r:1 r oE3\n'+bs('D2','G1')+M+'\n'+bs('D2','G1')+M+'\n'+bs('D2','G1')+M+'\n'+bs('D2','G1'))
cp(245,20,16); put(261,'''r:3
r:3
r:3
r:3
oG3:3 | r:1 B3+F4 B3+F4
oC4:3~ | r:1 E4+G4 E4+G4~
oC4:1 r r | E4+G4 r r''','''!oC3:3~ | oC1:1 r r | r E3+G3 E3+G3
!oC3:1 oD3 oE3 | oC1:1 r r
!oB2:2 oG2:1 | oE1:1 r r | r E3+G3 r
!oD3:3 | oF1:1 r r | r A3+C4 A3+C4
oD1:1 r r
oC1:1 r r | r C3+E3+G3:2~
oC1:1 r r | C3+E3+G3 r r''')
assert sorted(R)==list(range(1,268))
if __name__=='__main__' or len(sys.argv)>1:
    r=lambda a,b:list(range(a,b+1)); order=r(1,117)+r(102,116)+r(118,267); at={}
    for i,b in enumerate(order,1): at.setdefault(b,i)
    dy=[];tp=[]
    def d(b,x,v): dy.append((at[b],x,v))
    def t(b,x,v): tp.append((at[b],x,v))
    def sec(b,base,n,sp): # 8小節の句ごとにふくらむ
        for q in range(0,n,8):
            u=base+(q//8%4)*2
            for o,x,v in ((0,0,u),(3,0,u+8),(5,0,u+5),(7,2,u-2)): d(b+q+o,x,v)
        t(b,0,sp)
        for q in range(0,n,8):
            if q: t(b+q,0,sp)
            t(b+q+6,2,sp*.96); t(b+q+7,1,sp*.9)
    d(1,0,56); d(3,0,64); d(5,0,52); t(1,0,96); t(4,0,84); t(5,0,92)
    A=172
    def sA(b): sec(b,54,16,A); sec(b+16,64,16,A)
    def sB(b): sec(b,56,16,A*.95); sec(b+16,64,16,A*.95)
    sA(6); sB(38); tp[:]=[q for q in tp if q[0]<at[67]]; t(67,0,130); t(68,1,112); t(69,0,96); t(69,1,104)
    sA(70); sec(102,74,16,A*1.03); n=at[102]+16
    k=len(dy); m=len(tp)
    for q in dy[-8:]: dy.append((q[0]+16,q[1],q[2]))
    for q in [q for q in tp if at[102]<=q[0]<at[102]+16]: tp.append((q[0]+16,q[1],q[2]))
    sec(119,60,32,A); sec(151,74,16,A*1.03); tp[:]=[q for q in tp if q[0]<at[164]]; t(164,0,150); t(165,0,132); t(166,0,112); t(166,1,120)
    sA(167); sB(199); tp[:]=[q for q in tp if q[0]<at[228]]; t(228,0,130); t(229,1,112); t(230,0,92); t(230,1,100)
    sec(231,58,16,A); sec(247,68,8,A); t(255,0,A); d(255,0,68); d(257,0,76); d(259,0,68); d(261,0,58); d(262,0,56); d(265,0,46); d(267,0,40); t(259,2,A*.93); t(261,0,A*.9); t(263,0,146); t(264,0,126); t(265,0,108); t(266,0,92); t(267,0,76)
    ped=lambda b,x: 3
    build(sys.argv[1],'サティ ジュ・トゥ・ヴー（あなたが欲しい）',R,L,order,lambda b:Q(3),dy,tp,ped,[[0,6]],lhk=.72,lim=1)
