# -*- coding: utf-8 -*-
"""Checks for Theorem 2.5 (round trip in a closed two-part world) and section 7 (N parts) of ../proofs.md.

Part A: all cyclic worlds on Sigma_1 x Sigma_2 with q = 2, 3 (brute force over all cyclic orders);
        the case p = q for q = 2..6 by exhaustive search over transversals; the construction for even q.
Part B: de Bruijn worlds: every part holds every other part.
Part C: all cyclic worlds on {0,1}^3; a closed pair beside a random rest.
Run: python3 m5_n_parts.py   (writes out_m5_n_parts.txt)
"""
import sys, time, math
from itertools import permutations, product
from collections import Counter
from fractions import Fraction as Fr
from wb import *

out = Out("out_m5_n_parts.txt")
t0 = time.time()


def holds_offsets(seq, i, j):
    """seq[t] = state (tuple) at time t along a cycle of length n.  Offsets k in 0..n-1 such that
    coordinate j at time t is a function of coordinate i at time t+k, with the function."""
    n = len(seq)
    res = {}
    for k in range(n):
        m = {}
        ok = True
        for t in range(n):
            hv = seq[(t + k) % n][i]
            tv = seq[t][j]
            if m.setdefault(hv, tv) != tv:
                ok = False
                break
        if ok:
            res[k] = m
    return res


