#!/bin/sh
# independent forward checks on 12 cells (one process after the other)
cd "$(dirname "$0")"
rm -f ../forward_check.csv
for args in "110 0.01 6 12 2" "232 0.01 6 12 2" "7 0.01 6 12 3" "30 0.1 6 12 2" "90 0.001 6 12 3" "73 0.001 6 12 2" \
            "7 0.001 12 12 2" "7 0.01 12 12 2" "5 0.1 6 12 2"; do
  nice -n 10 python3 forward_check.py $args
done
echo forward done
