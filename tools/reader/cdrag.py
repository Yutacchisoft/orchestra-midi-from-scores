# ビゼー カルメン アルカラの竜騎兵（第2幕への間奏曲）: IMSLP #416883（シューダン社、1885年）30〜32ページを見て書き起こし。cdrag.py 出力先.score
import sys
from suite import *
BAR=4; TR={'Cl':(-2,2),'Cb':(-12,0)}
key=lambda b: -2 if b<21 or 52<=b<72 else 1
def st(n,s): # 弦のピチカート: 「/」で小節、1つなら頭だけ、2つなら1拍目と2拍目
    o=[]
    for w in s.split('/'):
        a=w.split(); o.append('%' if a==['%'] else a[0]+' r3' if len(a)==1 else a[0]+' r '+a[1]+' r')
    return rows(n,*o)
S=[('Fl',{**rows(29,'r2 D5+G5 Eb5+A5','(B5)Eb5+A5~ D5+G5 r2'),**rows(33,'r2 A5+D6 Bb5+E6','(F#6)Bb5+E6~ A5+D6 r2'),
  **rows(36,'r2 D5+G5 Eb5+A5','(B5)Eb5+A5~ D5+G5 r2','r2 D5+G5 G5+B5','B5+D6~ D6+G6 C#6+F#6 C#6+E6','D6+A6~ A5+D6 A5+D6 Bb5+E6','(F#6)Bb5+E6~ A5+D6 r2','r2 A5 A5+Bn5','A5+C6~ E5+B5 F#5+A5 F#5+B5','G5~ B4+D5 r2',
   'r2 B5 C#6+E6','(F#6)C#6+E6~ B5+D#6 r2','r2 B5 C#6+E6','(F#6)C#6+E6~ B5+D#6 r2'),**rows(79,'G5:3/2~ D6:1/2~ D6 r','%','G5~ D6 C6 E6','D6:2^ D6 r'),**rows(89,'D6 r D6 r','G5 r3')}),
('Ob',rows(83,'G4:2~ D5 D5','G4 D5 D5 r','G4 {1}D5,E5,D5~ C5 E5','D5:4^','D5:4^','D5:2^ D5 r','D5 r D5 r','G4 r3')),
('Cl',{**rows(29,'r2 A4+C5 G4+D5','G4+D5~ A4+C5 r2'),**rows(33,'r2 E5+G5 D#5+A5','D#5+A5~ E5+G5 r2'),
  **rows(36,'r2 A4+C5 G4+D5','G4+D5~ A4+C5 r2','r2 A4+C5 G4+E5','Gn4+A5~ F4+C6 B4+B5 B3+A5','E4+G#5~ E5+G5 E5+G5 D#5+A5','D#5+A5~ E5+G5 r2','r2 E5+G5 E4+Gn5','B4+F5~ B3+E5 E4+D5 E3+E5','A3+C5~ A4+E5 r2',
   'r2 F5+A5 B#4+A5','B#4+A5~ C5+G5 r2','r2 F5+A5 B#4+A5','B#4+A5~ C5+G5 r2'),
  **rows(52,'A4:3/2~ E5:1/2~ E5 r','%','A4~ E5 D5 F5','E5:2^ E5 r','A4:2~ E5 E5','A4 E5 E5 r','A4 {1}E5,F5,E5~ D5 F5','E5:2^ E5 r','E5:3/2~ D5:1/2~ E5 F5','G5~ A5 G5 F5','E5 D5 C5 B4','A4:2^ A4 r','G#4~ B4 E5 G#5','F#5:4T^','F#5:4','E5:2^ E5 r','(E5)A5 r E5 r',
   '(E5)Gn5 F#5 D5 r','(D5)G5 D5 Fn5 E5','C5:4~','C#5 B4 C5 D5','C5~ B4 C5 D5','E5:2~ (G5)F5:3/2~ E5:1/2~','E5 r F5:3/2~ G5:1/2~','A5 r A4 r','F5:2^ F5 r','G5:4T','A5 r3'),**rows(86,'A3 {1}E4,F4,E4~ D4 F4','E4:4^','E4:2^ E4 r','E4+E5 r E4+E5 r','A3+A4 r3')}),
('Fg',{**rows(1,'G3:3/2~ D4:1/2~ D4 r','%','G3~ D4 C4 Eb4','D4:2^ D4 r','G3:2~ D4 D4','G3 D4 D4 r','G3 {1}D4,Eb4,D4~ C4 Eb4','D4:2^ D4 r','D4:3/2~ C4:1/2~ D4 Eb4','F4~ G4 F4 Eb4','D4 C4 Bb3 A3','G3:2^ G3 r','F#3~ A3 D4 F#4','En4:4T^','En4:4','D4:2^ D4 r',
   '(D4)G4 r D4 r','(D4)Fn4 En4 Cn4 r','(C4)F4 C4 Eb4 D4','Bb3:4~','B3 A3 B3 C4','B3~ A3 B3 C4','D4:2~ (F4)E4:3/2~ D4:1/2~','D4 r E4:3/2~ F4:1/2~','G4 r G3 r','E4:2^ E4 r','D4~ C4 B3 A3','G3 r3'),
  **rows(52,'G4 F#4 Fn4 En4','Eb4 D4 C#4 Cn4','Bn3 Bb3 A3 C4','Bb3 G3 F#3 A3','G3 F#3 Fn3 En3','Eb3 D3 C#3 Cn3','Bn2 Bb2 A2 C3','Bb2 D3 G3 A3','Bb3 D4 F4 Bb4','A4 Bb4 A4 G4','F4 Eb4 D4 F4','Eb4 D4 Eb4 C#4','D4 A3 F#3 D3','G3 F#3 G3 En3','A3 G#3 A3 A2','D3 F#3 A3 D4','C#4 Bn3 A3 Bn3',
   'C4 G3 C3 C4','Bb3 A3 G3 A3','Bb3 Bn3 C4 C#4','D4 Cn4 D4 E4','D4 C4 B3 A3','G3 F3 E3 F3','G3 B3 F3 B3','E3 G3 D3 G3','C3 B2 C3 A2','D3 r3'),**rows(87,'G2 {1}D3,E3,D3~ C3 E3','D3:2^ D3 r','D3+D4 r D3+D4 r','G2+G3 r3')}),
('Vn1',{**st(1,'D4/%/D4 C4/D4/D4/%/D4 C4/D4/D4/C4/D4 G4/D4+Bb4/D4+A4/D4+Bn4/C#5 G4/D5/Bn3/C4/A3 Bb3/G3/B3/%/B3 C4/B3 B3/%/E4 A4/D4'),**rows(28,'G4 r G4 A4','(B4)A4~ G4 r2','r2 G4 B4','D5~ G5 F#5 E5','A5~ D5 D5 E5','(F5)E5~ D5 r2','r2 A4 Bn4','C5~ B4 A4 B4','G4~ D4 r2','r2 G4 A4','(B4)A4~ G4 r2'),
  **rows(41,'r2 D5 E5','(F5)E5~ D5 r2'),**rows(44,'r2 B4 C5','(D5)C5~ B4 r2','r2 B4 Cn5','(Dn5)C5~ B4 r2','r2 (F5)E5 D#5'),**st(72,'B4/%/B4 C5/B4 B4/%/C5 C5+E5/D4'),
  **rows(79,'D4:4^','D4:4^','D4:2~ E4:2~','D4:4^','D4:4^','D4:4^','D4:2~ E4:2~','D4 r3'),**st(89,'D6 D6/G5')}),
('Vn1',rows(79,*['G3:4^']*7,'G3 r3')),
('Vn2',{**st(1,'Bb3/%/Bb3 A3/Bb3/Bb3/%/Bb3 A3/Bb3/Bb3/A3/Bb3 D4/G4/F#4/G4/G4+A4 G4+A4/F#4+A4/Bn3/Bb3/A3 Ab3/G3/G3/%/G3 G3/G3 A3/G3 G3/G3 C4/C4'),**rows(28,'B3 r D4 Eb4','Eb4~ D4 r2','r2 D4 G4','B4~ D5 C#5 C#5','D5~ A4 A4 Bb4','Bb4~ A4 r2','r2 F4 Fn4','E4~ D4 C4 D4','B3~ D4 r2','r2 D4 Eb4','Eb4~ D4 r2'),
  **rows(41,'r2 A4 Bb4','Bb4~ A4 r2'),**rows(44,'r2 G4 A4','A4~ G4 r2','r2 G4 A4','A4~ G4 r2'),49:'(F4)E4 D#4 r2',**st(72,'G4/%/G4 G4/G4 D4+A4/G4 G4/%/C4'),**rows(79,'B3:4^','B3:4^','B3:2~ A3:2~','B3:4^','B3:4^','B3:4^','B3:2~ A3:2~','B3 r3'),**st(89,'D5 D5/G4')}),
('Va',{**st(1,'G3/%/G3 G3/G3/G3/%/G3 G3/G3/F3/F3/F3 Bb3/Bb3/A3/Bn3/C#4 C#4/D4/G3/G3/F3 F3/Db3/Dn3/%/D3 E3/D3 D3/G3 F3/E3 G3/F3'),**rows(28,'G3 r B3 C4','C4~ B3 r2','r2 B3 D4','G4~ B4 A4 G4','F4~ F4 F4 G4','G4~ F4 r2','r2 A4 A4','A4~ E4 F#4 F4','G4~ B3 r2','r2 B3 C4','C4~ B3 r2'),
  **rows(41,'r2 F4 G4','G4~ F4 r2'),**rows(44,'r2 G4 F4','F4~ G4 r2','r2 G4 F4','F4~ G4 r2'),49:'r2 (F3)E3 D#3',**st(72,'B3+D4/%/B3+D4 C4+E4/B3+D4 B3/B3 B3+F4/C4 E4/A3'),**rows(79,'D3:4^','D3:4^','D3:2~ E3:2~','D3:4^','D3:4^','D3:4^','D3:2~ E3:2~','D3 r3'),**st(89,'D4 D4/G3')}),
('Vc',{**st(1,'D3/%/D3 Eb3/D3/D3/%/D3 Eb3/D3/D3/C3/D3 G3/G3/F#3/En3/A3 A3/D3/D3/C3/C3 Bb2/Eb2+Db3/G2/%/G2 C3/G2 F2/E2 D2/C2 A2/D3'),**rows(28,'G2 r G3 F3','F3~ G3 r2','r2 G3 F3','Fn3~ E3 A3 A2','D3~ D4 D4 C#4','C#4~ D4 r2','r2 D4 D3','A3~ A2 D3 D2','G2~ G3 r2','r2 G3 F3','F3~ G3 r2'),
  **rows(41,'r2 D4 C#4','C#4~ D4 r2'),**rows(44,'r2 E4 D#4','D#4~ E4 r2','r2 E4 D#4','D#4~ E4 r2'),**rows(50,'D#3 Dn3 C#3 Cn3','B2 Bb2 A2 Ab2','G2 r3'),**st(72,'G3/%/G3 C3/G3 F3/E3 D3/C3 A2/D3/G2/%/G2 C2/G2/%/%/G2 C2/G2'),**st(89,'D3 D3/G2')}),
('Cb',{**st(1,'G3/%/G3 C4/G3/G3/%/G3 C4/G3/Bb3/F3/Bb3 G3/En3/A3/A3/A3 A3/D3/G3/C3/F3 Bb2/Eb3/G3/%/G3 C3/G3 F3/E3 D3/C3 A2/D3/G2'),**rows(50,'D#3 Dn3 C#3 Cn3','B2 Bb2 A2 Ab2','G2 r3'),**st(72,'G3/%/G3 C3/G3 F3/E3 D3/C3 A2/D3/G3/%/G3 C3/G3/%/%/G3 C3/G3'),**st(89,'D3 D3/G2')})]
S=[x for x in S if x[1]]
STR=[(1,82),(5,82),(5,52),(9,52),(9,80),(20,72),(21,72),(21,42),(48.4,48),(48.4,100),(50.3,100),(52,52),(53,52),(72,42),(79,40),(86,38),(88,38),(89,28)]
G=dict(Fl=[(29,48),(79,48),(79,64),(83,62),(83,28)],Ob=[(83,62),(86,60),(87,48),(88.5,36),(89,28)],Cl=[(29,48),(49,48),(52,54),(72,52),(79,50),(86,38),(88,34),(89,28)],
 Fg=[(1,88),(5,88),(5,60),(9,60),(9,88),(20,84),(21,56),(21,50),(28,50),(52,44),(79,44),(87,48),(88.5,38),(89,28)],Vn1=STR,Vn2=STR,Va=STR,Vc=STR,Cb=STR,Dr=[(1,50),(5,50),(5,38),(9,38),(9,56),(20,52),(21,30),(29,30),(72,38),(79,28),(86,26)])
