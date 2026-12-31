# donr.py ページ… : 機械が見つけた玉を、段・小節ごとに音名で並べ（臨時記号は見ない）、上下2枚の絵 don/p{ページ}{a,b}.png を作る
import sys
from collections import Counter
from PIL import Image
CL='GGGGGFGGGGFFFGFGGAFF'; NM='Fl1 Fl2 Ob Cl1 Cl2 Fg H12 H34 Tp1 Tp2 Tb Pk Sz Ha Hb Vn1 Vn2 Va Vc Kb'.split(); BOT={'G':30,'F':18,'A':24}
def page(p,d='don'):
    S=[]
    for l in open(f'sc/{d}_{p}.txt'):
        w=l.split()
        if w and w[0]=='staff': S.append(dict(y=float(w[2]),x0=int(w[4]),x1=int(w[5]),h=[],c=[]))
        elif w and w[0]=='cols': S[-1]['c']=[tuple(map(int,x.split('-'))) for x in w[1:]]
        elif w and w[0]=='heads': S[-1]['h']=[(int(a),int(b),int(c),float(e)) for a,b,c,e in (x.split(':') for x in w[1:])]
    return S
def bars(S,f=.6):
    C=Counter(round((a+b)/2/12) for s in S for a,b in s['c']); Z=[]
    for x in sorted(12*k for k in C if C[k]+C.get(k+1,0)+C.get(k-1,0)>=f*len(S)):
        if not Z or x-Z[-1][-1]>30: Z.append([x])
        else: Z[-1].append(x)
    return [sum(z)/len(z) for z in Z]
def nm(p): return 'CDEFGAB'[p%7]+str(p//7)
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        S=page(p); Z=bars(S); print('頁',p,'小節線',len(Z),[int(z) for z in Z])
        for s,c,n in zip(S,CL,NM):
            o=[]
            for a,b in zip(Z,Z[1:]):
                H=sorted((h for h in s['h'] if a+12<h[0]<b-8 and h[3]>.88 and -7<=h[1]<=15),key=lambda h:h[0]); g=[]
                for h in H:
                    if g and h[0]-g[-1][0]<14: g[-1][1].append(nm(h[1]+BOT[c]))
                    else: g.append([h[0],[nm(h[1]+BOT[c])]])
                o.append(' '.join('+'.join(q) for _,q in g) or '-')
            print(n,' | '.join(o) if any(x!='-' for x in o) else '--')
        im=Image.open(f'don/don_{p}.png').convert('L'); X0=max(0,min(s['x0'] for s in S)-30); X1=min(im.size[0],max(s['x1'] for s in S)+15)
        for t,a,b in(('a',0,9),('b',10,19)):
            c=im.crop((X0,int(max(0,S[a]['y']-85)),X1,int(min(im.size[1],S[b]['y']+115)))); z=1650/c.size[0]; c=c.resize((1650,int(c.size[1]*z)),Image.LANCZOS); c.save(f'don/p{p}{t}.png')
