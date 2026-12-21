# -*- coding: utf-8 -*-
"""K6 Produktreferenz (Saetze 4.4 und 5.5 von ../saetze.md).

(1) Produktraum {0,1}^2, alle irreduziblen {0,1/2,1}-Kerne, beide Rollen:
    e_perp = 1 <=> S abgeschottet <=> e = 1 (wo definiert); Verteilung der Differenz e - e_perp.
(2) Schieberegister aus K4 unter Produktreferenz (Y_0, E_0) ~ pi_Y x pi_E unabhaengig, danach die Dynamik K:
    e_perp = (m-1)/m und Weltbild W_k = I(Y_k; E_0 | Y_0) fuer k = 1..3.
(3) Thermometer unter Produktreferenz: W_k fuer k = 1..3.

Ausgabe: out_k6_produktreferenz.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k6_produktreferenz.txt"))
T0 = time.time()

# ------------------------------------------------------------------ (1)
out("=== K6 (1): e_perp = 1 <=> abgeschottet, Produktraum {0,1}^2 ===")
roles = (("S=y, E=e", [0, 0, 1, 1], [0, 1, 0, 1]), ("S=e, E=y", [0, 1, 0, 1], [0, 0, 1, 1]))
st = dict(cases=0, eperp_def=0, e_def=0, viol_eperp1_closed=0, viol_e1_closed=0, closed=0,
          eperp_gt_e=0, eperp_lt_e=0, eperp_eq_e=0)
maxdiff = mp.mpf(0)
for K in half_kernels(4):
    pi = stationary(K)
    for name, lS, lE in roles:
        st['cases'] += 1
        closed = is_lumpable(K, blocks_of(lS))
        st['closed'] += closed
        ep = e_product_reference(K, lS, lE, pi)[0]
        m = pred_measures(K, lS, pi)
        if ep is not None:
            st['eperp_def'] += 1
            if (abs(ep - 1) < TOL) != closed:
                st['viol_eperp1_closed'] += 1
        if m['e'] is not None:
            st['e_def'] += 1
            if (abs(m['e'] - 1) < TOL) != closed:
                st['viol_e1_closed'] += 1
        if ep is not None and m['e'] is not None:
            d = m['e'] - ep
            maxdiff = max(maxdiff, abs(d))
            if d > TOL:
                st['eperp_lt_e'] += 1
            elif d < -TOL:
                st['eperp_gt_e'] += 1
            else:
                st['eperp_eq_e'] += 1
out(f"{st}; groesste |e - e_perp| = {fstr(maxdiff)}")


# ------------------------------------------------------------------ (2) und (3)
def product_start_world_image(K, lS, lE, pi, kmax):
    """Start (Y_0, E_0) ~ pi_Y x pi_E unabhaengig, dann K: [I(Y_k; E_0 | Y_0), I(Y_k; Y_0)] fuer k = 1..kmax."""
    n = len(K)
    idx = {(lS[i], lE[i]): i for i in range(n)}
    pY, pE = label_dist(pi, lS), label_dist(pi, lE)
    res = []
    P = eye(n)
    for k in range(1, kmax + 1):
        P = matmul(P, K)
        J = {}
        for (y, e), i in idx.items():
            w = pY[y] * pE[e]
            if not w:
                continue
            for z in range(n):
                if P[i][z]:
                    key = (y, e, lS[z])
                    J[key] = J.get(key, ZERO) + w * P[i][z]
        res.append((CMI(J, (2,), (1,), (0,)), MI(J, (2,), (0,))))
    return res


def shift_world(m, mp_, eps):
    eps = Fr(eps)

    def step(s):
        S, E = s[:m], s[m:]
        newS = (E[0],) + S[:-1]
        d = {}
        for b, p in ((E[0], 1 - eps / 2), (1 - E[0], eps / 2)):
            t = newS + E[1:] + (b,)
            d[t] = d.get(t, ZERO) + p
        return d

    return product_kernel((2,) * (m + mp_), step)


out("\n=== K6 (2): Schieberegister unter Produktreferenz ===")
for m, mp_ in ((1, 2), (2, 4)):
    eps = Fr(1, 10)
    K, states = shift_world(m, mp_, eps)
    lS = coord_labels(states, tuple(range(m)))
    lE = coord_labels(states, tuple(range(m, m + mp_)))
    pi = stationary(K)
    ep, Iself, Iall, infl = e_product_reference(K, lS, lE, pi)
    W = product_start_world_image(K, lS, lE, pi, 3)
    out(f"  m={m}, m'={mp_}, eps={eps}: e_perp = {fstr(ep)}, Zufluss (Produktreferenz) = {fstr(infl)}, "
        + "; ".join(f"k={k+1}: W_k = {fstr(w)}, I(Y_k;Y_0) = {fstr(s)}" for k, (w, s) in enumerate(W)))

out("\n=== K6 (3): Thermometer unter Produktreferenz ===")
for eps in (Fr(1, 10), Fr(1, 1000)):
    K, states = product_kernel((2, 2), lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    lS, lE = coord_labels(states, (0,)), coord_labels(states, (1,))
    pi = stationary(K)
    W = product_start_world_image(K, lS, lE, pi, 3)
    out(f"  eps={eps}: " + "; ".join(f"k={k+1}: W_k = {fstr(w)}, I(Y_k;Y_0) = {fstr(s)}" for k, (w, s) in enumerate(W)))
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
