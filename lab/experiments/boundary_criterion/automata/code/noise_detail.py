"""noise_detail.py -- Teil 4 ausfuehrlich: e(eps) auf feinem Gitter fuer n = 8, 10, 12 und Mehrschritt-Leck.
usage: python noise_detail.py
Schreibt noise_detail_grid.csv und noise_multistep.csv in den Ordner automata/.
"""
import sys, os, time
import numpy as np, pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import noise_info as ni
import abteile as ab
import noise_table as nt

RULES = [4, 128, 108, 73, 33, 37, 110, 30, 90, 184]
EPS_GRID = np.round(np.logspace(-4, np.log10(0.5), 25), 8)


def grid():
    pr = ab.proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    rows = []
    t0 = time.time()
    for rule in RULES:
        tabs = nt.ain_tables(pr.get(rule))
        for n in (8, 10, 12):
            for eps in EPS_GRID:
                pi = ni.stationary(rule, n, float(eps))
                for k in (1, 2, 3, 4):
                    pW = ni.window_marginal(pi, n, k + 2)
                    r = ni.block_info(rule, pW, k, float(eps), Ain=tabs[k])
                    rows.append(dict(rule=rule, n=n, eps=float(eps), k=k, **r))
            print(rule, n, f'{time.time()-t0:.1f}s', flush=True)
        pd.DataFrame(rows).to_csv(os.path.join(OUT, 'noise_detail_grid.csv'), index=False)


def multistep(n=10, smax=20):
    pr = ab.proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    rows = []
    for rule in RULES:
        tabs = nt.ain_tables(pr.get(rule))
        for eps in (0.001, 0.01, 0.1):
            for k in (2, 4):
                res = ni.multistep_leak(rule, n, eps, k, smax, Ain=tabs[k])
                for r in res:
                    rows.append(dict(rule=rule, n=n, eps=eps, k=k, **r))
        print('multistep', rule, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'noise_multistep.csv'), index=False)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'both'
    if what in ('grid', 'both'):
        grid()
    if what in ('multi', 'both'):
        multistep()
