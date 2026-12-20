
"""sweep_mine.py -- eigene Profile aller 88 Klassen (Pruefer). Schreibt
  profile_mine_n{n}.csv  (gleiche Spalten wie profile_n{n}.csv des Berichts)
  pi_mine_n{n}.csv       (Residuum, H(pi), min pi, Bildgroesse, Abstand zu den pi-Dateien des Berichts)
  pi_mine/pi_r{rule}_n{n}_e{eps}.npy
"""
import os, sys, time
import numpy as np, pandas as pd
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import eca
EPS = [0.001, 0.01, 0.1]

def their_pi(rule, n, eps):
    base = (os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(D))), 'boundary_criterion', 'automata', 'pi_cache')
            if n == 12 else os.path.join(os.path.dirname(os.path.dirname(D)), 'automata', 'pi_cache'))
    f = f'{base}/pi_r{rule}_n{n}_e{eps:.6g}.bin'
    return np.fromfile(f, dtype=np.float64) if os.path.exists(f) else None

def run_n(n):
    os.makedirs(f'{D}/pi_mine', exist_ok=True)
    t0 = time.time()
    rows, prow = [], []
    for rule in eca.reps88():
        F = eca.fmap(rule, n)
        for eps in EPS:
            pi, M = eca.stationary(rule, n, eps)
            np.save(f'{D}/pi_mine/pi_r{rule}_n{n}_e{eps:.6g}.npy', pi)
            old = their_pi(rule, n, eps)
            d = float(np.abs(pi - old).max()) if old is not None else np.nan
            rres = eca.residual(old, F, n, eps) if old is not None else np.nan
            prow.append(dict(rule=rule, n=n, eps=eps, image=M, residual=eca.residual(pi, F, n, eps), H_pi=eca.H(pi),
                             min_pi=float(pi.min()), pi0=float(pi[0]), maxdiff_Bericht=d, residual_Bericht_eigen=rres))
            rows += eca.profile(rule, n, eps, pi)
    pd.DataFrame(rows, columns=eca.COLS).to_csv(f'{D}/profile_mine_n{n}.csv', index=False)
    P = pd.DataFrame(prow); P.to_csv(f'{D}/pi_mine_n{n}.csv', index=False)
    print(f'n={n}: {time.time()-t0:.0f}s, max Residuum eigen {P.residual.max():.1e}, max Residuum Berichts-pi (eigene Rechnung) '
          f'{P.residual_Bericht_eigen.max():.1e}, max |pi - pi_Bericht| {P.maxdiff_Bericht.max():.1e}', flush=True)
