# 初版(1894)と比べるため、段のまとまり(2人で1段)の名前に直した譜面
import dvp,re
def written(k):
    R=dvp.load(k); M=R.SY
    for n in R.ev:
        l=M[n.si].lab[n.i]; u=n.uid[1]; p=n.part
        if p=='Hn': g=re.findall(r'(\d)',l); hs=[i for i,x in enumerate(M[n.si].lab) if 'Hn.' in x.replace('E. Hn.','') or 'Horn in' in x]; u=int(g[-1])-1 if g and 'double' not in l else (hs.index(n.i) if n.i in hs else u); p='Hna' if u<2 else 'Hnb'
        elif p in('Tb','BTb','Tu'): p='Tbb' if l[0]=='B' or p=='Tu' else 'A'
        elif p=='CA': p='Ob'
        elif p=='Picc': p='Fl'
        elif p in('Tri','Cym'): p='Tri'
        n.part=p
    return R
