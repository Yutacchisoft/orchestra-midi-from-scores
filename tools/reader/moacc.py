# 印刷された臨時記号(♯ ♭ ♮ 𝄪)を玉の左から読み、データの半音と照らし合わせる。 moacc.py 作業フォルダ/mow（mocmp.py の後で）-> swacc.json
import sys,json,os
from collections import defaultdict,Counter
from mofix import *
from swfix import AL
from swcmp import BOT
BOT['T']=22
from PIL import Image
W=sys.argv[1]; J=json.load(open(W+'/swout.json')); SP=17; GW,GH=54,64 # 記号を探す枠(玉の左 3.2 段ぶん)
def notes():
    N=defaultdict(dict)
    for q in J['HX']: N[q[0],q[1],q[2]][q[4],q[5]]=q[6]
    for q in J['MS']:
        if q[7]: N[q[0],q[1],q[2]].setdefault((q[4],q[5]),q[7])
    return N
def crops(a):
    p,L=a; im=Image.open(f'{W}/sw/kd_{p}.png').convert('L'); w,h=im.size; sh=float(open(f'{W}/sw/d_{p}.txt').readline().split()[6]); o=[]
    for i,(x,po,t,sp) in L:
        y=t+4*sp-po*sp/2+sh*(x-w/2); s=sp/SP; c=im.crop((int(x-3.75*sp),int(y-GH/2*s),int(x-3.75*sp)+int(GW*s),int(y-GH/2*s)+int(GH*s))).resize((GW,GH),Image.BILINEAR); B=[[1 if v<150 else 0 for v in c.crop((0,r_,GW,r_+1)).tobytes()] for r_ in range(GH)]
        for j in range(5): # 五線を消す
            ly=(t+j*sp+sh*(x-w/2)-(y-GH/2*s))/s
            if not -3<ly<GH+3: continue
            best=max(range(-3,4),key=lambda d:sum(B[int(ly)+d]) if 0<=int(ly)+d<GH else 0); r0=int(ly)+best
            for c_ in range(GW):
                a_=[r_ for r_ in(r0-1,r0,r0+1) if 0<=r_<GH and B[r_][c_]]
                if not a_: continue
                u=min(a_); v=max(a_)
                while u>0 and B[u-1][c_]: u-=1
                while v<GH-1 and B[v+1][c_]: v+=1
                if v-u+1<=5: 
                    for r_ in range(u,v+1): B[r_][c_]=0
        o.append((i,[int(''.join(map(str,r_)),2) for r_ in B]))
    return o
def sc(R,T,dx,dy): # T=[(黒,枠)] の重なり
    a=b=n=0
    for r_,(k,z) in T: 
        y=r_+dy; v=(R[y] if 0<=y<GH else 0); v=v>>dx if dx>=0 else v<<-dx; a+=(v&k).bit_count(); b+=(v&z).bit_count(); n+=k.bit_count()
    return a/(n+b-a+1)
