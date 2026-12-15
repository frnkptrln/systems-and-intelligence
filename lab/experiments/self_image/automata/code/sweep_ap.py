"""sweep_ap.py -- Nachtrag nach Pruefung (Nr. 2 und 3): Profile unter der Gewichtung pi_B x pi_E.

Ruft `apflow` (C) fuer alle 88 Klassen, eps in {0.001, 0.01, 0.1}, m = 2..4, k = 0..24 und schreibt
lab/experiments/self_image/automata/profile/profile_ap_n{n}.csv.
usage: python sweep_ap.py n
"""
import io
import os
import subprocess
import sys
import time

import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402

if __name__ == '__main__':
    n = int(sys.argv[1])
    t0 = time.time()
    frames = []
    for rule in pc.reps():
        for eps in pc.EPS:
            r = subprocess.run([os.path.join(CODE, 'apflow'), str(rule), str(n), repr(float(eps)), pc.pi_path(rule, n, eps),
                                '24', '2,3,4'], capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(r.stderr)
            frames.append(pd.read_csv(io.StringIO(r.stdout)))
    pd.concat(frames).to_csv(os.path.join(OUT, 'profile', f'profile_ap_n{n}.csv'), index=False)
    print('fertig n =', n, f'{time.time() - t0:.1f}s')
