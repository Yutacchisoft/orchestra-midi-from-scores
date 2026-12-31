# moscan.py 作業フォルダ : 印刷譜(IMSLP #48503)の全ページから、五線・小節線・玉を機械で探す（作業フォルダ/eu/d_ページ.txt）
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
W=sys.argv[1]; os.makedirs(W+'/eu',exist_ok=True)
def one(p):
    o=f'{W}/eu/d_{p}.txt'
    if os.path.exists(o) and os.path.getsize(o): return
    subprocess.run([W+'/pdf2png',W+'/../mo_eu/a.pdf',W+'/eu/k','3.5',str(p)],capture_output=True); im=Image.open(f'{W}/eu/k_{p}.png').convert('L')
    r=subprocess.run([W+'/scan_ns','/dev/stdin'],input=b'P5 %d %d 255\n'%im.size+im.tobytes(),capture_output=True); open(o,'wb').write(r.stdout)
with ThreadPoolExecutor(5) as e: list(e.map(one,range(1,105)))
