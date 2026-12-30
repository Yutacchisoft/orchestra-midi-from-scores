# バッハ BWV1068 アリア: air_src.py（印刷譜からの書き起こし）-> air.score
import json,zlib,sys; from air_src import *
U=480; order=[*range(1,7),*range(1,6),7,*range(8,20),*range(8,20)]; N=[]
DEG='CDEFGAB'
def up(n,k): # ニ長調で1音上（トリルの上の音）
    i=DEG.index(n[0])+1; o=int(n[-1])+(i>6); c=DEG[i%7]; return midi(c+('#' if c in 'FC' else '')+str(o))
for k,bars in PARTS.items():
    seq=[]
    for m,b in enumerate(order):
        L=bars[b-1]; again=m in range(6,12) or m>=24
        for i,q in enumerate(L):
            if q['grace']: continue
            t=m*16+q['x']; d=q['d']; g=i and L[i-1]['grace'] and L[i-1]
            v=dict(Vn1=74,Vn2=58,Va=56,Bc=60)[k]-(4 if again else 0)+(3 if q['x']==0 else 1 if q['x']==8 else -2 if q['x']%4 else 0)
            if k=='Vn1': v+=max(-5,min(6,(midi(q['n'])-74)//2))
            if g: # 前打音は次の音の頭から。4分音符の前は半分、16分音符の前はその半分の長さ
                a=d/2; seq.append([t,a,midi(g['n']),v,0]); t+=a; d-=a; v-=6
            if q.get('tr'):
                for j in range(4): seq.append([t+j*d/4,d/4,up(q['n'],k) if j%2==0 else midi(q['n']),v-2*(j>0),0])
                continue
            if seq and seq[-1][4] and seq[-1][2]==midi(q['n']) and seq[-1][0]+seq[-1][1]==t: seq[-1][1]+=d; seq[-1][4]=q['tie']
            else:
                assert not(seq and seq[-1][4]),(k,b,q,seq[-1]); seq.append([t,d,midi(q['n']),v,q['tie']])
    for t,d,n,v,_ in seq:
        g=d*(Q(85,100) if k=='Bc' else Q(97,100)); A=[t*U,g*U]
        if k!='Bc': N.append([*A,k,n,v]); continue
        N.append([*A,'Vc',n,v]); N.append([*A,'Cb',n-12 if n-12>=28 else n,v-6]) # コントラバスは1オクターブ下。出ない低さなら同じ高さ
N=[[round(a),round(b),k,n,v] for a,b,k,n,v in N]; N.sort(key=lambda q:(q[0],q[2],q[3]))
T=len(order)*16*U; e=T-16*U; tp=[[0,34]]+[[e+4*U*i//2,34-Q(12*i,7)] for i in range(1,5)]+[[e+8*U,26]]
tp=[[a,float(b)] for a,b in tp]
j=dict(title='バッハ 管弦楽組曲第3番 BWV1068 アリア（G線上のアリア）',ppq=1920,notes=N,tempo=tp,meter=[[0,8]],ctl=[],prog=[],length=T)
open(sys.argv[1],'wb').write(zlib.compress(json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(),9)); print(len(N),'音',len(order),'小節')
