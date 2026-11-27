#!/bin/sh
# Reproduces geobig_5_60.out, geobig_5_60.summary and lemmas_5_40.out in a few minutes (Python 3.9 or later, standard
# library only, and a C compiler). These are sanity checks of Theorem 4 (NOTE.md section 5), not part of its proof.
# Every step fails loudly: geobig exits 1 on a violation or a rejected input, check_lemmas.py exits 1 on a failure.
# The larger runs (hours): python3 gen4.py 61 200 > g.txt && FMT=adj ./geobig 1e9 < g.txt   and
#                          python3 check_lemmas.py 41 64
set -e
cd "$(dirname "$0")"
cc -O2 -o geobig geobig.c
python3 gen4.py 5 60 > g5_60.tmp
FMT=adj ./geobig 1e9 < g5_60.tmp > geobig_5_60.out 2> geobig_5_60.summary
rm -f g5_60.tmp
python3 check_lemmas.py 5 40 > lemmas_5_40.out
echo "run_small.sh: all checks passed"
