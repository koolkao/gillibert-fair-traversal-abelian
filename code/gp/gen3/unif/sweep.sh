#!/bin/bash
# sweep.sh BMIN BMAX AMAX: C-eval (anneal EVAL mode) of the c1rules classes for every even b, every a in the class <= AMAX
# needs the binary ../anneal (cc -O2 -o anneal anneal.c -lm in code/gp/gen3); outputs: sweep_4_60_401.txt, sweep_62_100_801.txt
cd "$(dirname "$0")"
for b in $(seq $1 2 $2); do python3 c1rules.py $b | while read l; do
  cl=$(echo $l|sed 's/c=\([0-9]*\) .*/\1/'); D=$(echo "$l"|sed -n 's/.* D=\([^ ]*\) E=.*/\1/p'); E=$(echo "$l"|sed 's/.* E=//')
  a=$cl; [ $a -lt 3 ] && a=$((a+2*b)); bad=0; n=0
  while [ $a -le $3 ]; do r=$(EVAL=1 D="$D" E="$E" nice -n 19 ../anneal $b $a 1 0 0|awk '{print $2}'); n=$((n+1)); [ "$r" = cost=0 ] || { bad=$((bad+1)); echo "  FAIL b=$b a=$a $r"; }; a=$((a+2*b)); done
  echo "b=$b class=$cl n=$n bad=$bad"; done; done
