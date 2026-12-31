# 記号が全部「輪郭の絵」になっている PDF（文字の情報が無い）を、形から音符・臨時記号・音部記号に見分け、lychk.py で読めるようにする
import lychk, draw as _d
_o=_d.draw
def shape(t,q):
    xs=[a[0] for a in q]; ys=[a[1] for a in q]; w=max(xs)-min(xs); h=max(ys)-min(ys); n=len(q); r=w/h if h else 9; x=min(xs); y=(min(ys)+max(ys))/2
    if t=='c':
        if n==23 and 1.1<r<1.3 and h>2: return x,y,'noteheads',h
        if n==17 and 1.1<r<1.3 and h>3: return x,y,'noteheads',h
        if n==9 and 1.5<r<1.8 and h>3: return x,y,'noteheads',h
        if n==18 and .3<r<.36 and h>5: return x,min(ys)+h*.285,'flat accid',h
        if n==66 and .3<r<.38: return x,y,'clefs.G',h
        if n==51 and .5<r<.6 and h>8: return x,y,'clefs.F',h
    else:
        if n==8 and .18<r<.23 and h>6: return x,y,'natural accid',h
        if n==28 and .3<r<.36 and h>6: return x,y,'sharp accid',h
def draw(p,k,*a):
    G,LN,FL,CV=_o(p,k,*a); O=[]
    for t,L in(('c',CV),('f',FL)):
        for q in L:
            s=shape(t,q)
            if s: O.append((s[0],s[1],'Emmentaler',0,s[3] if 'note' in s[2] else 1,'@'+s[2]))
    return O,LN,[f for f in FL if len(f)<8],CV
lychk.draw=draw
