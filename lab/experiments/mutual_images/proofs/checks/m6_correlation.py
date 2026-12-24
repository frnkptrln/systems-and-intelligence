# -*- coding: utf-8 -*-
"""Checks for section 8 of ../proofs.md: where correlation between two parts comes from.

Part A: 8.1(c) on all kernels with entries in {0, 1/2, 1} on {0,1}^2: correlated => a part is open or common noise.
Part B: 8.1(a) (hulls): all pairs of sealed, free factors with product transition are independent, on all kernels
        with entries in {0, 1/2, 1} on 4 states; and 8.1(b), the network version, on random networks on {0,1}^4.
Part C: 8.2 screening off by a pure source.
Part D: examples.
Run: python3 m6_correlation.py   (writes out_m6_correlation.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from wb import *

out = Out("out_m6_correlation.txt")
t0 = time.time()


def joint_factor(lab1, lab2):
    return coord_lab(list(zip(lab1, lab2)), (0, 1))


def product_transition(K, lab1, lab2):
    """Exact: K(w, {U1 = u1', U2 = u2'}) = K(w, {U1 = u1'}) K(w, {U2 = u2'}) for all w."""
    n = len(K)
    k1, k2 = nl(lab1), nl(lab2)
    for x in range(n):
        m1 = [ZERO] * k1
        m2 = [ZERO] * k2
        mj = {}
        for y in range(n):
            p = K[x][y]
            if p:
                m1[lab1[y]] += p
                m2[lab2[y]] += p
                mj[(lab1[y], lab2[y])] = mj.get((lab1[y], lab2[y]), 0) + p
        for u in range(k1):
            for v in range(k2):
                if mj.get((u, v), 0) != m1[u] * m2[v]:
                    return False
    return True


def indep_exact(J, a, b):
    return cond_indep(J, a, b)


def depends_on(K, states, tgt, src):
    """Exact: does the law of the next value of coordinate tgt depend on coordinate src (others fixed)?"""
    n = len(K)
    law = {}
    for x, s in enumerate(states):
        d = {}
        for y in range(n):
            if K[x][y]:
                d[states[y][tgt]] = d.get(states[y][tgt], 0) + K[x][y]
        key = tuple(v for i, v in enumerate(s) if i != src)
        if law.setdefault(key, d) != d:
            return True
    return False


out("Checks for section 8 (correlation)")
out("=" * 78)

# ------------------------------------------------------------------ Part A
states2 = product_states((2, 2))
l1 = coord_lab(states2, (0,))
l2 = coord_lab(states2, (1,))
c = dict(kernels=0, correlated=0, open1=0, open2=0, bothsealed_noise=0, viol=0, none=0, lag_corr=0, viol_lag=0)
for K in grid_kernels(4, 2):
    c['kernels'] += 1
    pi = stationary(K)
    J = {}
    for x in range(4):
        J[(l1[x], l2[x])] = pi[x]
    corr = not indep_exact(J, (0,), (1,))
    s1, s2 = closed(K, l1), closed(K, l2)
    noise = not product_transition(K, l1, l2)
    # correlation at any lag up to 3
    lagc = corr
    for k in range(1, 4):
        Jk = joint_two(K, pi, l1, l2, k)
        if not indep_exact(Jk, (0,), (3,)) or not indep_exact(Jk, (1,), (2,)):
            lagc = True
    if lagc:
        c['lag_corr'] += 1
        if s1 and s2 and not noise:
            c['viol_lag'] += 1
    if corr:
        c['correlated'] += 1
        if not s1:
            c['open1'] += 1
        if not s2:
            c['open2'] += 1
        if s1 and s2:
            if noise:
                c['bothsealed_noise'] += 1
            else:
                c['viol'] += 1
out(f"\nPart A, 8.1(c): {c['kernels']} kernels on {{0,1}}^2; correlated at equal times under pi: {c['correlated']}; "
    f"part 1 open: {c['open1']}, part 2 open: {c['open2']}, both sealed with common noise: {c['bothsealed_noise']}, "
    f"both sealed, product transition, yet correlated: {c['viol']}")
out(f"  correlated at some lag 0..3: {c['lag_corr']}; of these both sealed with product transition: {c['viol_lag']}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part B: hull version on 4 states
parts = [p for p in label_partitions(4) if nl(p) >= 2]
c = dict(kernels=0, hull_pairs=0, viol=0, viol_lag=0)
for K in grid_kernels(4, 2):
    c['kernels'] += 1
    pi = stationary(K)
    seal = [closed(K, p) for p in parts]
    for i, u1 in enumerate(parts):
        if not seal[i]:
            continue
        for j, u2 in enumerate(parts):
            if j <= i or not seal[j]:
                continue
            free = len(set(zip(u1, u2))) == nl(u1) * nl(u2)
            if not free or not product_transition(K, u1, u2):
                continue
            c['hull_pairs'] += 1
            for k in range(0, 4):
                Jk = joint_two(K, pi, u1, u2, k)
                if not indep_exact(Jk, (0,), (3,)) or not indep_exact(Jk, (1,), (2,)) or not indep_exact(Jk, (0,), (1,)):
                    c['viol'] += 1
out(f"\nPart B, 8.1(a): hull version on all {c['kernels']} kernels with 4 states: pairs of sealed, free factors with product "
    f"transition: {c['hull_pairs']}; not independent at some lag 0..3: {c['viol']}")

rng = random.Random(21)
states4 = product_states((2, 2, 2, 2))
labs4 = [coord_lab(states4, (i,)) for i in range(4)]
cg = dict(worlds=0, disjoint=0, viol=0, overlap=0, overlap_corr=0, path=0, common_only=0, common_only_corr=0)
while cg['worlds'] < 600:
    parents = []
    for i in range(4):
        others = [j for j in range(4) if j != i]
        pa = set(rng.sample(others, rng.choice((0, 0, 1, 1, 2))))
        if rng.random() < 0.8:
            pa.add(i)
        parents.append(tuple(sorted(pa)))
    tables = []
    for i in range(4):
        vals = {}
        tab = {}
        for s in states4:
            key = tuple(s[j] for j in parents[i])
            if key not in vals:
                vals[key] = rng.choice((Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1, 8), Fr(7, 8)))
            tab[s] = vals[key]
        tables.append(tab)
    def step(s):
        o = {(): ONE}
        for i in range(4):
            p1 = tables[i][s]
            o = {key + (v,): p * q for key, p in o.items() for v, q in ((0, 1 - p1), (1, p1))}
        return o
    K = kernel_from_step(states4, step)
    if not irreducible(K):
        continue
    cg['worlds'] += 1
    def ancestors(v):
        an = {v}
        stack = [v]
        while stack:
            u = stack.pop()
            for w in parents[u]:
                if w not in an:
                    an.add(w)
                    stack.append(w)
        return an
    an1, an2 = ancestors(0), ancestors(1)
    pi = stationary(K)
    corr = False
    for k in range(0, 4):
        Jk = joint_two(K, pi, labs4[0], labs4[1], k)
        if not indep_exact(Jk, (0,), (3,)) or not indep_exact(Jk, (1,), (2,)) or not indep_exact(Jk, (0,), (1,)):
            corr = True
    if an1 & an2:
        cg['overlap'] += 1
        cg['overlap_corr'] += corr
        if 1 in an1 or 0 in an2:
            cg['path'] += 1
        else:
            cg['common_only'] += 1
            cg['common_only_corr'] += corr
    else:
        cg['disjoint'] += 1
        if corr:
            cg['viol'] += 1
out(f"  8.1(b), network version: {cg['worlds']} random networks on {{0,1}}^4 (conditionally independent coordinates, strictly positive "
    f"transition probabilities): ancestor sets of parts 1 and 2 disjoint: {cg['disjoint']}, of these correlated at some lag 0..3: {cg['viol']}")
out(f"    ancestor sets overlapping: {cg['overlap']} (correlated: {cg['overlap_corr']}); a directed path between the parts: {cg['path']}; "
    f"only a common ancestor: {cg['common_only']} (correlated: {cg['common_only_corr']})")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Part C: screening off by a pure source
def history_joint(K, pi, states, T, coords_now=(0, 1), coord_hist=2):
    """Joint law of (R_{t-T}, ..., R_{t-1}, Y1_t, Y2_t) under pi: key = (r_{t-T}, ..., r_{t-1}, y1, y2)."""
    n = len(K)
    cur = {}
    for x in range(n):
        if pi[x]:
            cur[(x, (states[x][coord_hist],))] = pi[x]
    for step_i in range(T):
        nxt = {}
        for (x, hist), p in cur.items():
            for y in range(n):
                if K[x][y]:
                    h2 = hist + (states[y][coord_hist],) if step_i < T - 1 else hist
                    key = (y, h2)
                    nxt[key] = nxt.get(key, 0) + p * K[x][y]
        cur = nxt
    J = {}
    for (x, hist), p in cur.items():
        key = hist + tuple(states[x][cc] for cc in coords_now)
        J[key] = J.get(key, 0) + p
    return J


def cond_mi_history(K, pi, states, T):
    if T == 0:
        J = {}
        for x in range(len(K)):
            key = (states[x][0], states[x][1])
            J[key] = J.get(key, 0) + pi[x]
        return MI(J, (0,), (1,)), cond_indep(J, (0,), (1,))
    J = history_joint(K, pi, states, T)
    hist = tuple(range(T))
    return CMI(J, (T,), (T + 1,), hist), cond_indep(J, (T,), (T + 1,), hist)


def source_world(p_r, law1, law2, sizes=(2, 2, 2)):
    """Pure source: r' ~ p_r(r); a' ~ law1(a, r); b' ~ law2(b, r); all conditionally independent."""
    states = product_states(sizes)
    def step(s):
        a, b, r = s
        o = {}
        for av, pa in law1(a, r).items():
            for bv, pb in law2(b, r).items():
                for rv, prr in p_r(r).items():
                    if pa * pb * prr:
                        o[(av, bv, rv)] = o.get((av, bv, rv), 0) + Fr(pa) * Fr(pb) * Fr(prr)
        return o
    return states, kernel_from_step(states, step)


