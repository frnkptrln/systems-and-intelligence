"""knick_m.py -- Nachtrag nach Pruefung (Nr. 2): Lage des Knicks der Eingriffs-Front fuer Bloecke bis m = 14.

Unter gleichverteiltem Eingriff haengt B' nur vom Fenster W aus m + 2 Zellen ab, und W ist gleichverteilt; e_u haengt
deshalb nicht von n ab (n >= m + 2). Es gilt
    I_u(B';X) = H(B') - m h(eps),   Z_u = (lam_l + lam_r)(1 - h(eps)),   e_u = 1 - Z_u / I_u(B';X).
H(B') wird exakt berechnet: Verteilung des rauschfreien Bildes z = F(W)_B ueber alle 2^(m+2) Fenster, dann das
Rauschen als Kronecker-Produkt. Kontrolle: fuer m = 2..4 gegen die Ringrechnung bei n = 12 (zusammenfassung.csv).
Ausgabe: lab/experiments/self_image/automata/knick_m.csv (alle Klassen) und knick_m_front.csv (Knick je m und eps).
"""
import os
import sys

import numpy as np
import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


def lam(rule):
    f = lambda l, c, r: (rule >> (4 * l + 2 * c + r)) & 1
    ll = sum(f(0, c, r) != f(1, c, r) for c in (0, 1) for r in (0, 1)) / 4
    lr = sum(f(l, c, 0) != f(l, c, 1) for l in (0, 1) for c in (0, 1)) / 4
    return ll + lr


def H_Bp(rule, m, eps):
    K = m + 2
    w = np.arange(1 << K, dtype=np.int64)           # Bit j = Fensterzelle j - 1 (Zelle -1 .. m)
    z = np.zeros_like(w)
    for i in range(m):                              # Blockzelle i = Fensterzelle i + 1
        l = (w >> i) & 1
        c = (w >> (i + 1)) & 1
        r = (w >> (i + 2)) & 1
        z |= ((rule >> (4 * l + 2 * c + r)) & 1) << i
    p = np.bincount(z, minlength=1 << m).astype(float) / (1 << K)
    v = p.reshape((2,) * m)
    for ax in range(m):
        a = np.take(v, 0, axis=ax)
        b = np.take(v, 1, axis=ax)
        v = np.stack([(1 - eps) * a + eps * b, eps * a + (1 - eps) * b], axis=ax)
    q = v.ravel()
    q = q[q > 0]
    return float(-(q * np.log2(q)).sum())


if __name__ == '__main__':
    rows = []
    for rule in pc.reps():
        L = lam(rule)
        for m in range(2, 15):
            for eps in pc.EPS:
                I = H_Bp(rule, m, eps) - m * h2(eps)
                Zu = L * (1 - h2(eps))
                e_u = 1 - Zu / I if I >= 0.01 else np.nan
                rows.append(dict(rule=rule, m=m, eps=eps, I_u=I, Z_u=Zu, e_u=e_u, lam=L))
    D = pd.DataFrame(rows)
    D.to_csv(os.path.join(OUT, 'knick_m.csv'), index=False)
    # Kontrolle gegen die Ringrechnung
    S = pd.read_csv(os.path.join(OUT, 'zusammenfassung.csv'))
    J = D.merge(S[S.n == 12][['rule', 'm', 'eps', 'I1_u', 'e_u']], on=['rule', 'm', 'eps'], suffixes=('', '_ring'))
    print('Kontrolle m=2..4 gegen n=12: max |I_u - I1_u| =', float(np.abs(J.I_u - J.I1_u).max()),
          ' max |e_u - e_u_ring| =', float(np.nanmax(np.abs(J.e_u - J.e_u_ring))))
    fr = []
    for (m, eps), d in D[~D.rule.isin([51, 204])].groupby(['m', 'eps']):
        mx = d.e_u.max()
        fr.append(dict(m=m, eps=eps, knick=mx, regeln='/'.join(str(r) for r in sorted(d[d.e_u >= mx - 1e-9].rule)),
                       schranke=1 - 1 / (2 * m)))
    F = pd.DataFrame(fr)
    F.to_csv(os.path.join(OUT, 'knick_m_front.csv'), index=False)
    print(F[F.eps == 0.01].to_string(index=False))
