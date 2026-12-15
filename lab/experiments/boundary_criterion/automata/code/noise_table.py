"""noise_table.py -- Teil 4: Eigenanteil e und Leck L fuer alle 88 Klassen (kleine Ringe, exakte Kette).
usage: python noise_table.py n eps1,eps2,... outcsv
A_in (Waende an beiden Blockraendern, bewiesen durch Woerter im Block) aus prove_m6_T8_reps.csv.
"""
import sys, os, time
import numpy as np, pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import noise_info as ni
import abteile as ab


def ain_tables(pr_rule, kmax=4):
    tabs = {}
    for k in range(1, kmax + 1):
        if pr_rule is None:
            tabs[k] = np.zeros(1 << k, bool); continue
        tab = ab.closure_table(pr_rule, k)
        tabs[k] = np.array([bool((m >> 0) & 1) and bool((m >> (k - 1)) & 1) for m in tab])
    return tabs


def main(n, epss, outcsv, rules=None):
    pr = ab.proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    d = pd.read_csv(os.path.join(OUT, 'prove_m6_T8_reps.csv'), usecols=['rule'])
    reps = sorted(d.rule.unique()) if rules is None else rules
    rows = []
    t0 = time.time()
    for rule in reps:
        tabs = ain_tables(pr.get(rule))
        for eps in epss:
            pi = ni.stationary(rule, n, eps)
            for k in range(1, 5):
                pW = ni.window_marginal(pi, n, k + 2)
                r = ni.block_info(rule, pW, k, eps, Ain=tabs[k])
                rows.append(dict(rule=rule, n=n, eps=eps, k=k, **r))
        print(rule, f'{time.time()-t0:.1f}s', flush=True)
        pd.DataFrame(rows).to_csv(outcsv, index=False)
    return pd.DataFrame(rows)


if __name__ == '__main__':
    n = int(sys.argv[1]); epss = [float(x) for x in sys.argv[2].split(',')]
    main(n, epss, sys.argv[3])
