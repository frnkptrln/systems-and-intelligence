# -*- coding: utf-8 -*-
"""Checks for section 6 of ../proofs.md: what two windows hold of each other; and 5.4(e).

Part A: all irreducible kernels with entries in {0, 1/2, 1} on 3 and 4 states, all ordered
        pairs of disjoint windows (a rest is allowed).
Part B: random sparse kernels on 5 and 6 states.
Part C: named examples with their numbers.
Part D: 5.4(e) on all kernels with entries in {0, 1/2, 1} on 4 states.
Run: python3 m4_windows.py   (writes out_m4_windows.txt)
"""
import sys, time, random, math
from fractions import Fraction as Fr
from wb import *

out = Out("out_m4_windows.txt")
t0 = time.time()


def backward_sources(K, a, A_other):
    """Independent of time reversal: the set of states b in A_other from which there is a path
    b -> x_1 -> ... -> x_j -> a (j >= 0) in the support graph with no x_i in A_other."""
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


def trace_kernel(K, U):
    """Trace kernel on the set U (sorted list) and the index map."""
    n = len(K)
    U = sorted(U)
    B = [x for x in range(n) if x not in U]
    if not B:
        return U, [[K[u][v] for v in U] for u in U]
    hitU = first_hit_from_outside(K, set(U))
    T = [[K[u][v] + sum((K[u][x] * hitU[x].get(v, 0) for x in B), ZERO) for v in U] for u in U]
    assert all(sum(r) == 1 for r in T)
    return U, T


def exit_law(T, U, A_from, A_to, a0):
    """Sojourn of the trace chain T in A_from started at a0: law of its last state (the exit state),
    exact: P(exit state = a) = [(I - T_11)^(-1)](a0, a) * T(a, A_to)."""
    idx = {u: i for i, u in enumerate(U)}
    A = sorted(A_from)
    m = len(A)
    # solve x (I - T_11) = e_{a0}  (row vector) -> occupation measure
    M = [[(1 if i == j else 0) - T[idx[A[j]]][idx[A[i]]] for j in range(m)] for i in range(m)]
    occ = solve(M, [ONE if a == a0 else ZERO for a in A])
    law = {}
    for i, a in enumerate(A):
        ex = sum((T[idx[a]][idx[b]] for b in A_to), ZERO)
        if occ[i] * ex:
            law[a] = occ[i] * ex
    assert sum(law.values()) == 1
    return law


def handover(K, A1, A2):
    """Exit states and the handover kernel of exit states, on the trace chain on A1 u A2.
    Returns E1, E2, M12 (b in E2 -> law of the exit state of the following A1-sojourn), M21."""
    U, T = trace_kernel(K, set(A1) | set(A2))
    idx = {u: i for i, u in enumerate(U)}
    def exits(A, B):
        return [a for a in sorted(A) if any(T[idx[a]][idx[b]] for b in B)]
    E1, E2 = exits(A1, A2), exits(A2, A1)
    def mk_kernel(Efrom, Ato, Aback):
        M = {}
        for b in Efrom:
            tot = sum((T[idx[b]][idx[a]] for a in Ato), ZERO)
            law = {}
            for a0 in Ato:
                p0 = T[idx[b]][idx[a0]] / tot
                if p0:
                    for a, p in exit_law(T, U, Ato, Aback, a0).items():
                        law[a] = law.get(a, 0) + p0 * p
            M[b] = law
        return M
    return E1, E2, mk_kernel(E2, A1, A2), mk_kernel(E1, A2, A1), U, T


def sojourn_determined(K, A_hold, A_other):
    """Covering windows only.  True if for every a in A_hold the whole last sojourn of the other
    window (the word of its states, including its length) is a function of a."""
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
            pa = [x for x in pred[y] if x in Ah]
            po = [x for x in pred[y] if x in Ao]
            if pa and po:
                return False
            if not po:
                break
            if len(po) != 1:
                return False
            y = po[0]
    return True


