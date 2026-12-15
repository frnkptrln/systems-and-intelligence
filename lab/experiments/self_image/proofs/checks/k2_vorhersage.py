# -*- coding: utf-8 -*-
"""K2 Vorhersagebilder und das Gradmass q (Abschnitte 3 und 7 von ../saetze.md).

(1) Alle irreduziblen {0,1/2,1}-Kerne auf 3 und 4 Zustaenden, alle echten Faktoren:
    Satz 3.1  Zeilen konstant auf Fasern <=> I(X1;X0|Y0) = 0 (exakt) <=> q = 1; dann abgeschottet;
              I(X_{1:2}; X0 | Y0) = I(X1; X0 | Y0) (Markov).
    Satz 3.3  L_pred = Zufluss + Rest (Identitaet).
    Satz 3.4  Zufluss <= L_pred <= H(X|Y), Gleichheitsfaelle exakt; e >= 1 - H(X|Y)/I(Y1;X0).
    Satz 7.1  q = 0 <=> Y0 unabhaengig von X1 (exakt) => I(Y1;Y0) = 0; q = 1 => e = 1.
(2) Satz 7.1  Monotonie von q unter Verfeinerung (alle Partitionen, alle verschachtelten Paare).
(3) Satz 3.3(c) Produktraum {0,1}^2: Umgebungsbild I(E1;X0|Y0) = 0 bei offenem S.
(4) Satz 7.2  Richtungsabhaengigkeit von q am Rand der Rang-1-Kerne.
(5) Beispiele: Thermometer, verrauschter Tausch, zwei autonome Teile, Autor-Welt.

Ausgabe: out_k2_vorhersage.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k2_vorhersage.txt"))
T0 = time.time()

# ------------------------------------------------------------------ (1)
out("=== K2 (1): Saetze 3.1, 3.3, 3.4, 7.1 auf allen {0,1/2,1}-Kernen, alle echten Faktoren ===")
for n in (3, 4):
    t0 = time.time()
    parts = all_partitions(n, 2, n - 1)
    st = dict(pairs=0, rows_const=0, viol_31=0, viol_31_closed=0, viol_markov=0, viol_identity=0,
              viol_chain=0, eq_inflow_Lpred=0, viol_eq_inflow=0, eq_Lpred_HXY=0, viol_eq_Lpred=0,
              viol_e_bound=0, q_zero=0, viol_q0=0, viol_q0_own=0, viol_q1_e1=0, q_undef=0,
              kernels_with_equal_rows=0, perm_kernels=0, perm_rows_const=0)
    for K in half_kernels(n):
        pi = stationary(K)
        has_eq_rows = len({tuple(r) for r in K}) < n
        st['kernels_with_equal_rows'] += has_eq_rows
        is_perm = all(sum(1 for v in r if v) == 1 for r in K)
        st['perm_kernels'] += is_perm
        # Zwei-Schritt-Verteilung fuer die Markov-Pruefung
        for P in parts:
            lab = labels_of(P, n)
            st['pairs'] += 1
            m = pred_measures(K, lab, pi)
            rc = rows_const_on_fibers(K, lab)
            st['rows_const'] += rc
            if is_perm and rc:
                st['perm_rows_const'] += 1
            q1 = m['q'] is not None and abs(m['q'] - 1) < TOL
            if m['q'] is None:
                st['q_undef'] += 1
            if not (rc == m['Lpred_zero'] == (q1 or (m['q'] is None and m['Lpred_zero']))):
                st['viol_31'] += 1
            if rc and not is_lumpable(K, P):
                st['viol_31_closed'] += 1
            # Markov: I(X1,X2; X0 | Y0) = I(X1; X0 | Y0)
            J2 = {}
            for x in range(n):
                for z in range(n):
                    pxz = pi[x] * K[x][z]
                    if not pxz:
                        continue
                    for w in range(n):
                        if K[z][w]:
                            J2[(lab[x], x, z, w)] = pxz * K[z][w]
            if abs(CMI(J2, (2, 3), (1,), (0,)) - m['Lpred']) > TOL:
                st['viol_markov'] += 1
            if abs(m['Lpred'] - (m['inflow'] + m['rest'])) > TOL:
                st['viol_identity'] += 1
            if m['inflow'] > m['Lpred'] + TOL or m['Lpred'] > m['HXgY'] + TOL:
                st['viol_chain'] += 1
            e1 = abs(m['inflow'] - m['Lpred']) < TOL
            st['eq_inflow_Lpred'] += e1
            if e1 != m['rest_zero']:
                st['viol_eq_inflow'] += 1
            e2 = abs(m['Lpred'] - m['HXgY']) < TOL
            st['eq_Lpred_HXY'] += e2
            if e2 != m['X0_fn_X1Y0']:
                st['viol_eq_Lpred'] += 1
            if m['I_Y1X0'] > EPS and m['e'] < 1 - m['HXgY'] / m['I_Y1X0'] - TOL:
                st['viol_e_bound'] += 1
            q0 = m['q_zero']
            st['q_zero'] += q0
            if q0 != (m['I_X1Y0'] < TOL):
                st['viol_q0'] += 1
            if q0 and not m['Iown_zero']:
                st['viol_q0_own'] += 1
            if q1 and m['e'] is not None and abs(m['e'] - 1) > TOL:
                st['viol_q1_e1'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2) Monotonie
out("\n=== K2 (2): Satz 7.1, q monoton unter Verfeinerung (alle Partitionen) ===")
for n in (3, 4):
    t0 = time.time()
    parts = all_partitions(n)
    nested = [(P, Q) for P in parts for Q in parts if P != Q and finer_eq(P, Q)]
    st = dict(kernels=0, nested_pairs=len(nested), checks=0, viol=0, q_discrete_not1=0, q_trivial_not0=0)
    for K in half_kernels(n):
        pi = stationary(K)
        JX = {}
        for x in range(n):
            for z in range(n):
                if pi[x] * K[x][z]:
                    JX[(x, z)] = pi[x] * K[x][z]
        IXX = MI(JX, (1,), (0,))
        if IXX <= EPS:
            continue
        st['kernels'] += 1
        Ival = {}
        for P in parts:
            lab = labels_of(P, n)
            J = {}
            for (x, z), p in JX.items():
                J[(lab[x], z)] = J.get((lab[x], z), ZERO) + p
            Ival[P] = MI(J, (1,), (0,))
        for P, Q in nested:
            st['checks'] += 1
            if Ival[P] < Ival[Q] - TOL:
                st['viol'] += 1
        disc = canon([[x] for x in range(n)])
        triv = canon([list(range(n))])
        if abs(Ival[disc] / IXX - 1) > TOL:
            st['q_discrete_not1'] += 1
        if Ival[triv] > TOL:
            st['q_trivial_not0'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (3) Umgebungsbild bei offenem S
out("\n=== K2 (3): Satz 3.3(c), Produktraum {0,1}^2 (Zustand 2y+e), S = y, E = e ===")
labS = [0, 0, 1, 1]
labE = [0, 1, 0, 1]
st = dict(kernels=0, env_lossless=0, env_lossless_open=0, env_lossless_closed=0, whole_lossless=0)
example = None
for K in half_kernels(4):
    st['kernels'] += 1
    pi = stationary(K)
    J = {}
    for x in range(4):
        for z in range(4):
            if pi[x] * K[x][z]:
                key = (labS[x], x, labE[z])
                J[key] = J.get(key, ZERO) + pi[x] * K[x][z]
    env0 = cond_indep(J, (2,), (1,), (0,))                  # I(E1; X0 | Y0) = 0
    if env0:
        st['env_lossless'] += 1
        closed = is_lumpable(K, blocks_of(labS))
        if closed:
            st['env_lossless_closed'] += 1
        else:
            st['env_lossless_open'] += 1
            if example is None:
                example = K
        if rows_const_on_fibers(K, labS):
            st['whole_lossless'] += 1
out(f"{st}")
if example is not None:
    m = pred_measures(example, labS)
    out("  Beispiel (Zeilen):", [[str(v) for v in r] for r in example])
    out(f"  Zufluss = {fstr(m['inflow'])} bit, I(E1;X0|Y0) = 0, L_pred = {fstr(m['Lpred'])}, q = {fstr(m['q'])}, e = {fstr(m['e'])}")

# ------------------------------------------------------------------ (4) Richtungsabhaengigkeit
out("\n=== K2 (4): Satz 7.2, q am Rand der Rang-1-Kerne (K_t = (1-t) U + t M auf {0,1}^2, S = y) ===")
U = [[Fr(1, 4)] * 4 for _ in range(4)]


def det_kernel(f):
    M = [[ZERO] * 4 for _ in range(4)]
    for s in range(4):
        y, e = s // 2, s % 2
        y2, e2 = f(y, e)
        M[s][2 * y2 + e2] = ONE
    return M


M1 = det_kernel(lambda y, e: (y, y))      # naechster Zustand haengt nur von y ab
M2 = det_kernel(lambda y, e: (e, e))      # naechster Zustand haengt nur von e ab
M3 = [[HALF * M1[i][j] + HALF * M2[i][j] for j in range(4)] for i in range(4)]
for name, M in (("M1 (nur y)", M1), ("M2 (nur e)", M2), ("M3 = (M1+M2)/2", M3)):
    row = []
    for t in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**4)):
        K = [[(1 - t) * U[i][j] + t * M[i][j] for j in range(4)] for i in range(4)]
        m = pred_measures(K, labS)
        row.append(f"t={t}: q={fstr(m['q'], 8)}, e={fstr(m['e'], 8)}")
    out(f"  {name}: " + "; ".join(row))

# ------------------------------------------------------------------ (5) Beispiele
out("\n=== K2 (5): Beispiele auf {0,1}^2 (S = y, E = e) ===")


def show(name, K, states):
    lS = coord_labels(states, (0,))
    lE = coord_labels(states, (1,))
    assert is_irreducible(K)
    pi = stationary(K)
    m = pred_measures(K, lS, pi)
    closed = is_lumpable(K, blocks_of(lS))
    out(f"  {name}: abgeschottet={closed}, Zeilen auf Fasern konstant={rows_const_on_fibers(K, lS)}")
    out(f"     e={fstr(m['e'])}, q={fstr(m['q'])}, H(X|Y)={fstr(m['HXgY'])}, Zufluss={fstr(m['inflow'])}, "
        f"L_pred={fstr(m['Lpred'])}, Rest={fstr(m['rest'])}, I(X1;X0)={fstr(m['I_X1X0'])}, I(X1;Y0)={fstr(m['I_X1Y0'])}")
    return K, pi, lS, lE, m


for eps in (Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    K, states = product_kernel((2, 2), lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    _, _, _, _, m = show(f"Thermometer eps={eps}", K, states)
    out(f"     1 - h(eps) = {fstr(1 - h2(eps))}, h(eps) = {fstr(h2(eps))}")

p = Fr(1, 10)
K, states = product_kernel((2, 2), lambda s: {(a, b): (p if a != s[1] else 1 - p) * (p if b != s[0] else 1 - p)
                                               for a in (0, 1) for b in (0, 1)})
show("verrauschter Tausch y' = e+n, e' = y+n, p=1/10", K, states)
out(f"     1 - h(p) = {fstr(1 - h2(p))}")

K, states = product_kernel((2, 2), lambda s: {(a, b): (Fr(1, 4) if a != s[0] else Fr(3, 4)) *
                                               (Fr(1, 100) if b != s[1] else Fr(99, 100))
                                               for a in (0, 1) for b in (0, 1)})
_, _, _, _, m = show("zwei autonome Teile (y kippt 1/4, e kippt 1/100)", K, states)
a1, a2 = 1 - h2(Fr(1, 4)), 1 - h2(Fr(1, 100))
out(f"     Formel q = (1-h(1/4)) / ((1-h(1/4)) + (1-h(1/100))) = {fstr(a1 / (a1 + a2))}")

K, states = product_kernel((2, 2), lambda s: {(s[0], s[0]): Fr(3, 4), (1 - s[0], s[0]): Fr(1, 4)})
K, pi, lS, lE, m = show("Autor-Welt y' = y + Bern(1/4), e' = y", K, states)
Jb = lag_joint(K, lS, pi, -1)          # (Y_t, X_t, Y_{t-1})
Je = {}
for (yt, xt, ys), pr in Jb.items():
    Je[(lE[xt], ys)] = Je.get((lE[xt], ys), ZERO) + pr
out(f"     H(Y_(t-1) | E_t) = {fstr(Hj(Je, (0, 1)) - Hj(Je, (0,)))} bit (E haelt S' Vergangenheit verlustfrei); "
    f"h(1/4) = {fstr(h2(Fr(1, 4)))}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
