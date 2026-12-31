# 「短く切る」点を、印刷譜の玉の上下の小さな丸から数え直す。 modot.py 作業フォルダ → modot.json {小節,段,時刻:点があるか}
import sys,json
from PIL import Image
from collections import defaultdict,Counter
W=sys.argv[1]; J=json.load(open(W+'/moout.json')); G=J['GEO']
def job(a):
    p,L=a; im=Image.open(f'{W}/eu/k_{p}.png').convert('L').point(lambda v:1 if v<140 else 0); w,h=im.size; sh=float(open(f'{W}/eu/d_{p}.txt').readline().split()[6]); o=[]
    for b,nm,t,xs,ps in L:
        top,sp=G[str(b)]['S'][nm]; x=sum(xs)/len(xs); r=None
        for up in(1,0):
            po=max(ps) if up else min(ps); y0=top+4*sp-po*sp/2+sh*(x-w/2); y1,y2=(y0-5.6*sp,y0-.55*sp) if up else (y0+.55*sp,y0+5.6*sp)
            if y1<0 or y2>=h: continue
            X0,Y0=int(x-1.1*sp),int(y1); C=im.crop((X0,Y0,int(x+1.1*sp),int(y2))); cw,ch=C.size; d=bytearray(C.tobytes())
            for i in range(len(d)):
                if not d[i]: continue
                st=[i]; d[i]=0; q=[]
                while st:
                    j=st.pop(); q.append(j); cx,cy=j%cw,j//cw
                    for nx,ny in((cx-1,cy),(cx+1,cy),(cx,cy-1),(cx,cy+1)):
                        if 0<=nx<cw and 0<=ny<ch and d[ny*cw+nx]: d[ny*cw+nx]=0; st.append(ny*cw+nx)
                xx=[j%cw for j in q]; yy=[j//cw for j in q]; a=max(xx)-min(xx)+1; c=max(yy)-min(yy)+1
                if .16*sp<=a<=.5*sp and .16*sp<=c<=.5*sp and len(q)>=.6*a*c and .6<a/c<1.7 and min(xx)>0 and max(xx)<cw-1 and min(yy)>0 and max(yy)<ch-1 and abs(sum(xx)/len(q)+X0-x)<.6*sp: r=(up,round((abs(sum(yy)/len(q)+Y0-y0))/sp,1))
            if r: break
        o.append((b,nm,t,r))
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    g=defaultdict(lambda:([],[]))
    for b,nm,t,po,x in J['HX']: g[b,nm,t][0].append(x); g[b,nm,t][1].append(po)
    by=defaultdict(list)
    for (b,nm,t),(xs,ps) in g.items(): by[G[str(b)]['p']].append((b,nm,t,xs,ps))
    with Pool(6) as P: O=[q for o in P.map(job,sorted(by.items())) for q in o]
    json.dump(O,open(W+'/modot.json','w'))
    from mofix import *
    R=fixed()[0]; S={}
    for n in R.ev: k=(n.bar.no,R.M[n.si].lab[n.i].split('(')[0],str(n.t-n.bar.t)); S[k]=S.get(k,False) or 'st' in n.art
    c=Counter(); A=defaultdict(list)
    for b,nm,t,r in O:
        s=S.get((b,nm,t)); c[bool(s),bool(r)]+=1
        if bool(s)!=bool(r): A[nm,'印刷だけ' if r else '打ち直しだけ'].append((b,t))
    print(c)
    for k,v in sorted(A.items()): d=Counter(b for b,_ in v); print(k,' '.join(f'{b}'+(f'x{n}' if n>1 else '') for b,n in sorted(d.items())))
