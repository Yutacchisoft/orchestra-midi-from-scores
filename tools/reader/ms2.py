import sys
import omr; from omr import *; from notes2 import *; from ms import read_ms
P=__import__('os').environ.get('SCORE_DIR','.')+'/'
def movements(fn):
    S=read_ms(fn); M=[];t=0; x_=min(s.x0 for s in S)
    for s in S:
        if s.num==str(s.page) and s.ui==0 and s.x0>x_+20: s.num='' # ページ番号を小節番号と取り違えない
        if not M or (s.num=='' and t>5 and any(re.match(r'(Violins?|Violoncellos?|Flute|Violin Solo) ?\d?$',l) for l in s.lab)) or (s.num=='' and t>5 and s.x0>x_+30): M.append([]); t=0
        M[-1].append(s); t+=len(s.bars)
    fl=next((s.lab for s in S if all(s.lab)),None) # 名前が最初の系にしか印刷されない総譜
    for s in S:
        if fl and not any(s.lab) and len(s.S)==len(fl): s.lab=list(fl)
        for w in s.tx: # cre - scen - do
            if w.t.rstrip(' -')=='cre': w.t='cresc.'; w.x1=max([q.x1 for q in s.tx if q.t.strip(' -')=='do' and abs(q.y-w.y)<1 and q.x>w.x] or [w.x1])
    return M
def pickup(b):
    v=[]
    for i,e in enumerate(b.ev):
        E=[x for x in e if not x.small]
        if not E or len(E)==1 and E[0].kind=='r' and E[0].k=='R1' or b.rep[i]: continue
        if all(q.x-p.x>.9*b.S.sp for p,q in zip(E,E[1:])): v.append(sum(x.d for x in E))
    c=Counter(v).most_common(1)
    if c and c[0][0]<b.len and c[0][1]>=.8*len(v) and (len(v)>=2 or len(b.ev)<=3): b.len=c[0][0]; b.short=True
def run(M):
    B,rep=build(M,'ms')
    for b in B: pickup(b); solve(b)
    return B,rep
if __name__=='__main__':
    for k,M in enumerate(movements(P+f'dl_{sys.argv[1]}/s.pdf'),1):
        if len(sys.argv)>2 and k!=int(sys.argv[2]): continue
        B,rep=run(M); n0={};t=0; bad=[]
        for s in M:
            if s.num and int(s.num)!=t+1: bad.append((s.page,s.num,t+1))
            t+=len(s.bars)
        print('楽章',k,'小節',len(B),'番号違い',bad[:6],'音のある段',sum(1 for b in B for o in b.out if o not in([],'rep')),'未解決',sum(len(b.bad) for b in B),'位置',sum(len(b.fix) for b in B),'2声',sum(len(getattr(b,'two',[])) for b in B),'短い小節',[(b.no,str(b.len)) for b in B if hasattr(b,'short')],'拍子',[(b.no,str(b.len)) for a,b in zip([None]+B,B) if a is None or a.len!=b.len][:14])
        print('   警告',Counter(r[2] for r in rep),[r for r in rep if r[2]!='点'][:8]); print('   未解決',[(b.no,b.page,i,M[b.sys].lab[i],str(sum(e.d for e in b.ev[i] if not e.small)),str(b.len)) for b in B for i in b.bad][:12])
