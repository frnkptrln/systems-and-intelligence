"""sweep_k48.py -- robustness: the same computation with horizons up to k = 48 (n = 12, m = 2 and 3).

Writes profile/profile_k48_n12.csv (columns as profile_n12.csv).  Resumable via profile/parts_k48/.
usage: python3 sweep_k48.py
"""
import os
import subprocess
import time

import common as c
from sweep import KHEAD

if __name__ == '__main__':
    pdir = os.path.join(c.PROF, 'parts_k48')
    os.makedirs(pdir, exist_ok=True)
    n, t0 = 12, time.time()
    for rule in c.reps():
        for eps in c.EPS:
            part = os.path.join(pdir, f'n{n}_r{rule}_e{eps:.6g}.csv')
            if os.path.exists(part):
                continue
            r = subprocess.run([os.path.join(c.CODE, 'wechsel'), str(rule), str(n), repr(float(eps)),
                                c.pi_file(rule, n, eps), '48', '2,3'], capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(r.stderr)
            with open(part + '.tmp', 'w') as fh:
                fh.write(r.stdout)
            os.replace(part + '.tmp', part)
    with open(os.path.join(c.PROF, f'profile_k48_n{n}.csv'), 'w') as fk:
        fk.write(KHEAD)
        for rule in c.reps():
            for eps in c.EPS:
                with open(os.path.join(pdir, f'n{n}_r{rule}_e{eps:.6g}.csv')) as fh:
                    for ln in fh:
                        if ln.startswith('K,'):
                            fk.write(ln[2:])
    print('k48 done', f'{time.time() - t0:.1f}s', flush=True)
