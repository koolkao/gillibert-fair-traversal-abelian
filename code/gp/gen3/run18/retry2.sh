#!/bin/bash
# retry2.sh b c W HP seed iters timeout : one anneal2 run (horizontal+vertical dominoes); FOUND -> found2_b<b>.txt
b=$1; c=$2; a=$c; while [ $a -le $b ]; do a=$((a+2*b)); done
r=$(HP=$4 timeout $7 nice -n 15 ./anneal2 $b $a 3 $5 $6 $3 2>/dev/null)
if [[ $r == FOUND* ]]; then echo "c=$c $r" >> found2_b$b.txt; fi; echo "c=$c W=$3 HP=$4 seed=$5 ${r:-TIMEOUT}" >> retry2.log
