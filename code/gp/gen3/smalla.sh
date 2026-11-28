#!/bin/bash
# For each even b and odd a < b (gcd 1, a >= 3): try the class rule of rules_b<b>.txt at a (C eval), else a
# single-instance anneal; output small_b<b>.txt lines "a=<a> RULE" or "a=<a> FOUND ..." / "a=<a> NONE".
cd "$(dirname "$0")"; b=$1; out=small_b$b.txt; : > $out
for a in $(seq 3 2 $((b-1))); do
  python3 -c "import math,sys; sys.exit(0 if math.gcd($a,$b)==1 else 1)" || continue
  c=$(( a % (2*b) )); line=$(grep "^c=$c " rules_b$b.txt)
  D=$(echo "$line" | sed -n 's/.* D=\([^ ]*\) E=.*/\1/p'); E=$(echo "$line" | sed -n 's/.* E=\([^ ]*\).*/\1/p')
  r=$(EVAL=1 D="$D" E="$E" ./anneal $b $a 1 0 0 | awk '{print $2}')
  if [ "$r" = "cost=0" ]; then echo "a=$a RULE" >> $out; continue; fi
  ( for s in 1 2 3 4; do r=$(timeout 300 nice -n 15 ./anneal $b $a 1 $s 2000000 3 2>/dev/null); if [[ $r == FOUND* ]]; then echo "a=$a $r" >> $out; exit; fi; done; echo "a=$a NONE" >> $out ) &
done; wait
