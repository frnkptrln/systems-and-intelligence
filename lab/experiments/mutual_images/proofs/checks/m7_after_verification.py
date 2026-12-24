# -*- coding: utf-8 -*-
"""Checks made after the verification of 24 December 2026.

Every finding of the verifier's report (../../verification/theory.md: F1-F8, L1, U1-U14,
E1-E3) that rests on an example, a count or a witness is recomputed here with the tools of
wb.py, and so is the side finding of the literature check on 7.3.  The witness sequences of
the verifier are embedded below as data; nothing is read from another folder.

Part 1   F1   correlation through noise shared between a part and the rest (8.1(d))
Part 2   F2   no image measure obeys all bounds: one-time pad against the directed information
Part 3   F3   product references and the outflow; non-stationary form of the cut bound (4.2(f))
Part 4   F4, F6   P4 depends on the reference; P4 for all product references <=> P3
Part 5   F5, F8, U6, U12   self-share and delay
Part 6   L1   networks: the common ancestors screen off by their path
Part 7   U1, U2   windows: lazy cycles, the two-state example, a duration that is read off
Part 8   E1   round trip of free parts beside any rest (Theorem 2.6)
Part 9   E3   closed two-part worlds with q = 9 (Theorem 2.7); generalized de Bruijn cycles
Part 10  E2   the bound of 7.3 is attained; necessary condition (Theorem 7.4)
Part 11  U14  strictly positive kernels; the conditional notion of the automata report
Run: python3 m7_after_verification.py   (writes out_m7_after_verification.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from itertools import product, combinations, permutations
from wb import *

out = Out("out_m7_after_verification.txt")
t0 = time.time()


# ------------------------------------------------------------------ helpers
def images(K, rho, l1, l2, lR, k, P=None):
    """(W_k, Wbar_k) of part 2 for part 1 under the reference rho (list over states)."""
    J = ref_joint(K, rho, [l1, l2, lR], k, P)
    return CMI(J, (3,), (1,), (0, 2)), CMI(J, (3,), (1,), (0,))


def inflow(K, mu, labU):
    """One-step inflow of the factor U under the law mu of X_0: I_mu(U_1; X_0 | U_0)."""
    n = len(K)
    J = {}
    for x in range(n):
        if not mu[x]:
            continue
        for z in range(n):
            p = mu[x] * K[x][z]
            if p:
                key = (labU[x], x, labU[z])
                J[key] = J.get(key, 0) + p
    return CMI(J, (2,), (1,), (0,))


def push(mu, K):
    n = len(K)
    return [sum((mu[x] * K[x][z] for x in range(n) if mu[x] and K[x][z]), ZERO) for z in range(n)]


def uniform(n):
    return [Fr(1, n)] * n


def product_ref(states, margs):
    """Product reference: margs[i] = list of weights for coordinate i."""
    rho = []
    for s in states:
        w = ONE
        for i, v in enumerate(s):
            w *= margs[i][v]
        rho.append(w)
    assert sum(rho) == 1
    return rho


def no_state_image(K, states, hold, held, kmax):
    """Exact: for every k = 1..kmax the law of the coordinates `hold` at time k under P_s does not
    depend on the coordinates `held` of s (all other coordinates fixed).  This is P3."""
    labh = coord_lab(states, hold)
    other = tuple(i for i in range(len(states[0])) if i not in held)
    groups = {}
    for i, s in enumerate(states):
        groups.setdefault(tuple(s[j] for j in other), []).append(i)
    P = matpow(K, 0)
    for k in range(1, kmax + 1):
        P = matmul(P, K)
        for members in groups.values():
            if len({state_law(P, labh, i) for i in members}) != 1:
                return False
    return True


def same_partition(l1, l2):
    return mk.finer_eq(l1, l2) and mk.finer_eq(l2, l1)


def product_step(K, labA, labB):
    """Exact: K(w, {A' = x, B' = y}) = K(w, {A' = x}) K(w, {B' = y}) for all w, x, y."""
    n = len(K)
    for w in range(n):
        ja, jb, jab = {}, {}, {}
        for z in range(n):
            p = K[w][z]
            if p:
                ja[labA[z]] = ja.get(labA[z], 0) + p
                jb[labB[z]] = jb.get(labB[z], 0) + p
                jab[(labA[z], labB[z])] = jab.get((labA[z], labB[z]), 0) + p
        for x, px in ja.items():
            for y, py in jb.items():
                if jab.get((x, y), 0) != px * py:
                    return False
    return True


def directed_info(K, rho, l1, l2, kmax):
    """Massey's directed information from part 2 to part 1 over k = 1..kmax steps, given Y1_0."""
    J = path_joint(K, rho, [l1, l2], kmax)
    a = lambda t: 2 * t
    b = lambda t: 2 * t + 1
    di, acc = [], 0.0
    for k in range(1, kmax + 1):
        acc += CMI(J, (a(k),), tuple(b(t) for t in range(k)), tuple(a(t) for t in range(k)))
        di.append(acc)
    return di


def rand_ci_kernel(rng, sizes, probs, pself=0.7, pother=0.5):
    """Random kernel with conditionally independent coordinates on a product of bits."""
    nc = len(sizes)
    while True:
        pa = []
        for v in range(nc):
            pa.append(tuple(u for u in range(nc) if rng.random() < (pself if u == v else pother)))
        tabs = []
        for v in range(nc):
            tabs.append({cfg: rng.choice(probs) for cfg in product(*[range(sizes[u]) for u in pa[v]])})
        laws = []
        for v in range(nc):
            def law(s, v=v):
                p1 = tabs[v][tuple(s[u] for u in pa[v])]
                return {0: 1 - p1, 1: p1}
            laws.append(law)
        states, K = indep_kernel(sizes, laws)
        if irreducible(K):
            return states, K, pa


def rand_sparse_kernel(rng, n):
    while True:
        K = [[ZERO] * n for _ in range(n)]
        for x in range(n):
            deg = rng.choice((1, 2, 2, 3))
            tg = rng.sample(range(n), deg)
            w = [rng.choice((1, 1, 2)) for _ in tg]
            for y, wy in zip(tg, w):
                K[x][y] = Fr(wy, sum(w))
        if irreducible(K):
            return K


out("Checks after the verification of 24 December 2026")
out("=" * 78)

# ------------------------------------------------------------------ Part 1: F1
out("\nPart 1 (F1): noise shared between part 2 and the rest, later heard by part 1")


def step_F1(s):
    a, b, r = s
    o = {}
    for b2, law in ((0, {0: Fr(9, 10), 1: Fr(1, 10)}), (1, {1: Fr(9, 10), 0: Fr(1, 10)}), (b, {0: HALF, 1: HALF})):
        for r2, pr in law.items():
            t = (r, b2, r2)
            o[t] = o.get(t, 0) + Fr(1, 3) * pr
    return o


