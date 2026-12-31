# ショパン 幻想即興曲 作品66: 印刷譜（#139195、Breitkopf und Härtel 1880）を見て書き起こし。長さは4分音符=1、全138小節
# 書き方は pat_src.py と同じ（調号の♯♭はプログラムで付ける。ナチュラルは n）
from pat_src import Mv
m=Mv(); A=m.A; C=m.cp
q=lambda s,d='1/4':(lambda w:' '.join([w[0]+':'+d]+w[1:]))(s.split())
def B(b,r,l,ld='1/3'): A(b,q(r) if ':' not in r else r,(q(l,ld) if ':' not in l else l) if l else 'r:4')
# ---------- 速い部分（嬰ハ短調）
m.K=dict(F='#',C='#',G='#',D='#')
a='C3 G3 C4 E4 C4 G3'; a2='E3 G3 C4 E4 C4 G3'; t='F##4 G4 C5 E5 D5 C5 D5 C5 B#4 C5 E5 G5'; two=lambda s:s+' '+s
A(1,'r:4','G2+G3:4~'); A(2,'r:4','G2+G3:4')
B(3,'r:4','C2+C3 G3 C4 E4 C4 G3 '+a); B(4,'r:4',two(a))
B(5,'r G4 A4 G4 '+t,a+' '+a2); C(6,5)
d='G2 D3 F3 B#3 F3 D3'
B(7,'r A4 C5 D5 F5 A5 C6 D6 B6 A6 G6 F6 E6 D6 F6 C6','D3 A3 C4 F4 C4 A3 F3 C4 D4 A4 D4 C4')
B(8,'B#5 D6 A5 G5 F5 A5 E5 D5 F5 C5 B#4 D5 A4 G4 Bn4 A4~',two(d))
B(9,'A4 G4 A4 G4 '+t,a+' '+a2)
B(10,'r G4 A#4 G4 '+t,'C3 G3 A#3 E4 A#3 G3 E3 G3 A#3 C4 A#3 G3')
B(11,'D5 E5 D5 C##5 D5 B5 A#5 G5 F##5 E6 D6 C#6 B5 A#5 G5 F##5','D3 G3 B3 D4 B3 G3 D3 A#3 C4 F##4 C4 A#3')
B(12,'A#5 G5 B5 C##5 E5 D5 G5 A#4 C#5 B4 D5 F##4 A#4 G4 F##4 G4',two('G2 D3 G3 B3 G3 D3'))
e='E2 B2 E3 G3 E3 B2'
B(13,'G4 G5 B#4 C5 F4 F5 B#4 C5 E#4 E#5 B#4 C5 F4 F5 B#4 C5',two('A2 C3 F3 A3 F3 C3'))
B(14,'C4 C5 F4 A4 D4 D5 F4 A4 E4 E5 G4 B4 G4 G5 B4 E5','B2 F3 A3 B3 A3 F3 '+e)
C(15,13)
B(16,'E#4 E#5 Bn4 D5 F4 F5 B4 D5 A4 A5 B4 En5 G4 G5 B4 E5','B2 D3 A3 B3 A3 D3 '+e)
C(17,13,2)
B(19,'G4 G5 B#4 C5 F4 F5 B#4 C5 D5 D6 F5 A5 C5 C6 F5 A5','A2 C3 F3 A3 F3 C3 A2 D3 F3 A3 F3 D3')
B(20,'C5 C6 D5 F5 '+'B#4 B#5 D5 F5 '*3,two(d))
B(21,'Cn5 Cn6 D5 F5 B4 B5 D5 F5 B4 B5 D5 F5 A#4 A#5 D5 F5','A2 D3 F3 B3 F3 D3 A#2 D3 F3 A#3 F3 D3')
B(22,'A#4 A#5 D5 F5 '+'A4 A5 D5 F5 '*3,two('B#2 D3 F3 A3 F3 D3'))
C(23,21)
B(24,'A#4 A#5 D5 F5 A4 A5 D5 F5 A4 A5 D5 F5 G4 G5 D5 F5','B2 D3 F3 A3 F3 D3 B#2 D3 F3 G3 F3 D3')
C(25,5,5)
B(30,'E5 D5 E5 D5 C##5 D5 F5 A5 F5 E#5 F5 E#5 D##5 E#5 G5 C#6','F3 C4 D4 A4 D4 C4 G3 C4 E#4 B4 E#4 C4')
B(31,'r C5 Dn5 C5 B#4 C5 F5 A5 F5 E#5 F5 E#5 D##5 E#5 G5 C6','A3 C4 F4 A4 F4 C4 G3 C4 E#4 B4 E#4 C4')
B(32,'G5 F5 G5 F5 E#5 F5 A5 C6 A5 G5 A5 G5 F##5 G5 B#5 D6','A3 C4 F4 A4 F4 C4 B#2 F3 G3 D4 G3 F3')
B(33,'G5 A5 G5 F##5 G5 E6 D6 Dn6 C6 Cn6 B5 A#5 An5 G5 Gn5 F#5',a+' D3 G3 B#3 F4 B#3 G3')
B(34,'E5 F5 E5 D5 E5 E6 D6 Dn6 C#6 Cn6 B5 A#5 An5 G5 Gn5 F5',a2+' F3 C4 D4 A4 D4 C4')
B(35,'G5 r G6 Gn6 F6 E#6 En6 D6 Dn6 C6 Cn6 B5 A#5 An5 G#5 Gn5','G3+C4+E4+G4:1/2 r r:1 F##3+C4+E4+A4 r')
B(36,'F5 E#5 En5 D5 Dn5 C5 Cn5 B4 A#4 An4 G4 Gn4 F4 En4 D4 C4','')
B(37,'G3:1/2 r A6:1/4 G6 E7 E6 F6 E6 C7 C6 D6 C6 G6 G5','G1+G2:1/2 r E4+E5:1 C4+C5 G3+G4')
B(38,'A5 G5 E6 E5 F5 E5 C6 C5 D5 C5 G5 G4 A4 G4 E5 E4','E3+E4:1 C3+C4 G2+G3 E2+E3')
g='D4 C4 G4 G3 '
B(39,'F4 E4 C5 C4 '+g*2+'D4 C4 A4 A3','C2+C3:1 G1+G2 G1+G2 A1+A2')
B(40,g+'D4 C4 F##4 F##3 '+g+'D4 B#3 G4 G3','G1+G2:1 F##1+F##2 G1+G2:2')
# ---------- 中間部（変ニ長調）
m.K=dict(B='b',E='b',A='b',D='b',G='b')
u='D2 A2 D3 F3 A3 D4 F4 D4 A3 F3 D3 '
B(41,'r:4',u+'A2'); B(42,'r:4',u+'A2~')
P='A4:2 B4:1/2T(C5) A4 D5 E5'
B(43,P,'D2+A2 A3 C4 E4 C4 A3 D3 A3 C4 G4 C4 A3')
B(44,'F5:2 A5 | r:3 A4:1','D3 A3 D4 F4 D4 A3 D3 A3 F4 r F4 A3')
v='G4 E4 A3 F4 D4 A3 E4 C4 A3 D4 A3 F3'; aa='A2 E3 A3 C4 A3 E3 '
B(45,'G5:1 F5 E5 F5:3/4 D5:1/4',v)
B(46,'A4:2 B4~',aa+'G2 G3 B3 D4 B3 G3')
B(47,'B4:2 Cb5:1/2T(D5) B4 E5 F5','B2 F3 B3 Dn4 B3 F3 B2 B3 Dn4 A4 Dn4 B3')
B(48,'G5:1 F5 E5 F5','E3 G4 B3 F3 F4 An3 G3 E4 B3 A3 G4 C4')
B(49,'D5:2 g(C5,D5,E5,D5)F5:3/2 E5:1/2','D3 A3 D4 F4 D4 A3 E3 Gn3 D4 E4 D4 Gn3')
B(50,'E5:4',aa+'A2 E3 G3 B3 G3 E3')
B(51,P,aa+'A2 A3 C4 G4 C4 A3'); C(52,44)
B(53,'G5:1 F5 E5 g(F5,E5,D5,E5)F5:3/4 D5:1/4',v); C(54,46,3)
da='D3 A3 D4 F4 D4 A3'; dg='D3 A3 C4 G4 C4 A3'
B(57,'D5:3/2 Gn4:1/8 A4 B4 A4 F5:3/2 E5:1/2',da+' '+dg)
B(58,'E5:2 D5:1 r:1/2 A5',dg+' '+da)
B(59,'A4:2 B4:3/4T(C5) An4:1/4 B4:3/4 C5:1/4',aa+'A2 E3 Gn3 D4 Gn3 E3')
B(60,'A4:1/2 r C6:1~ C6:2/7 B5 A5 Fb5 D5 B4:3/7 A5:1/7',aa+'D3 A3 D4 Fb4 D4 A3')
B(61,'E4:2 g(C5)B4:3/4 An4:1/4 B4:3/4 E5:1/4','E2 E3 A3 C4 A3 E3 E2 E3 Gn3 D4 Gn3 E3')
B(62,'A4:1 r B4 D5:1/3 C5 B4',aa+'G2 G3 B3 D4 B3 G3')
B(63,P,'A2 A3 C4 E4 C4 A3 E3 A3 C4 G4 C4 A3'); C(64,44)
B(65,'G5:1 F5 E5 g(F5,E5,D5,E5)F5:1/2 D5',v); C(66,46,3); C(69,57,6); C(75,51,2); C(77,65,5)
B(82,'E5:4',two(dg))
# 137小節: 印刷譜はシの♯だけあって音符の玉が抜けている（印刷のもれ）。打ち直し版のとおり B#3 を補う
# ---------- 速い部分のもどりと終わり
m.K=dict(F='#',C='#',G='#',D='#')
C(83,5,20); C(103,25,16)
h='A4 G4 E5 E4 '; k='A4 G4 D5 D4 '; w='E4 D4 G4 G3 '; j='F4 E4 C5 C4 '; o='A4 G4 C5 C4 '; c1='C2 E3 C3 G2 '
B(119,g+h+h+k,c1+'C2 F3 B#2 G2','1/2'); B(120,k+o+w+w,c1+'C2 F3 B#2 G2','1/2'); C(121,119,2)
B(123,g+h+j+h,c1+'C2 G3 C3 G2','1/2'); C(124,123); B(125,j+o+j+o,c1*2,'1/2'); C(126,125)
B(127,g*4,'C2:1 r:3'); B(128,g*4,''); B(129,g*4,'C2+G2:4'); B(130,g*4,'A#2:1 G2 C3 D3'); B(131,g*4,'E#3:4'); B(132,g*4,'G3:4'); B(133,g*4,'F3:2 E#3'); B(134,g*4,'D3:2 E#3:1 C3')
B(135,'D4 C4 G4 E#3 '*4,'G2:4'); B(136,'E#4 D4 G4 F3 '*4,'G1+G2:4')
A(137,'F3+G3+B#3+D4:4~','C2+G2:4~'); A(138,'E#3+G3+C4:4','C2+G2:4')
R,L=m.R,m.L; order=list(range(1,139)); ln=lambda b:4
