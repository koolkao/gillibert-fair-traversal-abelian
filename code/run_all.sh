#!/bin/sh
# Reproduces code/*.out (Python 3.9 or later, standard library only; do not use python -O). Run from anywhere.
set -e
cd "$(dirname "$0")"
python3 ftab.py > ftab.out
python3 exhaust.py > exhaust.out
python3 nonnormal_witness.py > nonnormal_witness.out
