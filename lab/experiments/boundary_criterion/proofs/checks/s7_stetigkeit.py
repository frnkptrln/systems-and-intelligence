# -*- coding: utf-8 -*-
"""S7 Kein scharfer Uebergang im Endlichen; Maximum-Kriterium.

(1) Familie K_eps: Tuer-Kapazitaet springt bei eps = 0 (unstetig), C_h, Delta, D, e_do, F_A stetig.
(2) e(S) an der iid-Menge: Grenzwert haengt von der Richtung ab.
(3) Familie mit e(S) von 1 bis weit unter 1: Pi_S und Bisimulation konstant fuer c > 0, Sprung nur bei c = 0.
(4) Maximum-Kriterium auf 3 Bits: unvertraegliche lokale Maxima, Gleichstaende bei e = 1; Zufallssuche.

Ausgabe: out_s7_stetigkeit.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s7_stetigkeit.txt"))

# ------------------------------------------------------------------ (1) Tuer-Kapazitaet unstetig
out("=== S7 (1): K_eps; a1=0, a2=1 (Fenster A), x=2, y=3 ===")
out("a1 -> a2, x je 1/2; a2 -> a1, x je 1/2; x -> a2 (eps), y (1-eps); y -> a1 (1)")
A = [0, 1]
for eps in (HALF, Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10 ** 6), ZERO):
    K = [[ZERO, HALF, HALF, ZERO], [HALF, ZERO, HALF, ZERO], [ZERO, eps, ZERO, 1 - eps], [ONE, ZERO, ZERO, ZERO]]
    assert is_stochastic(K) and is_irreducible(K)
    pi = stationary(K)
    B, G, Hm = hitting(K, A)
    Wd = list(doors(K, A).values())
    cd = capacity(Wd)
    ch = capacity(Hm)
    M = window_measures(K, A, pi)
    hK = entropy_rate(K, pi)
    T = trace_kernel(K, A)
    piA = pi[0] + pi[1]
    hT = mp.fsum(to_mpf(pi[a] / piA) * H(T[i]) for i, a in enumerate(A))
    FA = hK / to_mpf(piA) - hT
    out(f"eps={str(eps):>9}: abgeschottet={window_closed(K, A)!s:5} C_door in [{fstr(cd[0], 6)}, {fstr(cd[1], 6)}]  "
        f"C_h in [{fstr(ch[0], 6)}, {fstr(ch[1], 6)}]  Delta={fstr(M['Delta'], 6)}  D={fstr(M['D'], 6)}  "
        f"e_do={fstr(M['e_do'], 6)}  F_A={fstr(FA, 8)}  pi={[str(v) for v in pi]}")

# ------------------------------------------------------------------ (2) Richtungsabhaengigkeit
out("\n=== S7 (2): e(S) nahe der iid-Menge; Zustand (s,e); P(s'=1|s,e) = 1/2 + alpha(s-1/2) + beta(e-1/2); e' ~ Bern(1/2) ===")
lab = [0, 0, 1, 1]
for (ka, kb) in ((1, 1), (1, 2), (2, 1)):
    vals = []
    for t in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10000)):
        al, be = ka * t, kb * t
        K = [[ZERO] * 4 for _ in range(4)]
        for s in (0, 1):
            for e in (0, 1):
                p1 = HALF + al * (s - HALF) + be * (e - HALF)
                for s2 in (0, 1):
                    for e2 in (0, 1):
                        K[2 * s + e][2 * s2 + e2] = (p1 if s2 else 1 - p1) * HALF
        num, den, cmi = eigenanteil_factor(K, lab)
        vals.append(fstr(num / den, 8))
    out(f"(alpha, beta) = t*({ka},{kb}), t = 1/10 .. 1/10000: e = {vals}  (Grenzwert {ka}^2/({ka}^2+{kb}^2) = {Fr(ka*ka, ka*ka+kb*kb)})")

# ------------------------------------------------------------------ (3) stetiger Durchgang ohne Strukturwechsel
out("\n=== S7 (3): Familie c in [0,1]: P(s'=1|s,e) = 1/4 + s/2 + c(2e-1)/8; e behaelt seinen Wert mit 3/4 ===")
for c in (ZERO, Fr(1, 1000), Fr(1, 100), Fr(1, 10), Fr(1, 4), HALF, ONE):
    K = [[ZERO] * 4 for _ in range(4)]
    for s in (0, 1):
        for e in (0, 1):
            p1 = Fr(1, 4) + Fr(s, 2) + c * (2 * e - 1) / 8
            for s2 in (0, 1):
                for e2 in (0, 1):
                    K[2 * s + e][2 * s2 + e2] = (p1 if s2 else 1 - p1) * (Fr(3, 4) if e2 == e else Fr(1, 4))
    num, den, cmi = eigenanteil_factor(K, lab)
    P = blocks_of(lab)
    out(f"c={str(c):>6}: e={fstr(num/den, 10)}  I(Y1;X0|Y0)={fstr(cmi, 6)}  Pi_S={perspective_factor(K, lab)}  "
        f"Bisim={bisimulation(K, P)}  lumpbar={is_lumpable(K, P)}")

# ------------------------------------------------------------------ (4) Maximum-Kriterium auf 3 Bits
out("\n=== S7 (4): Maximum-Kriterium ueber Koordinatenteilmengen von {1,2,3} ===")


def bit(x, i):
    return (x >> (2 - i)) & 1  # i = 0,1,2 fuer b1,b2,b3


def kernel_from_probs(p):
    """p(i, x) = P(b_i' = 1 | x); Bits bedingt unabhaengig."""
    K = [[ONE] * 8 for _ in range(8)]
    for x in range(8):
        for y in range(8):
            v = ONE
            for i in range(3):
                q = p(i, x)
                v *= q if bit(y, i) else 1 - q
            K[x][y] = v
    return K


SUBSETS = [S for r in (1, 2) for S in combinations(range(3), r)]


def e_subset(K, S, pi):
    labs = [sum(bit(x, i) << k for k, i in enumerate(S)) for x in range(8)]
    num, den, cmi = eigenanteil_factor(K, labs, pi)
    return num / den if den > EPS else None


def analyse(K):
    pi = stationary(K)
    es = {S: e_subset(K, S, pi) for S in SUBSETS}

    def nbrs(S):
        res = []
        for j in range(3):
            if j in S:
                T = tuple(sorted(set(S) - {j}))
                if T:
                    res.append(T)
            else:
                T = tuple(sorted(set(S) | {j}))
                if len(T) < 3:
                    res.append(T)
        return res

    strict = [S for S in SUBSETS if es[S] is not None and all(es[T] is not None and es[S] > es[T] + EPS for T in nbrs(S))]
    weak = [S for S in SUBSETS if es[S] is not None and all(es[T] is not None and es[S] >= es[T] - EPS for T in nbrs(S))]
    return es, strict, weak


def incompatible(L):
    return any(set(S) & set(T) and not (set(S) <= set(T) or set(T) <= set(S)) for S, T in combinations(L, 2))


def show(name, p):
    K = kernel_from_probs(p)
    assert is_stochastic(K) and is_irreducible(K)
    es, strict, weak = analyse(K)
    out(f"--- {name}")
    out("  e:", {''.join(str(i + 1) for i in S): fstr(v, 8) for S, v in es.items()}, "| e(Ganzes) = 1")
    out("  strikte lokale Maxima:", [''.join(str(i + 1) for i in S) for S in strict],
        "| schwache:", [''.join(str(i + 1) for i in S) for S in weak],
        "| unvertraeglich (strikt):", incompatible(strict))


n1, n2, n3 = Fr(1, 8), Fr(1, 8), Fr(1, 8)
show("(a) b1'=b2+n1, b2'=b1+b3+n2, b3'=b2+n3 (mod 2), Rauschen je 1/8",
     lambda i, x: [(lambda v: 1 - n1 if v else n1)(bit(x, 1)),
                   (lambda v: 1 - n2 if v else n2)(bit(x, 0) ^ bit(x, 2)),
                   (lambda v: 1 - n3 if v else n3)(bit(x, 1))][i])
show("(b) wie (a), aber Rauschen n1 = 1/8, n3 = 1/4 (Symmetrie gebrochen)",
     lambda i, x: [(lambda v: 1 - Fr(1, 8) if v else Fr(1, 8))(bit(x, 1)),
                   (lambda v: 1 - n2 if v else n2)(bit(x, 0) ^ bit(x, 2)),
                   (lambda v: 1 - Fr(1, 4) if v else Fr(1, 4))(bit(x, 1))][i])
show("(c) b2'=b2+n2 autonom, b1'=b2+n1, b3'=b2+n3: Gleichstand bei e = 1",
     lambda i, x: [(lambda v: 1 - n1 if v else n1)(bit(x, 1)),
                   (lambda v: 1 - n2 if v else n2)(bit(x, 1)),
                   (lambda v: 1 - n3 if v else n3)(bit(x, 1))][i])

rng = random.Random(31)
vals = [Fr(k, 8) for k in range(1, 8)]
t0 = time.time()
st = dict(kernels=0, ge2_strict=0, incompatible_strict=0, unique_global=0, no_strict=0)
for _ in range(300):
    table = [[rng.choice(vals) for _ in range(8)] for _ in range(3)]
    K = kernel_from_probs(lambda i, x: table[i][x])
    es, strict, weak = analyse(K)
    st['kernels'] += 1
    st['ge2_strict'] += len(strict) >= 2
    st['incompatible_strict'] += incompatible(strict)
    st['no_strict'] += len(strict) == 0
    good = [v for v in es.values() if v is not None]
    mxv = max(good)
    st['unique_global'] += sum(1 for v in good if abs(v - mxv) < EPS) == 1
out(f"\nZufallssuche (300 Kerne, Bits bedingt unabhaengig, P(b_i'=1|x) in {{1/8..7/8}}): {st}; {time.time()-t0:.1f} s")
out.save()
