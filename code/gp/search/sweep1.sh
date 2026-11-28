#!/bin/bash
# usage: sweep1.sh m k a b  -- two-run search (multirun.c) over odd T = 3..min(77,(m+1)/3); on the first hit, emit a
# verified certificate cert_<m>_<k>.json via emit.py.  Output: sw_<m>_<k>.out
cd "$(dirname "$0")"
m=$1; k=$2; a=$3; b=$4; TM=$(( (m+1)/3 )); [ $TM -gt 77 ] && TM=77
out=sw_${m}_${k}.out; : > $out
for T in $(seq 3 2 $TM); do
  ./multirun $a $b $T v > tmp_${m}_${k}.txt
  if grep -q "runs" tmp_${m}_${k}.txt; then
    cfg=$(grep -m1 "runs" tmp_${m}_${k}.txt); ends=$(grep -m1 -B1 "runs" tmp_${m}_${k}.txt | head -1)
    echo "HIT T=$T $cfg $ends" >> $out
    kk=$(echo "$cfg" | sed 's/.*kk=\([0-9]*\).*/\1/')
    set -- $(echo "$cfg" | sed 's/.*runs (\([0-9]*\),\([0-9]*\)) (\([0-9]*\),\([0-9]*\)).*/\1 \2 \3 \4/')
    python3 emit.py $m $k $kk $1 $2 $3 $4 $(echo $ends | awk '{print $2, $3}') >> $out 2>&1
    echo "END $m $k hit" >> $out; exit 0
  fi
  echo "T=$T none" >> $out
done
echo "END $m $k none (T<=$TM)" >> $out
