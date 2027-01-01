# juscan.py 作業フォルダ : 印刷譜(IMSLP #15436)の全ページから、五線・小節線・玉を機械で探す（作業フォルダ/hb/d_ページ.txt）
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
W=sys.argv[1]; os.makedirs(W+'/hb',exist_ok=True)
def one(p):
    o=f'{W}/hb/d_{p}.txt'
    if os.path.exists(o) and os.path.getsize(o): return
    subprocess.run([W+'/pdf2png',W+'/../ju_hb/a.pdf',W+'/hb/k','4',str(p)],capture_output=True); im=Image.open(f'{W}/hb/k_{p}.png').convert('L')
    r=subprocess.run([W+'/scan_ns','/dev/stdin'],input=b'P5 %d %d 255\n'%im.size+im.tobytes(),capture_output=True); open(o,'wb').write(r.stdout)
with ThreadPoolExecutor(5) as e: list(e.map(one,range(1,41)))
