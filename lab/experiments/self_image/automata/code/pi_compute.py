"""pi_compute.py -- stationaere Verteilungen pi fuer alle 88 Klassen (Vertreter), eps in {0.001, 0.01, 0.1}.

Gerechnet mit `markov` (GTH-Verfahren auf der Bildkette, unveraendert aus dem Bericht
lab/experiments/boundary_criterion/automata/code/markov.c uebernommen) in lab/experiments/self_image/automata/pi_cache/.
Fuer n = 12 werden die Dateien des Berichts gelesen (lab/experiments/boundary_criterion/automata/pi_cache/); ihr Residuum
||pi P - pi||_1 rechnet selfimage bei jedem Lauf selbst nach. n = 10 wird neu gerechnet und in checks.py mit
den Dateien des Berichts verglichen.

usage: python pi_compute.py n [index_lo index_hi]     (Index in der sortierten Liste der 88 Vertreter)
"""
import os
import sys
import subprocess
import time

import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
CACHE = os.path.join(OUT, 'pi_cache')
OLD = os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata', 'pi_cache')
EPS = [0.001, 0.01, 0.1]


def reps():
    d = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata', 'klassen_88.csv'))
    return sorted(int(x) for x in d.Klasse)


def fname(rule, n, eps, base=CACHE):
    return os.path.join(base, f'pi_r{rule}_n{n}_e{eps:.6g}.bin')


def pi_path(rule, n, eps):
    f = fname(rule, n, eps)
    if os.path.exists(f):
        return f
    if n == 12:
        f2 = fname(rule, n, eps, OLD)
        if os.path.exists(f2):
            return f2
    raise FileNotFoundError(f)


def compute(rule, n, eps):
    os.makedirs(CACHE, exist_ok=True)
    f = fname(rule, n, eps)
    if os.path.exists(f):
        return f
    r = subprocess.run([os.path.join(CODE, 'markov'), str(rule), str(n), repr(float(eps)), f],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    with open(f + '.log', 'w') as fh:
        fh.write(r.stdout)
    return f


if __name__ == '__main__':
    n = int(sys.argv[1])
    R = reps()
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else len(R)
    t0 = time.time()
    for rule in R[lo:hi]:
        for eps in EPS:
            compute(rule, n, eps)
        print(rule, f'{time.time() - t0:.1f}s', flush=True)
    print('fertig', n, lo, hi, f'{time.time() - t0:.1f}s')