def main():
    from multiprocessing import Pool
    N=notes(); G=J['GEO']; Q_=[]; by=defaultdict(list)
    for k in (1,):
        R=fixed()[0]; tgt={id(n.tie) for n in R.ev if n.tie is not None}; D=defaultdict(list)
        for n in R.ev:
            if n.part not in('Tri','Cym','BD'): D[n.bar.no].append(n)
        for b,L in D.items():
            g=G.get(f'{k},{b}')
            if not g: continue
            for nm in g['S']:
                pt,us=nm.split('.'); vc2=pt=='VC'; pt='Vc' if vc2 else pt; us=us if pt in('Vc','Ha','Hn') else '1'
                M=[n for n in L if n.part==pt and n.uid[1] in [int(c)-1 for c in us]]
                if not M: continue
                H=N.get((k,b,nm),{}); cand={}
                for n in sorted(M,key=lambda n:n.t):
                    t=str(n.t-n.bar.t); a=n.h.let[1]*7+n.h.let[0]-0; z=[(po,x) for (t_,po),x in H.items() if t_==t and any(po==a-B_+o for B_ in BOT.values() for o in(0,-7,7))]
                    # 下の長い式: 初版では Hn・Tim・Tp の一部などに調号が無い
                    if not z: Q_.append((k,b,nm,t,name(n),None,None,None,id(n) in tgt)); continue
                    po,x=min(z,key=lambda q:0 if len(z)==1 else abs(q[0]-4)); i=len(Q_); l=n.h.let[0]; Q_.append([k,b,nm,t,name(n),po,x,n.h.kk.get(l,0),id(n) in tgt]); by[g['p']].append((i,(x,po,*g['S'][nm])))
    with Pool(6) as P: C=dict(q for o in P.imap(crops,sorted(by.items())) for q in o)
    # 見本: 記号が要るはずの音から、いちばん多い形を取り出す
    req={}; st={}; cur=None
    for i,q in enumerate(Q_):
        if q[5] is None: continue
        k,b,nm,t,na,po,x,ky,ti=q; al=AL[na[1:-1]] if na[1:-1] in AL else 9; key=(k,b,nm,na[0]+na[-1]); s=st.get(key,ky)
        if not ti and al!=s and i in C: req[i]={0:'n',1:'#',-1:'b',2:'x',-2:'bb'}.get(al)
        if not ti: st[key]=al
    TP={}
    for ty in '#bnx':
        I=[i for i in req if req[i]==ty and (ty!='#' or Q_[i][3]!='0')]; print(ty,len(I)); I=I[:240] if ty!='#' else [i for i in I if Q_[i][1]>=95][:240] # ♯の見本は、小節線と間違えないように小節の頭の音から取らない
        if len(I)<4: continue
        def full(R): return [(r_,(v,(1<<GW)-1)) for r_,v in enumerate(R) if GH/2-26<=r_<GH/2+26]
        win=((1<<22)-1)<<(GW-34) # 玉のすぐ左
        def cut(R,dx): return [(r_,((v>>dx)&((1<<20)-1),(1<<20)-1)) for r_,v in enumerate(R) if GH/2-HH<=r_<GH/2+HH]
        HH=10 if ty=='x' else 26; bst=None
        for i in I[:40]:
            for dx in range(6,30,3):
                T=cut(C[i],dx); n=sum(k.bit_count() for _,(k,z) in T)
                if n<(50 if ty=='x' else 90): continue
                if ty!='x' and any(k>>19 or k&1 for _,(k,z) in T): continue
                v=sum(max(sc(C[j],T,d,e) for d in range(4,34,2) for e in(-1,1)) for j in I[1:80:4])
                if bst is None or v>bst[0]: bst=(v,T)
        if ty=='#': # ♯は自動では縦棒だけの形を選んでしまうので、はっきり見える1つ(105小節 第2バイオリン)を元にする
            j=next(i for i in I if Q_[i][1]==105 and Q_[i][2]=='Vn2.1' and Q_[i][3]=='1/2'); bst=(0,cut(C[j],4))
        A=defaultdict(int); m=0
        for j in I:
            v,d,e=max((sc(C[j],bst[1],d,e),d,e) for d in range(2,34) for e in range(-3,4))
            if v<.5: continue
            m+=1
            for r_ in range(GH):
                y=r_+e; R=(C[j][y] if 0<=y<GH else 0)>>d
                for c in range(20): A[r_,c]+=R>>c&1
        TP[ty]=[(r_,(sum(1<<c for c in range(20) if A[r_,c]>.5*m),(1<<20)-1)) for r_ in range(int(GH/2-26),int(GH/2+26)) ]; ys=[r_ for r_,(k,z) in TP[ty] if k]; TP[ty]=[(r_,z) for r_,z in TP[ty] if ys and min(ys)-1<=r_<=max(ys)+1 and GH/2-HH<=r_<GH/2+HH]
        print(ty,'見本',m,'/',len(I)); print('\n'.join(''.join('#' if k>>c&1 else '.' for c in range(19,-1,-1)) for _,(k,z) in TP[ty]))
    json.dump(TP,open(W+'/swtp.json','w'))
    st={}; out=[]; cnt=Counter()
    for i,q in enumerate(Q_):
        k,b,nm,t,na,po,x,ky,ti=q
        if po is None or i not in C: cnt['場所が分からない']+=1; continue
        al=AL.get(na[1:-1],9); key=(k,b,nm,na[0]+na[-1]); s=st.get(key,ky); V={ty:max(sc(C[i],T,d,e) for d in range(2,33) for e in(-3,-2,-1,0,1,2,3)) for ty,T in TP.items() if ty!='x' or al==2}; f=max(V,key=V.get); v=V[f]; pr={'#':1,'b':-1,'n':0,'x':2}; f=f if v>=(.74 if f=='#' else .66) else None
        if s==al: bad=f is not None and pr[f]!=al
        else: bad=not ti and (V.get({1:'#',-1:'b',0:'n',2:'x'}.get(al),0)<.36 or f is not None and pr[f]!=al)
        st[key]=al if not bad else (pr[f] if f else s)
        if bad and al!=-2: out.append([k,b,nm,J['GEO'][f'{k},{b}']['p'],t,po,[],x,na,f,round(v,2),ky,i]); cnt['ちがい']+=1
        else: cnt['合う']+=1
        cnt[f]+=1
    print(cnt); json.dump(out,open(W+'/swacc.json','w'))
if __name__=='__main__': main()