out("\nPart C: screening off by a pure source (8.2(b)); collider (8.2(c))")
bern = lambda p: {0: 1 - p, 1: p}
flip = lambda x, p: {x: 1 - p, 1 - x: p}
def lazy_copy(x, r, p):
    """With probability p the part copies the source, otherwise it keeps its state."""
    d = {x: 1 - p}
    d[r] = d.get(r, 0) + p
    return d


examples = [
    ("two noisy thermometers of one source: r' = r + Bern(1/4), a' = r + Bern(1/4), b' = r + Bern(1/4)",
     lambda r: flip(r, Fr(1, 4)), lambda a, r: flip(r, Fr(1, 4)), lambda b, r: flip(r, Fr(1, 4))),
    ("lazy copiers (parts with memory): r' = r + Bern(1/4), a' = r with 1/2 else a, b' = r with 1/4 else b",
     lambda r: flip(r, Fr(1, 4)), lambda a, r: lazy_copy(a, r, HALF), lambda b, r: lazy_copy(b, r, Fr(1, 4))),
    ("a lazy copier and an integrator: r' = r + Bern(1/4), a' = r with 1/2 else a, b' = (b xor r) + Bern(1/10)",
     lambda r: flip(r, Fr(1, 4)), lambda a, r: lazy_copy(a, r, HALF), lambda b, r: flip(b ^ r, Fr(1, 10))),
    ("integrators, uncorrelated from the start: r' = coin, a' = (a or r) + Bern(1/8), b' = (b xor r) + Bern(1/8)",
     lambda r: bern(HALF), lambda a, r: flip(a | r, Fr(1, 8)), lambda b, r: flip(b ^ r, Fr(1, 8))),
]
for name, p_r, law1, law2 in examples:
    states, K = source_world(p_r, law1, law2)
    pi = stationary(K)
    vals = []
    exact = []
    for T in range(0, 11):
        v, ex = cond_mi_history(K, pi, states, T)
        vals.append(v)
        exact.append(ex)
    l1 = coord_lab(states, (0,)); l2 = coord_lab(states, (1,)); lR = coord_lab(states, (2,))
    # exact conditional independence of the trajectories given the source path and the initial states
    Jp = path_joint(K, pi, [l1, l2, lR], 3)      # (y1_0, y2_0, r_0, y1_1, y2_1, r_1, ...)
    ok = cond_indep(Jp, (3, 6, 9), (4, 7, 10), (0, 1, 2, 5, 8, 11))
    # no image in either direction: never separated (rest fixed)
    out(f"  {name}")
    out(f"    irreducible {irreducible(K)}; I(Y1_t;Y2_t | R_(t-T..t-1)) for T = 0..10: {[fz(v) for v in vals]}; "
        f"exactly zero: {exact}")
    out(f"    trajectories Y1_(1:3), Y2_(1:3) independent given R_(0:3), Y1_0, Y2_0 (exact): {ok}; "
        f"next state of part 1 depends on part 2: {depends_on(K, states, 0, 1)}, of part 2 on part 1: {depends_on(K, states, 1, 0)}, "
        f"of the source on a part: {depends_on(K, states, 2, 0) or depends_on(K, states, 2, 1)}")

