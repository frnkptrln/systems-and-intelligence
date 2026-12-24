# -*- coding: utf-8 -*-
"""Tools for the checks of the mutual-images proofs (../proofs.md).

Built on mk.py (an unchanged copy of
lab/experiments/self_image/verification/theory_code/mk.py).
Conventions as in mk.py:
- states 0..n-1, K[x][y] = P(X_{t+1}=y | X_t=x), exact fractions;
- distributions as dict {tuple: Fraction}; entropies in bit as float (math.fsum),
  compared with tolerance TOL; zero tests and function tests are exact;
- a factor is a label list lab (lab[x] = sigma(x), values 0..|Sigma|-1).
"""
from fractions import Fraction as Fr
from itertools import product, combinations, permutations
from math import gcd
import math

import mk
from mk import (H, h2, marg, Hm, MI, CMI, cond_indep, is_fn, solve, stationary,
                matmul, matpow, irreducible, is_stochastic, grid_kernels,
                label_partitions, nl, closed, kernel_from_step, coord_lab,
                entropy_rate, label_dist, Out, f, TOL, ZERO, ONE, HALF)


# ------------------------------------------------------------------ basics
def supp_pow(K, kmax):
    """S[k][x] = frozenset of states reachable from x in exactly k steps (k = 0..kmax)."""
    n = len(K)
    succ = [frozenset(y for y in range(n) if K[x][y]) for x in range(n)]
    S = [[frozenset([x]) for x in range(n)]]
    for _ in range(kmax):
        prev = S[-1]
        S.append([frozenset(z for y in prev[x] for z in succ[y]) for x in range(n)])
    return S


def period(K):
    """Period d of an irreducible kernel and the cyclic-class index D (D[y] = D[x]+1 mod d
    along every transition), by breadth-first levels."""
    n = len(K)
    lev = {0: 0}
    queue = [0]
    d = 0
    while queue:
        x = queue.pop(0)
        for y in range(n):
            if K[x][y]:
                if y not in lev:
                    lev[y] = lev[x] + 1
                    queue.append(y)
                else:
                    d = gcd(d, lev[x] + 1 - lev[y])
    d = abs(d)
    if d == 0:
        raise ValueError("no cycle")
    D = [lev[x] % d for x in range(n)]
    for x in range(n):
        for y in range(n):
            if K[x][y]:
                assert (D[x] + 1 - D[y]) % d == 0
    return d, D


def reverse_kernel(K, pi):
    n = len(K)
    return [[pi[y] * K[y][x] / pi[x] for y in range(n)] for x in range(n)]


def lossless_fn(K, lab_holder, lab_target, k, S=None):
    """Exact test: is Y^target_t a.s. a function of Y^holder_{t+k} under pi (pi > 0)?
    k may be negative.  Returns the function as a dict {holder label: target label} or None.
    Support criterion: all pairs (x, z) with z reachable from x in k steps (k >= 0) or
    x reachable from z in |k| steps (k < 0); target label read at x, holder label at z."""
    n = len(K)
    if S is None:
        S = supp_pow(K, abs(k))
    fmap = {}
    kk = abs(k)
    for x in range(n):
        for z in S[kk][x]:
            # x at the earlier time, z at the later time
            if k >= 0:
                tgt, hol = lab_target[x], lab_holder[z]
            else:
                tgt, hol = lab_target[z], lab_holder[x]
            if fmap.setdefault(hol, tgt) != tgt:
                return None
    return fmap


def joint_two(K, pi, lab1, lab2, k, P=None):
    """Joint law of (Y1_t, Y2_t, Y1_{t+k}, Y2_{t+k}) under pi, k >= 0."""
    n = len(K)
    if P is None:
        P = matpow(K, k)
    J = {}
    for x in range(n):
        for z in range(n):
            p = pi[x] * P[x][z]
            if p:
                key = (lab1[x], lab2[x], lab1[z], lab2[z])
                J[key] = J.get(key, 0) + p
    return J


def joint_lagX(K, pi, labs, k, P=None):
    """Joint law of (labs_0(X_t), ..., labs_{m-1}(X_t), labs_0(X_{t+k}), ..., labs_{m-1}(X_{t+k}))."""
    n = len(K)
    if P is None:
        P = matpow(K, k)
    J = {}
    for x in range(n):
        for z in range(n):
            p = pi[x] * P[x][z]
            if p:
                key = tuple(l[x] for l in labs) + tuple(l[z] for l in labs)
                J[key] = J.get(key, 0) + p
    return J


def ref_joint(K, rho, labs, k, P=None):
    """Like joint_lagX but with an arbitrary reference rho (list over states) for X_t."""
    n = len(K)
    if P is None:
        P = matpow(K, k)
    J = {}
    for x in range(n):
        if not rho[x]:
            continue
        for z in range(n):
            p = rho[x] * P[x][z]
            if p:
                key = tuple(l[x] for l in labs) + tuple(l[z] for l in labs)
                J[key] = J.get(key, 0) + p
    return J


def path_joint(K, rho, labs, T):
    """Joint law of (labs(X_0), labs(X_1), ..., labs(X_T)) with X_0 ~ rho; key is a tuple of
    T+1 tuples flattened.  Exponential in T; for small chains only."""
    n = len(K)
    cur = {}
    for x in range(n):
        if rho[x]:
            cur[(x, tuple(l[x] for l in labs))] = Fr(rho[x])
    for _ in range(T):
        nxt = {}
        for (x, key), p in cur.items():
            for y in range(n):
                q = K[x][y]
                if q:
                    k2 = (y, key + tuple(l[y] for l in labs))
                    nxt[k2] = nxt.get(k2, 0) + p * q
        cur = nxt
    J = {}
    for (x, key), p in cur.items():
        J[key] = J.get(key, 0) + p
    return J


