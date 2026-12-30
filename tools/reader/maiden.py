# バダジェフスカ 乙女の祈り Op.4: 印刷譜(IMSLP #12042 サンクトペテルブルク版)を見て書き起こし。#171815(アメリカ版)と見比べた
import sys; from piano import *
x9=lambda n:' '.join([n+"'"]*9); x8=lambda n:' '.join([n+"'"]*8); up10='Bb4:1/10 D5 F5 Ab5 Bb5 D6 F6 Ab6 Bb6 D7'
R={1:'oEb5 g(oEb5)oD5 g(oD5)oC5 g(oC5)oBb4',2:'g(oBb4)oAb4 g(oAb4)oG4 g(oG4)oF4 g(oF4)oEb4',3:'C5+Eb5+Ab5+C6:1/2^ r:7/2',4:'Ab4+D5+F5+Bb5:4',
5:'r:1/3 oBb4 oEb5 oG5 oBb5 oEb6 oG6:3/2 oF6:1/2',6:'oF6:3/4 oEb6:1/4 oEb6:1/3 oD6 oC6 oC6:1 r',7:'r:1/3 oD4 oF4 oBb4 oD5 oF5 oD6:3/2 oC6:1/2',8:'oC6:3/4 oBb5:1/4 oBb5:1/3 oAb5 oG5 oG5:1 r',
11:'r:1/3 oD4 oF4 oAb4 oD5 oF5 r oG4 oBb4 oEb5 oG5 oBb5',12:'Bb5:2T(C6)a(A5,Bb5,G6,F6) Eb6:1 r',
13:'r:1/4 Bb4 G4 Bb4 Eb5:1/6 G5 Bb5 Eb6:1/8 G6 Bb6 Eb7 G7:3/2 F7:1/2',14:'Eb7:2T(F7) g(D7)C7:1 r',15:'r:1/4 F4 D4 F4 Ab4:1/10 Bb4 D5 F5 Ab5 Bb5 D6 F6 Ab6 Bb6 D7:3/2 C7:1/2',16:'Bb6:2T(C7) g(Ab6)G6:1 r',
19:f'r:1/4 D4 F4 Ab4 {up10} r:1/4 G4 Bb4 Eb5 G5:1/7 Bb5 Eb6 G6 Bb6 Eb7 G7',20:f'r:1/4 D4 F4 Ab4 {up10} g(Eb6)Eb7:2',21:'r:1/2 Bb4:1/2t(C5,A4) G5:3/4 F5:1/4 Eb5:1 r',
22:'r:1/2 Bb3 G3 Bb3 G4:3/2 F4:1/2',23:'F4:3/4 Eb4:1/4 Eb4:1/3 D4 C4 C4:2',24:'r:1/2 D3 F3 Ab3 D4:3/2 C4:1/2',25:'C4:3/4 Bb3:1/4 Bb3:1/3 Ab3 G3 G3:2',28:'r:1/2 D3 F3 D4 r G3 Bb3 Eb4',29:'Bb3:2T(C4)a(A3,Bb3,G4,F4) G3+Bb3+Eb4:1 r',
30:'Bb4:1T(C5) r:1/4 G4:1/8 Bb4 Eb5 G5 Bb5 Eb6 G6:3/2 F6:1/2',31:'Eb6:2T(F6) D6:3/2 C6:1/2',32:'D4:1T(Eb4) r:1/4 F4:3/28 Ab4 Bb4 D5 F5 Ab5 Bb5 D6:3/2 C6:1/2',33:'Bb5:2T(C6)a(A5,Bb5,D6) C6:3/2 Bb5:1/2',
36:'r:1/4 D4 F4 Ab4 Bb4:1/6 D5 F5 Ab5 Bb5 D6 r:1/4 G4 Bb4 Eb5 G5 Bb5 Eb6 G6',39:'r:1/3 oBb4 oEb5 '+x9('oG5'),40:'oAb5:1/3 oG5 oF5 '+x9('oC5'),41:'r:1/3 oF4 oG4 oAb4 '+x8('oD5'),42:'oD5:1/3 oC5 oBb4 '+x9('oG4'),
44:"oG5:1/3 oF5 oG5' oAb5' "+x8('oD6'),45:"oD6:1/3 oC6 oBb5' oF5' oF5' oF5' oF5' oF5' oF5' oF5' oG5' oF5'",46:'Eb5+Eb6:4^'}
c=lambda a,b:f'{a} {b} {b} {b}'; E='Bb3+Eb4+G4'; e='G3+Bb3+Eb4'; A='Ab3+C4+F4'; B='F3+Ab3+Bb3+D4'
L={1:'oEb3 g(oEb3)oD3 g(oD3)oC3 g(oC3)oBb2',2:'g(oBb2)oAb2 g(oAb2)oG2 g(oG2)oF2 g(oF2)oEb2',3:'oAb1:1/2 r:7/2',4:'oBb1:4',5:c('oEb2',E),6:c('oAb2',A),7:c('oBb2',B),8:c('oEb2',E),11:f'oBb2 Bb3+F4 oEb2 {E}',12:'oBb1 Bb3+D4+F4+Ab4 Eb3+Bb3+G4^ r',
13:c('oEb2',E),14:c('oAb2',A),15:c('oBb1',B),16:c('oEb2',E),19:f'oBb1 {B} oEb2 {E}',20:f'oBb1 {B} Eb3+Bb3+G4:2^',21:f'oBb1 {B} Eb3+G3+Bb3+Eb4 r',22:c('oEb2','Bb4+Eb5+G5'),23:c('oAb1','Ab4+C5+F5'),24:c('oBb1','F4+Ab4+Bb4+D5'),25:c('oEb2','Bb4+Eb5+G5'),28:'oBb1 F4+Ab4+Bb4+D5 Eb2 Bb4+Eb5+G5',29:'oBb1:2 oEb1:1 r',
30:c('oEb2',e),31:c('oAb1',A),32:c('oBb1',B),33:c('oEb2',E),36:f'oBb1 {B} oEb2 {e}',39:c('oEb2',e),40:c('oAb1',A),41:c('oBb1',B),42:c('oEb2',e),44:c('oAb2',A),45:c('oBb1',B),46:'Eb3+Bb3+G4:4^'}
for S in (R,L):
    for a,b in ((9,5),(10,6),(17,13),(18,14),(26,22),(27,23),(34,30),(35,31),(37,20),(38,21),(43,39)): S[a]=S[b]