# a rest that hears both parts is not screened off: conditioning on it creates dependence
states3 = product_states((2, 2, 2))
def step_coll(s):
    a, b, r = s
    o = {}
    for av in (0, 1):
        for bv in (0, 1):
            for n_ in ((0, Fr(9, 10)), (1, Fr(1, 10))):
                key = (av, bv, (a ^ b) ^ n_[0])
                o[key] = o.get(key, 0) + Fr(1, 4) * n_[1]
    return o
Kc = kernel_from_step(states3, step_coll)
pic = stationary(Kc)
Jc = {}
for x in range(8):
    Jc[states3[x]] = pic[x]
J1 = joint_lagX(Kc, pic, [coord_lab(states3, (0,)), coord_lab(states3, (1,)), coord_lab(states3, (2,))], 1)
out(f"  collider: a' = coin, b' = coin, r' = (a xor b) + Bern(1/10): I(Y1_t;Y2_t) = {fz(MI(J1, (0,), (1,)))}, "
    f"I(Y1_t;Y2_t | R_(t+1)) = {fz(CMI(J1, (0,), (1,), (5,)))}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part D: examples
out("\nPart D: examples for 8.2(a) and 8.2(d)")


def pair_report(name, K, states, c1=(0,), c2=(1,), cR=(2,)):
    pi = stationary(K)
    l1 = coord_lab(states, c1); l2 = coord_lab(states, c2)
    lR = coord_lab(states, cR) if cR else [0] * len(states)
    J1 = joint_lagX(K, pi, [l1, l2, lR], 1)
    I0 = MI(J1, (0,), (1,))
    W12 = CMI(J1, (3,), (1,), (0, 2))       # direct flow 2 -> 1
    W21 = CMI(J1, (4,), (0,), (1, 2))       # direct flow 1 -> 2
    out(f"  {name}: irreducible {irreducible(K)}, I(Y1_t;Y2_t) = {fz(I0)} bit, H(Y1) = {fz(Hm(J1, (0,)))}, "
        f"parts sealed: {closed(K, l1)}, {closed(K, l2)}; product transition of the pair: {product_transition(K, l1, l2)}; "
        f"direct flows 2->1: {fz(W12)}, 1->2: {fz(W21)}; I(Y1_t;Y2_t | R_t) = {fz(CMI(J1, (0,), (1,), (2,)))}")


# common source: both parts copy an autonomous slow bit (with a little own noise, to stay in product form)
st, Kcs = source_world(lambda r: flip(r, Fr(1, 10)), lambda a, r: flip(r, Fr(1, 100)), lambda b, r: flip(r, Fr(1, 100)))
pair_report("common source: r' = r + Bern(1/10), a' = r + Bern(1/100), b' = r + Bern(1/100)", Kcs, st)

# common noise: both parts are set to the same fresh coin with probability 9/10, else to independent coins (no rest)
def step_cn(s):
    o = {}
    for v in (0, 1):
        o[(v, v, 0)] = o.get((v, v, 0), 0) + Fr(9, 20)
    for av in (0, 1):
        for bv in (0, 1):
            o[(av, bv, 0)] = o.get((av, bv, 0), 0) + Fr(1, 40)
    return o
stn = product_states((2, 2, 1))
Kcn = kernel_from_step(stn, step_cn)
pair_report("common noise: with 9/10 both parts get the same fresh coin, else independent coins", Kcn, stn)

# one hears the other: thermometer
Kth = kernel_from_step(stn, lambda s: {(s[1], s[1], 0): Fr(9, 10), (s[1], 1 - s[1], 0): Fr(1, 10)})
pair_report("one hears the other: thermometer y' = e, e' = e + Bern(1/10)", Kth, stn)

# Leibniz clocks: two sealed deterministic factors of the 12-cycle, c mod 4 and c mod 6 (not free)
K12 = [[ONE if y == (x + 1) % 12 else ZERO for y in range(12)] for x in range(12)]
pi12 = stationary(K12)
u4 = [x % 4 for x in range(12)]
u6 = [x % 6 for x in range(12)]
J = {}
for x in range(12):
    J[(u4[x], u6[x], x % 2)] = pi12[x]
out(f"  two clocks on the 12-cycle, c mod 4 and c mod 6: both sealed: {closed(K12, u4)}, {closed(K12, u6)}; "
    f"free: {len(set(zip(u4, u6))) == 24}; I = {fz(MI(J, (0,), (1,)))} bit; given the common part c mod 2: "
    f"I = {fz(CMI(J, (0,), (1,), (2,)))} bit")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