states, K = product_kernel((2, 2, 2), step_F1)
la, lb, lr = coord_lab(states, (0,)), coord_lab(states, (1,)), coord_lab(states, (2,))
pi = stationary(K)
d, D = period(K)
out(f"  world on {{0,1}}^3, (a, b, r): b is set to 0, set to 1 or kept (1/3 each); r' takes the set value with error 1/10, "
    f"a fair coin if b is kept; a' = r")
out(f"  irreducible: {irreducible(K)}, period {d}, pi uniform: {len(set(pi)) == 1}, h(K) = {f(entropy_rate(K, pi))} bit")
vals = []
for k in range(-3, 4):
    J = joint_lagX(K, pi, [la, lb], abs(k))
    v = MI(J, (2,), (1,)) if k >= 0 else MI(J, (0,), (3,))
    vals.append((k, v))
out("  I(Y1_(t+k); Y2_t) for k = -3..3: " + ", ".join(f"{k}: {fz(v)}" for k, v in vals))
out(f"  no image in any state, k = 1..8 (exact): part 1 of part 2: {no_state_image(K, states, (0,), (1,), 8)}; "
    f"part 2 of part 1: {no_state_image(K, states, (1,), (0,), 8)}; the rest of part 2: {no_state_image(K, states, (2,), (1,), 8)}")
b1 = bisimulation(K, la)
b2 = bisimulation(K, lb)
out(f"  part 2 sealed: {closed(K, lb)}; rest sealed: {closed(K, lr)}; part 1 sealed: {closed(K, la)}")
out(f"  hull of part 1 (coarsest sealed refinement) = (a, r): {same_partition(b1, coord_lab(states, (0, 2)))}; "
    f"hull of part 2 = part 2: {same_partition(b2, lb)}; "
    f"P1 both ways (the hull of the one ignores the other): "
    f"{all(b1[i] == b1[j] for i, s in enumerate(states) for j, t in enumerate(states) if s[0] == t[0] and s[2] == t[2])}, "
    f"{all(b2[i] == b2[j] for i, s in enumerate(states) for j, t in enumerate(states) if s[1] == t[1])}")
out(f"  step of the two parts a product: {product_step(K, la, lb)}; step of (part 2, rest) a product: {product_step(K, lb, lr)}; "
    f"hulls free: {len(set(zip(b1, b2))) == nl(b1) * nl(b2)}; step of the two hulls a product: {product_step(K, b1, b2)}")

# ------------------------------------------------------------------ Part 2: F2
out("\nPart 2 (F2): the image with the rest held fixed is not bounded by the directed information")
states, K = product_kernel((2, 2, 2), lambda s: {(s[1] ^ s[2], b2, r2): Fr(1, 4) for b2 in (0, 1) for r2 in (0, 1)})
la, lb, lr = coord_lab(states, (0,)), coord_lab(states, (1,)), coord_lab(states, (2,))
pi = stationary(K)
di = directed_info(K, pi, la, lb, 3)
ws = [images(K, pi, la, lb, lr, k) for k in (1, 2, 3)]
out(f"  one-time pad X4 (a' = b xor r, b' and r' fresh coins), under pi: W_k = {[fz(w[0]) for w in ws]}, "
    f"Wbar_k = {[fz(w[1]) for w in ws]}, directed information over k steps = {[fz(v) for v in di]}")
# the hulls of the one-time pad are free and move independently: a flow without any correlation (8.1, in words)
hx1 = bisimulation(K, la)
hx2 = bisimulation(K, lb)
lxor = [s[1] ^ s[2] for s in states]
lag = []
for k in range(-3, 4):
    J = joint_lagX(K, pi, [la, lb], abs(k))
    lag.append(MI(J, (2,), (1,)) if k >= 0 else MI(J, (0,), (3,)))
out(f"  hulls in X4: hull of part 1 = (a, b xor r): {same_partition(hx1, coord_lab(list(zip(la, lxor)), (0, 1)))}; "
    f"hull of part 2 = part 2: {same_partition(hx2, lb)}; hulls free: {len(set(zip(hx1, hx2))) == nl(hx1) * nl(hx2)}; "
    f"step of the hulls a product: {product_step(K, hx1, hx2)}; I(Y1_(t+k); Y2_t) for k = -3..3: {[fz(v) for v in lag]}")
rng = random.Random(71)
cnt = dict(checks=0, w_gt_di=0, wbar_gt_di=0, w_gt_cut=0)
for fam in range(2):
    for trial in range(150):
        if fam == 0:
            states, K, pa = rand_ci_kernel(rng, (2, 2, 2), (ZERO, Fr(1, 4), HALF, Fr(3, 4), ONE))
        else:
            states = product_states((2, 2, 2))
            K = rand_sparse_kernel(rng, 8)
        la, lb, lr = coord_lab(states, (0,)), coord_lab(states, (1,)), coord_lab(states, (2,))
        lE2 = coord_lab(states, (0, 2))
        pi = stationary(K)
        di = directed_info(K, pi, la, lb, 3)
        z1, a2 = inflow(K, pi, la), inflow(K, pi, lE2)
        for k in (1, 2, 3):
            w, wb = images(K, pi, la, lb, lr, k)
            cnt['checks'] += 1
            if w > di[k - 1] + TOL:
                cnt['w_gt_di'] += 1
            if wb > di[k - 1] + TOL:
                cnt['wbar_gt_di'] += 1
            if w > k * min(z1, a2) + TOL:
                cnt['w_gt_cut'] += 1
out(f"  300 random kernels on {{0,1}}^3 (150 with conditionally independent coordinates, 150 sparse), k = 1, 2, 3, under pi: "
    f"{cnt['checks']} checks; W_k > directed information in {cnt['w_gt_di']}; Wbar_k > directed information in {cnt['wbar_gt_di']}; "
    f"W_k > k min(Z_1, A_2) in {cnt['w_gt_cut']}")

