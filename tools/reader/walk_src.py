# ワーグナー ワルキューレの騎行（演奏会用、Schott 22139）印刷譜からの書き起こし。書いてある高さのまま（移調楽器は記譜音）、調号は自動でつく。
# 1小節=18（16分音符=1）。長さ省略=2。 A~B:12 16分音符で交互 / u(B4) 32分音符4つで上がる d(F4) 下がる / A,B,C:4 等分 / rN 休み / - 1小節休み / = 前の小節と同じ
# ' 短く  > 強く  ^ 次とタイ  [F][T][A][G] 音部記号  {ff} 強弱  & 行頭=前の段と同じ段に書かれた声部  @ページ 最初の小節
S=r'''
@2 0
Pc12 r16 r2|-|-|{ff} F5~G5:18|F5 r16
Fl12 r16 r2|-|-|{ff} F5+F6~G5+G6:18|F5+F6 r16
Ob12 r16 r2|-|{ff} F5~G5:18|=|=
Ob3 r16 r2|{ff} F4~G4:18|=|F4 r16|F4~G4:18
EH r16 r2|{ff} C5~D5:18|=|C5 r16|C5~D5:18
Cl1 r16 r2|-|{ff} A5~B5:18|=|=
&Cl2 r16 r2|{ff} A4~B4:18|=|A4 r16|A4~B4:18
Cl3 r16 r2|{ff} A3~B3:18|A3 r16|-|-
BCl [F] r16 r2|{ff} A3~B3:18|A3 r16|-|-
Fg123 -|-|-|-|-
H1234 -|-|-|-|-
H5678 -|-|-|-|-
Tp123 -|-|-|-|-
Tb1234 -|-|-|-|-
Tu -|-|-|-|-
Pk1 -|-|-|-|-
Pk2 -|-|-|-|-
Dr -|-|-|-|-
Vn1 r16 r2|r16 {f} u(B4)|F5 r14 u(B5)|F6 r14 u(B4)|F5 r16
Vn2 r16 {f} u(B3)|F4 r16|r16 u(B4)|F5 r16|r16 {f} u(B3)
Va r16 r2|r16 {f} u(B3)|F4 r16|r16 u(B3)|F4 r16
Vc r16 {f} u(B2)|F3 r16|-|-|r16 {f} u(B2)
Cb -|-|-|-|-
@3 5
Pc1 -|-|{ff} F5~G5:18|=|F5~G5:12 F5 r4
Pc2 -|-|{ff} F5~G5:18|=|F5 r8 {f} u(B4) F5~G5:6
Fl1 -|-|{ff} F6~G6:18|=|F6~G6:12 F6 r4
Fl2 -|-|{ff} F5~G5:18|=|F6 r8 u(B5) F6~G6:6
Ob1 F5 r16|{ff} F5~G5:18|=|=|F5~G5:6 F5 r10
Ob2 F5 r16|{ff} F5~G5:18|=|=|F5 r2 {f} u(B4) F5~G5:12
Ob3 F4~G4:18|=|=|=|F4 r14 {f} u(B3)
EH C5~D5:18|=|=|C5 r14 {ff} u(F4)|C5~D5:18
Cl1 A5 r16|{ff} A5~B5:18|=|=|A5~B5:6 A5 r10
Cl2 A4~B4:18|=|=|=|A4 r2 {f} u(D5) A5~B5:12
Cl3 {ff} A3~B3:18|=|=|A3 r16|r16 {f} u(D4)
BCl {ff} A3~B3:18|=|=|A3 r14 [G] {ff} u(D4)|A4~B4:18
Fg123 r6 {p} B2':3 B3':1 F3' F3':3 F4':1 B3'|=|=|{cr} =|=
H13 r12 {p} D4':3 D5':1 G4'|G4' r10 D4':3 D5':1 G4'|=|{cr} =|=
H24 r6 {p} G3':3 G4':1 D4' D4' r4|=|=|{cr} =|=
Tp123 -|-|-|-|-
Tb1234 -|-|-|-|-
Pk1 -|-|-|-|-
Vn1 r16 {f} u(B4)|F5 r14 u(B5)|F6 r14 u(B4)|F5 r16|{f} F6,D6,B5,F5,D5:4 B4 r4 u(B5) F6 r4
Vn2 F4 r16|r16 {f} u(B4)|F5 r16|r16 {f} d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)
Va r16 {f} u(B3)|F4 r14 u(B3)|F4 r14 u(B3)|F4 r16|r4 {f} u(B4) F5 r4 F5,D5,B4,F4,D4:4 B3
Vc F3 r4 {p} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|{cr} =|=
@4 10
Pc1 r10 {f} u(B4) F5~G5:6|F5~G5:12 F5 r4|r10 {f} u(B4) F5~G5:6
Pc2 F5~G5:12 F5 r4|r10 {f} u(B4) F5~G5:6|F5~G5:12 F5 r4
Fl1 r10 {f} u(B5) F6~G6:6|F6~G6:12 F6 r4|r10 {f} u(B5) F6~G6:6
Fl2 F6~G6:12 F6 r4|r10 {f} u(B5) F6~G6:6|F6~G6:12 F6 r4
Ob1 r4 {f} u(B4) F5~G5:12|F5~G5:6 F5 r10|r4 {f} u(B4) F5~G5:12
Ob2 F5~G5:6 F5 r10|r4 {f} u(B4) F5~G5:12|F5~G5:6 F5 r10
Ob3 F4~G4:18|F4 r14 {f} u(B3)|F4~G4:18
EH C5 r14 {f} u(F4)|C5~D5:18|C5 r14 {f} u(F4)
Cl1 r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12
Cl2 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10
Cl3 A4~B4:18|A4 r14 {f} u(D4)|A4~B4:18
BCl A4 r14 {f} u(D4)|A4~B4:18|A4 r14 {f} u(D4)
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 {pf} B2':3 B3':1 F3' F3':3 F4':1 B3'|=
H13 G4' r10 D4':3 D5':1 G4'|G4' r10 {pf} D4':3 D5':1 G4'|G4' r10 D4':3 D5':1 G4'
H24 r6 G3':3 G4':1 D4' D4' r4|r6 {pf} G3':3 G4':1 D4' D4' r4|=
H68 -|-|r16 {f} D4'
Tb12 -|-|r16 {f} F3'
Vn1 F6,D6,B5,F5,D5:4 B4 r4 u(B5) F6 r4|=|=
Vn2 B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)|=|=
Va r4 u(B4) F5 r4 F5,D5,B4,F4,D4:4 B3|=|=
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 {pf} B2':3 B3':1 F3' F3':3 F4':1 B3'|=
@5 13
Pc1 F5~G5:12 F5 r4|r10 {f} u(B4) F5~G5:6|A5~B5:12 A5 r4
Pc2 r10 {f} u(B4) F5~G5:6|F5~G5:12 F5 r4|r10 {f} u(D5) A5~B5:6
Fl1 F6~G6:12 F6 r4|r10 {f} u(B5) F6~G6:6|A6~B6:12 A6 r4
Fl2 r10 {f} u(B5) F6~G6:6|F6~G6:12 F6 r4|r10 {f} u(D6) A6~B6:6
Ob1 F5~G5:6 F5 r10|r4 {f} u(B4) F5~G5:12|A5~B5:6 A5 r10
Ob2 r4 {f} u(B4) F5~G5:12|F5~G5:6 F5 r10|r4 {f} u(D5) A5~B5:12
Ob3 F4 r14 {f} u(B3)|F4~G4:18|A4 r14 {f} u(D4)
EH C5~D5:18|C5 r14 {f} u(A4)|E5~F5:18
Cl1 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|C6~D6:6 C6 r10
Cl2 r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(F5) C6~D6:12
Cl3 A4 r14 {f} u(D4)|A4~B4:18|C5 r14 {f} u(F4)
BCl A4~B4:18|A4 r14 {f} u(F4)|C5~D5:18
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E4'
H13 G4' r10 D4':3 D5':1 G4'|=|D5' r10 F4':3 F5':1 C5'
H24 r6 G3':3 G4':1 D4' D4' r4|=|r6 F3':3 Bb4':1 F4' F4' r4
H68 G4>:3 D4':1 G4' Bb4:6 G4:6|Bb4>:3 G4':1 Bb4' D5:6 Bb4:6|D5>:3 Bb4':1 D5' F5:6 F4:6
Tb12 B3>:3 F3':1 B3' D4:6 B3:6|D4>:3 B3':1 D4' F4:6 D4:6|F4>:3 D4':1 F4' A4:6 A3:6
Vn1 F6,D6,B5,F5,D5:4 B4 r4 u(B5) F6 r4|=|A6,F6,D6,A5,F5:4 D5 r4 D6,C6,B5:2 A5 r4
Vn2 B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4 r4 D4,C4,B3:2|A3 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)
Va r4 u(B4) F5 r4 F5,D5,B4,F4,D4:4 B3|=|r4 [G] D5,C5,B4:2 A4 r4 A5,E5,C5,A4,E4,C4:4 A3
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E4'
@6 16
Pc1 r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6
Pc2 A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4
Fl1 r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:6
Fl2 A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4
Ob1 r4 u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12
Ob2 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10
Ob3 A4~B4:18|A4 r14 {f} u(D4)|A4~B4:18
EH E5 r14 {f} u(A4)|E5~F5:18|E5 r14 {f} u(A4)
Cl1 r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:12
Cl2 C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10
Cl3 C5~D5:18|C5 r14 {f} u(F4)|C5~D5:18
BCl C5 r14 {f} u(F4)|C5~D5:18|C5 r14 {f} u(F4)
Fg123 r6 {f} D3':3 D4':1 A3' A3':3 A4':1 D4'|=|=
H13 F5' r10 {f} F4':3 F5':1 Bb4'|Bb4' r10 F4':3 F5':1 Bb4'|=
H24 r6 {f} Bb3':3 Bb4':1 F4' F4' r4|=|=
H57 -|-|-
H68 Bb4>:3 F4':1 Bb4' D5:12^|D5:12^ D5:6^|D5:6^ {dim} D5:6^ D5:6^
Tb12 D4>:3 A3':1 D4' F4:12^|F4:12^ {dim} F4:6^|F4:4 r14
Vn1 A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|=|=
Vn2 D4 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)|=|=
Va r4 u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4|=|=
Vc r6 {f} D3':3 D4':1 A3' A3':3 A4':1 D4'|=|=
@7 19
Pc1 A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4
Pc2 r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6
Fl1 A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4
Fl2 r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:4 A6:1 F6:1
Ob1 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10
Ob2 r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12
Ob3 A4 r14 {f} u(D4)|A4~B4:18|A4 r14 {f} F4,G#4,A4,B4:2
EH E5~F5:18|E5 r14 {f} u(A4)|E5~F5:16 E5:1 C5:1
Cl1 C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10
Cl2 r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:12
Cl3 C5 r14 {f} u(F4)|C5~D5:18|C5 r14 {f} A4,G4,F4:2
BCl C5~D5:18|C5 r14 {f} u(F4)|C5~D5:16 C5:1 A4:1
Fg123 r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|{mf} =|r6 D3':3 D4':1 A3' {pf} A3':3 A4':1 D4'
H13 Bb4' r10 F4':3 F5':1 Bb4'|Bb4' r10 {mf} F4':3 F5':1 Bb4'|Bb4' r10 {pf} F4':3 F5':1 Bb4'
H24 r6 Bb3':3 Bb4':1 F4' F4' r4|{mf} =|=
H57 r16 {f} F4|Bb4>:3 F4':1 Bb4' D5:6 Bb4:6|D5>:3 Bb4':1 D5' F5:6 D5:6
H68 {p} D5:4 r14|-|-
Tp23 r16 {f} F3|Bb3>:3 F3':1 Bb3' D4:6 Bb3:6|D4>:3 Bb3':1 D4' F4:6 D4:6
Tb1 r16 {f} A3|D4>:3 A3':1 D4' F4:6 D4:6|F4>:3 D4':1 F4' A4:6 F4:6
Vn1 A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|=|=
Vn2 D4 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)|=|D4 r4 D6,A5,F5,D5,A4:4 F4 r4 F4,E4,D4:2
Va r4 u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4|=|=
Vc r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|{mf} =|r6 D3':3 D4':1 A3' {pf} A3':3 A4':1 D4'
@8 22
Pc1 r10 {f} F5,G#5,A5,B5:2 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1|F5~E#5:12 F5 r4|r10 {f} C5,D#5,E#5:2 F5~E#5:6
Pc2 C6~D6:12 C6 r4|r10 {f} C5,D#5,E#5:2 F5~E#5:6|F5~E#5:12 F5 r4
Fl1 r10 {f} F5,G#5,A5,B5:2 C6~D6:4 D#6:1 E#6:1|F6~E#6:12 F6 r4|r10 {f} C6,D#6,E#6:2 F6~E#6:6
Fl2 C6~D6:12 C6 r4|r10 {f} C6,D#6,E#6:2 F6~E#6:6|F6~E#6:12 F6 r4
Ob1 r4 F5,G#5,A5,B5:2 C6~D6:6 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1|F5~E#5:6 F5 r10|r4 {f} C5,D#5,E#5:2 F5~E#5:12
Ob2 C6~D6:6 C6 r10|r4 {f} C5,D#5,E#5:2 F5~E#5:12|F5~E#5:6 F5 r10
Ob3 C5~D5:12 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1|F4 r14 {f} C5,B4,A#4,G#4:2|F4~E#4:18
EH G4 r14 {f} G5,F5,E#5,D#5:2|C5~B#4:18|C5 r14 {f} G5,F5,E#5,D#5:2
Cl1 r4 {f} A4,Bn4,C5,D5:2 E5~F5:10 F#5:1 G#5:1|A5~G#5:6 A5 r10|r4 {f} E5,F#5,G#5:2 A5~G#5:12
Cl2 E5~F5:6 E5 r10|r4 {f} E5,F#5,G#5:2 A5~G#5:12|A5~G#5:6 A5 r10
Cl3 E4~F4:16 F#4:1 G#4:1|A4 r14 {f} E5,D5,C#5,Bn4:2|A4~G#4:18
BCl E4~F4:16 F#4:1 G#4:1|A4~G#4:18|A4 r14 {f} E5,D5,C#5,Bn4:2
Fg123 r6 C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4'|=
H13 A4 r10 A4':3 En5':1 A4'|D5' r10 D4':3 D5':1 A4'|=
H24 r6 {pf} A3':3 A4':1 D4' A4' r4|r6 A3':3 A4':1 D4' D4' r4|=
H57 F5>:3 D5':1 F5' A5:6 A4:6|D5>:3 A4':1 D5' F#5:12^|F#5:12^ F#5:6^
H68 -|-|-
Tp23 F4>:3 D4':1 F4' A4:6 A3:6|D4>:3 A3':1 D4' F#4:12^|F#4:6^ {dim} F#4:6^ F#4:6^
Vn1 F6,C6,A5,F5,C5:4 A4 r4 F6,E6,D6:2 C6 r4|F6,C6,A#5,F5,C5:4 A#4 r4 C5+C6,D#5+D#6,E#5+E#6:2 F5+F6 r4|=
Vn2 C4 r4 C6,A5,F5,C5,A4:4 F4 r4 C4,D#4,E#4:2|F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4 C4,D#4,E#4:2|=
Va r4 F5,E5,D5:2 C5 r4 G#5,E#5,C5,G#4,E#4:4 C4|[A] r4 C4+C5,D#4+D#5,E#4+E#5:2 F4+F5 r4 F5,C5,A#4,F4,C4:4 A#3|=
Vc r6 C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4'|=
@9 25
Pc1 F5~E#5:12 F5 r4|r10 {f} C5,D#5,E#5:2 F5:1 E#5:1 F5:1 En5:1 Dn5:1 C5:1|B4~Cn5:6 B4~C#5:4 D5:1 E5:1 F5 r4
Pc2 r10 {f} C5,D#5,E#5:2 F5~E#5:6|F5~E#5:12 F5 r4|r10 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Fl1 F6~E#6:12 F6 r4|r10 {f} C6,D#6,E#6:2 F6:1 E#6:1 F6:1 En6:1 Dn6:1 C6:1|B5~Cn6:6 B5~C#6:4 D6:1 E6:1 F6 r4
Fl2 r10 {f} C6,D#6,E#6:2 F6~E#6:6|F6~E#6:12 F6 r4|r10 {f} u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1
Ob1 F5~E#5:6 F5 r10|r4 {f} C5,D#5,E#5:2 F5~E#5:6 F5:1 E#5:1 F5:1 En5:1 Dn5:1 C5:1|B4~Cn5:6 B4 r10
Ob2 r4 {f} C5,D#5,E#5:2 F5~E#5:12|F5~E#5:6 F5 r10|r4 {f} u(E4) B4~C#5:4 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Ob3 F4 r14 {f} C5,B4,A#4,G#4:2|F4~E#4:12 F4:1 E#4:1 F4:1 En4:1 Dn4:1 C4:1|B3 r14 {f} d(F4)
EH C5~B#4:18|C5 r14 {f} d(C5)|F4~Gn4:6 F4~G#4:4 A4:1 B4:1 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1
Cl1 A5~G#5:6 A5 r10|r4 {f} E5,F#5,G#5:2 A5~G#5:6 A5:1 G#5:1 A5:1 Gn5:1 Fn5:1 E5:1|D5~Eb5:6 D5 r10
Cl2 r4 {f} E5,F#5,G#5:2 A5~G#5:12|A5~G#5:6 A5 r10|r4 {f} u(G4) D5~En5:4 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1
Cl3 A4 r14 {f} E5,D5,C#5,Bn4:2|A4~G#4:12 A4:1 G#4:1 A4:1 Gn4:1 Fn4:1 E4:1|D4 r14 {f} d(A4)
BCl A4~G#4:18|A4 r14 {f} d(A4)|D4~Eb4:6 D4~En4:4 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
Fg123 r6 F2':3 C4':1 F3' F3':3 F4':1 C4'|{ff} =|{f} r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H13 D5' r10 D4':3 D5':1 A4'|D5' r10 {ff} D4':3 D5':1 A4'|C5' r10 {f} D4':3 D5':1 G4'
H24 r6 A3':3 A4':1 D4' D4' r4|{ff} =|r6 {f} G3':3 G4':1 D4' D4' r4
H57 F#5:3^ {dim} F#5:9^ F#5:6^|F#5:4 r12 {ff} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {ff} D5
H68 -|r16 {ff} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {ff} D5
Tp23 F#4:4 r14|-|r16 {ff} D4
Tb12 -|r16 {ff} F3|G3>:3 E3':1 G3' B3:12^
Vn1 F6,C6,A#5,F5,C5:4 A#4 r4 C5+C6,D#5+D#6,E#5+E#6:2 F5+F6 r4|=|{f} E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4
Vn2 F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4 C4,D#4,E#4:2|F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4 F4,En4,Dn4,C4:2|B3 r4 {f} B5,F5,D5,B4,F4:4 D4 r4 d(F4)
Va r4 C4+C5,D#4+D#5,E#4+E#5:2 F4+F5 r4 F5,C5,A#4,F4,C4:4 A#3|=|r4 {f} E5,D5,C5:2 B4 r4 F5,D5,B4,F4,D4:4 B3
Vc r6 F2':3 C4':1 F3' F3':3 F4':1 C4'|{ff} =|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
@10 28
Pc1 r10 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5:1 Cn5:1 Dn5:1 E5:1 F5:1 G5:1 F5 r4|r10 {f} F4,G#4,A#4:2 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1
Pc2 B4~Cn5:6 B4~C#5:4 D5:1 E5:1 F5 r4|r10 {f} Cn5,D5,E5:2 F5~G5:6|F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4
Fl1 r10 {f} u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 Cn6:1 B5:1 Cn6:1 C#6:1 D#6:1 E6:1 Cn6:1 Dn6:1 E6:1 F6:1 G6:1 F6 r4|r10 {f} F5,G#5,A#5:2 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1
Fl2 B5~Cn6:6 B5~C#6:4 D6:1 E6:1 F6 r4|r10 {f} Cn6,D6,E6:2 F6~G6:6|F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4
Ob1 r4 {f} u(E4) B4~C#5:4 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5 r10|r4 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1
Ob2 B4~Cn5:6 B4 r10|r4 {f} B4,C#5,D#5:2 E5:1 Cn5:1 Dn5:1 E5:1 F5:1 G5:1 F5~G5:6|F5~G5:6 F5 r10
Ob3 B3~Cn4:6 B3~C#4:4 D4:1 E4:1 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1|B3 r14 {f} C4,D4,E4:2|F4~G4:18
EH F4 r14 {f} d(C5)|F4:1 Gn4:1 F4:1 Gn4:1 G#4:1 A#4:1 B4:1 Gn4:1 An4:1 B4:1 C5:1 D5:1 C5~D5:6|C5 r14 {f} u(F4)
Cl1 r4 {f} u(G4) D5~En5:4 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 Eb5:1 D5:1 Eb5:1 En5:1 F#5:1 G5 r10|r4 {f} u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1
Cl2 D5~Eb5:6 D5 r10|r4 {f} D5,En5,F#5:2 G5:1 Eb5:1 Fn5:1 G5:1 A5:1 B5:1 A5~B5:6|A5~B5:6 A5 r10
Cl3 D4~Eb4:6 D4~En4:4 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4 r14 {f} E4,F4,G4:2|A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 D4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1
BCl D4 r14 {f} d(A4)|D4:1 Eb4:1 D4:1 Eb4:1 En4:1 F#4:1 G4:1 Eb4:1 Fn4:1 G4:1 A4:1 B4:1 A4~B4:6|A4 r14 {f} u(D4)
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 Cn3':3 Cn4':1 G3' F3':3 F4':1 C#4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H13 C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 An4'|D5' r10 D4':3 D5':1 G4'
H24 r6 G3':3 G4':1 D4' D4' r4|r6 Ab3':3 Ab4':1 Eb4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
H57 Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 D5|Eb5>:3 C5':1 Eb5' Ab5:6 D5:6|G4>:3 Bb4':1 D5' G5:12^
H68 Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6|D4>:3 G4':1 Bb4' D5:12^
Tp2 Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6|Bb3>:3 D4':1 G4' Bb4:12^
Tp3 r16 {f} D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6|Bb3>:3 D4':1 G4' Bb4:12^
Tb12 B3:12^ B3 r2 {f} F3|G3>:3 E3':1 G3' Cn4:6 F3:6|D3>:3 F3':1 B3' D4:12^
Vn1 E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 Cn5+Cn6,D5+D6,E5+E6:2 F5+F6 r4|F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4
Vn2 B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4 Cn6,G5,E5,Cn5,G4:4 E4 r4 F4,E4,D4,C#4:2|B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)
Va r4 {f} E5,D5,C5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|r4 B3+B4,C#4+C#5,D#4+D#5:2 E4+E5 r4 F5,C#5,A#4,F4,C#4:4 A#3|r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3
Vc r6 D3':3 B3':1 F3' F3':3 F4':1 B3'|r6 Cn3':3 Cn4':1 G3' F3':3 F4':1 C#4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
@11 31
Pc1 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4|r10 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4~Cn5:6 B4~C#5:4 D5:1 E5:1 F5 r4
Pc2 r10 {f} F4,G#4,A#4:2 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|B4~Cn5:6 B4~C#5:4 D5:1 E5:1 F5 r4|r10 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Fl1 F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4|r10 {f} u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5~Cn6:6 B5~C#6:4 D6:1 E6:1 F6 r4
Fl2 r10 {f} F5,G#5,A#5:2 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1|B5~Cn6:6 B5~C#6:4 D6:1 E6:1 F6 r4|r10 {f} u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1
Ob1 F5~G5:6 F5 r10|r4 {f} u(E4) B4~C#5:4 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4~Cn5:6 B4 r10
Ob2 r4 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|B4~Cn5:6 B4 r10|r4 {f} u(E4) B4~C#5:4 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Ob3 F4~G4:12 F4 r2 d(F4)|B3~Cn4:6 B3~C#4:4 D4:1 E4:1 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1|B3 r14 {f} d(F4)
EH C5~D5:6 C5:1 D5:1 C5:1 B4:1 A4:1 G4:1 F4:1 G4:1 A4:1 B4:1 C5:1 A4:1|F4 r14 {f} d(C5)|F4~Gn4:6 F4~G#4:4 A4:1 B4:1 C5:1 D5:1 C5:1 B4:1 A4:1 G4:1
Cl1 A5~B5:6 A5 r10|r4 {f} u(G4) D5~En5:4 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5~Eb5:6 D5 r10
Cl2 r4 {f} u(D5) A5:1 G5:1 F5:1 E5:1 D5:1 C#5:1 D5:1 E5:1 F5:1 G5:1 A5:1 F5:1|D5~Eb5:6 D5 r10|r4 {f} u(G4) D5~En5:4 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1
Cl3 A4~B4:12 A4 r2 d(A4)|D4~Eb4:6 D4~En4:4 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4 r14 {f} d(A4)
BCl A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1|D4 r14 {f} d(A4)|D4~Eb4:6 D4~En4:4 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|=
H13 D5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|=
H24 r6 G3':3 G4':1 D4' D4' r4|=|=
H57 G5:12^ G5 r2 {ff} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {ff} D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 {ff} D5
H68 D5:12^ D5 r2 {ff} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {ff} D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 {ff} D4
Tp2 Bb4:12^ Bb4 r4|-|r16 D4
&Tp1 -|r16 D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 D4
Tp3 Bb4:12^ Bb4 r4|r16 D4|Eb4>:3 C4':1 Eb4' G4:12^
Tb12 D4:12^ D4 r2 {ff} F3|G3>:3 E3':1 G3' B3:12^|B3:12^ B3 r2 {f} F3
Vn1 F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|=
Vn2 B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)|=|=
Va r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 E5,D5,Cn5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|=
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|=
@12 34
Pc1 r10 {f} C5,D5,E5:2 F5~G5:6|F5~G#5:6 F5:1 G#5:1 F5:1 E5:1 D#5:1 C5:1 B4 r4|r10 {f} F4,G#4,A#4:2 B4:1 C5:1 D#5:1 E5:1 F5:1 Gn5:1
Pc2 B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5:1 C#5:1 Dn5:1 E5:1 F5:1 G5:1 F5 r4|r10 {f} F4,G#4,A#4:2 B4:1 C5:1 D#5:1 E5:1 F5:1 G#5:1|F5~G#5:6 F5:1 G#5:1 F5:1 E5:1 D#5:1 C5:1 B4 r4
Fl1 r10 {f} C6,D6,E6:2 F6~G6:6|F6~G#6:6 F6:1 G#6:1 F6:1 E6:1 D#6:1 C6:1 B5 r4|r10 {f} F5,G#5,A#5:2 B5:1 C6:1 D#6:1 E6:1 F6:1 Gn6:1
Fl2 B5:1 Cn6:1 B5:1 Cn6:1 C#6:1 D#6:1 E6:1 C#6:1 Dn6:1 E6:1 F6:1 G6:1 F6 r4|r10 {f} F5,G#5,A#5:2 B5:1 C6:1 D#6:1 E6:1 F6:1 G#6:1|F6~G#6:6 F6:1 G#6:1 F6:1 E6:1 D#6:1 C6:1 B5 r4
Ob1 r4 {f} B4,C#5,D#5:2 E5:1 C#5:1 Dn5:1 E5:1 F5:1 G5:1 F5~G5:6|F5~G#5:6 F5 r10|r4 {f} B4,C5,D#5,E5:2 F5:1 G#5:1 F5:1 E5:1 D#5:1 C5:1 B4:1 C5:1 D#5:1 E5:1 F5:1 Gn5:1
Ob2 B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5 r10|r4 {f} B4,C5,D#5,E5:2 F5:1 G#5:1 F5:1 E5:1 D#5:1 C5:1 B4:1 C5:1 D#5:1 E5:1 F5:1 G#5:1|F5~G#5:6 F5 r10
Ob3 B3:1 Cn4:1 B3:1 Cn4:1 C#4:1 D#4:1 E4:1 C#4:1 Dn4:1 E4:1 F4:1 G4:1 F4~G4:6|F4 r14 {f} B3,C4,D#4,E4:2|F4~G#4:6 F4:1 G#4:1 F4:1 E4:1 D#4:1 C4:1 B3:1 C4:1 D#4:1 E4:1 F4:1 Gn4:1
EH F4 r14 {f} G4,A#4,B4:2|C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1|C5 r14 {f} F4,G4,An4,B4:2
Cl1 r4 {f} D5,En5,F#5:2 G5:1 E5:1 Fn5:1 G5:1 A5:1 B5:1 A5~B5:6|A5~Bn5:6 A5 r10|r4 {f} D5,E5,F#5,G5:2 A5:1 Bn5:1 A5:1 G5:1 F#5:1 E5:1 D5:1 E5:1 F#5:1 G5:1 A5:1 Bb5:1
Cl2 D5:1 Eb5:1 D5:1 Eb5:1 En5:1 F#5:1 G5 r10|r4 {ff} D5,E5,F#5,G5:2 A5:1 Bn5:1 A5:1 G5:1 F#5:1 E5:1 D5:1 E5:1 F#5:1 G5:1 A5:1 Bn5:1|A5~Bn5:6 A5 r10
Cl3 D4:1 Eb4:1 D4:1 Eb4:1 En4:1 F#4:1 G4:1 E4:1 Fn4:1 G4:1 A4:1 B4:1 A4~B4:6|A4 r14 {f} D4,E4,F#4,G4:2|A4~Bn4:6 A4:1 Bn4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 E4:1 F#4:1 G4:1 A4:1 Bb4:1
BCl D4 r14 {f} E4,F#4,G4:2|A4~Bn4:6 A4:1 Bn4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 E4:1 F#4:1 G4:1 A4:1 Bn4:1|A4 r14 {f} D4,E4,Fn4,G4:2
Fg123 r6 E2':3 G3':1 E3' F3':3 F4':1 C4'|{ff} r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=
H13 C5' r10 D4':3 D5':1 A4'|D5' r10 {ff} D4':3 D5':1 G4'|=
H24 r6 C4':3 Eb4':1 C4' D4' r4|{ff} r6 G3':3 G4':1 D4' D4' r4|=
H57 Eb5>:3 C5':1 Eb5' An5:6 D5:6|{ff} B4+D5>:3 D5+G5':1 G5+B5' B4+D5:12^|B4+D5:12^ B4+D5 r4
H68 Eb4>:3 C4':1 Eb4' An4:6 D4:6|{ff} G4>:3 B4':1 D5' G4:12^|G4:12^ G4 r4
Tp12 Eb4>:3 C4':1 Eb4' An4:6 D4:6|{ff} B3+D4>:3 D4+G4':1 G4+B4' B4+D5:12^|B4+D5:12^ B4+D5 r4
Tp3 G4:4 r14|{ff} G3>:3 B3':1 D4' G4:12^|G4:12^ G4 r4
Tb12 G3>:3 E3':1 G3' C#4:6 F3:6|{ff} B3:12 D#4>:3 B3':1 D#4'|F4:6^ F4 r8 {f} F3
Tb34 [F] -|-|r16 {f} F2
Vn1 E6,B5,G5,E5,B4:4 G4 r4 C5+C6,D5+D6,E5+E6:2 F5+F6 r4|{ff} F6,D#6,B5,F5,D#5:4 B4 r4 B4+B5,C5+C6,D#5+D#6,E5+E6:2 F5+F6 r4|=
Vn2 B3 r4 C#6,G5,E5,C5,G4:4 E4 r4 d(F4)|B3 r4 B5,F5,D#5,B4,F4:4 D#4 r4 F4,E4,D#4,C4:2|B3 r4 B5,F5,D#5,B4,F4:4 D#4 r4 F4,E4,Dn4,C4:2
Va r4 B3+B4,C4+C5,D#4+D#5:2 E4+E5 r4 F5,C5,A#4,F4,C4,A#3:4 F3|r4 B3+B4,C4+C5,D#4+D#5,E4+E5:2 F4+F5 r4 F5,D#5,B4,F4,D#4:4 B3|=
Vc r6 E2':3 G3':1 E3' F3':3 F4':1 C4'|{ff} r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 D#3':3 B3':1 F3' F3':3 F4':1 B3'
@13 37
Pc1 F5~G5:12 F5 r4|r10 {f} u(B4) F5~G5:6|A5~B5:12 A5 r4
Pc2 r10 {f} u(B4) F5~G5:6|F5~G5:12 F5 r4|r10 {f} u(D5) A5~B5:6
Fl1 F6~G6:12 F6 r4|r10 {f} u(B5) F6~G6:6|A6~B6:12 A6 r4
Fl2 r10 {f} u(B5) F6~G6:6|F6~G6:12 F6 r4|r10 {f} u(D6) A6~B6:6
Ob1 F5~G5:6 F5 r10|r4 {f} u(B4) F5~G5:12|A5~B5:6 A5 r10
Ob2 r4 {f} u(B4) F5~G5:12|F5~G5:6 F5 r10|r4 {f} u(D5) A5~B5:12
Ob3 F4 r14 {f} u(B3)|F4~G4:18|A4 r14 {f} u(D4)
EH C5~D5:18|C5 r14 {f} u(A4)|E5~F5:18
Cl1 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|C6~D6:6 C6 r10
Cl2 r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(F5) C6~D6:12
Cl3 A4 r14 {f} u(D4)|A4~B4:18|C5 r14 {f} u(F4)
BCl A4~B4:18|A4 r14 {f} u(F4)|C5~D5:18
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|r6 A2':3 D4':1 A3' A3':3 A4':1 E4'
H13 G4' r10 D4':3 D5':1 G4'|Bb4' r10 D4':3 D5':1 G4'|D5' r10 F4':3 F5':1 C5'
H24 r6 G3':3 G4':1 D4' D4' r4|=|r6 F3':3 Bb4':1 F4' F4' r4
Tp3 -|-|-
Tb12 B3>:3 F3':1 B3' D4:6 B3:6|D4>:3 B3':1 D4' F4:6 D4:6|F4>:3 D4':1 F4' A4:6 A3:6
Tb34 B2>:3 F2':1 B2' D3:6 B2:6|D3>:3 B2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 A2:6
Vn1 F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|=|A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4
Vn2 B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4 r4 D4,C4,B3:2|A3 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)
Va r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|=|[G] r4 u(D4+D5) A4+A5 r4 A5,E5,C5,A4,E4,C4:4 A3
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|=|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E4'
@14 40
Pc1 r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6
Pc2 A5~B5:12 A5 r4|r10 {f} u(D5) A5~B5:6|A5~B5:12 A5 r4
Fl1 r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:4 A6:1 F6:1
Fl2 A6~B6:12 A6 r4|r10 {f} u(D6) A6~B6:6|A6~B6:12 A6 r4
Ob1 r4 u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12
Ob2 A5~B5:6 A5 r10|r4 {f} u(D5) A5~B5:12|A5~B5:6 A5 r10
Ob3 A4~B4:18|A4 r14 {f} u(D4)|A4~B4:18
EH E5 r14 {f} u(A4)|E5~F5:18|E5 r14 {f} C5,B4,A4:2
Cl1 r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:10 C6:1 A5:1
Cl2 C6~D6:6 C6 r10|r4 {f} u(F5) C6~D6:12|C6~D6:6 C6 r10
Cl3 C5~D5:18|C5 r14 {f} u(F4)|C5~D5:16 C5:1 A4:1
BCl C5 r14 {f} u(F4)|C5~D5:18|C5 r14 {f} A4,G4,F4:2
Fg123 [F] r6 [T] D3':3 D4':1 A3' A3':3 A4':1 D4'|r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|=
H13 Bb4' r10 F4':3 F5':1 Bb4'|=|D5' r10 F4':3 F5':1 Bb4'
H24 r6 Bb3':3 Bb4':1 F4' F4' r4|=|=
Tp3 r16 {f} F3'|Bb3>:3 F3':1 Bb3' D4:6 Bb3:6|D4>:3 Bb3':1 D4' F4:6 D4:6
Tb12 D4>:3 A3':1 D4' F4:6^ F4 r2 {pf} A2+A3|D3+D4>:3 A2+A3':1 D3+D4' F3+F4:6 D3+D4:6|F3+F4>:3 D3+D4':1 F3+F4' A3+A4:6 F3+F4:6
Tb34 D3>:3 A2':1 D3' F3:6^ F3 r2 {pf} A2|D3>:3 A2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 F3:6
Vn1 A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|=|=
Vn2 D4 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)|=|D4 r4 D6,A5,F5,D5,A4:4 F4 r4 F4,E4,D4:2
Va r4 u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4|=|=
Vc r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|=|=
@15 43
Pc1 C6~D6:12 C6 r4|r10 {ff} C5,D#5,E#5:2 F5~E#5:4 F5,E#5,F5:2|Gn5 r16|-
Pc2 r10 {f} F5,G#5,A5,B5:2 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1|F5~E#5:12 F5 r4|-|-
Fl1 C6~D6:12 C6 r4|r10 {ff} C6,D#6,E#6:2 F6~E#6:4 F6,E#6,F6:2|Gn6 r16|-
Fl2 r10 {ff} F5,G#5,A5,B5:2 C6~D6:4 D#6:1 E#6:1|F6~E#6:12 F6 r4|-|-
Ob1 C6~D6:6 C6 r10|r4 {ff} C5,D#5,E#5:2 F5~E#5:6 F5~E#5:4 F5,E#5,F5:2|Gn5 r16|-
Ob2 r4 {f} F5,G#5,A5,B5:2 C6~D6:6 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1|F5~E#5:6 F5 r10|{fp} G5:12^ G5:4 G5:1 G5:1|{fp} G5:12^ {cr} G5:4 G5:1 G5:1
Ob3 C5~D5:12 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1|F4 r16|{fp} D#5:12^ D#5:4 D#5:1 D#5:1|{fp} D#5:12^ {cr} D#5:4 D#5:1 D#5:1
EH G4 r14 {f} G5,F5,E5,D#5:2|C5~B#4:16 C5,B#4,C5:2|{fp} A#4:12^ A#4:4 A#4:1 A#4:1|{fp} A#4:12^ {cr} A#4:4 A#4:1 A#4:1
Cl1 E5~F5:6 E5 r10|r4 {ff} E5,F#5,G#5:2 A5~G#5:6 A5~G#5:4 A5,G#5,A5:2|{fp} B5:12^ B5:4 B5:1 B5:1|{fp} B5:12^ {cr} B5:4 B5:1 B5:1
Cl2 r4 {f} A4,Bn4,C5,D5:2 E5~F5:10 F#5:1 G#5:1|A5~G#5:6 A5 r10|{fp} F#5:12^ F#5:4 F#5:1 F#5:1|{fp} F#5:12^ {cr} F#5:4 F#5:1 F#5:1
Cl3 E4~F4:16 F#4:1 G#4:1|A4~G#4:16 A4,G#4,A4:2|{fp} B4:12^ B4:4 B4:1 B4:1|{fp} B4:12^ {cr} B4:4 B4:1 B4:1
BCl E4~F4:16 F#4:1 G#4:1|A4 r16|{fp} D4:12^ D4:4 D4:1 D4:1|{fp} D4:12^ {cr} D4:4 D4:1 D4:1
Fg123 [F] r6 [T] C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4' [T]|{fp} B3+D#4+G4:12^ B3+D#4+G4:4 B3+D#4+G4:1 B3+D#4+G4:1|{fp} B3+D#4+G4:12^ {cr} B3+D#4+G4:4 B3+D#4+G4:1 B3+D#4+G4:1
H13 A4 r10 A4':3 E5':1 A4'|D5' r10 D4':3 D5':1 A4'|G4 r16|-
H24 r6 A3':3 A4':1 D4' A4' r4|r6 A3':3 A4':1 D4' D4' r4|-|-
H56 -|r16 {f} D4|{fp} G4:6 Bn4:3 G4:1 Bn4 {cr} Eb5:4 Eb4|=
H78 -|r16 {f} D4|{fp} G4:6 Bn4:3 G4:1 Bn4 {cr} Eb5:4 Eb4|=
Tp123 F4>:3 D4':1 F4' A4:6 A3:6|D4>:3 A3':1 D4' F#4:12|-|-
&Tp23 -|-|r10 {p} G3+G4:1 G3+G4:1 G3+G4 r2 G3+G4:1 G3+G4:1|G3+G4 r8 {cr} G3+G4:1 G3+G4:1 G3+G4:4 G3+G4:1 G3+G4:1
Tb12 A3>:3 F3':1 A3' C4:6 C3:6|F3>:3 C3':1 F3' A#3:12|-|-
Tb34 A3>:3 F3':1 A3' C4:6 C3:6|F3>:3 C3':1 F3' A#3:12|-|-
Vn1 F6,C6,A5,F5,C5:4 A4 r4 F5+F6,E5+E6,D5+D6:2 C5+C6 r4|F6,C6,A#5,F5,C5:4 A#4 r4 C5+C6,D#5+D#6,E#5+E#6:2 F5+F6 r4|D#4+B4+G5' r16|-
Vn2 C4 r4 C6,A5,F5,C5,A4:4 F4 r4 C4,D#4,E#4:2|F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4 C4,D#4,E#4,F4:2|Gn4' r16|-
Va r4 F5,E5,D5:2 C5 r4 G#5,E#5,C5,G#4,E#4:4 C4|r4 [A] C4+C5,D#4+D#5,E#4+E#5:2 F4+F5 r4 F5,C5,A#4,F4,C4,A#3:4 F3|B3+D#4' r16|-
Vc r6 C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4'|-|r16 {mf} d(B3)
Cb -|r16 {f} F3,G#3,A#3:2|B3 r16|r16 {mf} d(B3)
@16 47
Fl1 -|-|-|-|-|-
Fl2 -|-|-|-|-|-
Ob1 -|-|{f} Fn5:6 {p} Cn5:6^ Cn5:4 Cn5:1 Cn5:1|{f} Fn5:6 {p} Cn5:6^ {cr} Cn5:4 E5:1 E5:1|{f} C#5 r16|-
Ob2 {f} G#5 r16|-|{f} Cn5:6 {p} E5:6^ E5:4 E5:1 E5:1|{f} Cn5:6 {p} E5:6^ {cr} E5:4 Cn5:1 Cn5:1|{f} A#4 r16|-
Ob3 {f} E5 r16|-|{f} A4:6 {p} Gn4:6^ Gn4:4 Gn4:1 Gn4:1|{f} A4:6 {p} Gn4:6^ {cr} Gn4:4 Gn4:1 Gn4:1|{p} F#4 r16|-
EH {f} B4 r16|-|{f} Cn5:6 {p} B4:6^ B4:4 B4:1 B4:1|{f} Cn5:6 {p} B4:6^ {cr} B4:4 B4:1 B4:1|{f} G#4 r16|-
Cl1 {f} Bn5 r16|-|{f} Ab5:6 {p} Eb5:6^ Eb5:4 Eb5:1 Eb5:1|{f} Ab5:6 {p} Eb5:6^ {cr} Eb5:4 G5:1 G5:1|{p} En5 r16|-
Cl2 {f} G5 r16|-|{f} Eb5:6 {p} G5:6^ G5:4 G5:1 G5:1|{f} Eb5:6 {p} G5:6^ {cr} G5:4 Eb5:1 Eb5:1|{p} C#5 r16|-
Cl3 {f} Bn4 r16|-|{f} C5:6 {p} Bb4:6^ Bb4:4 Bb4:1 Bb4:1|{f} C5:6 {p} Bb4:6^ {cr} Bb4:4 Bb4:1 Bb4:1|{p} An4 r16|-
BCl {f} D4 r16 [F]|{f} G2:18|C3 r16|-|-|{f} A2:18^
Fg1 {f} G#4 r16|{f} Gn4 F#4 Fn4 E4 Eb4 Dn4 C#4 Cn4 B3|{f} Fn4:6 {p} Cn4:6^ Cn4:4 Cn4:1 Cn4:1|{f} Fn4:6 {p} Cn4:6^ {cr} Cn4:4 E4:1 E4:1|{f} C#4 r16|{f} A4 G#4 Gn4 F#4 Fn4 E4 D#4 Dn4 C4
Fg2 [T] {f} E4 r16|{f} E4 D#4 Dn4 C#4 Cn4 B3 A#3 An3 G#3|{f} A3:6 {p} Cn4:6^ Cn4:4 Cn4:1 Cn4:1|{f} A3:6 {p} Cn4:6^ {cr} Cn4:4 Cn4:1 Cn4:1|{f} A#3 r16|{f} F4 E#4 En4 D#4 Dn4 C4 B#3 Bn3 A#3
Fg3 {f} B3 r16|{f} E2:18|[T] {f} Cn4:6 {p} E4:6^ E4:4 E4:1 E4:1|{f} Cn4:6 {p} E4:6^ {cr} E4:4 G3:1 G3:1|{f} F#3 r16 [F]|{f} F2:18^
H13 {p} C5:12^ {cr} C5:6^|C5:12^ {f} C5:6|-|-|{p} D5:6^ {cr} D5:12^|D5:12^ {f} D5:6
H24 {p} C4:12^ {cr} C4:6^|C4:12^ {f} C4:6|-|-|{p} D4:6^ {cr} D4:12^|D4:12^ {f} D4:6
H57 {f} C4+C5 r16|r16 {f} C4|{f} F4:6 {p} Ab4:3 Eb4:1 Ab4 C5:4 C4|{f} F4:6 {p} Ab4:3 Eb4:1 Ab4 C5:4 C4|{f} D4 r16|-
H68 {f} C4+C5 r16|r16 {f} C4|{f} F4:6 {p} Ab4:3 Eb4:1 Ab4 C5:4 C4|{f} F4:6 {p} Ab4:3 Eb4:1 Ab4 C5:4 C4|{f} D4 r16|-
Tp23 G3+G4> r16|-|r10 {p} C4:1 C4:1 C4 r2 C4:1 C4:1|F3+F4 r8 {cr} C4:1 C4:1 C4 r2 C4:1 C4:1|{f} D4> r16|-
Pk1 -|{p} E3%:9^ {cr} E3%:9|-|-|-|{p} F#2%:9^ {cr} F#2%:9
Vn1 {p} Cn6'~B5:9 {cr} B5'~Cn6:9|{mf} Cn6':1 Cn6':1 B5':1 B5':1 Bb5':1 Bb5':1 A5':1 A5':1 G#5':1 G#5':1 Gn5':1 Gn5':1 F#5':1 F#5':1 Fn5':1 Fn5':1 E5':1 E5':1|Fn5 Cn5:3 A4:1 E5 r10|{fp} Fn5 Cn5:3 A4:1 E5 r10|{p} D6'~C#6:6 {cr} D6'~C#6:12|{f} D6':1 D6':1 C#6':1 C#6':1 Cn6':1 Cn6':1 B5':1 B5':1 Bb5':1 Bb5':1 A5':1 A5':1 G#5':1 G#5':1 Gn5':1 Gn5':1 F5':1 F5':1
Vn2 {p} E5'~G#5:9 {cr} G#5'~E5:9|{mf} Gn5':1 Gn5':1 F#5':1 F#5':1 Fn5':1 Fn5':1 E5':1 E5':1 D#5':1 D#5':1 Dn5':1 Dn5':1 C#5':1 C#5':1 Cn5':1 Cn5':1 B4':1 B4':1|Cn5 r16|-|{p} F5'~A#5:6 {cr} F5'~A#5:12|{f} An5':1 An5':1 G#5':1 G#5':1 Gn5':1 Gn5':1 F#5':1 F#5':1 Fn5':1 Fn5':1 E5':1 E5':1 D#5':1 D#5':1 Dn5':1 Dn5':1 C5':1 C5':1
Va {p} G#4'~B4:9 {cr} B4'~G#4:9|{mf} E5':1 E5':1 D#5':1 D#5':1 Dn5':1 Dn5':1 C#5':1 C#5':1 B#4':1 B#4':1 Bn4':1 Bn4':1 A#4':1 A#4':1 An4':1 An4':1 G#4':1 G#4':1|A4 r16|-|{p} A#4'~C5:6 {cr} A#4'~C5:12|{f} F5':1 F5':1 E#5':1 E#5':1 En5':1 En5':1 D#5':1 D#5':1 Dn5':1 Dn5':1 C5':1 C5':1 B#4':1 B#4':1 Bn4':1 Bn4':1 A#4':1 A#4':1
Vc E3 r16|r16 {mf} E3,F3,G#3:2|A3 r16|r16 {mf} Cn4,B3,A3,G3:2|F3 r16|-
Cb E3 r16|r16 {mf} E3,F3,G#3:2|A3 r16|r16 {mf} Cn4,B3,A3,G3:2|F3 r16|r16 F3,G#3,A#3:2
@17 53
Pc1 -|-|-|-|-|{p} F5~G5%:9 {cr} F5~G5%:7 E#5,F5,G5:2
Fl1 r12 {p} (G5)B5>':4 r2|r12 (G5)B5>':4 r2|r12 {cr} (Cn6)E6>':4 r2|r12 (Cn6)E6>':4 r2|-|{p} E6~C6:4 {cr} E6~C6:14
Fl2 -|-|r12 {cr} (G5)Cn6>':4 r2|r12 (G5)Cn6>':4 r2|-|{p} C6~A#5:4 {cr} C6~A#5:14
Ob1 r12 {p} (D#5)G5>':4 r2|r12 {cr} (D#5)G5>':4 r2|r12 (E5)G5>':4 r2|r12 (E5)G5>':4 r2|{p} G5~F5:6 {cr} G5~F5:12|G5~F5:18
Ob2 r12 {p} (B4)D#5>':4 r2|r12 {cr} (B4)D#5>':4 r2|r12 (Cn5)E5>':4 r2|r12 (Cn5)E5>':4 r2|{p} E5~C5:6 {cr} E5~C5:12|E5~C5:18
Ob3 r12 {p} (G4)B4>':4 r2|r12 {cr} (G4)B4>':4 r2|r12 (G4)Cn5>':4 r2|r12 (G4)Cn5>':4 r2|-|r16 {ff} B3,C4,D#4,E4:2
EH {p} D5:12^ D5:4 D5:1 D5:1|D5:12^ {cr} D5:4 D5:1 D5:1|D5:12^ D5:4 D5:1 D5:1|=|{p} B4:12^ {cr} B4:6^|B4:18^
Cl1 r12 {p} (F#5)B5>':4 r2|r12 {cr} (F#5)B5>':4 r2|r12 (G5)B5>':4 r2|r12 (G5)B5>':4 r2|-|{p} E5~C#5:4 {cr} E5~C#5:14
Cl2 r12 {p} (D5)F#5>':4 r2|r12 {cr} (D5)F#5>':4 r2|r12 (Eb5)G5>':4 r2|r12 (Eb5)G5>':4 r2|{p} C#5~E5:6 {cr} C#5~E5:12|C#5~E5:18
Cl3 r12 {p} (Bb4)D5>':4 r2|r12 {cr} (Bb4)D5>':4 r2|r12 (Bb4)Eb5>':4 r2|r12 (Bb4)Eb5>':4 r2|-|r16 {ff} D4,E4,F#4,G4:2
BCl {p} D3 r16|-|{p} Eb3:6 G3:3 {cr} Eb3':1 G3' Bb3>:4 Bb2|Eb3:6 G3:3 Eb3':1 G3' Bb3>:4 Bb2|{p} A2:12^ {cr} A2:6^|A2:18^
Fg12 [T] {p} B3+D#4:12^ B3+D#4:4 B3+D#4:1 B3+D#4:1|B3+D#4:12^ {cr} B3+D#4:4 B3+D#4:1 B3+D#4:1|Cn4+E4:12^ Cn4+E4:4 Cn4+E4:1 Cn4+E4:1|=|{p} A#3+C4:12^ {cr} A#3+C4:6^|A#3+C4:18^
Fg3 [F] {p} B2 r16|-|{p} Cn3:6 E3:3 {cr} Cn3:1 E3 G3>:4 G2|Cn3:6 E3:3 Cn3:1 E3 G3>:4 G2|{p} F2:12^ {cr} F2:6^|F2:18^
H13 -|-|{p} C5+Eb5:12^ {cr} C5+Eb5:4 C5+Eb5:1 C5+Eb5:1|C5+Eb5:12^ C5+Eb5:4 C5+Eb5:1 C5+Eb5:1|r16 D4+D5:1 D4+D5:1|{cr} D4+D5:18
H24 -|-|{p} C4+Ab4:12^ {cr} C4+Ab4:4 C4+Ab4:1 C4+Ab4:1|C4+Ab4:12^ C4+Ab4:4 C4+Ab4:1 C4+Ab4:1|{p} D4+D5:12^ {cr} D4+D5:4 D4+D5:1 D4+D5:1|{cr} D4+D5:18
H57 -|-|-|-|{p} D5:12^ {cr} D5:6^|D5:18^
H68 -|-|-|-|{p} D4:12^ {cr} D4:6^|D4:18^
Tp23 r10 {p} G3+G4:1 G3+G4:1 G3+G4 r4|=|r10 C4+C5:1 C4+C5:1 C4+C5 r4|r10 {cr} C4+C5:1 C4+C5:1 C4+C5 r4|-|-
Tb12 -|-|-|-|-|r16 {ff} F3
Tb34 -|-|-|-|-|r16 {ff} F2
Pk2 -|-|-|-|{p} F#2%:9^ {cr} F#2%:9^|F#2%:14^ {f} F#2%:4
Vn1 {p} G5 D#5:3 G4:1 B4:6 D#4 r4|G5 D#5:3 G4:1 B4:6 D#4 r4|{cr} G5 E5:3 G4:1 Cn5:6 E4 r4|G5 E5:3 G4:1 Cn5:6 E4 r4|{p} G6'~F6:12 {cr} G6'~F6:6|G6'~F6:18
Vn2 {p} D#5 r10 {p} B4 G4:3 B3:1|D#4:6 G3 r4 B4 G4:3 B3:1|{cr} E4:6 G3 r4 Cn5 G4:3 Cn4:1|E4:6 G3 Cn4':1 Cn4':1 E4':1 E4':1 G4':1 G4':1 Cn5':1 Cn5':1 E5':1 E5':1|{p} A#5'~C6:12 {cr} A#5'~C6:6|A#5'~C6:18
Va {p} B4 r10 {p} B4 G4:3 B3:1|D#4:6 G3 r4 B4 G4:3 B3:1|{cr} E4:6 G3 r4 Cn5 G4:3 Cn4:1|E4:6 G3 E3':1 E3':1 G3':1 G3':1 Cn4':1 Cn4':1 E4':1 E4':1 G4':1 G4':1|{p} C#5'~E5:12 {cr} C#5'~E5:6|C5'~E5:18
Vc {p} B2:6 D#3:3 B2':1 D#3' G3>:4 G2|B2:6 D#3:3 B2':1 D#3' {cr} G3>:4 G2|Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2|=|{p} F2 r16|-
Cb B3 r16|-|-|-|-|-
@18 59
Pc1 [K=B] {ff} F5~G5:12 F5 r4|r10 {ff} u(B4) F5~G5:6|A5~B5:12 A5 r4
Pc2 [K=B] r10 {ff} u(B4) F5~G5:6|F5~G5:12 F5 r4|r10 {ff} D5,E#5,F5,G5:2 A5~B5:6
Fl1 [K=B] {ff} F6~G6:12 F6 r4|r10 {ff} u(B5) F6~G6:6|A6~B6:12 A6 r4
Fl2 [K=B] D6~B5:6 D6 r2 {ff} u(B5) F6~G6:6|F6~G6:12 F6 r4|r10 {ff} D6,E#6,F6,G6:2 A6~B6:6
Ob1 [K=B] B5 r2 {ff} u(B4) F5~G5:12|F5~G5:6 F5 r10|r4 {ff} D5,E#5,F5,G5:2 A5~B5:12
Ob2 [K=B] {ff} F5~G5:6 F5 r10|r4 {ff} u(B4) F5~G5:12|A5~B5:6 A5 r10
Ob3 [K=B] F4~G4:18|F4 r14 {ff} D4,E#4,F4,G4:2|A4~B4:18
EH A#4 r14 {ff} F4,G4,A#4,B4:2|C5~D#5:18|E#5 r14 {ff} B#4,C5,D#5:2
Cl1 [K=D] F5 r2 {ff} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {ff} F5,G#5,A5,B5:2 C6~D6:12
Cl2 [K=D] {ff} A5~B5:6 A5 r10|r4 {ff} u(D5) A5~B5:12|C6~D6:6 C6 r10
Cl3 [K=D] A4~B4:18|A4 r14 {ff} F4,G#4,A4,B4:2|C5~D5:18
BCl [K=D] D3 r14 [G] {ff} u(D4)|A4~B4:18|C5 r14 {ff} G#4,A4,B4:2
Fg12 [K=B] B3+D4 r4 {ff} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' A3':3 A4':1 E#4'
Fg3 [K=B] B2 r4 [T] {ff} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' A3':3 A4':1 E#4'
H13 r12 {f} D4':3 D5':1 G4'|B4' r10 D4':3 D5':1 G4'|D5' r10 F#4':3 F#5':1 C#5'
H24 r6 {f} G3':3 G4':1 D4' D4' r4|=|r6 F#3':3 B4':1 F#4' F#4' r4
H57 D5 r10 {f} D4':3 D5':1 G4'|B4 r10 D4':3 D5':1 G4'|D5' r10 F#4':3 F#5':1 C#5'
H68 D4 r4 {f} G3':3 G4':1 D4' D4' r4|r6 {f} G3':3 G4':1 D4' D4' r4|r6 F#3':3 B4':1 F#4' F#4' r4
Tp3 -|-|{ff} D4>:3 B3':1 D4' F#4:6 F#3:6
Tb12 [K=B] B3>:3 F3':1 B3' D4:6 B3:6|D4>:3 B3':1 D4' F4:6 D4:6|F3+F4>:3 D3+D4':1 F3+F4' A3+A4:6 A2+A3:6
Tb34 [K=B] B2>:3 F2':1 B2' D3:6 B2:6|D3>:3 B2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 A2:6
Pk2 B2 r16|-|-
Vn1 [K=B] {ff} F6,D6,B5,F5,D5:4 B4 B5,F5,D5,B4,F4:4 D4 F5,D5,B4,F4,D4:4 B3|F6,D6,B5,F5,D5:4 B4 B5,F5,D5,B4,F4:4 D4 D6,B5,F5,D5,B4:4 F4|A6,F6,D6,A5,F5:4 D5 D6,A5,F5,D5,A4:4 F4 A5,E#5,Cx5,A4,E#4:4 Cx4
Vn2 [K=B] F4+D5+B5 r2 {ff} u(B3+B4) F4+F5 r2 u(B4+B5) F5+F6 r2 d(F4)|B3 r2 u(B3+B4) F4+F5 r2 u(B4+B5) F5+F6 r2 D4,C4,B3:2|A3 r2 D5,C5,B4:2 A4' r2 D5+D6,C5+C6,B4+B5:2 A4+A5 r2 A4,G4,F4,E#4:2
Va [K=B] {ff} F5,D5,B4,F4,D4:4 B3 B4,F4,D4,B3:4 F3 F4,D4,B3,F3:4 D3|F5,D5,B4,F4,D4:4 B3 B4,F4,D4,B3,F3:4 D3 D5,B4,F4,D4:4 B3|[G] A5,F5,D5,A4,F4:4 D4 [A] D5,A4,F4,D4:4 A3 Cx5,A4,E#4,Cx4:4 A3
Vc [K=B] {ff} (F2,G2,A2)B2 r4 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E#4'
Cb [K=B] {ff} (F2,G2,A2)B2 r16|-|-
@19 62
Pc1 r10 {ff} D5,E#5,F5,G5:2 A5~B5:6|A5~B5:12 A5 r4|r10 {ff} D5,E#5,F5,G5:2 A5~B5:6
Pc2 A5~B5:12 A5 r4|r10 {ff} D5,E#5,F5,G5:2 A5~B5:6|A5~B5:12 A5 r4
Fl1 r10 {ff} D6,E#6,F6,G6:2 A6~B6:6|A6~B6:12 A6 r4|r10 {ff} D6,E#6,F6,G6:2 A6~B6:4 A6:1 F6:1
Fl2 A6~B6:12 A6 r4|r10 {ff} D6,E#6,F6,G6:2 A6~B6:6|A6~B6:12 A6 r4
Ob1 A5~B5:6 A5 r10|r4 {ff} D5,E#5,F5,G5:2 A5~B5:12|A5~B5:6 A5 r10
Ob2 r4 {ff} D5,E#5,F5,G5:2 A5~B5:12|A5~B5:6 A5 r10|r4 {ff} D5,E#5,F5,G5:2 A5~B5:12
Ob3 A4 r14 {ff} D4,E#4,F4,G4:2|A4~B4:18|A4 r14 F4,G4,A4,B4:2
EH E#5~F5:18|E#5 r14 {ff} A#4,B#4,C5,D#5:2|E#5~F5:18
Cl1 C6~D6:6 C6 r10|r4 {ff} F5,G#5,A5,B5:2 C6~D6:12|C6~D6:6 C6 r10
Cl2 r4 {ff} F5,G#5,A5,B5:2 C6~D6:12|C6~D6:6 C6 r10|r4 {ff} F5,G#5,A5,B5:2 C6~D6:10 C6:1 A5:1
Cl3 C5 r14 {ff} F4,G#4,A4,B4:2|C5~D5:18|C5 r14 A4,G#4,F4:2
BCl C5~D5:18|C5 r14 {ff} F4,G#4,A4,B4:2|C5~D5:18
Fg123 r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|=|=
H1357 B4 r10 F#4':3 F#5':1 B4'|B4' r10 F#4':3 F#5':1 B4'|D5 r10 F#4':3 F#5':1 B4'
H2468 r6 B3':3 B4':1 F#4' F#4' r4|=|=
Tp1 -|-|{f} D4>:3 B3':1 D4' F#4:6 D4:6
Tp2 r16 {f} F#3'|B3>:3 F#3':1 B3' D4:6 B3:6|D4>:3 B3':1 D4' F#4:6 D4:6
Tp3 B3>:3 F#3':1 B3' D4:6^ D4 r2 {f} F#3|B3>:3 F#3':1 B3' D4:6 B3:6|D4>:3 B3':1 D4' F#4:6 D4:6
Tb12 D3+D4>:3 A2+A3':1 D3+D4' F3+F4:6^ F3+F4 r2 [F] {f} A2|D3>:3 A2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 F3:6
Tb34 D3>:3 A2':1 D3' F3:6^ F3 r4|-|-
&Tb3 r16 {f} A2|D3>:3 A2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 F3:6
Vn1 A6,F6,D6,A5,F5:4 D5 D6,A5,F5,D5,A4:4 F4 A5,F5,D5,A4,F4:4 D4|=|=
Vn2 D4 r2 D4+D5,E#4+E#5,F4+F5,G4+G5:2 A4+A5 r2 D5+D6,E#5+E#6,F5+F6,G5+G6:2 A5+A6 r2 A4,G4,F4,E#4:2|=|D4 r2 D4+D5,E#4+E#5,F4+F5,G4+G5:2 A4+A5 r2 D5+D6,E#5+E#6,F5+F6,G5+G6:2 A5+A6 r2 F4,E#4,D4:2
Va [G] A5,F5,D5,A4,F4:4 D4 [A] D5,A4,F4,D4,A3:4 F3 A4,F4,D4,A3,F3:4 D3|[G] A5,F5,D5,A4,F4:4 D4 [A] D5,A4,F4,D4,A3:4 F3 A4,F4,D4,A3,F3:4 D3|[G] A5,F5,D5,A4,F4:4 D4 [A] D5,A4,F4,D4,A3:4 F3 A4,F4,D4,A3,F3:4 D3
Vc r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|=|=
@20 65
Pc1 C6~D6:12 C6 r4|r10 C5,D5,E#5:2 F5:1 E#5:1 F5:1 En5:1 D5:1 C5:1|B4~C5:6 B4:1 C5:1 B4:1 C5:1 D5:1 En5:1 F5 r4
Pc2 r10 u(F5) C6:1 D6:1 C6:1 B5:1 A5:1 G5:1|F5~E#5:12 F5 r4|r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Fl1 C6~D6:12 C6 r4|r10 C6,D6,E#6:2 F6:1 E#6:1 F6:1 En6:1 D6:1 C6:1|B5~C6:6 B5:1 C6:1 B5:1 C6:1 D6:1 En6:1 F6 r4
Fl2 r10 u(F5) C6:1 D6:1 C6:1 Cx6:1 D6:1 E#6:1|F6~E#6:12 F6 r4|r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1
Ob1 r4 u(F5) C6~D6:6 C6:1 D6:1 C6:1 B5:1 A5:1 G5:1|F5~E#5:6 F5 r10|r4 u(E4) B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 Fx5:1 G5:1 A5:1
Ob2 C6~D6:6 C6 r10|r4 C5,D5,E#5:2 F5~E#5:6 F5:1 E#5:1 F5:1 Fx5:1 G5:1 A5:1|B5~C6:6 B5 r10
Ob3 C5~D5:12 C5:1 D5:1 C5:1 B4:1 A4:1 G4:1|F4 r14 F4,G4,A4:2|B4~C5:6 B4:1 C5:1 B4:1 A4:1 An4:1 G4:1 F4:1 G4:1 F4:1 Fx4:1 G4:1 A#4:1
EH G5 r14 G5,F5,E#5,D#5:2|C5~B#4:12 C5:1 B#4:1 C5:1 Bn4:1 A#4:1 G4:1|F4 r14 C5,B4,A#4,G4:2
Cl1 r4 u(A4) E5~F5:6 E5:1 F5:1 E5:1 E#5:1 F5:1 G#5:1|A5~G#5:6 A5 r10|r4 u(G4) D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1
Cl2 E5~F5:6 E5 r10|r4 E5,F5,G#5:2 A5~G#5:6 A5:1 G#5:1 A5:1 Gn5:1 F5:1 E5:1|D5~E5:6 D5 r10
Cl3 E4~F4:12 E4:1 F4:1 E4:1 E#4:1 F4:1 G#4:1|A4 r14 A4,Gn4,F4,E4:2|D4~E4:6 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
BCl E5 r14 d(E5)|A4~G#4:12 A4:1 G#4:1 A4:1 Gn4:1 F4:1 E4:1|D4 r14 d(A4)
Fg123 r6 C3':3 C4':1 F3' C4':3 G4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H1357 F#5 r10 A4':3 E5':1 A4'|D5' r10 D4':3 D5':1 A4'|C5 r10 D4':3 D5':1 G4'
H2468 r6 A3':3 A4':1 D4' A4' r4|r6 A3':3 A4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
Tp1 F#4>:3 D4':1 F#4' A4:6 A3:6|D4>:3 A3':1 D4' F#4:6^ F#4 r4|r16 {f} D4'
Tp2 F#4>:3 D4':1 F#4' A4:6 A3:6|D4>:3 A3':1 D4' F#4:6^ F#4 r4|r16 {f} D4'
Tp3 F#4>:3 D4':1 F#4' A4:6 A3:6|D4>:3 A3':1 D4' F#4:6^ F#4 r4|r16 {f} D4'
Tb12 [F] A3>:3 F3':1 A3' C4:6 C3:6|F3>:3 C3':1 F3' A3:6^ A3 r2 {ff} F3|G3>:3 E3':1 G3' B3:6^ B3 r2 F3
Tb34 -|r16 {ff} F2|G2>:3 E2':1 G2' B2:6^ B2 r4
&Tb3 A3>:3 F3':1 A3' C4:6 C3:6|F3>:3 C3':1 F3' A3:6^ A3 r4|-
Vn1 F6,C6,A5,F5,C5:4 A4 C6,A5,F5,C5,A4:4 F4 C6,G5,E#5,C5,G4,E#4:4 C4|F6,C6,A5,F5,C5:4 A4 C6,A5,F5,C5,A4:4 F4 A5,F5,C5,A4,F4:4 C4|E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4
Vn2 C4 r2 F5,E#5,D5:2 C5 r2 F5+F6,E#5+E#6,D5+D6:2 C5+C6 r2 C4,D4,E#4:2|F4 r2 u(F4) C5 r2 u(F4+F5) C5+C6 r2 d(F4)|B3 r2 E5,D5,C5:2 B4 r2 d(F5+F6) B4+B5 r2 d(F4)
Va F5,C5,A4,F4,C4:4 A3 C5,A4,F4,C4,A3:4 F3 C5,G4,E#4,C4,G3,E#3:4 C3|F5,C5,A4,F4,C4:4 A3 C5,A4,F4,C4,A3:4 F3 A4,F4,C4,A3:4 F3|E5,B4,G4,E4,B3:4 G3 D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3
Vc r6 C3':3 C4':1 F3' C4':3 G4':1 C4'|r6 [F] F2':3 C4':1 F3' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
@21 68
Pc1 r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5 r4|r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1
Pc2 B4~C5:6 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5 r4|r10 C5,D5,E5:2 F5~G5:6|F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4
Fl1 r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 C6:1 B5:1 B#5:1 C6:1 D6:1 E6:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6 r4|r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1
Fl2 B5~C6:6 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6 r4|r10 C6,D6,E6:2 F6~G6:6|F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4
Ob1 B5~C6:6 B5 r10|r4 B4,C5,D5:2 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5~G5:6|F5~G5:6 F5 r10
Ob2 r4 u(E4) B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 Fx5:1 G5:1 A5:1|B5:1 C6:1 B5:1 G5:1 E5:1 D5:1 E5 r10|r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1
Ob3 B4 r14 F4,G4,A4:2|B4:1 C5:1 B4:1 G4:1 E4:1 D4:1 E4:1 C4:1 D4:1 E4:1 F4:1 G4:1 F4~G4:6|F4 r14 F4,G4,A4:2
EH F4~G4:6 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1|F4 r14 G4,A#4,B4:2|C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 A#4:1
Cl1 D5~E5:6 D5 r10|r4 D5,E5,F5:2 G5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5~B5:6|A5~B5:6 A5 r10
Cl2 r4 u(G4) D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 E5:1 D5:1 D#5:1 E5:1 F5:1 G5 r10|r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 F5:1
Cl3 D4 r14 d(A4)|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4~B4:6|A4 r14 d(A4)
BCl D4~E4:6 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4 r14 E4,F4,G4:2|A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H1357 C5 r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 A4'|D5' r10 D4':3 D5':1 G4'
H2468 r6 G3':3 G4':1 D4' D4' r4|r6 C4':3 C5':1 A4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
Tp1 E4>:3 C4':1 E4' G4:6^ G4 r2 D4'|E4>:3 C4':1 E4' A4:6 D4:6|G4>:3 D4':1 G4' B4:6^ B4 r4
Tp23 E4>:3 C4':1 E4' G4:6^ G4 r2 D4'|E4>:3 C4':1 E4' A4:6 D4:6|G4>:3 D4':1 G4' B4:6^ B4 r4
Tb12 G3:3 E3:1 G3 B3:6^ B3 r2 F3|G3:3 E3:1 G3 C4:6 F3:6|[T] B3:3 F3:1 B3 D4:6^ D4 r2 {ff} F3
Tb34 r16 F2|G2:3 E2:1 G2 C3:6 F2:6|B2:3 F2:1 B2 D3:6^ D3 r2 {ff} F2
Vn1 E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 C6,G5,E5,C5,G4:4 E4 F6,C6,A5,F5,C5,A4:4 F4|F6,D6,B5,F5,D5:4 B4 B5,F5,D5,B4,F4:4 D4 F5,D5,B4,F4,D4:4 B3
Vn2 B3 r2 E5,D5,C5:2 B4 r2 d(F5+F6) B4+B5 r2 d(F4)|B3 r2 B4,C5,D5:2 E5 r2 d(C5+C6) F4+F5 r2 d(F4)|B3 r2 u(B3+B4) F4+F5 r2 u(B4+B5) F5+F6 r2 d(F4)
Va E5,B4,G4,E4,B3:4 G3 D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3|E5,B4,G4,E4,B3:4 G3 E5,C5,G4,E4,C4:4 G3 F5,C5,A4,F4,C4,A3:4 F3|F5,D5,B4,F4,D4:4 B3 B4,F4,D4,B3:4 F3 F4,D4,B3,F3:4 D3
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
@22 71
Pc1 B4~C5:6 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5 r4|r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5 r4
Pc2 r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4~C5:6 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5 r4|r10 C5,D5,E5:2 F5~G5:6
Fl1 B5~C6:6 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6 r4|r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 C6:1 B5:1 B#5:1 C6:1 D6:1 E6:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6 r4
Fl2 r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5~C6:6 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6 r4|r10 C6,D6,E6:2 F6~G6:6
Ob1 r4 u(E4) B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 Fx5:1 G5:1 A5:1|B5~C6:6 B5 r10|r4 B4,C5,D5:2 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5~G5:6
Ob2 B5~C6:6 B5 r10|r4 u(E4) B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 Fx5:1 G5:1 A5:1|B5:1 C6:1 B5:1 G5:1 E5:1 D5:1 E5 r10
Ob3 B4~C5:6 B4:1 C5:1 B4:1 A4:1 An4:1 G4:1 F4:1 G4:1 F4:1 Fx4:1 G4:1 A#4:1|B4 r14 F4,G4,A4:2|B4:1 C5:1 B4:1 G4:1 E4:1 D4:1 E4:1 C4:1 D4:1 E4:1 F4:1 G4:1 F4~G4:6
EH F4 r14 C5,B4,A#4,G4:2|F4~G4:6 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1|F4 r14 G4,A#4,B4:2
Cl1 r4 u(G4) D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5~E5:6 D5 r10|r4 D5,E5,F5:2 G5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5~B5:6
Cl2 D5~E5:6 D5 r10|r4 u(G4) D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 E5:1 D5:1 D#5:1 E5:1 F5:1 G5 r10
Cl3 D4~E4:6 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4 r14 d(A4)|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4~B4:6
BCl D4 r14 d(A4)|D4~E4:6 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4 r14 E4,F4,G4:2
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 C3':3 E4':1 C4' F3':3 F4':1 C4'
H1357 C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 A4'
H2468 r6 G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 A3':3 C5':1 A4' D4' r4
Tp1 r16 {f} D4'|E4>:3 C4':1 E4' G4:6^ G4 r2 D4'|E4>:3 C4':1 E4' A4:6 D4:6
Tp23 r16 {f} D4'|E4>:3 C4':1 E4' G4:6^ G4 r2 D4'|E4>:3 C4':1 E4' A4:6 D4:6
Tb12 G3>:3 E3':1 G3' B3:6^ B3 r2 F3|G3>:3 E3':1 G3' B3:6^ B3 r2 F3|G3>:3 E3':1 G3' C4:6 F3:6
Tb34 G2>:3 E2':1 G2' B2:6^ B2 r4|r16 F2'|G2>:3 E2':1 G2' C3:6 F2:6
Vn1 E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 C6,G5,E5,C5,G4:4 E4 F6,C6,A5,F5,C5,A4:4 F4
Vn2 B3 r2 E5,D5,C5:2 B4 r2 d(F5+F6) B4+B5 r2 d(F4)|B3 r2 E5,D5,C5:2 B4 r2 d(F5+F6) B4+B5 r2 d(F4)|B3 r2 B4,C5,D5:2 E5 r2 d(C5+C6) F4+F5 r2 d(F4)
Va E5,B4,G4,E4,B3:4 G3 D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3|E5,B4,G4,E4,B3:4 G3 D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3|E5,B4,G4,E4,B3:4 G3 E5,C5,G4,E4,C4:4 G3 F5,C5,A4,F4,C4,A3:4 F3
Vc r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 C3':3 E4':1 C4' F3':3 F4':1 C4'
@23 74
Pc1 r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5,G5,A5:2|[K=D] {ff} B5~C6%:18|B5~C6%:16 A#5,B5,C6:2|B5 r16
Pc2 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5,G5,A5:2|[K=D] {ff} B5:6^ B5 A#5 G#5 F5 E5 D#5|C5 B4 A#4 G#4 F4 r8|B5 r16
Fl1 r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1|[K=D] {ff} F6:6^ F6 E6 D#6 C6 B5 A#5|G#5 F5 E5 D#5 C5 B4 A#4 G#4 F4|B5 r16
Fl2 F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1|[K=D] {ff} D#6:6^ D#6 C6 B5 A#5 G#5 F5|E5 D#5 C5 B4 A#4 G#4 F4 E4 D#4|B5 r16
Ob1 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5,G5,A5:2|[K=D] {ff} B5:18^|B5:18^|B5 r4 B5 r10
Ob2 r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|[K=D] {ff} F5:6^ F5 E5 D#5 C5 B4 A#4|G#5 F5 E5 D#5 C5 B4 A#4 G#4 F4|B5 r4 B5 r10
Ob3 F4~G4:6 F4:1 G4:1 F4:1 Fx4:1 G4:1 A4:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|[K=D] {ff} D#5:6^ D#5 C5 B4 A#4 G#4 F4|E5 D#5 C5 B4 A#4 G#4 F4 E4 D#4|D#5:6^ D#5 r10
EH C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5,D#5,E#5:2|{ff} F5:12^ F5:4 E#5|D#5 C5 B4 A#4 G4 F4 E#4 D#4 C4|C5:6^ C5 r10
Cl1 A5~B5:6 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5,B5,C6:2|[K=F] {ff} D6:6 A5 G5 F#5 E5 D5 C#5|Bn4 A4 G4 F#4 E4 D4 C#4 Bn3 A3|A5:6^ A5 r10
Cl2 r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 F5:1|[K=F] {ff} A5:6^ A5 G5 F#5 E5 D5 C#5|Bn4 A4 G4 F#4 E4 D4 C#4 Bn3 A3|F#5:6^ F#5 r10
Cl3 A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 D5:1|[K=F] {ff} F#5:6^ F#5 E5 D5 C#5 Bn4 A4|G4 F#4 E4 D4 C#4 Bn3 A3 G3 F#3|D5:6^ D5 r10
BCl A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1|[K=F] {ff} D4:6 F#5 E5 D5 C#5 Bn4 A4|G4 F#4 E4 [F] D4 C#4 Bn3 A3 G3 F#3|D3:6^ D3 r10
Fg123 r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|[T] [K=D] {ff} B3+D#4+F4:12^ B3+D#4+F4 r4|-|[F] {ff} B1+B2+F3:18^
&Fg12 -|-|[T] {ff} E4+G#4 D#4+F4 C4+E4 B3+D#4 A#3+C4 G#3+B3 [F] F3+A#3 E3+G#3 B2+F3|-
&Fg3 -|-|r16 [F] [K=D] {ff} B1|-
H1357 D5 r10 D4':3 D5':1 G4'|{ff} G4+B4+G5 r16|r16 {ff} B4+D5|D5+G5:18^
H2468 r6 G3':3 G4':1 D4' D4' r4|{ff} G4+B4 r16|r16 {ff} G3+G4|G4+B4:18^
Tp1 D4>:3 B3':1 D4' G4>:3 D4':1 G4' B4>:3 G4':1 B4'|{ff} D5:18^|D5:18^|D5 r16
Tp23 B3+D4>:3 G3+B3':1 B3+D4' D4+G4>:3 B3+D4':1 D4+G4' G4+B4>:3 D4+G4':1 G4+B4'|{ff} G4+B4:18^|G4+B4:18^|G4+B4 r16
Tb12 B3>:3 F3':1 B3' D4>:3 B3':1 D4' F4>:3 D4':1 F4'|[K=D] {ff} D#4+F4:18^|D#4+F4:18^|D#4+F4 r16
Tb34 B2>:3 F2':1 B2' D3>:3 B2':1 D3' F3>:3 D3':1 F3'|[K=D] {ff} B2+B3:18^|B2+B3:18^|B2+B3 r16
Tu -|{ff} B1:18^|B1:18^|B1 r16
Pk1 -|{f} B2%:18^|B2%:18^|B2%:18^
Dr1 -|{f} C5:6 r12|-|-
Vn1 B5,F5,D5,B4,F4:4 D4 D6,B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|[K=D] {ff} B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 A#6:1 A#6:1 G#6:1 G#6:1 F6:1 F6:1 E6:1 E6:1 D#6:1 D#6:1|C#6:1 C#6:1 B5:1 B5:1 A#5:1 A#5:1 G#5:1 G#5:1 F5:1 F5:1 E5:1 E5:1 D#5:1 D#5:1 C5:1 C5:1 B4:1 B4:1|D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 B5:1 B5:1 A#5:1 A#5:1 G#5:1 G#5:1 F5:1 F5:1 E5:1 E5:1 D#5:1 D#5:1
Vn2 B3 r2 u(B4) F5 r2 F5,G5,A5:2 B5 r2 d(F6)|[K=D] {ff} D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 D#5+B5:1 B5:1 B5:1 A#5:1 A#5:1 G#5:1 G#5:1 F5:1 F5:1 E5:1 E5:1 D#5:1 D#5:1|C#5:1 C#5:1 B4:1 B4:1 A#4:1 A#4:1 G#4:1 G#4:1 F4:1 F4:1 E4:1 E4:1 D#4:1 D#4:1 C4:1 C4:1 B3:1 B3:1|B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 F5:1 F5:1 E5:1 E5:1 D#5:1 D#5:1 C5:1 C5:1 B4:1 B4:1 A#4:1 A#4:1
Va B4,F4,D4,B3,F3:4 D3 D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3|[K=D] {ff} F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 E5:1 E5:1 D#5:1 D#5:1 C5:1 C5:1 B4:1 B4:1 A#4:1 A#4:1|G#4:1 G#4:1 F4:1 F4:1 E4:1 E4:1 D#4:1 D#4:1 C4:1 C4:1 B3:1 B3:1 A#3:1 A#3:1 G#3:1 G#3:1 F3:1 F3:1|F4+D#5:1 F4+D#5:1 F4+D#5:1 F4+D#5:1 F4+D#5:1 F4+D#5:1 D#5:1 D#5:1 C5:1 C5:1 B4:1 B4:1 A#4:1 A#4:1 G#4:1 G#4:1 F4:1 F4:1
Vc r6 B2':3 B3':1 F3' [T] F3':3 F4':1 B3'|[K=D] {ff} B4:1 B4:1 B4:1 B4:1 B4:1 B4:1 D#5:1 D#5:1 C5:1 C5:1 B4:1 B4:1 A#4:1 A#4:1 G#4:1 G#4:1 F4:1 F4:1|E4:1 E4:1 D#4:1 D#4:1 C4:1 C4:1 B3:1 B3:1 A#3:1 A#3:1 G#3:1 G#3:1 F3:1 F3:1 E3:1 E3:1 D#3:1 D#3:1|[F] B2 B2 B2 B2 B2 B2 B2 B2 B2
Cb -|[K=D] {ff} B2 B2 B2 B2 B2 B2 B2 B2 B2|B2 B2 B2 B2 B2 B2 B2 B2 B2|B2 B2 B2 B2 B2 B2 B2 B2 B2
@24 78
Pc1 -|{ff} G6:6^ G6 F6 E6 D6 Cn6 B5|A5 G5 F5 E5 D5 Cn5 B4 A4 G4|-
Pc2 -|{ff} D6:6^ D6 Cn6 B5 A5 G5 F5|E5 D5 Cn5 B4 A4 G4 F4 E4 D4|-
Fl12 -|{ff} G6+B6:6^ G6+B6 F6+A6 E6+G6 D6+F6 Cn6+E6 B5+D6|A5+Cn6 G5+B5 F5+A5 E5+G5 D5+F5 Cn5+E5 B4+D5 A4+Cn5 G4+B4|G5:6^ G5 r10
Ob12 -|{ff} B5+D6:6^ B5+D6 A5+Cn6 G5+B5 F5+A5 E5+G5 D5+F5|Cn5+E5 B4+D5 A4+Cn5 G4+B4 F4+A4 E4+G4 D4+F4 Cn4+E4 B3+D4|B4+D5:6^ B4+D5 r10
Ob3 -|{ff} D5:6^ D5 Cn5 B4 A4 G4 F4|E4 D4 r14|G5:6^ G5 r10
EH -|{ff} D5:12^ D5:4 C5|B4 A4 Gn4 F4 E4 D4 C4 E4 D4|D5:6^ D5 r10
Cl12 -|{ff} F5+B5:6^ F5+B5 Eb5+A5 D5+G5 C5+F5 B4+Eb5 A4+D5|G4+C5 F4+B4 Eb4+A4 D4+G4 C4+F4 B3+Eb4 A3+D4 G3+C4 F3+B3|D5+F5:6^ D5+F5 r10
Cl3 -|{ff} D5:6^ D5 C5 B4 A4 G4 F4|Eb4 D4 C4 B3 A3 G3 F3 G3 F3|B4:6^ B4 r10
BCl -|[G] {ff} D5:6^ D5 C5 B4 A4 G4 F4|[F] Eb4 D4 C4 B3 A3 G3 F3 Eb3 D3|B2:6^ B2 r10
Fg12 B2+F3:18|-|[T] {ff} Cn4+E4 B3+D4 A3+Cn4 G3+B3 F3+A3 E3+G3 [F] D3+F3 Cn3+E3 B2+D3|D3:18^
Fg3 B1:18|-|r16 {ff} G2|G2:18^
H1357 D5+G5:18|-|r16 {ff} Eb4+Bb4|G4+Eb5:18^
H2468 G4+B4:18|-|r16 {ff} Eb3+G4|Eb4+Bb4:18^
Tp123 -|{ff} G4+Bb4+Eb5:18^|G4+Bb4+Eb5:18^|G4+Bb4+Eb5 r16
Tb12 -|{ff} B3+D4:18^|B3+D4:18^|B3+D4 r16
Tb3 -|{ff} G3:18^|G3:18^|G3 r16
&Tb4 r18 [F] [K=D]|{ff} G2:18^|G2:18^|G2:18^
Tu -|{ff} G1:18^|G1:18^|G1:18^
Dr1 -|{ff} C5:6 r12|-|-
Pk1 B2%:18|B2 r16|-|-
Pk2 -|{ff} G2%:18^|G2%:18^|G2 r2 G2,G2,G2:2 G2 r2 G2,G2,G2:2 G2 r2 G2,G2,G2:2
Dr2 -|{ff} C5%:18^|C5%:18^|C5%:18^
Vn1 C5:1 C5:1 B4:1 B4:1 A#4:1 A#4:1 G#4:1 G#4:1 F4:1 F4:1 E4:1 E4:1 D#4 r4|{ff} G6:1 G6:1 G6:1 G6:1 G6:1 G6:1 G6:1 G6:1 F6:1 F6:1 E6:1 E6:1 D6:1 D6:1 Cn6:1 Cn6:1 B5:1 B5:1|A5:1 A5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 Cn5:1 Cn5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1|B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 Cn5:1 Cn5:1 B4:1 B4:1
Vn2 G#4:1 G#4:1 F4:1 F4:1 E4:1 E4:1 D#4:1 D#4:1 C#4:1 C#4:1 B3:1 B3:1 D#4:1 D#4:1 C4:1 C4:1 B3:1 B3:1|{ff} B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 B4+G5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 Cn5:1 Cn5:1 B4:1 B4:1|A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1|G4+D5:1 G4+D5:1 G4+D5:1 G4+D5:1 G4+D5:1 G4+D5:1 D5:1 D5:1 Cn5:1 Cn5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1
Va E4:1 E4:1 D#4:1 D#4:1 C4:1 C4:1 B3:1 B3:1 A#3:1 A#3:1 G#3:1 G#3:1 A#3:1 A#3:1 G#3:1 G#3:1 F3:1 F3:1|{ff} Dn4+B4:1 Dn4+B4:1 Dn4+B4:1 Dn4+B4:1 Dn4+B4:1 Dn4+B4:1 D5:1 D5:1 Cn5:1 Cn5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1|E4:1 E4:1 D4:1 D4:1 Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1 E3:1 E3:1 D3:1 D3:1|B3+G4:1 B3+G4:1 B3+G4:1 B3+G4:1 B3+G4:1 B3+G4:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1
Vc B2 r10 {ff} F3:1 F3:1 E3:1 E3:1 D#3:1 D#3:1|[T] {ff} G3:1 G3:1 B3:1 B3:1 D4:1 D4:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1|[F] Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1 E3:1 E3:1 D3:1 D3:1 Cn3:1 Cn3:1 B2:1 B2:1|G2 G2 G2 G2 G2 G2 G2 G2 G2
Cb B2 r16|{ff} G2 G2 G2 G2 G2 G2 G2 G2 G2|G2 G2 G2 G2 G2 G2 G2 G2 G2|G2 G2 G2 G2 G2 G2 G2 G2 G2
@25 82
Pc1 -|-|-|{f} Cn6 B5 Bb5 A5 G#5 Gn5 F5 Fn5 E5|Eb5 D5 C5 Cn5 B4 Bb4 A4 G#4 Gn4
Fl1 -|{p} Cn6~B5:18|{cr} Cn6~B5:18|{f} Gn6 F6 Fn6 E6 D#6 Dn6 C6 Cn6 B5|Bb5 A5 G#5 Gn5 F5 Fn5 E5 Eb5 D5
Fl2 -|{p} G#5~E5:18|{cr} G#5~E5:18|{f} E6 D#6 Dn6 C6 Cn6 B5 A#5 An5 G#5|Gn5 F5 Fn5 E5 D#5 Dn5 C5 Cn5 B4
Ob1 -|{p} Cn6~B5:18|{cr} Cn6~B5:18|{f} Cn6 B5 Bb5 A5 G#5 Gn5 F5 Fn5 E5|Eb5 D5 C5 Cn5 B4 Bb4 A4 G#4 Gn4
Ob2 -|{p} E5~G#5:18|{cr} E5~G#5:18|{f} Gn5 F5 Fn5 E5 D#5 Dn5 C5 Cn5 B4|Bb4 A4 G#4 Gn4 F4 Fn4 E4 D#4 Dn4
Ob3 -|-|-|{f} E5 D#5 Dn5 C5 Cn5 B4 A#4 An4 G#4|Gn4 F4 Fn4 E4 D#4 Dn4 C4 Cn4 B3
EH -|{p} B4~D#5:18|{cr} B4~D#5:18|{f} Gn5 F5 Fn5 E5 Eb5 D5 C5 Cn5 B4|Bb4 A4 G4 Gn4 F4 Fn4 E4 Eb4 D4
Cl1 -|-|-|{f} Eb6 D6 Db6 C6 Bn5 Bb5 A5 Ab5 G5|F#5 Fn5 E5 Eb5 D5 Db5 C5 Bn4 Bb4
Cl23 -|{p} Bn4+Eb5~G4+D5:18|{cr} Bn4+Eb5~G4+D5:18|{f} G5+B5 F#5+A5 Fn5+Ab5 E5+G5 Eb5+F#5 D5+Fn5 C#5+En5 Cn5+Eb5 Bn4+D5|Bb4+C#5 A4+Cn5 Ab4+Bn4 G4+Bb4 F#4+A4 Fn4+Ab4 E4+G4 Eb4+F#4 D4+Fn4
BCl -|-|-|[G] {f} G4 F#4 Fn4 E4 Eb4 D4 C#4 Cn4 Bn3|[F] Bb3 A3 Ab3 G3 F#3 Fn3 E3 Eb3 D3
Fg12 D3:12^ D3 r4|-|-|[T] {f} G4 F4 Fn4 E4 D#4 Dn4 C4 Cn4 B3|Bb3 A3 Ab3 [F] G3 F3 Fn3 E3 Eb3 D3
Fg3 G2:12^ G2 r4|-|-|[T] {f} E4 D#4 Dn4 C4 Cn4 B3 Bb3 A3 Ab3|[F] G3 F3 Fn3 E3 Eb3 D3 C3 Cn3 B2
H1357 G4+Eb5:12^ G4+Eb5 r4|r16 {p} C4+C5:1 C4+C5:1|{cr} C4+C5:18^|{f} C4+C5 r16|-
H2468 Eb4+Bb4:12^ Eb4+Bb4 r4|[F] {p} C2+C3:18^|{cr} C2+C3:18^|{f} C2+C3 r16|-
Tp12 -|-|-|{f} Ab4:18^|Ab4:6^ Ab4 r10
Tb12 -|-|-|{f} Cn4:18^|Cn4:12^ Cn4:4 r2
Tb34 -|-|-|{f} Cn3:18^|Cn3:12^ Cn3:4 r2
&Tb4 G2:12^ G2 r4|-|-|-|-
Tu G1:12^ G1 r4|-|-|{f} Cn2:18^|Cn2:12^ Cn2:4 r2
Dr1 -|-|-|{f} C5 r16|-
Pk1 -|{p} E3%:18^|{cr} E3%:18^|{f} E3 r16|-
Pk2 G2 r2 G2,G2,G2:2 G2 r2 G2,G2,G2:2 G2 r4|-|-|-|-
Dr2 C5%:18|-|-|{f} C5%:18^|C5%:18
Vn1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1|-|{p} Cn6'~B5:6 {cr} Cn6'~B5:12|{f} Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 Ab5:1 Ab5:1 G5:1 G5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1|Eb5:1 Eb5:1 D5:1 D5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 Bb4:1 Bb4:1 A4:1 A4:1 Ab4:1 Ab4:1 G4:1 G4:1
Vn2 E4:1 E4:1 D4:1 D4:1 Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 r6|-|{p} E5'~G#5:6 {cr} E5'~G#5:12|{f} Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 Eb5:1 Eb5:1 D5:1 D5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1|Bb4:1 Bb4:1 A4:1 A4:1 Ab4:1 Ab4:1 G4:1 G4:1 F4:1 F4:1 Fn4:1 Fn4:1 E4:1 E4:1 Eb4:1 Eb4:1 D4:1 D4:1
Va Cn4:1 Cn4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1 E3:1 E3:1 F3:1 F3:1 E3:1 E3:1 D3:1 D3:1|-|{p} G#4'~E4:6 {cr} G#4'~E4:12|{f} E5:1 E5:1 Eb5:1 Eb5:1 D5:1 D5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 Bb4:1 Bb4:1 A4:1 A4:1 G#4:1 G#4:1|Gn4:1 Gn4:1 F4:1 F4:1 Fn4:1 Fn4:1 E4:1 E4:1 D#4:1 D#4:1 Dn4:1 Dn4:1 C4:1 C4:1 Cn4:1 Cn4:1 B3:1 B3:1
Vc1 G2 r10 {ff} D3:1 D3:1 Cn3:1 Cn3:1 B2:1 B2:1|{p} E2 r16|-|[T] {f} Gn4:1 Gn4:1 F4:1 F4:1 Fn4:1 Fn4:1 E4:1 E4:1 D#4:1 D#4:1 Dn4:1 Dn4:1 C4:1 C4:1 Cn4:1 Cn4:1 B3:1 B3:1|Bb3:1 Bb3:1 A3:1 A3:1 Ab3:1 Ab3:1 [F] G3:1 G3:1 F3:1 F3:1 Fn3:1 Fn3:1 E3:1 E3:1 Eb3:1 Eb3:1 D3:1 D3:1
Vc2 G2 r10 {ff} D3:1 D3:1 Cn3:1 Cn3:1 B2:1 B2:1|{p} E2 r16|-|[T] {f} E4:1 E4:1 D#4:1 D#4:1 Dn4:1 Dn4:1 C4:1 C4:1 Cn4:1 Cn4:1 B3:1 B3:1 Bb3:1 Bb3:1 A3:1 A3:1 Ab3:1 Ab3:1|[F] G3:1 G3:1 F3:1 F3:1 Fn3:1 Fn3:1 E3:1 E3:1 D#3:1 D#3:1 Dn3:1 Dn3:1 C3:1 C3:1 Cn3:1 Cn3:1 B2:1 B2:1
Cb G2 r16|{p} E2' r16|r16 {f} G#3,F3,E3,D3:2|Cn3 r16|r16 Cn3,D3,E3:2
@26 87
Pc1 F4 r16|-|-|-
Fl1 C5 r16|-|{p} D6~C6:6 {cr} D6~C6:12|D6~C6:18
Fl2 A#4 r16|-|{p} A#5~F5:6 {cr} A#5~F5:12|A#5~F5:18
Ob1 F4 r16|-|{p} D6~C6:6 {cr} D6~C6:12|D6~C6:18
Ob2 C4 r16|-|{p} F5~A#5:6 {cr} F5~A#5:12|F5~A#5:18
Ob3 F4 r16|-|{p} A#4~C5:6 {cr} A#4~C5:12|A#4~C5:18
EH C4 r16|-|{p} C5~E#5:6 {cr} C5~E#5:12|C5~E#5:18
Cl1 A4 r16|-|-|-
Cl2 E4 r16|-|{p} F5~E5:6 {cr} F5~E5:12|F5~E5:18
Cl3 C#4 r16|-|{p} C#5~A4:6 {cr} C#5~A4:12|C#5~A4:18
BCl C#3 r16|-|-|-
Fg12 C3 r16|-|-|-
Fg3 A#2 r16|-|-|-
H1357 -|-|r16 {p} D4+D5:1 D4+D5:1|{cr} D4+D5:18^
H2468 -|-|{p} D2+D3:6^ {cr} D2+D3:12^|D2+D3:18^
Tb12 -|r16 {p} F3,F3,F3:2|F3 r16|-
Tb34 -|r16 {p} F2,F2,F2:2|F2 r16|-
Pk2 {p} F#2 r2 F#2,F#2,F#2:2 F#2 r2 F#2,F#2,F#2:2 F#2 r2 F#2,F#2,F#2:2|F#2 r2 F#2,F#2,F#2:2 F#2 r2 F#2,F#2,F#2:2 F#2 r4|{p} F#2%:18^|{cr} F#2%:18^
Vn1 {p} F4:1 F4:1 F4:1 C4:1 A#3:1 A#3:1 A#4:1 A#4:1 A#4:1 F4:1 C4:1 C4:1 C5:1 C5:1 C5:1 A#4:1 F4:1 F4:1|F5:1 F5:1 F5:1 C5:1 A#4:1 A#4:1 A#5:1 A#5:1 A#5:1 F5:1 C5:1 C5:1 C6:1 C6:1 C6:1 A#5:1 F5:1 F5:1|-|{p} D6'~C6:6 {cr} D6'~C6:12
Vn2 {p} C4:1 C4:1 C4:1 A#3:1 F4:1 F4:1 F4:1 F4:1 F4:1 C4:1 A#3:1 A#3:1 A#4:1 A#4:1 A#4:1 F4:1 C4:1 C4:1|C5:1 C5:1 C5:1 A#4:1 F4:1 F4:1 C5:1 C5:1 C5:1 A#4:1 F4:1 F4:1 F5:1 F5:1 F5:1 C5:1 A#4:1 A#4:1|-|{p} F5'~A#5:6 {cr} F5'~A#5:12
Va {p} A#3:1 A#3:1 A#3:1 F3:1 C3:1 C3:1 C4:1 C4:1 C4:1 A#3:1 F3:1 F3:1 F4:1 F4:1 F4:1 C4:1 A#3:1 A#3:1|A#4:1 A#4:1 A#4:1 F4:1 C4:1 C4:1 F4:1 F4:1 F4:1 C4:1 A#3:1 A#3:1 A#4:1 A#4:1 A#4:1 F4:1 C4:1 C4:1|-|{p} A#4'~F4:6 {cr} A#4'~F4:12
Vc1 {p} F2':3 F3':1 C3' C3':3 C4':1 F3' F3':3 F4':1 C4'|F2':3 F3':1 C3' C3':3 E4':1 F3' F3':3 F4':1 C4'|F2 r16|-
Vc2 {p} F2':3 F3':1 C3' C3':3 C4':1 F3' F3':3 F4':1 C4'|F2':3 F3':1 C3' C3':3 C4':1 F3' F3':3 F4':1 C4'|F2 r16|-
Cb {p} F3 r16|-|-|r16 {f} A#3,G#3,F3,E3:2
@27 91
Pc1 {f} D6 C6 Cn6 B5 Bb5 A5 G#5 Gn5 F5|Fn5 E5 D#5 Dn5 C5 Cn5 B4 Bb4 A4|G#4 r16|-
Fl1 {f} An6 G#6 Gn6 F6 Fn6 E6 D#6 Dn6 C6|Cn6 B5 A#5 An5 G#5 Gn5 F5 Fn5 E5|D#5 r16|-
Fl2 {f} F6 Fn6 E6 D#6 Dn6 C6 Cn6 B5 A#5|An5 G#5 Gn5 F5 E#5 En5 D#5 Dn5 C5|B#4 r16|-
Ob1 {f} D6 C6 Cn6 B5 Bb5 A5 G#5 Gn5 F5|Fn5 E5 D#5 Dn5 C5 Cn5 B4 Bb4 A4|G#4 r16|-
Ob23 {f} F5+An5 E#5+G#5 En5+Gn5 D#5+F5 Dn5+Fn5 C5+E5 B#4+D#5 Bn4+Dn5 A#4+C5|An4+Cn5 G#4+B4 Gn4+Bb4 F4+A4 E#4+G#4 En4+Gn4 D#4+F4 Dn4+Fn4 C4+E4|B#3+D#4 r16|-
EH {f} An5 G5 Gn5 F5 Fn5 E5 D#5 Dn5 C5|Cn5 B4 Bb4 A4 G4 Gn4 F4 Fn4 E4|D#4 r16|-
Cl1 {f} F6 E6 Eb6 D6 Db6 C6 Bn5 Bb5 A5|Ab5 G5 F#5 Fn5 E5 Eb5 D5 C#5 Cn5|Bn4 r16|-
Cl23 {f} A5+Cn6 G#5+Bn5 Gn5+Bb5 F#5+A5 Fn5+Ab5 E5+G5 D#5+F#5 Dn5+Fn5 C#5+E5|Cn5+Eb5 Bn4+D5 Bb4+Db5 A4+C5 G#4+Bn4 Gn4+Bb4 F#4+A4 Fn4+Ab4 E4+G4|D#4+F#4 r16|-
BCl [G] {f} A4 G#4 Gn4 F#4 Fn4 E4 Eb4 D4 C#4|[F] Cn4 Bn3 Bb3 A3 G#3 Gn3 F#3 Fn3 E3|D#3 r16|-
Fg12 [T] {f} An4 G#4 Gn4 F4 Fn4 E4 D#4 Dn4 C4|Cn4 B3 Bb3 [F] A3 G#3 Gn3 F3 Fn3 E3|D#3 r16|-
Fg3 [T] {f} F4 Fn4 E4 D#4 Dn4 C4 Cn4 B3 Bb3|[F] A3 G#3 Gn3 F3 Fn3 E3 D#3 Dn3 C3|B#2 r16|-
H12 {f} D4+D5 r16|-|-|-
&H2 [G] r18|-|{p} E4:12^ E4:4 E4:1 E4:1|=
H34 {f} D4+D5 r16|-|-|-
&H4 -|-|{p} E4:12^ E4:4 E4:1 E4:1|=
H56 [F] {f} D2+D3 r16|-|r18 [G]|-
&H6 -|-|{p} E3:12^ E3:4 E3:1 E3:1|=
H78 [F] {f} D2+D3 r16|-|r18 [G]|-
&H8 -|-|{p} E3:12^ E3:4 E3:1 E3:1|=
Tp23 {f} Bb4:18^|Bb4:6^ Bb4 r10|-|-
Tb12 {f} D4:18^|D4:12^ D4:4 r2|-|-
Tb34 {f} D3:18^|D3:12^ D3:4 r2|-|-
Tu {f} D2:18^|D2:12^ D2:4 r2|-|-
Dr1 {f} C5 r16|-|-|-
Pk2 {f} F#2 r16|-|r4 {p} C3,C3,C3:2 C3 r2 C3,C3,C3:2 C3 r2 C3,C3,C3:2|C3 r2 C3,C3,C3:2 C3 r2 C3,C3,C3:2 C3 r2 C3,C3,C3:2
Dr2 {f} C5%:18^|C5%:18|-|-
Vn1 {f} D6:1 D6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1|Fn5:1 Fn5:1 E5:1 E5:1 Eb5:1 Eb5:1 D5:1 D5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 Bb4:1 Bb4:1 A4:1 A4:1|{p} G#4:1 G#4:1 G#4:1 D#4:1 B#3:1 B#3:1 B#4:1 B#4:1 B#4:1 G#4:1 D#4:1 D#4:1 D#5:1 D#5:1 D#5:1 B#4:1 G#4:1 G#4:1|G#5:1 G#5:1 G#5:1 D#5:1 B#4:1 B#4:1 B#5:1 B#5:1 B#5:1 G#5:1 D#5:1 D#5:1 D#6:1 D#6:1 D#6:1 B#5:1 G#5:1 G#5:1
Vn2 {f} An5:1 An5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C5:1 C5:1|Cn5:1 Cn5:1 B4:1 B4:1 Bb4:1 Bb4:1 A4:1 A4:1 G#4:1 G#4:1 Gn4:1 Gn4:1 F4:1 F4:1 Fn4:1 Fn4:1 E4:1 E4:1|{p} D#4:1 D#4:1 D#4:1 B#3:1 G#3:1 G#3:1 G#4:1 G#4:1 G#4:1 D#4:1 B#3:1 B#3:1 B#4:1 B#4:1 B#4:1 G#4:1 D#4:1 D#4:1|D#5:1 D#5:1 D#5:1 B#4:1 G#4:1 G#4:1 D#5:1 D#5:1 D#5:1 B#4:1 G#4:1 G#4:1 G#5:1 G#5:1 G#5:1 D#5:1 B#4:1 B#4:1
Va {f} F5:1 F5:1 E#5:1 E#5:1 En5:1 En5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 A#4:1 A#4:1|An4:1 An4:1 G#4:1 G#4:1 Gn4:1 Gn4:1 F4:1 F4:1 E#4:1 E#4:1 En4:1 En4:1 D#4:1 D#4:1 Dn4:1 Dn4:1 C4:1 C4:1|{p} B#3:1 B#3:1 B#3:1 G#3:1 D#3:1 D#3:1 D#4:1 D#4:1 D#4:1 B#3:1 G#3:1 G#3:1 G#4:1 G#4:1 G#4:1 D#4:1 B#3:1 B#3:1|B#4:1 B#4:1 B#4:1 G#4:1 D#4:1 D#4:1 G#4:1 G#4:1 G#4:1 D#4:1 B#3:1 B#3:1 B#4:1 B#4:1 B#4:1 G#4:1 D#4:1 D#4:1
Vc [T] {f} F4+An4:1 F4+An4:1 E#4+G#4:1 E#4+G#4:1 En4+Gn4:1 En4+Gn4:1 D#4+F4:1 D#4+F4:1 Dn4+Fn4:1 Dn4+Fn4:1 C4+E4:1 C4+E4:1 Cn4+Eb4:1 Cn4+Eb4:1 B3+D4:1 B3+D4:1 A#3+C4:1 A#3+C4:1|[F] An3+Cn4:1 An3+Cn4:1 G#3+B3:1 G#3+B3:1 Gn3+Bb3:1 Gn3+Bb3:1 F3+A3:1 F3+A3:1 E#3+G#3:1 E#3+G#3:1 En3+Gn3:1 En3+Gn3:1 D#3+F3:1 D#3+F3:1 Dn3+Fn3:1 Dn3+Fn3:1 C3+E3:1 C3+E3:1|{p} G#2':3 G#3':1 D#3' D#3':3 D#4':1 G#3' G#3':3 G#4':1 D#4'|=
Cb D3 r16|r16 D3,E3,F3:2|{p} G#3 r16|-
@28 95
Pc1 -|-|{f} Fn6 E6 Eb6 D6 C6 Cn6 B5 Bb5 A5|Bb5 r16
Pc2 -|{f} E6 D#6 Dn6 C6 Cn6 B5 Bb5 A5 G#5|A5 r16|{f} F#6 Fn6 E6 D#6 Dn6 C6 Cn6 B5 A#5
Fl1 {p} E6~D#6:6 {cr} E6~D#6:12|Bn5 r16|{f} Fn6 E6 Eb6 D6 C6 Cn6 B5 Bb5 A5|Bb5 r16
Fl2 {p} B#5~G#5:6 {cr} B#5~G#5:12|{f} E6 D#6 Dn6 C6 Cn6 B5 Bb5 A5 G#5|A5 r16|{f} F#6 Fn6 E6 D#6 Dn6 C6 Cn6 B5 A#5
Ob1 {p} E5~D#5:6 {cr} E5~D#5:12|{f} E5:12^ E5 r4|{f} Cn6 B5 Bb5 A5 G#5 Gn5 F5 Fn5 E5|F#5:12^ F#5:4 r2
Ob23 -|{f} Bn4+Bn5 A#4+A#5 An4+An5 G#4+G#5 Gn4+Gn5 F4+F5 Fn4+Fn5 E4+E5 Eb4+Eb5|Fn5:12^ Fn5:4 r2|{f} C#5+C#6 Cn5+Cn6 B4+B5 A#4+A#5 An4+An5 G#4+G#5 Gn4+Gn5 F4+F5 Fn4+Fn5
&Ob3 {p} G#4~B#4:6 {cr} G#4~B#4:12|-|Cn4 r16|-
EH -|-|{f} Gn5 F5 Fn5 E5 Eb5 D5 C5 Cn5 B4|C#5 r16
Cl1 {p} D#5~Bn4:6 {cr} D#5~Bn4:12|Gn5:12^ Gn5 r4|{f} C6 Bn5 Bb5 A5 G#5 Gn5 F#5 Fn5 E5|A5:12^ A5:4 r2
Cl23 -|{f} Bn4+Bn5 Bb4+Bb5 A4+A5 G#4+G#5 Gn4+Gn5 F#4+F#5 Fn4+Fn5 E4+E5 Eb4+Eb5|Ab5:12^ Ab5:4 r2|{f} C#5+C#6 Cn5+Cn6 Bn4+Bn5 Bb4+Bb5 A4+A5 Ab4+Ab5 G4+G5 F#4+F#5 Fn4+Fn5
&Cl3 -|-|C4 r16|-
BCl [G] -|{f} D5 Db5 C5 Bn4 Bb4 A4 G#4 Gn4 F#4|Eb5 D5 C#5 Cn5 Bn4 Bb4 A4 G#4 Gn4|{pf} En5 Eb5 D5 C#5 Cn5 Bn4 Bb4 A4 Ab4
Fg1 [T] -|-|{f} A4 G#4 Gn4 F4 Fn4 E4 D#4 Dn4 C4|F#4 r16
Fg2 [T] -|{f} G#4 Gn4 F4 Fn4 E4 D#4 Dn4 C4 Cn4|{f} A4 G#4 Gn4 F4 Fn4 E4 D#4 Dn4 C4|{pf} A#4 An4 G#4 Gn4 F4 Fn4 E4 D#4 Dn4
H1 E5:12^ {cr} E5:4 E5:1 E5:1|{ff} E5 r16|{f} Db5:12^ Db5:4 F5'|Dn5:4 r14
&H2 E4:12^ E4:4 r2|{ff} C5:12^ C5:4 E5|C#5:4 r14|{f} D5:12^ D5:4 F#5'
H3 E5:12^ {cr} E5:4 E5:1 E5:1|{ff} E5 r16|{f} Db5:12^ Db5:4 F5'|Dn5:4 r14
&H4 E4:12^ E4:4 r2|{ff} C5:12^ C5:4 E5|C#5:4 r14|{f} D5:12^ D5:4 F#5'
H5 [G] E4:12^ {cr} E4:4 E4:1 E4:1|{ff} E4 r16|{f} Db4:12^ Db4:4 F4'|Dn4:4 r14
&H6 [G] E3:12^ E3:4 r2|{ff} C4:12^ C4:4 E4|C#4:4 r14|{f} D4:12^ D4:4 F#4'
H7 [G] E4:12^ {cr} E4:4 E4:1 E4:1|{ff} E4 r16|{f} Db4:12^ Db4:4 F4'|Dn4:4 r14
&H8 [G] E3:12^ E3:4 r2|{ff} C4:12^ C4:4 E4|C#4:4 r14|{f} D4:12^ D4:4 F#4'
Tp1 -|-|{f} C#5:12^ C#5:4 A4'|D5' r16
Tp23 -|{f} C4+C5:12^ C4+C5:4 Ab3+Ab4|Db4+Db5 r16|{f} Dn4+Dn5:12^ Dn4+Dn5:4 Bb3+Bb4'
Tb12 -|-|{f} Cn4+Fn4:12^ Cn4+Fn4:4 C#4+E#4'|A#3+F#4' r16
Tb34 -|{f} E2+E3:12^ E2+E3:4 G#2+G#3|E#2+E#3 r16|{f} F#2+F#3:12^ F#2+F#3:4 Bb2+Bb3'
Tu -|{f} E2:12^ E2:4 r2|{f} E#2:12^ E#2:4 r2|{f} F2:12^ F2:4 r2
Dr1 -|{f} C5 r16|C5 r16|C5 r16
Pk1 C3%:18|-|-|-
Pk2 -|{f} E3%:12^ E3 r4|{f} C3%:12^ C3 r4|{f} F#2%:12^ F#2 r4
Dr2 -|{f} C5%:18|{f} C5%:18|{f} C5%:18
Vn1 E6'~D#6:6 {cr} E6'~D#6:12|{f} E6:1 E6:1 D#6:1 D#6:1 Dn6:1 Dn6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1|{f} Fn6:1 Fn6:1 E6:1 E6:1 D#6:1 D#6:1 Dn6:1 Dn6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1|{pf} F#6:1 F#6:1 Fn6:1 Fn6:1 E6:1 E6:1 D#6:1 D#6:1 Dn6:1 Dn6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1
Vn2 G#5'~B#5:6 {cr} G#5'~B#5:12|{f} Bn5:1 Bn5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 Eb5:1 Eb5:1|{f} Cn6:1 Cn6:1 B5:1 B5:1 A#5:1 A#5:1 An5:1 An5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1|{pf} C#6:1 C#6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1
Va B#4'~G#4:6 {cr} B#4'~G#4:12|[G] {f} G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C5:1 C5:1 Cn5:1 Cn5:1|{f} A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C5:1 C5:1|{pf} A#5:1 A#5:1 An5:1 An5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1
Vc G#2 r16|[T] {f} G#4+B4:1 G#4+B4:1 Gn4+Bb4:1 Gn4+Bb4:1 F4+A4:1 F4+A4:1 Fn4+Ab4:1 Fn4+Ab4:1 E4+G4:1 E4+G4:1 D#4+F#4:1 D#4+F#4:1 Dn4+Fn4:1 Dn4+Fn4:1 C4+E4:1 C4+E4:1 Cn4+Eb4:1 Cn4+Eb4:1|{f} A4+Cn5:1 A4+Cn5:1 G#4+B4:1 G#4+B4:1 Gn4+Bb4:1 Gn4+Bb4:1 F4+A4:1 F4+A4:1 Fn4+Ab4:1 Fn4+Ab4:1 E4+G4:1 E4+G4:1 D#4+F#4:1 D#4+F#4:1 Dn4+Fn4:1 Dn4+Fn4:1 C#4+E4:1 C#4+E4:1|{pf} A#4+C5:1 A#4+C5:1 An4+Cn5:1 An4+Cn5:1 G#4+B4:1 G#4+B4:1 Gn4+Bb4:1 Gn4+Bb4:1 F4+A4:1 F4+A4:1 Fn4+Ab4:1 Fn4+Ab4:1 E4+G4:1 E4+G4:1 D#4+F#4:1 D#4+F#4:1 Dn4+Fn4:1 Dn4+Fn4:1
Cb r16 {f} B#3,A#3,G#3,F3:2|E3 r14 {f} G#3,F3:2|E#3' r14 {f} A3,Gn3:2|F3' r14 {f} Bb3,Ab3:2
@29 99
Pc1 {f} G6 F6 Fn6 E6 Eb6 D6 C6 Cn6 B5|Bb5 r16|-|{pf} D6~C6:18
Pc2 B5 r16|{f} Bb5 A5 G#5 Gn5 F5 Fn5 E5 Eb5 D5|C5 r16|{pf} E#5~G#5:18
Fl1 {f} G6 F6 Fn6 E6 Eb6 D6 C6 Cn6 B5|Bb5 r16|{p} D6~C6:6 {cr} D6~C6:12|{pf} D6~C6:18
Fl2 B5 r16|{f} Bb5 A5 G#5 Gn5 F5 Fn5 E5 Eb5 D5|C5 r16|-
Ob1 {f} D6 C#6 Cn6 B5 Bb5 A5 G#5 Gn5 F5|Fn5 r16|{p} E#5~G#5:6 {cr} E#5~G#5:12|{pf} E#5~G#5:18
Ob23 G5:12^ G5:4 r2|{f} Bb4+Bb5 A4+A5 G#4+G#5 Gn4+Gn5 F4+F5 Fn4+Fn5 E4+E5 Eb4+Eb5 D4+D5|C4+C5 r16|{pf} B4+G#5~G#4+E#5:18
&Ob3 D4 r16|-|-|-
EH {f} A5 G5 Gn5 F5 Fn5 E5 Eb5 D5 C#5|Cn5 B4 Bb4 A4 G4 Gn4 F4 Fn4 E4|D#4 r16|-
Cl1 {f} D6 C#6 Cn6 Bn5 Bb5 A5 G#5 Gn5 F#5|Fn5 r16|{p} F5~E5:6 {cr} F5~E5:12|{pf} F5~E5:18
Cl2 Bb5:12^ Bb5:4 r2|{f} Ab5 G5 Gb5 F5 En5 Eb5 D5 Db5 C5|{p} Bn4~G#4:6 {cr} Bn4~G#4:12|{pf} F5~E5:18
&Cl3 D4 r16|{f} F5 E5 Eb5 D5 C#5 Cn5 Bn4 Bb4 A4|G#4 r16|-
BCl {f} Fn5 E5 Eb5 D5 C#5 Cn5 Bn4 Bb4 A4|Ab4 G4 F#4 Fn4 E4 Eb4 D4 Db4 C4|Bn3 r16|{pf} G#4~Bn4:18
Fg1 [T] {ff} B4 Bb4 A4 G#4 Gn4 F4 Fn4 E4 Eb4|D4 C#4 Cn4 B3 Bb3 A3 G#3 Gn3 F3|E#3 r16|{pf} G#4~E#4:18
Fg2 [T] {ff} B4 Bb4 A4 G#4 Gn4 F4 Fn4 E4 Eb4|D4 C#4 Cn4 B3 Bb3 A3 G#3 Gn3 F3|E#3 r16|-
H1357 {f} Eb4+Eb5:12^ Eb4+Eb5:4 G3+G4'|Bb3+Bb4:4 r14|{p} A3+A4:6^ {cr} A3+A4:12^|{pf} A3+A4:18^
H2468 D#4+D#5' r16|{f} Bb3+Bb4:12^ Bb3+Bb4:4 r2|{p} A3+A4:6^ {cr} A3+A4:12^|{pf} A3+A4:18^
Tp1 {f} Eb5:12^ Eb5:4 G4'|Bb4' r16|-|-
Tp23 Eb4+Eb5' r16|-|r16 {p} A3+A4:1 A3+A4:1|A3+A4 r14 {f} A4:1 A4:1
&Tp2 -|{f} Bb4:12^ Bb4:4 D4':1 F4':1|A4' r16|-
Tb12 [T] {f} G3+G4:12^ G3+G4:4 B2+B3'|D3+D4' r16|-|-
Tb34 G2+G3' r16|{f} D3+D4:12^ D3+D4:4 F2+F3':1 A2+A3':1|C3+C4 r16|r16 {f} C3+C4':1 C3+C4':1
Tu {f} G2:12^ G2:4 r2|-|-|-
Dr1 C5 r16|-|-|-
Pk2 {f} B2%:18^|B2%:16 r2|-|-
Dr2 {f} C5%:18^|C5 r16|{p} C5%:6^ {cr} C5%:12^|C5%:18
Vn1 {ff} G6:1 G6:1 F6:1 F6:1 Fn6:1 Fn6:1 E6:1 E6:1 Eb6:1 Eb6:1 D6:1 D6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1|Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5,Fn5,A5:2|{fp} D6'~C6:6 {cr} D6'~C6:12|{pf} D6'~C6:18
Vn2 {ff} D6:1 D6:1 C6:1 C6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1|Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 A#4:1 A#4:1 An4:1 F#5:1|{fp} E#5'~G#5:6 {cr} E#5'~G#5:12|{pf} E#5'~G#5:18
Va [G] {ff} B5:1 B5:1 A#5:1 A#5:1 An5:1 An5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F5:1 F5:1 E#5:1 E#5:1 En5:1 En5:1 D#5:1 D#5:1|[A] Dn5:1 Dn5:1 C5:1 C5:1 Cn5:1 Cn5:1 B4:1 B4:1 A#4:1 A#4:1 An4:1 An4:1 G#4:1 G#4:1 Gn4:1 Gn4:1 F4:1 F4:1|{fp} G#4'~E#4:6 {cr} G#4'~E#4:12|{pf} G#4'~E#4:18
Vc [T] {ff} B4+D5:1 B4+D5:1 A#4+C5:1 A#4+C5:1 An4+Cn5:1 An4+Cn5:1 G#4+B4:1 G#4+B4:1 Gn4+Bb4:1 Gn4+Bb4:1 F4+A4:1 F4+A4:1 Fn4+Ab4:1 Fn4+Ab4:1 E4+G4:1 E4+G4:1 D#4+F#4:1 D#4+F#4:1|Dn4+Fn4:1 Dn4+Fn4:1 C4+E4:1 C4+E4:1 Cn4+Eb4:1 Cn4+Eb4:1 B3+D4:1 B3+D4:1 A#3+C#4:1 A#3+C#4:1 An3+Cn4:1 An3+Cn4:1 G#3+B3:1 G#3+B3:1 Gn3+Bb3:1 Gn3+Bb3:1 F3+A3:1 F3+A3:1|[F] C3 r16|-
Cb G3 r16|r16 {f} F3,G#3,A3,B3:2|C4 r16|r16 {f} C4,B3,A#3,G#3:2
@30 103
Pc1 {fp} F5~G5:18|F5~G5:18|F5~G5:12 F5 r4
Pc2 {f} F5 r16|-|r10 {p} u(B4) F5~G5:6
Fl1 {f} F6 r16|{p} F6~G6:18|F6~G6:12 F6 r4
Fl2 {p} F6~G6:18|F6 r16|r10 {p} u(B5) F6~G6:6
Ob1 {fp} F5~G5:18|F5~G5:18|F5~G5:12 F5 r4
Ob2 {f} F5 r16|-|r4 {p} u(B4) F5~G5:12
Ob3 {fp} F4~G4:18|F4~G4:18|F4 r14 {p} u(B3)
EH -|r16 {p} u(F4)|C5~D5:18
Cl1 {fp} A5~Bb5:18|A5~Bb5:18|A5~Bb5:6 A5 r10
Cl2 {f} A5 r16|-|r4 {p} u(D5) A5~Bb5:12
Cl3 {p} A4~Bb4:18|A4~Bb4:18|A4 r14 {p} u(D4)
BCl A4 r16|r16 {p} u(D4)|A4~Bb4:18
Fg1 [F] F4 r16|-|r6 {p} B2':3 B3':1 F3' F3':3 F4':1 B3'
H13 -|-|r12 {p} D4':3 D5':1 G4'
H24 -|-|r6 {p} G3':3 G4':1 D4' D4' r4
H68 [G] -|r16 {p} D4|G4>:3 D4':1 G4' Bb4:6 G4:6
Tp23 D4 r16|-|-
Tb34 F2+F3 r16|-|-
Vn1 F6 r16|-|{p} F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4
Vn2 F5 r16|r16 {p} d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4 r4 d(F4)
Va F4 r16|-|r4 {p} u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3
Vc F3 r16|-|r6 {p} B2':3 B3':1 F3' F3':3 F4':1 B3'
Cb F3 r16|-|-
@31 106
Pc1 r10 u(B4) {cr} F5~G5:6|A5~B5:12 A5 r4|r10 {p} u(D5) A5~B5:6
Pc2 {cr} F5~G5:12 F5 r4|r10 u(D5) A5~B5:6|{f} A5~B5:6 {dim} A5~B5:6 A5 r4
Fl1 r10 u(B5) {cr} F6~G6:6|A6~B6:12 A6 r4|r10 {p} u(D6) A6~B6:6
Fl2 {cr} F6~G6:12 F6 r4|r10 u(D6) A6~B6:6|{f} A6~B6:6 {dim} A6~B6:6 A6 r4
Ob1 r4 u(B4) {cr} F5~G5:12|A5~B5:6 A5 r10|r4 {f} u(D5) {dim} A5~B5:12
Ob2 {cr} F5~G5:6 F5 r10|r4 u(D5) A5~B5:12|{f} A5~B5:6 {dim} A5 r10
Ob3 {cr} F4~G4:18|A4 r14 u(D4)|{f} A4~B4:6 {dim} A4~B4:12
EH C5 r14 u(A4)|{cr} E5~F5:18|{f} E5 r14 {p} u(A4)
Cl1 r4 u(D5) {cr} A5~Bb5:12|C6~D6:6 C6 r10|r4 {f} u(F5) {dim} C6~D6:12
Cl2 {cr} A5~Bb5:6 A5 r10|r4 u(F5) C6~D6:12|{f} C6~D6:6 {dim} C6 r10
Cl3 {cr} A4~Bb4:18|C5 r14 u(F4)|{f} C5~D5:6 {dim} C5~D5:12
BCl A4 r14 {cr} u(F4)|C5~D5:18|{f} C5 r14 {p} u(F4)
Fg123 r6 B2':3 B3':1 F3' {cr} F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E4'|r6 {f} D3':3 D4':1 A3' {dim} A3':3 A4':1 D4'
H13 Bb4 r10 {cr} D4':3 D5':1 G4'|D5' r10 F4':3 F5':1 C5'|{f} Bb4 r10 {dim} F4':3 F5':1 Bb4'
H24 r6 {cr} G3':3 G4':1 D4' D4 r4|r6 F3':3 Bb4':1 F4' F4 r4|r6 {f} Bb3':3 Bb4':1 F4' {dim} F4 r4
H68 {cr} Bb4>:3 G4':1 Bb4' D5:6 Bb4:6|D5>:3 Bb4':1 D5' F5:6 F4:6|{f} Bb4>:3 F4':1 Bb4' {dim} D5:12^
Vn1 {cr} F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|{f} A6,F6,D6,A5,F5:4 D5 r4 {dim} u(D5+D6) A5+A6 r4
Vn2 B3 r4 {cr} B5,F5,D5,B4,F4:4 D4 r4 D4,C4,B3:2|A3 r4 D6,A5,F5,D5,A4:4 F4 r4 d(A4)|{f} D4 r4 D6,A5,F5,D5,A4:4 F4 r4 {dim} d(A4)
Va r4 {cr} u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 [G] u(D4+D5) A4+A5 r4 A5,E5,C5,A4,E4:4 C4|r4 {f} u(D4+D5) A4+A5 r4 {dim} A5,F5,D5,A4,F4:4 D4
Vc r6 B2':3 B3':1 F3' {cr} F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E4'|r6 {f} D3':3 D4':1 A3' {dim} A3':3 A4':1 D4'
@32 109
Pc1 A5~B5:12 A5 r4|r10 {cr} u(D5) A5~B5:6|A5~B5:12 A5 r4
Pc2 r10 {p} u(D5) A5~B5:6|A5~B5:12 A5 r4|r10 {cr} u(D5) A5~B5:6
Fl1 A6~B6:12 A6 r4|r10 u(D6) {cr} A6~B6:6|A6~B6:12 A6 r4
Fl2 r10 {p} u(D6) A6~B6:6|A6~B6:12 A6 r4|r10 {cr} u(D6) A6~B6:5 F6:1
Ob1 {p} A5~B5:6 A5 r10|r4 u(D5) {cr} A5~B5:12|A5~B5:6 A5 r10
Ob2 r4 {p} u(D5) A5~B5:12|A5~B5:6 A5 r10|r4 {cr} u(D5) A5~B5:12
Ob3 A4 r14 {p} u(D4)|A4~B4:6 {cr} A4~B4:12|A4 r14 F4,G#4,A4,B4:2
EH E5~F5:18|E5 r14 {cr} u(A4)|E5~F5:17 C5:1
Cl1 {p} C6~D6:6 C6 r10|r4 u(F5) {cr} C6~D6:12|C6~D6:6 C6 r10
Cl2 r4 {p} u(F5) C6~D6:12|C6~D6:6 C6 r10|r4 {cr} u(F5) C6~D6:11 A5:1
Cl3 C5 r14 {p} u(F4)|C5~D5:6 {cr} C5~D5:12|C5 r14 A4,G4,F4:2
BCl C5~D5:18|C5 r14 {cr} u(F4)|C5~D5:17 A4:1
Fg123 [T] r6 {p} D3':3 D4':1 A3'  A3':3 A4':1 D4'|r6  D3':3 D4':1 A3' {cr} A3':3 A4':1 D4'|r6  D3':3 D4':1 A3'  A3':3 A4':1 D4'
H13 Bb4 r10 {p} F4':3 F5':1 Bb4'|Bb4 r10 {cr} F4':3 F5':1 Bb4'|D5' r10 F4':3 F5':1 Bb4'
H24 r6 {p} Bb3':3 Bb4':1 F4' F4 r4|r6 {cr} Bb3':3 Bb4':1 F4' F4 r4|r6 Bb3':3 Bb4':1 F4' F4 r4
H57 [G] r16 {p} F4|Bb4>:3 F4':1 Bb4' D5>:6 {cr} Bb4:6|D5>:3 Bb4':1 D5' F5>:6 D5:6
H68 D5:12^ D5 r4|-|-
Tp3 r16 {p} F3|Bb3>:3 F3':1 Bb3' D4>:6 {cr} Bb3:6|D4>:3 Bb3':1 D4' F4>:6 D4:6
Vn1 {p} A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4|{cr} A6,F6,D6,A5,F5:4 D5 r4 u(D5+D6) A5+A6 r4
Vn2 D4 r4 {p} D6,A5,F5,D5,A4:4 F4 r4 d(A4)|D4 r4  D6,A5,F5,D5,A4:4 F4 r4 {cr} d(A4)|D4 r4  D6,A5,F5,D5,A4:4 F4 r4 F4,E4,D4:2
Va [G] r4 {p} u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4|r4  u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4|r4 {cr} u(D4+D5) A4+A5 r4 A5,F5,D5,A4,F4:4 D4
Vc [T] r6 {p} D3':3 D4':1 A3'  A3':3 A4':1 D4'|r6  D3':3 D4':1 A3' {cr} A3':3 A4':1 D4'|r6  D3':3 D4':1 A3'  A3':3 A4':1 D4'
@33 112
Pc1 r10 F5,G#5,A5,B5:2 C6:1 D6:1 C6:1 B5:1 {f} A5:1 G#5:1|F5~E#5:12 {dim} F5 r4|r10 {p} C5,D#5,E#5:2 {cr} F5:1 E#5:1 F5:1 En5:1 Dn5:1 C5:1
Pc2 C6~D6:12 C6 r4|r10 {f} C5,D#5,E#5:2 {dim} F5~E#5:6|F5~E#5:12 {p} F5 r4
Fl1 r10 F5,G#5,A5,B5:2 C6:1 D6:1 C6:1 D6:1 {f} D#6:1 E#6:1|F6~E#6:12 {dim} F6 r4|r10 {p} C6,D#6,E#6:2 {cr} F6:1 E#6:1 F6:1 En6:1 Dn6:1 C6:1
Fl2 C6~D6:12 C6 r4|r10 {f} C5,D#5,E#5:2 {dim} F5~E#5:6|F5~E#5:12 F5 r4
Ob1 r4 F5,G#5,A5,B5:2 C6~D6:6 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1|{f} F5~E#5:6 F5 r10|r4 {p} C5,D#5,E#5:2 F5~E#5:6 {cr} F5:1 E#5:1 F5:1 En5:1 Dn5:1 C5:1
Ob2 C6~D6:6 C6 r10|r4 {f} C5,D#5,E#5:2 F5~E#5:6 {dim} F5~E#5:6|F5~E#5:6 {p} F5 r10
Ob3 C5~D5:12 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1|{f} F4 r14 {dim} C4,D#4,E#4:2|F4~E#4:6 {p} F4~E#4:6 {cr} F4:1 E#4:1 F4:1 En4:1 Dn4:1 C4:1
EH G4 r14 {f} G4,A#4,B#4:2|C5~B#4:12 {dim} C5~B#4:6|C5 r14 {cr} C5,Bn4,A4,G4:2
Cl1 r4 A4,Bn4,C5,D5:2 E5~F5:6 E5:1 F5:1 E5:1 F5:1 F#5:1 G#5:1|{f} A5~G#5:6 A5 r10|r4 {p} E5,F#5,G#5:2 A5~G#5:6 {cr} A5:1 G#5:1 A5:1 Gn5:1 Fn5:1 E5:1
Cl2 E5~F5:6 E5 r10|r4 {f} E5,F#5,G#5:2 A5~G#5:6 {dim} A5~G#5:6|A5~G#5:6 {p} A5 r10
Cl3 E4~F4:12 E4:1 F4:1 E4:1 F4:1 F#4:1 G#4:1|{f} A4 r14 {dim} E4,F#4,G#4:2|A4~G#4:6 {p} A4~G#4:6 {cr} A4:1 G#4:1 A4:1 Gn4:1 Fn4:1 E4:1
BCl E4 r14 {f} E4,F#4,G#4:2|A4~G#4:12 {dim} A4~G#4:6|{p} A4 r14 {cr} A4,Gn4,F4,E4:2
Fg123 r6 [T] C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] {f} F2':3 C4':1 F3' {dim} F3':3 F4':1 C4'|r6 {p} F2':3 C4':1 F3' {cr} F3':3 F4':1 C4'
H13 F5' r10 A4':3 E5':1 A4'|{f} D5' r10 {dim} D4':3 D5':1 A4'|{p} D5' r10 {cr} D4':3 D5':1 A4'
H24 r6 A3':3 A4':1 D4' A4' r4|r6 {f} A3':3 A4':1 D4' D4' r4|r6 {p} A3':3 A4':1 D4' D4 r4
H57 F5>:3 D5':1 F5' A5:6 A4:6|{f} D5>:3 A4':1 D5' {dim} F#5:12^|{p} F#5:12^ F#5 r4
H68 -|-|r16 {f} D4
Tp3 F4>:3 D4':1 F4' A4:6 A3:6|{f} D4>:3 A3':1 D4' {dim} F#4:12^|{p} F#4 r16
Tb12 -|-|r16 [T] {f} F3
Vn1 F6,C6,A5,F5,C5:4 A4 r4 F5+F6,E5+E6,D5+D6:2 C5+C6 r4|{f} F6,C6,A#5,F5,C5:4 A#4 r4  C5+C6,D#5+D#6,E#5+E#6:2 {dim} F5+F6 r4|F6,C6,A#5,F5,C5:4 A#4 r4 {p} C5+C6,D#5+D#6,E#5+E#6:2  F5+F6 r4
Vn2 C4 r4 C6,A5,F5,C5,A4:4 F4 r4 C4,D#4,E#4:2|{f} F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4  C4,D#4,E#4:2|{dim} F4 r4 C6,A#5,F5,C5,A#4:4 F4 r4  {p} F4,En4,D4,C4:2
Va r4 F5,E5,D5:2 C5 r4 G#5,E#5,C5,G#4,E#4:4 C4|[A] r4 {f} C4+C5,D#4+D#5,E#4+E#5:2 F4+F5 r4 {dim} F5,C5,A#4,F4,C4,A#3:4 F3|r4 C4+C5,D#4+D#5,E#4+E#5:2 F4+F5 r4 {p} F5,C5,A#4,F4,C4,A#3:4 F3
Vc r6 [T] C3':3 C4':1 F3' C4':3 G#4':1 C4'|r6 [F] {f} F2':3 C4':1 F3' {dim} F3':3 F4':1 C4'|r6 {p} F2':3 C4':1 F3' {cr} F3':3 F4':1 C4'
@34 115
Pc1 {f} B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5 r4|r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5:1 Cn5:1 Dn5:1 E5:1 F5:1 G5:1 F5 r4
Pc2 r10 {f} u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5 r4|r10 Cn5,D5,E5:2 F5~G5:6
Fl1 {f} B5:1 Cn6:1 B5:1 Cn6:1 B5:1 Cn6:1 B5:1 C#6:1 B5:1 C#6:1 D6:1 E6:1 F6 r4|r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 Cn6:1 B5:1 Cn6:1 C#6:1 D#6:1 E6:1 Cn6:1 Dn6:1 E6:1 F6:1 G6:1 F6 r4
Fl2 r10 {f} u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 Cn6:1 B5:1 Cn6:1 B5:1 Cn6:1 B5:1 C#6:1 B5:1 C#6:1 D6:1 E6:1 F6 r4|r10 Cn6,D6,E6:2 F6~G6:6
Ob1 {f} B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4 r10|r4 u(E4) B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5 r10
Ob2 r4 {f} u(E4) B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4 r10|r4 B4,C#5,D#5:2 E5:1 Cn5:1 Dn5:1 E5:1 F5:1 G5:1 F5~G5:6
Ob3 B3 r14 {f} F4,G4,G#4,A#4:2|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E4:1 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1|B3 r14 C4,D4,E4:2
EH {f} F4:1 Gn4:1 F4:1 Gn4:1 F4:1 Gn4:1 F4:1 G#4:1 F4:1 G#4:1 A4:1 B4:1 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1|F4 r14 C5,B4,A4,G4:2|F4:1 Gn4:1 F4:1 Gn4:1 G#4:1 A#4:1 B4:1 Gn4:1 An4:1 B4:1 C5:1 D5:1 C5~D5:6
Cl1 {f} D5:1 Eb5:1 D5:1 Eb5:1 D5:1 Eb5:1 D5 r10|r4 u(G4) D5:1 En5:1 D5:1 En5:1 F5:1 G5:1 A5:1 Bb5:1 A5:1 G5:1 F5:1 En5:1|D5:1 Eb5:1 D5:1 Eb5:1 En5:1 F#5:1 G5 r10
Cl2 r4 {f} u(G4) D5:1 En5:1 D5:1 En5:1 F5:1 G5:1 A5:1 Bb5:1 A5:1 G5:1 F5:1 En5:1|D5:1 Eb5:1 D5:1 Eb5:1 D5:1 Eb5:1 D5 r10|r4 D5,En5,F#5:2 G5:1 Eb5:1 Fn5:1 G5:1 A5:1 Bb5:1 A5~Bb5:6
Cl3 D4 r14 {f} A4,G4,F4,E4:2|D4:1 Eb4:1 D4:1 Eb4:1 D4:1 Eb4:1 D4:1 En4:1 D4:1 En4:1 F4:1 G4:1 A4:1 Bb4:1 A4:1 G4:1 F4:1 En4:1|D4 r14 E4,F4,G4:2
BCl {f} D4:1 Eb4:1 D4:1 Eb4:1 D4:1 Eb4:1 D4:1 En4:1 D4:1 En4:1 F4:1 G4:1 A4:1 Bb4:1 A4:1 G4:1 F4:1 En4:1|D4 r14 A4,G4,F4,E4:2|D4:1 Eb4:1 D4:1 Eb4:1 En4:1 F#4:1 G4:1 Eb4:1 Fn4:1 G4:1 A4:1 Bb4:1 A4~Bb4:6
Fg123 [F] r6 {f} B2':3 B3':1 F3' [T] F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 [F] E2':3 G3':1 E3' F3':3 F4':1 C#4'
H13 {f} C5 r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 An4'
H24 r6 {f} G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 C4':3 Eb4':1 C4' D4' r4
H57 {f} Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {f} D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 {f} D5|Eb5>:3 C5':1 Eb5' Ab5:6 D5:6
H68 {f} Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {f} D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 {f} D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6
Tp3 r16 {f} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 {f} D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6
&Tp2 -|r16 {f} D4|Eb4>:3 C4':1 Eb4' Ab4:6 D4:6
Tb12 [T] {f} G3>:3 E3':1 G3' B3:12^|B3:12^ B3 r2 {f} F3|G3>:3 E3':1 G3' Cn4:6 F3:6
Vn1 {f} E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 Cn5+Cn6,D5+D6,E5+E6:2 F5+F6 r4
Vn2 B3 r4 {f} B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4  B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4 Cn6,G5,E5,Cn5,G4:4 E4 r4 F4,E4,D4,C#4:2
Va [A] r4 {f} E5,D5,Cn5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|r4 E5,D5,Cn5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|r4 B3+B4,C#4+C#5,D#4+D#5:2 E4+E5 r4 F5,C5,A#4,F4,C4:4 A#3
Vc [F] r6 {f} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 G3':1 E3' F3':3 F4':1 C#4'
@35 118
Pc1 r10 F4,G#4,A#4:2 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5 r4|r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5:1 C#5:1 Dn5:1 E5:1 F5:1 G5:1 F5 r4
Pc2 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4|r10 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5 r4|r10 C5,D5,E5:2 F5~G5:6
Fl1 r10 F5,G#5,A#5:2 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1|B5:1 Cn6:1 B5:1 Cn6:1 B5:1 Cn6:1 B5:1 C#6:1 B5:1 C#6:1 D6:1 E6:1 F6 r4|r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 Cn6:1 B5:1 Cn6:1 C#6:1 D#6:1 E6:1 C#6:1 Dn6:1 E6:1 F6:1 G6:1 F6 r4
Fl2 F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4|r10 u(B5) F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 Cn6:1 B5:1 Cn6:1 B5:1 Cn6:1 B5:1 C#6:1 B5:1 C#6:1 D6:1 E6:1 F6 r4|r10 C6,D6,E6:2 F6~G6:6
Ob1 r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4 r10|r4 u(E4) B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 C#5:1 D#5:1 E5 r10
Ob2 F5~G5:6 F5 r10|r4 u(E4) B4:1 C#5:1 B4:1 C#5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4 r10|r4 B4,C#5,D#5:2 E5:1 C#5:1 Dn5:1 E5:1 F5:1 G5:1 F5~G5:6
Ob3 F4~G4:6 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1 B3:1 C4:1 D4:1 E4:1 F4:1 D4:1|B3 r14 F4,G4,G#4,A#4:2|B4:1 Cn5:1 B4:1 Cn5:1 B4:1 Cn5:1 B4:1 C#5:1 B4:1 C#5:1 D5:1 E4:1 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1|B3 r14 C4,D#4,E#4:2
EH C5 r14 C5,B4,A4,G4:2|F4:1 Gn4:1 F4:1 Gn4:1 F4:1 Gn4:1 F4:1 G#4:1 F4:1 G#4:1 A4:1 B4:1 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1|F4 r14 C5,B4,A4,G4:2|F4:1 Gn4:1 F4:1 Gn4:1 G#4:1 A#4:1 B4:1 G#4:1 An4:1 B4:1 C5:1 D5:1 C5~D5:6
Cl1 r4 u(D5) A5:1 Bb5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 F5:1|D5:1 Eb5:1 D5:1 Eb5:1 D5:1 Eb5:1 D5 r10|r4 u(G4) D5:1 En5:1 D5:1 En5:1 F5:1 G5:1 A5:1 Bb5:1 A5:1 G5:1 F5:1 En5:1|D5:1 Eb5:1 D5:1 Eb5:1 En5:1 F#5:1 G5 r10
Cl2 A5~Bb5:6 A5 r10|r4 u(G4) D5:1 En5:1 D5:1 En5:1 F5:1 G5:1 A5:1 Bb5:1 A5:1 G5:1 F5:1 En5:1|D5:1 Eb5:1 D5:1 Eb5:1 D5:1 Eb5:1 D5 r10|r4 D5,En5,F#5:2 G5:1 En5:1 Fn5:1 G5:1 A5:1 Bb5:1 A5~Bb5:6
Cl3 A4~Bb4:6 A4:1 Bb4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1|D4 r14 A4,G4,F4,E4:2|D4:1 Eb4:1 D4:1 Eb4:1 D4:1 Eb4:1 D4:1 En4:1 D4:1 En4:1 F4:1 G4:1 A4:1 Bb4:1 A4:1 G4:1 F4:1 En4:1|D4 r14 E4,F#4,G#4:2
BCl A4 r14 A4,G4,F4,E4:2|D4:1 Eb4:1 D4:1 Eb4:1 D4:1 Eb4:1 D4:1 En4:1 D4:1 En4:1 F4:1 G4:1 A4:1 Bb4:1 A4:1 G4:1 F4:1 En4:1|D4 r14 A4,G4,F4,E4:2|D4:1 Eb4:1 D4:1 Eb4:1 En4:1 F#4:1 G4:1 En4:1 Fn4:1 G4:1 A4:1 Bb4:1 A4~Bb4:6
Fg123 [F] r6 B2':3 B3':1 F3' [T] F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|[F] r6 E2':3 E4':1 C4' F3':3 F4':1 C4'
H13 D5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 A4'
H24 r6 G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 C4':3 C5':1 A4' D4' r4
H57 G4>:3 Bb4':1 D5' G5:6^ G5 r2 {f} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 D5|Eb5>:3 C5':1 Eb5' An5:6 D5:6
H68 D4>:3 G4':1 Bb4' D5:6^ D5 r2 {f} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 D5|Eb5>:3 C5':1 Eb5' G5:6^ G5 r2 D4|Eb4>:3 C4':1 Eb4' An4:6 D4:6
Tp1 -|r16 {f} D4|Eb4>:3 C4':1 Eb4' G4:6^ G4 r2 D4|Eb4>:3 C4':1 Eb4' An4:6 D4:6
&Tp2 -|-|r16 {f} D4|Eb4>:3 C4':1 Eb4' An4:6 D4:6
Tp23 Bb3:3 D4:1 G4 Bb4:6^ Bb4 r4|-|-|-
&Tp3 -|r16 {f} D4|Eb4>:3 C4':1 Eb4' G4:12^|G4 r16
Tb12 [T] D3:3 F3:1 B3 D4:6^ D4 r2 {f} F3|G3:3 E3:1 G3 B3:12^|B3:12^ B3 r2 F3|G3>:3 E3':1 G3' C#4:6 F3:6
Dr2 -|{f} C5%:18^|C5%:18^|C5%:18
Vn1 F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 u(B4+B5) F5+F6 r4|E6,B5,G5,E5,B4:4 G4 r4 C5+C6,D5+D6,E5+E6:2 F5+F6 r4
Vn2 B3 r4  B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4  B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4  B5,F5,D5,B4,F4:4 D4 r4 d(F4)|B3 r4 C6,G5,E5,C5,G4:4 E4 r4 F4,E4,D#4,C4:2
Va r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 E5,D5,Cn5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|r4 E5,D5,Cn5:2 B4 r4 F5,D5,B4,F4,D4:4 B3|r4 B3+B4,C#4+C#5,D#4+D#5:2 E4+E5 r4 F5,C5,A#4,F4,C4:4 A#3
Vc [F] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'
@36 122
Pc1 [K=B] r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4|r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1
Pc2 [K=B] F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4|r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4 r4|r10 F4,G4,A4:2 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1
Fl1 [K=B] r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1|F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4|r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1|F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1
Fl2 [K=B] F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4|r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1|F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5 r4|r10 F5,G5,A5:2 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1
Ob1 [K=B] r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5 r10|r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5 r8 u(B4)
Ob2 [K=B] F5~G5:6 F5 r10|r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1|F5~G5:6 F5 r10|r4 u(B4) F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1
Ob3 [K=B] F4~G4:6 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1 B3:1 C4:1 D4:1 E4:1 F4:1 G4:1|F4 r14 u(B3)|F4~G4:6 F4:1 G4:1 F4:1 E4:1 D4:1 C4:1 B3:1 C4:1 D4:1 E4:1 F4:1 G4:1|F4 r14 u(B3)
EH C5 r14 F4,G4,A#4,B4:2|C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1|C5 r14 F4,G4,A#4,B4:2|C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1
Cl1 [K=D] r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:6 A5 r10|r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:6 A5 r8 u(D5)
Cl2 [K=D] A5~B5:6 A5 r10|r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:6 A5 r10|r4 u(D5) A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1
Cl3 [K=D] A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1|A4 r14 u(D4)|A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1|A4 r14 u(D4)
BCl [K=D] A4 r14 u(D4)|A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1|A4 r14 u(D4)|A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1
Fg123 [F] [K=B] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 {pf} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H13 D5' r10  D4':3 D5':1 G4'|D5' r10 {pf} D4':3 D5':1 G4'|D5' r10  D4':3 D5':1 G4'|D5' r10  D4':3 D5':1 G4'
H24 r6 G3':3 G4':1 D4' D4' r4|r6 {pf} G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
H57 {f} B4+D5>:3 D5+G5:1 G5+B5 B4+D5:12|B4+D5>:3 D5+G5:1 G5+B5 B4+D5:12|{pf} B4+D5>:3 D5+G5:1 G5+B5 B4+D5:12^|{cr} B4+D5:12^ B4+D5 r4
H68 {f} G4>:3 B4:1 D5 B4+D5:12|G4>:3 B4:1 D5 B4+D5:12|{pf} G4>:3 B4:1 D5 B4+D5:12^|{cr} B4+D5:12^ B4+D5 r4
Tp123 {f} G3+B3+D4>:3 B3+D4+G4:1 D4+G4+B4 G4+B4+D5:12|G3+B3+D4>:3 B3+D4+G4:1 D4+G4+B4 G4+B4+D5:12|{pf} G3+B3+D4>:3 B3+D4+G4:1 D4+G4+B4 G4+B4+D5:12^|{cr} G4+B4+D5:12^ G4+B4+D5 r4
Tb12 [T] [K=B] B3 r4 B3:12|B3 r4 B3:12|{pf} B3 r4 B3:12^|{cr} B3:12^ B3 r2 {ff} F3
Tb34 [F] [K=B] -|-|-|r16 {ff} F2
Tu [F] [K=B] -|-|-|r16 {ff} F1
Dr2 C5%:18^|C5%:18^|C5%:18^|C5%:18^
Vn1 [K=B] F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4|F6,D6,B5,F5,D5:4 B4 r4 u(B4+B5) F5+F6 r4
Vn2 [K=B] B3 r4 B5,F5,D5,B4,F4:4 D4  r4 d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4  r4 d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4  r4 d(F4)|B3 r4 B5,F5,D5,B4,F4:4 D4  r6
Va [K=B] r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3|r4 u(B3+B4) F4+F5 r4 F5,D5,B4,F4,D4:4 B3
Vc [F] [K=B] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
Cb [F] [K=B] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
@37 126
Pc12 [K=B] {ff} F5~G5:18|F5~G5:18|A5~B5:18
Fl12 [K=B] {ff} F6~G6:18|F6~G6:18|A6~B6:18
Ob12 [K=B] {ff} F5~G5:18|F5~G5:18|A5~B5:18
Ob3 {ff} F4~G4:18|F4~G4:18|A4~B4:18
EH {ff} C5~D#5:18|C5~D#5:18|E#5~F5:18
Cl12 [K=D] {ff} A5~B5:18|A5~B5:18|C6~D6:18
Cl3 {ff} A4~B4:18|A4~B4:18|C5~D5:18
BCl {ff} A4~B4:18|A4~B4:18|C5~D5:18
Fg123 [F] r6 {ff} B2':3 B3':1 F3' [T] F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' A3':3 A4':1 E#4'
H13 G4' r10 {ff} D4':3 D5':1 G4'|B4' r10 D4':3 D5':1 G4'|D5' r10 F#4':3 F#5':1 C#5'
H24 r6 {ff} G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 F#3':3 B4':1 F#4' F#4' r4
H57 r12 {ff} D4':3 D5':1 G4'|B4' r10 D4':3 D5':1 G4'|D5' r10 F#4':3 F#5':1 C#5'
H68 r6 {ff} G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 F#3':3 B4':1 F#4' F#4' r4
Tp3 -|{ff} B3>:3 G3:1 B3 D4:6 B3:6|D4>:3 B3:1 D4 F#4:6 F#3:6
Tb12 [T] {ff} B3:3 F3:1 B3 D4:6 B3:6|D3+D4>:3 B2+B3:1 D3+D4 F3+F4:6 D3+D4:6|F3+F4>:3 D3+D4:1 F3+F4 A3+A4:6 A2+A3:6
Tb34 [F] {ff} B2:3 F2:1 B2 D3:6 B2:6|D3>:3 B2:1 D3 F3:6 D3:6|F3>:3 D3:1 F3 A3:6 A2:6
Tu [F] {ff} B1>:3 F1:1 B1 D2:6 B1:6|D2>:3 B1:1 D2 F2:6 D2:6|F2>:3 D2:1 F2 A2:6 A1:6
Dr3 {f} r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|{f} r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|{f} r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4
Dr1 {f} C5 r16|C5 r16|C5 r16
Dr2 C5 r16|-|-
Vn1 {ff} F6,D6,B5,F5,D5:4 B4 B5,F5,D5,B4,F4:4 D4 D6,B5,F5,D5,B4:4 F4|F6,D6,B5,F5,D5:4 B4 D6,B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|A6,F6,D6,A5,F5:4 D5 D6,A5,F5,D5,A4:4 F4 A5,E#5,Dn5,A4,E#4:4 Dn4
Vn2 {ff} B5,F5,D5,B4,F4:4 D4 F5,D5,B4,F4,D4:4 B3 F5,D5,B4,F4,D4:4 B3|B5,F5,D5,B4,F4:4 D4 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4|D6,A5,F5,D5,A4:4 F4 A5,F5,D5,A4,F4:4 D4 E#5,Dn5,A4,E#4,Dn4:4 A3
Va {ff} D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3 B4,F4,D4,B3,F3:4 D3|D5,B4,F4,D4,B3:4 F3 B4,F4,D4,B3,F3:4 D3 D5,B4,F4,D4,B3:4 F3|F5,D5,A4,F4,D4:4 A3 F5,D5,A4,F4,D4:4 A3 Dn5,A4,E#4,Dn4:4 A3
Vc [F] r6 {ff} B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 A2':3 D4':1 A3' [T] A3':3 A4':1 E#4'
Cb [F] {ff} B2>:3 F2:1 B2 D3:6 B2:6|D3>:3 B2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 A2:6
@38 129
Pc12 A5~B5:6 A5:1 B5:1 A5:1 G5:1 F5:1 E#5:1 D5:1 E#5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:18|A5~B5:18
Fl12 A6~B6:6 A6:1 B6:1 A6:1 G6:1 F6:1 E#6:1 D6:1 E#6:1 F6:1 G6:1 A6:1 B6:1|A6~B6:18|A6~B6:17 F6:1
Ob1 A5~B5:6 A5:1 B5:1 A5:1 G5:1 F5:1 E#5:1 D5:1 E#5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:18|A5~B5:18
&Ob2 A5~B5:6 A5:1 B5:1 A5:1 G5:1 F5:1 E#5:1 D5:1 E#5:1 F5:1 G5:1 A5:1 B5:1|A5~B5:18|A5~B5:17 F5:1
Ob3 A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E#4:1 D4:1 E#4:1 F4:1 G4:1 A4:1 B4:1|A4~B4:18|A4~B4:18
EH E#5~F5:6 E#5:1 F5:1 E#5:1 D#5:1 C5:1 B#4:1 A#4:1 B#4:1 C5:1 D#5:1 E#5:1 F5:1|E#5~F5:18|E#5~F5:17 C5:1
Cl12 C6~D6:6 C6:1 D6:1 C6:1 B5:1 A5:1 G#5:1 F5:1 G#5:1 A5:1 B5:1 C6:1 D6:1|C6~D6:18|C6~D6:17 A5:1
Cl3 C5~D5:6 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1 F4:1 G#4:1 A4:1 B4:1 C5:1 D5:1|C5~D5:18|C5~D5:17 A4:1
BCl C5~D5:6 C5:1 D5:1 C5:1 B4:1 A4:1 G#4:1 F4:1 G#4:1 A4:1 B4:1 C5:1 D5:1|C5~D5:18|C5~D5:17 A4:1
Fg123 [T] r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|r6 D3':3 D4':1 A3' A3':3 A4':1 D4'
H1357 B4' r10 F#4':3 F#5':1 B4'|B4' r10 F#4':3 F#5':1 B4'|D5' r10 F#4':3 F#5':1 B4'
H2468 r6 B3':3 B4':1 F#4' F#4' r4|r6 B3':3 B4':1 F#4' F#4' r4|r6 B3':3 B4':1 F#4' F#4' r4
Tp2 r16 {ff} F#3|B3>:3 F#3:1 B3 D4:6 B3:6|D4>:3 B3:1 D4 F#4:6 D4:6
&Tp1 -|-|{ff} D4>:3 B3:1 D4 F#4:6 D4:6
Tp3 B3>:3 F#3:1 B3 D4:6^ D4 r2 F#3|B3>:3 F#3:1 B3 D4:6 B3:6|D4>:3 B3:1 D4 F#4:6 D4:6
Tb12 [T] D3+D4>:3 A2+A3:1 D3+D4 F3+F4:6^ F3+F4 r2 A2+A3|D3+D4>:3 A2+A3:1 D3+D4 F3+F4:6 D3+D4:6|[F] F3>:3 D3:1 F3 A3:6 F3:6
Tb34 [F] D3>:3 A2:1 D3 F3:6^ F3 r2 A2|D3>:3 A2:1 D3 F3:6 D3:6|F3>:3 D3:1 F3 A3:6 F3:6
Tu [F] D2>:3 A1:1 D2 F2:6^ F2 r2 A1|D2>:3 A1:1 D2 F2:6 D2:6|F2>:3 D2:1 F2 A2:6 F2:6
Dr3 r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4
Dr1 C5 r16|C5 r16|C5 r16
Vn1 A6,F6,D6,A5,F5:4 D5 D6,A5,F5,D5,A4:4 F4 F6,D6,A5,F5,D5:4 A4|A6,F6,D6,A5,F5:4 D5 D6,A5,F5,D5,A4:4 F4 F6,D6,A5,F5,D5:4 A4|A6,F6,D6,A5,F5:4 D5 F6,D6,A5,F5,D5:4 A4 A5,F5,D5,A4,F4:4 D4
Vn2 D6,A5,F5,D5,A4:4 F4 A5,F5,D5,A4,F4:4 D4 A5,F5,D5,A4,F4:4 D4|D6,A5,F5,D5,A4:4 F4 A5,F5,D5,A4,F4:4 D4 A5,F5,D5,A4,F4:4 D4|D6,A5,F5,D5,A4:4 F4 A5,F5,D5,A4,F4:4 D4 F5,D5,A4,F4,D4:4 A3
Va F5,D5,A4,F4,D4:4 A3 F5,D5,A4,F4,D4:4 A3 D5,A4,F4,D4,A3:4 F3|F5,D5,A4,F4,D4:4 A3 F5,D5,A4,F4,D4:4 A3 D5,A4,F4,D4,A3:4 F3|F5,D5,A4,F4,D4:4 A3 F5,D5,A4,F4,D4:4 A3 D5,A4,F4,D4,A3:4 F3
Vc [T] r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|r6 D3':3 D4':1 A3' A3':3 A4':1 D4'|r6 D3':3 D4':1 A3' A3':3 A4':1 D4'
Cb [F] D3>:3 A2':1 D3' F3:6^ F3 r2 A2|D3>:3 A2':1 D3' F3:6 D3:6|F3>:3 D3':1 F3' A3:6 F3:6
@39 132
Pc12 C6~D6:12 C6:1 D6:1 C6:1 B5:1 A5:1 G5:1|F5:1 E#5:1 F5:1 E#5:1 F5:1 E#5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 En5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Fl12 C6~D6:12 C6:1 D6:1 C6:1 D6:1 E6:1 E#6:1|F6:1 E#6:1 F6:1 E#6:1 F6:1 E#6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 En6:1 D6:1 C6:1|B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1
Ob1 C6~D6:12 C6:1 D6:1 C6:1 B5:1 A5:1 G5:1|F5:1 E#5:1 F5:1 E#5:1 F5:1 E#5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 En5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
&Ob2 C5~D5:12 C5:1 D5:1 C5:1 D5:1 E5:1 E#5:1|F5:1 E#5:1 F5:1 E#5:1 F5:1 E#5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 En5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
Ob3 C5~D5:12 C5:1 D5:1 C5:1 D5:1 E5:1 E#5:1|F5:1 E#5:1 F5:1 E#5:1 F5:1 E#5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 En5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1
EH G4~A#4:12 G4:1 A#4:1 G4:1 A#4:1 B4:1 B#4:1|C5:1 B#4:1 C5:1 B#4:1 C5:1 B#4:1 C5:1 D#5:1 C5:1 D#5:1 C5:1 D#5:1 C5:1 D#5:1 C5:1 Bn4:1 A#4:1 G4:1|F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1
Cl1 E5~F5:12 E5:1 F5:1 E5:1 F5:1 G5:1 G#5:1|A5:1 G#5:1 A5:1 G#5:1 A5:1 G#5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 Gn5:1 F5:1 E5:1|D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1
Cl2 E5~F5:12 E5:1 F5:1 E5:1 D5:1 C5:1 B4:1|A4:1 G#4:1 A4:1 G#4:1 A4:1 G#4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 Gn4:1 F4:1 E4:1|D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
&Cl3 E4~F4:12 E4:1 F4:1 E4:1 F4:1 G4:1 G#4:1|A4:1 G#4:1 A4:1 G#4:1 A4:1 G#4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 Gn4:1 F4:1 E4:1|D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
BCl E4~F4:12 E4:1 F4:1 E4:1 F4:1 G4:1 G#4:1|A4:1 G#4:1 A4:1 G#4:1 A4:1 G#4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 Gn4:1 F4:1 E4:1|D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1
Fg123 [T] r6 C3':3 C4':1 F3' C4':3 G4':1 C4'|[F] r6 F2':3 C4':1 F3' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
H1234 F#5' r10 A4':3 E5':1 A4'|D5' r10 D4':3 D5':1 A4'|C5' r10 D4':3 D5':1 G4'
H5678 r6 A3':3 A4':1 D4' A4' r4|r6 A3':3 A4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
Tp123 F#4>:3 D4:1 F#4 A4:6 A3:6|D4>:3 A3:1 D4 F#4:6^ F#4 r4|r16 D4
Tb12 [F] A3>:3 F3:1 A3 C4:6 C3:6|F3>:3 C3:1 F3 A3:6^ A3 r2 [T] F3|G3>:3 E3:1 G3 B3:6^ B3 r2 F3
Tb34 [F] A3>:3 F3:1 A3 C4:6 C3:6|F3>:3 C3:1 F3 A3:6^ A3 r2 F2|G2>:3 E2:1 G2 B2:6^ B2 r2 F2
Tu [F] A2>:3 F2:1 A2 C3:6 C2:6|F2>:3 C2:1 F2 A2:6^ A2 r2 F1|G1>:3 E1:1 G1 B1:6^ B1 r4
Dr3 r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4
Dr1 C5 r16|C5 r16|C5 r16
Vn1 F6,C6,A5,F5,C5:4 A4 C6,A5,F5,C5,A4:4 F4 C6,G5,E#5,C5,G4:4 E#4|F6,C6,A5,F5,C5:4 A4 C6,A5,F5,C5,A4:4 F4 F6,C6,A5,F5,C5:4 A4|E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4,F4:4 D4 F6,D6,B5,F5,D5:4 B4
Vn2 A5,F5,C5,A4,F4:4 C4 A5,F5,C5,A4,F4:4 C4 G5,E#5,C5,G4,E#4:4 C4|A5,F5,C5,A4,F4:4 C4 A5,F5,C5,A4,F4:4 C4 A5,F5,C5,A4,F4:4 C4|B5,G5,E5,B4,G4:4 E4 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4
Va C5,A4,F4,C4,A3:4 F3 F5,C5,A4,F4,C4:4 A3 E#5,C5,G4,E#4,C4:4 G3|C5,A4,F4,C4,A3:4 F3 F5,C5,A4,F4,C4:4 A3 C5,A4,F4,C4,A3:4 F3|E5,B4,G4,E4:4 B3 D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3
Vc [T] r6 C3':3 C4':1 F3' C4':3 G4':1 C4'|[F] r6 F2':3 C4':1 F3' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
Cb [F] A3>:3 F3':1 A3' C4:6 C3:6|F3>:3 C3':1 F3' A3:6^ A3 r2 F2|G2>:3 E2:1 G2 B2:6^ B2 r2 F3
@40 135
Pc12 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1|F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1
Fl12 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 C6:1 B5:1 B#5:1 C6:1 D6:1 E6:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1|F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 D6:1
Ob12 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1|F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1
Ob3 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1|F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 D5:1
EH F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1|F4:1 G4:1 F4:1 Gn4:1 G#4:1 A#4:1 B4:1 G#4:1 A#4:1 B4:1 C5:1 D#5:1 C5~D#5:6|C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 A#4:1
Cl1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 E5:1 D5:1 D#5:1 E5:1 F5:1 G5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1|A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 F5:1
Cl23 [K=D] D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1|A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1
BCl D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1|A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 F4:1
Fg123 [F] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'|r6 B1':3 B3':1 F3' F3':3 F4':1 B3'
H1234 C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 A4'|D5' r10 D4':3 D5':1 G4'
H5678 r6 G3':3 G4':1 D4' D4' r4|r6 C4':3 C5':1 A4' D4' r4|r6 G3':3 G4':1 D4' D4' r4
Tp123 E4>:3 C4':1 E4' G4:6^ G4 r2 D4|E4>:3 C4':1 E4' A4:6 D4:6|G4>:3 D4':1 G4' B4:6^ B4 r4
Tb12 [T] G3>:3 E3':1 G3' B3:6^ B3 r2 F3|G3>:3 E3:1 G3 C4:6 F3:6|B3>:3 F3:1 B3 D4:6^ D4 r2 F3
Tb34 [F] G2>:3 E2:1 G2 B2:6^ B2 r2 F2|G2>:3 E2:1 G2 C3:6 F2:6|B2>:3 F2:1 B2 D3:6^ D3 r2 F2
Tu [F] r16 F1|G1>:3 E1:1 G1 C2:6 F1:6|B1>:3 F1:1 B1 D2:6^ D2 r2 F1
Dr3 r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4
Dr1 C5 r16|C5 r16|C5 r16
Vn1 E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4,F4:4 D4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 C6,G5,E5,C5,G4:4 E4 F6,C6,A5,F5,C5:4 A4|F6,D6,B5,F5,D5:4 B4 B5,F5,D5,B4,F4:4 D4 D6,B5,F5,D5,B4:4 F4
Vn2 B5,G5,E5,B4,G4:4 E4 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4|B5,G5,E5,B4,G4:4 E4 G5,E5,C5,G4,E4:4 C4 A5,F5,C5,A4,F4:4 C4|B5,F5,D5,B4,F4:4 D4 F5,D5,B4,F4,D4:4 B3 F5,D5,B4,F4,D4:4 B3
Va E5,B4,G4,E4:4 B3 D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3|E5,B4,G4,E4:4 B3 E5,C5,G4,E4,C4:4 G3 C5,A4,F4,C4,A3:4 F3|D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3 B4,F4,D4,B3,F3:4 D3
Vc [F] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'
Cb [F] G3>:3 E3:1 G3 B3:6^ B3 r2 F2|G2>:3 E2:1 G2 C3:6 F2:6|B2>:3 F2:1 B2 D3:6^ D3 r2 F2
@41 138
Pc12 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1
Fl12 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1|B5:1 C6:1 B5:1 B#5:1 C6:1 D6:1 E6:1 C6:1 D6:1 E6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1 F6:1 G6:1
Ob123 [K=B] B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1|B4:1 C5:1 B4:1 B#4:1 C5:1 D5:1 E5:1 C5:1 D5:1 E5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1 F5:1 G5:1
EH F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1|F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1|F4:1 G4:1 F4:1 Gn4:1 G#4:1 A#4:1 B4:1 G#4:1 A#4:1 B4:1 C5:1 D#5:1 C5:1 D#5:1 C5:1 D#5:1 C5:1 D#5:1
Cl1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1|D5:1 E5:1 D5:1 D#5:1 E5:1 F5:1 G5:1 E5:1 F5:1 G5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1 A5:1 B5:1
Cl23 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1
BCl D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1|D4:1 E4:1 D4:1 D#4:1 E4:1 F4:1 G4:1 E4:1 F4:1 G4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1 A4:1 B4:1
Fg123 [F] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'
H1234 C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 G4'|C5' r10 D4':3 D5':1 A4'
H5678 r6 G3':3 G4':1 D4' D4' r4|r6 G3':3 G4':1 D4' D4' r4|r6 C4':3 C5':1 A4' D4' r4
Tp123 r16 D4|E4>:3 C4:1 E4 G4:6^ G4 r2 D4|E4>:3 C4:1 E4 A4:6 D4:6
Tb12 [T] G3>:3 E3:1 G3 B3:6^ B3 r2 F3|G3>:3 E3:1 G3 B3:6^ B3 r2 F3|G3>:3 E3:1 G3 C4:6 F3:6
Tb34 [F] G2>:3 E2:1 G2 B2:6^ B2 r2 F2|G2>:3 E2:1 G2 B2:6^ B2 r2 F2|G2>:3 E2:1 G2 C3:6 F2:6
Tu [F] G1>:3 E1:1 G1 B1:6^ B1 r4|r16 F1|G1>:3 E1:1 G1 C2:6 F1:6
Dr3 r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4|r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r4
Dr1 C5 r16|C5 r16|C5 r16
Pk1 -|-|-
Dr2 -|-|-
Vn1 E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4,F4:4 D4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 B5,F5,D5,B4,F4:4 D4 F6,D6,B5,F5,D5:4 B4|E6,B5,G5,E5,B4:4 G4 C6,G5,E5,C5,G4:4 E4 F6,C6,A5,F5,C5:4 A4
Vn2 B5,G5,E5,B4,G4:4 E4 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4|B5,G5,E5,B4,G4:4 E4 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4|B5,G5,E5,B4,G4:4 E4 G5,E5,C5,G4,E4:4 C4 A5,F5,C5,A4,F4:4 C4
Va E5,B4,G4,E4:4 B3 D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3|E5,B4,G4,E4:4 B3 D5,B4,F4,D4,B3:4 F3 D5,B4,F4,D4,B3:4 F3|E5,B4,G4,E4:4 B3 E5,C5,G4,E4,C4:4 G3 C5,A4,F4,C4,A3:4 F3
Vc [F] r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 B2':3 B3':1 F3' F3':3 F4':1 B3'|r6 E2':3 E4':1 C4' F3':3 F4':1 C4'
Cb [F] G2>:3 E2:1 G2 B2:6^ B2 r2 F3|G3>:3 E3:1 G3 B3:6^ B3 r2 F2|G2>:3 E2:1 G2 C3:6 F2:6
@42 141
Pc12 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5,G5,A5:2|[K=D] B5 r16|-
Fl12 F6~G6:6 F6:1 G6:1 F6:1 E6:1 D6:1 C6:1 B5:1 C6:1 D6:1 E6:1 F6,E#6,F6:2|[K=D] D#6+G6 r16|-
Ob123 F5~G5:6 F5:1 G5:1 F5:1 E5:1 D5:1 C5:1 B4:1 C5:1 D5:1 E5:1 F5,E#5,F5:2|[K=D] {f} D#5+G5:12^ D#5+G5:4 D#5+G5:1 D#5+G5:1|D#5+G5:12^ D#5+G5:4 D#5+G5:1 D#5+G5:1
EH C5~D#5:6 C5:1 D#5:1 C5:1 B4:1 A#4:1 G4:1 F4:1 G4:1 A#4:1 B4:1 C5,B#4,C5:2|{f} Dn5:12^ Dn5:4 Dn5:1 Dn5:1|Dn5:12^ Dn5:4 Dn5:1 Dn5:1
Cl1 A5~B5:6 A5:1 B5:1 A5:1 G5:1 F5:1 E5:1 D5:1 E5:1 F5:1 G5:1 A5,G#5,A5:2|[K=F] {f} B5:12^ B5:4 B5:1 B5:1|B5:12^ B5:4 B5:1 B5:1
Cl23 A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4:1 D5:1|[K=F] {f} F#5:12^ F#5:4 F#5:1 F#5:1|F#5:12^ F#5:4 F#5:1 F#5:1
BCl A4~B4:6 A4:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 E4:1 F4:1 G4:1 A4,G#4,A4:2|[K=F] {f} F#4:12^ F#4:4 F#4:1 F#4:1|F#4:12^ F#4:4 F#4:1 F#4:1
Fg123 [F] F4' r16|[K=D] {f} B2+B3:6 D#3+D#4:3 B2+B3':1 D#3+D#4' G3+G4>:4 G2+G3|B2+B3:6 D#3+D#4:3 B2+B3':1 D#3+D#4' G3+G4>:4 G2+G3
H1234 D5' r16|{f} Eb5+G5:12^ Eb5+G5:4 Eb5+G5:1 Eb5+G5:1|Eb5+G5:12^ Eb5+G5:4 Eb5+G5:1 Eb5+G5:1
H5678 G3+G4 r16|{f} G4+B4:12^ G4+B4:4 G4+B4:1 G4+B4:1|G4+B4:12^ G4+B4:4 G4+B4:1 G4+B4:1
Tp1 G4:3 D4:1 G4 B4:3 G4:1 B4 D5:3 B4:1 D5|G5 r16|-
Tp23 G4:3 D4:1 G4 B4:3 G4:1 B4 D5:3 B4:1 D5|G4 r8 {f} G3+G4:1 G3+G4:1 G3+G4 r2 G3+G4:1 G3+G4:1|G3+G4 r8 G3+G4:1 G3+G4:1 G3+G4 r2 G3+G4:1 G3+G4:1
Tb12 [T] B3:3 F3:1 B3 D4:3 B3:1 D4 F4:3 D4:1 F4|[K=D] B3 r16|-
Tb34 [F] B2:3 F2:1 B2 D3:3 B2:1 D3 F3:3 D3:1 F3|[K=D] B3 r16|-
Tu [F] B1:3 F1:1 B1 D2:3 B1:1 D2 F2:3 D2:1 F2|[K=D] B2 r16|-
Dr3 r4 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2 C5 r2 C5,C5,C5,C5:2|C5 r16|-
Dr1 C5 r16|C5 r16|-
Pk1 r4 B2,B2,B2:2 B2 r2 B2,B2,B2:2 B2 r2 B2,B2,B2:2|B2 r16|-
Dr2 C5%:18^|C5%:18^|C5%:18^
Vn1 B5,F5,D5,B4,F4:4 D4 D6,B5,F5,D5,B4:4 F4 F6,D6,B5,F5,D5:4 B4|[K=D] B6 r16|-
Vn2 F5,D5,B4,F4,D4:4 B3 B5,F5,D5,B4,F4:4 D4 B5,F5,D5,B4,F4:4 D4|[K=D] G3+G4+B4+D#5+B5 r16|-
Va D5,B4,F4,D4,B3:4 F3 F5,D5,B4,F4,D4:4 B3 D5,B4,F4,D4,B3:4 F3|[K=D] {f} B3:6 D#4:3 B3':1 D#4' G4>:4 G3|B3:6 D#4:3 B3':1 D#4' G4>:4 G3
Vc [F] B2+F3+D4 r16|[K=D] {f} B3:6 D#4:3 B3':1 D#4' G4>:4 G3|B3:6 D#4:3 B3':1 D#4' G4>:4 G3
Cb [F] B2:3 F2:1 B2 D3:3 B2:1 D3 F3:3 D3:1 F3|[K=D] {f} B3:6 D#4:3 B3':1 D#4' G4>:4 G3|B3:6 D#4:3 B3':1 D#4' G4>:4 G3
@43 144
Fl12 -|{f} Cn6 B5 Bb5 A5 G#5 Gn5 F#5 Fn5 E5|Fn5 r16|-
Ob1 [K=D] E5+G#5 r16|{f} Cn6 B5 Bb5 A5 G#5 Gn5 F#5 Fn5 E5|Fn5:6 Cn5:6^ Cn5:4 Cn5:1 Cn5:1|Fn5:6 Cn5:6^ Cn5:4 E5:1 E5:1
Ob3 [K=D] G#5 r16|{f} E5+Gn5 D#5+F#5 Dn5+Fn5 C#5+E5 B#4+D#5 Bn4+Dn5 A#4+C#5 An4+Cn5 G#4+B4|A4+Cn5:6 Gn4+E5:6^ Gn4+E5:4 Gn4+E5:1 Gn4+E5:1|A4+Cn5:6 G4+E5:6^ G4+E5:4 G4+Cn5:1 G4+Cn5:1
EH D#5 r16|{f} Dn5 C#5 Cn5 B4 A#4 An4 G#4 Gn4 F#4|Gn4:6 Dn5:6^ Dn5:4 Dn5:1 Dn5:1|Cn5:6 D5:6^ D5:4 D5:1 D5:1
Cl1 Bn5 r16|{f} Eb6 D6 Db6 C6 Bn5 Bb5 A5 Ab5 G5|Ab5:6 Eb5:6^ Eb5:4 Eb5:1 Eb5:1|Ab5:6 Eb5:6^ Eb5:4 G5:1 G5:1
Cl23 G5 r16|{f} G5+Bb5 F#5+A5 Fn5+Ab5 E5+G5 D#5+F#5 Dn5+Fn5 C#5+E5 Cn5+Eb5 Bn4+Dn5|C5+Eb5:6 Eb5+G5:6^ Eb5+G5:4 Eb5+G5:1 Eb5+G5:1|C5+Eb5:6 Eb5+G5:6^ Eb5+G5:4 Eb5+G5:1 Eb5+G5:1
BCl G4 r16|{f} G4 F#4 Fn4 E4 D#4 Dn4 C#4 Cn4 Bn3|Cn4:6 Eb4:6^ Eb4:4 Eb4:1 Eb4:1|C4:6 Eb4:6^ Eb4:4 Eb4:1 Eb4:1
Fg12 [F] [K=D] E3 r16|[T] {f} E4+Gn4 D#4+F#4 Dn4+Fn4 C#4+E4 B#3+D#4 Bn3+Dn4 A#3+C#4 An3+Cn4 G#3+B3|A3:6 [F] Cn3+Cn4:3 G2+G3':1 Cn3+Cn4' E3+E4>:4 E2+E3|A2+A3:6 Cn3+Cn4:3 G2+G3':1 Cn3+Cn4' E3+E4>:4 E2+E3
Fg3 [F] [K=D] E2 r16|-|{f} A2:6 Cn3:3 G2':1 Cn3' E3>:4 E2|A2:6 Cn3:3 G2':1 Cn3' E3>:4 E2
H1256 C5+G5 r16|-|{f} Ab4+F5:6 C5+Eb5:6^ C5+Eb5:4 C5+Eb5:1 C5+Eb5:1|Ab4+F5:6 C5+Eb5:6^ C5+Eb5:4 C5+Eb5:1 C5+Eb5:1
H3478 G4+En5 r16|-|{f} F4+Db5:6 Ab4+C5:6^ Ab4+C5:4 Ab4+C5:1 Ab4+C5:1|F4+Db5:6 Ab4+C5:6^ Ab4+C5:4 Ab4+C5:1 Ab4+C5:1
Tp1 {f} C5:12^ C5:4 C5:1 C5:1|C5:12^ C5:6|-|-
Tp23 C4+C5 r16|-|r10 C4+C5:1 C4+C5:1 C4+C5 r2 C4+C5:1 C4+C5:1|F4 r8 C4+C5:1 C4+C5:1 C4+C5 r2 C4+C5:1 C4+C5:1
Tb12 [T] {f} E3+E4:12^ E3+E4:4 E3+E4:1 E3+E4:1|E3+E4:12^ E3+E4:6|-|-
Tb34 [F] r16 [T] {f} E3+E4:1 E3+E4:1|E3+E4:12^ E3+E4:6|-|-
Tu [F] {f} E2:12^ E2:4 E2:1 E2:1|E2:12^ E2:6|-|-
Dr1 -|C5 r16|-|-
Pk1 -|E3%:18|-|-
Pk2 -|-|r4 {f} C3,C3,C3:2 C3:4 r8|r4 C3,C3,C3:2 C3:4 r8
Dr2 C5%:18^|C5 r16|C5%:18^|C5%:18^
Vn1 {f} Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1 Cn6':1 B5':1|Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F#5:1 F#5:1 Fn5:1 Fn5:1 E5:1 E5:1|Fn5 r16|-
Vn2 {f} E5~G#5:18|Gn5:1 Gn5:1 F#5:1 F#5:1 Fn5:1 Fn5:1 E5:1 E5:1 Eb5:1 Eb5:1 D5:1 D5:1 C#5:1 C#5:1 Cn5:1 Cn5:1 B4:1 B4:1|Fn4+Cn5 r16|-
Va {f} G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1 G#4':1 B4':1|E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C#5:1 C#5:1 Cn5:1 Cn5:1 B4:1 B4:1 A#4:1 A#4:1 An4:1 An4:1 G#4:1 G#4:1|A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3|A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3
&Va -|-|A4 r16|-
Vc [F] E3 r16|[T] E4+Gn4:1 E4+Gn4:1 D#4+F#4:1 D#4+F#4:1 Dn4+Fn4:1 Dn4+Fn4:1 C#4+E4:1 C#4+E4:1 B#3+D#4:1 B#3+D#4:1 Bn3+Dn4:1 Bn3+Dn4:1 A#3+C#4:1 A#3+C#4:1 An3+Cn4:1 An3+Cn4:1 G#3+B3:1 G#3+B3:1|[F] A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3|A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3
Cb [F] E3 r14 B3,A3,G#3,F#3:2|E3 r16|A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3|A3:6 Cn4:3 G3':1 Cn4' E4>:4 E3
@44 148
Pc12 [K=D] -|-|r12 (G5)B5:4 r2|r12 (G5)B5:4 r2|r12 (G5+Cn6)Cn6+E6:4 r2
Fl12 -|D6 C#6 Cn6 B5 Bb5 A5 G#5 Gn5 F#5|G5 r10 (G5)B5:4 r2|r12 (G5+B5)B5+D#6:4 r2|r12 (Gn5+Cn6)Cn6+E6:4 r2
Ob1 C#5 r16|D6 C#6 Cn6 B5 Bb5 A5 G#5 Gn5 F#5|G5:12 (D#5)G5:4 G5:1 G5:1|G5:12 (D#5)G5:4 G5:1 G5:1|G5:12 (E5)G5:4 G5:1 G5:1
Ob23 [K=D] F#4+A#4 r16|F#5+An5 E#5+G#5 En5+Gn5 D#5+F#5 Dn5+Fn5 C#5+E5 B#4+D#5 Bn4+Dn5 A#4+C#5|B4+D#5:12 (G4+B4)B4+D#5:4 B4+D#5:1 B4+D#5:1|B4+D#5:12 (G4+B4)B4+D#5:4 B4+D#5:1 B4+D#5:1|Cn5+E5:12 (G4+Cn5)Cn5+E5:4 Cn5+E5:1 Cn5+E5:1
EH C#5 r16|En5 D#5 Dn5 C#5 Cn5 B4 A#4 An4 G#4|A#4:12 (A#4)D5:4 D5:1 D5:1|A#4:12 (A#4)D5:4 D5:1 D5:1|B4:12 (B4)D5:4 D5:1 D5:1
Cl1 En5 r16|F6 E6 Eb6 D6 Db6 C6 Bn5 Bb5 A5|B5:12 (F#5)B5:4 B5:1 B5:1|B5:12 (F#5)B5:4 B5:1 B5:1|B5:12 (G5)B5:4 B5:1 B5:1
Cl23 C#5+En5 r16|An5+C6 G#5+Bn5 Gn5+Bb5 F#5+A5 Fn5+Ab5 E5+G5 D#5+F#5 Dn5+Fn5 C#5+E5|D5+F#5:12 (Bb4+D5)D5+F#5:4 D5+F#5:1 D5+F#5:1|D5+F#5:12 (Bb4+D5)D5+F#5:4 D5+F#5:1 D5+F#5:1|Eb5+G5:12 (Bb4+Eb5)Eb5+G5:4 Eb5+G5:1 Eb5+G5:1
BCl C#4 r16|A4 G#4 Gn4 F#4 Fn4 E4 Eb4 D4 C#4|D4:12 (D4)F#4:4 F#4:1 F#4:1|D4:12 (D4)F#4:4 F#4:1 F#4:1|Eb4:12 (Eb4)G4:4 G4:1 G4:1
Fg12 [F] F#2+F#3 r16|[T] F#4+An4 E#4+G#4 En4+Gn4 D#4+F#4 Dn4+Fn4 C#4+E4 B#3+D#4 Bn3+Dn4 A#3+C#4|B3:6 D#3+D#4:3 B2+B3':1 D#3+D#4' G3+G4>:4 G2+G3|[F] B2+B3:6 D#3+D#4:3 B2+B3':1 D#3+D#4' G3+G4>:4 G2+G3|[T] Cn3+Cn4:6 E3+E4:3 Cn3+Cn4':1 E3+E4' G3+G4>:4 G2+G3
Fg3 [F] F#2 r16|-|B2:6 D#3:3 B2':1 D#3' G3>:4 G2|B2:6 D#3:3 B2':1 D#3' G3>:4 G2|Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2
H1256 A4+D5 r16|-|G4+Eb5:12^ G4+Eb5:4 G4+Eb5:1 G4+Eb5:1|G4+Eb5:12^ G4+Eb5:4 G4+Eb5:1 G4+Eb5:1|Ab4+Eb5:12^ Ab4+Eb5:4 Ab4+Eb5:1 Ab4+Eb5:1
H3478 D4+D5 r16|-|Eb4+B4:12^ Eb4+B4:4 Eb4+B4:1 Eb4+B4:1|Eb4+B4:12^ Eb4+B4:4 Eb4+B4:1 Eb4+B4:1|C4+C5:12^ C4+C5:4 C4+C5:1 C4+C5:1
Tp1 D5:12^ D5:4 D5:1 D5:1|D5:12^ D5:6|-|-|-
Tp23 D4 r16|-|r10 G3+G4:1 G3+G4:1 G3+G4 r2 G3+G4:1 G3+G4:1|G3+G4 r8 G3+G4:1 G3+G4:1 G3+G4 r2 G3+G4:1 G3+G4:1|C4+C5 r8 C4+C5:1 C4+C5:1 C4+C5 r2 C4+C5:1 C4+C5:1
Tb12 [T] F#3+F#4:12^ F#3+F#4:4 F#3+F#4:1 F#3+F#4:1|F#3+F#4:12^ F#3+F#4:6|-|-|Cn4:6 E4:3 Cn4:1 E4 G4:4 G3
Tb34 [T] r16 F#3+F#4:1 F#3+F#4:1|F#3+F#4:12^ F#3+F#4:6|-|-|[F] Cn3:6 E3:3 Cn3:1 E3 G3:4 G2
Tu [F] F#2:12^ F#2:4 F#2:1 F#2:1|F#2:12^ F#2:6|-|-|-
Dr1 -|C5 r16|-|-|-
Pk1 -|-|r4 B2,B2,B2:2 B2 r2 B2,B2,B2:2 B2 r4|r4 B2,B2,B2:2 B2 r2 B2,B2,B2:2 B2 r4|-
Pk2 -|F#2%:18|-|-|r4 C3,C3,C3:2 C3 r2 C3,C3,C3:2 C3 r4
Dr2 C5%:18^|C5 r16|C5%:18^|C5%:18^|C5%:18^
Vn1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1 D6':1 C#6':1|D6:1 D6:1 C#6:1 C#6:1 Cn6:1 Cn6:1 B5:1 B5:1 Bb5:1 Bb5:1 A5:1 A5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F#5:1 F#5:1|G5 D#5:3 G4:1 B4:6 D#4 r4|G5 D#5:3 G4:1 B4:6 D#4 r4|G5 E5:3 G4:1 Cn5:6 E4 r4
Vn2 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1 F#5':1 A#5':1|An5:1 An5:1 G#5:1 G#5:1 Gn5:1 Gn5:1 F#5:1 F#5:1 Fn5:1 Fn5:1 E5:1 E5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C#5:1 C#5:1|G3+G4+D#5 r10 B4 G4:3 B3:1|D#4:6 G3 r4 B4 G4:3 B3:1|E4:6 G3 r4 Cn5 G4:3 Cn4:1
Va A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1 A#4':1 C#5':1|F#5:1 F#5:1 E#5:1 E#5:1 En5:1 En5:1 D#5:1 D#5:1 Dn5:1 Dn5:1 C#5:1 C#5:1 B#4:1 B#4:1 Bn4:1 Bn4:1 A#4:1 A#4:1|G3+D#4+B4 r10 B4 G4:3 B3:1|D#4:6 G3 r4 B4 G4:3 B3:1|E4:6 G3 r4 Cn5 G4:3 Cn4:1
Vc [F] F#3 r16|[T] F#4+An4:1 F#4+An4:1 E#4+G#4:1 E#4+G#4:1 En4+Gn4:1 En4+Gn4:1 D#4+F#4:1 D#4+F#4:1 Dn4+Fn4:1 Dn4+Fn4:1 C#4+E4:1 C#4+E4:1 B#3+D#4:1 B#3+D#4:1 Bn3+Dn4:1 Bn3+Dn4:1 A#3+C#4:1 A#3+C#4:1|[F] B2:6 D#3:3 B2':1 D#3' G3>:4 G2|B2:6 D#3:3 B2':1 D#3' G3>:4 G2|Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2
Cb [F] F#3 r14 C#4,B3,A#3,G#3:2|F#3 r16|B2:6 D#3:3 B2':1 D#3' G3>:4 G2|B2:6 D#3:3 B2':1 D#3' G3>:4 G2|Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2
@45 153
Pc12 r12 {f} (G5+Cn6)Cn6+E6:4 r2|-|r16 F5,G#5,A#5:2
Fl12 r12 {f} (G5+Cn6)Cn6+E6:4 r2|-|{pf} C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1 C#6+G6:1 A#5+F#6:1
Ob123 [K=D] {f} Cn5+E5+G5:12 (G4+Cn5+E5)Cn5+E5+G5:4 Cn5+E5+G5:1 Cn5+E5+G5:1|A#4+C#5 r16|{pf} C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1 C#5+E5+G5:1 A#4+C#5+F#5:1
&Ob1 -|G5~F#5:18|-
EH {f} B4:12 (B4)D5:4 D5:1 D5:1|E#5 r16|{pf} E#5~G#5:18
Cl123 [K=F] {f} Eb5+G5+Bb5:12 (Bb4+Eb5+G5)Eb5+G5+Bb5:4 Eb5+G5+Bb5:1 Eb5+G5+Bb5:1|G5 r16|{pf} E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1 E5+G5+Bb5:1 C#5+E5+A5:1
&Cl23 -|En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1 En5+G5:1 C#5+En5:1|-
BCl {f} Eb4:12 (Eb4)G4:4 G4:1 G4:1|En4 r16|{pf} G4~A4:18
Fg12 [T] Cn3+Cn4:6 E3+E4:3 Cn3+Cn4':1 E3+E4' G3+G4:4 G2+G3|{f} C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1|{pf} C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1 C#4+E4:1 A#3+C#4:1
Fg3 [F] Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2|{f} F#2:12^ F#2:6^|{pf} F#2:12^ F#2:6
H1256 {f} Ab4+Eb5:12^ Ab4+Eb5:4 Ab4+Eb5:1 Ab4+Eb5:1|{pf} An4+F#5:12^ A4+F#5:6^|A4+F#5:12^ A4+F#5:6
H3478 {f} C4+C5:12^ C4+C5:4 C4+C5:1 C4+C5:1|{pf} D4+C5:12^ D4+C5:6^|D4+C5:12^ D4+C5:6
Tp1 -|{f} D4:12^ D4:4 D4:1 D4:1|{pf} D4:12^ D4:4 r2
Tp23 C4+C5 r8 C4+C5:1 C4+C5:1 C4+C5 r2 C4+C5:1 C4+C5:1|C4+C5 r16|-
Tb12 [T] Cn4:6 E4:3 Cn4:1 E4 G4>:4 G3|{pf} F#3:12^ F#3:4 F#3:1 F#3:1|F#3:12^ F#3:4 r2
Tb34 [F] Cn3:6 E3:3 Cn3:1 E3 G3>:4 G2|F#2 r16|-
Tu [F] -|{f} F#2:12^ F#2:4 F#2:1 F#2:1|{pf} F#2:12^ F#2:4 r2
Dr1 -|-|-
Pk1 -|-|-
Pk2 r4 C3,C3,C3:2 C3 r2 C3,C3,C3:2 C3 r4|{p} {cr} F#2%:18^|F#2%:18^
Dr2 C5%:18^|{p} {cr} C5%:18^|C5%:18^
Vn1 G5 E5:3 G4:1 Cn5:6 E4 r4|{f} G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1|{pf} G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1 G6':1 F#6':1
Vn2 E4:6 G3:1 G3:1 Cn4:1 Cn4:1 E4:1 E4:1 G4:1 G4:1 Cn5:1 Cn5:1 E5:1 E5:1|{f} A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1|{pf} A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1 A#5':1 C#6':1
Va E4:6 E3:1 E3:1 G3:1 G3:1 Cn4:1 Cn4:1 E4:1 E4:1 G4:1 G4:1 Cn5:1 Cn5:1|{f} C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1|{pf} C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1 C#5':1 E5':1
Vc [F] Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2|F#2 r16|-
Cb [F] Cn3:6 E3:3 Cn3':1 E3' G3>:4 G2|F#2 r16|r16 {ff} F#3,E3,D#3,C#3:2
@46 156
Pc12 [K=B] {ff} B5~C6:18|B5~C6:16 A5,B5,C6:2|B5 r16|-|-
Fl12 [K=B] {ff} D6+F6:6^ D6+F6 E6 D6 C6 B5 A5|B5~C6:16 A5,B5,C6:2|{ff} B5:12^ B5:6^|B5 r16|-
Ob12 [K=B] {ff} F5+B5:6^ F5+B5 E5+C6 D5+B5 C5+A5 B4+G5 A4+F5|E5 D5 C5 B4 A4 G4 F4 E4 D4|{ff} F5+B5:12^ F5+B5:6^|F5+B5 r16|-
Ob3 [K=B] {ff} D5:6^ D5 C5 B4 A4 G4 F4|G5 F5 E5 D5 C5 B4 A4 G4 F4|{ff} D5:12^ D5:6^|D5 r16|-
EH {ff} F5:12^ F5:4 E#5|D#5 C5 B4 A#4 G4 F4 E#4 D#4 C4|{ff} C5:12^ C5:6^|C5 r16|-
Cl123 [K=D] {ff} F5+A5+D6:6^ F5+A5+D6 E5+G5 D5+F5 C5+E5 B4+D5 A4+C5|G4+B4 F4+A4 E4+G4 D4+F4 C4+E4 B3+D4 A3+C4 G3+B3 F3+A3|{ff} D5+F5+A5:12^ D5+F5+A5:6^|D5+F5+A5 r16|-
BCl [K=D] [G] {ff} F4:6 F5 E5 D5 C5 B4 A4|G4 F4 E4 [F] D4 C4 B3 A3 G3 F3|{ff} A3:12^ A3:6^|A3 r16|-
Fg12 [T] [K=B] {ff} D4+F4:12^ D4+F4 r4|E4 D4 C4 B3 A3 G3 F3 E3 D3|[F] {ff} B2+F3:12^ B2+F3:6^|B2+F3:12^ B2+F3 r4|-
&Fg2 -|[T] r16 {ff} B2|[F] -|-|-
Fg3 [F] [K=B] B2 r16|r16 {ff} B1|B1:12^ B1:6^|B1:12^ B1 r4|-
H1256 B4+G5 r16|r16 {ff} G4+D5|B4+G5:12^ B4+G5:6^|B4+G5:12^ B4+G5 r4|-
H3478 G4+B4 r16|r16 {ff} G3+B4|G4+D5:12^ G4+D5:6^|G4+D5:12^ G4+D5 r4|-
Tp1 {ff} D5:12^ D5:6^|D5:12^ D5:6^|D5 r16|-|-
Tp23 {ff} G4+B4:12^ G4+B4:6^|G4+B4:12^ G4+B4:6^|G4+B4 r16|-|-
Tb12 [T] [K=B] {ff} D4+F4:12^ D4+F4:6^|D4+F4:12^ D4+F4:6^|D4+F4 r16|-|-
Tb34 [F] [K=B] {ff} B2+B3:12^ B2+B3:6^|B2+B3:12^ B2+B3:6^|B2+B3 r16|-|-
Tu [F] [K=B] {ff} B1:12^ B1:6^|B1:12^ B1:6^|B1 r16|-|-
Dr1 {ff} C5:4 r14|-|-|-|-
Pk1 {ff} B2%:18^|B2%:18^|B2%:18^|{dim} B2%:18|-
Dr2 C5:4 r14|-|-|-|{p} {cr} C5%:18^
Vn1 [K=B] {ff} B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 B6:1 A6:1 A6:1 G6:1 G6:1 F6:1 F6:1 E6:1 E6:1 D6:1 D6:1|C6:1 C6:1 B5:1 B5:1 A5:1 A5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:1 C5:1 B4:1 B4:1|{ff} D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 B5:1 B5:1 A5:1 A5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1|C5:1 C5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 B3:1 B3:1|{ff} B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1
Vn2 [K=B] {ff} D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 D5+B5:1 B5:1 B5:1 A5:1 A5:1 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1|C5:1 C5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 B3:1 B3:1|{ff} B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 B4+F5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:1 C5:1 B4:1 B4:1 A4:1 A4:1|G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 B3:1 B3:1|{ff} B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1
Va [K=B] {ff} F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:1 C5:1 B4:1 B4:1 A4:1 A4:1|G4:1 G4:1 F4:1 F4:1 E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1|{ff} F4+D5:1 F4+D5:1 F4+D5:1 F4+D5:1 F4+D5:1 F4+D5:1 D5:1 D5:1 C5:1 C5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1|E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1 E3:1 E3:1 F3:1 F3:1|{ff} B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1
Vc [T] [K=B] {ff} B4:1 B4:1 B4:1 B4:1 B4:1 B4:1 D5:1 D5:1 C5:1 C5:1 B4:1 B4:1 A4:1 A4:1 G4:1 G4:1 F4:1 F4:1|E4:1 E4:1 D4:1 D4:1 C4:1 C4:1 [F] B3:1 B3:1 A3:1 A3:1 G3:1 G3:1 F3:1 F3:1 E3:1 E3:1 D3:1 D3:1|{ff} B2 B2 B2 B2 B2 B2 B2 B2 B2|B2 r16|{ff} B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1
Cb [F] [K=B] {ff} B2 B2 B2 B2 B2 B2 B2 B2 B2|B2 B2 B2 B2 B2 B2 B2 B2 B2|{ff} B2 B2 B2 B2 B2 B2 B2 B2 B2|B2 r16|{ff} B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1
@47 161
Pc12 -|-|-|{ff} B4+B5 r16
Fl12 -|-|-|{ff} D6+F6 r16
Ob123 [K=B] -|-|-|{ff} D5+F5+B5 r16
EH -|-|-|{ff} F5 r16
Cl123 -|-|-|{ff} D5+F5+A5 r16
BCl [F] -|-|-|{ff} D3 r16
Fg12 [F] -|-|-|{ff} D3+F3 r16
Fg3 [F] -|-|-|{ff} B2 r16
H1256 -|-|-|{ff} B4+G5 r16
H3478 -|-|-|{ff} G4+D5 r16
Tp12 -|-|-|{ff} G4+B4 r16
Tp3 -|-|-|{ff} D4 r16
Tb12 [T] -|-|-|{ff} B3+D4 r16
Tb34 [F] -|-|-|{ff} B2+F3 r16
Tu [F] -|-|-|{ff} B1 r16
Dr1 -|-|-|{ff} C5 r16
Pk1 -|-|-|{ff} B2 r16
Dr2 {cr} C5%:18^|{pf} C5%:18^|C5%:18^|{ff} C5 r16
Vn1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1|Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1|Gn3:1 G#3:1 An3:1 A#3:1 B3:1 C4:1 D4:1 E4:1 F#4:1 G#4:1 A#4:1 B4:1 C5:1 D5:1 E5:1 F#5:1 G#5:1 A#5:1|{ff} B5 r16
Vn2 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1|Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1|Gn3:1 G#3:1 An3:1 A#3:1 B3:1 C4:1 D4:1 E4:1 F#4:1 G#4:1 A#4:1 B4:1 C5:1 D5:1 E5:1 F#5:1 G#5:1 A#5:1|{ff} B5 r16
Va Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 B3:1 B3:1 A#3:1 A#3:1 An3:1 An3:1|Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1 Gn3:1 Gn3:1 Gn3:1 G#3:1 G#3:1 G#3:1|Gn3:1 G#3:1 An3:1 A#3:1 B3:1 C4:1 D3:1 E3:1 F#3:1 G#3:1 A#3:1 B3:1 C4:1 D4:1 E4:1 F#4:1 G#4:1 A#4:1|{ff} B4 r16
Vc [F] Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1|Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1|Gn2:1 G#2:1 An2:1 A#2:1 B2:1 C3:1 D3:1 E3:1 F#3:1 G#3:1 A#3:1 B3:1 C3:1 D3:1 E3:1 F#3:1 G#3:1 A#3:1|{ff} B3 r16
Cb [F] Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 B2:1 B2:1 A#2:1 A#2:1 An2:1 An2:1|Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1 Gn2:1 Gn2:1 Gn2:1 G#2:1 G#2:1 G#2:1|Gn2:1 G#2:1 An2:1 A#2:1 B2:1 C3:1 D3:1 E3:1 F#3:1 G#3:1 A#3:1 B3:1 C4 r4|{ff} B2 r16
'''
