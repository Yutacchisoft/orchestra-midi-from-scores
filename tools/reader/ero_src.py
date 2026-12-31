# ショパン 英雄ポロネーズ 作品53: 印刷譜（#114194、Breitkopf und Härtel 1878）を見て書き起こし。長さは4分音符=1、全181小節
# 書き方は pat_src.py と同じ（調号の♯♭はプログラムで付ける。ナチュラルは n）
from pat_src import Mv
m=Mv(); A=m.A; C=m.cp
AS=dict(B='b',E='b',A='b',D='b'); ED=dict(F='#',C='#',G='#',D='#')
m.K=AS
# ---------- 前奏
A(1,"oE3:1 r:1/2 En3+An3:1/4 F3+B3 F#3+Bn3 G3+C4 G#3+C#4 An3+Dn4","oE1:1 r:1/2 C#3:1/4 Dn3 D#3 En3 E#3 F#3")
A(2,"B3+E4:1/2' r G3+B3' r A3+Fb4+A4:1","G3:1/2' r E2+B2' r Dn3+Cb4:1")
u='Cb4:1/4 B3 Fb3 E3'; l='A2:1/4 G2 Dn2 E2'
A(3,f"G3+E4+G4:1/2' r [{u}]*2",f"E3+B3:1/2' r [{l}]*2"); A(4,f'[{u}]*3',f'[{l}]*3')
A(5,"Fb3+A3+Cb4+Fb4:1 r:1/2 Fn3+B3:1/4 F#3+Bn3 G3+C4 G#3+C#4 An3+Dn4 B3+E4","E2+A2+E3:1 r:1/2 Dn3:1/4 D#3 En3 E#3 F#3 G3")
A(6,"Cb4+Fb4:1/2' r Fb3+A3+Cb4' r D4+B4+D5:1","A3:1/2' r E2+Cb3' r G3+B3+Fb4:1")
u='D4:1/4 Cb4 Gb3 Fb3'; l='B2:1/4 A2 E2 A2'
A(7,f"A4+Cb5:1/2' r [{u}]*2",f"A3+Cb4+Fb4:1/2' r [{l}]*2"); A(8,f'[{u}]*3',f'[{l}]*3')
A(9,"Fn3+An3+Cn4+Fn4:1 r:1/2 An3+Dn4:1/4 Bb3+Eb4 Bn3+En4 C4+F4 Db4+G4 Dn4+G#4","E2+An2+E3:1 r:1/2 F#3:1/4 G3 G#3 An3 Bb3 Bn3")
A(10,"E4+An4:1/2' r F3+An3+C4+F4' r C4+F4+C5:1","C4:1/2' r oE2' r E3+An3+E4:1")
A(11,"A3+B3+Dn4+F4+B4:1/2' r r Bn3+En4:1/4 C4+F4 C#4+F#4 Dn4+G4 D#4+G#4 En4+An4","oE1:1/2' r r G#3:1/4 An3 A#3 Bn3 B#3 C#4")
A(12,"Fn4+B4:1/2' r F3+B3+Dn4+F4' r F4+B4+F5:1","Dn4:1/2' r oE2' r A3+B3+Dn4+A4:1")
A(13,"D4+E4+G4+B4+E5:1/2' r [D5+F5:1/4 A4 G4 E5]*2","oE1:1/2' r oB1' oE2:1/4' oF2' oG2' oA2' oB2' oC3'")
A(14,"B4+F5:1/4 G4 E4 E5 C5+F5 G4 E4 E5 D5+F5 B4 E4 E5","oD3:1/2' r oE2' r oG3:1~")
A(15,"[D5+F5:1/4 B4 E4 E5]*3","[G4:1/4 D4 B3 E3]*3"); A(16,"[D5+F5:1/4 B4 E4 E5]*3","G4:1/4 D4 B3 E3 D4 G3 E3 B2 G3 D3 B2 E2")
# ---------- 主題（17〜48。65〜80 と 155〜169 は 33〜48 と同じ）
LA="oA1:1/2' E3+E4 A3+C4+A4 oE2' oA2' "; LB="oB1:1/2' F3+F4 B3+D4+B4 oF2' oB2' "
A(17,"D5+F5:3/4 C5+E5:1/4 C5+E5:1 r:1/2 A4+C5:1/4 B4+D5",LA+"oE1")
A(18,"F5:1/4 E5 g(F5)E5 Dn5 C5+E5:1 r:1/2 A4+C5:1/4 Bb4+Db5 | D5:1/4 C5:1/2 Bn4:1/4 r:2",LA+"oE1")
A(19,"[F5:1/4 E5 g(F5)E5 Dn5]*2 C5+E5:1/2 E4+Bb4+Gb5^ | [Db5:1/4 C5:1/2 Bn4:1/4]*2 r:1","oA1:1/2' E3+E4 A3+C4+A4 oE2' oA2' E2+B2+Gb3^")
A(20,"E4+An4+F5:1/2^ F4+An4+C5 F4+B4+Db5 Gb4:1/6 Gb3 Gb4 oF3:1/2 D4","F2+C3+E3+An3:1/2^ C3+F3+An3+E4^ B2+F3+B3+D4^ oGb1 oF1 oD2")
A(21,"g(Gb4)E5+Gb5:3/4 D5+F5:1/4 D5+F5:1 r:1/2 B4+D5:1/4 C5+E5",LB+"oF1")
G1="oC5:1/4 E5+G5 oC5' r:1/8 oB4 oB4:1/4 C5+E5 oB4' r:1/8 oA4 oA4:1/4 B4+E5 oA4' r:1/8 oG4"
def G2(k): o=lambda n:n[:-1]+str(int(n[-1])+k); return f"oG4:1/4 B4+Dn5 oG4' r:1/8 oF4 oF4:1/4 G4+B4 oF4' r:1/8 oE4 oDb{4+k}:1/4 {o('F4')}+{o('A4')} oD{4+k}' r:1/8 oC{4+k}"
A(22,"Gb5:1/4 F5 g(Gb5)F5 En5 D5+F5:1 r:1/2 Gn4+D5+Gn5:1/4 oA4 | Eb5:1/4 D5:1/2 C5:1/4 r:2",LB+"oB1")
A(23,G1,"oE1:1/2 D4+E4+G4' oE2' C4+E4' oE2' B3+E4'")
A(24,G2(0),"oB1:1/2' A3+B3+Dn4' oE2' G3+B3' F2:1/2 A3 | r:2 F3:1")
A(25,"F4:1 G4:1/2T(A4) F4:1/4 G4 A4:1/2T(B4) G4:1/4 A4","oD2:1/2 F3+B3 oC2 En3+B3+C4 oF1 F3+A3+C4")
A(26,"An4:1/4 B4 C5 D5 C4+Ab4+C5:1/2 A4+F5:3/8 A4+E5:1/8 A4+E5:1/4 A4 A5 r:1/8 G5 | D4+G4:1/2 D4+G4 r Bn3+Dn4+F4:3/8 C4+E4:1/8 C4+E4:1/4 A4:1/2 r:1/8 G4","oE2:1/2' E3+B3 A2+E3+A3 r:1 oA2:1/2")
A(27,"oF4:1 G4:1/4 G5m(A5) oF4 oG4 A4 A5m(B5) oG4 oA4","oD2:1/2 F3+B3 oC2 B3+C4+En4 oF1 A3+C4+F4")
A(28,"An4+E5+An5:1/4 oB4 C5+G5+C6 oD5 C5+Ab5+C6:1/2 F5+A5+F6:1/4 r:1/8 E5+A5+E6 E5+A5+E6:1/2' g(oE5)D5+An5+D6:3/8 oC5:1/8","oE2:1/2 B3+D4+E4+G4 A3+E4+A4 Bn3+Dn4+A4+Bn4:1/4 r:1/8 C4+E4+A4+C5 C4+E4+A4+C5:1/2' F3+E4+An4^")
A(29,"oB4:1/2' B3+Gb4+B4:3/8 oC4:1/8 D4+F4+D5:1/2 D4+E4+Gb4+D5:3/8 oC4:1/8 B3+F4+B4:1/2 A3+B3+E4+A4:3/8 oGb3:1/8","B2+F3+D4:1/2^ E2+B2+Gb3^ B1+F2+D3^ oE1 B1+F2+D3^ E2+B2+E3^")
def sc(a,n,d): # 自然な A と G の変ロ短調ふうの音階を n 個
    s='An Bb C Db Eb F Gn'.split(); o=[]; k=0
    for i in range(n):
        o.append(s[i%7]+str(a+(i+5)//7)); 
    return o[0]+':'+d+' '+' '.join(o[1:])
A(30,"F3+D4+F4:1/2' "+sc(2,22,'5/44'),"B1+F2+D3:1/2^ "+sc(1,22,'5/44'))
A(31,"B5:1/2' g(C6)D5+G5+B5:1/4 C5+F#5+An5 D5+G5+B5:1/2 C5+G5+C6 A4+C5+Ab5 E4+A4+E5","B4:1/2' oE1 oE2' oE3 F3+C4+F4 C3+A3+C4")
A(32,"F4+A4+F5:1/2 A4+C5+A5 D4+F4+B4+D5 F4+A4+D5+F5 B3+E4+A4+B4 D4+E4+G4+B4+E5","D3+A3+D4:1/2 oF2 B2+F3+B3 oB1 oE2 oE1")
TE="g(E4)E4:1/2T(F4)a(Dn4,E4) A4 C5+A5+C6:1/4 Db5+Bb5+Db6"; TF="g(F4)F4:1/2T(Gb4)a(En4,F4) B4 "
LA="oA1:1/2' E3+C4+E4 A3+C4+A4 oE2' oA2' "; LB="oB1:1/2' F3+D4+F4 B3+D4+B4 oF2' oB2' "
A(33,"F5+D6+F6:3/4 E5+C6+E6:1/4 E5+C6+E6:1/2 "+TE,LA+"oE1")
A(34,"F5+D6+F6:1/4 r:1/8 E5+C6+E6 E5+C6+E6:1/4 Dn5+Bn5+Dn6 E5+C6+E6:1/2 "+TE,LA+"oE1")
A(35,"[F6:1/4 E6 g(F6)E6 Dn6]*2 E5+C6+E6:1/2 E5+Bb5+Gb6^ | [F5+Db6:1/4 E5+C6:1/2 Dn5+Bn5:1/4]*2 r:1",LA+"E2+B2+Gb3^")
A(36,"E5+An5+F6:1/2^ C5+E5+F5+C6^ B4+F5+D6^ Gb5:1/6 Gb4 Gb5 oF4:1/2 oD4","F2+C3+E3+An3:1/2^ F3+C4+E4+An4^ B2+F3+D4^ oGb2 oF2 oD2")
A(37,"Gb5+E6+Gb6:3/4 F5+D6+F6:1/4 F5+D6+F6:1/2 "+TF+"D5+B5+D6:1/4 Eb5+C6+Eb6",LB+"oF1")
A(38,"Gb5+E6+Gb6:1/4 r:1/8 F5+D6+F6 F5+D6+F6:1/4 En5+C6+En6 F5+D6+F6:1/2 "+TF+"<8 Gn4+D5+Gn5:1/4 oA4 8>",LB+"oB1")
A(39,"<8 "+G1+" 8>","oE1:1/2' D4+E4+G4 E3' C4+E4 E3' B3+E4 | r:1/2 C5:1/4 B4 r:1/2 B4:1/4 A4 r:1/2 A4:1/4 G4")
A(40,"<8 "+G2(0).split(' oDb')[0]+" 8> oDb5"+G2(1).split(' oDb5')[1],"B2:1/2' A3+B3+Dn4 E3' G3+B3 F2 A3 | r:1/2 G4:1/4 F4 r:1/2 F4:1/4 E4 r:1/2 Db4:1/4 C4 | r:2 F3:1")
C(41,25,4)
A(44,"An4+E5+An5:1/4 oB4 C5+G5+C6 oD5 C5+Ab5+C6:1/2 F5+A5+F6:1/4 r:1/8 E5+A5+E6 E5+A5+E6:1/2' g(oE5)Db5+An5+Db6:3/8 oC5:1/8","oE1:1/2 B3+D4+E4+G4 A3+E4+A4 Bn3+Dn4+A4+Bn4:1/4 r:1/8 C4+E4+A4+C5 C4+E4+A4+C5:1/2' F3+C4+E4+An4^")
A(45,"oB4:1/2' B4+Gb5+B5:3/8 oC5:1/8 D5+F5+D6:1/2 D5+E5+Gb5+D6:3/8 oC5:1/8 B4+F5+B5:1/2 A4+B4+E5+A5:3/8 oGb4:1/8","B2+F3+D4:1/2^ E3+B3+Gb4^ B2+F3+D4^ E2+B2+Gb3^ B1+F2+D3^ E2+B2+Gb3^")
A(46,"F4+D5+F5:1/2' "+sc(2,29,'5/58'),"B2+F3+D4:1/2^ "+sc(1,29,'5/58'))
A(47,"<8 B5:1/2' g(C6)D5+G5+B5:1/4 C5+F#5+An5 D5+G5+B5:1/2 C5+G5+C6 A4+C5+Ab5 8> E5+A5+E6","B5:1/2' oE1 oE3' E4+G4+C5+E5 F4+C5+F5 C4+A4+C5")
A(48,"F5+A5+F6:1/2' G3+D4+E4 g(G3+D4)G3+D4+E4+B4:1 A3+C4+A4:1/2 r","D4+A4+D5:1/2' oE2:1 oE1:1/2' oA1' r")
# ---------- つなぎ（49〜64）
A(49,"oC5:1/2' oC4:1/4' r:1/8 oC4 D4+C5:1/2 oC4:1/4' r:1/8 oC4 E4+C5:1/2 oC4:1/4' r:1/8 D4+C5","oC1:1/2' oC2:1/4' r:1/8 oC2 En2+D3:1/2 oEn1:1/4' r:1/8 En2+C3 F2+Eb3:1/2 oF1:1/4' r:1/8 F2+D3")
A(50,"F4+C5:1/2 oC4:1/4' r:1/8 En4+C5 G4+C5:1/2 oC4:1/4' r:1/8 F4+C5 A4+C5:1/2 oC4:1/4' r:1/8 F#4+C5","G2+F3:1/2 oG1:1/4' r:1/8 G2+En3 A2+G3:1/2 oA1:1/4' r:1/8 A2+F3 oA2:1/2 oA1:1/4' r:1/8 A2+F#3")
A(51,"En4+G4+C5+En5:1/2' En5+C6+En6:1 Dn5+Bn5+Dn6:1/4 En5+C6+En6 F5+Dn6+F6:1/2 En5+G5+En6:3/8 oDn5:1/8","oG2:1/2' oG3:1/4' oG3' oAn3 oG3' oG3' oG3' oG3:1/2' Dn4+F4+G4+Bn4")
A(52,"En5+C6+En6:1/2' C4:1/8 En4 G4 Bn4 C5 En5 G5 Bn5 <8 C5 En5 G5 C6 oDb5:1/2 oDn5 8>","C4+G4+C5:1/2' C3:1/8 En3 G3 Bn3 C4 En4 G4 Bn4 C5:1/4 C4 oDb4:1/2 oDn4")
A(53,"<8 oE5:1/2' 8> oE4:1/4' r:1/8 oE4 Fb4+E5:1/2 oE4:1/4' r:1/8 oE4 Gb4+E5:1/2 oE4:1/4' r:1/8 Fb4+E5","oE4:1/2' oE2:1/4' r:1/8 oE2 G2+Fb3:1/2 oG1:1/4' r:1/8 G2+E3 A2+Gb3:1/2 oA1:1/4' r:1/8 A2+Fb3")
A(54,"A4+E5:1/2 oE4:1/4' r:1/8 Gn4+E5 B4+E5:1/2 oE4:1/4' r:1/8 A4+E5 Cb5+E5:1/2 oE4:1/4' r:1/8 An4+E5","B2+A3:1/2 oB1:1/4' r:1/8 B2+Gn3 Cb3+B3:1/2 oCb2:1/4' r:1/8 Cb3+A3 oCb3:1/2 oCb2:1/4' r:1/8 Cb3+An3")
A(55,"G4+B4+E5+G5:1/2' G5+E6+G6:1 F#5+Dn6+F#6:1/4 G5+E6+G6 A5+Dn6+A6:1/2 G5+Dn6+G6:3/8 oFn5:1/8","oB2:1/2' oB3:1/4' oB3' oC4 oB3' oB3' oB3' oB3:1/2' B3+F4+A4+Dn5^")
A(56,"G5+E6+G6:1/2' G5:3/8 F5:1/8 E5:1/2 A3+G4:3/8 F4:1/8 G3+E4:1/2 r | r:1/2 A4 G4 r:3/2","E4+G4+E5:1/2' E3+Cb4+E4 E3+B3+E4 E2+Cb3+E3 E2+B2+E3 oE1'")
w=lambda x:f'{x}:1/4 {x} {x}:1/2 {x}'
A(57,"F4:2 B3:1","oD1:1/2 "+w('F3+G3')+" F3+G3 F3+G3"); A(58,"C4:3/2 C4:3/8 D4:1/8 D4:1T(E4)","oC2:1/2 "+w('En3+G3')+" oB1 F3+G3 | C3:2 r:1"); C(59,58)
A(60,"C4:1/2 Dn4:1/4 En4 F4:1/2 G4 B4:1/4 A4 G4 F4","oC2:1/2 "+w('G3+B3+C4')+" F2 A3+C4 | r:2 F3:1")
A(61,"g(F4,F4)F5:2 oB3:1","oD2:1/2 "+w('G3+B3+F4')+" G3+F4 G3+F4"); A(62,"oC4:3/2 C5:3/8 D5:1/8 g(D4)D5:1T(E5)","oC2:1/2 "+w('G3+En4')+" oB1 F3+A3+F4"); C(63,62)
A(64,"Dn5:1T(E5)a(C#5,Dn5) E5:1T(F5) Dn5:1/9 E5 F5 G5 A5 B5 C6 Db6 E6","oB1:1/2 A3+B3+Dn4+A4 oE1 G3+B3+Db4+E4 B3+Db4+E4+G4 Db4+E4+G4+Db5")
C(65,33,16)
# ---------- 中間部（ホ長調、81〜119）
m.K=ED; z="[oE2:1/4' oD2' oC2' oB1']*3"; q='G3+B3+E4+G4'
A(81,f'[{q}:1^]*3','[E2+B2+E3:1^]*3'); C(82,81)
A(83,f"{q}:1/4' r:11/4",z); A(84,'r:3',z); A(85,'G3+B3:2 A3+B3:3/4 A3+B3:1/4',z); A(86,'G3+B3:3/4 G3+E4:1/4 G3+B3+G4:1 A3+B3+F4',z)
A(87,'G3+B3:3/4 G3+E4:1/4 G3+B3+G4:1/2 r:1/4 A3+D4 G3+E4:1/2 G3+E4+G4',z); A(88,"B3+G4+B4:1/2 C4+G4+C5:1/4' D4+G4+D5' E4+G4+E5:1/2' B3+G4+B4' G4+B4+G5:1",z)
A(89,"B3+F4+A4+B4:3/2 B3+A4+B4:1/4' B3+A4+B4' B3+A4+B4:1/2' B3+A4+B4'",z); A(90,'B3+G4+B4:3/4 E4+G4+E5:1/4 E4+G4+E5:1 B3+E4+G4',z)
A(91,"F4:3/2 A3+B3+F4:1/2 A3+B3+G4:1/4' A3+B3+F4' A3+B3+E4' A3+B3+D4+F4' | A3+B3:1/2' A3+B3:1/4' A3+B3' A3+B3:1/2' r:3/2",z)
A(92,'E4+G4:1~ E4+G4:3/4 G4+B4:1/4 G4+B4:1 | G3:3/4 C4:1/4 B3:2',z)
A(93,'G3+B3:3/2 F##3+B3:1/4 G3+B3 A3+B3:1/2 A3+C4:1/4 A3+D4',z); A(94,'G3+E4:3/4 G3+B3:1/4 G3+B3+G4:1 A3+B3+F4',z); C(95,87)
A(96,'B3+G4+B4:1 C4+G4+C5:1/4 D4+G4+D5 E4+G4+E5 F4+B4+F5 G4+E5+G5:1 | r:2 B4:3/4 A#4:1/4~',"[oE2:1/4' oD2' oC2' oB1']*2 oE2:1/4' oD2' oE2' oC##2'")
z="[oD2:1/4' oC##2' oB#1' oA#1']*3"
A(97,'F##4+A#4+D5+F##5:3/2 A#3+F##4+A#4:1/2 D4+F##4+D5 F##4+A#4+F##5 | r:3/2 A#4:1 r:1/2 | r:2 D5:1',z)
A(98,"A#4+F##5+A#5:3/4 D5+F##5+D6:1/4 D5+F##5+D6:3/4 F##4+D5+F##5:1/4 F##4+D5+F##5:1/2 B#4+F##5+B#5'",z)
A(99,"A#4+F##5+A#5:1 r:1/2 oA#3:1/4' oA#3' A#3+G4+A#4:1/2' E#4+G4+A#4+E#5'",z)
A(100,"D4+F##4+D5:1/2' [D3+An3+Bn3+D4^]*5","oD2:1/2' [Bn1+F#2+Bn2^]*5")
A(101,f"E3+G3+E4:1/2' r {q}:1^ {q}^","oE1:1/2' r E2+B2+E3:1^ E2+B2+E3^")
C(102,82,18) # 102〜119 は 82〜99 と同じ
A(103,f"{q}:1/4' r:11/4","E2+B2+E3:1/4' oD2' oC2' oB1' [oE2' oD2' oC2' oB1']*2")
# ---------- 変イ長調へもどる（120〜154）
m.K=AS
v=lambda n:f"{n}:1/2' {n}:1/4' {n}'"
A(120,"D#4+F##4+D#5:1/2' oE4:1/4' oE4' "+v('oE4')+' '+v('oE4'),"oD#2:1/2' oE2:1/4' oE2' "+v('oEn2')+' '+v('oF2'))
A(121,"Eb5:1 B4 C4+Gb4+C5:1/2 F5:1/4 E5' | "+v('E4')+' '+v('E4')+" r:1/2 Gb4:1/4' Gb4'","oGb2:1/2 Gb3+D4:1/4' Gb3+D4' "+v('Gb3+D4')+" A2+E3+A3:1/2 E3+A3+C4:1/4' E3+A3+C4'")
A(122,"E5:1/4 D5 D5' C5' B4:1 C5 | "+v('F4')+' '+v('F4')+' '+v('C4+En4'),"D3+A3+C4:1/2 D3+A3+D4:1/4' D3+A3+D4' "+v('D3+Gn3+D4')+' '+v('C3+G3+B3'))
A(123,"B4:1/4 A4 A4' G4' F4:1 G4 | C4+F4:1/2 C4:1/4' C4' C4:1/2 C4+Dn4:1/4' C4+Dn4' "+v('Bn3+Dn4'),"F3+A3:1/2 F3+A3:1/4' E3+A3' "+v('Dn3+A3')+' '+v('G2+Dn3+G3'))
A(124,"C4+E4:1/2m(F4) Bn3+Dn4:1/4 C4+E4 Dn4+F4:1/2m(G4) C4+E4:1/4 Dn4+F4 G4:1 | r:2 "+v('G3+E4'),v('C3+G3')+' '+v('Bb2+A3')+' '+v('E2+B2+E3'))
A(125,"Dn5+G5:1 Dn5 En5 | "+v('F4+G4')+' '+v('F4+G4')+' '+v('En4+Bb4+C5'),"oBn1:1/2 Bn2+G3+Bn3:1/4' Bn2+G3+Bn3' "+v('Bn2+G3+Bn3')+' '+v('C3+G3+C4'))
A(126,"G5:1/4 F5 F5' Eb5' Dn5:1 En5 | "+v('A4+C5')+' '+v('F4+A4+C5')+' '+v('B4+C5'),"F3+C4+En4:1/2 F3+C4+F4:1/4' F3+C4+F4' "+v('F3+C4+Dn4')+' '+v('G3+C4+En4'))
A(127,"G5:1/4 F5 F5' Eb5' E5 Dn5 Dn5' C5' C5 B4 B4' A4' | "+v('A4+C5')+" A4:1/2 F4+A4:1/4' F4+A4' F4:1/2 Dn4+F4:1/4' Dn4+F4'","A3+C4+En4:1/2 A3+C4+F4:1/4' A3+C4+F4' F3+C4+F4:1/2 F3+C4:1/4' F3+C4' Dn3+A3+C4:1/2 Dn3+G3+C4:1/4' Dn3+F3+C4'")
A(128,"[Bn3+Dn4+G4:1/2' C4+E4+G4:1/4 An3+C4+G4]*2 Bn3+Dn4+G4:1/2 Dn5~","[G2+Dn3+G3:1/2' G2+C3+G3:1/4 G2+E3+G3]*2 G2+Dn3+G3:1/2 Dn4~")
D3=lambda a,b='',c='':f'{a}:1/2 oDn3 {b} oDn3 {c} oDn3'
A(129,"Dn5:1/4 C5 Bn4 An4 G#4 An4 Bn4 C5 C#5 Dn5 G5 En5","Dn4:1/2 Dn4 F#3+C4 oDn3 G3+Bn3 oDn3")
A(130,"C#5:1/4 Dn5 F#5 En5 Dn5 Cn5 En4 F#4 G4m(An4) F#4 G4 G#4",D3("Dn2",'An3+C4','G3+Bn3')); A(131,"An4:1/4 F#5 En5 Dn5 C#5 F#5 G5 An5 Cn6 Bb5 G5 C#5","F#3+An3:1/2 oDn3 G3+Bb3 oDn3:1 oDn3:1/2")
A(132,"[Dn5:3/8 En5:1/8 Dn5:3/8 Eb5:1/8]*3",D3('F#3+An3','G3+Bb3','G#3+Bn3'))
A(133,"Dn5:1/4 C5 Bb4 An4 G#4 An4 Bb4 C5 C#5 Dn5 G5' F#5'","An3+C4:1/2 oDn3:1 oDn3:1/2 Gn3+Bb3 oDn3"); A(134,"Fn5:1/4' En5' Eb5' Dn5' C#5 Cn5 An4 Bb4 G4m(An4) F#4 G4 An4",D3("Dn2",'F#3+C4','G3+Bb3'))
A(135,"B4:1/4 B5 An5 G5 An5 G5 F5 Eb5 F5 E5 B4 C5","G3+B3:1/2 Dn3+E4:1 Dn3+E4:1/2 G3+B3 Dn3+E4"); A(136,"Dn5:1T(Eb5)a(C#5,Dn5) Eb5:1T(F5)a(Dn5,Eb5) En5:1T(F5)a(D#5,En5)","F#3+An3+Dn4:1/2 Dn3 G3+B3+Eb4 Db3 G3+B3+En4 C3")
F3=lambda a,b,c:f'{a}:1/2 oF3 {b} oF3 {c} oF3'; F1=lambda a,c:f'{a}:1/2 oF3:1 oF3:1/2 {c} oF3'
A(137,"F5:1/4 Eb5 Db5 C5 Bn4 C5 D5 E5 En5 F5 Bb5 An5",F1('F2','B3+D4')); A(138,"Ab5:1/4 G5 Gb5 F5 En5 Eb5 D5 C5 B4m(C5) An4 B4 C5",F3('F1','An3+Eb4','B3+D4'))
A(139,"D5:1/4 D6 C6 B5 C6 B5 A5 Gb5 A5 Gb5 D5 E5","B3+D4:1/2 F3+Gb4:1 F3+Gb4:1/2 B3+D4 F3+Gb4"); A(140,"[F5:1/6 Gb5 F5 En5 F5 Gb5]*3",F3('An3+C4','B3+D4','Bn3+Dn4'))
A(141,"F5:1/4 Eb5 D5 C5 Bn4 C5 D5 E5 En5 F5 B5:1/8 r An5:1/4",F1('C4+E4','B3+D4')); A(142,"Ab5:1/4' G5' Gb5' F5' En5 Eb5 C5 D5 B4m(C5) An4 B4 D5",F3('F1','An3+Eb4','B3+D4'))
C3=lambda a,c:f'{a}:1/2 oC3:1 oC3:1/2 {c} oC3'
x='A4 G4 F#4 G4 A4 B4 Bn4 C5 '; y="C5:1/4 Bb4 A4 G4 F#4 G4 C5 Bn4 Bb4 A4 G4 Fn4"
A(143,"C5:1/4 B4 "+x+"Fn5 D5",C3("F2",'F3+A3')); A(144,y,"E2:1/2 oC3:1 oC3:1/2 D2 D3+C4"); A(145,"En4:1/4 C5 B4 A4 F#4 G4 A4 B4 Bn4 C5 Fn5 D5",C3("C2",'F3+A3')); C(146,144)
A(147,"En4:1/4 C5 B4 A4 F#4 G4 A4 B4 Bn4 C5 Eb5 D5",C3("C2",'F3+A3')); A(148,"C5:1/4 Bb4 "+x+"D5 Bn4",C3('E3+G3','D3+F3')); A(149,"C5:1/4 Bb4 "+x+"E5 D5",C3('En3','F3+A3'))
A(150,"C5:1/4 Bb4 "+x+"D5 Bn4","E3+G3:1/2 oC3:1 oC3:1/2 D3+F3 oC3~")
A(151,"C5:1/4 Bb4 A4 G4 F#4 G4 A4 B4 A4 G4 Fn4 En4","C3+En3+C4:1/2 r F#3:1/4 G3 A3 B3 A3 G3 Fn3 En3")
A(152,"D#4:1/4 En4 F4 G4 Db4 G4 C4 G4 Bn3 C4 D4 Eb4 | r:1 D4:1/2 C4 r:1","D#3:1/4 En3 F3 G3 Db3 G3 C3 G3 Bn2 C3 D3 Eb3 | r:1 D3:1/2 C3 r:1")
A(153,"D4:1/4 C4 Bb3 A3 G3 C4 B3 Gb3 F3 C4 B3 Fb3 | r:1 G3:3/4 Gb3:1/4 F3:3/4 Fb3:1/4","D3:1/4 C3 Bb2 A2 G2 C3 B2 Gb2 F2 C3 B2 Fb2 | r:1 G2:3/4 Gb2:1/4 F2:3/4 Fb2:1/4")
A(154,"E3:1/4 A3 G3 E3 D3 G3 F3 D3 C3 E3 B2 E3 | E3:3/4 E3:1/4 D3:3/4 D3:1/4 C3:1/2 B2","E2:1/4 A2 G2 E2 D2 G2 F2 D2 C2 E2 B1 E2 | E2:3/4 E2:1/4 D2:3/4 D2:1/4 C2:1/2 B1")
# ---------- 主題の戻りと終わり（155〜181）
C(155,33,15)
A(170,"F5+A5+F6:1/2 E5+A5+E6 C5+E5+C6 A4+C5+A5 F4+A4+F5 E4+G4+E5","D4+A4+D5:1/2 C4+A4+C5 A3+E4+A4 oF3 D3+A3+D4 E3+B3+D4")
t="E4:1/2T(F4) Dn4 F4:1/6 A4 Cb5 Dn5 F5 A5 <8 Cb5 Dn5 Dn6 8>"; X='B3+D4+E4+'
A(171,"C4+A4+C5:1/2' "+t,"oA1:1/2' E3+A3+C4 F3+A3+Cb4 oF2' oF1' oFb1"); A(172,"<8 oE5:1/2' 8> B4+E5+B5:1/4' B4+E5+B5' B4+E5+B5:1/2' An4+E5+An5:1/4 B4+E5+B5 C5+E5+C6:1/2' G4+D5+E5+G5",f"oE1:1/2' {X}G4:1/4' {X}G4' {X}G4:1/2' {X}F#4:1/4 {X}G4 {X}Ab4:1/2 {X}B4")
A(173,"A4+C5+A5:1/2' "+t,"oA2:1/2' E3+A3+C4 F3+A3+Bn3 oF2' oF1' oFb1"); A(174,"<8 oE5:1/2' 8> B4+E5+B5:1/4' B4+E5+B5' B4+E5+B5 C5+E5+C6 An4+E5+An5' B4+E5+B5' C5+E5+C6:1/2' G4+D5+E5+G5",f"oE1:1/2' {X}G4:1/4' {X}G4' {X}G4 {X}A4 {X}F#4' {X}G4' {X}Ab4:1/2' {X}B4")
o="oA1:1/2' oE2' oA2' oE3' oA3' "; p="C5+A5+C6:1/4 D5+B5+D6"
A(175,"A4+C5+F5+A5:3/4 E5:1/4 E4+C5+E5:1 r:1/2 "+p,o+"oE4'"); A(176,"F5+D6+F6:3/4 E5+C6+E6:1/4 E5+C6+E6:1 r:1/2 "+p,o+"oE4'"); A(177,"[F5+D6+F6:3/4 E5+C6+E6:1/4]*3",o+"oE3'")
A(178,"F5+D6+F6:3/4 E5+C6+E6:1/4 E5+C6+E6:1 <8 F4+C5+F5:1/8 r G4+C5+G5:1/4 A4+C5+A5 B4+E5+B5 8>","oA2:1/2' oE2' [oA1:1/4' oG1' oF1' oE1']*2")
A(179,"<8 C5+E5+A5+C6:1 8> r:1/2 [En3+G3+C4+En4:1/4']*2 [En3+G3+C4+En4:1/2']*2","oA1:1 r:1/2 [C2+G2+C3:1/4']*2 [C2+G2+C3:1/2']*2")
A(180,"[En3+G3+C4+En4:1/2^ r]*2 Eb3+G3+D4+Eb4^ r","[C2+G2+C3:1/2^ r]*2 E2+B2^ r"); A(181,"A3+C4+A4:1 r:2","oA1:1 r:2")
R,L=m.R,m.L; order=list(range(1,182)); ln=lambda b:3
