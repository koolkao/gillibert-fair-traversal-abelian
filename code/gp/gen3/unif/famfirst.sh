#!/bin/bash
# fam.sh b class : try D = units {v(e,t), v(-1-e,t+1)} for t = s, s+4, ..., <= b+off (e in -2..1, s in 0..3, off in -5..-1)
# with ends searched by ends.c (W=3) on a0, a0+2b; print the families that work.
cd "$(dirname "$0")"; b=$1; cl=$2; a=$cl; [ $a -lt $b ] && a=$((a+2*b))
for e in -2 -1 0 1; do for s in 0 1 2 3; do for off in -1 -2 -3 -4 -5; do
  D=""; for t in $(seq $s 4 $((b+off))); do D="$D;$e,$t;$((-1-e)),$((t+1))"; done; D=${D#;}
  r=$(FIRST=1 D="$D" nice -n 19 ./ends $b 3 $a $((a+2*b)) | head -1); [[ $r == E=* ]] && { echo "b=$b cl=$cl e=$e s=$s top=b$off $r"; exit 0; }
done; done; done
echo "b=$b cl=$cl NOFAM"
