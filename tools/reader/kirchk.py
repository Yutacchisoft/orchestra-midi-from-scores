# 打ち直し版(#228371、横向きのページ、Capella の字形)を機械で読み、書き起こし kir_src.py と小節ごとに突き合わせる
import os,lychk; from lychk import *; from kir_src import R,L,order,ln,N
D0=lychk.draw; HD={0xe5:0,0xe4:0}; AD={0x53:'#',0x51:'b',0x52:'n'}
def draw2(p,k): # 90度回して、記号を既知の字形の名前に置きかえる
    G,LN,FL,CV=D0(p,k); H=[]
    for g in G:
        if not g[2].startswith('TT273'): continue
        c=ord(g[5])&255; x,y=g[1],595-g[0]
        q='œ' if c in HD else '&' if c in(0x41,0x42) else '?' if c in(0x45,0x46) else AD.get(c)
        if q: H.append((x,y+0,'NorfolkStd',g[3],g[4],q)+tuple(g[6:]))
    r=lambda l:tuple(min((l[1],595-l[0],l[3],595-l[2]),(l[3],595-l[2],l[1],595-l[0])))
    return H,[r(l) for l in LN],[[(b,595-a) for a,b in f] for f in FL],CV
lychk.draw=draw2
if __name__=='__main__':
    BS=read(os.environ.get('SCORE_DIR','.')+'/ki_jk/a.pdf')
    bars=N(1,24)+N(101,108)+[125]+N(109,124)+[v*100+b for v in range(2,12) for b in N(1,24)]+N(1201,1236)
    print('書き起こしの音',sum(len(e['n']) for S in(R,L) for b in bars for v in S[b].split('|') for e in bar(v.replace('!',' '),ln(b),b)))
    check(BS,bars,R,L,ln,show=400)
