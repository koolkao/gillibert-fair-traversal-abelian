#!/bin/bash
# famrun.sh b outdir : generate the Lean family file for every class of rules_b<b>.txt (famdrv.py with GEN3=1)
cd "$(dirname "$0")/../lean-gen"; b=$1; G=$2
cls=$(python3 -c "
import sys; sys.path.insert(0,'../gen3'); import rules; print(' '.join('$b:%d'%c for c in sorted(rules.RULES[$b])))")
GEN3=1 nice -n 10 python3 famdrv.py $G/GP$b.lean $cls > $G/famdrv$b.out 2>&1