def analyse(K, pairs, c, examples=None, do_aug=True):
    n = len(K)
    pi = stationary(K)
    Kr = reverse_kernel(K, pi)
    assert all(sum(r) == 1 for r in Kr)
    hK = entropy_rate(K, pi)
    d, D = period(K)
    perm = mk.is_perm(K)
    cache = {}
    def rhit(A):
        if A not in cache:
            cache[A] = hitting(Kr, set(A))[0]
        return cache[A]
    augc = {}
    for (A1, A2) in pairs:
        c['pairs'] += 1
        rh12 = rhit(A2)      # reversed hitting of A2: image that window 1 holds of window 2's last visit
        rh21 = rhit(A1)
        if do_aug:
            if A2 not in augc:
                augc[A2] = last_visit_joint_augmented(K, A2, pi)
            Jaug = augc[A2]
            for a in A1:
                for b in A2:
                    if Jaug.get((a, b), 0) != pi[a] * rh12[a].get(b, 0):
                        c['v_reversal'] += 1
        # 6.1(c): lossless <=> unique source in the support graph
        ll12 = all(len(rh12[a]) == 1 for a in A1)
        ll21 = all(len(rh21[b]) == 1 for b in A2)
        crit12 = all(len(backward_sources(K, a, set(A2))) == 1 for a in A1)
        if ll12 != crit12:
            c['v_criterion'] += 1
        # supports of the reversed hitting distributions equal the backward sources
        for a in A1:
            if set(rh12[a]) != backward_sources(K, a, set(A2)):
                c['v_criterion'] += 1
        vals12 = {next(iter(rh12[a])) for a in A1} if ll12 else None
        vals21 = {next(iter(rh21[b])) for b in A2} if ll21 else None
        if ll12:
            c['oneway'] += 1
            if len(vals12) >= 2:
                c['oneway_nontriv'] += 1
                if hK > TOL:
                    c['oneway_nontriv_hpos'] += 1
                # the holder of a nontrivial lossless image is open: hitting distributions onto A1 not all equal
                h1 = first_hit_from_outside(K, set(A1))
                if len({tuple(sorted(v.items())) for v in h1.values()}) == 1:
                    c['v_holder_sealed'] += 1
        if ll12 and ll21:
            c['mutual'] += 1
            if hK > TOL:
                c['mutual_hpos'] += 1
            E1, E2, M12, M21, U, T = handover(K, A1, A2)
            if vals12 != set(E2) or vals21 != set(E1):
                c['v_values_exit'] += 1
            if len(E1) != len(E2):
                c['v_E'] += 1
            det = all(len(law) == 1 for law in M12.values()) and all(len(law) == 1 for law in M21.values())
            if not det:
                c['v_det'] += 1
            else:
                # single cycle of length 2p through all exit states
                nxt = {b: next(iter(M12[b])) for b in E2}
                nxt.update({a: next(iter(M21[a])) for a in E1})
                s = E1[0]
                cyc = [s]
                while nxt[cyc[-1]] != s:
                    cyc.append(nxt[cyc[-1]])
                    if len(cyc) > 2 * len(E1):
                        break
                if len(cyc) != len(E1) + len(E2):
                    c['v_cycle'] += 1
            # classes: beta constant along moves inside a window; one exit state per class
            idx = {u: i for i, u in enumerate(U)}
            for (A, rh, E) in ((A1, rh12, E1), (A2, rh21, E2)):
                cls = {}
                for a in A:
                    cls.setdefault(next(iter(rh[a])), []).append(a)
                for b, members in cls.items():
                    if sum(1 for a in members if a in E) != 1:
                        c['v_class'] += 1
                    for a in members:
                        for a2 in A:
                            if T[idx[a]][idx[a2]] and a2 not in members:
                                c['v_class'] += 1
            # under intervention: hitting distributions onto A1 from states of A2 are constant on classes
            # and have disjoint supports across classes
            h1 = first_hit_from_outside(K, set(A1))
            cls2 = {}
            for b in A2:
                cls2.setdefault(next(iter(rh21[b])), []).append(b)
            sup = []
            for members in cls2.values():
                laws = {tuple(sorted(h1[b].items())) for b in members}
                if len(laws) != 1:
                    c['v_do'] += 1
                sup.append(set(h1[members[0]]))
            for i in range(len(sup)):
                for j in range(i + 1, len(sup)):
                    if sup[i] & sup[j]:
                        c['v_do'] += 1
            if len(vals12) >= 2 and len(vals21) >= 2:
                c['mutual_nontriv'] += 1
                if hK > TOL:
                    c['mutual_nontriv_hpos'] += 1
                    if d == 1:
                        c['mutual_nontriv_hpos_aper'] += 1
                    if examples is not None and len(examples) < 3:
                        examples.append((K, A1, A2, hK))
        elif ll12 and len(vals12) >= 2:
            # one-way lossless with news: the exit state of window 2 is not determined by the previous one
            E1, E2, M12, M21, U, T = handover(K, A1, A2)
            # two-step kernel on E2: b -> exit of A1 -> exit of A2
            news = False
            for b in E2:
                law = {}
                for a, p in M12[b].items():
                    for b2, q in M21[a].items():
                        law[b2] = law.get(b2, 0) + p * q
                if len(law) > 1:
                    news = True
            if news:
                c['oneway_news'] += 1
        # 6.3: whole last sojourn, covering windows
        if len(A1) + len(A2) == n:
            c['covering'] += 1
            s12 = sojourn_determined(K, A1, A2)
            s21 = sojourn_determined(K, A2, A1)
            if s12 and not ll12:
                c['v_soj'] += 1
            if s12 and s21:
                c['soj_mutual'] += 1
                if not perm:
                    c['v_soj_h'] += 1
            if perm and not (s12 and s21):
                c['v_soj_perm'] += 1
            if s12 != s21:
                # exactly one of the two windows determines the other's whole last sojourn
                c['soj_exactly_one'] += 1
                if hK > TOL:
                    c['soj_exactly_one_hpos'] += 1
                if s12:
                    c['soj_w1_only'] += 1
            if not s12 and not s21:
                c['soj_neither'] += 1


