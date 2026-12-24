# -*- coding: utf-8 -*-
"""Checks for section 5 of ../proofs.md: privacy (what of part 2 never reaches part 1).

Product form: part 1 x part 2 x rest.  Predicates (5.2):
  P0 mute:             the environment of part 2, (part 1, rest), is sealed;
  P1 sealed hull:      the bisimulation of sigma_1 (coarsest lumpable refinement) ignores part 2;
  P2 never separated:  the law of part 1's whole future is the same from (a,b,r) and (a,b',r);
  P3 state-private:    the law of Y1_k is the same from (a,b,r) and (a,b',r), for every k >= 1;
  P4 averaged-private: under a product reference, Y1_k is independent of Y2_0 given Y1_0, for every k >= 1;
  P5 no direct flow:   P3 for k = 1 only.
Run: python3 m3_privacy.py   (writes out_m3_privacy.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from wb import *

out = Out("out_m3_privacy.txt")
t0 = time.time()


# ------------------------------------------------------------------ observability space
def obs_basis(K, lab):
    """Row-reduced basis of span{ K D_{s1} K D_{s2} ... K D_{sm} 1 : m >= 0 } over Q.
    (K D_{s1} ... K D_{sm} 1)[x] = P_x(Y_1 = s1, ..., Y_m = sm)."""
    n = len(K)
    nlab = nl(lab)
    basis = []            # reduced rows: (pivot index, vector)
    def reduce(v):
        v = list(v)
        for piv, b in basis:
            if v[piv]:
                fct = v[piv]
                v = [vi - fct * bi for vi, bi in zip(v, b)]
        return v
    def add(v):
        w = reduce(v)
        piv = next((i for i, x in enumerate(w) if x), None)
        if piv is None:
            return False
        w = [x / w[piv] for x in w]
        # keep the basis reduced
        for idx, (p2, b) in enumerate(basis):
            if b[piv]:
                fct = b[piv]
                basis[idx] = (p2, [bi - fct * wi for bi, wi in zip(b, w)])
        basis.append((piv, w))
        return True
    queue = [[ONE] * n]
    add(queue[0])
    while queue:
        v = queue.pop()
        for s in range(nlab):
            w = [sum((K[x][y] * v[y] for y in range(n) if K[x][y] and lab[y] == s), ZERO) for x in range(n)]
            if add(w):
                queue.append(w)
    return [b for _, b in basis]


def same_on(basis, x, y):
    return all(v[x] == v[y] for v in basis)


def predicates(K, states, idx, sizes, refs):
    """sizes = (n1, n2, nR); states are tuples (a, b, r).  Returns dict of the predicates and the
    classes of 'never separated' on Sigma_2 (global) and per (a, r) (local)."""
    n = len(K)
    n1, n2, nR = sizes
    l1 = coord_lab(states, (0,))
    lE2 = coord_lab(states, (0, 2))
    res = {}
    res['P0'] = closed(K, lE2)
    bis = bisimulation(K, l1)
    res['P1'] = all(bis[idx[(a, b, r)]] == bis[idx[(a, 0, r)]] for a in range(n1) for r in range(nR) for b in range(n2))
    basis = obs_basis(K, l1)
    sep_local = {}
    for a in range(n1):
        for r in range(nR):
            cls = []
            for b in range(n2):
                for cl in cls:
                    if same_on(basis, idx[(a, b, r)], idx[(a, cl[0], r)]):
                        cl.append(b)
                        break
                else:
                    cls.append([b])
            sep_local[(a, r)] = cls
    # global: b ~ b' iff never separated for all (a, r)
    gl = []
    for b in range(n2):
        for cl in gl:
            if all(same_on(basis, idx[(a, b, r)], idx[(a, cl[0], r)]) for a in range(n1) for r in range(nR)):
                cl.append(b)
                break
        else:
            gl.append([b])
    res['classes'] = gl
    res['local'] = sep_local
    res['P2'] = (len(gl) == 1)
    # P3 and P4: k = 1..n suffices (linear recurrence of order <= n)
    P = matpow(K, 0)
    p3 = True
    p5 = None
    p4 = {name: True for name in refs}
    ind = [[ONE if l1[y] == s else ZERO for y in range(n)] for s in range(n1)]
    for k in range(1, n + 1):
        P = matmul(P, K)
        # law of Y1_k from each state
        law = [[sum((P[x][y] for y in range(n) if l1[y] == s and P[x][y]), ZERO) for s in range(n1)] for x in range(n)]
        ok = all(law[idx[(a, b, r)]] == law[idx[(a, 0, r)]] for a in range(n1) for r in range(nR) for b in range(n2))
        if k == 1:
            p5 = ok
        p3 = p3 and ok
        for name, (rho1, rho2, rhoR) in refs.items():
            for a in range(n1):
                avg = [[sum((rhoR[r] * law[idx[(a, b, r)]][s] for r in range(nR)), ZERO) for s in range(n1)] for b in range(n2)]
                if any(avg[b] != avg[0] for b in range(n2)):
                    p4[name] = False
    res['P3'] = p3
    res['P5'] = p5
    for name in refs:
        res['P4_' + name] = p4[name]
    return res


def product_ref(states, rho1, rho2, rhoR):
    return [rho1[s[0]] * rho2[s[1]] * rhoR[s[2]] for s in states]


def marginals(states, pi, sizes):
    m = [[ZERO] * sz for sz in sizes]
    for s, p in zip(states, pi):
        for i in range(3):
            m[i][s[i]] += p
    return m


def traj_info(K, states, rho, nmax):
    """I_rho(Y1_{1:n}; Y2_0 | Y1_0, R_0) for n = 1..nmax, and H(Y2_0 | Y1_k, Y1_0, R_0), H(Y2_0 | Y1_k)."""
    l1 = coord_lab(states, (0,)); l2 = coord_lab(states, (1,)); lR = coord_lab(states, (2,))
    J = path_joint(K, rho, [l1], nmax)      # only Y1 along the path; we need Y2_0 and R_0 as well
    # rebuild with initial coordinates: path over (Y1) with start labels
    n = len(K)
    cur = {}
    for x in range(n):
        if rho[x]:
            cur[(x, (l1[x], l2[x], lR[x]))] = Fr(rho[x])
    for _ in range(nmax):
        nxt = {}
        for (x, key), p in cur.items():
            for y in range(n):
                if K[x][y]:
                    k2 = (y, key + (l1[y],))
                    nxt[k2] = nxt.get(k2, 0) + p * K[x][y]
        cur = nxt
    J = {}
    for (x, key), p in cur.items():
        J[key] = J.get(key, 0) + p
    # key = (y1_0, y2_0, r_0, y1_1, ..., y1_nmax)
    info = [CMI(J, tuple(range(3, 3 + m)), (1,), (0, 2)) for m in range(1, nmax + 1)]
    loss_fix = [Hm(J, (1, 0, 2, 2 + k)) - Hm(J, (0, 2, 2 + k)) for k in range(1, nmax + 1)]
    loss_avg = [Hm(J, (1, 2 + k)) - Hm(J, (2 + k,)) for k in range(1, nmax + 1)]
    return info, loss_fix, loss_avg


def private_share(states, rho, classes, local, sizes):
    """Global: H_rho(Y2 | class).  Local: H(Y2_0 | c_{Y1_0,R_0}(Y2_0), Y1_0, R_0)."""
    cmap = {b: i for i, cl in enumerate(classes) for b in cl}
    Jg = {}
    Jl = {}
    for s, p in zip(states, rho):
        if p:
            key = (s[1], cmap[s[1]])
            Jg[key] = Jg.get(key, 0) + p
            lc = next(i for i, cl in enumerate(local[(s[0], s[2])]) if s[1] in cl)
            key = (s[1], lc, s[0], s[2])
            Jl[key] = Jl.get(key, 0) + p
    glob = Hm(Jg, (0, 1)) - Hm(Jg, (1,))
    loc = Hm(Jl, (0, 1, 2, 3)) - Hm(Jl, (1, 2, 3))
    hc = Hm(Jg, (1,))
    return glob, loc, hc


KEYS = ['worlds', 'P0', 'P1', 'P2', 'P3', 'P4_u', 'P4_pi', 'P5', 'v_01', 'v_12', 'v_23', 'v_34u', 'v_34pi', 'v_35',
        's_10', 's_21', 's_32', 's_43u', 's_53', 'v_sealed', 'v_quant', 'v_lossless', 'lossless', 'quant_checks',
        'v_cross', 'cross']


def run_family(title, gen, count, sizes, c, cross_every=10, quant_every=4):
    n1, n2, nR = sizes
    states = product_states(sizes)
    idx = {s: i for i, s in enumerate(states)}
    made = 0
    while made < count:
        K = gen(states)
        if K is None or not irreducible(K):
            continue
        made += 1
        c['worlds'] += 1
        pi = stationary(K)
        m = marginals(states, pi, sizes)
        refs = {'u': ([Fr(1, n1)] * n1, [Fr(1, n2)] * n2, [Fr(1, nR)] * nR), 'pi': (m[0], m[1], m[2])}
        pr = predicates(K, states, idx, sizes, refs)
        for key in ('P0', 'P1', 'P2', 'P3', 'P4_u', 'P4_pi', 'P5'):
            c[key] += pr[key]
        c['v_01'] += pr['P0'] and not pr['P1']
        c['v_12'] += pr['P1'] and not pr['P2']
        c['v_23'] += pr['P2'] and not pr['P3']
        c['v_34u'] += pr['P3'] and not pr['P4_u']
        c['v_34pi'] += pr['P3'] and not pr['P4_pi']
        c['v_35'] += pr['P3'] and not pr['P5']
        c['s_10'] += pr['P1'] and not pr['P0']
        c['s_21'] += pr['P2'] and not pr['P1']
        c['s_32'] += pr['P3'] and not pr['P2']
        c['s_43u'] += pr['P4_u'] and not pr['P3']
        c['s_53'] += pr['P5'] and not pr['P3']
        l1 = coord_lab(states, (0,))
        l2 = coord_lab(states, (1,))
        # 5.4(a): a sealed part separates nothing
        if closed(K, l1) and not pr['P2']:
            c['v_sealed'] += 1
        # 5.4(c): a lossless image at an offset k >= 1 leaves nothing private
        for k in range(1, 4):
            if lossless_fn(K, l1, l2, k) is not None:
                c['lossless'] += 1
                if len(pr['classes']) != n2:
                    c['v_lossless'] += 1
        # 5.1: cross-check of the observability space against the literal laws of (Y1_1..Y1_n)
        if made % cross_every == 0:
            c['cross'] += 1
            L = len(K) - 1                       # words of length n - 1 decide (5.1(a))
            laws = [future_law(K, l1, x, L) for x in range(len(K))]
            basis = obs_basis(K, l1)
            for x in range(len(K)):
                for y in range(x):
                    if same_on(basis, x, y) != (laws[x] == laws[y]):
                        c['v_cross'] += 1
        # 5.3: every image loses at least the private share
        if made % quant_every == 0:
            for name, (r1, r2, rR) in refs.items():
                rho = product_ref(states, r1, r2, rR)
                glob, loc, hc = private_share(states, rho, pr['classes'], pr['local'], sizes)
                info, loss_fix, loss_avg = traj_info(K, states, rho, 3)
                Jr = {}
                for s, p in zip(states, rho):
                    if p:
                        Jr[s] = Jr.get(s, 0) + p
                h2 = Hm(Jr, (1,))
                for mlen in range(3):
                    c['quant_checks'] += 1
                    if info[mlen] > hc + TOL:
                        c['v_quant'] += 1
                    if h2 - info[mlen] < loc - TOL or loc < glob - TOL:
                        c['v_quant'] += 1
                    if loss_fix[mlen] < loc - TOL or loss_avg[mlen] < loss_fix[mlen] - TOL:
                        c['v_quant'] += 1
    return made


def report(title, c):
    out(title)
    out(f"  worlds {c['worlds']}: P0 {c['P0']}, P1 {c['P1']}, P2 {c['P2']}, P3 {c['P3']}, P4(uniform) {c['P4_u']}, "
        f"P4(marginals of pi) {c['P4_pi']}, P5 {c['P5']}")
    out(f"  5.2 violations of P0=>P1: {c['v_01']}, P1=>P2: {c['v_12']}, P2=>P3: {c['v_23']}, P3=>P4(u): {c['v_34u']}, "
        f"P3=>P4(pi): {c['v_34pi']}, P3=>P5: {c['v_35']}")
    out(f"  strictness seen in the family: P1 without P0: {c['s_10']}, P2 without P1: {c['s_21']}, P3 without P2: {c['s_32']}, "
        f"P4(u) without P3: {c['s_43u']}, P5 without P3: {c['s_53']}")
    out(f"  5.1 equal on the observability space <=> equal laws of (Y1_1..Y1_(n-1)), all pairs of states: {c['cross']} worlds, violations {c['v_cross']}")
    out(f"  5.3 trajectory image <= H(class); loss of every image >= local private share >= global private share: "
        f"violations {c['v_quant']} in {c['quant_checks']} checks")
    out(f"  5.4(a) part 1 sealed but not everything private: {c['v_sealed']}; 5.4(c) lossless image at k = 1..3: {c['lossless']}, "
        f"with something private left: {c['v_lossless']}")


out("Checks for section 5 (privacy)")
out("=" * 78)
rng = random.Random(3)


def gen_indep(probs, self_prob=0.7, extra=(0, 1, 1, 2)):
    def gen(states):
        nc = 3
        sizes = [max(s[i] for s in states) + 1 for i in range(nc)]
        tables = []
        for i in range(nc):
            others = [j for j in range(nc) if j != i]
            pa = set(rng.sample(others, min(len(others), rng.choice(extra))))
            if rng.random() < self_prob:
                pa.add(i)
            pa = tuple(sorted(pa))
            vals = {}
            tab = {}
            for s in states:
                key = tuple(s[j] for j in pa)
                if key not in vals:
                    w = [rng.choice(probs) for _ in range(sizes[i])]
                    if sum(w) == 0:
                        w[rng.randrange(sizes[i])] = 1
                    vals[key] = [Fr(x, sum(w)) for x in w]
                tab[s] = vals[key]
            tables.append(tab)
        def step(s):
            o = {(): ONE}
            for i in range(nc):
                o = {key + (v,): p * q for key, p in o.items() for v, q in enumerate(tables[i][s]) if q}
            return o
        return kernel_from_step(states, step)
    return gen


def gen_sparse(states):
    n = len(states)
    K = [[ZERO] * n for _ in range(n)]
    for x in range(n):
        deg = rng.choice((1, 2, 2, 3))
        tg = rng.sample(range(n), deg)
        w = [rng.choice((1, 1, 2)) for _ in tg]
        for y, wy in zip(tg, w):
            K[x][y] = Fr(wy, sum(w))
    return K


c = {k: 0 for k in KEYS}
run_family("F1", gen_indep((0, 0, 1, 1)), 2500, (2, 2, 2), c)
report("\nF1: 2500 random kernels on {0,1}^3, conditionally independent coordinates, each bit depends on a random set of "
       "coordinates, transition probabilities in {0, 1/2, 1}", c)
out(f"  time {time.time() - t0:.1f} s")

c = {k: 0 for k in KEYS}
run_family("F2", gen_sparse, 800, (2, 2, 2), c)
report("\nF2: 800 random sparse kernels on {0,1}^3 (out-degree 1 to 3; common noise allowed)", c)
out(f"  time {time.time() - t0:.1f} s")

c = {k: 0 for k in KEYS}
run_family("F3", gen_indep((0, 1, 1, 2)), 500, (2, 2, 3), c, cross_every=25, quant_every=5)
report("\nF3: 500 random kernels on {0,1} x {0,1} x {0,1,2}, conditionally independent coordinates", c)
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ explicit separating examples
out("\nExplicit examples separating the notions (5.2)")


def show(name, sizes, step, nmax=3):
    states = product_states(sizes)
    idx = {s: i for i, s in enumerate(states)}
    K = kernel_from_step(states, step)
    irr = irreducible(K)
    pi = stationary(K)
    m = marginals(states, pi, sizes)
    n1, n2, nR = sizes
    refs = {'u': ([Fr(1, n1)] * n1, [Fr(1, n2)] * n2, [Fr(1, nR)] * nR), 'pi': (m[0], m[1], m[2])}
    pr = predicates(K, states, idx, sizes, refs)
    rho = product_ref(states, *refs['u'])
    info, loss_fix, loss_avg = traj_info(K, states, rho, nmax)
    glob, loc, hc = private_share(states, rho, pr['classes'], pr['local'], sizes)
    l1 = coord_lab(states, (0,)); l2 = coord_lab(states, (1,)); lR = coord_lab(states, (2,))
    W, Wb = [], []
    P = matpow(K, 0)
    for k in range(1, nmax + 1):
        P = matmul(P, K)
        J = ref_joint(K, rho, [l1, l2, lR], k, P)
        W.append(CMI(J, (3,), (1,), (0, 2)))
        Wb.append(CMI(J, (3,), (1,), (0,)))
    out(f"  {name}: {len(states)} states, irreducible {irr}, pi product: "
        f"{all(pi[i] == m[0][s[0]] * m[1][s[1]] * m[2][s[2]] for i, s in enumerate(states))}")
    out(f"    P0 {pr['P0']}, P1 {pr['P1']}, P2 {pr['P2']}, P3 {pr['P3']}, P4(u) {pr['P4_u']}, P4(pi) {pr['P4_pi']}, P5 {pr['P5']}; "
        f"classes of 'never separated' on Sigma_2: {pr['classes']}")
    out(f"    uniform reference: W_k (rest fixed) k=1..{nmax}: {[fz(v) for v in W]}; Wbar_k (rest averaged): {[fz(v) for v in Wb]}; "
        f"I(Y1_(1:n);Y2_0|Y1_0,R_0), n=1..{nmax}: {[fz(v) for v in info]}; H(class) = {fz(hc)}, private share {fz(glob)}")
    return K, states


# X1: sealed hull without muteness.  rest r = (r1, r2) coded as 2*r1 + r2: r1' = b, r2' = coin, a' = r2, b' = coin
def step_x1(s):
    a, b, r = s
    r1, r2 = divmod(r, 2)
    o = {}
    for c2 in (0, 1):
        for bb in (0, 1):
            o[(r2, bb, 2 * b + c2)] = Fr(1, 4)
    return o
show("X1 (P1 without P0): r1' = b, r2' = coin, a' = r2, b' = coin", (2, 2, 4), step_x1)

# X2: decide early or late.  r in {u, s0, s1} = {0, 1, 2}
def step_x2(s):
    a, b, r = s
    o = {}
    a_law = {0: {0: HALF, 1: HALF}, 1: {0: ONE}, 2: {1: ONE}}[r]
    if r == 0:
        r_law = {1: HALF, 2: HALF} if b == 0 else {0: ONE}
    else:
        r_law = {0: ONE}
    for av, pa in a_law.items():
        for rv, prr in r_law.items():
            for bv in (0, 1):
                o[(av, bv, rv)] = o.get((av, bv, rv), 0) + pa * prr * HALF
    return o
show("X2 (P2 without P1): rest undecided/stored 0/stored 1; b decides whether the coin for part 1 is drawn early or late",
     (2, 2, 3), step_x2)

# X3: equal or different.  r in {idle, m0, m1} = {0, 1, 2}
def step_x3(s):
    a, b, r = s
    o = {}
    if r == 0:
        for av in (0, 1):
            for bv in (0, 1):
                o[(av, bv, 1 + b)] = Fr(1, 4)
    else:
        x = r - 1
        for bv in (0, 1):
            o[(a ^ x, bv, 0)] = HALF
    return o
show("X3 (P3 without P2): if the rest is idle, part 1 draws a coin and the rest stores b; then part 1 keeps or flips",
     (2, 2, 3), step_x3)

# X4: one-time pad.  a' = b xor r, b' = coin, r' = coin
def step_x4(s):
    a, b, r = s
    return {(b ^ r, bv, rv): Fr(1, 4) for bv in (0, 1) for rv in (0, 1)}
K4x, st4x = show("X4 (P4 without P3): one-time pad a' = b xor r, b' = coin, r' = coin", (2, 2, 2), step_x4)
rho_b = product_ref(st4x, [HALF, HALF], [HALF, HALF], [Fr(1, 4), Fr(3, 4)])
Jb = ref_joint(K4x, rho_b, [coord_lab(st4x, (0,)), coord_lab(st4x, (1,)), coord_lab(st4x, (2,))], 1)
out(f"    X4 with a biased key, rho_R = (1/4, 3/4): Wbar_1 = {fz(CMI(Jb, (3,), (1,), (0,)))} bit (= 1 - h(1/4) = {fz(1 - h2(Fr(1, 4)))}), "
    f"W_1 = {fz(CMI(Jb, (3,), (1,), (0, 2)))}")

# X5: relay.  a' = r, r' = b, b' = coin
def step_x5(s):
    a, b, r = s
    return {(r, bv, b): HALF for bv in (0, 1)}
show("X5 (P5 without P3): relay a' = r, r' = b, b' = coin", (2, 2, 2), step_x5)

# thermometer: asymmetry (5.4(b)).  part 1 = y, part 2 = e; y' = e, e' = e xor Bern(1/10)
def step_th(s):
    a, b, r = s
    return {(b, b, 0): Fr(9, 10), (b, 1 - b, 0): Fr(1, 10)}
K, states = show("thermometer y' = e, e' = e + Bern(1/10), part 1 = y, part 2 = e (no rest)", (2, 2, 1), step_th)
def step_th_swapped(s):
    a, b, r = s          # now part 1 = e, part 2 = y
    return {(a, a, 0): Fr(9, 10), (1 - a, a, 0): Fr(1, 10)}
show("thermometer with the roles exchanged, part 1 = e, part 2 = y", (2, 2, 1), step_th_swapped)

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
