# -*- coding: utf-8 -*-
"""Search that produced the witness sequences of Theorem 2.7(c), (d) in ../proofs.md.

A closed two-part world with q states per part, smallest self-determining lag p and offset k is a
sequence u on Z_(q^2) with u(c + p) = phi(u(c)) for a permutation phi whose cycles all have the
length q^2/p (2.7(a)), such that the q^2 pairs (u(c), u(c + k)) are pairwise different.  The search
chooses the first p letters by backtracking with a seeded random order of the letters and stops at
the first solution whose smallest self-determining lag is exactly p.

The sequences found are embedded in m7_after_verification.py and checked there without this code.
Run: python3 m7b_search_witnesses.py   (writes out_m7b_search_witnesses.txt)
"""
import sys, time, random
from wb import Out

sys.setrecursionlimit(10000)
out = Out("out_m7b_search_witnesses.txt")
t0 = time.time()


def lag_generator(u):
    P = len(u)
    for j in range(1, P + 1):
        m = {}
        if all(m.setdefault(u[c], u[(c + j) % P]) == u[(c + j) % P] for c in range(P)):
            return j
    return P


def search_exact(q, p, phi, k, limit=3000000, seed=0):
    rng = random.Random(seed)          # seed None: the letters are tried in their natural order
    P = q * q
    o = P // p
    pw = [list(range(q))]
    for _ in range(o):
        pw.append([phi[x] for x in pw[-1]])
    assert pw[o] == list(range(q)), "phi^(q^2/p) must be the identity"
    by = [[] for _ in range(p)]
    for c in range(P):
        i1, j1 = c % p, c // p
        c2 = (c + k) % P
        i2, j2 = c2 % p, c2 // p
        by[max(i1, i2)].append((i1, j1, i2, j2))
    u = [None] * p
    used = set()
    stat = dict(nodes=0, solutions=0, found=None)

    def rec(i):
        if i == p:
            stat['solutions'] += 1
            full = list(u)
            for c in range(p, P):
                full.append(phi[full[c - p]])
            if lag_generator(full) == p:
                stat['found'] = full
                return True
            return False
        vals = list(range(q))
        if seed is not None:
            rng.shuffle(vals)
        for v in vals:
            stat['nodes'] += 1
            if stat['nodes'] > limit:
                return False
            u[i] = v
            added = []
            ok = True
            for (i1, j1, i2, j2) in by[i]:
                code = pw[j1][u[i1]] * q + pw[j2][u[i2]]
                if code in used:
                    ok = False
                    break
                used.add(code)
                added.append(code)
            if ok and rec(i + 1):
                return True
            for code in added:
                used.discard(code)
        u[i] = None
        return False

    rec(0)
    return stat


out("Search for closed two-part worlds with a given lag p (Theorem 2.7(c), (d))")
out("=" * 78)
cases = [
    (6, 12, (1, 2, 0, 4, 5, 3), 3, 0),
    (6, 18, (1, 0, 3, 2, 5, 4), 1, 0),
    (8, 16, (1, 2, 3, 0, 5, 6, 7, 4), 8, 0),
    (8, 32, (1, 0, 3, 2, 5, 4, 7, 6), 2, None),
    (10, 50, (1, 0, 3, 2, 5, 4, 7, 6, 9, 8), 1, 0),
    # offsets that the congruence of 2.7(d) excludes: the search must find nothing
    (6, 18, (1, 0, 3, 2, 5, 4), 2, 0),
    (8, 32, (1, 0, 3, 2, 5, 4, 7, 6), 1, 0),
    (6, 12, (1, 2, 0, 4, 5, 3), 1, 0),
]
for q, p, phi, k, seed in cases:
    st = search_exact(q, p, phi, k, seed=seed)
    P = q * q
    if st['found']:
        full = st['found']
        ok = len({(full[c], full[(c + k) % P]) for c in range(P)}) == P
        out(f"  q = {q}, p = {p}, k = {k}: found {''.join(map(str, full))}; pairs all different: {ok}; "
            f"smallest self-determining lag {lag_generator(full)}; nodes {st['nodes']}; time {time.time() - t0:.1f} s")
    else:
        why = "search complete" if st['nodes'] <= 3000000 else "node limit reached"
        out(f"  q = {q}, p = {p}, k = {k}: no sequence with lag exactly p ({why}; solutions with a smaller lag seen: "
            f"{st['solutions']}; nodes {st['nodes']}); time {time.time() - t0:.1f} s")
out(f"\ntotal time {time.time() - t0:.1f} s")
out.save()
