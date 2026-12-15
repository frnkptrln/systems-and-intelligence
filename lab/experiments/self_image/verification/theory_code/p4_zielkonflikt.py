# -*- coding: utf-8 -*-
"""P4: Zielkonflikt (Saetze 5.1-5.5), eigene Rechnung des Pruefers.

(1) 5.2/5.3 auf allen irreduziblen Kernen im Raster 1/2 (n = 3, 4), alle echten Faktoren, k = 1..4:
    W_k <= C_k <= D_k <= k Z; I(Y_k;Y_0) + W_k <= H(Y); W_k <= H(Y_0|Y_k).
    Gezaehlt getrennt: W_k = k Z und C_k = k Z fuer k >= 2.
    Dazu dieselbe Kette ohne Stationaritaet (Start gleichverteilt), rechts Summe der tatsaechlichen Zufluesse (n = 3, 4, k <= 3).
(2) Schieberegister fuer m = 1, 2, 3, 4 (m' = 2m), eps = 1/2 und 1/10: unter pi und mit Produktreferenz
    e, Z, I(Y1;X0), H(X|Y), W_k, I(Y_k;Y_0), H(Y_0|Y_k); pi gegen die geschlossene Formel.
(3) 5.4 auf allen Fenstern (Raster 1/2, n = 3, 4): Identitaeten, Schranken, (a) Wiedereintritt,
    (b) frische Eingriffe ueber zwei eigene Schritte, (d) verlustfrei <=> Traeger disjunkt.
(4) ECA-Verschiebung (Regel 170) mit Block m unter gleichverteiltem Eingriff: geschlossene Form.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *
import numpy as np

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p4_zielkonflikt.txt"))
T0 = time.time()
KMAX = 4


def label_laws(K, lab, x0, k):
    cur = {((), x0): ONE}
    for _ in range(k):
        nxt = {}
        for (w, x), p in cur.items():
            for z, q in enumerate(K[x]):
                if q:
                    key = (w + (lab[z],), z)
                    nxt[key] = nxt.get(key, 0) + p * q
        cur = nxt
    law = {}
    for (w, x), p in cur.items():
        law[w] = law.get(w, 0) + p
    return law


def chain_quantities(K, lab, mu, kmax):
    """Fuer Startverteilung mu (Liste): W_k, C_k, D_k, Summe der Zufluesse, I(Y_k;Y_0), H(Y_0|Y_k), H(Y_0)."""
    n = len(K)
    J = {}
    for x0 in range(n):
        if mu[x0]:
            for w, p in label_laws(K, lab, x0, kmax).items():
                J[(lab[x0], x0) + w] = mu[x0] * p
    res = []
    # gerichtete Terme: I(Y_j; X_{j-1} | Y_{0:j-1}) und Zufluesse I(Y_j; X_{j-1} | Y_{j-1})
    hist = {((lab[x],), x): mu[x] for x in range(n) if mu[x]}
    Dterms, Zterms = [], []
    k_ = nl(lab)
    for j in range(1, kmax + 1):
        Jd = {}
        for (h, x), p in hist.items():
            for s, ms in enumerate(label_mass(K, x, lab, k_)):
                if ms:
                    Jd[(h, x, s, h[-1])] = Jd.get((h, x, s, h[-1]), 0) + p * ms
        Dterms.append(CMI(Jd, (2,), (1,), (0,)))
        Zterms.append(CMI(Jd, (2,), (1,), (3,)))
        nxt = {}
        for (h, x), p in hist.items():
            for z, q in enumerate(K[x]):
                if q:
                    key = (h + (lab[z],), z)
                    nxt[key] = nxt.get(key, 0) + p * q
        hist = nxt
    HY0 = Hm(J, (0,))
    for k in range(1, kmax + 1):
        W = CMI(J, (k + 1,), (1,), (0,))
        C = CMI(J, tuple(range(2, k + 2)), (1,), (0,))
        selfm = MI(J, (k + 1,), (0,))
        forget = Hm(J, (0, k + 1)) - Hm(J, (k + 1,))
        res.append(dict(k=k, W=W, C=C, D=math.fsum(Dterms[:k]), Zsum=math.fsum(Zterms[:k]), selfm=selfm,
                        forget=forget, HY=HY0, HYk=Hm(J, (k + 1,))))
    return res, Zterms


out("=== P4 (1): Saetze 5.2 und 5.3 ===")
for n in (3, 4):
    t0 = time.time()
    labs = label_partitions(n, 2, n - 1)
    st = dict(pairs=0, checks=0, viol_WC=0, viol_CD=0, viol_DkZ=0, viol_cap=0, viol_forget=0,
              W_eq_kZ_k2=0, C_eq_kZ_k2=0, Zpos=0, ns_checks=0, ns_viol=0)
    for K in grid_kernels(n, 2):
        pi = stationary(K)
        mu = [Fr(1, n)] * n
        for lab in labs:
            st['pairs'] += 1
            rows, Zt = chain_quantities(K, lab, pi, KMAX)
            Z = Zt[0]
            st['Zpos'] += Z > TOL
            for r in rows:
                k = r['k']
                st['checks'] += 1
                if r['W'] > r['C'] + TOL:
                    st['viol_WC'] += 1
                if r['C'] > r['D'] + TOL:
                    st['viol_CD'] += 1
                if r['D'] > k * Z + TOL:
                    st['viol_DkZ'] += 1
                if r['selfm'] + r['W'] > r['HY'] + TOL:
                    st['viol_cap'] += 1
                if r['W'] > r['forget'] + TOL:
                    st['viol_forget'] += 1
                if k >= 2 and Z > TOL:
                    st['W_eq_kZ_k2'] += abs(r['W'] - k * Z) < TOL
                    st['C_eq_kZ_k2'] += abs(r['C'] - k * Z) < TOL
            # ohne Stationaritaet
            rows_ns, _ = chain_quantities(K, lab, mu, 3)
            for r in rows_ns:
                st['ns_checks'] += 1
                if r['W'] > r['C'] + TOL or r['C'] > r['D'] + TOL or r['D'] > r['Zsum'] + TOL:
                    st['ns_viol'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2) Schieberegister
out("\n=== P4 (2): Schieberegister (m' = 2m) ===")


def shift_arrays(m, mp_, eps):
    nb = m + mp_
    N = 2 ** nb
    succ0 = np.zeros(N, dtype=np.int64)   # Nachfolger ohne Kippen
    succ1 = np.zeros(N, dtype=np.int64)   # Nachfolger mit Kippen des neuen Bits
    lab = np.zeros(N, dtype=np.int64)
    labE = np.zeros(N, dtype=np.int64)
    for x in range(N):
        bits = [(x >> (nb - 1 - i)) & 1 for i in range(nb)]
        S, E = bits[:m], bits[m:]
        newS = [E[0]] + S[:-1]
        base = E[1:]
        for flip, arr in ((0, succ0), (1, succ1)):
            nbits = newS + base + [E[0] ^ flip]
            y = 0
            for b in nbits:
                y = 2 * y + b
            arr[x] = y
        sv = 0
        for b in S:
            sv = 2 * sv + b
        ev = 0
        for b in E:
            ev = 2 * ev + b
        lab[x], labE[x] = sv, ev
    p0, p1 = 1 - eps / 2, eps / 2
    return succ0, succ1, p0, p1, lab, labE


def Hv(p):
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def shift_quantities(m, mp_, eps, ref):
    succ0, succ1, p0, p1, lab, labE = shift_arrays(m, mp_, eps)
    N = len(lab)
    # pi per Potenzmethode
    pi = np.full(N, 1.0 / N)
    for _ in range(20000):
        new = np.zeros(N)
        np.add.at(new, succ0, p0 * pi)
        np.add.at(new, succ1, p1 * pi)
        if np.abs(new - pi).sum() < 1e-15:
            pi = new
            break
        pi = new
    # geschlossene Formel: pi(s,e) = 2^-m' prod_i [(1-eps/2) falls s_i = e_{m'-i+1}, sonst eps/2]
    nb = m + mp_
    formula = np.zeros(N)
    for x in range(N):
        bits = [(x >> (nb - 1 - i)) & 1 for i in range(nb)]
        S, E = bits[:m], bits[m:]
        pr = 2.0 ** (-mp_)
        for i in range(m):
            pr *= (1 - eps / 2) if S[i] == E[mp_ - 1 - i] else eps / 2
        formula[x] = pr
    dev = np.abs(pi - formula).max()
    nY = 2 ** m
    if ref == 'pi':
        w = pi
    else:   # Produktreferenz pi_Y x pi_E
        pY = np.bincount(lab, weights=pi, minlength=nY)
        pE = np.bincount(labE, weights=pi, minlength=2 ** mp_)
        w = pY[lab] * pE[labE]
    # g_k[x, y] = P(Y_k = y | X_0 = x)
    g = np.zeros((N, nY))
    g[np.arange(N), lab] = 1.0
    res = {}
    HY0 = Hv(np.bincount(lab, weights=w, minlength=nY))
    HX = Hv(w)
    res['HXgY'] = HX - HY0
    res['dev_pi_formula'] = dev
    Wk = []
    for k in range(1, m + 2):
        g = p0 * g[succ0] + p1 * g[succ1]
        # H(Y_k | X_0)
        HYkX0 = float(sum(w[x] * Hv(g[x]) for x in range(N)))
        # joint (Y_0, Y_k)
        J0k = np.zeros((nY, nY))
        np.add.at(J0k, lab, w[:, None] * g)
        HY0Yk = Hv(J0k.ravel())
        HYk = Hv(J0k.sum(axis=0))
        I_k_0 = HY0 + HYk - HY0Yk
        I_k_X0 = HYk - HYkX0
        Wk.append(dict(k=k, W=I_k_X0 - I_k_0, selfm=I_k_0, forget=HY0Yk - HYk, IkX0=I_k_X0))
    res['e'] = Wk[0]['selfm'] / Wk[0]['IkX0']
    res['Z'] = Wk[0]['W']
    res['IY1X0'] = Wk[0]['IkX0']
    res['W'] = Wk
    return res


for m in (1, 2, 3, 4):
    for eps in (0.5, 0.1):
        for ref in ('pi', 'perp'):
            t0 = time.time()
            r = shift_quantities(m, 2 * m, eps, ref)
            hh = -(eps / 2) * math.log2(eps / 2) - (1 - eps / 2) * math.log2(1 - eps / 2)
            ws = "; ".join(f"k={w['k']}: W={w['W']:.6f}, I(Y_k;Y_0)={w['selfm']:.6f}, H(Y_0|Y_k)={w['forget']:.6f}"
                           for w in r['W'])
            out(f"  m={m}, m'={2*m}, eps={eps}, Referenz {ref}: e={r['e']:.6f} ((m-1)/m={(m-1)/m:.6f}), Z={r['Z']:.6f}, "
                f"I(Y1;X0)={r['IY1X0']:.6f}, H(X|Y)={r['HXgY']:.6f} (Formel m'-m+m h(eps/2) = {2*m - m + m*hh:.6f}), "
                f"max|pi - Formel|={r['dev_pi_formula']:.2e}; {ws}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (3) Satz 5.4
out("\n=== P4 (3): Satz 5.4, alle Fenster (Raster 1/2) ===")
for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, delta_pos=0, viol_inflow_pdelta=0, viol_inflow_e=0, viol_inflow_bound=0, viol_delta_bound=0,
              e_undef=0, viol_reentry=0, viol_fresh2=0, fresh2_noN_diff=0, lossless=0, viol_lossless_disjoint=0)
    maxdiff_noN = 0.0
    for K in grid_kernels(n, 2):
        pi = stationary(K)
        for r in range(1, n):
            for A in combinations(range(n), r):
                st['pairs'] += 1
                W = window(K, A, pi)
                A_, B, hit, T = W['A'], W['B'], W['hit'], W['T']
                Jd = do_joint(K, W, pi)          # (Z0, N0, X, Z1)
                Delta = MI(hit_joint(W, pi), (0,), (1,))
                st['delta_pos'] += Delta > TOL
                pout = sum((W['piA'][i] * sum((K[a][x] for x in B), ZERO) for i, a in enumerate(A_)), ZERO)
                inflow = CMI(Jd, (3,), (2,), (0, 1))
                if abs(inflow - float(pout) * Delta) > TOL:
                    st['viol_inflow_pdelta'] += 1
                if Delta > math.log2(min(len(A_), len(B))) + TOL:
                    st['viol_delta_bound'] += 1
                Iall = MI(Jd, (3,), (0, 1, 2))
                Iown = MI(Jd, (3,), (0, 1))
                if Iall <= TOL:
                    st['e_undef'] += 1
                else:
                    eA = Iown / Iall
                    if abs(inflow - (1 - eA) * Iall) > TOL:
                        st['viol_inflow_e'] += 1
                    if inflow > (1 - eA) * math.log2(len(A_)) + TOL:
                        st['viol_inflow_bound'] += 1
                # (a) Wiedereintritt: Z_2 ~ T_A(Z_1, .)
                J2 = {}
                for (z0, n0, x, z1), p in Jd.items():
                    i1 = A_.index(z1)
                    for j, z2 in enumerate(A_):
                        if T[i1][j]:
                            J2[(z0, n0, x, z1, z2)] = p * T[i1][j]
                if abs(CMI(J2, (3, 4), (2,), (0, 1)) - inflow) > TOL:
                    st['viol_reentry'] += 1
                # (b) zwei eigene Schritte mit frischen Eingriffen X0, X1 ~ pi_B; X_j wird immer gezogen
                #     (unabhaengig von N_j) und nur bei N_j = 1 benutzt
                piB = sum((pi[x] for x in B), ZERO)

                def one_step(a, x):
                    """{(n, z): P} fuer einen eigenen Schritt aus a mit eingesetztem x."""
                    kA = sum((K[a][y] for y in A_), ZERO)
                    d = {}
                    for j, z in enumerate(A_):
                        if K[a][z]:
                            d[(0, z)] = d.get((0, z), 0) + K[a][z]
                        if (1 - kA) and hit[x][j]:
                            d[(1, z)] = d.get((1, z), 0) + (1 - kA) * hit[x][j]
                    return d

                J3 = {}
                for i0, z0 in enumerate(A_):
                    for x0 in B:
                        for (n0, z1), p1_ in one_step(z0, x0).items():
                            for x1 in B:
                                for (n1, z2), p2_ in one_step(z1, x1).items():
                                    key = (z0, n0, x0, z1, n1, x1, z2)
                                    J3[key] = J3.get(key, 0) + W['piA'][i0] * pi[x0] / piB * p1_ * pi[x1] / piB * p2_
                PN0 = sum((p for k_, p in J3.items() if k_[1] == 1), ZERO)
                PN1 = sum((p for k_, p in J3.items() if k_[4] == 1), ZERO)
                lhs = CMI(J3, (3, 6, 1, 4), (2, 5), (0,))       # I(Z1,Z2,N0,N1; X0,X1 | Z0)
                if abs(lhs - float(PN0 + PN1) * Delta) > TOL:
                    st['viol_fresh2'] += 1
                noN = CMI(J3, (3, 6), (2, 5), (0,))               # ohne Austrittsanzeigen
                if abs(noN - lhs) > TOL:
                    st['fresh2_noN_diff'] += 1
                    maxdiff_noN = max(maxdiff_noN, lhs - noN)
                # (d) verlustfrei <=> Traeger disjunkt
                if B and Delta > TOL:
                    supp = [set(j for j in range(len(A_)) if hit[x][j]) for x in B]
                    disjoint = all(not (supp[i] & supp[j]) for i in range(len(B)) for j in range(i + 1, len(B)))
                    J1 = {k_: p for k_, p in Jd.items() if k_[1] == 1}
                    lossless = is_fn(J1, (3,), (2,))
                    st['lossless'] += lossless
                    if lossless != disjoint:
                        st['viol_lossless_disjoint'] += 1
    out(f"n={n}: {st}; groesster Unterschied mit/ohne Austrittsanzeigen = {maxdiff_noN:.6f} bit; {time.time()-t0:.1f} s")

# 4-Zyklus
K = [[Fr(v) for v in r] for r in ([0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0])]
pi = stationary(K)
W = window(K, (0, 2), pi)
Jd = do_joint(K, W, pi)
Delta = MI(hit_joint(W, pi), (0,), (1,))
J1 = {k_: p for k_, p in Jd.items() if k_[1] == 1}
out(f"  4-Zyklus: Delta={f(Delta)}, Zufluss unter Eingriff={f(CMI(Jd,(3,),(2,),(0,1)))}, "
    f"e(A)={f(MI(Jd,(3,),(0,1))/MI(Jd,(3,),(0,1,2)))}, H(X|Z0,N0,Z1)={f(Hm(Jd,(0,1,2,3)) - Hm(Jd,(0,1,3)))}, "
    f"I^do(Z1;Z0)={f(MI(Jd,(3,),(0,)))}")

# ------------------------------------------------------------------ (4) ECA-Verschiebung
out("\n=== P4 (4): Regel 170 (Verschiebung) mit Block aus m Zellen, gleichverteilter Eingriff, geschlossene Form ===")
out("  e_u = (m-1)/m; Weltbild nach m Schritten m (1 - h(eps_m)), eps_k = (1 - (1-2 eps)^k)/2 (Ring n >= 2m)")
for m in (4, 8):
    for eps in (0.001, 0.01):
        ek = (1 - (1 - 2 * eps) ** m) / 2
        hk = -ek * math.log2(ek) - (1 - ek) * math.log2(1 - ek)
        out(f"  m={m}, eps={eps}: e_u = {(m-1)/m:.4f}, Weltbild bei k=m: {m*(1-hk):.4f} bit")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
