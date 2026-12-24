"""run_exakt.py -- exact zero tests (`exakt`, C) for all 88 classes, n = 6..12, m = 2, 3, k = 1..24, all gaps.

Writes exakt_nullen.csv: rule,n,m,g,k,zG_A,zF_A,zG_B,zF_B  (1 = image exactly zero; A: eps = 1/4, rigorous;
B: identity in eps, probabilistic).  Resumable per (n, m): finished parts in profile/parts_exakt/ are skipped.

usage: python3 run_exakt.py
"""
import os
import subprocess
import time

import common as c

if __name__ == '__main__':
    pdir = os.path.join(c.PROF, 'parts_exakt')
    os.makedirs(pdir, exist_ok=True)
    t0 = time.time()
    for n in c.NS:
        for m in c.MS:
            if 2 * m > n:
                continue
            part = os.path.join(pdir, f'exakt_n{n}_m{m}.csv')
            if os.path.exists(part):
                continue
            out = []
            for rule in c.reps():
                r = subprocess.run([os.path.join(c.CODE, 'exakt'), str(rule), str(n), str(m), str(c.K)],
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr)
                out.append(r.stdout)
            with open(part + '.tmp', 'w') as fh:
                fh.write(''.join(out))
            os.replace(part + '.tmp', part)
            print('exakt done n =', n, 'm =', m, f'{time.time() - t0:.1f}s', flush=True)
    with open(os.path.join(c.OUT, 'exakt_nullen.csv'), 'w') as fo:
        fo.write('rule,n,m,g,k,zG_A,zF_A,zG_B,zF_B\n')
        for n in c.NS:
            for m in c.MS:
                if 2 * m > n:
                    continue
                with open(os.path.join(pdir, f'exakt_n{n}_m{m}.csv')) as fh:
                    fo.write(fh.read())
    print('fertig', f'{time.time() - t0:.1f}s')
