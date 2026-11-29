#!/bin/bash
# sweep3.sh b AMAX : C-eval of the conjectured D = {} rules for a = b+3 (E=(-2,b-1),(-1,1)) and a = b-3 (E=(-2,2),(-1,1)) mod 2b
b=$1; for cl in $((b+3)) $((b-3)); do
  if [ $cl -eq $((b+3)) ]; then E="-2,$((b-1));-1,1"; else E="-2,2;-1,1"; fi
  a=$cl; [ $a -lt 3 ] && a=$((a+2*b)); bad=0; n=0
  while [ $a -le $2 ]; do r=$(EVAL=1 D="" E="$E" nice -n 15 ../anneal $b $a 1 0 0|awk '{print $2}'); n=$((n+1)); [ "$r" = cost=0 ] || { bad=$((bad+1)); echo "  FAIL b=$b a=$a $r"; }; a=$((a+2*b)); done
  echo "b=$b class=$cl n=$n bad=$bad"; done
