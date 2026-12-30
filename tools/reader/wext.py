# 印刷にあるのに書き起こしに無い玉
import sys; from wchk import *
from collections import Counter
cnt=0
from PIL import Image
import re
def solo(I,s,x,e): # 横に黒が続く（連桁・文字）ものを除く
    im=I; sp=13.6; y=s['t']+4*sp-e*sp/2; best=1
    for o in (-3,0,3):
        v=[]
        for sg in (-1,1):
            b=im.crop((int(x+sg*13-2),int(y+o-4),int(x+sg*13+3),int(y+o+5))).tobytes(); v.append(sum(q<140 for q in b)/len(b))
        best=min(best,max(v))
    return best<.45
for p in map(int,sys.argv[1:]):
    _,n0,bl,rows=O[p]; S=load(p); nb=len(bl); IM=Image.open(f'sc/w/d{p}.pgm'); IM.load(); rows=ROWFIX.get(p,lambda r:r)(rows); B,_=bars(S,nb,p)
    for i in range(nb):
        l,r=B[i]+(185 if i==0 else 14),B[i+1]-14
        for j,row in enumerate(rows):
            es=set(); ks=set(); nm=''
            for part in row or []:
                cl,N,D=part[3][i]; bot=BOT[cl]; nm+=part[0]+part[1]
                for t,d,c,m in N:
                    if m=='clef': bot=BOT[c]; continue
                    for s,_ in c: es|={s-bot,s-bot-7}
            if nm[:2]=='Dr': continue
            ex=[(round(x),e,sc) for x,e,sc in S[j]['h'] if l<x<r and sc>.95 and -4<=e<=13 and e not in es]
            # 1段ずれて読んだだけの玉（隣の高さも強い）は除く
            ex=[q for q in ex if not any(abs(x-q[0])<12 and abs(e-q[1])==1 and sc>=.86 and e in es for x,e,sc in S[j]['raw']+S[j]['h'])]
            ex=[q for q in ex if solo(IM,S[j],q[0],q[1])]
            if ex: cnt+=len(ex); print(p,'小節',n0+i,nm or '空','@',round(S[j]['t']),ex[:6],'' if es else '休みのはず')
print(cnt)
