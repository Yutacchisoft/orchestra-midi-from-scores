#!/bin/zsh
# scan1.sh 曲 ページ
d=$1; n=$2; [ -s sc/${d}_$n.txt ] && exit 0
./render ../dl_${d}_print/s.pdf sc/$d ${Z:-4} $n >/dev/null && python3 -c "from PIL import Image; Image.open('sc/${d}_$n.png').convert('L').save('sc/${d}_$n.pgm')" && ./scan sc/${d}_$n.pgm ${OUT:-1.09} > sc/${d}_$n.tmp && mv sc/${d}_$n.tmp sc/${d}_$n.txt; rm -f sc/${d}_$n.pgm sc/${d}_$n.png
