# -*- coding: utf-8 -*-
"""Checks for sections 2 and 3 of ../proofs.md: state images between simultaneous parts; and 4.3(b).

Part A: all irreducible kernels with entries in {0, 1/2, 1} on 3 and 4 states, all ordered
        pairs of factors (partitions with at least 2 blocks), offsets -3..3.
Part B: deterministic cycles Z_n, n = 3..7, all ordered pairs of factors.
Part C: random periodic kernels with randomness inside the cyclic classes.
Part D: named examples with their numbers.
Run: python3 m1_state_images.py   (writes out_m1_state_images.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from wb import *

out = Out("out_m1_state_images.txt")
t0 = time.time()
KM = 3


def lag_tables(K, pi, parts, mmax):
    """P[m] = K^m for m = 0..mmax."""
    P = [matpow(K, 0)]
    for _ in range(mmax):
        P.append(matmul(P[-1], K))
    return P


def H_cond_lag(K, pi, lab_t, lab_h, k, P):
    """H(lab_t(X_t) | lab_h(X_{t+k})) under pi, k any sign; also returns I(lab_h(X_{t+k}); lab_t(X_t))."""
    n = len(K)
    J = {}
    kk = abs(k)
    for x in range(n):
        for z in range(n):
            p = pi[x] * P[kk][x][z]
            if p:
                key = (lab_t[x], lab_h[z]) if k >= 0 else (lab_t[z], lab_h[x])
                J[key] = J.get(key, 0) + p
    return Hm(J, (0, 1)) - Hm(J, (1,)), MI(J, (0,), (1,))


def partA(n):
    parts = [p for p in label_partitions(n) if nl(p) >= 2]
    np_ = len(parts)
    c = dict(kernels=0, periodic=0, triples=0, lossless=0, lossless_kge1=0,
             v_test=0, v_count=0, v_sealed=0, v_self=0, v_quant=0,
             mutual=0, mutual_m0=0, mutual_nz=0, mutual_nz_diff=0, mutual_nz_diff_hpos=0,
             mutual_nz_proper_diff=0, v_bij=0, v_lag=0, v_aper=0, v_phase=0, v_size=0,
             v_selfeq=0, v_bothsealed=0, m11=0, v_m11_sealed=0, m11_free=0, v_m11_free=0,
             k0_lossless=0, v_k0=0, v_k0_free=0, free_pairs=0, hold_news=0, c_43b=0, v_43b=0,
             factors=0, phase_factors=0, v_news_lemma=0, hold_prev_phase=0, hold_prev_det=0,
             news=0, v_news=0, eq_lossless=0, v_eq_bij=0, eq_oneway=0, v_eq_oneway=0,
             free_mutual_nz=0, v_E1=0)
    mingap = None
    for K in grid_kernels(n, 2):
        c['kernels'] += 1
        pi = stationary(K)
        d, D = period(K)
        if d > 1:
            c['periodic'] += 1
        hK = entropy_rate(K, pi)
        S = supp_pow(K, 2 * KM)
        # Lemma 1.4: a factor is a function of the phase <=> Y_t is a function of X_(t-j) for every j >= 1
        # (checked for j = 1..12; at j = 12 every K^j is strictly positive inside the cyclic classes)
        S12 = supp_pow(K, 12)
        ident = list(range(n))
        fnphase = []
        for p in parts:
            mm = {}
            fp = all(mm.setdefault(D[x], p[x]) == p[x] for x in range(n))
            fnphase.append(fp)
            c['factors'] += 1
            c['phase_factors'] += fp
            past = all(lossless_fn(K, ident, p, -j, S12) is not None for j in range(1, 13))
            if past != fp or (lossless_fn(K, ident, p, -12, S12) is not None) != fp:
                c['v_news_lemma'] += 1
        P = lag_tables(K, pi, parts, 2 * KM)
        HY = [H(label_dist(pi, p).values()) for p in parts]
        sealed = [closed(K, p) for p in parts]
        I1X = [mk.step_measures(K, p, pi)['IY1X0'] for p in parts]      # I(Y_{t+1}; X_t)
        # self conditional entropies H(Y_t | Y_{t+m}) for m = -6..6
        Hself = [[H_cond_lag(K, pi, p, p, m, P)[0] for m in range(-2 * KM, 2 * KM + 1)] for p in parts]
        # simultaneous mutual information and freeness
        Isim = {}
        free = {}
        for i in range(np_):
            for j in range(np_):
                J = {}
                for x in range(n):
                    key = (parts[i][x], parts[j][x])
                    J[key] = J.get(key, 0) + pi[x]
                Isim[(i, j)] = MI(J, (0,), (1,))
                free[(i, j)] = (len(J) == nl(parts[i]) * nl(parts[j]))
        L = {}      # (i, j, k) -> loss of the image of j in i at offset k
        F = {}      # exact function or None
        for i in range(np_):
            for j in range(np_):
                if free[(i, j)]:
                    c['free_pairs'] += 1
                for k in range(-KM, KM + 1):
                    c['triples'] += 1
                    loss, mi = H_cond_lag(K, pi, parts[j], parts[i], k, P)
                    fm = lossless_fn(K, parts[i], parts[j], k, S)
                    L[(i, j, k)] = loss
                    F[(i, j, k)] = fm
                    if (fm is not None) != (loss < TOL):
                        c['v_test'] += 1
                    # 2.1(b) counting
                    gap = loss - (HY[j] - HY[i])
                    if gap < -TOL:
                        c['v_count'] += 1
                    # 2.1(d): a sealed holder gains nothing over time
                    if sealed[i] and k >= 1:
                        l0 = L[(i, j, 0)] if (i, j, 0) in L else H_cond_lag(K, pi, parts[j], parts[i], 0, P)[0]
                        if loss < l0 - TOL:
                            c['v_sealed'] += 1
                    # 2.2: self-memory <= what the other shared + what the holder carries beyond the image
                    selfmem = HY[i] - Hself[i][k + 2 * KM]          # I(Y1_{t+k}; Y1_t)
                    slack = HY[i] - mi                               # H(Y1_{t+k} | Y2_t)
                    if selfmem > Isim[(i, j)] + slack + TOL:
                        c['v_self'] += 1
                    if fm is not None:
                        c['lossless'] += 1
                        # U6: between parts of equal size a lossless image is a renamed copy
                        if nl(parts[i]) == nl(parts[j]):
                            c['eq_lossless'] += 1
                            if (len(set(fm.values())) != len(fm) or abs(HY[i] - HY[j]) > TOL
                                    or abs(selfmem - Isim[(i, j)]) > TOL):
                                c['v_eq_bij'] += 1
                            if k >= 1 and I1X[i] > TOL:
                                # 4.3(b), one-way form: e(S1) <= 1 - (1 - I(Y1;Y2)/H)/k
                                c['eq_oneway'] += 1
                                e1 = (HY[i] - Hself[i][1 + 2 * KM]) / I1X[i]
                                if e1 > 1 - (1 - Isim[(i, j)] / HY[i]) / k + TOL:
                                    c['v_eq_oneway'] += 1
                        if k >= 1:
                            c['lossless_kge1'] += 1
                            # the part that is held is not determined by its own previous state
                            if Hself[j][-1 + 2 * KM] > TOL and parts[i] != parts[j]:
                                c['hold_news'] += 1
                                c['hold_prev_phase'] += fnphase[j]
                                c['hold_prev_det'] += (hK <= TOL)
                            # the part that is held carries news (Lemma 1.4: it is not a function of the phase)
                            if not fnphase[j]:
                                c['news'] += 1
                                if parts[i] == parts[j] or not Hself[j][-1 + 2 * KM] > TOL:
                                    c['v_news'] += 1
                        if k == 0:
                            c['k0_lossless'] += 1
                            if not mk.finer_eq(parts[i], parts[j]):
                                c['v_k0'] += 1
                            if free[(i, j)]:
                                c['v_k0_free'] += 1
                    elif k == 0 and mk.finer_eq(parts[i], parts[j]):
                        c['v_k0'] += 1
        # mutual
        for i in range(np_):
            for j in range(np_):
                for k in range(-KM, KM + 1):
                    for l in range(-KM, KM + 1):
                        m = k + l
                        # quantitative form of 2.3
                        if L[(i, j, k)] + L[(j, i, l)] < Hself[i][m + 2 * KM] - TOL:
                            c['v_quant'] += 1
                        if L[(i, j, k)] + L[(j, i, l)] < Hself[j][m + 2 * KM] - TOL:
                            c['v_quant'] += 1
                        if F[(i, j, k)] is None or F[(j, i, l)] is None:
                            continue
                        c['mutual'] += 1
                        fm, gm = F[(i, j, k)], F[(j, i, l)]
                        if len(set(fm.values())) != len(fm) or len(set(gm.values())) != len(gm):
                            c['v_bij'] += 1
                        if nl(parts[i]) != nl(parts[j]) or abs(HY[i] - HY[j]) > TOL:
                            c['v_size'] += 1
                        # self-memory at the offset equals the simultaneous mutual information
                        selfmem = HY[i] - Hself[i][k + 2 * KM]
                        if abs(selfmem - Isim[(i, j)]) > TOL:
                            c['v_selfeq'] += 1
                        if m == 0:
                            c['mutual_m0'] += 1
                            continue
                        c['mutual_nz'] += 1
                        if lossless_fn(K, parts[i], parts[i], abs(m), S) is None:
                            c['v_lag'] += 1
                        if d == 1:
                            c['v_aper'] += 1
                        for p in (parts[i], parts[j]):
                            mm = {}
                            for x in range(n):
                                if mm.setdefault(D[x], p[x]) != p[x]:
                                    c['v_phase'] += 1
                                    break
                        if HY[i] > math.log2(d) + TOL:
                            c['v_phase'] += 1
                        if parts[i] != parts[j]:
                            c['mutual_nz_diff'] += 1
                            if hK > TOL:
                                c['mutual_nz_diff_hpos'] += 1
                            if nl(parts[i]) < n and nl(parts[j]) < n:
                                c['mutual_nz_proper_diff'] += 1
                            if sealed[i] or sealed[j]:
                                c['v_bothsealed'] += 1
                        if free[(i, j)]:
                            # Theorem 2.6: free parts, |m| >= q, equality only for even q and k = l = q/2 mod q
                            c['free_mutual_nz'] += 1
                            qq = nl(parts[i])
                            if abs(m) < qq or (abs(m) == qq and (qq % 2 or k % qq != qq // 2 or l % qq != qq // 2)):
                                c['v_E1'] += 1
                        if k >= 1 and l >= 1:
                            # 4.3(b): the next state is a function of the world state, and the self-share is bounded
                            c['c_43b'] += 1
                            e1 = (HY[i] - Hself[i][1 + 2 * KM]) / I1X[i]
                            if abs(I1X[i] - HY[i]) > TOL or e1 > 1 - (1 - Isim[(i, j)] / HY[i]) / k + TOL:
                                c['v_43b'] += 1
                        if (k, l) == (1, 1):
                            c['m11'] += 1
                            joint_lab = coord_lab(list(zip(parts[i], parts[j])), (0, 1))
                            if not closed(K, joint_lab):
                                c['v_m11_sealed'] += 1
                            if free[(i, j)]:
                                c['m11_free'] += 1
                                if nl(parts[i]) != 2:
                                    c['v_m11_free'] += 1
    return c


out("Checks for sections 2 and 3 (state images between simultaneous parts)")
out("=" * 78)
for n in (3, 4):
    c = partA(n)
    out(f"\nPart A, n = {n}: kernels {c['kernels']} (periodic: {c['periodic']}), "
        f"triples (kernel, ordered pair of factors, offset) {c['triples']}")
    out(f"  2.1(a) support criterion of Lemma 1.1 agrees with H(Y2_t|Y1_(t+k)) < tol: violations {c['v_test']}")
    out(f"  2.1(b) loss >= H(Y2) - H(Y1): violations {c['v_count']}")
    out(f"  2.1(c) sealed holder, k >= 1: loss >= simultaneous loss: violations {c['v_sealed']}")
    out(f"  2.2 self-memory <= I(Y1;Y2) + H(Y1_(t+k)|Y2_t): violations {c['v_self']}")
    out(f"  lossless one-way images: {c['lossless']} (with k >= 1: {c['lossless_kge1']}; "
        f"with k >= 1, different partitions and a part held that is not determined by its own previous state: {c['hold_news']}, "
        f"of these the part held is a function of the phase in {c['hold_prev_phase']}, the world deterministic in {c['hold_prev_det']})")
    out(f"  Lemma 1.4: factors {c['factors']}, functions of the phase {c['phase_factors']}; "
        f"[function of the phase] <=> [Y_t a function of X_(t-j) for j = 1..12] <=> [for j = 12]: violations {c['v_news_lemma']}")
    out(f"  2.1(d) lossless images with k >= 1 of a part that carries news (not a function of the phase): {c['news']}; "
        f"of these with equal partitions or a part held that is determined by its own previous state: {c['v_news']}")
    out(f"  2.2(b) lossless images between parts of equal size: {c['eq_lossless']}; f not a bijection, H(Y1) != H(Y2) or "
        f"self-memory != I(Y1;Y2): {c['v_eq_bij']}")
    out(f"  4.3(b) one-way: lossless images of a part of equal size with k >= 1 and Z-share defined: {c['eq_oneway']}; "
        f"e(S1) > 1 - (1 - I(Y1;Y2)/H)/k: {c['v_eq_oneway']}")
    out(f"  2.6 free mutually lossless triples with k+l != 0: {c['free_mutual_nz']}; |k+l| < q, or |k+l| = q without "
        f"(q even, k = l = q/2 mod q): {c['v_E1']}")
    out(f"  3.1 offset 0: lossless {c['k0_lossless']}; lossless <=> sigma_1 refines sigma_2: violations {c['v_k0']}; "
        f"lossless free pairs at offset 0: {c['v_k0_free']} (free ordered pairs: {c['free_pairs']})")
    out(f"  2.3(h) L(1<-2,k) + L(2<-1,l) >= H(Yi_t | Yi_(t+k+l)): violations {c['v_quant']}")
    out(f"  mutual lossless (pair, k, l): {c['mutual']}; with k+l = 0: {c['mutual_m0']}; with k+l != 0: {c['mutual_nz']}")
    out(f"  2.3(a) bijections / equal sizes and entropies: violations {c['v_bij']} / {c['v_size']}")
    out(f"  2.3(c) lag-|m| determinism: violations {c['v_lag']}")
    out(f"  2.3(d),(e) mutual lossless with k+l != 0 in an aperiodic chain: {c['v_aper']}; "
        f"part not a function of the phase or H(Y) > log2 d: {c['v_phase']}")
    out(f"  2.3(b) self-memory at the offset = I(Y1_t;Y2_t): violations {c['v_selfeq']}")
    out(f"  with different partitions: {c['mutual_nz_diff']} (both proper: {c['mutual_nz_proper_diff']}; "
        f"in worlds with h(K) > 0: {c['mutual_nz_diff_hpos']}); 2.3(f) one of the two sealed: {c['v_bothsealed']}")
    out(f"  2.4 offsets (1,1): {c['m11']}; union not sealed: {c['v_m11_sealed']}; free pairs: {c['m11_free']}, "
        f"of these not two bits: {c['v_m11_free']}")
    out(f"  4.3(b) mutually lossless with k, l >= 1: {c['c_43b']} triples; I(Y1_(t+1);X_t) != H(Y1) or "
        f"e(S1) > 1 - (1 - I(Y1;Y2)/H)/k: {c['v_43b']}")
    out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Part B: cycles
def refine_shift(u1, u2, k, n):
    """Is u2(c) a function of u1(c+k) for all c in Z_n?  Returns the map or None."""
    m = {}
    for cpos in range(n):
        a = u1[(cpos + k) % n]
        if m.setdefault(a, u2[cpos]) != u2[cpos]:
            return None
    return m


out("\nPart B: deterministic cycles Z_n, all ordered pairs of factors, offsets 0..n-1")
for n in range(3, 8):
    parts = [p for p in label_partitions(n) if nl(p) >= 2]
    cnt = dict(pairs=0, mutual_pairs=0, mutual_diff=0, v_lag=0, v_sealed=0, free_mutual=0, m11_free=0, v_m11=0,
               v_group=0, v_E1=0)
    def sealed_cyc(u):
        return refine_shift(u, u, -1, n) is not None          # u(c+1) is a function of u(c)
    for u1 in parts:
        hold12 = None
        for u2 in parts:
            cnt['pairs'] += 1
            k12 = [k for k in range(n) if refine_shift(u1, u2, k, n) is not None]   # part 1 holds part 2 at offset k
            if not k12:
                continue
            k21 = [k for k in range(n) if refine_shift(u2, u1, k, n) is not None]
            if not k21:
                continue
            cnt['mutual_pairs'] += 1
            # lag group of part 1: lags at which part 1 determines itself (as holder of its own past)
            lags = [dl for dl in range(n) if refine_shift(u1, u1, dl, n) is not None]
            p = min(dl for dl in lags if dl > 0) if any(dl > 0 for dl in lags) else n
            if any(dl % p for dl in lags) or n % p:
                cnt['v_group'] += 1
            # every round trip is a multiple of p, and the offsets form one coset mod p
            if any((k + l) % p for k in k12 for l in k21) or len({k % p for k in k12}) != 1:
                cnt['v_lag'] += 1
            if u1 != u2:
                cnt['mutual_diff'] += 1
                if sealed_cyc(u1) or sealed_cyc(u2):
                    cnt['v_sealed'] += 1
            free = len(set(zip(u1, u2))) == nl(u1) * nl(u2)
            if free:
                cnt['free_mutual'] += 1
                qq = nl(u1)
                if p < qq or (p == qq and (qq % 2 or any(k % qq != qq // 2 for k in k12 + k21))):
                    cnt['v_E1'] += 1
            if 1 in k12 and 1 in k21 and free:
                cnt['m11_free'] += 1
                if nl(u1) != 2 or n % 4:
                    cnt['v_m11'] += 1
    out(f"  n = {n}: ordered pairs {cnt['pairs']}, mutually lossless {cnt['mutual_pairs']} "
        f"(different partitions {cnt['mutual_diff']}, free {cnt['free_mutual']}); "
        f"lag set not a subgroup pZ with p | n: {cnt['v_group']}; round trip not in pZ or offsets not one coset: {cnt['v_lag']}; "
        f"different partitions with a sealed part: {cnt['v_sealed']}; free with offsets (1,1): {cnt['m11_free']} "
        f"(not two bits or 4 not dividing n: {cnt['v_m11']}); 2.6 free with p < q, or p = q without (q even, offsets = q/2 mod q): "
        f"{cnt['v_E1']}")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Part C: random periodic kernels
out("\nPart C: random kernels with period d and randomness inside the cyclic classes")
rng = random.Random(11)
tot = dict(kernels=0, hpos=0, pairs=0, mutual_nz=0, mutual_nz_diff=0, v=0, phase_pairs=0, v_phase_pairs=0,
           free=0, v_E1=0)
for trial in range(400):
    d = rng.choice((2, 3, 4))
    sizes = [rng.choice((1, 2, 2, 3)) for _ in range(d)]
    n = sum(sizes)
    if n > 7 or n < d + 1:
        continue
    cls = []
    for ci, s in enumerate(sizes):
        cls += [ci] * s
    K = [[ZERO] * n for _ in range(n)]
    for x in range(n):
        tgt = [y for y in range(n) if cls[y] == (cls[x] + 1) % d]
        w = [rng.choice((0, 1, 1, 2)) for _ in tgt]
        if sum(w) == 0:
            w[rng.randrange(len(tgt))] = 1
        for y, wy in zip(tgt, w):
            K[x][y] = Fr(wy, sum(w))
    if not irreducible(K):
        continue
    dd, D = period(K)
    if dd != d:
        continue
    pi = stationary(K)
    hK = entropy_rate(K, pi)
    tot['kernels'] += 1
    if hK > TOL:
        tot['hpos'] += 1
    S = supp_pow(K, 2 * d)
    parts = [p for p in label_partitions(n) if nl(p) >= 2]
    if len(parts) > 250:
        parts = rng.sample(parts, 250)
    # (i) random pairs: any mutually lossless pair must consist of readings of the phase
    hold = {}
    for i, p1 in enumerate(parts):
        for j, p2 in enumerate(parts):
            for k in range(0, d + 1):
                if lossless_fn(K, p1, p2, k, S) is not None:
                    hold.setdefault((i, j), []).append(k)
    for (i, j), ks in hold.items():
        if (j, i) not in hold:
            continue
        tot['pairs'] += 1
        for k in ks:
            for l in hold[(j, i)]:
                if k + l == 0:
                    continue
                tot['mutual_nz'] += 1
                if len(set(zip(parts[i], parts[j]))) == nl(parts[i]) * nl(parts[j]):
                    tot['free'] += 1
                    qq = nl(parts[i])
                    if k + l < qq or (k + l == qq and (qq % 2 or k % qq != qq // 2 or l % qq != qq // 2)):
                        tot['v_E1'] += 1
                if parts[i] != parts[j]:
                    tot['mutual_nz_diff'] += 1
                for p in (parts[i], parts[j]):
                    mm = {}
                    for x in range(n):
                        if mm.setdefault(D[x], p[x]) != p[x]:
                            tot['v'] += 1
                            break
    # (ii) converse: two readings u1, u2 of the phase with u2(c) = f(u1(c+k)) are mutually lossless
    for _ in range(20):
        q = rng.choice([qq for qq in (2, 3, 4) if qq <= d])
        u1 = [rng.randrange(q) for _ in range(d)]
        if len(set(u1)) < 2:
            continue
        k = rng.randrange(d)
        ren = list(range(max(u1) + 1))
        rng.shuffle(ren)
        u2 = [ren[u1[(cc + k) % d]] for cc in range(d)]
        lab1 = [u1[D[x]] for x in range(n)]
        lab2 = [u2[D[x]] for x in range(n)]
        tot['phase_pairs'] += 1
        ok1 = lossless_fn(K, lab1, lab2, k, supp_pow(K, max(k, d))) is not None
        ok2 = lossless_fn(K, lab2, lab1, d - k if k else 0, supp_pow(K, d)) is not None
        if not (ok1 and ok2):
            tot['v_phase_pairs'] += 1
out(f"  kernels {tot['kernels']} (with h(K) > 0: {tot['hpos']}); mutually lossless ordered pairs of factors {tot['pairs']}; "
    f"(pair, k, l) with k+l != 0: {tot['mutual_nz']} (different partitions: {tot['mutual_nz_diff']}); "
    f"part not a function of the phase: {tot['v']}; free: {tot['free']}, of these with round trip < q, or = q without "
    f"(q even, k = l = q/2 mod q): {tot['v_E1']}")
out(f"  2.3(g) converse: pairs of phase readings u2 = f(u1(. + k)): {tot['phase_pairs']}; not mutually lossless: {tot['v_phase_pairs']}")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Part D: named examples
out("\nPart D: examples")


def report_pair(name, K, lab1, lab2, ks=(1, 2, 3), extra=None):
    pi = stationary(K)
    d, D = period(K)
    P = lag_tables(K, pi, None, 6)
    out(f"  {name}: n = {len(K)}, period d = {d}, h(K) = {f(entropy_rate(K, pi))} bit, "
        f"H(Y1) = {f(H(label_dist(pi, lab1).values()))}, H(Y2) = {f(H(label_dist(pi, lab2).values()))}")
    J0 = {}
    for x in range(len(K)):
        key = (lab1[x], lab2[x])
        J0[key] = J0.get(key, 0) + pi[x]
    out(f"    I(Y1_t;Y2_t) = {f(MI(J0, (0,), (1,)))}; "
        f"e(S1) = {f(mk.step_measures(K, lab1, pi)['e'])}, e(S2) = {f(mk.step_measures(K, lab2, pi)['e'])}; "
        f"S1 sealed: {closed(K, lab1)}, S2 sealed: {closed(K, lab2)}")
    for k in ks:
        l12, i12 = H_cond_lag(K, pi, lab2, lab1, k, P)
        l21, i21 = H_cond_lag(K, pi, lab1, lab2, k, P)
        s1 = H_cond_lag(K, pi, lab1, lab1, k, P)
        s2 = H_cond_lag(K, pi, lab2, lab2, k, P)
        out(f"    k = {k}: H(Y2_t|Y1_(t+k)) = {f(l12)}, H(Y1_t|Y2_(t+k)) = {f(l21)}, "
            f"I(Y1_(t+k);Y1_t) = {f(s1[1])}, I(Y2_(t+k);Y2_t) = {f(s2[1])}")


# twisted swap: (a, b) -> (b, 1-a)
states = product_states((2, 2))
K_ts = kernel_from_step(states, lambda s: {(s[1], 1 - s[0]): 1})
report_pair("twisted swap (a,b) -> (b, not a)", K_ts, coord_lab(states, (0,)), coord_lab(states, (1,)), ks=(1, 2, 3, 4))

# noisy twisted swap
out("  noisy twisted swap (a,b) -> (b + n1, not a + n2), n_i ~ Bern(eps) independent:")
out("    eps | H(Y2_t|Y1_(t+1)) | h(eps) | I(Y1_(t+1);Y1_t) | H(Y1_t|Y1_(t+2)) | h(2 eps (1-eps)) | sum of the two losses")
for eps in (Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    def step(s, eps=eps):
        o = {}
        for n1, p1 in ((0, 1 - eps), (1, eps)):
            for n2, p2 in ((0, 1 - eps), (1, eps)):
                t = (s[1] ^ n1, (1 - s[0]) ^ n2)
                o[t] = o.get(t, 0) + p1 * p2
        return o
    Kn = kernel_from_step(states, step)
    pin = stationary(Kn)
    Pn = lag_tables(Kn, pin, None, 3)
    l1, _ = H_cond_lag(Kn, pin, coord_lab(states, (1,)), coord_lab(states, (0,)), 1, Pn)
    l2, _ = H_cond_lag(Kn, pin, coord_lab(states, (0,)), coord_lab(states, (1,)), 1, Pn)
    sm = H_cond_lag(Kn, pin, coord_lab(states, (0,)), coord_lab(states, (0,)), 1, Pn)[1]
    s2 = H_cond_lag(Kn, pin, coord_lab(states, (0,)), coord_lab(states, (0,)), 2, Pn)[0]
    out(f"    {eps} | {f(l1)} | {f(h2(eps))} | {f(sm)} | {f(s2)} | {f(h2(2 * eps * (1 - eps)))} | {f(l1 + l2)}")

# thermometer in a noisy world: y' = e, e' = e + Bern(eps)  (part 1 = thermometer y, part 2 = e)
out("  thermometer y' = e, e' = e + Bern(eps): part 1 = y holds part 2 = e at offset 1")
for eps in (Fr(1, 2), Fr(1, 10), Fr(1, 1000)):
    Kt = kernel_from_step(states, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    report_pair(f"thermometer, eps = {eps}", Kt, coord_lab(states, (0,)), coord_lab(states, (1,)), ks=(1, 2))

# four states, period 3, with randomness: 0 -> 3, 1 -> 3, 2 -> {0, 1}, 3 -> 2
K4 = [[ZERO, ZERO, ZERO, ONE], [ZERO, ZERO, ZERO, ONE], [HALF, HALF, ZERO, ZERO], [ZERO, ZERO, ONE, ZERO]]
report_pair("period-3 world with a coin: 0,1 -> 3 -> 2 -> {0,1}; sigma_1 = {3}|rest, sigma_2 = {2}|rest",
            K4, [0, 0, 0, 1], [0, 0, 1, 0], ks=(1, 2, 3))
out(f"    exact: part 1 holds part 2 at offset 2: {lossless_fn(K4, [0,0,0,1], [0,0,1,0], 2) is not None}; "
    f"part 2 holds part 1 at offset 1: {lossless_fn(K4, [0,0,1,0], [0,0,0,1], 1) is not None}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
