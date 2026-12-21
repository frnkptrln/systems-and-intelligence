"""sweep.py -- Teile 1 bis 4: alle 88 Klassen, Bloecke m = 2..4, eps in {0.001, 0.01, 0.1}, Horizont k = 0..K.

Ruft `selfimage` (C) fuer jede Regel und jedes eps auf und sammelt die Profile in
lab/experiments/self_image/automata/profile/profile_n{n}.csv, die Residuen von pi in
lab/experiments/self_image/automata/profile/pi_residuals_n{n}.csv.

usage: python sweep.py n [K]
"""
import io
import os
import sys
import subprocess
import time

import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402

PROF = os.path.join(OUT, 'profile')


def run(rule, n, eps, K=24, mlist='2,3,4'):
    f = pc.pi_path(rule, n, eps)
    r = subprocess.run([os.path.join(CODE, 'selfimage'), str(rule), str(n), repr(float(eps)), f, str(K), mlist],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    df = pd.read_csv(io.StringIO(r.stdout))
    res = [ln.split() for ln in r.stderr.splitlines() if ln.startswith('RES ')]
    rr = dict(rule=int(res[0][1]), n=int(res[0][2]), eps=float(res[0][3]), residual_L1=float(res[0][4]),
              H_pi=float(res[0][5]), min_pi=float(res[0][6]), pi_file=f)
    return df, rr


if __name__ == '__main__':
    n = int(sys.argv[1])
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    os.makedirs(PROF, exist_ok=True)
    t0 = time.time()
    frames, res = [], []
    for rule in pc.reps():
        for eps in pc.EPS:
            df, rr = run(rule, n, eps, K)
            frames.append(df)
            res.append(rr)
    pd.concat(frames).to_csv(os.path.join(PROF, f'profile_n{n}.csv'), index=False)
    pd.DataFrame(res).to_csv(os.path.join(PROF, f'pi_residuals_n{n}.csv'), index=False)
    print('fertig n =', n, f'{time.time() - t0:.1f}s', 'max Residuum', max(r['residual_L1'] for r in res))
