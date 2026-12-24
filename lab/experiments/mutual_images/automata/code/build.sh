#!/bin/sh
# build.sh -- compiles the five C programs of the study into this folder.
cd "$(dirname "$0")" || exit 1
set -e
gcc -O3 -march=native -o pi_gth pi_gth.c -lm
gcc -O3 -march=native -o wechsel wechsel.c -lm
gcc -O3 -march=native -o unbedingt unbedingt.c -lm
gcc -O3 -march=native -o exakt exakt.c
gcc -O3 -march=native -o privat privat.c
echo build done