KEYS = ['pairs', 'v_reversal', 'v_criterion', 'oneway', 'oneway_nontriv', 'oneway_nontriv_hpos', 'v_holder_sealed',
        'oneway_news', 'mutual', 'v_values_exit', 'v_E', 'v_det', 'v_cycle', 'v_class', 'v_do', 'mutual_nontriv',
        'mutual_nontriv_hpos', 'mutual_nontriv_hpos_aper', 'covering', 'v_soj', 'soj_mutual', 'v_soj_h',
        'v_soj_perm', 'soj_exactly_one', 'soj_exactly_one_hpos', 'soj_w1_only', 'soj_neither', 'mutual_hpos']


def report(title, c):
    out(title)
    out(f"  pairs (kernel, ordered pair of disjoint windows): {c['pairs']}")
    out(f"  6.1(a) time reversal against the augmented chain (exact): violations {c['v_reversal']}")
    out(f"  6.1(b) lossless <=> unique source in the support graph; supports = sources: violations {c['v_criterion']}")
    out(f"  window 1 holds the last visit of window 2 losslessly: {c['oneway']}; with at least two values: {c['oneway_nontriv']} "
        f"(with h(K) > 0: {c['oneway_nontriv_hpos']}); 6.1(c) holder sealed although the image has two values: {c['v_holder_sealed']}")
    out(f"  6.1(d) one-way lossless, two values, not mutual, exit states of the held window not deterministic (news): {c['oneway_news']}")
    out(f"  6.2(a)-(d) mutually lossless: {c['mutual']} (with h(K) > 0: {c['mutual_hpos']}); "
        f"values of the image != exit states: {c['v_values_exit']}; |E1| != |E2|: {c['v_E']}; "
        f"handover of exit states not deterministic: {c['v_det']}; not a single cycle: {c['v_cycle']}; "
        f"class structure violated: {c['v_class']}; under intervention (hitting laws on classes): {c['v_do']}")
    out(f"  6.2(e) mutually lossless with at least two values each: {c['mutual_nontriv']}; with h(K) > 0: {c['mutual_nontriv_hpos']}; "
        f"of these aperiodic: {c['mutual_nontriv_hpos_aper']}")
    out(f"  6.3(b) covering pairs: {c['covering']}; whole last sojourn determined both ways: {c['soj_mutual']}, of these with "
        f"K not a permutation: {c['v_soj_h']}; permutation kernels without it: {c['v_soj_perm']}; "
        f"sojourn determined but last visit not: {c['v_soj']}; exactly one of the two windows determines it: "
        f"{c['soj_exactly_one']} ordered pairs (all with h(K) > 0: {c['soj_exactly_one'] == c['soj_exactly_one_hpos']}; "
        f"window 1 and not window 2: {c['soj_w1_only']}); neither: {c['soj_neither']}")


