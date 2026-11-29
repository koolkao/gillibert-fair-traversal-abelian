#!/bin/bash
# empty1.sh b c : does D = {} (row only) admit ends (W=3) for a0, a0+2b, a0+4b of class c mod 2b?
b=$1; c=$2; a=$c; [ $a -lt $b ] && a=$((a+2*b))
r=$(FIRST=1 D="" nice -n 15 ../unif/ends $b 3 $a $((a+2*b)) $((a+4*b)) | head -1)
echo "b=$b c=$c $r"
