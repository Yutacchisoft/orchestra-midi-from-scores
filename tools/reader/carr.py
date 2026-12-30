# ビゼー「カルメン」闘牛士（前奏曲） 打ち直し版(IMSLP #881953)
from pms import *
def names(l):
    l=l.strip().lower()
    for a,b in (('picc',('Picc',12)),('fl',('Fl',0)),('ob',('Ob',0)),('clar',('Cl',-2)),('b cl',('Cl',-2)),('bass d',('BD',0)),('b. dr',('BD',0)),('bass t',('Tb',0)),('b. t',('Tb',0)),('bas',('Fg',0)),('bsn',('Fg',0)),('h',('Hn',-7)),('trump',('Tp',-2)),('b tpt',('Tp',-2)),('trom',('Tb',0)),('tbn',('Tb',0)),('tim',('Tim',0)),('tr',('Tri',0)),('violin ii',('Vn2',0)),('violin i',('Vn1',0)),('vln. ii',('Vn2',0)),('vln. i',('Vn1',0)),('vi',('Va',0)) if l in('viola',) else ('vla',('Va',0)),('viol',('Vc',0)),('vc',('Vc',0)),('c',('Cb',-12))):
        if l.startswith(a): return b
    raise Exception(l)
def get():
    M=movements(P+'dl_car6/s.pdf')[0]
    for S in M: # 同じ名前の段が二つあるとき（ホルン1・2と3・4、トロンボーンとバス・トロンボーン）は番号で区別する
        c=Counter()
        for i,l in enumerate(S.lab):
            p=names(l)[0]; c[p]+=1; S.lab[i]=re.sub(r'\d','',l)+(' '+str(c[p]) if p in('Hn','Tb') else '')
    return perform(M,names)
if __name__=='__main__':
    R=get(); r=defaultdict(list)
    for n in R.ev: r[n.part].append(n.m)
    print(len(R.ev),dict(R.log)); print({p:(min(v),max(v),len(v)) for p,v in r.items()}); print(R.U); print(R.rep,len(R.order))
    bn=lambda t:next((b.no for b in R.B if b.t<=t<b.t+b.len),0)
    print('pizz',[(bn(t),u,w) for t,u,w in sorted(R.prog,key=lambda z:z[0])]); print('トリル',Counter((n.part,n.bar.no,n.trl) for n in R.ev if n.trl)); print('前',[(n.bar.no,n.part) for n in R.ev if n.gr]); print('後',[(n.bar.no,n.part) for n in R.ev if n.after])
    print('言葉',[(bn(t),w) for t,w,y in sorted(R.words,key=lambda z:z[0]) if not w.isdigit()]); print('強弱',{u:[(bn(t),k) for t,k in sorted(v)] for u,v in R.dyn.items()}); print('松葉',[(u,bn(a),bn(b),s) for u,a,b,s in R.hair]); print('点',[q for q in run(movements(P+'dl_car6/s.pdf')[0])[1] if q[2]=='点'])
