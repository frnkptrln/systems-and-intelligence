"""abteile_eps.py -- Nachtrag nach Pruefung (Nr. 5): Abteile im Grenzfall eps -> 0.

Fuer die 39 Wandklassen, n = 10 und 12, m = 2..4 (wie abteile_k4.py) werden pi bei eps = 1e-4 und 1e-5 mit `markov`
(GTH) gerechnet und `abteil` aufgerufen. Zusammen mit eps = 1e-3 und 1e-2 aus abteile_k4.csv entsteht je
Konfiguration der Verlauf von I(B;O|A), max F, max D und P(A) in eps.
usage: python abteile_eps.py pi      (nur pi rechnen)
       python abteile_eps.py run     (abteil laufen lassen und auswerten)
Ausgabe: lab/experiments/self_image/automata/abteile_grenzfall.csv
"""
import os
import sys
import time

import numpy as np
import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402
import abteile_k4 as ak  # noqa: E402

SMALL = [1e-4, 1e-5]

if __name__ == '__main__':
    W = ak.wall_words()
    t0 = time.time()
    if sys.argv[1] == 'pi':
        for n in (10, 12):
            for rule in W:
                for eps in SMALL:
                    pc.compute(rule, n, eps)
            print('pi fertig n =', n, f'{time.time() - t0:.1f}s', flush=True)
        sys.exit(0)
    rows = []
    for rule, (L, R) in W.items():
        for n in (10, 12):
            for m in (2, 3, 4):
                for eps in SMALL:
                    S, _ = ak.run(rule, n, m, L, R, eps)
                    for s in S:
                        rows.append(dict(zip(ak.SCOLS, s)))
    new = pd.DataFrame(rows).drop(columns='tag')
    for c in ['rule', 'n', 'm', 'nA', 'nO', 'nBfree']:
        new[c] = new[c].astype(int)
    old = pd.read_csv(os.path.join(OUT, 'abteile_k4.csv'), dtype={'Lword': str, 'Rword': str})
    old = old[(old.n.isin([10, 12])) & (old.eps.isin([0.001, 0.01]))].drop(columns=['Lword', 'Lcol', 'Rword', 'Rcol'])
    A = pd.concat([old, new], ignore_index=True)
    A = A[A.status == 'ok']
    for c in ['eps', 'P_A', 'I_BO_A', 'I_BE', 'maxD', 'maxF', 'maxL']:
        A[c] = pd.to_numeric(A[c])
    P = A.pivot_table(index=['rule', 'n', 'm'], columns='eps', values=['I_BO_A', 'maxF', 'maxD', 'P_A'])
    P.columns = [f'{a}_{b:g}' for a, b in P.columns]
    P = P.reset_index()
    P['korreliert_1e-3'] = P['I_BO_A_0.001'] > 1e-3
    P['korrelation_bleibt'] = P['I_BO_A_1e-05'] > 1e-3
    P['F_durch_I_1e-5'] = P['maxF_1e-05'] / P['I_BO_A_1e-05']
    P['F_faellt'] = (P['maxF_1e-05'] < P['maxF_0.0001']) & (P['maxF_0.0001'] < P['maxF_0.001'])
    P['PA_faellt'] = P['P_A_1e-05'] < P['P_A_0.001'] / 10
    nontriv = P['I_BO_A_1e-05'].abs() > 1e-12
    P['bild_groesser_bei_allen_eps'] = nontriv & np.all([P[f'maxF_{e:g}'] > P[f'I_BO_A_{e:g}'] for e in (0.001, 0.0001, 1e-05)], axis=0)
    P.to_csv(os.path.join(OUT, 'abteile_grenzfall.csv'), index=False)
    k = P[P['korreliert_1e-3']]
    print('korreliert bei 1e-3:', len(k), ' bleibt bis 1e-5:', int(k.korrelation_bleibt.sum()),
          ' verschwindet:', int((~k.korrelation_bleibt).sum()))
    kb = k[k.korrelation_bleibt]
    print('max F/I bei 1e-5 (bleibt):', float(kb['F_durch_I_1e-5'].max()), ' F faellt in', int(kb.F_faellt.sum()), 'von', len(kb))
    print('verschwindet:', k[~k.korrelation_bleibt][['rule', 'n', 'm']].values.tolist())
    print('P(A) faellt (korreliert):', k[k.PA_faellt][['rule', 'n', 'm']].values.tolist())
    print('Bild groesser bei allen eps:', P[P.bild_groesser_bei_allen_eps][['rule', 'n', 'm', 'I_BO_A_0.001', 'maxF_0.001',
                                                                         'I_BO_A_1e-05', 'maxF_1e-05']].to_string())
    print(f'{time.time() - t0:.1f}s')
