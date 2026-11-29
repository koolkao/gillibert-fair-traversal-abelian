#!/bin/bash
# run_b3.sh b P TO : anneal3 (units, UP=80, W=3) on every class c of a mod 2b coprime to b, P parallel, TO s timeout,
# up to 3 seeds per class (stop at first FOUND) -> found3_b<b>.txt (anneal3 format), log run_b3.log
b=$1; P=${2:-6}; TO=${3:-1800}
python3 -c "
from math import gcd
for c in range(1,2*$b,2):
  if gcd(c,$b)==1: print(c)" | xargs -P $P -I{} sh -c 'for s in 41 42 43; do grep -q "^c={} " found3_b'$b'.txt 2>/dev/null && break; ./retry3.sh '$b' {} 3 80 $s 20000000 '$TO'; done'
echo "RUNB3DONE $b" >> retry3.log
