"""sweep.py -- all 88 classes, blocks m = 2, 3, eps in {0.001, 0.01, 0.1}, horizons k = 0..24, all gaps.

Calls `wechsel` (C) for every rule and eps and writes, per ring size n,
  profile/parts/n{n}_r{rule}_e{eps}.csv      raw output of one call (resumable: finished parts are skipped)
  profile/profile_n{n}.csv                   the "K" rows: rule,n,eps,m,g,ref,k,Rec,Self,F,G,FR,DF,DG
  profile/stat_n{n}.csv                      the "S" rows: rule,n,eps,m,g,H_O,H_R,H_pi,I_OS,I_OS_R,I_OE,I_OR
  profile/pi_residuals_n{n}.csv              rule,n,eps,residual_L1,H_pi,min_pi (recomputed by wechsel on every run)

usage: python3 sweep.py n [n ...]
"""
import os
import subprocess
import sys
import time

import common as c

KHEAD = 'rule,n,eps,m,g,ref,k,Rec,Self,F,G,FR,DF,DG\n'
SHEAD = 'rule,n,eps,m,g,H_O,H_R,H_pi,I_OS,I_OS_R,I_OE,I_OR\n'

if __name__ == '__main__':
    os.makedirs(c.PARTS, exist_ok=True)
    for n in [int(a) for a in sys.argv[1:]]:
        t0 = time.time()
        mlist = ','.join(str(m) for m in c.MS if 2 * m <= n)
        for rule in c.reps():
            for eps in c.EPS:
                part = os.path.join(c.PARTS, f'n{n}_r{rule}_e{eps:.6g}.csv')
                if os.path.exists(part):
                    continue
                r = subprocess.run([os.path.join(c.CODE, 'wechsel'), str(rule), str(n), repr(float(eps)),
                                    c.pi_file(rule, n, eps), str(c.K), mlist], capture_output=True, text=True)
                if r.returncode != 0:
                    raise RuntimeError(r.stderr)
                res = [ln for ln in r.stderr.splitlines() if ln.startswith('RES ')]
                with open(part + '.tmp', 'w') as fh:
                    fh.write(r.stdout)
                    fh.write('R,' + ','.join(res[0].split()[1:]) + '\n')
                os.replace(part + '.tmp', part)
        # concatenate
        with open(os.path.join(c.PROF, f'profile_n{n}.csv'), 'w') as fk, \
                open(os.path.join(c.PROF, f'stat_n{n}.csv'), 'w') as fs, \
                open(os.path.join(c.PROF, f'pi_residuals_n{n}.csv'), 'w') as fr:
            fk.write(KHEAD)
            fs.write(SHEAD)
            fr.write('rule,n,eps,residual_L1,H_pi,min_pi\n')
            for rule in c.reps():
                for eps in c.EPS:
                    with open(os.path.join(c.PARTS, f'n{n}_r{rule}_e{eps:.6g}.csv')) as fh:
                        for ln in fh:
                            if ln.startswith('K,'):
                                fk.write(ln[2:])
                            elif ln.startswith('S,'):
                                fs.write(ln[2:])
                            elif ln.startswith('R,'):
                                fr.write(ln[2:])
        print('sweep done n =', n, f'{time.time() - t0:.1f}s', flush=True)
