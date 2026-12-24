"""run_privat.py -- privacy without noise (`privat`, C) for all 88 classes, n = 6..12, m = 2, 3, all gaps.

Writes privat_ohne_rauschen.csv:
  rule,n,m,g,groups,private_groups,rests,private_rests,rounds,classes,max_first,mean_first
(see privat.c).  The whole run takes a few seconds.

usage: python3 run_privat.py
"""
import os
import subprocess

import common as c

if __name__ == '__main__':
    with open(os.path.join(c.OUT, 'privat_ohne_rauschen.csv'), 'w') as fo:
        fo.write('rule,n,m,g,groups,private_groups,rests,private_rests,rounds,classes,max_first,mean_first\n')
        for n in c.NS:
            for m in c.MS:
                if 2 * m > n:
                    continue
                for rule in c.reps():
                    r = subprocess.run([os.path.join(c.CODE, 'privat'), str(rule), str(n), str(m)],
                                       capture_output=True, text=True)
                    if r.returncode != 0:
                        raise RuntimeError(r.stderr)
                    fo.write(r.stdout)
    print('fertig')
