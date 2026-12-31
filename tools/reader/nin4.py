# 第九 第4楽章: 印刷譜(#516486)の段の並びは場所で変わる。LAY=(最初のページ,最後のページ,最初の小節,最後の小節,段の並び)
from nin1 import *
import nin1
W1='Fl1 Fl2 Ob1 Ob2 Cl1 Cl2 Fg1 Fg2 Cfg Hn1 Hn2 Tp Tim Vn1 Vn2 Va'; W2='Fl Ob Cl Fg Cfg Hn1 Hn2 Tp Tim'; ST_='Vn1 Vn2 Va'; SO='sS sA sT sBs'; CH='S A T Bs'
MA='Picc '+W2+' Tri Cym BD '+ST_
LAY=[(174,194,1,208,W1+' Vc Cb'),(195,197,209,237,W1+' sBs Vc Cb'),(198,210,238,331,f'{W2} {ST_} {SO} {CH} Vc Cb'),(211,228,332,542,MA+' sT T1 T2 Bs Vc Cb'),(229,233,543,595,f'{MA} {CH} Vc Cb'),
 (234,239,596,656,f'Fl Ob Cl Fg Cfg Hn1 Tim Tb BTb {ST_} {CH} Vc Cb'),(240,255,657,765,f'{W2} Tb1 Tb2 BTb {ST_} {CH} Vc Cb'),(256,265,766,853,f'Picc {W2} Tb BTb {ST_} {SO} {CH} Vc Cb'),(266,276,854,943,f'Picc {W2} Tb BTb Tri CB {ST_} {CH} Vc Cb')]
def names(b): return next(l[4].split() for l in LAY if l[2]<=b<=l[3])
def staff4(v,N):
    """声部の名前 -> その場所の印刷譜の段"""
    if v in N and not v.startswith('Hn'): return v
    m={'Hn1':'Hn1','Hn2':'Hn1','Hn3':'Hn2','Hn4':'Hn2','Tb1':'Tb','Tb2':'Tb','Cym':'CB','BD':'CB','T1':'T','T2':'T'}.get(v) or re.sub(r'\d$','',v)
    if m not in N and v=='T': m='T1'
    return m if m in N else 'なし'
def written(k=4):
    R=rd(int(os.environ.get('VER','1')),4); N=os.environ['LAYN'].split(',')
    for n in R.ev: n.part=staff4(n.v,N)
    return R