out("Checks for section 6 (windows)")
out("=" * 78)
ex4 = []
for n in (3, 4):
    c = {k: 0 for k in KEYS}
    pairs = windows_pairs(n)
    nk = 0
    for K in grid_kernels(n, 2):
        nk += 1
        analyse(K, pairs, c, ex4 if n == 4 else None)
    report(f"\nPart A, n = {n}: {nk} kernels with entries in {{0, 1/2, 1}}, {len(pairs)} ordered window pairs each", c)
    out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part B
rng = random.Random(5)
for n, ntr, cover in ((5, 1500, False), (6, 600, True)):
    c = {k: 0 for k in KEYS}
    pairs = windows_pairs(n, cover_only=cover)
    nk = 0
    while nk < ntr:
        K = [[ZERO] * n for _ in range(n)]
        for x in range(n):
            deg = rng.choice((1, 1, 2, 2, 3))
            tg = rng.sample(range(n), deg)
            w = [rng.choice((1, 1, 2)) for _ in tg]
            for y, wy in zip(tg, w):
                K[x][y] = Fr(wy, sum(w))
        if not irreducible(K):
            continue
        nk += 1
        analyse(K, pairs, c, None, do_aug=(n == 5 and nk <= 300))
    report(f"\nPart B, n = {n}: {nk} random sparse kernels (out-degree 1 to 3, weights 1 or 2), "
           f"{len(pairs)} ordered window pairs each" + (" (covering only)" if cover else "")
           + ("; time reversal checked against the augmented chain on the first 300 kernels" if n == 5 else "; augmented chain not run"), c)
    out(f"  time {time.time() - t0:.1f} s")

# constructed mutual examples with larger classes: random lazy/interior dynamics around a handover cycle
c = {k: 0 for k in KEYS}
made = 0
for trial in range(300):
    p = rng.choice((2, 3))
    # classes: for each exit state one class with 1 to 3 states; the exit state is the first of its class
    classes = []
    side = []
    n = 0
    for j in range(2 * p):
        size = rng.choice((1, 2, 3))
        classes.append(list(range(n, n + size)))
        side.append(j % 2)
        n += size
    if n > 9:
        continue
    K = [[ZERO] * n for _ in range(n)]
    for j, cl in enumerate(classes):
        nxt = classes[(j + 1) % (2 * p)]
        for x in cl:
            tg = {}
            for y in cl:                      # moves inside the class (including holding)
                if rng.random() < 0.6:
                    tg[y] = rng.choice((1, 2))
            if x == cl[0]:                    # the exit state hands over to random entry states of the next class
                for y in nxt:
                    if rng.random() < 0.7:
                        tg[y] = rng.choice((1, 2))
                if not any(y in nxt for y in tg):
                    tg[nxt[0]] = 1
            elif not tg:
                tg[cl[0]] = 1
            tot = sum(tg.values())
            for y, w in tg.items():
                K[x][y] = Fr(w, tot)
    if not irreducible(K):
        continue
    made += 1
    A1 = tuple(x for j, cl in enumerate(classes) if side[j] == 0 for x in cl)
    A2 = tuple(x for j, cl in enumerate(classes) if side[j] == 1 for x in cl)
    analyse(K, [(A1, A2)], c, None, do_aug=True)
report(f"\nPart B2: {made} constructed kernels (handover cycle of 2p exit states, p = 2 or 3, classes of 1 to 3 states, "
       f"random moves inside the classes, random entry states), the two windows covering", c)
out(f"  time {time.time() - t0:.1f} s")

# ------------------------------------------------------------------ Part C: examples
out("\nPart C: examples")