def brute(sizes):
    states = list(product(*[range(s) for s in sizes]))
    n = len(states)
    N = len(sizes)
    c = Counter()
    ex = {}
    for perm in permutations(range(1, n)):
        seq = [states[0]] + [states[i] for i in perm]
        c['cycles'] += 1
        hold = {(i, j): holds_offsets(seq, i, j) for i in range(N) for j in range(N) if i != j}
        mutual_pairs = [(i, j) for i in range(N) for j in range(i + 1, N) if hold[(i, j)] and hold[(j, i)]]
        if not mutual_pairs:
            continue
        allmut = len(mutual_pairs) == N * (N - 1) // 2
        c['all pairs mutual' if allmut else 'some pair mutual, not all'] += 1
        for (i, j) in mutual_pairs:
            lags = sorted(holds_offsets(seq, i, i))            # lag set of part i, contains 0
            p = min([d for d in lags if d > 0] + [n])
            if any(d % p for d in lags) or n % p:
                c['VIOL lag set not pZ'] += 1
            ks, ls = sorted(hold[(i, j)]), sorted(hold[(j, i)])
            if any((k + l) % p for k in ks for l in ls):
                c['VIOL round trip not multiple of p'] += 1
            if len({k % p for k in ks}) != 1 or len({l % p for l in ls}) != 1:
                c['VIOL offsets not one coset'] += 1
            mmin = min((k if k else n) + (l if l else n) for k in ks for l in ls)     # smallest round trip with k, l >= 1
            if allmut:
                c[('all mutual: p', p)] += 1 if (i, j) == mutual_pairs[0] else 0
                c[('all mutual: smallest round trip k+l with k,l>=1', mmin)] += 1 if (i, j) == mutual_pairs[0] else 0
                q = sizes[0]
                if p < q ** (N - 1):
                    c['VIOL p < q^(N-1)'] += 1
                if N == 2 and mmin == q:
                    if q % 2 or any(k % q != q // 2 for k in ks) or any(l % q != q // 2 for l in ls):
                        c['VIOL equality case'] += 1
                if mmin not in ex:
                    ex[mmin] = (seq, {key: sorted(v) for key, v in hold.items()})
            else:
                c[('pair beside a rest: smallest round trip', mmin)] += 1
        if allmut and N >= 3:
            # phases: k_ij + k_jl = k_il and k_ij + k_ji = 0 modulo p
            lags = sorted(holds_offsets(seq, 0, 0))
            p = min([d for d in lags if d > 0] + [n])
            kk = {key: min(v) % p for key, v in hold.items()}
            for i in range(N):
                for j in range(N):
                    if i == j:
                        continue
                    if (kk[(i, j)] + kk[(j, i)]) % p:
                        c['VIOL phases'] += 1
                    for l in range(N):
                        if l in (i, j):
                            continue
                        if (kk[(i, j)] + kk[(j, l)] - kk[(i, l)]) % p:
                            c['VIOL phases'] += 1
    return c, ex


out("Checks for Theorem 2.5 and section 7")
out("=" * 78)
out("\nPart A: closed two-part worlds Sigma_1 x Sigma_2 (no rest), all cyclic orders")
for sizes in ((2, 2), (3, 3), (2, 3), (2, 4)):
    c, ex = brute(sizes)
    out(f"  sizes {sizes}: " + "; ".join(f"{k}: {v}" for k, v in sorted(c.items(), key=lambda kv: str(kv[0]))))
    for mmin, (seq, hold) in sorted(ex.items()):
        out(f"    example with smallest round trip {mmin}: cycle {seq}, offsets at which i holds j: {hold}")
out(f"  time {time.time() - t0:.1f} s")

out("\n  The case p = q: classes of part 1 are U + iq with U = {j + q*alpha_j}; search over all alpha in Z_q^q and all k")
for q in (2, 3, 4, 5, 6):
    n = q * q
    sols = 0
    kres = Counter()
    first = None
    for alpha in product(range(q), repeat=q):
        U = [j + q * alpha[j] for j in range(q)]
        u1 = [None] * n
        for i in range(q):
            for x in U:
                u1[(x + i * q) % n] = i
        for k in range(n):
            if len({(u1[cpos], u1[(cpos + k) % n]) for cpos in range(n)}) == n:
                sols += 1
                kres[k % q] += 1
                if first is None:
                    first = (alpha, k)
    out(f"    q = {q}: solutions (alpha, k): {sols}; residues of k mod q: {dict(kres)}; first: {first}")
out(f"  time {time.time() - t0:.1f} s")

out("\n  Construction for even q: alpha_j = 0 for j < q/2, alpha_(j+q/2) = j; u_2(c) = u_1(c + q/2)")
for q in (2, 4, 6, 8):
    n = q * q
    alpha = [0] * (q // 2) + list(range(q // 2))
    U = [j + q * alpha[j] for j in range(q)]
    u1 = [None] * n
    for i in range(q):
        for x in U:
            u1[(x + i * q) % n] = i
    u2 = [u1[(cpos + q // 2) % n] for cpos in range(n)]
    pairs = [(u1[cpos], u2[cpos]) for cpos in range(n)]
    bij = len(set(pairs)) == n
    # world on Sigma_1 x Sigma_2
    states = product_states((q, q))
    idx = {s: i for i, s in enumerate(states)}
    K = [[ZERO] * n for _ in range(n)]
    for cpos in range(n):
        K[idx[pairs[cpos]]][idx[pairs[(cpos + 1) % n]]] = ONE
    l1 = coord_lab(states, (0,)); l2 = coord_lab(states, (1,))
    S = supp_pow(K, q)
    k12 = [k for k in range(1, q + 1) if lossless_fn(K, l1, l2, k, S) is not None]
    k21 = [k for k in range(1, q + 1) if lossless_fn(K, l2, l1, k, S) is not None]
    lag = [k for k in range(1, q + 1) if lossless_fn(K, l1, l1, k, S) is not None]
    out(f"    q = {q}: pair map bijective {bij}, irreducible {irreducible(K)}; offsets <= q at which 1 holds 2: {k12}, "
        f"2 holds 1: {k21}; lags <= q at which part 1 determines itself: {lag}")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Part B: de Bruijn
def de_bruijn(q, N):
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


out("\nPart B: de Bruijn worlds Sigma^N (7.2)")
for q, N in ((2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (4, 2)):
    s = de_bruijn(q, N)
    L = len(s)
    words = [tuple(s[(t + i) % L] for i in range(N)) for t in range(L)]
    assert L == q ** N and len(set(words)) == L
    states = product_states((q,) * N)
    idx = {w: i for i, w in enumerate(states)}
    K = [[ZERO] * L for _ in range(L)]
    for t in range(L):
        K[idx[words[t]]][idx[words[(t + 1) % L]]] = ONE
    pi = stationary(K)
    labs = [coord_lab(states, (i,)) for i in range(N)]
    ok = True
    viol = 0
    kmin = {}
    for i in range(N):
        hi = holds_offsets(words, i, i)
        for j in range(N):
            if i == j:
                continue
            h = holds_offsets(words, i, j)
            if (j - i) % L not in h:
                viol += 1
            kmin[(i + 1, j + 1)] = min(k for k in h if k >= 1)
            # the same on the kernel (support criterion), for the offset (j - i) mod L when it is small
            kk = (j - i) % L
            if kk <= 8 and lossless_fn(K, labs[i], labs[j], kk) is None:
                viol += 1
    # self-shares and independence
    es = [mk.step_measures(K, labs[i], pi)['e'] for i in range(N)]
    uniform = all(p == Fr(1, L) for p in pi)
    p_self = min([k for k in holds_offsets(words, 0, 0) if k >= 1] + [L])
    out(f"  q = {q}, N = {N}: sequence {''.join(map(str, s))}, {L} states, irreducible {irreducible(K)}, pi uniform {uniform}; "
        f"part i holds part j at offset (j - i) mod q^N: violations {viol}; smallest offsets k_ij >= 1: {kmin}; "
        f"smallest lag at which part 1 determines itself: {p_self}; self-shares {[f(e) for e in es]}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part C
out("\nPart C: all cyclic worlds on {0,1}^3")
c, ex = brute((2, 2, 2))
out("  " + "; ".join(f"{k}: {v}" for k, v in sorted(c.items(), key=lambda kv: str(kv[0]))))
for mmin, (seq, hold) in sorted(ex.items()):
    out(f"    example (all pairs mutual) with smallest round trip {mmin} for parts 1, 2: cycle {seq}, offsets: {hold}")

# a closed pair beside a random rest: (a, b, r) -> (b, not a, coin)
states3 = product_states((2, 2, 2))
K = kernel_from_step(states3, lambda s: {(s[1], 1 - s[0], 0): HALF, (s[1], 1 - s[0], 1): HALF})
pi = stationary(K)
d, D = period(K)
l1 = coord_lab(states3, (0,)); l2 = coord_lab(states3, (1,)); l12 = coord_lab(states3, (0, 1))
out(f"  twisted swap beside a coin, (a,b,r) -> (b, not a, coin): irreducible {irreducible(K)}, period {d}, "
    f"h(K) = {f(entropy_rate(K, pi))} bit; 1 holds 2 at offset 1: {lossless_fn(K, l1, l2, 1) is not None}, "
    f"2 holds 1 at offset 1: {lossless_fn(K, l2, l1, 1) is not None}; union sealed: {closed(K, l12)}; "
    f"parts sealed: {closed(K, l1)}, {closed(K, l2)}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
