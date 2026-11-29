#!/bin/bash
# sweepU.sh b AMAX : conjectured rule for a = 2b-3 (mod 2b), 3 !| b: D = {v(0,t), v(-1,t+1) : t = 2 mod 4, 2 <= t <= b-3},
# ends (-3,5),(0,5) if b = 2 mod 4, (-2,-1),(1,0) if 4 | b.  C-eval every a >= 3 of the class up to AMAX.
b=$1; cl=$((2*b-3)); D=""; for t in $(seq 2 4 $((b-3))); do D="$D;0,$t;-1,$((t+1))"; done; D=${D#;}
if [ $((b%4)) -eq 2 ]; then E="-3,5;0,5"; else E="-2,-1;1,0"; fi
a=$cl; bad=0; n=0
while [ $a -le $2 ]; do r=$(EVAL=1 D="$D" E="$E" nice -n 15 ../anneal $b $a 1 0 0|awk '{print $2}'); n=$((n+1)); [ "$r" = cost=0 ] || { bad=$((bad+1)); echo "  FAIL b=$b a=$a $r"; }; a=$((a+2*b)); done
echo "b=$b class=$cl E=$E n=$n bad=$bad"
