"""sweep_unbedingt.py -- the unconditional image I(B1_(t+k); B2_t) for all 88 classes (`unbedingt`, C).

n = 6..12, blocks m = 2, 3, eps in {0.001, 0.01, 0.1}, horizons k = 0..24, all gaps, references u, pi, pm3.
Writes profile/unbedingt_n{n}.csv: rule,n,eps,m,g,ref,k,U,F,HS
  U = I(O_{t+k}; S_t), F = I(O_{t+k}; S_t | O_t) (recomputed, must agree with profile_n{n}.csv), HS = H(S_t).
Resumable per ring size: a finished file is skipped (one ring takes at most about two minutes).

usage: python3 sweep_unbedingt.py n [n ...]
"""
import os
import subprocess
import sys
import time

import common as c

HEAD = 'rule,n,eps,m,g,ref,k,U,F,HS\n'

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]]:
        out = os.path.join(c.PROF, f'unbedingt_n{n}.csv')
        if os.path.exists(out):
            continue
        t0 = time.time()
        mlist = ','.join(str(m) for m in c.MS if 2 * m <= n)
        with open(out + '.tmp', 'w') as fh:
            fh.write(HEAD)
            for rule in c.reps():
                for eps in c.EPS:
                    r = subprocess.run([os.path.join(c.CODE, 'unbedingt'), str(rule), str(n), repr(float(eps)),
                                        c.pi_file(rule, n, eps), str(c.K), mlist], capture_output=True, text=True)
                    if r.returncode != 0:
                        raise RuntimeError(r.stderr)
                    fh.writelines(ln[2:] + '\n' for ln in r.stdout.splitlines() if ln.startswith('U,'))
        os.replace(out + '.tmp', out)
        print('unbedingt done n =', n, f'{time.time() - t0:.1f}s', flush=True)
