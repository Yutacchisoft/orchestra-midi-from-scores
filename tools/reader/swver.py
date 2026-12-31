# swcmp.py で見つからなかった玉を、画像のその場所の濃さで確かめ直す。 swver.py 作業フォルダ -> swmiss.json（本当に見つからない所だけ）
import sys,json,math
from PIL import Image
from collections import defaultdict,Counter
W=sys.argv[1]; J=json.load(open(W+'/swout.json')); by=defaultdict(list)
for m in J['MS']: by[m[3]].append(m)
def ell(rx,ry,ring):
    o=[]
    for y in range(-int(ry)-1,int(ry)+2):
        for x in range(-int(rx)-1,int(rx)+2):
            u=x*math.cos(.35)-y*math.sin(.35); v=x*math.sin(.35)+y*math.cos(.35); r=(u/rx)**2+(v/ry)**2 # 玉は右上がりにかたむいている
            if (r<=1 and not ring) or (ring and .55<=r<=1): o.append((x,y))
    return o
def page(a):
    p,L=a; OK=[];NG=[];DB=[]; ALL=[]
    im=Image.open(f'{W}/sw/kd_{p}.png').convert('L'); w,h=im.size; px=im.point(lambda v:1 if v<140 else 0).tobytes(); im.close(); sh=float(open(f'{W}/sw/d_{p}.txt').readline().split()[6]); dk=lambda x,y:px[y*w+x] if 0<=x<w and 0<=y<h else 0
    for m in L:
        k,no,nm,_,t,po,near,x=m[:8]; g=J['GEO'][f'{k},{no}']; top,sp=g['S'][nm]; best={}
        if not x: x=g['l']+3*sp
        dy0=sh*(x-w/2)
        # そのあたりの五線のずれを合わせる
        def ln(d): return sum(dk(int(x)+a,int(round(top+j*sp+d+dy0))) for j in range(5) for a in range(-int(3*sp),int(3*sp),3))
        d=max((ln(q/2)-.3*abs(q/2),q/2) for q in range(-16,17))[1]
        e1=ell(.62*sp,.42*sp,0); e2=ell(.66*sp,.46*sp,1); o1=[c*w+a for a,c in e1]; o2=[c*w+a for a,c in e2]
        for q in range(po-4,po+5):
            b=0
            for of in ((1.0,) if -1<=q<=9 else (.92,.95,.98,1.0,1.05,1.1)):
                y=top+4*sp-(q if 0<=q<=8 else 8+(q-8)*of if q>8 else q*of)*sp/2+d+dy0
                for dx in range(-int(1.2*sp),int(1.2*sp)+1,3):
                    for ddy in(-2,0,2):
                        X=int(x+dx);Y=int(round(y+ddy)); 
                        if not(20<X<w-20 and 20<Y<h-20): continue
                        o=Y*w+X; s=sum(px[o+q_] for q_ in o1)/len(o1)
                        if s<.6: s=max(s,sum(px[o+q_] for q_ in o2)/len(o2)*.93)
                        b=max(b,s-.0008*abs(dx))
            best[q]=round(b,2)
        z=max(v for q,v in best.items() if q!=po); ok=best[po]>=.84 and best[po]>=z-.06 or best[po]>=.93 or best[po]>=.6 and best[po]>=z-(.05 if po<10 else .09)
        if ok and best[po]<z-.015: DB.append(m+[best[po],max(best,key=lambda q:best[q])-po])
        (OK if ok else NG).append(m+[best[po],max(best,key=lambda q:best[q])-po]); ALL.append(m[:6]+[x,best])
    return OK,NG,DB,ALL
def page_(a): return page((a[0][0],a[1]))
if __name__=='__main__':
    from multiprocessing import Pool
    OK=[];NG=[];DB=[]
    with Pool(6) as P:
        for o,n,d,_ in P.imap(page,sorted(by.items())): OK+=o; NG+=n; DB+=d
    json.dump(DB,open(W+'/swdoubt.json','w')); print('あやしい',len(DB))
    print('測り直して見つかった',len(OK),'まだ見つからない',len(NG)); json.dump(NG,open(W+'/swmiss.json','w'))
    print(Counter(m[0] for m in NG)); print(Counter((m[0],m[3]) for m in NG).most_common(20)); print('段と小節',len({tuple(m[:3]) for m in NG}))
