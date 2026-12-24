# -*- coding: utf-8 -*-
"""Checks for section 4 of ../proofs.md: bounds on the image of one part in another.

World families (all in product form, part 1 x part 2 x rest):
  W1: all irreducible kernels with entries in {0, 1/2, 1} on {0,1}^2 (no rest), both role assignments;
  W2: random kernels on {0,1}^3 (rest = third bit): conditionally independent coordinates, and general sparse kernels;
  W3: random kernels on {0,1}^4 with conditionally independent coordinates and sparse dependency graphs
      (rest = two bits): all cuts, light cone.
Run: python3 m2_bounds.py   (writes out_m2_bounds.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from wb import *

out = Out("out_m2_bounds.txt")
t0 = time.time()


def measures(K, pi, l1, l2, lR, kmax, labs_extra=None):
    """All quantities of section 4 under pi.  Returns dict."""
    res = {}
    J1 = joint_lagX(K, pi, [l1, l2, lR], 1)
    res['H1'] = Hm(J1, (0,))
    res['H2'] = Hm(J1, (1,))
    res['H2g1'] = Hm(J1, (0, 1)) - Hm(J1, (0,))
    res['Z1'] = CMI(J1, (3,), (1, 2), (0,))                 # inflow of part 1
    res['A2'] = CMI(J1, (3, 5), (1,), (0, 2))               # outflow of part 2 = inflow of its environment
    res['I1X'] = MI(J1, (3,), (0, 1, 2))
    res['I11'] = MI(J1, (3,), (0,))
    res['e1'] = res['I11'] / res['I1X'] if res['I1X'] > TOL else None
    res['pre'] = CMI(J1, (2,), (1,), (0,))                  # I(R_t; Y2_t | Y1_t)
    res['D'] = CMI(J1, (3,), (1,), (0, 2))                  # direct flow 2 -> 1
    res['W'] = []
    res['Wbar'] = []
    res['self'] = []
    res['WR'] = []
    res['loss'] = []
    P = matpow(K, 0)
    for k in range(1, kmax + 1):
        P = matmul(P, K)
        J = joint_lagX(K, pi, [l1, l2, lR], k, P)
        res['W'].append(CMI(J, (3,), (1,), (0, 2)))
        res['Wbar'].append(CMI(J, (3,), (1,), (0,)))
        res['self'].append(MI(J, (3,), (0,)))
        res['WR'].append(CMI(J, (3,), (2,), (0,)))
        res['loss'].append(Hm(J, (1, 3)) - Hm(J, (3,)))     # H(Y2_t | Y1_{t+k})
    return res


def massey(K, pi, l1, l2, kmax):
    """Directed-information chain from the exact path law of (Y1, Y2) over kmax+1 times.
    Returns lists over k = 1..kmax: I(Y1_{1:k}; Y2_0 | Y1_0) and the directed information."""
    J = path_joint(K, pi, [l1, l2], kmax)          # key: (y1_0, y2_0, y1_1, y2_1, ...)
    a = lambda t: 2 * t          # index of Y1_t
    b = lambda t: 2 * t + 1      # index of Y2_t
    mid, di = [], []
    acc = 0.0
    for k in range(1, kmax + 1):
        mid.append(CMI(J, tuple(a(t) for t in range(1, k + 1)), (b(0),), (a(0),)))
        acc += CMI(J, (a(k),), tuple(b(t) for t in range(k)), tuple(a(t) for t in range(k)))
        di.append(acc)
    return mid, di


def check_world(K, states, c, kmax=4, do_massey=True, roles=((0, 1),)):
    pi = stationary(K)
    ncoord = len(states[0])
    for (i1, i2) in roles:
        rest = tuple(i for i in range(ncoord) if i not in (i1, i2))
        l1 = coord_lab(states, (i1,))
        l2 = coord_lab(states, (i2,))
        lR = coord_lab(states, rest) if rest else [0] * len(states)
        r = measures(K, pi, l1, l2, lR, kmax)
        c['worlds'] += 1
        if do_massey:
            mid, di = massey(K, pi, l1, l2, kmax)
        for k in range(1, kmax + 1):
            W, Wb, sm = r['W'][k - 1], r['Wbar'][k - 1], r['self'][k - 1]
            c['checks'] += 1
            # 4.1 capacity
            if sm + Wb > r['H1'] + TOL:
                c['v_cap'] += 1
            if sm + r['WR'][k - 1] + W > r['H1'] + TOL:
                c['v_cap'] += 1
            # 4.2(a) Massey
            if do_massey:
                if Wb > mid[k - 1] + TOL or mid[k - 1] > di[k - 1] + TOL:
                    c['v_massey'] += 1
            # 4.2(b) cut-set: inflow and outflow
            if W > k * r['Z1'] + TOL:
                c['v_in'] += 1
            if W > k * r['A2'] + TOL:
                c['v_out'] += 1
            if Wb > k * r['Z1'] + TOL:
                c['v_in_bar'] += 1
            if Wb > r['pre'] + k * r['A2'] + TOL:
                c['v_out_bar'] += 1
            if Wb > k * r['A2'] + TOL:
                c['naive_out_bar'] += 1
                if c.get('naive_example') is None:
                    c['naive_example'] = (K, (i1, i2), k, Wb, r['A2'], r['pre'])
            # direct flow does not bound
            if W > k * r['D'] + TOL:
                c['direct_exceeded'] += 1
            # 4.3 delay bound with the self-share
            if r['e1'] is not None:
                bound = k * (1 - r['e1']) * r['I1X']
                if Wb > bound + TOL or bound > k * (1 - r['e1']) * math.log2(nl(l1)) + TOL:
                    c['v_delay'] += 1
            # lossless images: k >= H(Y2|Y1)/Z1
            if lossless_fn(K, l1, l2, k) is not None:
                c['lossless'] += 1
                if k * r['Z1'] < r['H2g1'] - TOL:
                    c['v_delay_ll'] += 1
                if abs(Wb - r['H2g1']) > TOL:
                    c['v_delay_ll'] += 1


KEYS = ['worlds', 'checks', 'v_cap', 'v_massey', 'v_in', 'v_out', 'v_in_bar', 'v_out_bar', 'naive_out_bar',
        'direct_exceeded', 'v_delay', 'lossless', 'v_delay_ll']


def report(title, c):
    out(title)
    out(f"  worlds (with roles) {c['worlds']}, checks (world, k) {c['checks']}")
    out(f"  4.1 capacity (self-memory + image <= H(Y1); with the rest as third term): violations {c['v_cap']}")
    out(f"  4.2(a) image <= I(Y1_(1:k);Y2_0|Y1_0) <= directed information: violations {c['v_massey']}")
    out(f"  4.2(b) W_k <= k Z_1: violations {c['v_in']}; W_k <= k A_2: violations {c['v_out']}; "
        f"Wbar_k <= k Z_1: violations {c['v_in_bar']}; Wbar_k <= I(R;Y2|Y1) + k A_2: violations {c['v_out_bar']}")
    out(f"  4.2(e) the naive bound Wbar_k <= k A_2 (without the term I(R;Y2|Y1)) fails in {c['naive_out_bar']} checks")
    out(f"  4.2(c) W_k > k * direct flow in {c['direct_exceeded']} checks")
    out(f"  4.3 Wbar_k <= k (1-e_1) I(Y1_1;X_0) <= k (1-e_1) log2|Sigma_1|: violations {c['v_delay']}; "
        f"lossless cases {c['lossless']}, of these with k Z_1 < H(Y2|Y1) or Wbar_k != H(Y2|Y1): {c['v_delay_ll']}")


out("Checks for section 4 (bounds)")
out("=" * 78)

# ------------------------------------------------------------------ W1
c = {k: 0 for k in KEYS}
c['naive_example'] = None
states2 = product_states((2, 2))
nk = 0
for K in grid_kernels(4, 2):
    nk += 1
    check_world(K, states2, c, kmax=4, do_massey=True, roles=((0, 1), (1, 0)))
report(f"\nW1: {nk} kernels with entries in {{0, 1/2, 1}} on {{0,1}}^2, no rest, both role assignments, k = 1..4", c)
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ W2
rng = random.Random(7)
states3 = product_states((2, 2, 2))


def random_indep(states, probs, parents=None):
    """Random kernel with conditionally independent binary coordinates.
    parents[i] = tuple of coordinates that coordinate i may depend on (None: all)."""
    nc = len(states[0])
    tables = []
    for i in range(nc):
        pa = parents[i] if parents is not None else tuple(range(nc))
        vals = {}
        tab = {}
        for s in states:
            key = tuple(s[j] for j in pa)
            if key not in vals:
                vals[key] = rng.choice(probs)
            tab[s] = vals[key]
        tables.append(tab)
    def step(s):
        o = {(): ONE}
        for i in range(nc):
            p1 = tables[i][s]
            o = {key + (v,): p * q for key, p in o.items() for v, q in ((0, 1 - p1), (1, p1)) if q}
        return o
    return kernel_from_step(states, step)


def random_sparse(n, rng):
    K = [[ZERO] * n for _ in range(n)]
    for x in range(n):
        deg = rng.choice((1, 2, 2, 3))
        tg = rng.sample(range(n), deg)
        w = [rng.choice((1, 1, 2, 3)) for _ in tg]
        for y, wy in zip(tg, w):
            K[x][y] = Fr(wy, sum(w))
    return K


PROBS = (Fr(0), Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1), Fr(1))
c = {k: 0 for k in KEYS}
c['naive_example'] = None
made = 0
while made < 400:
    K = random_indep(states3, PROBS)
    if not irreducible(K):
        continue
    made += 1
    check_world(K, states3, c, kmax=4, do_massey=True, roles=((0, 1),))
report(f"\nW2a: {made} random kernels on {{0,1}}^3 with conditionally independent coordinates "
       f"(transition probabilities from {{0, 1/4, 1/2, 3/4, 1}}), rest = third bit, k = 1..4", c)
ex = c['naive_example']
out(f"  time {time.time() - t0:.1f} s")

c = {k: 0 for k in KEYS}
c['naive_example'] = None
made = 0
while made < 400:
    K = random_sparse(8, rng)
    if not irreducible(K):
        continue
    made += 1
    check_world(K, states3, c, kmax=4, do_massey=True, roles=((0, 1),))
report(f"\nW2b: {made} random sparse kernels on {{0,1}}^3 (out-degree 1 to 3, common noise allowed), rest = third bit, k = 1..4", c)
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ W3: all cuts and the light cone on 4 bits
states4 = product_states((2, 2, 2, 2))
cc = dict(worlds=0, checks=0, v_cut=0, v_cone=0, cone_zero=0, cone_checks=0)
made = 0
while made < 150:
    parents = []
    for i in range(4):
        others = [j for j in range(4) if j != i]
        pa = tuple(sorted({i} | set(rng.sample(others, rng.choice((0, 1, 1, 2))))))
        parents.append(pa)
    K = random_indep(states4, (Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(0), Fr(1)), parents)
    if not irreducible(K):
        continue
    made += 1
    cc['worlds'] += 1
    pi = stationary(K)
    labs = [coord_lab(states4, (i,)) for i in range(4)]
    # part 1 = coordinate 0, part 2 = coordinate 1, rest = coordinates 2, 3
    J1 = joint_lagX(K, pi, labs, 1)
    cuts = [(0,), (0, 2), (0, 3), (0, 2, 3)]
    Zcut = []
    for U in cuts:
        comp = tuple(i for i in range(4) if i not in U)
        Zcut.append(CMI(J1, tuple(4 + i for i in U), comp, U))
    # graph distance from coordinate 1 to coordinate 0 (edge j -> i if j in parents[i], j != i)
    dist = {1: 0}
    frontier = [1]
    while frontier:
        nxt = []
        for j in frontier:
            for i in range(4):
                if j in parents[i] and i != j and i not in dist:
                    dist[i] = dist[j] + 1
                    nxt.append(i)
        frontier = nxt
    delta = dist.get(0)
    P = matpow(K, 0)
    for k in range(1, 5):
        P = matmul(P, K)
        J = joint_lagX(K, pi, labs, k, P)
        W = CMI(J, (4,), (1,), (0, 2, 3))
        cc['checks'] += 1
        for U, ZU in zip(cuts, Zcut):
            if W > k * ZU + TOL:
                cc['v_cut'] += 1
        # light cone: exact zero for k < delta (or always, if there is no path)
        if delta is None or k < delta:
            cc['cone_checks'] += 1
            exact_zero = cond_indep(J, (4,), (1,), (0, 2, 3))
            if exact_zero:
                cc['cone_zero'] += 1
            else:
                cc['v_cone'] += 1
out(f"\nW3: {cc['worlds']} random kernels on {{0,1}}^4, conditionally independent coordinates, each depending on itself "
    f"and 0 to 2 others; part 1 = bit 0, part 2 = bit 1, rest = bits 2, 3; k = 1..4")
out(f"  4.2(b) W_k <= k Z(U) for all four cuts U containing part 1 and not part 2: violations {cc['v_cut']} in {cc['checks']} checks")
out(f"  4.2(d) light cone: W_k = 0 exactly for k below the graph distance from part 2 to part 1 (or for all k without a path): "
    f"{cc['cone_zero']} of {cc['cone_checks']} checks, violations {cc['v_cone']}")
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ examples
out("\nExamples")
# relay: a' = r, r' = b, b' = fresh coin
K_rel = kernel_from_step(states3, lambda s: {(s[2], 0, s[1]): HALF, (s[2], 1, s[1]): HALF})
pi = stationary(K_rel)
r = measures(K_rel, pi, coord_lab(states3, (0,)), coord_lab(states3, (1,)), coord_lab(states3, (2,)), 4)
out(f"  relay a' = r, r' = b, b' = coin: irreducible {irreducible(K_rel)}, direct flow D = {f(r['D'])}, Z_1 = {f(r['Z1'])}, "
    f"A_2 = {f(r['A2'])}, e_1 = {f(r['e1'])}")
out(f"    W_k (rest fixed), k = 1..4: {[f(v) for v in r['W']]}; Wbar_k (rest averaged): {[f(v) for v in r['Wbar']]}; "
    f"loss H(Y2_t|Y1_(t+k)): {[f(v) for v in r['loss']]}")

# image without outflow under pi: source r (flips with 1/4), b' = r, r2' = r, a' = r2 ; coordinates (a, b, r, r2)
def step_src(s):
    a, b, r_, r2 = s
    return {(r2, r_, r_, r_): Fr(3, 4), (r2, r_, 1 - r_, r_): Fr(1, 4)}
K_src = kernel_from_step(states4, step_src)
# restrict to the recurrent class
n4 = len(states4)
reach = {0}
stack = [0]
while stack:
    u = stack.pop()
    for v in range(n4):
        if K_src[u][v] and v not in reach:
            reach.add(v); stack.append(v)
# find a closed communicating class
def closed_class(K):
    n = len(K)
    for s in range(n):
        seen = {s}; st = [s]
        while st:
            u = st.pop()
            for v in range(n):
                if K[u][v] and v not in seen:
                    seen.add(v); st.append(v)
        ok = True
        for t in seen:
            seen2 = {t}; st = [t]
            while st:
                u = st.pop()
                for v in range(n):
                    if K[u][v] and v not in seen2:
                        seen2.add(v); st.append(v)
            if s not in seen2:
                ok = False; break
        if ok:
            return sorted(seen)
cl = closed_class(K_src)
Ksub = [[K_src[i][j] for j in cl] for i in cl]
sub_states = [states4[i] for i in cl]
pi = stationary(Ksub)
l1 = coord_lab(sub_states, (0,)); l2 = coord_lab(sub_states, (1,)); lR = coord_lab(sub_states, (2, 3))
r = measures(Ksub, pi, l1, l2, lR, 3)
out(f"  common source (not in product form: the recurrent class has {len(cl)} of 16 states): r flips with 1/4, b' = r, r2' = r, a' = r2")
out(f"    outflow of part 2: A_2 = {fz(r['A2'])}; Wbar_k = I(Y1_(t+k);Y2_t|Y1_t), k = 1..3: {[fz(v) for v in r['Wbar']]}; "
    f"W_k (rest fixed): {[fz(v) for v in r['W']]}; I(R;Y2|Y1) = {fz(r['pre'])}")
# the same in product form: two noisy thermometers of one source; nobody hears part 2
def step_two(s):
    a, b, r_ = s
    o = {}
    for na, pa in ((0, Fr(3, 4)), (1, Fr(1, 4))):
        for nb, pb in ((0, Fr(3, 4)), (1, Fr(1, 4))):
            for nr, pr_ in ((0, Fr(3, 4)), (1, Fr(1, 4))):
                key = (r_ ^ na, r_ ^ nb, r_ ^ nr)
                o[key] = o.get(key, 0) + pa * pb * pr_
    return o
K_two = kernel_from_step(states3, step_two)
pi = stationary(K_two)
r = measures(K_two, pi, coord_lab(states3, (0,)), coord_lab(states3, (1,)), coord_lab(states3, (2,)), 3)
out(f"  two noisy thermometers of one source (product form): r' = r + Bern(1/4), a' = r + Bern(1/4), b' = r + Bern(1/4): "
    f"irreducible {irreducible(K_two)}, pi > 0 on all 8 states: {all(p > 0 for p in pi)}")
out(f"    outflow of part 2: A_2 = {fz(r['A2'])}; Wbar_k, k = 1..3: {[fz(v) for v in r['Wbar']]}; W_k (rest fixed): {[fz(v) for v in r['W']]}; "
    f"I(R;Y2|Y1) = {fz(r['pre'])}; I(Y1_t;Y2_t) = {fz(MI(joint_lagX(K_two, pi, [coord_lab(states3, (0,)), coord_lab(states3, (1,))], 0), (0,), (1,)))}")
if ex is not None:
    Kx, roles, k, Wb, A2, pre = ex
    out(f"  first product-form world of W2a with Wbar_k > k A_2: k = {k}, Wbar_k = {f(Wb)}, A_2 = {f(A2)}, I(R;Y2|Y1) = {f(pre)}")


# de Bruijn sequences (FKM algorithm: concatenation of Lyndon words)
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


def de_bruijn_world(q, N):
    s = de_bruijn(q, N)
    L = len(s)
    assert L == q ** N
    words = [tuple(s[(t + i) % L] for i in range(N)) for t in range(L)]
    assert len(set(words)) == L
    states = product_states((q,) * N)
    idx = {w: i for i, w in enumerate(states)}
    K = [[ZERO] * L for _ in range(L)]
    for t in range(L):
        K[idx[words[t]]][idx[words[(t + 1) % L]]] = ONE
    return states, K, s


out("  block shift registers on a de Bruijn cycle (sharpness of 4.3): world {0,1}^N, part 1 = cells 1..j, part 2 = cells j+1..2j")
for N, j in ((2, 1), (4, 2), (6, 3)):
    states, K, s = de_bruijn_world(2, N)
    pi = stationary(K)
    l1 = coord_lab(states, tuple(range(j)))
    l2 = coord_lab(states, tuple(range(j, 2 * j)))
    lR = coord_lab(states, tuple(range(2 * j, N))) if N > 2 * j else [0] * len(states)
    r = measures(K, pi, l1, l2, lR, j)
    kmin = next(k for k in range(1, len(K) + 1) if lossless_fn(K, l1, l2, k) is not None)
    lmin = next(k for k in range(1, len(K) + 1) if lossless_fn(K, l2, l1, k) is not None)
    out(f"    N = {N}, j = {j}: e_1 = {f(r['e1'])}, Z_1 = {f(r['Z1'])}, H(Y2|Y1) = {f(r['H2g1'])}, bound k >= {f(r['H2g1'] / r['Z1'])}, "
        f"smallest lossless offset k = {kmin}; Wbar_k for k = 1..{j}: {[f(v) for v in r['Wbar']]}; "
        f"return offset l = {lmin}, round trip {kmin + lmin}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
