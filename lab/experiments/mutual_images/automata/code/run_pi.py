"""run_pi.py -- stationary distributions for all 88 classes, eps in {0.001, 0.01, 0.1}, with `pi_gth` (C).

Writes pi_cache/pi_r{rule}_n{n}_e{eps}.bin and appends one line per solution to pi_log.csv
(rule, n, eps, size of the image of F, residual ||pi P - pi||_1, total, H(pi), min(pi), seconds).
Resumable: existing files are skipped.  If the cache is empty, a new log is started.

usage: python3 run_pi.py n [n ...]
"""
import os
import subprocess
import sys
import time

import common as c

LOG = os.path.join(c.OUT, 'pi_log.csv')

if __name__ == '__main__':
    os.makedirs(c.CACHE, exist_ok=True)
    if not os.path.exists(LOG) or not os.listdir(c.CACHE):
        with open(LOG, 'w') as fh:
            fh.write('rule,n,eps,image,residual_L1,total,H_pi,min_pi,seconds\n')
    for n in [int(a) for a in sys.argv[1:]]:
        t0 = time.time()
        for rule in c.reps():
            for eps in c.EPS:
                f = c.pi_file(rule, n, eps)
                if os.path.exists(f) and os.path.getsize(f) == 8 << n:
                    continue
                t1 = time.time()
                r = subprocess.run([os.path.join(c.CODE, 'pi_gth'), str(rule), str(n), repr(float(eps)), f + '.tmp'],
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr)
                os.replace(f + '.tmp', f)
                p = r.stdout.split()
                with open(LOG, 'a') as fh:
                    fh.write(','.join(p) + f',{time.time() - t1:.2f}\n')
        print('pi done n =', n, f'{time.time() - t0:.1f}s', flush=True)
