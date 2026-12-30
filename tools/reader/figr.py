# フィガロの結婚 序曲（モーツァルト）
from pms import *
def names(l):
    l=l.strip().lower()
    for a,b in (('fl',('Fl',0)),('ob',('Ob',0)),('cl',('Cl',-3)),('b',('Fg',0)),('h',('Hn',-7)),('tp',('Tp',0)),('trum',('Tp',0)),('tim',('Tim',0)),('violin ii',('Vn2',0)),('violin i',('Vn1',0)),('vln. ii',('Vn2',0)),('vln. i',('Vn1',0)),('viola',('Va',0)),('vla',('Va',0)),('vc',('Vc',0)),('cello',('Vc',0)),('d.b',('Cb',-12)),('double',('Cb',-12))):
        if l.startswith(a): return b
    raise Exception(l)
def get(): return perform(movements(P+'dl_fig/s.pdf')[0],names)
def written(): # 旧全集の書き方（ホルンとトランペットは D 管）に段の位置をずらす
    R=get()
    for n in R.ev:
        k={'Hn':2,'Tp':-1}.get(n.part,0)
        if k: a=n.h.let[1]*7+n.h.let[0]+k; n.h.let=(a%7,a//7)
    return R
if __name__=='__main__':
    R=get(); c=Counter(n.part for n in R.ev); print(len(R.ev),c); print({p:(min(n.m for n in R.ev if n.part==p),max(n.m for n in R.ev if n.part==p)) for p in c}); print([a for a in dir(R) if a[0]!='_']); print(len(R.B),R.order[:3],len(R.order)); print(R.words[:20] if hasattr(R,'words') else '')
