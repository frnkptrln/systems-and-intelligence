#!/bin/sh
# run_all.sh -- the whole study in order, one process at a time, low priority.
# Every step is resumable: finished parts (pi_cache/, profile/parts*/) are skipped, so the script can simply be started
# again after an interruption.  From nothing the run takes about 45 minutes on two shared cores (largest steps: the
# stationary distributions for 12 cells, about 11 minutes, and the ring of 16 cells, about 17 minutes).
# usage: sh run_all.sh [recheck]
#        with "recheck": also compile anew, recompute the parts and compare them with the stored ones (recheck.py)
cd "$(dirname "$0")" || exit 1
set -e
L=../logs
mkdir -p $L
step() { echo "$(date +%H:%M:%S) $1"; }
step build;            sh build.sh
step "run_pi";         nice -n 10 python3 run_pi.py 6 7 8 9 10 11 12 >> $L/run_pi.log 2>&1       # pi_cache/, pi_log.csv
step "sweep";          nice -n 10 python3 sweep.py 6 7 8 9 10 11 12  >> $L/sweep.log 2>&1        # profile/profile_n*.csv, stat_n*.csv
step "sweep_k48";      nice -n 10 python3 sweep_k48.py               >> $L/sweep_k48.log 2>&1    # profile/profile_k48_n12.csv
step "sweep_gross";    nice -n 10 python3 sweep_gross.py 14 16       >> $L/sweep_gross.log 2>&1  # profile/profile_u_n14.csv, _n16.csv
step "unbedingt";      nice -n 10 python3 sweep_unbedingt.py 6 7 8 9 10 11 12 >> $L/sweep_unbedingt.log 2>&1   # profile/unbedingt_n*.csv
step "run_exakt";      nice -n 10 python3 run_exakt.py               >> $L/exakt.log 2>&1        # exakt_nullen.csv
step "run_privat";     nice -n 10 python3 run_privat.py              >  $L/privat.log 2>&1       # privat_ohne_rauschen.csv
step "waende";         nice -n 10 python3 waende.py                  >  $L/waende.log 2>&1       # privat_waende.csv
step "forward checks"; sh run_forward.sh                             >  $L/forward.log 2>&1      # forward_check.csv
step "analysis";       nice -n 10 python3 analysis.py                >  $L/analysis.log 2>&1     # zusammenfassung.csv, anordnungen.csv, klassenzahlen.csv, unbedingt_anordnungen.csv
step "checks";         nice -n 10 python3 checks.py                  >  $L/checks.log 2>&1       # checks.csv
if [ "$1" = "recheck" ]; then
  step "recheck";      nice -n 10 python3 recheck.py                 >  $L/recheck.log 2>&1      # recheck.csv
fi
step "tables";         nice -n 10 python3 tables.py                  >  $L/tables.log 2>&1       # tabellen/*.csv
step "report";         nice -n 10 python3 make_report.py                                         # report.md, tabellen/t12_dokumentzahlen.csv
step done
