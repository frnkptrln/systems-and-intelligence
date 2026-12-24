# -*- coding: utf-8 -*-
"""Checks for Theorems 2.8, 7.5 and 7.6 of ../proofs.md: which round trips occur in closed worlds.

Every construction of the proofs is written out here step by step and tested on small cases;
every world is tested on its definition (all tuples different, smallest self-determining lag
by direct search), not through the proof.  Where a statement says that nothing else occurs,
it is compared with a search through all closed worlds of a small size.

Part 1   2.8, step 2   all ordered pairs over e letters split into closed trails of one length
Part 2   2.8           every admissible pair (e, k) for q <= 16
Part 3   2.8           all closed two-part worlds with q = 2, 3, 4
Part 4   7.5, step 2   de Bruijn sequences whose moment is a unit
Part 5   7.5, step 3   the two walks for N = 3 and even q
Part 6   7.5           worlds with p = q^(N-1); words for small (q, N); some as Markov chains
Part 7   7.5           remark: the twisted rotation
Part 8   7.6           worlds with p = e q^(N-1); all closed worlds of four bits
Run: python3 m8_round_trips.py   (writes out_m8_round_trips.txt)
"""
import time
from functools import lru_cache
from itertools import product, combinations
from math import gcd
from wb import (Out, ONE, ZERO, product_states, coord_lab, supp_pow, lossless_fn, irreducible)

out = Out("out_m8_round_trips.txt")
t0 = time.time()


# ------------------------------------------------------------------ helpers
def factor(n):
    fs, d = [], 2
    while n > 1:
        a = 0
        while n % d == 0:
            n, a = n // d, a + 1
        if a:
            fs.append((d, a))
        d += 1
    return fs


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def smallest_lag(u):
    """Smallest j >= 1 for which u(c+j) is a function of u(c), c in Z_P; every j is tried."""
    P = len(u)
    for j in range(1, P + 1):
        m = {}
        if all(m.setdefault(u[c], u[(c + j) % P]) == u[(c + j) % P] for c in range(P)):
            return j


def all_different(u, positions):
    """Are the tuples (u(c + th))_th, c in Z_P, pairwise different?"""
    return len(set(zip(*[u[th % len(u):] + u[:th % len(u)] for th in positions]))) == len(u)


def lyndon_de_bruijn(q, n):
    """de Bruijn sequence of order n over q letters, standard Lyndon-word construction (as in m5)."""
    a, seq = [0] * (q * n), []

    def db(t, p):
        if t > n:
            if n % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, q):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq


def euler_trail(succ, start):
    """All arrows succ[v] = [(head, tag), ...] in one trail from start; returns [(tail, tag), ...]."""
    succ = {v: list(a) for v, a in succ.items()}
    n = sum(len(a) for a in succ.values())
    stack, res = [(start, None)], []
    while stack:
        v, arrow = stack[-1]
        if succ[v]:
            head, tag = succ[v].pop()
            stack.append((head, (v, tag)))
        else:
            stack.pop()
            if arrow is not None:
                res.append(arrow)
    assert len(res) == n, "not connected"
    return res[::-1]


# ------------------------------------------------------------------ Theorem 2.8: two parts
def trails_alpha(e, m):
    """Step 2 (alpha): m closed trails of length e^2/m over Z_e, for m | e with e odd or e/m even, e >= 2."""
    w = e // m
    assert e % m == 0 and (e % 2 or w % 2 == 0)
    start = [(x, z) for x in range(w) for z in (0, 1)][:-1]            # 0 0 1 1 ... w-1 w-1
    succ = {x: [((x + z) % w, z) for z in range(e) if (x, z) not in start] for x in range(w)}
    y = [0]
    for x, z in start + euler_trail(succ, w - 1):
        assert y[-1] % w == x
        y.append((y[-1] + z) % e)
    assert y.pop() == 0
    return [[(v + j * w) % e for v in y] for j in range(m)]


