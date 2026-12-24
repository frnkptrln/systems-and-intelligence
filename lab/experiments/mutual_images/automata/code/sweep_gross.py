"""sweep_gross.py -- robustness in the ring size: rings of 14 and 16 cells, uniform reference only (no pi needed),
blocks m = 2, 3, horizons k = 0..48, all gaps.

Writes profile/profile_u_n{n}.csv (columns as profile_n12.csv, ref = u).  Resumable via profile/parts_gross/.
usage: python3 sweep_gross.py n [n ...]
"""
import os
import subprocess
import sys
import time

import common as c
from sweep import KHEAD

if __name__ == '__main__':
    pdir = os.path.join(c.PROF, 'parts_gross')
    os.makedirs(pdir, exist_ok=True)
    for n in [int(a) for a in sys.argv[1:]]:
        t0 = time.time()
        for rule in c.reps():
            for eps in c.EPS:
                part = os.path.join(pdir, f'n{n}_r{rule}_e{eps:.6g}.csv')
                if os.path.exists(part):
                    continue
                r = subprocess.run([os.path.join(c.CODE, 'wechsel'), str(rule), str(n), repr(float(eps)), '-', '48',
                                    '2,3'], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr)
                with open(part + '.tmp', 'w') as fh:
                    fh.write(r.stdout)
                os.replace(part + '.tmp', part)
        with open(os.path.join(c.PROF, f'profile_u_n{n}.csv'), 'w') as fk:
            fk.write(KHEAD)
            for rule in c.reps():
                for eps in c.EPS:
                    with open(os.path.join(pdir, f'n{n}_r{rule}_e{eps:.6g}.csv')) as fh:
                        for ln in fh:
                            if ln.startswith('K,'):
                                fk.write(ln[2:])
        print('gross done n =', n, f'{time.time() - t0:.1f}s', flush=True)