# ------------------------------------------------------------------ Part 3: F3
out("\nPart 3 (F3): product references and the outflow")
st2 = product_states((2, 2))
eps = Fr(1, 10)
Kt = kernel_from_step(st2, lambda s: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
ly, le, l0 = coord_lab(st2, (0,)), coord_lab(st2, (1,)), [0] * 4
pit = stationary(Kt)
w, wb = images(Kt, uniform(4), ly, le, l0, 1)
out(f"  thermometer, eps = 1/10 (no rest): Wbar_1(u) = {fz(wb)}, W_1(u) = {fz(w)}; outflow of part 2 under pi: "
    f"A_2 = {fz(inflow(Kt, pit, ly))}; under u: {fz(inflow(Kt, uniform(4), ly))}")


def step_lock(s):
    a, b, g = s
    if g == 0:
        return {(b, b2, g2): Fr(1, 6) for b2 in (0, 1) for g2 in (1, 2, 3)}
    return {(a2, b, 0): HALF for a2 in (0, 1)}


stl, Kl = product_kernel((2, 2, 4), step_lock)
l1 = coord_lab(stl, (0,))
l2 = coord_lab(stl, (1, 2))
l0 = [0] * len(stl)
pil = stationary(Kl)
dl, Dl = period(Kl)
u = uniform(len(stl))
out(f"  lock ('Schleuse'), 16 states, part 1 = a, part 2 = (b, g), no rest: irreducible {irreducible(Kl)}, period {dl}")
mu = u
acc = 0.0
rows = []
P = matpow(Kl, 0)
for k in range(1, 5):
    P = matmul(P, Kl)
    acc += inflow(Kl, mu, l1)
    w, wb = images(Kl, u, l1, l2, l0, k, P)
    wp, wbp = images(Kl, pil, l1, l2, l0, k, P)
    rows.append((k, w, wb, k * inflow(Kl, u, l1), acc, wp, k * inflow(Kl, pil, l1)))
    mu = push(mu, Kl)
out("    k | W_k(u) | Wbar_k(u) | k A_2(u) | sum_{j<k} A_2(u K^j) | W_k(pi) | k A_2(pi)")
for r in rows:
    out("    " + " | ".join([str(r[0])] + [fz(v) for v in r[1:]]))

rng = random.Random(72)
cnt = dict(checks=0, v_nonstat=0, naive_ref=0, naive_pi=0)
for fam in range(2):
    for trial in range(150):
        if fam == 0:
            states, K, pa = rand_ci_kernel(rng, (2, 2, 2), (ZERO, Fr(1, 4), HALF, Fr(3, 4), ONE))
        else:
            states = product_states((2, 2, 2))
            K = rand_sparse_kernel(rng, 8)
        la, lb, lr = coord_lab(states, (0,)), coord_lab(states, (1,)), coord_lab(states, (2,))
        cuts = [la, coord_lab(states, (0, 2))]
        pi = stationary(K)
        a2pi = inflow(K, pi, cuts[1])
        refs = [uniform(8)]
        w3 = (Fr(1, 4), HALF, Fr(3, 4))
        m = [[x, 1 - x] for x in (rng.choice(w3), rng.choice(w3), rng.choice(w3))]
        refs.append(product_ref(states, m))
        for rho in refs:
            mu = rho
            acc = [0.0, 0.0]
            z0 = [inflow(K, rho, U) for U in cuts]
            P = matpow(K, 0)
            for k in range(1, 5):
                P = matmul(P, K)
                for i, U in enumerate(cuts):
                    acc[i] += inflow(K, mu, U)
                w, wb = images(K, rho, la, lb, lr, k, P)
                cnt['checks'] += 1
                if w > min(acc) + TOL or wb > w + TOL:
                    cnt['v_nonstat'] += 1
                if w > k * z0[1] + TOL:
                    cnt['naive_ref'] += 1
                if wb > k * a2pi + TOL:
                    cnt['naive_pi'] += 1
                mu = push(mu, K)
out(f"  300 random kernels on {{0,1}}^3, two product references each (uniform and a random one), k = 1..4: {cnt['checks']} checks; "
    f"4.2(f) Wbar_k(rho) <= W_k(rho) <= sum_(j<k) Z_(rho K^j)(U) for both cuts: violations {cnt['v_nonstat']}; "
    f"W_k(rho) > k A_2(rho) in {cnt['naive_ref']}; Wbar_k(rho) > k A_2(pi) in {cnt['naive_pi']}")

# ------------------------------------------------------------------ Part 4: F4, F6
out("\nPart 4 (F4, F6): P4 depends on the reference; P4 for all product references is P3")
states, K = product_kernel((2, 2, 2), lambda s: {(s[1] ^ s[2], b2, r2): Fr(1, 4) for b2 in (0, 1) for r2 in (0, 1)})
la, lb, lr = coord_lab(states, (0,)), coord_lab(states, (1,)), coord_lab(states, (2,))
for name, mR in (("uniform key", [HALF, HALF]), ("key (1/4, 3/4)", [Fr(1, 4), Fr(3, 4)])):
    rho = product_ref(states, [[HALF, HALF], [HALF, HALF], mR])
    w, wb = images(K, rho, la, lb, lr, 1)
    out(f"  one-time pad X4, {name}: W_1 = {fz(w)}, Wbar_1 = {fz(wb)}")


def p4_exact(K, states, mR, kmax):
    """Exact: for all k <= kmax, a, s the rho_R-average of P_(a,b,r)(Y1_k = s) does not depend on b."""
    n = len(K)
    idx = {s: i for i, s in enumerate(states)}
    P = matpow(K, 0)
    for k in range(1, kmax + 1):
        P = matmul(P, K)
        for a in (0, 1):
            laws = set()
            for b in (0, 1):
                v = [ZERO, ZERO]
                for r in (0, 1):
                    row = P[idx[(a, b, r)]]
                    for z in range(n):
                        if row[z]:
                            v[states[z][0]] += mR[r] * row[z]
                laws.add(tuple(v))
            if len(laws) != 1:
                return False
    return True


rng = random.Random(73)
cnt = dict(worlds=0, p3=0, p4u=0, p4skew_both=0, mismatch=0, p4u_not_p3=0, repaired=0)
for trial in range(1500):
    states, K, pa = rand_ci_kernel(rng, (2, 2, 2), (ZERO, HALF, ONE))
    cnt['worlds'] += 1
    p3 = no_state_image(K, states, (0,), (1,), 8)
    p4u = p4_exact(K, states, [HALF, HALF], 8)
    pa_ = p4_exact(K, states, [Fr(1, 4), Fr(3, 4)], 8)
    pb_ = p4_exact(K, states, [Fr(3, 4), Fr(1, 4)], 8)
    cnt['p3'] += p3
    cnt['p4u'] += p4u
    cnt['p4skew_both'] += (pa_ and pb_)
    if p3 != (pa_ and pb_):
        cnt['mismatch'] += 1
    if p3 and not p4u:
        cnt['mismatch'] += 1
    if p4u and not p3:
        cnt['p4u_not_p3'] += 1
        if not (pa_ and pb_):
            cnt['repaired'] += 1
out(f"  1500 random kernels on {{0,1}}^3 with conditionally independent coordinates, probabilities in {{0, 1/2, 1}}, k <= 8, exact: "
    f"P3 in {cnt['p3']}, P4(u) in {cnt['p4u']}, P4 for both skew keys (1/4, 3/4) and (3/4, 1/4) in {cnt['p4skew_both']}; "
    f"[P3 <=> P4 for the two skew keys] or [P3 => P4(u)] violated: {cnt['mismatch']}; "
    f"P4(u) without P3: {cnt['p4u_not_p3']}, of these with an image under one of the skew keys: {cnt['repaired']}")

# ------------------------------------------------------------------ Part 5: F5, F8
out("\nPart 5 (F5, F8, U6): self-share and delay")
for eps in (Fr(1, 10), Fr(1, 1000)):
    Kt = kernel_from_step(st2, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    pit = stationary(Kt)
    sm = mk.step_measures(Kt, ly, pit)
    J = {}
    for x in range(4):
        J[(ly[x], le[x])] = J.get((ly[x], le[x]), 0) + pit[x]
    h21 = Hm(J, (0, 1)) - Hm(J, (0,))
    out(f"  thermometer, eps = {eps}: e(S1) = {f(sm['e'])}, Z_1 = {f(sm['Z'])}, H(Y2|Y1) = {f(h21)}, "
        f"lossless at offset 1: {lossless_fn(Kt, ly, le, 1) is not None}; bound of 4.3(a): k >= {f(h21 / sm['Z'])}")
st8, K8 = product_kernel((2, 2, 2), lambda s: {(s[2], s[1] ^ n, b2): (Fr(1, 10) if n else Fr(9, 10)) * HALF
                                             for n in (0, 1) for b2 in (0, 1)})
lp1, lp2 = coord_lab(st8, (0, 1)), coord_lab(st8, (2,))
pi8 = stationary(K8)
sm = mk.step_measures(K8, lp1, pi8)
J = {}
for x in range(8):
    J[(lp1[x], lp2[x])] = J.get((lp1[x], lp2[x]), 0) + pi8[x]
out(f"  F8, part 1 = (y, z), y' = b, z' = z + Bern(1/10), part 2 = b a fresh coin: lossless at offset 1: "
    f"{lossless_fn(K8, lp1, lp2, 1) is not None}; I(Y1;Y2) = {fz(MI(J, (0,), (1,)))}, H(Y1) = {f(Hm(J, (0,)))}, "
    f"H(Y2) = {f(Hm(J, (1,)))}, e(S1) = {f(sm['e'])} (the bound 1 - (1 - I/H)/k would give 0); Z_1 = {f(sm['Z'])} >= H(Y2|Y1) = "
    f"{f(Hm(J, (0, 1)) - Hm(J, (0,)))}")

# ------------------------------------------------------------------ Part 6: L1
out("\nPart 6 (L1): in a network without a directed path between 1 and 2, the common ancestors screen off by their path")
rng = random.Random(74)
cnt = dict(nets=0, v_closed=0, v_exact=0, corr=0, corr_given_now=0)
probs = (Fr(1, 4), HALF, Fr(3, 4))
while cnt['nets'] < 40:
    nc = 4
    pa = [tuple(u for u in range(nc) if rng.random() < (0.6 if u == v else 0.35)) for v in range(nc)]

    def anc(v):
        seen = {v}
        st = [v]
        while st:
            x = st.pop()
            for u in pa[x]:
                if u not in seen:
                    seen.add(u)
                    st.append(u)
        return seen
    A1, A2 = anc(0), anc(1)
    C = A1 & A2
    if 0 in A2 or 1 in A1 or not C:
        continue
    tabs = [{cfg: rng.choice(probs) for cfg in product(*[range(2) for _ in pa[v]])} for v in range(nc)]
    laws = []
    for v in range(nc):
        def law(s, v=v):
            p1 = tabs[v][tuple(s[u] for u in pa[v])]
            return {0: 1 - p1, 1: p1}
        laws.append(law)
    states, K = indep_kernel((2,) * nc, laws)
    assert irreducible(K)
    cnt['nets'] += 1
    if any(u not in C for c in C for u in pa[c]):
        cnt['v_closed'] += 1
    V1, V2, Cc = tuple(sorted(A1 - C)), tuple(sorted(A2 - C)), tuple(sorted(C))
    lV1, lV2, lC = coord_lab(states, V1), coord_lab(states, V2), coord_lab(states, Cc)
    pi = stationary(K)
    T = 2
    J = path_joint(K, pi, [lV1, lV2, lC], T)        # key: (v1_0, v2_0, c_0, v1_1, v2_1, c_1, ...)
    i1 = tuple(3 * t for t in range(1, T + 1))
    i2 = tuple(3 * t + 1 for t in range(1, T + 1))
    cond = tuple(3 * t + 2 for t in range(T + 1)) + (0, 1)
    if not cond_indep(J, i1, i2, cond):
        cnt['v_exact'] += 1
    J0 = marg(J, (0, 1, 2))
    if not cond_indep(J0, (0,), (1,)):
        cnt['corr'] += 1
        if not cond_indep(J0, (0,), (1,), (2,)):
            cnt['corr_given_now'] += 1
out(f"  {cnt['nets']} random networks on {{0,1}}^4 with strictly positive transition probabilities, no directed path between the "
    f"coordinates 1 and 2 and common ancestors C: C not closed under parents: {cnt['v_closed']}; exact identity "
    f"I(V1_(1:2); V2_(1:2) | C_(0:2), V1_0, V2_0) = 0 with V_i = An(i) minus C violated: {cnt['v_exact']}; "
    f"An(1) minus C and An(2) minus C correlated at equal times: {cnt['corr']}, still correlated given the present state of C: "
    f"{cnt['corr_given_now']}")

# ------------------------------------------------------------------ Part 7: U1, U2
out("\nPart 7 (U1, U2): windows")


def last_visit_lossless(K, A_hold, A_other):
    pi = stationary(K)
    Kr = reverse_kernel(K, pi)
    rh = hitting(Kr, set(A_other))[0]
    return all(len(rh[a]) == 1 for a in A_hold), {a: sorted(rh[a]) for a in A_hold}


def backward_sources(K, a, A_other):
    n = len(K)
    seen = {a}
    stack = [a]
    src = set()
    while stack:
        y = stack.pop()
        for x in range(n):
            if K[x][y]:
                if x in A_other:
                    src.add(x)
                elif x not in seen:
                    seen.add(x)
                    stack.append(x)
    return src


def sojourn_determined(K, A_hold, A_other):
    """Covering windows: for every a in A_hold the whole last sojourn of the other window (the word
    of its states, including its length) is a function of a.  As in m4_windows.py."""
    n = len(K)
    Ah, Ao = set(A_hold), set(A_other)
    assert len(Ah) + len(Ao) == n
    pred = [[x for x in range(n) if K[x][y]] for y in range(n)]
    for a in A_hold:
        src = backward_sources(K, a, Ao)
        if len(src) != 1:
            return False
        y = next(iter(src))
        seen = set()
        while True:
            if y in seen:
                return False
            seen.add(y)
            pa_ = [x for x in pred[y] if x in Ah]
            po = [x for x in pred[y] if x in Ao]
            if pa_ and po:
                return False
            if not po:
                break
            if len(po) != 1:
                return False
            y = po[0]
    return True


for s in (Fr(1, 10), HALF, Fr(7, 10), Fr(9, 10)):
    Kc = [[ZERO] * 4 for _ in range(4)]
    for x in range(4):
        Kc[x][(x + 1) % 4] = ONE
    Kc[0][0] = s
    Kc[0][1] = 1 - s
    pic = stationary(Kc)
    ok1, _ = last_visit_lossless(Kc, (0, 2), (1, 3))
    ok2, _ = last_visit_lossless(Kc, (1, 3), (0, 2))
    out(f"  lazy 4-cycle, one lazy state with staying probability {s}: pi(lazy) = {pic[0]} (1/(4-3s) = {1 / (4 - 3 * s)}), "
        f"h(K) = {f(entropy_rate(Kc, pic))}, h(s)/(4-3s) = {f(h2(s) / float(4 - 3 * s))}; both images lossless: {ok1 and ok2}")
K2 = [[HALF, HALF], [ONE, ZERO]]
pi2 = stationary(K2)
ok1, v1 = last_visit_lossless(K2, (0,), (1,))
ok2, v2 = last_visit_lossless(K2, (1,), (0,))
out(f"  two states a -> a or b (1/2 each), b -> a; windows {{a}}, {{b}}: both images lossless (one value each): {ok1 and ok2}; "
    f"h(K) = {f(entropy_rate(K2, pi2))} bit")
# U2: a1 -> a1 or b1 (1/2 each), b1 -> a2 -> c -> b2 -> a1; states a1, b1, a2, c, b2
Ku = [[ZERO] * 5 for _ in range(5)]
Ku[0][0] = HALF; Ku[0][1] = HALF; Ku[1][2] = ONE; Ku[2][3] = ONE; Ku[3][4] = ONE; Ku[4][0] = ONE
piu = stationary(Ku)
A1, A2 = (0, 2), (1, 3, 4)
ok1, v1 = last_visit_lossless(Ku, A1, A2)
ok2, v2 = last_visit_lossless(Ku, A2, A1)
out(f"  U2: a1 -> a1 or b1 (1/2 each), b1 -> a2 -> c -> b2 -> a1; windows {{a1, a2}}, {{b1, c, b2}}: h(K) = {f(entropy_rate(Ku, piu))}; "
    f"last visits lossless: {ok1}, {ok2}; whole last sojourn of the other determined: window 1: {sojourn_determined(Ku, A1, A2)} "
    f"(a2 after the sojourn b1 of length 1, a1 after the sojourn c b2 of length 2), window 2: {sojourn_determined(Ku, A2, A1)}")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ sequences on a clock
def lag_generator(u):
    """Smallest j >= 1 for which u(c+j) is a function of u(c), c in Z_P (j = P always works)."""
    P = len(u)
    for j in range(1, P + 1):
        m = {}
        ok = True
        for c in range(P):
            if m.setdefault(u[c], u[(c + j) % P]) != u[(c + j) % P]:
                ok = False
                break
        if ok:
            return j
    return P


def holds(u_hold, u_held, k):
    """Is u_held(c) a function of u_hold(c+k) for all c?"""
    P = len(u_hold)
    m = {}
    for c in range(P):
        x = u_hold[(c + k) % P]
        if m.setdefault(x, u_held[c]) != u_held[c]:
            return False
    return True


# ------------------------------------------------------------------ Part 8: E1
out("\nPart 8 (E1, Theorem 2.6): free parts beside any rest, round trip >= q")
# (i) brute force: all sequences u: Z_P -> {0..q-1} (onto), all k; part 2 reads u(. + k)
for q, Pmax in ((2, 14), (3, 10)):
    cnt = dict(free=0, v=0, eq=0, v_eq=0)
    pmin = None
    seen_p = set()
    for P in range(q * q, Pmax + 1):
        for u in product(range(q), repeat=P):
            if len(set(u)) < q:
                continue
            p = None
            for k in range(1, P):
                if len({(u[c], u[(c + k) % P]) for c in range(P)}) != q * q:
                    continue
                if p is None:
                    p = lag_generator(u)
                cnt['free'] += 1
                seen_p.add(p)
                if p < q:
                    cnt['v'] += 1
                if p == q:
                    cnt['eq'] += 1
                    if q % 2 or k % q != q // 2:
                        cnt['v_eq'] += 1
    out(f"  q = {q}, all sequences on Z_P with q^2 <= P <= {Pmax} and all offsets k: free pairs (u, u(.+k)) {cnt['free']}; "
        f"values of p: {sorted(seen_p)}; p < q: {cnt['v']}; p = q: {cnt['eq']}, of these not (q even and k = q/2 mod q): {cnt['v_eq']}")
out(f"  time {time.time() - t0:.1f} s")
# (ii) structured: all sequences with lag generator p <= q, for every clock length: u(c+p) = phi(u(c))
for q in (2, 3, 4, 5):
    if q <= 4:
        phis = list(permutations(range(q)))
        note = "all permutations phi"
    else:
        # one permutation per cycle type (a renaming of the letters conjugates phi)
        phis = [(0, 1, 2, 3, 4), (1, 0, 2, 3, 4), (1, 0, 3, 2, 4), (1, 2, 0, 3, 4), (1, 2, 0, 4, 3), (1, 2, 3, 0, 4), (1, 2, 3, 4, 0)]
        note = "one permutation phi per cycle type"
    cnt = dict(seqs=0, free=0, v=0, eq=0, v_eq=0)
    for phi in phis:
        # order of phi
        o, cur = 1, phi
        while cur != tuple(range(q)):
            cur = tuple(phi[x] for x in cur)
            o += 1
        for p in range(1, q + 1):
            P = p * o
            for w in product(range(q), repeat=p):
                u = list(w)
                for c in range(p, P):
                    u.append(phi[u[c - p]])
                if len(set(u)) < q or lag_generator(u) != p:
                    continue
                cnt['seqs'] += 1
                for k in range(P):
                    if len({(u[c], u[(c + k) % P]) for c in range(P)}) != q * q:
                        continue
                    cnt['free'] += 1
                    if p < q:
                        cnt['v'] += 1
                    else:
                        cnt['eq'] += 1
                        if q % 2 or k % q != q // 2:
                            cnt['v_eq'] += 1
    out(f"  q = {q}, every sequence with lag generator p <= q on a clock of any length ({note}): {cnt['seqs']} sequences; "
        f"free pairs (u, u(.+k)): {cnt['free']}; with p < q: {cnt['v']}; with p = q: {cnt['eq']}, "
        f"of these not (q even and k = q/2 mod q): {cnt['v_eq']}")
out(f"  time {time.time() - t0:.1f} s")
# (iii) the verifier's sequence, and a world in product form with a one-bit rest built on it
seq = [int(ch) for ch in "000211102221"]
p = lag_generator(seq)
ks = [k for k in range(12) if holds(seq, [seq[(c + 2) % 12] for c in range(12)], k)]
ls = [l for l in range(12) if holds([seq[(c + 2) % 12] for c in range(12)], seq, l)]
out(f"  sequence 000211102221 (q = 3, P = 12): lag generator p = {p}; part 2 = u(. + 2): pairs free: "
    f"{len({(seq[c], seq[(c + 2) % 12]) for c in range(12)}) == 9}; part 1 holds part 2 at offsets {ks}, part 2 holds part 1 at {ls}")
pos = {}
for c in range(12):
    pos.setdefault((seq[c], seq[(c + 2) % 12]), []).append(c)
stw = product_states((3, 3, 2))
clock = {}
for (a, b, r) in stw:
    cs = pos[(a, b)]
    clock[(a, b, r)] = cs[r % len(cs)]
byclock = {}
for s, c in clock.items():
    byclock.setdefault(c, []).append(s)
Kw = kernel_from_step(stw, lambda s: {t: Fr(1, len(byclock[(clock[s] + 1) % 12])) for t in byclock[(clock[s] + 1) % 12]})
l1, l2 = coord_lab(stw, (0,)), coord_lab(stw, (1,))
piw = stationary(Kw)
dw, Dw = period(Kw)
S = supp_pow(Kw, 12)
own = [j for j in range(1, 13) if lossless_fn(Kw, l1, l1, j, S) is not None]
k12 = [k for k in range(0, 13) if lossless_fn(Kw, l1, l2, k, S) is not None]
k21 = [k for k in range(0, 13) if lossless_fn(Kw, l2, l1, k, S) is not None]
out(f"  world on {{0,1,2}}^2 x {{0,1}} (18 states): the pair (a, b) = (u(c), u(c+2)) with the rest bit telling apart the two clock "
    f"positions of the pairs that occur twice; a step moves to a uniformly chosen state of the next clock position")
out(f"    irreducible: {irreducible(Kw)}, period {dw}, h(K) = {f(entropy_rate(Kw, piw))} bit; part 1 determines itself at the lags "
    f"{own}; part 1 holds part 2 at the offsets {k12}, part 2 holds part 1 at {k21}; smallest round trip "
    f"{min(k + l for k in k12 for l in k21 if k + l > 0)} (q = 3, q^2 = 9)")

# ------------------------------------------------------------------ Part 9: E3 and generalized de Bruijn cycles
out("\nPart 9 (E3, Theorem 2.7): closed two-part worlds with q = 9")
s27 = [int(ch) for ch in "060564506337720487273150641171375317448801568084231752282483428556612376165042830"]
u2 = [s27[(c + 3) % 81] for c in range(81)]
out(f"  the verifier's sequence of length {len(s27)}: letters {sorted(set(s27))[0]}..{sorted(set(s27))[-1]}; "
    f"pairs (u(c), u(c+3)) all different: {len({(s27[c], u2[c]) for c in range(81)}) == 81}; lag generator p = {lag_generator(s27)}; "
    f"part 1 holds part 2 = u(. + 3) at the offsets {[k for k in range(81) if holds(s27, u2, k)]}, "
    f"part 2 holds part 1 at {[l for l in range(81) if holds(u2, s27, l)]}")
phi = {}
for c in range(81):
    phi[s27[c]] = s27[(c + 27) % 81]
cyc = []
left = set(range(9))
while left:
    x = min(left)
    cy = [x]
    left.discard(x)
    while phi[cy[-1]] != x:
        cy.append(phi[cy[-1]])
        left.discard(cy[-1])
    cyc.append(tuple(cy))
out(f"    the permutation phi with u(c+27) = phi(u(c)) has the cycles {cyc}")


def de_bruijn(q, N):
    """Standard Lyndon-word construction (as in m5_n_parts.py)."""
    a = [0] * (q * N)
    seq = []

    def db(t, p):
        if t > N:
            if N % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, q):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq


d9 = de_bruijn(9, 2)
out(f"  de Bruijn sequence of order 2 over 9 letters: length {len(d9)}, pairs (u(c), u(c+1)) all different: "
    f"{len({(d9[c], d9[(c + 1) % 81]) for c in range(81)}) == 81}, lag generator p = {lag_generator(d9)}")
# 2.7(a): in a closed two-part world q divides p and all cycles of phi have the length q^2/p.
# q = 4: complete search for p = 8 (phi a fixed-point-free involution; one of the three, the others are renamings)
phi4 = (1, 0, 3, 2)
cnt = dict(seqs=0, sols=0)
byk = {}
ex = None
for w in product(range(4), repeat=8):
    u = list(w) + [phi4[x] for x in w]
    if len(set(u)) < 4:
        continue
    ks = [k for k in range(1, 16) if len({(u[c], u[(c + k) % 16]) for c in range(16)}) == 16]
    if not ks or lag_generator(u) != 8:
        continue
    cnt['seqs'] += 1
    for k in ks:
        cnt['sols'] += 1
        byk[k] = byk.get(k, 0) + 1
    if ex is None:
        ex = (u, ks)
out(f"  q = 4, closed two-part worlds with p = 8 (u(c+8) = phi(u(c)), phi = (0 1)(2 3)), complete search: sequences {cnt['seqs']}, "
    f"solutions (u, k) {cnt['sols']}, by k: {dict(sorted(byk.items()))}"
    + (f"; first: {''.join(map(str, ex[0]))} with k in {ex[1]}" if ex else ""))
# all closed two-part worlds on {0,1,2}^2 and on {0,1}^2: p and the cycle lengths of phi
for q in (2, 3):
    P = q * q
    seen = {}
    for u in product(range(q), repeat=P):
        if u[0] != 0:
            continue
        ks = [k for k in range(1, P) if len({(u[c], u[(c + k) % P]) for c in range(P)}) == P]
        if not ks:
            continue
        pp = lag_generator(u)
        ph = {}
        for c in range(P):
            ph[u[c]] = u[(c + pp) % P]
        lens = []
        left = set(range(q))
        while left:
            x = min(left)
            n_ = 0
            y = x
            while True:
                left.discard(y)
                n_ += 1
                y = ph[y]
                if y == x:
                    break
            lens.append(n_)
        key = (pp, tuple(sorted(lens)))
        seen[key] = seen.get(key, 0) + 1
    out(f"  q = {q}, all sequences on Z_{P} with u(0) = 0 that give a closed two-part world for some k: "
        f"(p, cycle lengths of phi): count = {seen}; q divides p and all cycles have length q^2/p: "
        f"{all(pp % q == 0 and all(l == P // pp for l in lens) for (pp, lens) in seen)}")
# 2.7(c), (d): further witnesses (found by a randomized backtracking search, checked here), and the congruence
# k = 0 (mod L) if L is odd or e is even, k = L/2 (mod L) if L is even and e is odd, with L = q^2/p, e = q/L


def closed_world_facts(u, q, k):
    P = q * q
    assert len(u) == P
    bij = len({(u[c], u[(c + k) % P]) for c in range(P)}) == P
    pp = lag_generator(u)
    ph = {}
    for c in range(P):
        ph[u[c]] = u[(c + pp) % P]
    lens = []
    left = set(range(q))
    while left:
        x = min(left)
        n_, y = 0, x
        while True:
            left.discard(y)
            n_ += 1
            y = ph[y]
            if y == x:
                break
        lens.append(n_)
    L = P // pp
    cyc_ok = pp % q == 0 and all(l == L for l in lens)
    e = q // L if cyc_ok else None
    if cyc_ok:
        want = 0 if (L % 2 == 1 or e % 2 == 0) else L // 2
        cong = (k % L == want)
    else:
        cong = None
    return bij, pp, sorted(lens), cyc_ok, cong


def construct_p_equals_q(q):
    """The construction of 2.5(c): alpha_j = 0, alpha_(j+q/2) = j; u(c) = i for c in U + i q."""
    al = [0] * q
    for j in range(q // 2):
        al[j + q // 2] = j
    u = [None] * (q * q)
    for j in range(q):
        for i in range(q):
            u[(j + q * al[j] + i * q) % (q * q)] = i
    return u


wit = [
    (4, 2, construct_p_equals_q(4), "construction of 2.5(c)"),
    (4, 2, [int(ch) for ch in "0001223211103323"], "first sequence of the complete search above"),
    (4, 1, de_bruijn(4, 2), "de Bruijn"),
    (6, 3, construct_p_equals_q(6), "construction of 2.5(c)"),
    (6, 3, [int(ch) for ch in "445531032202553342140010334450251121"], "backtracking"),
    (6, 1, [int(ch) for ch in "445031022140042352554120133051153243"], "backtracking; a de Bruijn sequence"),
    (6, 1, de_bruijn(6, 2), "de Bruijn (Lyndon words)"),
    (8, 8, [int(ch) for ch in "4153012341717777526012305242444463712301635355557042301270606666"], "backtracking"),
    (8, 2, [int(ch) for ch in "0001220144016623224522674445666711103310551077323354337655547776"], "backtracking"),
    (8, 1, de_bruijn(8, 2), "de Bruijn (Lyndon words)"),
    (9, 3, s27, "the verifier's sequence"),
    (9, 1, d9, "de Bruijn (Lyndon words)"),
    (10, 1, [int(ch) for ch in "7970485056954623172491833082996437713674001255398168615941478457320635809221938875266027651103442890"],
     "backtracking; a de Bruijn sequence"),
    (10, 1, de_bruijn(10, 2), "de Bruijn (Lyndon words)"),
]
out("  witnesses for 2.7(c) and checks of 2.7(a), (d): q, k | pairs all different | p | cycle lengths of phi | "
    "q divides p and all cycles have length q^2/p | congruence of (d)")
for q, k, u, src in wit:
    bij, pp, lens, cyc_ok, cong = closed_world_facts(u, q, k)
    out(f"    q = {q}, k = {k} ({src}): {bij} | p = {pp} | {lens} | {cyc_ok} | {cong}")
# (d) on the complete families
cnt = dict(n=0, v=0)
for w in product(range(4), repeat=8):
    u = list(w) + [phi4[x] for x in w]
    if len(set(u)) < 4:
        continue
    for k in range(1, 16):
        if len({(u[c], u[(c + k) % 16]) for c in range(16)}) == 16:
            bij, pp, lens, cyc_ok, cong = closed_world_facts(u, 4, k)
            cnt['n'] += 1
            if not (cyc_ok and cong):
                cnt['v'] += 1
for q in (2, 3):
    P = q * q
    for u in product(range(q), repeat=P):
        for k in range(1, P):
            if len({(u[c], u[(c + k) % P]) for c in range(P)}) == P:
                bij, pp, lens, cyc_ok, cong = closed_world_facts(list(u), q, k)
                cnt['n'] += 1
                if not (cyc_ok and cong):
                    cnt['v'] += 1
out(f"  2.7(a), (d) on all closed two-part worlds with q = 2, q = 3 and on all those with q = 4 whose sequence satisfies "
    f"u(c+8) = phi(u(c)), phi = (0 1)(2 3) (p = 4 or p = 8): {cnt['n']} pairs (u, k), violations {cnt['v']}")
# generalized de Bruijn cycles for two positions {0, k}: for which k does a sequence exist?
for q in (2, 3):
    P = q * q
    res = []
    for k in range(1, P):
        nsol = 0
        for u in product(range(q), repeat=P):
            if len({(u[c], u[(c + k) % P]) for c in range(P)}) == P:
                nsol += 1
        res.append((k, nsol))
    out(f"  q = {q}: number of sequences on Z_{P} whose pairs (u(c), u(c+k)) are all different, by k: "
        + ", ".join(f"{k}: {v}" for k, v in res)
        + f"; nonzero exactly when q^2/gcd(k, q^2) >= 3: {all((v > 0) == (P // math.gcd(k, P) >= 3) for k, v in res)}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part 10: E2
out("\nPart 10 (E2, Theorem 7.4): the bound p >= q^(N-1) of 7.3 is attained; necessary condition")


def check_world_seq(q, N, s, positions):
    """World on Sigma^N whose state at clock position c is (s[c + theta_i])_i.  Returns a dict of facts,
    computed on the Markov chain itself with the support criterion."""
    P = len(s)
    assert P == q ** N
    Q = [tuple(s[(c + th) % P] for th in positions) for c in range(P)]
    bij = len(set(Q)) == P
    res = dict(bij=bij, p=lag_generator(s))
    if not bij:
        return res
    states = product_states((q,) * N)
    idx = {st: i for i, st in enumerate(states)}
    K = [[ZERO] * P for _ in range(P)]
    for c in range(P):
        K[idx[Q[c]]][idx[Q[(c + 1) % P]]] = ONE
    res['irreducible'] = irreducible(K)
    labs = [coord_lab(states, (i,)) for i in range(N)]
    S = supp_pow(K, P)
    off = {}
    for i in range(N):
        for j in range(N):
            if i != j:
                off[(i, j)] = [k for k in range(1, P + 1) if lossless_fn(K, labs[i], labs[j], k, S) is not None]
    res['all_hold'] = all(off.values())
    res['positions_rule'] = all(set(off[(i, j)]) == {k for k in range(1, P + 1)
                                                    if (k - (positions[j] - positions[i])) % res['p'] == 0}
                                for (i, j) in off)
    res['round_trips'] = sorted({min(k + l for k in off[(i, j)] for l in off[(j, i)]) for (i, j) in off if i < j})
    return res


witnesses = [
    (3, 3, "000001020111112101222220212", (0, 3, 6)),
    (2, 4, "0000010011111011", (0, 2, 4, 6)),
    (3, 3, "000001022111112100222220211", (0, 3, 6)),
    (4, 3, "0000000101302303111111121201301022222223231201213333333030231232", (0, 4, 8)),
    (5, 3, "00000000120243012004203431111111123130412311031404222222223424102342214201033333333403021340332031214444444401413240144314232",
     (0, 5, 10)),
]
for q, N, sq, posn in witnesses:
    r = check_world_seq(q, N, [int(ch) for ch in sq], posn)
    out(f"  q = {q}, N = {N}, positions {posn}, sequence {sq[:40]}{'...' if len(sq) > 40 else ''}: world map a bijection: {r['bij']}; "
        f"irreducible: {r.get('irreducible')}; p = {r['p']} (q^(N-1) = {q ** (N - 1)}); every part holds every other: {r.get('all_hold')}; "
        f"offsets = position differences mod p: {r.get('positions_rule')}; smallest round trips {r.get('round_trips')}")
s6 = ("000000000112035341130525111253325542111111111223140452241030222304430053222222222334251503352141333415541104"
      "333333333445302014403252444520052215444444444550413125514303555031103320555555555001524230025414000142214431")
s6 = [int(ch) for ch in s6]
Q6 = [(s6[c], s6[(c + 6) % 216], s6[(c + 12) % 216]) for c in range(216)]
out(f"  q = 6, N = 3, positions (0, 6, 12), sequence of length {len(s6)}: world map a bijection: {len(set(Q6)) == 216}; "
    f"p = {lag_generator(s6)} (q^(N-1) = 36)")
out(f"  time {time.time() - t0:.1f} s")


def search_attained(q, N, only_multiples_of_q=False):
    """All solutions in normal form: chi on Z_(q^N) with chi(c + p) = chi(c) + 1, p = q^(N-1), and positions
    0 < theta_2 < ... < theta_N < p such that c -> (chi(c + theta_i))_i is a bijection onto Z_q^N.
    Only chi(0) = 0 is enumerated: adding a constant to chi maps solutions to solutions, so the number of
    solutions is q times the number found."""
    p = q ** (N - 1)
    P = q * p
    cand = [t for t in range(1, p) if (not only_multiples_of_q or t % q == 0)]
    pos_sets = list(combinations(cand, N - 1))
    by_pos = {}
    first = None
    pw = [q ** i for i in range(N)]
    for rest in product(range(q), repeat=p - 1):
        alpha = (0,) + rest
        chi = [(alpha[c % p] + c // p) % q for c in range(P)]
        for th in pos_sets:
            seen = set()
            ok = True
            for c in range(P):
                code = chi[c]
                for i, t in enumerate(th):
                    code += pw[i + 1] * chi[(c + t) % P]
                if code in seen:
                    ok = False
                    break
                seen.add(code)
            if ok:
                by_pos[th] = by_pos.get(th, 0) + q
                if first is None:
                    first = (alpha, th)
    return sum(by_pos.values()), by_pos, first


for (q, N) in ((2, 3), (2, 4), (3, 3)):
    sols, by_pos, first = search_attained(q, N)
    cong = all(all(t % q == 0 for t in th) for th in by_pos)
    bp = "; ".join("(0, " + ", ".join(str(t) for t in th) + "): " + str(v) for th, v in sorted(by_pos.items())) or "none"
    out(f"  complete search, q = {q}, N = {N} (p = {q ** (N - 1)}): solutions {sols} ({sols // q} with chi(0) = 0); "
        f"by positions: {bp}; all positions congruent mod q: {cong}; q^(N-2) >= N: {q ** (N - 2) >= N}")
    out(f"    time {time.time() - t0:.1f} s")
sols, by_pos, first = search_attained(2, 5, only_multiples_of_q=True)
out(f"  complete search, q = 2, N = 5 (p = 16), positions restricted to even numbers (necessary by 7.4(b)): solutions {sols} "
    f"({sols // 2} with chi(0) = 0); "
    f"position sets with solutions: {len(by_pos)} of {len(list(combinations(range(2, 16, 2), 4)))}"
    + (f"; first: alpha = {''.join(map(str, first[0]))}, positions (0, {', '.join(map(str, first[1]))})" if first else ""))
if first:
    alpha, th = first
    sq = [(alpha[c % 16] + c // 16) % 2 for c in range(32)]
    r = check_world_seq(2, 5, sq, (0,) + th)
    out(f"    as a world: sequence {''.join(map(str, sq))}, bijection {r['bij']}, irreducible {r.get('irreducible')}, p = {r['p']}, "
        f"every part holds every other: {r.get('all_hold')}, smallest round trips {r.get('round_trips')}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part 11: U14
out("\nPart 11 (U14): strictly positive kernels; the conditional notion of the automata report")
rng = random.Random(75)
parts4 = [p for p in label_partitions(4) if nl(p) >= 2]
cnt = dict(kernels=0, triples=0, lossless=0, k0=0, v_k0=0)
for trial in range(200):
    K = []
    for x in range(4):
        w = [rng.choice((1, 1, 2, 3)) for _ in range(4)]
        K.append([Fr(v, sum(w)) for v in w])
    cnt['kernels'] += 1
    S = supp_pow(K, 3)
    for p1 in parts4:
        for p2 in parts4:
            for k in range(-3, 4):
                cnt['triples'] += 1
                ll = lossless_fn(K, p1, p2, k, S) is not None
                if k != 0 and ll:
                    cnt['lossless'] += 1
                if k == 0 and ll:
                    cnt['k0'] += 1
                    if not mk.finer_eq(p1, p2):
                        cnt['v_k0'] += 1
out(f"  200 random strictly positive kernels on 4 states, all ordered pairs of factors, offsets -3..3 ({cnt['triples']} triples): "
    f"lossless at an offset k != 0: {cnt['lossless']}; lossless at offset 0: {cnt['k0']}, of these not refinements: {cnt['v_k0']}")
stx = product_states((2, 2))
Kx = kernel_from_step(stx, lambda s: {(s[0] ^ s[1], b2): HALF for b2 in (0, 1)})
lxa, lxb = coord_lab(stx, (0,)), coord_lab(stx, (1,))
pix = stationary(Kx)
J = ref_joint(Kx, uniform(4), [lxa, lxb], 1)
out(f"  a' = a xor b, b' a fresh coin (no rest), uniform reference: Wbar_1 = I(Y1_(t+1); Y2_t | Y1_t) = {fz(CMI(J, (2,), (1,), (0,)))} "
    f"= H(Y2), so part 2 is a function of (Y1_(t+1), Y1_t): {is_fn(J, (0, 2), (1,))}; loss in the sense of Definition 1, "
    f"H(Y2_t | Y1_(t+1)) = {fz(Hm(J, (1, 2)) - Hm(J, (2,)))} bit, I(Y1_(t+1); Y2_t) = {fz(MI(J, (2,), (1,)))}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
