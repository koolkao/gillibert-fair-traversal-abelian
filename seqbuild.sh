#!/bin/bash
# sequential build (one Lean process at a time: each generated module needs ~6 GB)
cd "$(dirname "$0")"
date -u
for t in FTAbelian GDProduct FTProduct GDAbelian FTDihedral FTPower FTGP FTGPNeg FTGP102 FTGPCert FTGPFam FTGPFamSteps $(ls FTGPB*.lean | sed 's/.lean//' | sort -V) FTGPUnifA FTGPUnifB FTGPUnifG FTGPUnifC FTGPUnifD FTGPUnifE FTGPUnifF FTGPUnifT FTGPUnifJ FTGPUnifJ8 FTGPUnifJ10 FTGPUnifJ14 FTGPUnifJ16 FTGPUnifK8 FTGPUnifK10 FTGPUnifK14 FTGPUnifK16 Check; do
  lake build $t || { echo "FAILED $t"; exit 1; }
done
echo "exit 0"; date -u
