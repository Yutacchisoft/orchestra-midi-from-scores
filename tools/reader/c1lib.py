# 独奏曲で共通の、速さの揺れと強弱の山
def pulse(order,blen,base,pat,rit,first=1):
    """1小節の中の細かい揺れ pat=[(拍,倍率)…] を全部の小節に入れ、rit={弾く順の番号:[(拍,倍率)…]} は置きかえる"""
    r=[]
    for i,b in enumerate(order,1):
        for x,m in rit.get(i,pat if blen(b)>1 else [(0,1)]):
            if x<blen(b): r.append((i,x,base*m))
    return r
def arcs(order,pts,again=-5,add=0):
    """pts={小節:強さ}。2回目は少し控えめに"""
    r=[]; seen=set()
    for i,b in enumerate(order,1):
        if b in pts: r.append((i,0,pts[b]+add+(again if b in seen else 0))); seen.add(b)
    return r
