"""Pruefer, 15.12.2026. (1) Pi_S nicht lumpbar schon mit 5 Zustaenden (gegen 'kleinstes gefundenes Beispiel: 6');
(2) Beispiel 1.3 mit 6 Zustaenden; (3) deterministische Zyklen: abgeschottete Faktoren = Restklassen, Fenster = Boegen;
(4) Wo liegt das globale Maximum des Eigenanteils (3 und 4 Bits)?"""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c6_sonstiges.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

h, q = Fr(1, 2), Fr(1, 4)

def check_example(name, K, lab, names):
    n = len(K)
    PiS = perspective_factor(K, lab, L=n + 3)
    Bis = bisimulation(K, lab)
    out(f"{name}: irreduzibel={is_irreducible(K)}, stochastisch={is_stochastic(K)}")
    out(f"  Pi_S = {[[names[i] for i in b] for b in PiS]}")
    out(f"  Bisimulation = {[[names[i] for i in b] for b in Bis]}")
    out(f"  Pi_S lumpbar: {lumpable(K, PiS)}; abgeschottet (Pi_S = P_sigma): {PiS == blocks_of(lab)}")
    return PiS

out("=== (1) Fuenf Zustaende: u, v -> a; x1, x2, y -> b ===")
names = ['u', 'v', 'x1', 'x2', 'y']
u, v, x1, x2, y = range(5)
K = [[Fr(0)] * 5 for _ in range(5)]
K[u][x1] = h; K[u][x2] = h
K[v][y] = Fr(1)
K[x1][x1] = h; K[x1][v] = h
K[x2][u] = Fr(1)
K[y][x1] = q; K[y][v] = q; K[y][u] = h
lab = ['a', 'a', 'b', 'b', 'b']
check_example("5-Zustands-Kern", K, lab, names)
same = all(word_laws(K, lab, u, L) == word_laws(K, lab, v, L) for L in range(1, 11))
out(f"  Gesetz von (Y_1..Y_L) aus u und aus v gleich fuer L = 1..10: {same}; K(u,{{y}}) = {K[u][y]}, K(v,{{y}}) = {K[v][y]}")

out("\n=== (2) Beispiel 1.3 (6 Zustaende) ===")
names6 = ['u', 'v', 'x1', 'x2', 'y', 'c']
u, v, x1, x2, y, c = range(6)
K = [[Fr(0)] * 6 for _ in range(6)]
K[u][x1] = h; K[u][x2] = h; K[v][y] = Fr(1); K[x1][c] = Fr(1); K[x2][u] = Fr(1); K[y][c] = h; K[y][u] = h; K[c][v] = Fr(1)
check_example("6-Zustands-Kern", K, ['a', 'a', 'b', 'b', 'b', 'c'], names6)

# ---------------------------------------------------------------- deterministische Zyklen
out("\n=== (3) Deterministische Zyklen ===")
def set_partitions(elems):
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

for n in range(3, 10):
    closed = mism = total = 0
    for P in set_partitions(list(range(n))):
        if not (2 <= len(P) <= n - 1):
            continue
        total += 1
        blk = {x: i for i, b in enumerate(P) for x in b}
        lump = all(len({blk[(x + 1) % n] for x in b}) == 1 for b in P)
        d = len(P)
        resid = (n % d == 0) and all(len({x % d for x in b}) == 1 for b in P)
        closed += lump
        mism += (lump != resid)
    Kc = [[Fr(int(j == (i + 1) % n)) for j in range(n)] for i in range(n)]
    wtot = wcl = wmis = 0
    for r in range(1, n):
        for A in combinations(range(n), r):
            A = list(A)
            B, G, Hm, T = window(Kc, A)
            cl = window_closed(Hm)
            entries = sum(1 for a in A if (a - 1) % n not in A)
            wtot += 1
            wcl += cl
            wmis += (cl != (entries == 1))
    out(f"n={n}: Faktoren mit 2..n-1 Fasern {total}, abgeschottet {closed}, Abweichung zu 'Restklassen mod d, d|n': {mism}; "
        f"Fenster {wtot}, abgeschottet {wcl}, Abweichung zu 'Bogen': {wmis}")

# ---------------------------------------------------------------- Lage des globalen Maximums
out("\n=== (4) Lage des globalen Maximums von e(S) ueber echte, nichtleere Koordinatenmengen ===")
def stat_np(K):
    n = K.shape[0]
    A = K.T - np.eye(n); A[-1] = 1
    b = np.zeros(n); b[-1] = 1
    return np.linalg.solve(A, b)
def H_np(p):
    p = p[p > 0]
    return -(p * np.log2(p)).sum()
def e_all(K, nb):
    pi = stat_np(K)
    J = pi[:, None] * K
    N = 1 << nb
    res = {}
    for r in range(1, nb):
        for S in combinations(range(nb), r):
            lab = np.array([sum(((x >> (nb - 1 - i)) & 1) << k for k, i in enumerate(S)) for x in range(N)])
            m = 1 << len(S)
            JYX = np.zeros((N, m))
            for yy in range(N):
                JYX[:, lab[yy]] += J[:, yy]
            JYY = np.zeros((m, m))
            for x in range(N):
                JYY[lab[x]] += JYX[x]
            IYX = H_np(JYX.sum(1)) + H_np(JYX.sum(0)) - H_np(JYX.ravel())
            IYY = H_np(JYY.sum(1)) + H_np(JYY.sum(0)) - H_np(JYY.ravel())
            res[S] = IYY / IYX if IYX > 1e-13 else -1
    return res
for nb, nk in ((3, 1000), (4, 300)):
    rng = np.random.default_rng(99 + nb)
    sizes = {}
    for _ in range(nk):
        N = 1 << nb
        P = rng.choice(np.arange(1, 8) / 8, size=(nb, N))
        K = np.ones((N, N))
        for x in range(N):
            for yy in range(N):
                for i in range(nb):
                    K[x, yy] *= P[i, x] if (yy >> (nb - 1 - i)) & 1 else 1 - P[i, x]
        es = e_all(K, nb)
        best = max(es, key=es.get)
        sizes[len(best)] = sizes.get(len(best), 0) + 1
    out(f"{nb} Bits, {nk} Zufallskerne (Klasse wie Verfasser): Groesse der Menge mit maximalem e: {dict(sorted(sizes.items()))}")

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
