# パッヘルベル カノン: canon_src.py -> canon.score
import json,zlib,sys; from canon_chk import *; from air_src import midi
U=480; N=[]
# 強弱は印刷譜（Seiffert 校訂）から。旋律の小節番号（1声部目で数えた番号）ごと
DY=[(3,54),(9,60),(11,70),(13,62),(15,70),(17.5,62),(19,70),(23,62),(25,54),(27,70),(31,62),(34,68),(35,70),(39,64),(41.1,80),(43,78),(47.1,70),(50,75),(51,80),(54,85),(55,92)]
def dyn(p): return [v for b,v in DY if b<=p][-1]
for i in range(3):
    seq=[]
    for m in range(1,58):
        for n,x,d,tie in voice(i,m):
            if m==57: d=Q(11) # 最後の和音は全員そろえて長めに伸ばす（楽譜は4分音符。声部ごとに長さが違っていた間違いを直した）
            p=m-2*i+float(x)/16; v=84 if m==57 else dyn(p)
            v+=(2 if x%16==0 else 1 if x==8 else -3 if x%4 else 0); v-=2*i; t=(m-1)*16+x; k=midi(n)
            if seq and seq[-1][4] and seq[-1][2]==k and seq[-1][0]+seq[-1][1]==t: seq[-1][1]+=d; seq[-1][4]=tie
            else: assert not(seq and seq[-1][4]); seq.append([t,d,k,v,tie])
    N+=[[t*U,d*U*(Q(97,100) if d<4 else Q(95,100)),'Vn%d'%(i+1),k,v] for t,d,k,v,_ in seq]
for m in range(1,58):
    for j,n in enumerate(BA[(m-1)%2] if m<57 else ['D3']):
        t=(m-1)*16+4*j; v=66 if m<3 else 58 if m<11 else 64 if m<41 else 72 if m<51 else 78 if m<55 else 86; k=midi(n)
        l=11*U if m==57 else 4*U*Q(93,100); v=78 if m==57 else v; N.append([t*U,l,'Vc',k,v]); N.append([t*U,l,'Cb',k-12 if k-12>=28 else k,v-6])
N=[[round(a),round(b),k,n,v] for a,b,k,n,v in N]; N.sort(key=lambda q:(q[0],q[2],q[3])); T=57*16*U; e=55*16*U
S=35. # 聴いた人の希望（1929年の版の指定は56。37だと速く、32だと遅すぎた）
tp=[[0,S]]+[[e+2*U*i,round(S-.8*i,2)] for i in range(1,8)]+[[e+16*U,25.]]
j=dict(title='パッヘルベル カノン ニ長調',ppq=1920,notes=N,tempo=tp,meter=[[0,8]],ctl=[],prog=[],length=T)
open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9)); print(len(N),'音',min(n[4] for n in N),max(n[4] for n in N))