def trails_beta(e, trails):
    """Step 2 (beta): from closed trails of odd length n over Z_e to trails of length 2n over 2e letters."""
    return [[C[i] + e * ((j + r) % 2 if i == len(C) - 1 else (r if i % 2 else j))
             for j in (0, 1) for i in range(len(C))] for C in trails for r in (0, 1)]


def trails_gamma(e, w, trails):
    """Step 2 (gamma): the same length n over ew letters."""
    return [[C[i] + e * ((a + b) % w if (len(C) % 2 and i == len(C) - 1) else (b if i % 2 else a))
             for i in range(len(C))] for C in trails for a in range(w) for b in range(w)]


def trails(e, l):
    """All ordered pairs over e letters, split into closed trails of length l (l >= 3, l | e^2)."""
    e1 = 1
    for pi, v in factor(l):
        e1 *= pi ** ((v + 1) // 2)
    m = e1 * e1 // l
    if e1 % 2 or (e1 // m) % 2 == 0:
        T = trails_alpha(e1, m)
    else:
        T = trails_beta(e1 // 2, trails_alpha(e1 // 2, m // 2))
    if e > e1:
        T = trails_gamma(e1, e // e1, T)
    if l == 4 and e > 2:                                                # step 4, the case l = 4
        T[0], T[1] = T[1][:2] + T[0][2:], T[0][:2] + T[1][2:]
    return T


def loops(V):
    return [i for i in range(len(V)) if V[i] == V[(i + 1) % len(V)]]


def labelled_trails(e, L, l, s):
    """Step 3: all e^2 L arrows (a, b, label), split into closed trails of length l with label sum s."""
    H = L // 2
    if l == 2:
        return ([([a, b], [d, s - d]) for a in range(e) for b in range(a + 1, e) for d in range(L)]
                + [([a, a], [d, s - d]) for a in range(e) for d in range(L) if d < (s - d) % L])
    if L % 2 == 0 and e % 2:
        res = []
        for C in trails(e, l // 2):
            c = [s] + [1 if i % 2 else -1 for i in range(1, l // 2)]
            res += [(C + C, [(x + 1) // 2 + r for x in c] + [(x + 1) // 2 - 1 - r for x in c]) for r in range(H)]
        return res
    if l % 2 == 0:
        return [(C, [s + r] + [-r if i % 2 else r for i in range(1, l)]) for C in trails(e, l) for r in range(L)]
    if L % 2:
        return [(C, [s + r, r, -2 * r] + [r if i % 2 else -r for i in range(3, l)])
                for C in trails(e, l) for r in range(L)]
    res = []
    for C in trails(e // 2, l):
        for x0, x1, x2 in product((0, 1), repeat=3):
            for j in range(H):
                b, c = x0 * H + j, x1 * H + j + x2
                res.append(([C[i] + (e // 2) * (x0 if i == 0 else x1 if i % 2 else x2) for i in range(l)],
                            [s - b - c] + [b if i % 2 else -b for i in range(1, l - 1)] + [c]))
    return res


def admissible(q, e, k):
    """The conditions of 2.8(a) for the lag p = eq and the offset k."""
    L, p = q // e, e * q
    want = L // 2 if (L % 2 == 0 and e % 2) else 0
    return (k - want) % L == 0 and k % p != 0 and not (L % 2 and 2 * k % p == 0)


def two_part_world(q, e, k):
    """Steps 1 to 4: u on Z_(q^2) with letters (kappa, chi); part 1 = u, part 2 = u(. + k)."""
    L, p = q // e, e * q
    if e == 2 and k % p == 3 * L:
        k -= p                                                          # step 4, e = 2 and l = 4: s = -1
    g = gcd(k, p)
    l, s = p // g, k // g
    T = sorted(labelled_trails(e, L, l, s), key=lambda t: len(loops(t[0])))
    assert len(T) == g
    u = [None] * (q * q)
    for r, (V, lab) in enumerate(T):
        assert len(V) == len(lab) == l and (sum(lab) - s) % L == 0
        x = 0
        for j in range(l):
            for i in range(L):
                c = (r + j * k + i * p) % (q * q)
                assert u[c] is None
                u[c] = (V[j], (x + i) % L)
            x += lab[j]
    return u


out("Checks for Theorems 2.8, 7.5 and 7.6: which round trips occur in closed worlds")
out("=" * 78)
out("\nPart 1 (2.8, step 2): the e^2 ordered pairs over e letters split into closed trails of length l, l >= 3, l | e^2")
n = bad_loops = 0
for e in range(2, 37):
    for l in divisors(e * e):
        if l < 3:
            continue
        T = trails(e, l)
        assert len(T) == e * e // l and all(len(C) == l for C in T)
        assert len({(C[i], C[(i + 1) % l]) for C in T for i in range(l)}) == e * e
        n += 1
        # step 4: for every prime pi dividing e and l, some trail has loops that the shift by l/pi does not preserve
        for pi, _ in factor(gcd(e, l)):
            if not any({(i + l // pi) % l for i in loops(C)} != set(loops(C)) for C in T):
                bad_loops += 1
                out(f"  e = {e}, l = {l}: in every trail the loops are invariant under the shift by l/{pi}")
out(f"  2 <= e <= 36: {n} pairs (e, l), every partition correct; cases without a trail as step 4 needs it: {bad_loops} "
    f"(e = 2, l = 4, which step 4 treats by the labels)")

out("\nPart 2 (2.8): for every q <= 16, every divisor e and every offset k with the conditions of 2.8(a)")
n, exc = 0, []
for q in range(2, 17):
    for e in divisors(q):
        for k in range(1, e * q):
            if admissible(q, e, k):
                u = two_part_world(q, e, k)
                assert all_different(u, (0, k))
                n += 1
                if smallest_lag(u) != e * q:
                    exc.append((q, e, k))
out(f"  {n} triples (q, e, k): the q^2 pairs (u(c), u(c+k)) are all different in every case; "
    f"smallest self-determining lag eq in all but {len(exc)}: {exc}")
for q, e, k in ((4, 2, 2), (6, 2, 3), (6, 3, 1), (12, 6, 24)):
    u = two_part_world(q, e, k)
    out(f"  example q = {q}, e = {e}, k = {k}: p = {smallest_lag(u)}, letters numbered kappa*L + chi: "
        + " ".join(format(a * (q // e) + x, "x") for a, x in u))
out(f"  time {time.time() - t0:.1f} s")

out("\nPart 3 (2.8): all closed two-part worlds with q = 2, 3, 4, by backtracking without any use of the theory")


def all_worlds(q, k):
    """Smallest lags of all sequences on Z_(q^2) with all pairs (u(c), u(c+k)) different, up to renaming the letters."""
    P = q * q
    order = []
    for s in range(P):
        c = s
        while c not in order:
            order.append(c)
            c = (c + k) % P
    place = {c: i for i, c in enumerate(order)}
    due = [[] for _ in range(P)]
    for c in range(P):
        due[max(place[c], place[(c + k) % P])].append(c)
    u, used, count = [None] * P, set(), {}

    def rec(i, letters):
        if i == P:
            p = smallest_lag(u)
            count[p] = count.get(p, 0) + 1
            return
        for v in range(min(letters + 1, q)):
            u[order[i]] = v
            new = []
            for c in due[i]:
                pair = (u[c], u[(c + k) % P])
                if pair in used:
                    break
                used.add(pair)
                new.append(pair)
            else:
                rec(i + 1, max(letters, v + 1))
            used.difference_update(new)
        u[order[i]] = None
    rec(0, 0)
    return count


for q in (2, 3, 4):
    P = q * q
    reps = {}
    for k in range(1, P):                  # multiplying c by a unit modulo q^2 changes k by a unit and keeps the lags
        reps.setdefault(gcd(k, P), []).append(k)
    agree = True
    for d, ks in reps.items():
        found = all_worlds(q, ks[0])
        predicted = sorted(e * q for e in divisors(q) if admissible(q, e, ks[0]) and (q, e) != (2, 2))
        agree = agree and sorted(found) == predicted
        out(f"  q = {q}, k in {ks}: sequences up to renaming by smallest lag {dict(sorted(found.items()))}; 2.8 predicts the lags {predicted}")
    out(f"  q = {q}: agreement for every k: {agree}")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Theorem 7.5
def moment(z, q):
    return sum(s * x for s, x in enumerate(z)) % q


def recurrence(pi, n, c):
    """0, m(0), ..., m(Q-2) for m(s+n) = sum c_i m(s+i), m = 0 ... 0 1 at the start; None if the period is not Q - 1."""
    Q = pi ** n
    m = [0] * (n - 1) + [1]
    first = tuple(m)
    while len(m) < Q - 1 + n:
        s = len(m) - n
        m.append(sum(ci * m[s + i] for i, ci in enumerate(c)) % pi)
        if len(m) < Q - 1 + n and tuple(m[-n:]) == first:
            return None
    return [0] + m[:Q - 1] if tuple(m[-n:]) == first else None


@lru_cache(maxsize=None)
def z_prime(pi, n):
    """Step 2, prime alphabet: the first primitive recurrence in lexicographic order."""
    for c in product(range(pi), repeat=n):
        if c[0]:
            z = recurrence(pi, n, c)
            if z:
                return z


def unfold(z, pi, a, step, shift=0):
    """Letters 0..pi^a - 1 read from z at the places s + shift + j*step, j < a."""
    P = len(z)
    return [sum(pi ** j * z[(s + shift + j * step) % P] for j in range(a)) for s in range(P)]


def crt(parts):
    """parts = [(sequence, modulus), ...] with coprime moduli and coprime periods."""
    P = 1
    for z, _ in parts:
        P *= len(z)
    res = [0] * P
    M = 1
    for z, m in parts:
        inv = pow(M, -1, m) if m > 1 else 0
        for s in range(P):
            res[s] += M * (((z[s % len(z)] - res[s]) * inv) % m)
        M *= m
    return res


def z_unit(q, n):
    """Step 2: a de Bruijn sequence of order n over Z_q whose moment is a unit."""
    return crt([(unfold(z_prime(pi, a * n), pi, a, n), pi ** a) for pi, a in factor(q)])


def normalized_sums(z, q):
    """y(s) = z(0) + ... + z(s-1) after multiplying z by a unit, so that the sum of y over a period is 1."""
    unit = pow(-moment(z, q), -1, q)
    y = [0]
    for x in z:
        y.append((y[-1] + unit * x) % q)
    assert y.pop() == 0 and sum(y) % q == 1
    return y


def partial_sums(order):
    s = [0]
    for a in order:
        s.append(s[-1] + a)
    return s


def two_walks(q):
    """Step 3: the closed walks T, T' for N = 3 and even q >= 4."""
    h = q // 2
    if h % 2 == 0:
        T2 = [x for a in range(3, q - 1, 2) for x in (0, a)] + [0, q - 1, 1, 1]
        orders, target = [list(range(h)), list(range(2, h))], 1
        pairs = [(0, i) for i in range(0, h, 2)] + [(1, i) for i in range(0, h - 2, 2)]
        walk = lambda A, B: [2 * x for x in A] + [h + 1 + 2 * x for x in B]
    else:
        T2 = [0] + [x for a in range(3, q, 2) for x in ((0, a, a) if a == h + 2 else (0, a))]
        orders, target = [list(range(1, h)), list(range(1, h))], (1 - h) // 2
        pairs = [(0, i) for i in range(0, h - 1, 2)] + [(1, i) for i in range(0, h - 1, 2)]
        walk = lambda A, B: [2 * x for x in A] + [1 + 2 * x for x in B]
    assert len(pairs) == h - 1
    total = lambda: sum(sum(partial_sums(o)) for o in orders)
    for j, i in pairs:
        if (total() - target) % h == 0:
            break
        before = total()
        o = orders[j]
        o[i], o[i + 1] = o[i + 1], o[i]
        assert total() == before + 1
    assert (total() - target) % h == 0
    return [x % q for x in walk(partial_sums(orders[0]), partial_sums(orders[1]))], T2


def walks(q, N):
    """The q closed walks of step 1."""
    if N == 3 and q % 2 == 0:
        return [[(x + 2 * i) % q for x in T] for T in two_walks(q) for i in range(q // 2)]
    y = normalized_sums(z_unit(q, N - 2), q)
    return [[(x + r) % q for x in y] for r in range(q)]


def attained_world(q, N):
    """Step 1: chi on Z_(q^N) with chi(c+p) = chi(c)+1, p = q^(N-1), read at the positions 0, q, ..., (N-1)q."""
    p, W = q ** (N - 1), walks(q, N)
    chi = [None] * (q * p)
    for r, w in enumerate(W):
        x = 0
        for s in range(p):                  # q rounds of length p/q
            chi[q * s + r] = x
            x = (x + w[s % len(w)]) % q
    return chi


out("\nPart 4 (7.5, step 2): de Bruijn sequences whose moment M(z) = sum s z(s) is a unit")
cnt = [0, 0, 0]
for pi in (2, 3, 5, 7, 11, 13):
    for n in range(1, 12):
        Q = pi ** n
        if Q < 3 or Q > 1100:
            continue
        for c in product(range(pi), repeat=n):
            if not c[0]:
                continue
            cnt[0] += 1
            z = recurrence(pi, n, c)
            if z is None:
                continue
            cnt[1] += 1
            assert all_different(z, range(n)) and sum(z) % pi == 0
            assert (1 - sum(c)) * moment(z, pi) % pi == 1
        cnt[2] += 1
out(f"  prime alphabets, all recurrences for {cnt[2]} pairs (pi, n) with 3 <= pi^n <= 1100: {cnt[0]} tried, {cnt[1]} of full period; "
    f"each of these gives a de Bruijn sequence with letter sum 0 and f(1) M(z) = 1 modulo pi")
cnt = 0
for q in range(4, 61):
    if len(factor(q)) == 1 and factor(q)[0][1] == 1:
        continue
    for n in range(1, 8):
        if q ** n > 5000 or (n == 1 and q % 2 == 0):
            continue
        z = z_unit(q, n)
        assert len(z) == q ** n and all_different(z, range(n)) and sum(z) % q == 0 and gcd(moment(z, q), q) == 1
        cnt += 1
out(f"  composite q <= 60, q^n <= 5000 (n = 1 only for odd q): {cnt} pairs (q, n), all de Bruijn with letter sum 0 and a unit as moment")
out(f"  time {time.time() - t0:.1f} s")

out("\nPart 5 (7.5, step 3): N = 3, even q, the closed walks T and T'")
for q in range(4, 201, 2):
    T, T2 = two_walks(q)
    assert len(T) == len(T2) == q and sum(T) % q == sum(T2) % q == 1
    assert len({(w[i] % 2, (w[(i + 1) % q] - w[i]) % q) for w in (T, T2) for i in range(q)}) == 2 * q
    if q <= 64:
        assert len({(w[i], w[(i + 1) % q]) for w in walks(q, 3) for i in range(q)}) == q * q
out("  every even q from 4 to 200: both walks have length q and letter sum 1 and together use each of the 2q types once; "
    "every exchange raises the sum by 1")
for q in (4, 6, 8, 10, 12):
    T, T2 = two_walks(q)
    out(f"  q = {q}: T = {' '.join(map(str, T))};  T' = {' '.join(map(str, T2))}")
out(f"  time {time.time() - t0:.1f} s")

out("\nPart 6 (7.5): worlds with p = q^(N-1) at the positions 0, q, ..., (N-1)q")
n = 0
for N in range(3, 14):
    for q in range(2, 65):
        if q ** (N - 1) > 4096 or (q, N) == (2, 3):
            continue
        chi = attained_world(q, N)
        assert len(chi) == q ** N and all_different(chi, [j * q for j in range(N)]) and smallest_lag(chi) == q ** (N - 1)
        n += 1
out(f"  every pair (q, N) with N >= 3 and q^(N-1) <= 4096 except (2, 3): {n} pairs; in every case the q^N tuples are all different "
    f"and the smallest self-determining lag is q^(N-1)")
out("  chi(0), ..., chi(p-1) for small cases (chi(c+p) = chi(c)+1 modulo q):")
for q, N in ((3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (2, 4), (3, 4), (4, 4), (2, 5), (3, 5), (2, 6), (2, 7)):
    chi = attained_world(q, N)
    out(f"    q = {q}, N = {N}, p = {q ** (N - 1)}: {''.join(map(str, chi[:q ** (N - 1)]))}")


def as_chain(u, positions):
    """The world as a Markov chain on the tuples; smallest positive round trip of every pair of parts by the support criterion."""
    P, N = len(u), len(positions)
    letters = {x: i for i, x in enumerate(sorted(set(u)))}
    Q = [tuple(letters[u[(c + th) % P]] for th in positions) for c in range(P)]
    states = product_states((len(letters),) * N)
    idx = {st: i for i, st in enumerate(states)}
    K = [[ZERO] * P for _ in range(P)]
    for c in range(P):
        K[idx[Q[c]]][idx[Q[(c + 1) % P]]] = ONE
    labs = [coord_lab(states, (i,)) for i in range(N)]
    S = supp_pow(K, P)
    off = {(i, j): [k for k in range(1, P + 1) if lossless_fn(K, labs[i], labs[j], k, S) is not None]
           for i in range(N) for j in range(N) if i != j}
    return irreducible(K), all(off.values()), sorted({min(k + l for k in off[i, j] for l in off[j, i]) for i, j in off if i < j})


for q, N in ((3, 3), (4, 3), (2, 4), (3, 4), (2, 5), (2, 6)):
    irr, hold, trips = as_chain(attained_world(q, N), [j * q for j in range(N)])
    out(f"  as a Markov chain, q = {q}, N = {N}: irreducible {irr}, every part holds every other {hold}, smallest positive round trips {trips} "
        f"(q^(N-1) = {q ** (N - 1)})")
out(f"  time {time.time() - t0:.1f} s")

out("\nPart 7 (7.5, remark): the twisted rotation R(x_1, ..., x_N) = (x_2, ..., x_N, x_1 + 1) on Z_q^N")
n = v = roots = 0
for q in range(2, 13):
    for N in range(2, 13):
        if q ** N > 5000:
            continue
        orbit_of, orbits = {}, []
        for x in product(range(q), repeat=N):
            if x in orbit_of:
                continue
            orb = [x]
            while True:
                y = orb[-1][1:] + ((orb[-1][0] + 1) % q,)
                if y == x:
                    break
                orb.append(y)
            for y in orb:
                orbit_of[y] = len(orbits)
            orbits.append(orb)
        n += 1
        equal = all(len(o) == q * N for o in orbits)
        rad = all(q % pi == 0 for pi, _ in factor(N))
        v += equal != rad
        if equal:
            g = len(orbits)
            assert g == q ** (N - 1) // N
            seq = [orbits[c % g][c // g] for c in range(q ** N)]      # K = one step along this list
            assert all(seq[(c + g) % len(seq)] == seq[c][1:] + ((seq[c][0] + 1) % q,) for c in range(len(seq)))
            u = [x[0] for x in seq]
            assert all(seq[c] == tuple(u[(c + i * g) % len(u)] for i in range(N)) for c in range(len(u)))
            assert smallest_lag(u) == q ** (N - 1)
            roots += 1
out(f"  {n} pairs (q, N) with q <= 12, 2 <= N <= 12, q^N <= 5000: all orbits have length qN exactly when every prime factor of N divides q "
    f"(violations: {v}); in these {roots} cases the root of R is a closed world with p = q^(N-1) at the positions 0, p/N, ..., (N-1)p/N")
out(f"  time {time.time() - t0:.1f} s")


# ------------------------------------------------------------------ Theorem 7.6
def mixed_orders(e, L, N):
    """kappa over Z_e and eps over Z_L of period e^N L^(N-2): words of length N and N-2 together all different, moment of eps a unit."""
    kap, eps = [], []
    for pi, t in factor(e * L):
        a = next(i for i in range(t, -1, -1) if e % pi ** i == 0)
        b = t - a
        z = z_prime(pi, b * (N - 2) + a * N)
        eps.append((unfold(z, pi, b, N - 2), pi ** b))
        kap.append((unfold(z, pi, a, N, b * (N - 2)), pi ** a))
    return crt(kap), crt(eps)


def world_with_lag(q, N, e):
    """u on Z_(q^N) with letters (kappa, chi) and p = e q^(N-1), read at the positions 0, L, ..., (N-1)L; 1 < e < q."""
    L, p = q // e, e * q ** (N - 1)
    R = p // L
    if N > 3 or L % 2 or e % 2 == 0:
        kap, eps = mixed_orders(e, L, N)
        assert len(kap) == len(eps) == R
        y = normalized_sums(eps, L)
        step = lambda r, s: y[s] + r
    else:
        E = e ** 3
        K = lyndon_de_bruijn(e, 3)
        kap = [K[s % E] for s in range(R)]
        t = 1 - (E + 1) // 2 * (L * (L - 1) // 2)

        def step(r, s):
            i, s0 = divmod(s, E)
            if s0 == E - 1:
                return i + r
            if s0 % 2 == 0:
                return i
            return r if s0 > 1 or i % 2 == 0 else (t - r if i == 1 else -r)
    u = [None] * (q ** N)
    for r in range(L):
        x = 0
        for s in range(R * L):
            u[L * s + r] = (kap[s % R], x)
            x = (x + step(r, s % R)) % L
    return u


out("\nPart 8 (7.6): worlds with p = e q^(N-1), 1 < e < q, at the positions 0, L, ..., (N-1)L, L = q/e")
n = arrays = 0
for N in range(3, 9):
    for q in range(4, 40):
        if q ** N > 40000:
            break
        for e in divisors(q)[1:-1]:
            u = world_with_lag(q, N, e)
            L = q // e
            assert all_different(u, [j * L for j in range(N)]) and smallest_lag(u) == e * q ** (N - 1)
            n += 1
            arrays += N == 3 and L % 2 == 0 and e % 2 == 1
out(f"  every triple (q, N, e) with N >= 3, q^N <= 40000: {n} triples, {arrays} of them with N = 3, L even, e odd; "
    f"in every case the tuples are all different and the smallest self-determining lag is e q^(N-1)")
irr, hold, trips = as_chain(world_with_lag(4, 3, 2), (0, 2, 4))
out(f"  as a Markov chain, q = 4, N = 3, e = 2: irreducible {irr}, every part holds every other {hold}, smallest positive round trips {trips} (e q^(N-1) = 32)")
# all closed worlds of three and four bits: sequences on Z_(2^N) read at N positions
for N in (3, 4):
    P = 2 ** N
    full = (1 << P) - 1
    found = {}
    for a in range(1 << P):
        if bin(a).count("1") != P // 2 or not a & 1:
            continue
        rot = [((a >> t) | (a << (P - t))) & full for t in range(P)]
        p = next(j for j in range(1, P + 1) if rot[j % P] in (a, a ^ full))
        ok = [t for t in range(1, P) if bin(a & rot[t]).count("1") == P // 4]
        for th in combinations(ok, N - 1):
            words = [a] + [rot[t] for t in th]
            if len({tuple(w >> c & 1 for w in words) for c in range(P)}) == P:
                L = P // p
                key = (p, all(t % L == 0 for t in th))
                found[key] = found.get(key, 0) + 1
    out(f"  all closed worlds of {N} bits (sequences with chi(0) = 1, position sets with 0): number by (smallest lag, all positions "
        f"divisible by L = 2^N/p): {dict(sorted(found.items()))}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
