from bach import *
bars,N,warn,ties=build(); assert not warn and len(bars)==71
# 印刷譜(Bach-Gesellschaft 30巻)に合わせた2か所: 24小節のバイオリン(繰り返しを書き開いたときの着地)、53小節のテノール
fix=[(0,24,79,67),(1,24,71,59),(6-1,53,64,59)]; n0=0
for i,b,o,m in fix:
    for n in N[i]:
        if n['bar']==b and n['m']==o and (i<5 or n['t']%3==2): n['m']=m; n0+=1
assert n0==3
PART=['Vn1','Vn2','Va','S','A','T','B','Vc']; base=dict(Vn1=72,Ob=58,Vn2=58,Va=58,S=100,A=90,T=90,B=92,Vc=66,Cb=60,Tp=60)
sing={n['bar'] for n in N[3]}; out=[]
ph=[]                                                     # 合唱のひと息ごと
for b in sorted(sing):
    if ph and b==ph[-1][1]+1 and b not in(12,27,43,49,55): ph[-1][1]=b
    elif ph and b==ph[-1][1]+1: ph[-1][1]=b
    else: ph.append([b,b])
def shape(b,t):
    for a,z in ph:
        if a<=b<=z: x=float(t-(a-1)*3)/((z-a+1)*3); return 7*(1-(2*x-.9)**2)
    return 0
for i,L in enumerate(N):
    tied={id(n['tie']) for n in L if n['tie']}
    for n in L:
        if id(n) in tied: continue
        d=n['d'];q=n
        while q['tie']: q=q['tie']; d+=q['d']
        t=n['t']; p=PART[i]; f=t%1
        if i in(1,2,7) or i>2:                             # 付点は9/8の3連に合わせる(バッハの時代の習慣)
            if n['d']==Q(1,4) and f==Q(3,4) and i in(1,2,7): t+=Q(2,3)-Q(3,4); d+=Q(1,12)
            elif n['d']==Q(3,4) and f==0: d-=Q(1,12)
        v=base[p]+shape(n['bar'],n['t'])*(1 if 3<=i<=6 else .3)+(4 if n['t']%3==0 else 1 if f==0 else -4)
        if i in(0,1,2,7) and n['bar'] in sing: v-=5
        last=n['bar']==71
        if 3<=i<=6: g=d*Q(97,100) if not any(abs(m['t']-(n['t']+n['d']))<Q(1,100) for m in L) else d*Q(99,100)
        elif n['leg']: g=d
        elif i==0: g=d*Q(94,100)
        elif d<Q(1,2): g=d*Q(85,100)
        else: g=d*Q(90,100)
        if last: g=d*Q(13,10)
        A=[(p,n['m'],v)]
        if i==0: A.append(('Ob',n['m'],base['Ob']+v-base['Vn1']))
        if i==7: A.append(('Cb',n['m']-12 if n['m']-12>=26 else n['m'],v-6))
        for q0,m,w in A: out.append((t,g,q0,m,round(w)))
        if i==3:                                           # トランペットは合唱の旋律を重ねる(印刷譜)。トリルは印刷譜の位置
            w=round(base['Tp']+shape(n['bar'],n['t'])*.6)
            tr=(n['bar'] in(16,31) and n['t']%3==2) or (n['bar'] in(54,59) and n['d']==2)
            if tr:
                u=Q(1,8); k=int(n['d']/u)-(4 if n['d']==2 else 2); 
                for j in range(k): out.append((n['t']+u*j,u*Q(97,100),'Tp',n['up'] if j%2==0 else n['m'],w-(0 if j else -3)-4))
                out.append((n['t']+u*k,n['d']-u*k-Q(1,20),'Tp',n['m'],w-3))
            else: out.append((t,g,'Tp',n['m'],w))
out.sort(key=lambda o:(o[0],o[2],o[3])); q=lambda x:round(float(x)*1920)
tempo=[(0,72),(70*3-3,70),(70*3-2,66),(70*3-1,60),(70*3,56)]
J=dict(title='バッハ 主よ、人の望みの喜びよ BWV147 第6・10曲',ppq=1920,notes=[[q(t),max(1,q(g)),p,m,v] for t,g,p,m,v in out],ctl=[],tempo=[[q(a),b] for a,b in tempo],prog=[],meter=[[0,6]],length=q(71*3))
open('bach.score','wb').write(zlib.compress(json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(),9))
print('合唱の区切り',ph,'音',len(out),Counter(o[2] for o in out),'強さ',min(o[4] for o in out),max(o[4] for o in out))
# 響きの検査: 拍の頭で半音のぶつかりが続く所を挙げる
for b in range(213):
    S={(p,m) for t,g,p,m,v in out if t<=b<t+g}; pc=[m%12 for p,m in S if p!='Tp']
    if len({x for x in pc for y in pc if (x-y)%12==1})>1: print('要確認',b//3+1,b%3+1,sorted((p,NN[m%12]) for p,m in S))
