"""Pruefer, 15.12.2026. Satz 9 der Notiz (7.2/7.3): Tabelle e(S) gegen c; Maximum-Kriterium auf 3 Bits
(Beispiele, eigene Stichproben in mehreren Kernklassen, '298 bzw. 281 von 300'); Gegenbeispiel zu
'mehrdeutig gerade dort, wo Abschottung exakt ist'."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c5_schnitt.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

# ---------------------------------------------------------------- Tabelle e(S) gegen c
out("=== Tabelle e(S) gegen c: P(s'=1|s,e) = 1/4 + s/2 + c(2e-1)/8, e' = e mit 3/4 (bedingt unabhaengig) ===")
labS = [w >> 1 for w in range(4)]   # Zustand w = 2 s + e
for c in (Fr(0), Fr(1, 1000), Fr(1, 100), Fr(1, 10), Fr(1, 4), Fr(1, 2), Fr(1)):
    K = [[Fr(0)] * 4 for _ in range(4)]
    for s in (0, 1):
        for e in (0, 1):
            p1 = Fr(1, 4) + Fr(s, 2) + c * (2 * e - 1) / 8
            for s2 in (0, 1):
                for e2 in (0, 1):
                    K[2 * s + e][2 * s2 + e2] = (p1 if s2 else 1 - p1) * (Fr(3, 4) if e2 == e else Fr(1, 4))
    pi = stationary(K)
    IYY, IYX = factor_mi(K, labS, pi)
    out(f"c={str(c):>6}: e(S) = {mp.nstr(IYY / IYX, 10)}  Pi_S = {perspective_factor(K, labS, 5)}  B = {bisimulation(K, labS)}")

# ---------------------------------------------------------------- Maximum-Kriterium
SUBSETS = [S for r in (1, 2) for S in combinations(range(3), r)]


def nbrs(S):
    res = []
    for j in range(3):
        T = tuple(sorted(set(S) ^ {j}))
        if 0 < len(T) < 3:
            res.append(T)
    return res


def bit(x, i):
    return (x >> (2 - i)) & 1


def product_kernel(P):
    """P[i][x] = P(b_i' = 1 | x), Bits bedingt unabhaengig; float64."""
    K = np.ones((8, 8))
    for x in range(8):
        for y in range(8):
            for i in range(3):
                K[x, y] *= P[i][x] if bit(y, i) else 1 - P[i][x]
    return K


def stat_np(K):
    n = K.shape[0]
    A = K.T - np.eye(n)
    A[-1] = 1
    b = np.zeros(n)
    b[-1] = 1
    return np.linalg.solve(A, b)


def H_np(p):
    p = p[p > 0]
    return -(p * np.log2(p)).sum()


def e_subsets(K):
    pi = stat_np(K)
    J = pi[:, None] * K   # P(X0 = x, X1 = y)
    es = {}
    for S in SUBSETS:
        lab = np.array([sum(bit(x, i) << k for k, i in enumerate(S)) for x in range(8)])
        m = 1 << len(S)
        JYX = np.zeros((8, m))
        for y in range(8):
            JYX[:, lab[y]] += J[:, y]
        JYY = np.zeros((m, m))
        for x in range(8):
            JYY[lab[x]] += JYX[x]
        IYX = H_np(JYX.sum(1)) + H_np(JYX.sum(0)) - H_np(JYX.ravel())
        IYY = H_np(JYY.sum(1)) + H_np(JYY.sum(0)) - H_np(JYY.ravel())
        es[S] = IYY / IYX if IYX > 1e-13 else None
    return es


def analyse(es, tol=1e-10):
    strict = [S for S in SUBSETS if es[S] is not None and all(es[T] is not None and es[S] > es[T] + tol for T in nbrs(S))]
    incompatible = any(set(S) & set(T) and not (set(S) <= set(T) or set(T) <= set(S)) for S, T in combinations(strict, 2))
    good = [v for v in es.values() if v is not None]
    mx = max(good)
    unique = sum(1 for v in good if abs(v - mx) < tol) == 1
    allpairs = all(S in strict for S in SUBSETS if len(S) == 2)
    return strict, incompatible, unique, allpairs


def fmt(es):
    return {''.join(str(i + 1) for i in S): (round(v, 5) if v is not None else None) for S, v in es.items()}


out("\n=== Beispiele aus 7.3 ===")
def noisy(f, eps):
    return lambda x: 1 - eps if f(x) else eps
n18 = 1 / 8
exA = [[noisy(lambda x: bit(x, 1), n18)(x) for x in range(8)],
       [noisy(lambda x: bit(x, 0) ^ bit(x, 2), n18)(x) for x in range(8)],
       [noisy(lambda x: bit(x, 1), n18)(x) for x in range(8)]]
exB = [exA[0], exA[1], [noisy(lambda x: bit(x, 1), 1 / 4)(x) for x in range(8)]]
exC = [[noisy(lambda x: bit(x, 1), n18)(x) for x in range(8)]] * 3
for name, P in (("(a) symmetrisch", exA), ("(b) Symmetrie gebrochen", exB), ("(c) b2 autonom, b1 und b3 von b2 getrieben", exC)):
    es = e_subsets(product_kernel(P))
    strict, inc, uni, allp = analyse(es)
    out(f"{name}: e = {fmt(es)}; strikte lokale Maxima = {[''.join(str(i+1) for i in S) for S in strict]}; "
        f"unvertraeglich = {inc}; globales Maximum eindeutig = {uni}")

out("\n=== Gegenbeispiel: exakte Abschottung mit eindeutigem globalem Maximum ===")
P = [[(1 + bit(x, 0) + 2 * bit(x, 1) + 4 * bit(x, 2)) / 9 for x in range(8)],
     [noisy(lambda x: bit(x, 1), n18)(x) for x in range(8)],
     [(1 + 4 * bit(x, 0) + 2 * bit(x, 1) + bit(x, 2)) / 9 for x in range(8)]]
es = e_subsets(product_kernel(P))
strict, inc, uni, allp = analyse(es)
out(f"b2 autonom (Rauschen 1/8), b1' und b3' haengen von allen drei Bits ab: e = {fmt(es)}; "
    f"globales Maximum eindeutig = {uni} (bei {{2}}, e = 1)")
# exakte Kontrolle der Abschottung von {2}, {1,2}, {2,3} mit Bruechen
PF = [[Fr(1 + bit(x, 0) + 2 * bit(x, 1) + 4 * bit(x, 2), 9) for x in range(8)],
      [Fr(7, 8) if bit(x, 1) else Fr(1, 8) for x in range(8)],
      [Fr(1 + 4 * bit(x, 0) + 2 * bit(x, 1) + bit(x, 2), 9) for x in range(8)]]
KF = [[Fr(1)] * 8 for _ in range(8)]
for x in range(8):
    for y in range(8):
        v = Fr(1)
        for i in range(3):
            v *= PF[i][x] if bit(y, i) else 1 - PF[i][x]
        KF[x][y] = v
for S in [(1,), (0, 1), (1, 2), (0, 2)]:
    lab = [tuple(bit(x, i) for i in S) for x in range(8)]
    out(f"  exakt: {''.join(str(i+1) for i in S)} abgeschottet (lumpbar) = {lumpable(KF, blocks_of(lab))}")

out("\n=== Stichproben: 300 Kerne je Lauf ===")
def run_class(name, gen, seeds):
    rows = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        c = dict(ge2=0, inc=0, uni=0, allpairs=0, none_strict=0)
        for _ in range(300):
            K = gen(rng)
            es = e_subsets(K)
            strict, inc, uni, allp = analyse(es)
            c['ge2'] += len(strict) >= 2
            c['inc'] += inc
            c['uni'] += uni
            c['allpairs'] += allp
            c['none_strict'] += len(strict) == 0
        rows.append(c)
    keys = rows[0].keys()
    summ = {k: (min(r[k] for r in rows), round(sum(r[k] for r in rows) / len(rows), 1), max(r[k] for r in rows)) for k in keys}
    out(f"{name}: {len(seeds)} Laeufe zu 300; (min, Mittel, max): {summ}")
    return rows

vals = np.arange(1, 8) / 8
gA = lambda rng: product_kernel([[rng.choice(vals) for _ in range(8)] for _ in range(3)])
gB = lambda rng: product_kernel([[rng.uniform(0, 1) for _ in range(8)] for _ in range(3)])
def gC(rng):
    return rng.dirichlet(np.ones(8), size=8)
def gD(rng):
    K = rng.dirichlet(np.ones(8) * 0.3, size=8)
    return K
t0 = time.time()
run_class("A: Bits bedingt unabhaengig, P(b_i'=1|x) gleichverteilt aus {1/8..7/8} (wie Verfasser)", gA, range(10))
run_class("B: Bits bedingt unabhaengig, P(b_i'=1|x) ~ U(0,1)", gB, range(100, 110))
run_class("C: allgemeine Kerne auf 8 Zustaenden, Zeilen ~ Dirichlet(1,...,1)", gC, range(200, 210))
run_class("D: allgemeine Kerne, Zeilen ~ Dirichlet(0.3,...,0.3) (duenner)", gD, range(300, 310))
out(f"({time.time()-t0:.1f} s)")
out("ge2: >= 2 strikte lokale Maxima; inc: zwei davon ueberlappen ohne Inklusion; uni: globales Maximum eindeutig;"
    " allpairs: alle drei Paare strikte lokale Maxima; Nachbarn ohne leere Menge und ohne das Ganze (wie Verfasser).")

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
