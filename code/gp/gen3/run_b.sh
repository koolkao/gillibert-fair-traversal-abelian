#!/bin/bash
# usage: run_b.sh b ninst iters  -> rules_b<b>.txt (one FOUND/NONE line per class), parallel over classes
b=$1; ni=${2:-3}; it=${3:-2000000}; cd "$(dirname "$0")"
out=rules_b$b.txt; : > $out
for c in $(seq 1 2 $((2*b-1))); do
  python3 -c "import math,sys; sys.exit(0 if math.gcd($c,$b)==1 else 1)" || continue
  a=$c; while [ $a -le $b ]; do a=$((a+2*b)); done
  ( for s in 1 2 3 4 5 6; do r=$(timeout 600 nice -n 15 ./anneal $b $a $ni $s $it 3 2>/dev/null); if [[ $r == FOUND* ]]; then echo "c=$c $r" >> $out; exit; fi; done; echo "c=$c NONE" >> $out ) &
done; wait
