"""eqcheck.py -- Gleichstetigkeit (K1) gegen fast-gleichstetig (K2) und positive Expansivitaet (K4).

K1 <=> es gibt q >= 0, p >= 1 mit F^(q+p) = F^q (Kurka). Geprueft fuer q+p <= T exakt: alle Woerter der
Laenge 2T+1, Mittelzelle zu jeder Zeit t <= T. Zusaetzlich: maximale Einschwingzeit auf Ringen n = 6..16
(waechst sie mit n, kann F nicht schliesslich periodisch sein).
K4 fuer ECA <=> links- und rechtspermutiv (Schuele & Stoop 2012, Prop. 13); hier direkt geprueft.
"""
import numpy as np, pandas as pd, os, sys

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ruleapply(rule, l, c, r):
    o = np.zeros_like(c)
    for idx in range(8):
        if (rule >> idx) & 1:
            a, b, cc = (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
            o |= (l if a else ~l) & (c if b else ~c) & (r if cc else ~r)
    return o


def center_traj(rule, T):
    w = 2 * T + 1
    x = np.arange(1 << w, dtype=np.int64)
    cs = [((x >> T) & 1).astype(np.int8)]
    width = w
    for t in range(1, T + 1):
        x = ruleapply(rule, x, x >> 1, x >> 2) & ((1 << (width - 2)) - 1)
        width -= 2
        cs.append(((x >> (T - t)) & 1).astype(np.int8))
    return cs


def eventually_periodic(rule, T=10):
    cs = center_traj(rule, T)
    for s in range(1, T + 1):            # s = q + p
        for q in range(0, s):
            if np.array_equal(cs[s], cs[q]):
                return q, s - q
    return None


def ring_transients(rule, nmax=16):
    res = {}
    for n in range(6, nmax + 1):
        x = np.arange(1 << n, dtype=np.int64)
        def F(z):
            y = np.zeros_like(z)
            for i in range(n):
                l = (z >> ((i - 1) % n)) & 1; c = (z >> i) & 1; r = (z >> ((i + 1) % n)) & 1
                y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i
            return y
        Fm = F(x)
        G = Fm.copy()
        for _ in range(n + 1):
            G = G[G]
        cyc = np.zeros(1 << n, bool); cyc[G] = True
        # Einschwingzeit: Schritte bis Zyklus
        z = x.copy(); tr = np.zeros(1 << n, np.int64); alive = ~cyc[z]
        t = 0
        while alive.any():
            t += 1; z = Fm[z]; newly = alive & cyc[z]; tr[newly] = t; alive &= ~cyc[z]
        res[n] = int(tr.max())
    return res


def permutive(rule):
    f = lambda a, b, c: (rule >> (4 * a + 2 * b + c)) & 1
    left = all(f(0, b, c) != f(1, b, c) for b in (0, 1) for c in (0, 1))
    right = all(f(a, b, 0) != f(a, b, 1) for a in (0, 1) for b in (0, 1))
    return left, right


if __name__ == '__main__':
    rules = [int(x) for x in sys.argv[1].split(',')]
    rows = []
    for r in rules:
        ep = eventually_periodic(r, 10)
        tr = ring_transients(r, 16)
        lp, rp = permutive(r)
        rows.append(dict(rule=r, eq_q=ep[0] if ep else None, eq_p=ep[1] if ep else None,
                         ring_max_transient=';'.join(f'{n}:{v}' for n, v in tr.items()), left_perm=lp, right_perm=rp))
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'eq_check.csv'), index=False)
