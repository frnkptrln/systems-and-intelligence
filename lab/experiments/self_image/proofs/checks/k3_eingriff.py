# -*- coding: utf-8 -*-
"""K3 Bild unter Eingriff (Abschnitt 4 von ../saetze.md).

(1) Satz 4.1: abgeschottet <=> fuer alle w, w' derselben Faser gleiches Gesetz von (Y_1,Y_2,Y_3)
    <=> I(Y1;X0|Y0) = 0 (alle {0,1/2,1}-Kerne auf 4 Zustaenden, alle echten Faktoren).
(2) Satz 4.3 (Herkunft stationaerer Korrelation), Produktraum {0,1}^2, beide Rollen:
    S abgeschottet und I(Y;E) > 0  =>  E offen (hoert S) oder K != K_S (x) K_E (gemeinsames Rauschen).
(3) Beispiele: Umgebung kopiert langsames S; PR-Kern (beide abgeschottet, korreliert).
(4) Satz 4.4: Thermometer, Eigenanteil unter pi gegen Produktreferenz.
(5) Satz 4.5: Perspektive als Bild: verrauschtes Thermometer, Pi_S diskret, aber H(X_0 | Y_{0:k}) > 0.

Ausgabe: out_k3_eingriff.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k3_eingriff.txt"))
T0 = time.time()

# ------------------------------------------------------------------ (1)
out("=== K3 (1): Satz 4.1, alle {0,1/2,1}-Kerne auf 4 Zustaenden, alle echten Faktoren ===")
t0 = time.time()
parts = all_partitions(4, 2, 3)
st = dict(pairs=0, closed=0, viol=0)
for K in half_kernels(4):
    pi = stationary(K)
    for P in parts:
        lab = labels_of(P, 4)
        st['pairs'] += 1
        closed = is_lumpable(K, P)
        st['closed'] += closed
        laws_equal = True
        for bl in P:
            ref = factor_law(K, lab, bl[0], 3)
            if any(factor_law(K, lab, w, 3) != ref for w in bl[1:]):
                laws_equal = False
                break
        J = factor_joint(K, lab, pi)            # (Y0, X0, Y1)
        inflow0 = cond_indep(J, (2,), (1,), (0,))
        if not (closed == laws_equal == inflow0):
            st['viol'] += 1
out(f"{st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2)
out("\n=== K3 (2): Satz 4.3, Produktraum {0,1}^2 (Zustand 2y+e), beide Rollen ===")
t0 = time.time()
roles = (("S=y, E=e", [0, 0, 1, 1], [0, 1, 0, 1]), ("S=e, E=y", [0, 1, 0, 1], [0, 0, 1, 1]))
st = dict(cases=0, S_closed=0, corr=0, corr_E_open=0, corr_E_closed_nonproduct=0, corr_E_closed_product=0,
          E_open_inflow_zero=0, nocorr=0, product_kernels=0)
ex_open = ex_np = None
for K in half_kernels(4):
    pi = stationary(K)
    for name, lS, lE in roles:
        st['cases'] += 1
        if not is_lumpable(K, blocks_of(lS)):
            continue
        st['S_closed'] += 1
        J = {}
        for x in range(4):
            J[(lS[x], lE[x])] = J.get((lS[x], lE[x]), ZERO) + pi[x]
        corr = not cond_indep(J, (0,), (1,))
        E_closed = is_lumpable(K, blocks_of(lE))
        product_ok = False
        if E_closed:
            KS, KE = marginal_rows(K, lS), marginal_rows(K, lE)
            product_ok = all(K[i][j] == KS[lS[i]][lS[j]] * KE[lE[i]][lE[j]] for i in range(4) for j in range(4))
            st['product_kernels'] += product_ok
        if not E_closed:
            # E hoert S: I(E1; X0 | E0) > 0 unter pi
            JE = factor_joint(K, lE, pi)
            if cond_indep(JE, (2,), (1,), (0,)):
                st['E_open_inflow_zero'] += 1
        if corr:
            st['corr'] += 1
            if not E_closed:
                st['corr_E_open'] += 1
                ex_open = ex_open or (K, name, MI(J, (0,), (1,)))
            elif not product_ok:
                st['corr_E_closed_nonproduct'] += 1
                ex_np = ex_np or (K, name, MI(J, (0,), (1,)))
            else:
                st['corr_E_closed_product'] += 1
        else:
            st['nocorr'] += 1
out(f"{st}; {time.time()-t0:.1f} s")
for ex, lab in ((ex_open, "E offen"), (ex_np, "E abgeschottet, nicht Produkt")):
    if ex:
        K, name, I = ex
        out(f"  Beispiel ({lab}, {name}): Zeilen {[[str(v) for v in r] for r in K]}, I(Y;E) = {fstr(I)} bit")

# ------------------------------------------------------------------ (3)
out("\n=== K3 (3): Beispiele ===")
out("Umgebung kopiert langsames S: y' = y + Bern(d), e' = y. S abgeschottet, I(Y;E) = 1 - h(d) -> 1 = H(Y):")
for dlt in (Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    K, states = product_kernel((2, 2), lambda s, d=dlt: {(s[0], s[0]): 1 - d, (1 - s[0], s[0]): d})
    lS, lE = coord_labels(states, (0,)), coord_labels(states, (1,))
    pi = stationary(K)
    J = {}
    for x in range(4):
        J[(lS[x], lE[x])] = J.get((lS[x], lE[x]), ZERO) + pi[x]
    JE = factor_joint(K, lE, pi)
    JS = factor_joint(K, lS, pi)
    out(f"  d={dlt}: S abgeschottet={is_lumpable(K, blocks_of(lS))}, I(Y;E)={fstr(MI(J,(0,),(1,)))}, "
        f"1-h(d)={fstr(1-h2(dlt))}, Zufluss zu S={fstr(CMI(JS,(2,),(1,),(0,)))}, Zufluss zu E={fstr(CMI(JE,(2,),(1,),(0,)))}")


def bits(w):
    return (w >> 3) & 1, (w >> 2) & 1, (w >> 1) & 1, w & 1   # x1, a1, x2, a2


def box_PR(a, b, x, y):
    return HALF if (a ^ b) == (x & y) else ZERO


def box_kernel(box, p1=Fr(1, 4), p2=Fr(1, 4)):
    K = [[ZERO] * 16 for _ in range(16)]
    for w in range(16):
        x1, a1, x2, a2 = bits(w)
        for w2 in range(16):
            y1, b1, y2, b2 = bits(w2)
            K[w][w2] = (p1 if y1 != x1 else 1 - p1) * (p2 if y2 != x2 else 1 - p2) * box(b1, b2, x1, x2)
    return K


K = box_kernel(box_PR)
L1 = [2 * bits(w)[0] + bits(w)[1] for w in range(16)]
L2 = [2 * bits(w)[2] + bits(w)[3] for w in range(16)]
pi = stationary(K)
KS, KE = marginal_rows(K, L1), marginal_rows(K, L2)
prod = all(K[i][j] == KS[L1[i]][L1[j]] * KE[L2[i]][L2[j]] for i in range(16) for j in range(16))
J = {}
for x in range(16):
    J[(L1[x], L2[x])] = J.get((L1[x], L2[x]), ZERO) + pi[x]
out(f"PR-Kern (16 Zustaende): irreduzibel={is_irreducible(K)}, Teil 1 abgeschottet={is_lumpable(K, blocks_of(L1))}, "
    f"Teil 2 abgeschottet={is_lumpable(K, blocks_of(L2))}, Produkt der Randkerne={prod}, I(S1;S2)={fstr(MI(J,(0,),(1,)))} bit")

# ------------------------------------------------------------------ (4)
out("\n=== K3 (4): Satz 4.4, Thermometer y' = e, e' = e + Bern(eps); Eigenanteil unter pi und mit Produktreferenz ===")
for eps in (Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    K, states = product_kernel((2, 2), lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    lS, lE = coord_labels(states, (0,)), coord_labels(states, (1,))
    pi = stationary(K)
    m = pred_measures(K, lS, pi)
    ep, Iself, Iall, infl = e_product_reference(K, lS, lE, pi)
    out(f"  eps={eps}: e(S) unter pi = {fstr(m['e'])}, e_perp = {fstr(ep)}, Zufluss unter pi = {fstr(m['inflow'])}, "
        f"Zufluss mit Produktreferenz = {fstr(infl)}, H(X|Y) = {fstr(m['HXgY'])}")
out("Vergleich e_perp an den Beispielen aus K2:")
cases = {
    "Autor-Welt": lambda s: {(s[0], s[0]): Fr(3, 4), (1 - s[0], s[0]): Fr(1, 4)},
    "zwei autonome Teile": lambda s: {(a, b): (Fr(1, 4) if a != s[0] else Fr(3, 4)) * (Fr(1, 100) if b != s[1] else Fr(99, 100))
                                      for a in (0, 1) for b in (0, 1)},
    "verrauschter Tausch": lambda s: {(a, b): (Fr(1, 10) if a != s[1] else Fr(9, 10)) * (Fr(1, 10) if b != s[0] else Fr(9, 10))
                                      for a in (0, 1) for b in (0, 1)},
}
for name, f in cases.items():
    K, states = product_kernel((2, 2), f)
    lS, lE = coord_labels(states, (0,)), coord_labels(states, (1,))
    pi = stationary(K)
    m = pred_measures(K, lS, pi)
    ep = e_product_reference(K, lS, lE, pi)[0]
    out(f"  {name}: e = {fstr(m['e'])}, e_perp = {fstr(ep)}")

# ------------------------------------------------------------------ (5)
out("\n=== K3 (5): Satz 4.5, Perspektive als Bild ===")


def noisy_thermo(eta, eps):
    eta, eps = Fr(eta), Fr(eps)
    def step(s):
        d = {}
        for a in (0, 1):
            for b in (0, 1):
                d[(a, b)] = (eta if a != s[1] else 1 - eta) * (eps if b != s[1] else 1 - eps)
        return d
    return product_kernel((2, 2), step)


for eta, eps in ((ZERO, Fr(1, 10)), (Fr(1, 10), Fr(1, 10)), (Fr(1, 4), Fr(1, 100))):
    K, states = noisy_thermo(eta, eps)
    lS = coord_labels(states, (0,))
    pi = stationary(K)
    Pi = perspective_factor(K, lS)
    disc = len(Pi) == 4
    # H(X_0 | Y_{0:k})
    vals = []
    for k in (0, 1, 2, 4, 6, 8, 10):
        J = {}
        for x0 in range(4):
            for word, p in factor_law(K, lS, x0, k).items():
                J[(x0, (lS[x0],) + word)] = pi[x0] * p
        vals.append(f"k={k}: {fstr(Hj(J, (0, 1)) - Hj(J, (1,)), 8)}")
    # untere Schranke H(X_0 | Y_0, X_1)
    J = {}
    for x0 in range(4):
        for x1 in range(4):
            if pi[x0] * K[x0][x1]:
                J[(x0, lS[x0], x1)] = pi[x0] * K[x0][x1]
    lb = Hj(J, (0, 1, 2)) - Hj(J, (1, 2))
    out(f"  eta={eta}, eps={eps}: Pi_S diskret={disc}; H(X_0|Y_(0:k)): " + "; ".join(vals)
        + f"; untere Schranke H(X_0|Y_0,X_1) = {fstr(lb, 8)}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
