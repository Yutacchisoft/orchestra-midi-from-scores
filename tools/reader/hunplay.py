# ハンガリー舞曲第5番を演奏データにする。hunplay.py 出力ファイル
import hunfix,json
from hun import *
from tomidi import play,pack
ORDER=list(range(1,49))+list(range(33,49))+list(range(49,55))*2+list(range(55,105)) # くり返しは楽譜どおり
def bt(R,no,x=0): return R.B[no-1].t+Q(x)
def tempo(R): # 楽譜にあるのは言葉（Allegro, poco ritard., Vivace, Tempo I）だけ。数字は言葉から決めた
    A,V=108,152; T={Q(0):A}
    for a in(41,95): # poco ritard. 4小節
        for i in range(8): T[bt(R,a)+i]=round(A-3.5*(i+1))
        T[bt(R,a+4)]=A
    T[bt(R,49)]=V
    for a in(55,59,63,67):
        for i in range(4): T[bt(R,a)+i]=V-10*(i+1)
        T[bt(R,a+2)]=V
    T[bt(R,70,Q(3,2))]=40 # 小節線の上のフェルマータ: 休みを長くする
    T[bt(R,71)]=A
    T[bt(R,104,Q(1,2))]=60
    return sorted(T.items())
def data():
    R=hunfix.apply(load())
    # 49小節のトライアングル: 打ち直し版の [mf] を使う（印刷譜には無い）
    R.dyn[('Tri',0)].append((bt(R,49),'mf')); R.dyn[('Tri',0)].sort()
    D=play(R,None,ORDER,tempo(R),'ブラームス ハンガリー舞曲第5番（シュメリング編）',[])
    D['notes']=[(t,d,p,57 if p=='Cym' else m,v) for t,d,p,m,v in D['notes']]
    D['ctl']=[c for c in D['ctl'] if c[0]<=D['length']]
    return R,D
if __name__=='__main__':
    R,D=data(); J=pack(D,sys.argv[1]); json.dump(ORDER,open(sys.argv[1]+'.bars.json','w')); tp=D['tempo']; s=0
    for (a,q),z in zip(tp,[x[0] for x in tp[1:]]+[D['length']]): s+=float(z-a)*60/q
    print('小節',len(ORDER),'音',len(J['notes']),'分 %d:%02d'%divmod(int(s),60),Counter(n[2] for n in J['notes'])); print('速さ',[(float(a),q) for a,q in tp][:60])
    print('打楽器の鍵',Counter((n[2],n[3]) for n in J['notes'] if n[2] in('Cym','Tri','BD')),'強さ',min(n[4] for n in J['notes']),max(n[4] for n in J['notes']))
    for u in sorted(R.dyn): print(u,[(next(b.no for b in R.B if b.t<=t+Q(1,8)<b.t+b.len),k) for t,k in R.dyn[u]])
    for b in R.B: # 同じ拍の音は、どの段でも同じ横位置にあるはず
        X=defaultdict(list)
        for n in R.ev:
            if n.bar is b and hasattr(n,'x'): X[n.t-b.t].append(n.x)
        L=sorted((t,sorted(x)[len(x)//2]) for t,x in X.items())
        for (t,x),(t2,x2) in zip(L,L[1:]):
            if x2<=x: print('横位置が逆',b.no,t,x,t2,x2)
