#!/bin/bash
# persist.sh b c W UP seed0 : keep running anneal3 seeds seed0, seed0+1, ... (3600 s each) until class c of b is in found3_b<b>.txt
b=$1; c=$2; s=$5
while ! grep -q "^c=$c " found3_b$b.txt 2>/dev/null; do ./retry3.sh $b $c $3 $4 $s 40000000 3600; s=$((s+1)); [ $s -gt $(( $5 + 12 )) ] && break; done
