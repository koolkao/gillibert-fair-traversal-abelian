#!/bin/bash
# sweepK.sh b AMAX : conjectured rule (K) for a = 3 (mod 2b), 3 !| b: D = {v(-1,t), v(0,t+1) : t = 1 mod 4, 1 <= t <= b-3},
# ends (-2,b),(-1,-1) if b = 2 mod 4; (-2,b+1),(-1,-1) if b = 4 mod 12; (-3,-1),(0,b+1) if b = 8 mod 12. C-eval every a >= 3.
b=$1; cl=3; D=""; for t in $(seq 1 4 $((b-3))); do D="$D;-1,$t;0,$((t+1))"; done; D=${D#;}
if [ $((b%4)) -eq 2 ]; then E="-2,$b;-1,-1"; elif [ $((b%12)) -eq 4 ]; then E="-2,$((b+1));-1,-1"; else E="-3,-1;0,$((b+1))"; fi
a=$cl; bad=0; n=0
while [ $a -le $2 ]; do r=$(EVAL=1 D="$D" E="$E" nice -n 15 ../anneal $b $a 1 0 0|awk '{print $2}'); n=$((n+1)); [ "$r" = cost=0 ] || { bad=$((bad+1)); echo "  FAIL b=$b a=$a $r"; }; a=$((a+2*b)); done
echo "b=$b class=$cl E=$E n=$n bad=$bad"
