# 第九 第1楽章: 声部ごとの名前(voice)と、印刷譜17段の名前(staff)
from nin import *
def voice(l,k=0):
    p,_=ninpart(l); s=l.strip(); d=re.findall(r'\d',s); d=int(d[0]) if d and p not in('Vn1','Vn2') else 1
    if p=='Hn': return 'Hn'+str(d+2 if ('♭' in s and d<3 and k!=3) else d)
    if p=='Tb': return 'Tb2' if re.search('^t|tenor|trb\\. t',s,re.I) and not re.search('alto',s,re.I) else 'Tb1'
    return p+str(d) if p in('Fl','Ob','Cl','Fg','Tp') else p
def staff(v): return {'Hn1':'Hn1','Hn2':'Hn1','Hn3':'Hn2','Hn4':'Hn2','Tp1':'Tp','Tp2':'Tp','Tb1':'Tb','Tb2':'Tb'}.get(v,v)
def named(v,k=1):
    R=load(v,k)
    for n in R.ev: n.v=voice(R.M[n.si].lab[n.i])
    return R
def rd(v,k): # 声部ごとに番号が分かれるようにして読む（変ロ調のホルンは3・4番）
    dvo.MV=0; M=mov(v,k)
    for s in M:
        if (v,k)==(1,2) and s.page==67 and '' in s.lab: s.lab[s.lab.index('')]='B♭ Hn. 1' # 段の名前が抜けている
        for i,l in enumerate(s.lab):
            if ninpart(l)[0]=='Hn' and ('E♭' in l if k==3 else '♭' in l) and re.findall(r'\d',l)[:1] in(['1'],['2']): s.lab[i]=re.sub(r'\d',lambda m:str(int(m[0])+2),l,count=1)
    R=perform(M,ninpart); R.M=M
    for n in R.ev:
        n.v=voice(M[n.si].lab[n.i],k)
        if k==2 and n.v in('Tb1','Tb2'): n.v='Tb' # 第2楽章で吹くのは1人だけ
        if (v,k)==(1,3) and n.v=='Tim' and n.m==47: n.m=46 # 太鼓は変ロに合わせる。ふつうのロで書かれている
    R.uid={n.v:n.uid for n in R.ev}; return R
def written(k=1):
    import os
    R=rd(int(os.environ.get('VER','1')),k)
    for n in R.ev: n.part=staff(n.v)
    return R
