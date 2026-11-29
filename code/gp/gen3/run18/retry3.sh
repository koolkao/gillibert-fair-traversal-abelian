#!/bin/bash
# retry3.sh b c W UP seed iters timeout : one anneal3 run (units + vertical dominoes); FOUND -> found3_b<b>.txt
b=$1; c=$2; a=$c; while [ $a -le $b ]; do a=$((a+2*b)); done
r=$(HP=0 UP=$4 timeout $7 nice -n 15 ./anneal3 $b $a 3 $5 $6 $3 2>/dev/null)
if [[ $r == FOUND* ]]; then echo "c=$c $r" >> found3_b$b.txt; fi; echo "c=$c W=$3 UP=$4 seed=$5 ${r:-TIMEOUT}" >> retry3.log
