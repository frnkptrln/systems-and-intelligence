# -*- coding: utf-8 -*-
"""P2: Vorhersagebilder, Zerlegung, Bildguete q (Saetze 3.1-3.5, 7.1, 7.2), eigene Rechnung des Pruefers.

(1) Alle irreduziblen Kerne im Raster 1/2 (n = 3, 4) und im Raster 1/4 (n = 3), alle echten Faktoren:
    3.1 (Zeilen auf Fasern konstant <=> L = 0 exakt <=> q = 1; dann abgeschottet; Markov fuer zwei Schritte),
    3.3 (L = Z + R), 3.4 (Z <= L <= H(X|Y), Gleichheitsfaelle exakt, Schranke fuer e),
    7.1 (q = 0 <=> Y0 unabh. X1 => I(Y1;Y0) = 0; q = 1 => e = 1).
(2) 7.1(d) Monotonie von q unter Verfeinerung.
(3) 3.3(c) auf {0,1}^2 (S = y): I(E1;X0|Y0) = 0 bei offenem S.
(4) 7.2(b) Rand der Rang-1-Kerne.
(5) Beispiele 3.3-3.5, 7.1(e).
(6) Gegenbeispiel zur Lesart von 3.4 ("gutes Zustandsbild => hoher Eigenanteil").
(7) q -> 1 bei e = 0.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p2_vorhersage.txt"))
T0 = time.time()

out("=== P2 (1): Saetze 3.1, 3.3, 3.4, 7.1 ===")
for n, d in ((3, 2), (4, 2), (3, 4)):
    t0 = time.time()
    labs = label_partitions(n, 2, n - 1)
    st = dict(kernels=0, pairs=0, rows_const=0, viol_31=0, viol_31_closed=0, viol_markov=0, viol_LZR=0,
              viol_chain=0, eqL=0, viol_eqL=0, eqR=0, viol_eqR=0, viol_ebound=0, q0=0, viol_q0=0, viol_q0own=0,
              viol_q1e1=0, q_undef=0, eq_rows_kernels=0, perm_kernels=0, perm_rc=0)
    for K in grid_kernels(n, d):
        st['kernels'] += 1
        pi = stationary(K)
        st['eq_rows_kernels'] += len({tuple(r) for r in K}) < n
        perm = is_perm(K)
        st['perm_kernels'] += perm
        for lab in labs:
            st['pairs'] += 1
            m = step_measures(K, lab, pi)
            rc = rows_const_on_fibers(K, lab)
            st['rows_const'] += rc
            st['perm_rc'] += perm and rc
            q1 = m['q'] is not None and abs(m['q'] - 1) < TOL
            if m['q'] is None:
                st['q_undef'] += 1
            if not (rc == m['L0'] == (q1 or (m['q'] is None))):
                st['viol_31'] += 1
            if rc and not closed(K, lab):
                st['viol_31_closed'] += 1
            # zwei Schritte: I(X1,X2; X0 | Y0) = I(X1; X0 | Y0)
            J2 = {}
            for x in range(n):
                for z in range(n):
                    pxz = pi[x] * K[x][z]
                    if pxz:
                        for w in range(n):
                            if K[z][w]:
                                J2[(lab[x], x, z, w)] = pxz * K[z][w]
            if abs(CMI(J2, (2, 3), (1,), (0,)) - m['L']) > TOL:
                st['viol_markov'] += 1
            if abs(m['L'] - m['Z'] - m['R']) > TOL:
                st['viol_LZR'] += 1
            if m['Z'] > m['L'] + TOL or m['L'] > m['HXgY'] + TOL:
                st['viol_chain'] += 1
            eL = abs(m['Z'] - m['L']) < TOL
            st['eqL'] += eL
            if eL != m['R0']:
                st['viol_eqL'] += 1
            eR = abs(m['L'] - m['HXgY']) < TOL
            st['eqR'] += eR
            if eR != m['X0fnX1Y0']:
                st['viol_eqR'] += 1
            if m['e'] is not None and m['e'] < 1 - m['HXgY'] / m['IY1X0'] - TOL:
                st['viol_ebound'] += 1
            st['q0'] += m['q0']
            if m['q0'] != (m['IX1Y0'] < TOL):
                st['viol_q0'] += 1
            if m['q0'] and not m['own0']:
                st['viol_q0own'] += 1
            if q1 and m['e'] is not None and abs(m['e'] - 1) > TOL:
                st['viol_q1e1'] += 1
    out(f"n={n}, Raster 1/{d}: {st}; {time.time()-t0:.1f} s")

out("\n=== P2 (2): 7.1(d) Monotonie von q unter Verfeinerung (alle Partitionen, Raster 1/2) ===")
for n in (3, 4):
    parts = label_partitions(n)
    nested = [(P, Q) for P in parts for Q in parts if P != Q and finer_eq(P, Q)]
    st = dict(kernels=0, nested=len(nested), checks=0, viol=0)
    for K in grid_kernels(n, 2):
        pi = stationary(K)
        JX = {(x, z): pi[x] * K[x][z] for x in range(n) for z in range(n) if pi[x] * K[x][z]}
        st['kernels'] += 1
        Iv = {}
        for P in parts:
            J = {}
            for (x, z), p in JX.items():
                J[(P[x], z)] = J.get((P[x], z), 0) + p
            Iv[P] = MI(J, (1,), (0,))
        for P, Q in nested:
            st['checks'] += 1
            if Iv[P] < Iv[Q] - TOL:
                st['viol'] += 1
    out(f"n={n}: {st}")

out("\n=== P2 (3): 3.3(c), {0,1}^2 mit S = y, Raster 1/2 ===")
states = [(y, e) for y in (0, 1) for e in (0, 1)]
lS, lE = coord_lab(states, (0,)), coord_lab(states, (1,))
st = dict(kernels=0, env_lossless=0, open_=0, closed_=0)
for K in grid_kernels(4, 2):
    st['kernels'] += 1
    pi = stationary(K)
    J = {}
    for x in range(4):
        for z in range(4):
            p = pi[x] * K[x][z]
            if p:
                J[(lS[x], x, lE[z])] = J.get((lS[x], x, lE[z]), 0) + p
    if cond_indep(J, (2,), (1,), (0,)):
        st['env_lossless'] += 1
        if closed(K, lS):
            st['closed_'] += 1
        else:
            st['open_'] += 1
out(f"{st}")

out("\n=== P2 (4): 7.2(b), K_t = (1-t) U + t M auf {0,1}^2, S = y ===")


def detK(fn):
    return kernel_from_step(states, lambda s: {fn(*s): 1})


U = [[Fr(1, 4)] * 4 for _ in range(4)]
M1 = detK(lambda y, e: (y, y))
M2 = detK(lambda y, e: (e, e))
M3 = [[HALF * M1[i][j] + HALF * M2[i][j] for j in range(4)] for i in range(4)]
for name, M in (("M1 (y,y)", M1), ("M2 (e,e)", M2), ("M3", M3)):
    row = []
    for t in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**4)):
        K = [[(1 - t) * U[i][j] + t * M[i][j] for j in range(4)] for i in range(4)]
        m = step_measures(K, lS, stationary(K))
        row.append(f"t={t}: q={f(m['q'], 8)}")
    out(f"  {name}: " + "; ".join(row))

out("\n=== P2 (5): Beispiele ===")


def show(name, step):
    K = kernel_from_step(states, step)
    assert irreducible(K)
    pi = stationary(K)
    m = step_measures(K, lS, pi)
    ep = e_perp(K, lS, lE, pi)[0]
    out(f"  {name}: abgeschottet={closed(K, lS)}, Zeilen auf Fasern konstant={rows_const_on_fibers(K, lS)}; "
        f"e={f(m['e'])}, e_perp={f(ep)}, q={f(m['q'])}, H(X|Y)={f(m['HXgY'])}, Z={f(m['Z'])}, L={f(m['L'])}, "
        f"R={f(m['R'])}, I(Y1;X0)={f(m['IY1X0'])}, I(X1;X0)={f(m['IX1X0'])}")
    return K, pi, m


for eps in (Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    show(f"Thermometer eps={eps} (1-h={f(1-h2(eps))})",
         lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
p = Fr(1, 10)
show("verrauschter Tausch p=1/10", lambda s: {(a, b): (p if a != s[1] else 1 - p) * (p if b != s[0] else 1 - p)
                                             for a in (0, 1) for b in (0, 1)})
K, pi, m = show("zwei autonome Teile 1/4, 1/100",
                lambda s: {(a, b): (Fr(1, 4) if a != s[0] else Fr(3, 4)) * (Fr(1, 100) if b != s[1] else Fr(99, 100))
                           for a in (0, 1) for b in (0, 1)})
a1, a2 = 1 - h2(Fr(1, 4)), 1 - h2(Fr(1, 100))
out(f"     Formel q = {f(a1/(a1+a2), 8)}")
K, pi, m = show("Autor-Welt y'=y+Bern(1/4), e'=y", lambda s: {(s[0], s[0]): Fr(3, 4), (1 - s[0], s[0]): Fr(1, 4)})
J = joint_lag(K, lE, pi, -1)          # (E_t, X_t, E_{t-1}) -- hier brauchen wir (E_t, Y_{t-1})
Jb = {}
for x in range(4):            # x = X_{t-1}
    for z in range(4):        # z = X_t
        q_ = pi[x] * K[x][z]
        if q_:
            Jb[(lE[z], lS[x])] = Jb.get((lE[z], lS[x]), 0) + q_
out(f"     H(Y_(t-1)|E_t) = {f(Hm(Jb, (0, 1)) - Hm(Jb, (0,)))}; h(1/4) = {f(h2(Fr(1, 4)), 8)}")

out("\n=== P2 (6): Gegenbeispiel zur Lesart von 3.4: gutes Zustandsbild bei e = 0 ===")
out("  Kern: N = y xor e; c ~ Bern(1/2 + delta (2N-1)), n ~ Bern(eta) frisch; (y', e') = (c, c xor n)")
delta = Fr(2, 5)
for eta in (Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    def step(s, eta=eta):
        N = s[0] ^ s[1]
        pc1 = HALF + delta * (2 * N - 1)
        d = {}
        for c in (0, 1):
            pc = pc1 if c == 1 else 1 - pc1
            for nn in (0, 1):
                pn = eta if nn == 1 else 1 - eta
                t = (c, c ^ nn)
                d[t] = d.get(t, 0) + pc * pn
        return d
    K, pi, m = show(f"eta={eta}", step)
    out(f"     h(eta) = {f(h2(eta))}; Schranke 3.4: 1 - H(X|Y)/I(Y1;X0) = {f(1 - m['HXgY']/m['IY1X0'])}; e = {f(m['e'])}")

out("\n=== P2 (7): q -> 1 bei e = 0 (E kopiert Y, Y' haengt schwach von E ab) ===")
for dl in (Fr(1, 4), Fr(1, 20), Fr(1, 100)):
    def step(s, dl=dl):
        p1 = HALF + dl * (2 * s[1] - 1)
        return {(1, s[0]): p1, (0, s[0]): 1 - p1}
    show(f"delta={dl}", step)
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
