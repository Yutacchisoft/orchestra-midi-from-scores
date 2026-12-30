# 上下で傾きの違うページ: half.py 絵.png 分け目(0〜1) 段の数 出力.txt。半分を白くして別々に読み、つなぐ
import sys,subprocess; from PIL import Image
i=Image.open(sys.argv[1]).convert('L'); y=int(i.height*float(sys.argv[2])); ns=int(sys.argv[3]); out=[]; hd=None
for k,box in enumerate(((0,y,i.width,i.height),(0,0,i.width,y))):
    best=None
    for a in (0,-.15,.15,-.3,.3,-.5,.5):
        j=i.copy(); j.paste(255,box); j=j.rotate(a,resample=Image.BICUBIC,fillcolor=255); j.save(f'rot/h{k}.pgm'); t=subprocess.run(['./scan',f'rot/h{k}.pgm','1.09'],capture_output=True,text=True).stdout.rstrip('\n').split('\n'); n=int(t[0].split()[-1])
        if best is None or abs(n-ns)<abs(best[0]-ns): best=(n,a,t)
        if n==ns: break
    print('上下'[k],best[0],best[1],best[2][0]); hd=hd or best[2][0]; out+=best[2][1:]
open(sys.argv[4],'w').write('\n'.join([hd]+out)+'\n')