def window_numbers(name, K, A1, A2, names=None):
    n = len(K)
    pi = stationary(K)
    Kr = reverse_kernel(K, pi)
    hK = entropy_rate(K, pi)
    d, D = period(K)
    rh12 = hitting(Kr, set(A2))[0]
    rh21 = hitting(Kr, set(A1))[0]
    piA1 = sum(pi[a] for a in A1)
    piA2 = sum(pi[b] for b in A2)
    loss12 = math.fsum(float(pi[a] / piA1) * H(rh12[a].values()) for a in A1)
    loss21 = math.fsum(float(pi[b] / piA2) * H(rh21[b].values()) for b in A2)
    # entropy of the last visit of the other, seen at a stationary visit
    m12 = {}
    for a in A1:
        for b, p in rh12[a].items():
            m12[b] = m12.get(b, 0) + pi[a] / piA1 * p
    m21 = {}
    for b in A2:
        for a, p in rh21[b].items():
            m21[a] = m21.get(a, 0) + pi[b] / piA2 * p
    W1 = mk.window(K, A1, pi)
    W2 = mk.window(K, A2, pi)
    hT1 = math.fsum(float(W1['piA'][i]) * H(W1['T'][i]) for i in range(len(A1)))
    hT2 = math.fsum(float(W2['piA'][i]) * H(W2['T'][i]) for i in range(len(A2)))
    nm = (lambda x: names[x]) if names else str
    out(f"  {name}")
    out(f"    pi = {[str(p) for p in pi]}, period {d}, h(K) = {f(hK)} bit, h(T_A1) = {f(hT1)}, h(T_A2) = {f(hT2)}")
    out(f"    image of window 2's last visit in window 1: " + ", ".join(
        f"{nm(a)}: {{{', '.join(nm(b) + ': ' + str(p) for b, p in rh12[a].items())}}}" for a in A1))
    out(f"    image of window 1's last visit in window 2: " + ", ".join(
        f"{nm(b)}: {{{', '.join(nm(a) + ': ' + str(p) for a, p in rh21[b].items())}}}" for b in A2))
    out(f"    loss H(last visit of 2 | state of 1) = {f(loss12)} bit of H = {f(H(m12.values()))}; "
        f"loss H(last visit of 1 | state of 2) = {f(loss21)} bit of H = {f(H(m21.values()))}")
    E1, E2, M12, M21, U, T = handover(K, A1, A2)
    out(f"    exit states E1 = {[nm(a) for a in E1]}, E2 = {[nm(b) for b in E2]}; handover of exit states: "
        + "; ".join(f"{nm(b)} -> {{{', '.join(nm(a) + ': ' + str(p) for a, p in M12[b].items())}}}" for b in E2) + "; "
        + "; ".join(f"{nm(a)} -> {{{', '.join(nm(b) + ': ' + str(p) for b, p in M21[a].items())}}}" for a in E1))
    if len(A1) + len(A2) == n:
        out(f"    whole last sojourn of the other determined: window 1: {sojourn_determined(K, A1, A2)}, "
            f"window 2: {sojourn_determined(K, A2, A1)}")
    h1 = first_hit_from_outside(K, set(A1))
    out(f"    under intervention, hitting laws onto window 1 from the states of window 2: "
        + ", ".join(f"{nm(b)}: {{{', '.join(nm(a) + ': ' + str(p) for a, p in h1[b].items())}}}" for b in A2))


nm4 = ['a1', 'b1', 'a2', 'b2']
# order of states: a1, b1, a2, b2 ; cycle a1 -> b1 -> a2 -> b2 -> a1
def lazy_cycle(hold):
    K = [[ZERO] * 4 for _ in range(4)]
    for x in range(4):
        K[x][x] = hold[x]
        K[x][(x + 1) % 4] = 1 - hold[x]
    return K

window_numbers("deterministic 4-cycle a1 -> b1 -> a2 -> b2 -> a1, windows {a1,a2}, {b1,b2}",
               lazy_cycle([ZERO] * 4), (0, 2), (1, 3), nm4)
window_numbers("4-cycle with one lazy state (a1 stays with 1/2)",
               lazy_cycle([HALF, ZERO, ZERO, ZERO]), (0, 2), (1, 3), nm4)
window_numbers("lazy 4-cycle, every state stays with 1/2 (the kernel of G 2.3, example 2)",
               lazy_cycle([HALF] * 4), (0, 2), (1, 3), nm4)

