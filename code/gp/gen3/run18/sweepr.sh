#!/bin/bash
# sweepr.sh b class E AMAX : C-eval of D = {} with ends E for every a >= 3 of the class (mod 2b), a <= AMAX
b=$1; cl=$2; E=$3; a=$cl; [ $a -lt 3 ] && a=$((a+2*b)); bad=0; n=0
while [ $a -le $4 ]; do r=$(EVAL=1 D="" E="$E" nice -n 15 ../anneal $b $a 1 0 0|awk '{print $2}'); n=$((n+1)); [ "$r" = cost=0 ] || { bad=$((bad+1)); echo "  FAIL b=$b a=$a $r"; }; a=$((a+2*b)); done
echo "b=$b class=$cl E=$E n=$n bad=$bad"
