# ベートーベン第九: 2つの打ち直し版(v=1: IMSLP #929852, v=2: #929853)を読む。raw(v) は読み取り結果を保存して使い回す
import os,sys,pickle; os.environ['BADOK']='1'; os.environ['SAMEX']='1'; sys.setrecursionlimit(200000)
import ms2; from ms2 import *
import pms; from pms import P
pms.OLDHORN=False; D={1:'dl_nin',2:'dl_nin2'}
def raw(v):
    f=f'cache_nin{v}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    M=movements(P+D[v]+'/s.pdf'); pickle.dump(M,open(f,'wb')); return M
import dvo; from dvo import fix,pickup
from pms import perform
PG2={1:(5,52),2:(53,89),3:(90,105),4:(106,193)} # 2つめの版は楽章が分かれずに読めるので、ページで分ける
ODD={(1,1,20):[(20,296)],(1,4,121):[(2,373)],(2,4,108):[(2,126),(2,136),(2,166),(2,365)]} # 小節線と見間違えた所 (版,楽章,ページ): (段の数,x)
KEY=[('b ?♭?asso|B ?basso',-14)]
def ninpart(l):
    """段の名前 -> (楽器, 実音との差)"""
    s=l.strip(); g=lambda r:re.search(r,s,re.I)
    if g(r'^(picc|flauto picc|fl\. picc)'): return 'Picc',12
    if g(r'^(fl|flauto|flute)'): return 'Fl',0
    if g(r'^ob'): return 'Ob',0
    if g(r'(^|\s)cl(\.|arin)'):
        return 'Cl',(-3 if g(r'^A |in A$') else 0 if g(r'^C |in C$') else -2)
    if g(r'^(cbsn|contrabassoon|controfag|cfag)'): return 'Cfg',-12
    if g(r'^(bsn|bassoon|fag)'): return 'Fg',0
    if g(r'(hn\.|horn|^cor)'):
        return 'Hn',(-9 if g('E♭|in E') else -14 if g(r"B♭|in B") else -10)
    if g(r'(tpt|trumpet|tromba|^tr\. \d)'): return 'Tp',(-2 if g(r"^B♭|in B") else 2)
    if g(r'(tbn|trombone|trb)') : return ('BTb' if g(r'^b|bass|3|trb\. b') else 'Tb'),0
    if g(r'^timp'): return 'Tim',0
    if g(r'(con\. bd|bass drum|tamb)'): return 'BD',0
    if g(r'^(tri|trgl)'): return 'Tri',0
    if g(r'^(cym|cin)'): return 'Cym',0
    if g(r'^(vlns?\. 1|violins 1|violini I$|vl\. I$)'): return 'Vn1',0
    if g(r'^(vlns?\. 2|violins 2|violini II|vl\. II)'): return 'Vn2',0
    if g(r'^(vla|viola|viole|vle)'): return 'Va',0
    if g(r'^(vcs|violoncel|vc\.)'): return 'Vc',0
    if g(r'^(cbs|contrabass|contrabb|cb\.)'): return 'Cb',-12
    if s in('','XX'): return 'XX',0
    solo='solo' in s; v={'S':'S','A':'A','T':'T','B':'Bs'}[s[0]]; return ('s' if solo else '')+v,0
def mov(v,k):
    M=raw(v)
    M=M[k-1] if v==1 else [s for s in M[0] if PG2[k][0]<=s.page<=PG2[k][1]]
    for s in M:
        for n,x in ODD.get((v,k,s.page),[]):
            if (n==2)!=(len(s.S)==2): continue
            q=min(s.bars,key=lambda b:abs(b-x)); assert abs(q-x)<1; s.bars.remove(q); s.bl=[b for b in s.bl if b!=q]
        if ODD.get((v,k,s.page)) and len(s.S)==2: s.bl=[b for b in s.bl if min(abs(b-x) for x in s.bars)<=.7] # 小節の頭の音の棒を小節線と見間違えると、その音が落ちる
        for j in [j for j,q in enumerate(s.S) if q.n==1][::-1]: # 点線を一線の段と見間違えたもの
            if '' in s.lab and s.lab.index('') in (j,j-1): s.S.pop(j); s.lab.pop(s.lab.index(''))
    return M
def run_(M):
    B,rep=build(M,'ms')
    for b in B:
        pickup(b); fix(b,M); solve(b)
    return B,rep
pms.run=run_
def load(v,k):
    dvo.MV=0; M=mov(v,k); R=perform(M,ninpart); R.M=M; return R
if __name__=='__main__':
    v,k=int(sys.argv[1]),int(sys.argv[2]); R=load(v,k); r=defaultdict(list)
    for n in R.ev: r[n.part].append(n.m)
    print('版',v,'楽章',k,'小節',len(R.B),'音',len(R.ev),'未解決',[(b.no,b.page,R.M[b.sys].lab[i]) for b in R.B for i in b.bad][:30],dict(R.log)); print(' 音域',{p:(min(x),max(x),len(x)) for p,x in r.items()}); print(' 反復',R.rep,len(R.order)); print(' 名前なし',[(s.page,s.lab.count('')) for s in R.M if '' in s.lab][:10])
