# バッハ 管弦楽組曲第3番 BWV1068 アリア。印刷譜(旧バッハ全集)から書き起こした全パート。長さは16分音符=1、~は次とタイ、r は休み、(X)は前打音
import re
from fractions import Fraction as Q
V1='''F#5:16~|F#5:2 B5:1 G5 (F#5) E5 D5 C#5 D5 C#5:4 (B4) A4:4|A5:8~ A5:1 F#5 C5 B4 E5 D#5 A5 G5|G5:8~ G5:1 E5 B4 A4 D5 C#5 G5 F#5|F#5:6 G#5:1 A5 D5:2 D5:.5 E5 F#5:1~ F#5 E5 E5 D5
C#5:1 B4 B4:.5 C#5 D5:1~ D5:2 C#5:1 B4 A4:8|C#5:1 B4 B4:.5 C#5 D5:1~ D5:2 C#5:1 B4 A4:8|C#5:4~ C#5:1 D5:.5 C#5 B4 C#5 A4:1 A5:6 C5:2|B4:2 B5:2~ B5:1 A5 G5 F#5 G5:4~ G5:.5 F#5 E5 D5 C#5:1 B4|A#4:1 B4 C#5:2~ C#5:1 D5 E5:2~ E5:1 F#5 G5:2~ G5 F#5
E5:1 D5 C#5 B4 C#5 D5:.5 E5 D5:2 B4:8|D5:4~ D5:1 F#5 E5 D5 B5:4~ B5:2 A5:1 G#5|(F#5) E5:1 A5 A4:2 B4:3 C#5:.5 D5 C#5:3 B4:1 A4:4|D5:6 F#5:1 E5 E5:6 G5:1 F#5|F#5:6 A5:1 G5 G5:8
A4:4~ A4:1 C#5 E5 G5 G5 E5 F#5:2~ F#5:2~ F#5:1 G5:.5 A5|D5:4~ D5:1 F#5 A5 C6 B5:6 D5:2|C#5:1 E5 G5:4 B4:2 A4 E5:1 F#5:.5 G5~ G5:1 F#5:2 E5:1|D5:.5 C#5 B4:2 C#5:1 D5:2 C#5:1t D5 D5:8'''
V2='''D5:16~|D5:4 B4 A4:8~|A4:2 C5:1 B4 C5:2 A5:1 C5 B4:2 r:6|B4:2 E5:1 D5 E5 F#5 G5 E5 A4:2 r:6|A4:8~ A4:2 G#4:1 A4 B4:2 G#4
A4:2 A4~ A4 G#4 E4:8|A4:2 A4~ A4 G#4 E4:8|A4:8~ A4:1 B4 C5:2~ C5:1 B4 A4 G4|F#4:6 D#5:2 E5:8~|E5:8~ E5:1 D5 C#5 B4 A#4 B4 C#5:2
B4:2 B4 B4 A#4 F#4:8|E4:4 F#4 B3:2 E4:1 F#4 G#4 A4 B4:2~|B4:2 A4:4 G#4:2 A4:8~|A4:2 B4:1 C5 B4 C#5 D5:2~ D5 C#5:1 B4 C#5 D#5 E5:2~|E5:2 D#5:1 C#5 D#5 E5 F#5:2~ F#5:1 D#5 E5 B4 E4:4~
E4:1 C#4 E4 A4 C#5:2 A4~ A4 C#5:1 D5 D4:4~|D4:2 E4 F#4:4 G4:8~|G4:2 B4 E5:4~ E5:1 D5 C#5 B4 A4:2 B4|A4:4 G4:1t F#4 G4:2 F#4:8'''
VA='''A4:8 B4|B3:4 E4 E4:8~|E4:2 D#4~ D#4 E4 F#4 r:6|E4:2 B3~ B3 E4 E4 r:6|D4:6 E4:2 F#4 D4 B3 E4~
E4:2 F#4 B3 E4 C#4:8|E4:2 F#4 B3 E4 C#4:8|E4:8~ E4:2 D#4:1 E4 F#4:4~|F#4:1 G4 A4 F#4 D#4:2 B4 B4:4 B3|C#4:1 D4 E4 F#4 G4 F#4 G4 E4 F#4:2 E4:1 D4 C#4:2 F#4
F#4:2 E4:1 D4 G4:2 F#4:1 E4 D4:8|B3:2 B4 A4:1 G#4 A4:2 G#4:3 F#4:1 E4:4~|E4:2 E4 F#4 E4 E4:3 D4:1 C#4 D4 E4 C#4|A3:2 D4:4 B3:2~ B3 E4:4 C#4:2~|C#4:2 F#4:4 D#4:2 B3:4~ B3:1 B4 G4 E4
A4:2 G4 F#4 E4 D4:4 A4~|A4:2 G4 A4:4 D4:8|E4:1 B3 E4 G4 B4 A4 G4 F#4 E4:2 A4~ A4 G4|F#4:4 E4:2 A3 A3:8'''
BC='''D3:2 D4 C#4 C#3 B2 B3 A3 A2|G2:2 G3 G#3 G#2 A2 A3 G3 G2|F#2:2 F#3 E3 E2 D#2 D#3 B2 B3|E2:2 E3 D3 D2 C#2 C#3 A2 A3|D3:2 D4 C#4 C#3 B2 B3 G#3 E3
A3:2 D3 E3 E2 A2:1 B2 C#3 D3 E3 G3 F#3 E3|A3:2 D3 E3 E2 A2:8|A2:2 A3 G3 G2 F#2 F#3 E3 E2|D#2:2 D#3 F#3 B2 E3 E4 D4 D3|C#3:2 C#4 B3 B2 A#2 B2 C#3 A#2
B2:2 G3 E3 F#3 B2 B3 A3 A2|G#2:2 G#3 F#3 F#2 E2 E3 D3 D2|C#2:2 C#3 D3 E3 A2 A3 G3 G2|F#2:2 F#3 G3 G2 G#2 G#3 A3 A2|A#2:2 A#3 B3 B2 E3 E4 D4 D3
C#3:2 C#4 A3 C#4 D4 D3 C3 C4|B3:2 B2 A2 A3 G3 G2 F#2 F#3|E3:2 E2 D2 D3 C#3 A2 D3 G3|A3:2 G3 A3 A2 D2:8'''
ST=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def midi(n): return ST[n[0]]+(n[1:-1]=='#')+12*(int(n[-1])+1)
def parse(t):
    out=[]
    for b in t.replace('\n','|').split('|'):
        L=[];d=None;x=Q(0)
        for w in b.split():
            g=re.fullmatch(r'\((\w#?\d)\)',w)
            if g: L.append(dict(n=g[1],x=x,d=Q(0),grace=1)); continue
            n,du,tr,ti=re.fullmatch(r'(r|[A-G]#?\d)(?::([\d.]+))?(t?)(~?)',w).groups()
            if du: d=Q(du)
            if n!='r': L.append(dict(n=n,x=x,d=d,tr=bool(tr),tie=bool(ti),grace=0))
            x+=d
        assert x==16,(len(out)+1,b,x); out.append(L)
    assert len(out)==19,len(out); return out
PARTS={k:parse(v) for k,v in dict(Vn1=V1,Vn2=V2,Va=VA,Bc=BC).items()}
