from pms import *
def ramp(a,z,x,y,n=8): return [(a+(z-a)*Q(i,n),x+(y-x)*i/n) for i in range(n)]
def names(l):
    p,t=part(l); return (p+'2',t) if p in('Va','Vc') and re.search(r' 2$',l) else (p,t)
TT={1:'グリーグ ペール・ギュント第1組曲 1 朝',2:'グリーグ ペール・ギュント第1組曲 2 オーセの死',3:'グリーグ ペール・ギュント第1組曲 3 アニトラの踊り',4:'グリーグ ペール・ギュント第1組曲 4 山の魔王の宮殿にて'}
def make(k):
    R=perform(movements(P+'dl_peer/s.pdf')[k-1],names); b={x.no:x.t for x in R.B}; b[len(R.B)+1]=R.T
    if k==1: tp=[(b[1],90),(b[47],86),(b[50],90),(b[64],86)]+ramp(b[78],b[79],86,70)+[(b[79],78)]+ramp(b[84],b[85],78,62)+[(b[85],62)]
    if k==2: tp=[(b[1],50)]
    if k==3: tp=[(b[1],160)]+ramp(b[68],b[70],160,128)+[(b[70],160)]
    if k==4: tp=[(b[1],138),(b[50],152)]+ramp(b[66],b[78],152,208,24)+[(b[78],208)] # Più vivo は印刷譜から
    if R.fer: tp=fermata(R,tp)
    D=play(R,'ms',R.order,tp,TT[k],[]); J=pack(D,f'peer{k}.score',compound=k==1); N=J['notes']
    print(k,TT[k],len(N),'音',Counter(n[2] for n in N),'強さ',min(n[4] for n in N),max(n[4] for n in N),'cc',len(J['ctl']),'速さ',[(round(a,1),round(q)) for a,q in D['tempo']][:12],'演奏小節',len(R.order))
if __name__=='__main__': make(int(sys.argv[1]))
