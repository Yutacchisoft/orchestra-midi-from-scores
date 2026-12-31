# ショパン 練習曲 作品10-3「別れの曲」: 印刷譜（#113278、Breitkopf und Härtel 1880）を見て書き起こし。4分音符=1、1小節=2（0は最初の8分音符1つ）
# 音名は調号どおり（臨時記号のある音だけ n # ## を付ける。同じ小節で効きつづける音にも付ける）。くり上げの記号は K() が付ける
import re
from fractions import Fraction as Q
SH=dict.fromkeys('FCGD','#')
def K(s):
    def f(m):
        a,b,c=m.groups(); b=b or SH.get(a,''); return a+('' if b=='n' else b)+c
    return re.sub(r'([A-G])(n|##|#)?(\d)(?!/)',f,s)
R={};L={}
def S(s): # 16分音符のならび
    w=s.replace('/',' ').split(); return w[0]+':1/4 '+' '.join(w[1:])
def B(b,r,l): R[b]=K(r); L[b]=K(l)
def lo(a,x,b,y): return f'{a}:1 {b}:1 | r:1/4 {x}:1/2 {x}:1/4 r:1/4 {y}:1/2 {y}:1/4'
def T3(s): w=s.split(); return w[0]+':1/6 '+' '.join(w[1:])
B(0,'B3:1/2','r:1/2')
g=S('G3 B3 G3 B3 A3 B3 A3 B3 '); h=S('A3 B3 A3 B3 G3 B3 G3 B3 ')
EB=lo('E2','B2','B1','B2'); BE=lo('B1','B2','E2','B2'); q='A3+C4 B3+D4 A3+C4 B3+D4 '
B(1,'E4:1/2 D4:1/4 E4 D4+F4:1~',g+'| '+EB)
B(2,'F4:1/4 G4 G4 F4 G4:1~ | D4:1/2 D4 E4:1',h+'| '+BE)
B(3,'G4:1/4 A4 A4 G4 C5:3/4 B4:1/4 | '+S('G3 E4 B3 E4 D4 A4 B3 D4'),EB)
B(4,'A4:1/4 G4 D4 E4 F4:1~ | '+S('B3 E4 G3 B3')+' r:1','r:1 '+S(q)+'| '+EB)
B(5,'F4:1/4 G4 G4 F4 E4:1',S(q+'G3 B3 G3 B3 ')+'| '+BE)
B(6,S('G4 A4 F4 G4 A4 B4 G4 A4')+' | '+S('Dn4 E4 Dn4 E4 C4 E4 C4 E4'),lo('E2','E3','A2','E3'))
B(7,'C5:1/2 F4:1 g(A#4)G4:1/4 F4~ | '+S('C4 E4 C4 E4 B3 E4 B3 E4'),lo('A2','F3','B2','F3'))
B(8,'F4:1/2 g(A#4)G4:1/4 F4 D4+B4:1 | '+S('A#3 E4 A#3 E4')+' r:1','r:1 '+S('An3 B3 An3 B3')+' | '+lo('C3','F3','B2','F3'))
B(9,'E4+G4:1/2 D4:1/4 E4 D4+F4:1~',g+'| '+EB)
for a in range(10,14): R[a]=R[a-8]; L[a]=L[a-8]
B(14,S('B4 C5 C5 B4 A4 B4 G4 A4')+' | '+S('Dn4+F4 E4+G4 Dn4+F4 E4+G4 C4 E4 C4 E4'),lo('E2','E3','A2','E3'))
B(15,S('D5 E5 E5 D5 C5 D5 B#4 C5')+' | '+S('F4+B#4 G4 F4+A#4 G4+B#4 E4 G4 E4 G4'),lo('G2','G3','C3','G3'))
B(16,S('E4+A#4+E5 F4+A#4+F5 D4+A#4+D5 E4+A#4+E5 F4+A#4+F5 G4+A#4+G5 E4+A#4+E5 F4+A#4+F5'),S('C3+E3+F3+A#3 '*4+'Cn3+E3+F3+A#3 '*4))
B(17,'E5+G5:1~ G5:1/4 F5 E5 C5 | '+S('G4 B4 '*4),'B2+E3+G3+B3:2')
B(18,'D5:1 E5:1/4 D5 C5 G4 | '+S('D4 F4 D4 F4 E4 G4 E4 G4'),S('F3 B3 B2 B3 C3 G3 G2 G3')+' | r:3/2 G2:1/2')
B(19,'B4:1 C5:1/4 B4 A4 E4 | '+S('B3 D4 B3 D4 C4 E4 C4 E4'),S('D3 G3 G2 G3 A2 E3 E2 E3')+' | r:3/2 E2:1/2')
B(20,'G4:2',S('G3 B3 '*4)+' | '+S('B2 E3 E2 E3 B2 E3 E2 B2~')+' | r:1/2 E2:1 E2:1/2~')
B(21,'g(G4,F4)E4:1 G4+E5:1/4 F4+D5 G4+E5 D4+B4','E2+B2+E3+G3:1 r:1')
B(22,S('F4+D5 E4+C5 F4+D5 D4+G4 B4 A#4')+' C5:1/2 | r:1 E4:1/2 G4:1/4 F4',S('F2 A#3 F2 B3 F2 C4 B3 A#3'))
c='g(A#4)E4+G4:1/4 D4+F4 g(A#4)E4+G4 D4+F4 '
B(23,c+'G4+E5 F4+D5 G4+E5 D4+B4',S('B2 F3 B3 r')+' r:1')
R[24]=R[22];L[24]=L[22]
B(25,c+'An4+F5 G4+E5 An4+F5 E4+C5',S('B2 F3 B3 r')+' r:1')
B(26,S('G4+E5 F4+D5 G4+E5 E4+A#4 C5 B#4')+' D5:1/2 | r:1 F4:1/2 An4:1/4 G4',S('G2 B#3 G2 C4 G2 D4 C4 B#3'))
d='g(Bn4)F4+A4:1/4 E4+G4 g(Bn4)F4+A4 E4+G4 '
B(27,d+'A4+F5 G4+E5 A4+F5 E4+C5',S('C3 G3 C4 r')+' r:1')
R[28]=R[26];L[28]=L[26]
B(29,d+'g(Bn4)F4+A4 E4+G4 F4+A4 G4+B4',S('C3 G3 C4 C3 B2 Dn4 E3 B2'))
up='A4+C5:3/4 A4+C5:1/4 G4+B4:3/4 G4+B4:1/4 | '; lw=' | A2:3/4 E2:1/4 B2:3/4 E2:1/4'
B(30,up+'r:1/4 C4+E4 Dn4+F4:3/4 Dn4+F4:1/4 Dn4+E4:1/2~','r:1/4 E3 E3:3/4 E3:1/4 E3:1/2~'+lw)
# 31小節: 印刷譜はドのナチュラルが抜けている（同じ形の35小節には付いている）。打ち直し版のとおり補った
B(31,up.replace('C5','Cn5')+'Dn4+E4:1/4 Cn4+E4 Dn4+Fn4:3/4 Dn4+Fn4:1/4 Dn4+E4:1/2','E3:1/4 E3 E3:3/4 E3:1/4 E3:1/2'+lw)
B(32,S('C4+E4+B4+C5 C5+E5 Gn4+B4 B4+C5 E5+Gn5 Gn5+B5 C5+E5 E5+Gn5'),S('Gn2+Gn3 Gn3+B3 C4+E4 E4+Gn4 B3+C4 C4+E4 Gn4+B4 B4+C5'))
# 33小節の左手5つめ: 印刷譜はド♯とミ。同じ形の37小節と打ち直し版（シとド♯）に合わせた
B(33,S('B5+C6 C6+E6 Gn5+B5 B5+C6 E6+Gn6 A#4+Gn5 A#4+F5 A#4+E5'),S('E4+Gn4 Gn4+B4 C5+E5 E5+Gn5 B4+C5 F3+C4+E4 F3+C4+E4 F3+C4+E4'))
B(34,'B4+D5:3/4 B4+D5:1/4 A#4+C5:3/4 A#4+C5:1/4 | r:1/4 D4+F4 E4+G4:3/4 E4+G4:1/4 E4+F4:1/2~','r:1/4 F3 F3:3/4 F3:1/4 F3:1/2~ | B3:1/4 r:1/2 F2:1/4 C3:3/4 F2:1/4')
B(35,'B4+Dn5:3/4 B4+Dn5:1/4 A#4+C5:3/4 A#4+C5:1/4 | E4+F4:1/4 Dn4+F4 E4+Gn4:3/4 E4+Gn4:1/4 E4+F4:1/2','F3:1/4 F3 F3:3/4 F3:1/4 F3:1/2 | B2:3/4 F2:1/4 C3:3/4 F2:1/4')
B(36,S('D4+F4+C5+D5 D5+F5 A4+C5 C5+D5 F5+A5 A5+C6 D5+F5 F5+A5'),S('A2+A3 A3+C4 D4+F4 F4+A4 C4+D4 D4+F4 A4+C5 C5+D5'))
B(37,S('C6+D6 D6+F6 A5+C6 C6+D6 F6+A6 B#4+A5 B#4+G5 B#4+F5'),S('F4+A4 A4+C5 D5+F5 F5+A5 C5+D5 G3+D4+F4 G3+D4+F4 G3+D4+F4'))
B(38,S('Bn4+E#5 G4+Dn5 Gn4+C5 Cn5+F5 B4+E#5 En5+A#5 D#5+An5 G5+Dn6'),S('G3+Dn4+E#4 Fn3+B3 En3+A#3 D#3+An3 Dn3+G#3 C#3+Gn3 Cn3+F#3 B2+Fn3'))
B(39,S('Gn5+C6 Gn4+C5 F4+Cn5 B4+Fn5 A#4+E5 D5+An5 Dn5+G5 Gn5+C#6'),S('A#2+E3 E3+A#3 D3+An3 Dn3+G3 C3+Gn3 Cn3+F3 B2+Fn3 A#2+E3'))
B(40,S('F5+Cn6 F4+Cn5 Fn4+B4 A#4+E5 An4+D5 Dn5+G5 C#5+Gn5 F#5+Cn6'),S('An2+D3 D3+A3 Dn3+G3 C3+Gn3 Cn3+F3 B2+Fn3 A#2+E3 An2+D#3'))
B(41,S('Fn5+B5 A#5+E6 An5+D6 Dn6+G6 C6+Gn6 F#6+Cn7 E#6+B6 A#6+En7'),S('G2+Dn3 Gn2+C3 F2+Cn3 Fn2+B2 E2+A#2 D2+An2 Dn2+G#2 C2+F2'))
B(42,S('B6+D7 D6+B6 An5+F6 r r D4+B4 A3+F4 r'),S('B1+F2 r r D5+B5 A4+F5 r r D3+B3'))
x='A3+E4+F4+A4 B3+E4+F4+B4 Cn4+E4+F4+Cn5 B3+E4+F4+B4 A3+E4+F4+A4 B3+E4+F4+B4 '; y=' Cn2+Cn3 B1+B2 A1+A2 B1+B2 Cn2+Cn3 B1+B2 A1+A2'
B(43,S('r '+x+'Cn4+E4+F4+Cn5'),S('A2+F3'+y))
B(44,S('B3+D4+F4+B4 A6+D7 D6+B6 r r A4+D5 D4+B4 r'),S('B1+B2 r r F5+D6 B4+A5 r r F3+D4'))
B(45,S('r '+x+'F4+Cn5+E5+F5'),S('B2+A3'+y))
B(46,S('F4+B4+D5+F5 Dn6+B6 G5+Fn6 Fn5+Dn6 B5+G6 Cn6+A6 F#5+D#6 D5+Cn6'),S('B1+B2 Dn4+B4 G4+Fn5 Fn4+Dn5 B3+G4 Cn4+A4 F#4+D#5 D#4+Cn5'))
B(47,S('A5+F6 Cn6+A6 F5+D6 Fn5+Dn6 B5+G6 A#5+Gn6 E5+C#6 D5+Cn6'),S('A3+F4 Cn4+A4 F4+D5 Fn4+Dn5 B3+G4 A#3+Gn4 E4+C#5 D4+Cn5'))
B(48,S('An5+F6 Cn6+A6 F5+D6 D5+Cn6 A5+F6 B5+G6 Fn5+Dn6 Dn5+B5'),S('An3+F4 Cn4+A4 F4+D5 D4+Cn5 A3+F4 B3+G4 Fn4+Dn5 Dn4+B4'))
B(49,S('G5+Fn6 B5+G6 Fn5+Dn6 E5+C#6 A#5+Gn6 An5+F#6 D#5+Cn6 Dn5+B5'),S('G3+Fn4 B3+G4 Fn4+Dn5 E4+C#5 A#3+Gn4 An3+F#4 D#4+Cn5 Dn4+B4'))
B(50,S('G5+Fn6 B5+G6 Fn5+Dn6 Dn5+B5 G5+Fn6 A5+F#6 D#5+Cn6 Cn5+A5'),S('G3+Fn4 B3+G4 Fn4+Dn5 Dn4+B4 G3+Fn4 A3+F#4 D#4+Cn5 Cn4+A4'))
B(51,S('F5+D6 A5+F6 D5+Cn6 Dn5+B5 G5+Fn6 Gn5+E6 C#5+A#5 Cn5+An5'),S('F3+D4 A3+F4 D4+Cn5 Dn4+B4 G3+Fn4 Gn3+E4 C#4+A#4 Cn4+An4'))
B(52,S('F5+D6 Fn5+Dn6 B4+G5 A#4+Gn5 E5+C6 A#4+Gn5 E5+C6 A#4+Gn5'),S('F3+D4 Fn3+Dn4 B3+G4 A#3+Gn4 E3+C4 A#3+Gn4 E3+C4 A#3+Gn4'))
B(53,S('E5+Cn6 A#4+F5 E5+Cn6 A#4+F5 E5+Cn6 An4+F5 E5+Cn6 An4+F5'),S('E3+Cn4 A#3+F4 E3+Cn4 A#3+F4 E3+Cn4 An3+F4 E3+Cn4 An3+F4'))
B(54,'D5+B5:1/4 r B4 G4 B4 A4 F4:1/2~ | r:1/2 '+S('Dn4 E4 C4 E4 A3 E4'),'B2+B3:1/4 r E3:1/2 A2 Cn3')
B(55,'F4:1/2 B4:1/4 G4 B4 A4 F4:1/2~ | '+S('A3 D#4 Dn4 E4 C4 E4 A3 E4'),'B2:1/2 '+T3('E3 F3 E3')+' A2:1/2 Cn3')
B(56,'F4:1/2 G4:1/4 F4 F4 E4 C4:1/2',S('A3 D4 A3 B3 G3 B3 Gn3 B3')+' | B2:1/2 B1 E2 B2~ | r:3/2 Gn3:1/2')
B(57,S('E4 D4 G#4 F4 F4 E4')+' C4:1/2',S('F3 B3 A3 B3 G#3 B3 Gn3 B3')+' | B2:1/2 '+T3('B1 C2 B1')+' E2:1/2 B2~ | F3:1/2 r:1 Gn3:1/2')
B(58,'E4:1/4 D4:1/2 C4:1/4 E4 D4:1/2 C4:1/4',S('F3 B3 Gn3 B3 '*2)+' | B2:1/2 '+T3('E2 F2 E2')+' B1:1/2 B2~ | F3:1/2 Gn3 F3 Gn3')
R[59]=R[58]; L[59]=K(S('F3 B3 Gn3 B3 '*2)+' | B2:1/2 '+T3('E2 F2 E2')+' B2:1/2 r | F3:1/2 Gn3 F3 Gn3')
B(60,S('E4 D4 '*4),S('F3 B3 F3 B3 F3 C4 F3 C4')+' | F3:1/2 r:1 '+T3('F2 G#2 F2'))
B(61,S('E4 D4 E4 D4 E4 D4 C4 D4'),S('F3 A3 F3 A3 F3 B3 F3 B3')+' | B1:1 r:1')
for a in range(5): R[62+a]=R[1+a]; L[62+a]=L[1+a]
for a in range(6): R[67+a]=R[14+a]; L[67+a]=L[14+a]
e=' | r:1/2 E2:1 E2:1/2'
B(73,'G4:1~ G4:1/4 F4 E4 Cn4',S('G3 B3 G3 B3 A3 Cn4 A3 r')+' | '+S('B2 E3 E2 E3 Cn3 E3 E2 E3')+e)
R[74]=R[73];L[74]=L[73]
B(75,'G4:2~',S('G3 B3 '*4)+' | '+S('B2 E3 E2 E3 '*2)+e)
B(76,'G4:1~ G4:1/4 F4 E4 B3',S('G3 B3 G3 B3 G3 B3 G3 r')+' | '+S('B2 E3 E2 E3 B2 E3 E2 B2~')+e)
B(77,'E4:2','E2+B2+G3:2')
blen=lambda b:Q(1,2) if b==0 else Q(2)
order=list(range(78))
