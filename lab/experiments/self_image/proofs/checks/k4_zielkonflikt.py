# -*- coding: utf-8 -*-
"""K4 Zielkonflikt Eigenbezug gegen Weltbild (Abschnitt 5 von ../saetze.md).

(1) Satz 5.3 (ueber die Zeit), alle {0,1/2,1}-Kerne auf 3 und 4 Zustaenden, alle echten Faktoren, k = 1..4:
      A_k = I(Y_k; X_0 | Y_0) <= C_k = I(Y_(1:k); X_0 | Y_0) <= D_k = sum_j I(Y_j; X_(j-1) | Y_(0:j-1))
          <= k * Zufluss = k (1 - e) I(Y_1; X_0),
    dazu Satz 5.2: I(Y_k; Y_0) + A_k <= H(Y) und A_k <= H(Y_0 | Y_k).
(2) Schieberegister, das ein umlaufendes Register liest (m = 1, m' = 2 und m = 2, m' = 4):
    e = (m-1)/m, Zufluss = 1 bit = (1-e) log2|Sigma|, A_k = C_k = k fuer k <= m (Schranken angenommen).
(3) Satz 5.4 (Fenster), alle {0,1/2,1}-Kerne auf 3 und 4 Zustaenden, alle Fenster:
      I^do(Z_1; X | Z_0, N_0) = p_out Delta(A) = (1 - e(A)) I^do(Z_1; Z_0, N_0, X) <= (1 - e(A)) log2|A|,
      Delta(A) <= log2 min(|A|, |B|).
(4) Deterministischer 4-Zyklus: offenes Fenster mit verlustfreiem Bild der eingegriffenen Umgebung.

Ausgabe: out_k4_zielkonflikt.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k4_zielkonflikt.txt"))
T0 = time.time()
KMAX = 4


def accumulation(K, lab, pi, kmax):
    J = factor_joint_n(K, lab, kmax, pi)          # (Y0, X0, Y1, ..., Y_kmax)
    HY = Hj(J, (0,))
    D = directed_terms(K, lab, pi, kmax)
    rows = []
    for k in range(1, kmax + 1):
        A = CMI(J, (k + 1,), (1,), (0,))
        C = CMI(J, tuple(range(2, k + 2)), (1,), (0,))
        selfm = MI(J, (k + 1,), (0,))
        forget = Hj(J, (0, k + 1)) - Hj(J, (k + 1,))
        rows.append(dict(k=k, A=A, C=C, D=mp.fsum(D[:k]), selfm=selfm, forget=forget, HY=HY))
    return rows, D


# ------------------------------------------------------------------ (1)
out("=== K4 (1): Satz 5.3 und 5.2 ueber k = 1..4 Schritte ===")
for n in (3, 4):
    t0 = time.time()
    parts = all_partitions(n, 2, n - 1)
    st = dict(pairs=0, checks=0, viol_A_C=0, viol_C_D=0, viol_D_kinflow=0, viol_capacity=0, viol_forget=0,
              tight_C_kinflow=0, tight_k2=0, inflow_pos=0)
    for K in half_kernels(n):
        pi = stationary(K)
        for P in parts:
            lab = labels_of(P, n)
            st['pairs'] += 1
            m = pred_measures(K, lab, pi)
            infl = m['inflow']
            if infl > TOL:
                st['inflow_pos'] += 1
            rows, D = accumulation(K, lab, pi, KMAX)
            if abs(D[0] - infl) > TOL:
                st['viol_D_kinflow'] += 1
            for r in rows:
                k = r['k']
                st['checks'] += 1
                if r['A'] > r['C'] + TOL:
                    st['viol_A_C'] += 1
                if r['C'] > r['D'] + TOL:
                    st['viol_C_D'] += 1
                if r['D'] > k * infl + TOL:
                    st['viol_D_kinflow'] += 1
                if r['selfm'] + r['A'] > r['HY'] + TOL:
                    st['viol_capacity'] += 1
                if r['A'] > r['forget'] + TOL:
                    st['viol_forget'] += 1
                if infl > TOL and abs(r['C'] - k * infl) < TOL:
                    st['tight_C_kinflow'] += 1
                    if k >= 2:
                        st['tight_k2'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2)
out("\n=== K4 (2): Schieberegister liest umlaufendes Register ===")


def shift_world(m, mp_, eps):
    eps = Fr(eps)

    def step(s):
        S, E = s[:m], s[m:]
        newS = (E[0],) + S[:-1]
        base = E[1:]
        d = {}
        for b, p in ((E[0], 1 - eps / 2), (1 - E[0], eps / 2)):
            t = newS + base + (b,)
            d[t] = d.get(t, ZERO) + p
        return d

    return product_kernel((2,) * (m + mp_), step)


for m, mp_ in ((1, 2), (2, 4)):
    for eps in (Fr(1, 2), Fr(1, 10)):
        t0 = time.time()
        K, states = shift_world(m, mp_, eps)
        assert is_irreducible(K)
        lab = coord_labels(states, tuple(range(m)))
        pi = stationary(K)
        pm = pred_measures(K, lab, pi)
        rows, D = accumulation(K, lab, pi, 3)
        out(f"  m={m}, m'={mp_}, eps={eps} ({len(K)} Zustaende): e = {fstr(pm['e'])}, Zufluss = {fstr(pm['inflow'])}, "
            f"I(Y1;X0) = {fstr(pm['I_Y1X0'])}, (1-e) log2|Sigma| = {fstr((1 - pm['e']) * m)}, H(X|Y) = {fstr(pm['HXgY'])}")
        for r in rows:
            out(f"     k={r['k']}: A_k={fstr(r['A'])}, C_k={fstr(r['C'])}, D_k={fstr(r['D'])}, k*Zufluss={fstr(r['k']*pm['inflow'])}, "
                f"I(Y_k;Y_0)={fstr(r['selfm'])}, H(Y_0|Y_k)={fstr(r['forget'])}, H(Y)={fstr(r['HY'])}")
        out(f"     h(eps/2) = {fstr(h2(eps / 2))}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (3)
out("\n=== K4 (3): Satz 5.4, Fenster ===")
for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, delta_pos=0, viol_inflow_pdelta=0, viol_inflow_e=0, viol_inflow_bound=0,
              viol_delta_bound=0, e_undef=0)
    for K in half_kernels(n):
        pi = stationary(K)
        for r in range(1, n):
            for A in combinations(range(n), r):
                A = list(A)
                st['pairs'] += 1
                d = window_extra(K, A, pi)
                Delta = MI(hit_joint(K, A, pi), (0,), (1,))
                st['delta_pos'] += Delta > TOL
                if abs(d['inflow_do'] - to_mpf(d['pout']) * Delta) > TOL:
                    st['viol_inflow_pdelta'] += 1
                B = complement(n, A)
                if Delta > mp.log(min(len(A), len(B)), 2) + TOL:
                    st['viol_delta_bound'] += 1
                if d['e_do'] is None:
                    st['e_undef'] += 1
                    continue
                if abs(d['inflow_do'] - (1 - d['e_do']) * d['I_do_all']) > TOL:
                    st['viol_inflow_e'] += 1
                if d['inflow_do'] > (1 - d['e_do']) * mp.log(len(A), 2) + TOL:
                    st['viol_inflow_bound'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (4)
out("\n=== K4 (4): deterministischer 4-Zyklus a1 -> b1 -> a2 -> b2 -> a1, A = {a1, a2} ===")
K = [[ZERO] * 4 for _ in range(4)]
for i in range(4):
    K[i][(i + 1) % 4] = ONE
A = [0, 2]
pi = stationary(K)
d = window_extra(K, A, pi)
Delta = MI(hit_joint(K, A, pi), (0,), (1,))
out(f"  Delta = {fstr(Delta)}, p_out = {d['pout']}, Zufluss unter Eingriff = {fstr(d['inflow_do'])}, e(A) = {fstr(d['e_do'])}, "
    f"H(X | Z0, N0, Z1) unter Eingriff = {fstr(d['H_X_gZ'])}, h(K) = {fstr(d['hK'])}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
