# 重ね合わせで合わなかった所を（小節,段）ごとにまとめる: ninmiss.py 楽章 -> ninimg/strong.json weak.json none.json
import json,sys; from collections import defaultdict
k=sys.argv[1]; M=json.load(open(f'sc/nin_{k}_ms.json')); B={(b[0],b[1]) for b in json.load(open(f'sc/nin_{k}_bad.json'))}; S=set();W=set();N=set()
for b,s,p,f,e,h,si in M: (S if h and (b,s) in B else W if h or (b,s) in B else N).add((b,s))
W-=S; N-=S|W
for n,x in(('strong',S),('weak',W),('none',N)): json.dump(sorted(x),open(f'ninimg/{n}.json','w')); print(n,len(x))