def future_law(K, lab, x, L):
    """Law of (Y_1..Y_L) under P_x, exact, as a sorted tuple of (word, prob)."""
    n = len(K)
    cur = {(): {x: ONE}}
    for _ in range(L):
        nxt = {}
        for w, vec in cur.items():
            for u, p in vec.items():
                for y in range(n):
                    if K[u][y]:
                        d = nxt.setdefault(w + (lab[y],), {})
                        d[y] = d.get(y, 0) + p * K[u][y]
        cur = nxt
    return tuple(sorted((w, sum(v.values())) for w, v in cur.items()))


def state_law(P, lab, x):
    """Law of Y_k under P_x given the k-step matrix P, as a sorted tuple."""
    d = {}
    for y, p in enumerate(P[x]):
        if p:
            d[lab[y]] = d.get(lab[y], 0) + p
    return tuple(sorted(d.items()))


def bisimulation(K, lab):
    """Coarsest lumpable refinement of the label partition; returns a label list."""
    n = len(K)
    cur = list(lab)
    while True:
        k = max(cur) + 1
        sig = {}
        new = []
        for x in range(n):
            m = [ZERO] * k
            for y in range(n):
                if K[x][y]:
                    m[cur[y]] += K[x][y]
            key = (cur[x], tuple(m))
            new.append(sig.setdefault(key, len(sig)))
        if max(new) + 1 == k:
            return new
        cur = new


# ------------------------------------------------------------------ product form
def product_states(sizes):
    return list(product(*[range(s) for s in sizes]))


def product_kernel(sizes, step):
    """step(state) -> dict {next state: prob}; returns (states, K)."""
    states = product_states(sizes)
    return states, kernel_from_step(states, step)


def indep_kernel(sizes, coord_laws):
    """Conditionally independent coordinates: coord_laws[i](state) -> dict {value: prob}."""
    def step(s):
        out = {(): ONE}
        for law in coord_laws:
            d = law(s)
            out = {key + (v,): p * Fr(q) for key, p in out.items() for v, q in d.items() if q}
        return out
    return product_kernel(sizes, step)


# ------------------------------------------------------------------ windows
def hitting(K, target, pi=None):
    """h[x] = dict {a: P_x(first state in `target` at a time >= 1 is a)} for every state x
    (for x in target this is the law of the next visit)."""
    n = len(K)
    T = sorted(target)
    B = [x for x in range(n) if x not in target]
    nb = len(B)
    hit = {}
    if nb:
        M = [[(1 if i == j else 0) - K[B[i]][B[j]] for j in range(nb)] for i in range(nb)]
        cols = [solve(M, [K[x][a] for x in B]) for a in T]
        for i, x in enumerate(B):
            hit[x] = {a: cols[j][i] for j, a in enumerate(T) if cols[j][i]}
    res = {}
    for x in range(n):
        d = {}
        for a in T:
            v = K[x][a]
            if v:
                d[a] = d.get(a, 0) + v
        for y in B:
            if K[x][y]:
                for a, v in hit[y].items():
                    d[a] = d.get(a, 0) + K[x][y] * v
        res[x] = d
    for x in B:
        assert sum(hit[x].values()) == 1
    return res, hit


def first_hit_from_outside(K, target):
    """For x not in target: law of the first state in target (time >= 0 trivial for x in target)."""
    res, hit = hitting(K, target)
    return hit


def last_visit_joint_augmented(K, A2, pi):
    """Independent of time reversal: stationary law of the augmented chain (X_t, L_t), where
    L_t is the last state of A2 visited at a time <= t.  Returns dict {(x, b): prob}.
    Solved exactly as the stationary distribution of the augmented chain on its recurrent class."""
    n = len(K)
    A2 = sorted(A2)
    states = [(x, b) for x in range(n) for b in A2 if (x not in A2 or x == b)]
    idx = {s: i for i, s in enumerate(states)}
    N = len(states)
    Kaug = [[ZERO] * N for _ in range(N)]
    for (x, b), i in idx.items():
        for y in range(n):
            if K[x][y]:
                b2 = y if y in A2 else b
                Kaug[i][idx[(y, b2)]] += K[x][y]
    # recurrent class: states reachable from a state (b, b), b in A2 (visited by every path)
    start = idx[(A2[0], A2[0])]
    seen = {start}
    st = [start]
    while st:
        u = st.pop()
        for v in range(N):
            if Kaug[u][v] and v not in seen:
                seen.add(v)
                st.append(v)
    rec = sorted(seen)
    sub = [[Kaug[i][j] for j in rec] for i in rec]
    assert all(sum(r) == 1 for r in sub)
    pis = stationary(sub)
    return {states[rec[i]]: pis[i] for i in range(len(rec)) if pis[i]}


def windows_pairs(n, cover_only=False):
    """All ordered pairs (A1, A2) of disjoint nonempty subsets of range(n)."""
    out = []
    for assign in product((0, 1, 2), repeat=n):
        A1 = tuple(x for x in range(n) if assign[x] == 1)
        A2 = tuple(x for x in range(n) if assign[x] == 2)
        if A1 and A2 and (not cover_only or len(A1) + len(A2) == n):
            out.append((A1, A2))
    return out


def fz(x, d=6):
    """Like mk.f, but values below 1e-12 in absolute value are printed as 0."""
    if x is not None and abs(x) < 1e-12:
        x = 0.0
    return f(x, d)
