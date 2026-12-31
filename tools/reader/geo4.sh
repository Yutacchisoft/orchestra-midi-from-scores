# 第4楽章を段の並びごとに重ねる: zsh geo4.sh [直しの部品] (環境 DP など)
python3 -c "
from nin4 import LAY
for i,l in enumerate(LAY): print(i,l[0],l[1],l[2],l[3],','.join(l[4].split()))" | while read i a z lo hi n; do
 case $i in 0) st='6=78,7=89,8=102';; *) st='';; esac
 [ -n "$ONLY" ] && [[ " $ONLY " != *" $i "* ]] && continue
 (ST=$st LAYN=$n MOD=${1:-nin4} DP=${DP:-1} LO=$lo HI=$hi TAG=_$i NB=0 python3 cmpp.py nin 4 $a $z $n > ninimg/g4_$i.txt 2>&1) &
 while [ $(jobs -r | wc -l) -ge 6 ]; do sleep .3; done
done; wait
for i in ${=ONLY:-0 1 2 3 4 5 6 7 8}; do echo "== $i"; cut -c1-420 ninimg/g4_$i.txt | tail -8; done