r=lambda a,b:list(range(a,b+1)); order=r(1,4)+r(5,12)*2+r(13,20)+r(13,19)+[21]+r(22,29)*2+r(30,37)+r(30,36)+[38]+r(39,46)
assert len(order)==4+16+16+16+16+8
def ped(b,t): # ペダル: 低音は、和音の変わる所まで残す
    if b in(1,2,3,4,46): return None
    if t==0: return 2 if b in(11,12,19,20,28,29,36,37,21,38) else 3
    if t==2 and b in(11,19,28,36): return 4
dy=[(1,0,84),(2,0,80),(2,3,72),(3,0,82),(4,0,84)]; tp=[(1,0,69),(2,3,60),(3,0,54),(4,0,50),(4,2,40)]
def phrase(i0,base,peak,last): # 8小節のひとまとまり。2小節ごとにふくらんで戻る
    for q in range(0,8,2):
        g=(0,1,2.5,1)[q//2]; dy.extend([(i0+q,0,base+g),(i0+q,2,peak+g),(i0+q+1,1,base+4),(i0+q+1,3.9,base)])
    tp.extend([(i0,0,72),(i0+3,2,69),(i0+4,0,72),(i0+6,0,70),(i0+7,0,last),(i0+7,2,last-10)])
phrase(5,58,72,64); phrase(13,54,68,62); phrase(21,58,74,50); phrase(29,62,78,60); phrase(37,60,68,60); phrase(45,56,64,56); phrase(53,66,80,50); phrase(61,68,84,60)
dy+=[(69,0,68),(70,0,76),(71,0,68),(72,0,72),(73,0,72),(74,0,78),(74,3,92),(75,0,90),(75,3,78),(76,0,74)]; tp+=[(69,0,92),(74,0,94),(75,1,82),(75,2,72),(75,3,60),(76,0,48)]
build(sys.argv[1],'バダジェフスカ 乙女の祈り Op.4',R,L,order,lambda b:Q(4),dy,tp,ped,[[0,8]])
