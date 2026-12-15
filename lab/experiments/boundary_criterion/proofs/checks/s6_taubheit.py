# -*- coding: utf-8 -*-
"""S6 Taubheit: abgeschottete Teile empfangen keine Information; deterministische Faelle.

(1) Faktor (alle 4-Zustands-Kerne, alle nichttrivialen Faktoren):
    abgeschottet <=> I(Y_1..Y_3 ; X_0 | Y_0) = 0 <=> I(Y_2, Y_3 ; X_0, X_1 | Y_1) = 0 (exakt, unter pi).
(2) Fenster (alle 4-Zustands-Kerne, alle Fenster): abgeschottet => I(Z1, Z2 ; L0 | Z0, N0) = 0 (exakt).
(3) Deterministische Dynamik: alle Abbildungen f auf n <= 5 Zustaenden, alle Faktoren:
    abgeschottet (f bildet Fasern in Fasern ab) => Y letztlich periodisch, Vorlauf + Periode <= |Sigma|;
    irreduzibel (zyklische Permutation): abgeschottet => Periode genau |Sigma|;
    Fenster in einem Zyklus: abgeschottet <=> zusammenhaengender Bogen.

Ausgabe: out_s6_taubheit.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s6_taubheit.txt"))

# ------------------------------------------------------------------ (1) Faktor
out("=== S6 (1): Faktor, alle irreduziblen 4-Zustands-Kerne mit Eintraegen in {0,1/2,1} ===")
t0 = time.time()
st = dict(pairs=0, closed=0, viol_3step=0, viol_past=0)
parts = [canon(P) for P in set_partitions(range(4)) if 2 <= len(P) <= 3]
for K in half_kernels(4):
    pi = stationary(K)
    for P in parts:
        lab = labels_of(P, 4)
        st['pairs'] += 1
        closed = is_lumpable(K, P)
        st['closed'] += closed
        J = factor_joint_n(K, lab, 3, pi)       # (Y0, X0, Y1, Y2, Y3)
        if cond_indep(J, (2, 3, 4), (1,), (0,)) != closed:
            st['viol_3step'] += 1
        # (X0, X1, Y1, Y2, Y3) unter pi: Zukunft (Y2,Y3) gegen Vergangenheit (X0,X1) gegeben Y1
        Jp = {}
        for x0 in range(4):
            if not pi[x0]:
                continue
            for x1 in range(4):
                p01 = pi[x0] * K[x0][x1]
                if not p01:
                    continue
                for word, p in factor_law(K, lab, x1, 2).items():
                    key = (x0, x1, lab[x1]) + word
                    Jp[key] = Jp.get(key, ZERO) + p01 * p
        if cond_indep(Jp, (3, 4), (0, 1), (2,)) != closed:
            st['viol_past'] += 1
out(f"{st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2) Fenster
out("\n=== S6 (2): Fenster, alle irreduziblen 4-Zustands-Kerne, alle Fenster ===")
t0 = time.time()
st = dict(pairs=0, closed=0, viol_deaf=0)
for K in half_kernels(4):
    pi = stationary(K)
    for r in (1, 2, 3):
        for A in combinations(range(4), r):
            A = list(A)
            st['pairs'] += 1
            if not window_closed(K, A):
                continue
            st['closed'] += 1
            J = trace_joint(K, A, pi)
            T = trace_kernel(K, A)
            J2 = {}
            for (z0, nn, l, z1), p in J.items():
                i1 = A.index(z1)
                for j, z2 in enumerate(A):
                    if T[i1][j]:
                        J2[(z0, nn, l, z1, z2)] = p * T[i1][j]
            if not cond_indep(J2, (3, 4), (2,), (0, 1)):
                st['viol_deaf'] += 1
out(f"{st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (3) deterministisch
out("\n=== S6 (3): deterministische Dynamik ===")


def orbit_period(f, x0, lab):
    """Vorlauf und Periode der Etikettenfolge lab(f^t(x0))."""
    seq = []
    x = x0
    seen = {}
    t = 0
    while x not in seen:
        seen[x] = t
        seq.append(lab[x])
        x = f[x]
        t += 1
    mu = seen[x]           # Zustandsfolge: Vorlauf mu, Periode t - mu
    lam = t - mu
    # kleinste Etikettenperiode auf dem Zyklus und kleinster Vorlauf
    cyc = seq[mu:]
    per = next(p for p in range(1, lam + 1) if lam % p == 0 and all(cyc[i] == cyc[(i + p) % lam] for i in range(lam)))
    # Vorlauf der Etikettenfolge: kleinstes m, ab dem seq periodisch mit per
    full = seq + [cyc[(i) % lam] for i in range(2 * lam + len(seq))]
    m = 0
    while not all(full[i] == full[i + per] for i in range(m, len(seq) + lam)):
        m += 1
    return m, per


t0 = time.time()
for n in (3, 4, 5):
    st = dict(maps=0, pairs=0, closed=0, viol_bound=0, open_max_period=0, open_period_gt_sigma=0,
              cyc_pairs=0, cyc_closed=0, viol_cyc_exact=0, open_cyc_period_gt_sigma=0)
    parts = [canon(P) for P in set_partitions(range(n)) if 2 <= len(P) <= n - 1]
    for f in product(range(n), repeat=n):
        st['maps'] += 1
        is_cycle = sorted(f) == list(range(n)) and len(reach([[ONE if f[x] == y else ZERO for y in range(n)] for x in range(n)], 0)) == n
        for P in parts:
            lab = labels_of(P, n)
            st['pairs'] += 1
            closed = all(len({lab[f[x]] for x in b}) == 1 for b in P)
            pers = [orbit_period(f, x0, lab) for x0 in range(n)]
            if closed:
                st['closed'] += 1
                if any(m + p > len(P) for m, p in pers):
                    st['viol_bound'] += 1
            else:
                mp_ = max(p for m, p in pers)
                st['open_max_period'] = max(st['open_max_period'], mp_)
                if mp_ > len(P):
                    st['open_period_gt_sigma'] += 1
            if is_cycle:
                st['cyc_pairs'] += 1
                if closed:
                    st['cyc_closed'] += 1
                    if any(p != len(P) or m != 0 for m, p in pers):
                        st['viol_cyc_exact'] += 1
                elif max(p for m, p in pers) > len(P):
                    st['open_cyc_period_gt_sigma'] += 1
    out(f"n={n}: {st}")
out(f"({time.time()-t0:.1f} s)")

# Fenster in deterministischen Zyklen: abgeschottet <=> zusammenhaengender Bogen
st = dict(windows=0, closed=0, viol_arc=0)
for n in (3, 4, 5, 6, 7):
    f = [(x + 1) % n for x in range(n)]
    K = [[ONE if f[x] == y else ZERO for y in range(n)] for x in range(n)]
    for r in range(1, n):
        for A in combinations(range(n), r):
            st['windows'] += 1
            closed = window_closed(K, list(A))
            st['closed'] += closed
            arc = sum(1 for x in A if (x - 1) % n not in A) == 1   # genau ein Eintrittspunkt
            if closed != arc:
                st['viol_arc'] += 1
out(f"Fenster in Zyklen der Laenge 3..7: {st}")
out.save()
