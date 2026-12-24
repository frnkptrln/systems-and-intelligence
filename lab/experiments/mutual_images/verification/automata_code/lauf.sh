#!/bin/bash
cd "$(dirname "$0")"
r(){ [ -s out/$5.bin ] || { nice -n 10 ./pruef $1 $2 $3 $4 $6 out/$5.tmp && mv out/$5.tmp out/$5.bin; }; }
for n in 6 7 8 9 10 11 12; do for m in 2 3; do for e in 0.001 0.01 0.1; do r $n $m $e 24 p_${n}_${m}_$e 1; done; done; done
for e in 0.01 0.1 0.001; do r 12 2 $e 48 q_12_2_$e 0; done
for n in 14 16; do for e in 0.01 0.1; do r $n 2 $e 48 q_${n}_2_$e 0; done; done
[ -s out/nullen.csv ] || { nice -n 10 ./nullen out/nullen.tmp && mv out/nullen.tmp out/nullen.csv; }
echo fertig