BAL=dict(Vn2=-3,Va=-2,Cb=0,Fg=0,Dr=0)
DR={**{b:2 if b in(3,7,11,15,19,23,24,25,26,74,75,76,77,81,85) else 1 for b in [*range(1,29),*range(72,87)]}} # 小太鼓: 飾り2つと1打。1小節に1回か2回
PZ=[(p,t,w) for p in('Vn1','Vn2','Va') for t,w in((0,'pizz'),(27*4+1.5,'arco'),(71*4-.5,'pizz'),(78*4-.5,'arco'),(88*4-.5,'pizz'))]+[('Vc',0,'pizz'),('Vc',27*4+1.5,'arco'),('Vc',71*4-.5,'pizz'),('Cb',0,'pizz'),('Cb',49*4-.5,'arco'),('Cb',71*4-.5,'pizz')]
def E(): return events(S,TR,key,BAR)
def notes():
    N=perform(E(),{},G,BAL,BAR,{('Fg',14):(2,[62,64]),('Cl',65):(2,[74,76]),('Cl',78):(1,[76,78])})
    for b,n in DR.items():
        for i in range(n):
            t=Q((b-1)*4+2*i); v=level(G['Dr'],b)
            for d,u in((Q(-1,2),-10),(Q(-1,4),-7),(Q(0),4)):
                if t+d>=0 or True: N.append((t+d,Q(1,4),'Dr',38,v+u))
    return sorted(N)
if __name__=='__main__':
    N=[(t+4,d,p,k,v) for t,d,p,k,v in notes()] # 最初の飾りが小節の前に出るので、頭に1小節（休み）を置く
    J=save(sys.argv[1],'ビゼー 「カルメン」アルカラの竜騎兵',N,[(0,96),(88*4+4,96),(89*4+4,84)],4,[(max(0,t+4 if t else 0),p,w) for p,t,w in PZ],91*4+2)
    from collections import Counter; print(len(J),'音',Counter(n[2] for n in J))
    if len(sys.argv)>2:
        for r in clashes(notes(),BAR,Q(1,2)): print(r)