# five states: interior randomness in window 1.  states: a1, c, a2, b1, b2
#   b2 -> a1 or c (1/2 each); c -> a1 or c (1/2 each); a1 -> b1 or c (1/2 each); b1 -> a2; a2 -> b2
nm5 = ['a1', 'c', 'a2', 'b1', 'b2']
K5 = [[ZERO] * 5 for _ in range(5)]
K5[4][0] = HALF; K5[4][1] = HALF
K5[1][0] = HALF; K5[1][1] = HALF
K5[0][3] = HALF; K5[0][1] = HALF
K5[3][2] = ONE
K5[2][4] = ONE
window_numbers("five states, window 1 = {a1, c, a2} with a random walk on {a1, c}, window 2 = {b1, b2}",
               K5, (0, 1, 2), (3, 4), nm5)

# one-way lossless with news: states a1, a2, b1, b2 ; a_i -> b1 or b2 (1/2 each), b_i -> a_i
Kn = [[ZERO, ZERO, HALF, HALF], [ZERO, ZERO, HALF, HALF], [ONE, ZERO, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO]]
window_numbers("one-way image with news: a_i -> b1 or b2 (1/2 each), b_i -> a_i; windows {a1,a2}, {b1,b2}",
               Kn, (0, 1), (2, 3), ['a1', 'a2', 'b1', 'b2'])

# with a rest: sojourn words determined, randomness only in the rest.  a1 -> b1 -> a2 -> b2 -> r -> a1, r lazy
Kr5 = [[ZERO] * 5 for _ in range(5)]
Kr5[0][1] = ONE; Kr5[1][2] = ONE; Kr5[2][3] = ONE; Kr5[3][4] = ONE; Kr5[4][4] = HALF; Kr5[4][0] = HALF
window_numbers("with a rest: a1 -> b1 -> a2 -> b2 -> r -> a1, r stays with 1/2; windows {a1,a2}, {b1,b2}",
               Kr5, (0, 2), (1, 3), ['a1', 'b1', 'a2', 'b2', 'r'])

# a duration that is read off: a1 -> a1 or b1 (1/2 each), b1 -> a2 -> c -> b2 -> a1.  states: a1, b1, a2, c, b2
Ku = [[ZERO] * 5 for _ in range(5)]
Ku[0][0] = HALF; Ku[0][1] = HALF; Ku[1][2] = ONE; Ku[2][3] = ONE; Ku[3][4] = ONE; Ku[4][0] = ONE
window_numbers("a duration that is read off: a1 -> a1 or b1 (1/2 each), b1 -> a2 -> c -> b2 -> a1; windows {a1,a2}, {b1,c,b2}",
               Ku, (0, 2), (1, 3, 4), ['a1', 'b1', 'a2', 'c', 'b2'])

out("\n  examples found by the enumeration on 4 states (mutually lossless, two values each, h(K) > 0):")
for (K, A1, A2, hK) in ex4:
    out(f"    K = {[[str(v) for v in r] for r in K]}, A1 = {A1}, A2 = {A2}, h(K) = {f(hK)}")

# ------------------------------------------------------------------ Part D: 5.4(e)
out("\nPart D: 5.4(e), the inside of a visit is screened by its last state")
cD = dict(checks=0, viol=0)
from itertools import combinations as _comb
for K in grid_kernels(4, 2):
    pi = stationary(K)
    for size in (1, 2, 3):
        for A2 in _comb(range(4), size):
            for b in A2:
                if not any(K[b][y] for y in range(4) if y not in A2):
                    continue
                # law of (X_{t-2}, X_{t-1}, X_{t+1}, X_{t+2}) given X_t = b and X_{t+1} not in A2 (unnormalized)
                J = {}
                for x2 in range(4):
                    for x1 in range(4):
                        w = pi[x2] * K[x2][x1] * K[x1][b]
                        if not w:
                            continue
                        for y1 in range(4):
                            if y1 in A2 or not K[b][y1]:
                                continue
                            for y2 in range(4):
                                if K[y1][y2]:
                                    J[(x2, x1, y1, y2)] = w * K[b][y1] * K[y1][y2]
                tot = sum(J.values())
                J = {k: v / tot for k, v in J.items()}
                cD['checks'] += 1
                if not cond_indep(J, (0, 1), (2, 3)):
                    cD['viol'] += 1
out(f"  all kernels with entries in {{0, 1/2, 1}} on 4 states, all windows A2 and exit states b: given X_t = b and "
    f"X_(t+1) not in A2, (X_(t-2), X_(t-1)) and (X_(t+1), X_(t+2)) are independent (exact): {cD['checks']} checks, violations {cD['viol']}")

out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
