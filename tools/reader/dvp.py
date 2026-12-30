# 新世界: 第k楽章の全パートを音の一覧にする。load(k) -> R
import os,sys; os.environ['BADOK']='1'
import dvo; from dvo import *
import pms; from pms import perform,part
_part=part
def part(l): return ('BTb',0) if re.match(r'(?i)bass (tr|tb)',l) else _part(l)
import pickle
pms.run=run_; pms.OLDHORN=False
def relabel(l): # ホルンのC管1・2番は、E管3・4番と同じ人。番号を3・4にそろえる
    l=l.replace('Horn in C 1','Horn in C 3').replace('Horn in C 2','Horn in C 4').replace('C Hn. 1','C Hn. 3').replace('C Hn. 2','C Hn. 4')
    return l
def load(k,fresh=False):
    f=f'cache_dv{k}.pkl'
    if os.path.exists(f) and not fresh: return pickle.load(open(f,'rb'))
    dvo.MV=k; M=movements(P+'dl_dvo9/s.pdf')[k-1]; sw=[]
    for si,s in enumerate(M): # 点線を一線の段と見間違えたものを取り除く（打楽器の段は名前が一線の段と合っている）
        for j in[j for j,q in enumerate(s.S) if q.n==1][::-1]:
            if '' in s.lab and s.lab.index('')in(j,j-1): print('見間違いの段を外す',s.page,s.lab[j-1:j+1]); s.S.pop(j); s.lab.pop(s.lab.index(''))
    for si,s in enumerate(M):
        s.lab=[relabel(l) for l in s.lab]
        if '' in s.lab: print('名前なし',k,si,s.page,s.lab)
        for w in s.tx:
            g=re.match(r'To (.*(Hn|Tpt|Cl|Fl|Ob|Picc).*)$',w.t)
            if g: i=min((i for i in range(len(s.S)) if s.S[i].t<w.y+2*s.sp),key=lambda i:abs(w.y-s.S[i].t)); sw.append([si,i,w.x,relabel(g[1])])
    R=perform(M,lambda l:part(l) if l else ('XX',0)); xx=[(n.bar.no,n.m) for n in R.ev if n.part=='XX']; print('名前なしの段の音',xx) if xx else None; sys.setrecursionlimit(100000); n0=Counter()
    for si,i,x,nm in sw:
        old=M[si].lab[i]; p0,t0=part(old); p1,t1=part(nm)
        L=[n for n in R.ev if n.si==si and n.i==i and n.x>x-1]
        if (p0,t0)!=(p1,t1):
            for n in L: n.m+=t1-t0; n.part=p1; n.gr=[(a,tuple(m+t1-t0 for m in c)) for a,c in n.gr]
        print('  持ち替え',M[si].page,old,'->',nm,'この段の残り',len(L),'音',t1-t0)
    if k==4:
        a=next(z for z in sw if 'E♭ Tpt' in z[3]); e=next(z for z in sw if z[0]>a[0] and z[3].startswith('E Tpt')); L=[n for n in R.ev if n.part=='Tp' and (n.si>a[0] or n.si==a[0] and n.x>a[2]) and (n.si<e[0] or n.si==e[0] and n.x<e[2])]
        labs={M[n.si].lab[n.i] for n in L}; print('  変ホ管のトランペット',len(L),'音',labs,L[0].bar.no,'〜',L[-1].bar.no)
        if all('♭' not in l for l in labs):
            for n in L: n.m-=1
    R.sw=sw; pickle.dump(R,open(f,'wb')); return R
if __name__=='__main__':
    k=int(sys.argv[1]); R=load(k,True); r=defaultdict(list)
    for n in R.ev: r[n.part].append(n.m)
    print(k,'小節',len(R.B),'音',len(R.ev),dict(R.log)); print(' 音域',{p:(min(v),max(v),len(v)) for p,v in r.items()}); print(' パート',R.U); print(' 反復',R.rep,len(R.order)); print(' 装飾',Counter(n.trl for n in R.ev if n.trl),'前打音',sum(1 for n in R.ev if n.gr)); print(' pizz/arco',[(next((b.no for b in R.B if b.t<=t<b.t+b.len),'終'),u[0]+str(u[1]),w) for t,u,w in sorted(R.prog,key=lambda z:z[0])]); print(' フェルマータ',sorted({float(t) for t,_,_ in R.fer}))
