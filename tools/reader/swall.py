# 突き合わせで「合った」とした玉も、全部、画像の濃さで測り直す。となりの高さのほうがはっきり濃い所を書き出す。 swall.py 作業フォルダ -> swall.json
import sys
from swver import *
if __name__=='__main__':
    from multiprocessing import Pool
    H=[[k,no,nm,p,t,po,[],x] for k,no,nm,p,t,po,x in J['HX']]; E=defaultdict(set); by=defaultdict(list)
    for h in H+J['MS']: E[h[0],h[1],h[2],h[4]].add(h[5])
    for h in H: by[h[3],h[1]%4].append(h)
    A=[]
    with Pool(6) as P:
        for _,_,_,a in P.imap_unordered(page_,sorted(by.items())): A+=a
    O=[]
    for k,no,nm,p,t,po,x,b in A:
        e=E[k,no,nm,t]; z=max((q for q in b if q not in e),key=lambda q:b[q])
        if b[z]>b[po]+.03: O.append([k,no,nm,p,t,po,[],x,'%d>%d'%(po,z),None,round(b[po],2),b[z]])
    print(len(A),len(O),Counter(o[0] for o in O)); json.dump(O,open(W+'/swall.json','w'))
