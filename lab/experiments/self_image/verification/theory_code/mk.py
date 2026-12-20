# -*- coding: utf-8 -*-
"""Eigene Werkzeuge des Pruefers fuer die Saetze zu Klausel 4 (lab/experiments/self_image/proofs/proofs.md).

Unabhaengig geschrieben; lib.py und lib4.py der Autoren werden nicht importiert.
Konventionen:
- Zustaende 0..n-1, K[x][y] = P(X_{t+1}=y | X_t=x), exakte Brueche (fractions.Fraction).
- Verteilungen als dict {Tupel: Bruch}. Entropien in bit als float (math.fsum);
  Vergleiche mit Toleranz TOL = 1e-9 bit. Null- und Funktionstests exakt mit Bruechen.
- Ein Faktor ist eine Etikettenliste lab (lab[x] = sigma(x), Werte 0..|Sigma|-1).
"""
from fractions import Fraction as Fr
from itertools import product, combinations
import math

TOL = 1e-9
ZERO, ONE, HALF = Fr(0), Fr(1), Fr(1, 2)


# ------------------------------------------------------------------ Entropie
def H(ps):
    acc = []
    for p in ps:
        if p:
            f = float(p)
            acc.append(-f * math.log2(f))
    return math.fsum(acc)


def h2(p):
    return H([p, 1 - p])


def marg(J, idx):
    m = {}
    for k, p in J.items():
        kk = tuple(k[i] for i in idx)
        m[kk] = m.get(kk, 0) + p
    return m


def Hm(J, idx):
    return H(marg(J, idx).values())


def MI(J, a, b):
    return Hm(J, a) + Hm(J, b) - Hm(J, a + b)


def CMI(J, a, b, c=()):
    if not c:
        return MI(J, a, b)
    return Hm(J, a + c) + Hm(J, b + c) - Hm(J, a + b + c) - Hm(J, c)


def cond_indep(J, a, b, c=()):
    """Exakt: a unabhaengig von b gegeben c (alle Werte, auch Nullen)."""
    pabc = marg(J, a + b + c)
    pac = marg(J, a + c)
    pbc = marg(J, b + c)
    pc = marg(J, c)
    la, lb = len(a), len(b)
    Av, Bv = {}, {}
    for k in pac:
        Av.setdefault(k[la:], []).append(k[:la])
    for k in pbc:
        Bv.setdefault(k[lb:], []).append(k[:lb])
    for cc, pcv in pc.items():
        for av in Av.get(cc, ()):
            for bv in Bv.get(cc, ()):
                if pabc.get(av + bv + cc, 0) * pcv != pac[av + cc] * pbc[bv + cc]:
                    return False
    return True


def is_fn(J, src, dst):
    """Exakt: Komponenten dst sind f.s. Funktion der Komponenten src."""
    seen = {}
    for k, p in J.items():
        if p:
            a = tuple(k[i] for i in src)
            b = tuple(k[i] for i in dst)
            if seen.setdefault(a, b) != b:
                return False
    return True


# ------------------------------------------------------------------ Lineare Algebra (exakt)
def solve(M, b):
    n = len(M)
    A = [[Fr(v) for v in row] + [Fr(bi)] for row, bi in zip(M, b)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [vr - f * vc for vr, vc in zip(A[r], A[col])]
    return [A[r][n] for r in range(n)]


def stationary(K):
    n = len(K)
    M = [[Fr(K[i][j]) - (1 if i == j else 0) for i in range(n)] for j in range(n)]
    M[n - 1] = [ONE] * n
    pi = solve(M, [ZERO] * (n - 1) + [ONE])
    for j in range(n):
        assert sum(pi[i] * K[i][j] for i in range(n)) == pi[j]
    return pi


def matmul(A, B):
    n, m, kk = len(A), len(B[0]), len(B)
    return [[sum((A[i][l] * B[l][j] for l in range(kk) if A[i][l] and B[l][j]), ZERO)
             for j in range(m)] for i in range(n)]


def matpow(K, k):
    n = len(K)
    R = [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for _ in range(k):
        R = matmul(R, K)
    return R


def irreducible(K):
    n = len(K)
    adj = [[j for j in range(n) if K[i][j]] for i in range(n)]
    radj = [[] for _ in range(n)]
    for i in range(n):
        for j in adj[i]:
            radj[j].append(i)

    def reach(adjl):
        seen = {0}
        st = [0]
        while st:
            u = st.pop()
            for v in adjl[u]:
                if v not in seen:
                    seen.add(v)
                    st.append(v)
        return len(seen) == n

    return reach(adj) and reach(radj)


def is_stochastic(K):
    return all(sum(r) == 1 and min(r) >= 0 for r in K)


# ------------------------------------------------------------------ Kerne, Faktoren
def compositions(d, n):
    if n == 1:
        yield (d,)
        return
    for i in range(d + 1):
        for rest in compositions(d - i, n - 1):
            yield (i,) + rest


def grid_rows(n, d):
    return [tuple(Fr(c, d) for c in comp) for comp in compositions(d, n)]


def grid_kernels(n, d):
    """Alle irreduziblen Kerne mit Eintraegen in {0, 1/d, ..., 1}."""
    rows = grid_rows(n, d)
    for K in product(rows, repeat=n):
        if irreducible(K):
            yield [list(r) for r in K]


def label_partitions(n, kmin=1, kmax=None):
    """Partitionen von range(n) als Etikettentupel (restricted growth strings)."""
    kmax = n if kmax is None else kmax
    out = []

    def rec(i, lab, mx):
        if i == n:
            if kmin <= mx + 1 <= kmax:
                out.append(tuple(lab))
            return
        for l in range(mx + 2):
            lab.append(l)
            rec(i + 1, lab, max(mx, l))
            lab.pop()

    rec(0, [], -1)
    return out


def nl(lab):
    return max(lab) + 1


def finer_eq(P, Q):
    """Partition P (Etiketten) feiner oder gleich Q: P-Klassen liegen in Q-Klassen."""
    m = {}
    for p, q in zip(P, Q):
        if m.setdefault(p, q) != q:
            return False
    return True


def label_mass(K, x, lab, k):
    m = [ZERO] * k
    for z, p in enumerate(K[x]):
        if p:
            m[lab[z]] += p
    return m


def closed(K, lab):
    """Abgeschottet = stark lumpbar: K(w, F_s') auf jeder Faser konstant."""
    k = nl(lab)
    ref = {}
    for x in range(len(K)):
        r = tuple(label_mass(K, x, lab, k))
        if ref.setdefault(lab[x], r) != r:
            return False
    return True


def rows_const_on_fibers(K, lab):
    ref = {}
    for x, row in enumerate(K):
        if ref.setdefault(lab[x], tuple(row)) != tuple(row):
            return False
    return True


def entropy_rate(K, pi):
    return math.fsum(float(pi[x]) * H(K[x]) for x in range(len(K)))


def label_dist(pi, lab):
    d = {}
    for x, p in enumerate(pi):
        d[lab[x]] = d.get(lab[x], 0) + p
    return d


def HXgY(pi, lab):
    """H(X|Y) = H(pi) - H(sigma_* pi)."""
    return H(pi) - H(label_dist(pi, lab).values())


def is_perm(K):
    return all(sum(1 for v in r if v) == 1 for r in K)


# ------------------------------------------------------------------ Produktraeume
def kernel_from_step(states, step):
    idx = {s: i for i, s in enumerate(states)}
    K = [[ZERO] * len(states) for _ in states]
    for s in states:
        for t, p in step(s).items():
            K[idx[s]][idx[t]] += Fr(p)
    assert is_stochastic(K)
    return K


def coord_lab(states, coords):
    vals = {}
    return [vals.setdefault(tuple(s[i] for i in coords), len(vals)) for s in states]


# ------------------------------------------------------------------ Faktor-Groessen unter pi
def joint_lag(K, lab, pi, lag, P=None):
    """(Y_t, X_t, Y_{t+lag}) unter pi."""
    n = len(K)
    if P is None:
        P = matpow(K, abs(lag))
    J = {}
    if lag >= 0:
        for x in range(n):
            for z in range(n):
                p = pi[x] * P[x][z]
                if p:
                    key = (lab[x], x, lab[z])
                    J[key] = J.get(key, 0) + p
    else:
        for z in range(n):          # z = X_{t+lag}
            for x in range(n):      # x = X_t
                p = pi[z] * P[z][x]
                if p:
                    key = (lab[x], x, lab[z])
                    J[key] = J.get(key, 0) + p
    return J


def joint_step(K, lab, pi):
    """(Y_0, X_0, Y_1, X_1) unter pi."""
    n = len(K)
    J = {}
    for x in range(n):
        for z in range(n):
            p = pi[x] * K[x][z]
            if p:
                J[(lab[x], x, lab[z], z)] = p
    return J


def step_measures(K, lab, pi):
    J = joint_step(K, lab, pi)
    d = {}
    d['HX'] = Hm(J, (1,))
    d['HY'] = Hm(J, (0,))
    d['HXgY'] = d['HX'] - d['HY']
    d['IX1X0'] = MI(J, (3,), (1,))
    d['IX1Y0'] = MI(J, (3,), (0,))
    d['IY1X0'] = MI(J, (2,), (1,))
    d['IY1Y0'] = MI(J, (2,), (0,))
    d['Z'] = CMI(J, (2,), (1,), (0,))
    d['L'] = CMI(J, (3,), (1,), (0,))
    d['R'] = CMI(J, (3,), (1,), (0, 2))
    d['e'] = d['IY1Y0'] / d['IY1X0'] if d['IY1X0'] > TOL else None
    d['q'] = d['IX1Y0'] / d['IX1X0'] if d['IX1X0'] > TOL else None
    d['Z0'] = cond_indep(J, (2,), (1,), (0,))
    d['L0'] = cond_indep(J, (3,), (1,), (0,))
    d['R0'] = cond_indep(J, (3,), (1,), (0, 2))
    d['q0'] = cond_indep(J, (3,), (0,))
    d['own0'] = cond_indep(J, (2,), (0,))
    d['X0fnX1Y0'] = is_fn(J, (3, 0), (1,))
    d['J'] = J
    return d


def e_perp(K, labS, labE, pi):
    """Eigenanteil mit Produktreferenz: Y_0 ~ pi_Y, E_0 ~ pi_E unabhaengig, dann K."""
    n = len(K)
    pY, pE = {}, {}
    for x in range(n):
        pY[labS[x]] = pY.get(labS[x], 0) + pi[x]
        pE[labE[x]] = pE.get(labE[x], 0) + pi[x]
    k = nl(labS)
    J = {}
    for x in range(n):
        w = pY[labS[x]] * pE[labE[x]]
        for s, ms in enumerate(label_mass(K, x, labS, k)):
            if ms:
                J[(labS[x], labE[x], s)] = J.get((labS[x], labE[x], s), 0) + w * ms
    Iself = MI(J, (2,), (0,))
    Iall = MI(J, (2,), (0, 1))
    return (Iself / Iall if Iall > TOL else None), Iself, Iall, CMI(J, (2,), (1,), (0,)), J


# ------------------------------------------------------------------ Fenster
def window(K, A, pi):
    """Spurkern, Treffverteilungen, pi_A; alles exakt."""
    n = len(K)
    A = list(A)
    B = [x for x in range(n) if x not in A]
    nb = len(B)
    hit = {}
    if nb:
        M = [[(1 if i == j else 0) - K[B[i]][B[j]] for j in range(nb)] for i in range(nb)]
        cols = [solve(M, [K[x][a] for x in B]) for a in A]
        hit = {B[i]: [cols[j][i] for j in range(len(A))] for i in range(nb)}
    T = [[K[a][a2] + sum((K[a][x] * hit[x][j] for x in B), ZERO) for j, a2 in enumerate(A)] for a in A]
    piA_tot = sum((pi[a] for a in A), ZERO)
    piA = [pi[a] / piA_tot for a in A]
    return dict(A=A, B=B, hit=hit, T=T, piA=piA, piA_tot=piA_tot)


def path_entropy_dp(K, A, B):
    """H(W | X_0 = a) fuer a in A, W = Rueckkehrwort; nur aus der Definition
    H = E[-log P(W)] und der Linearitaet (Gleichungssystem auf B), ohne Kac-Formel.
    float-Rechnung."""
    import numpy as np
    c = {x: H(K[x]) for x in range(len(K))}
    nb = len(B)
    if nb:
        M = np.array([[(1.0 if i == j else 0.0) - float(K[B[i]][B[j]]) for j in range(nb)] for i in range(nb)])
        v = np.linalg.solve(M, np.array([c[x] for x in B]))
        vB = {B[i]: v[i] for i in range(nb)}
    else:
        vB = {}
    return {a: c[a] + math.fsum(float(K[a][y]) * vB[y] for y in B) for a in A}


def b_acyclic(K, B):
    Bs = set(B)
    color = {}

    def dfs(u):
        color[u] = 1
        for v in B:
            if K[u][v]:
                if color.get(v) == 1:
                    return False
                if color.get(v) is None and not dfs(v):
                    return False
        color[u] = 2
        return True

    for u in B:
        if color.get(u) is None and not dfs(u):
            return False
    return True


def return_words(K, A, a, maxlen=None):
    """Alle Rueckkehrwoerter ab a (B kreisfrei): {(Exkursion, Z_1): P} exakt."""
    Aset = set(A)
    res = {}
    st = [((), a, ONE)]
    while st:
        path, x, p = st.pop()
        for y in range(len(K)):
            q = K[x][y]
            if not q:
                continue
            if y in Aset:
                res[(path, y)] = res.get((path, y), 0) + p * q
            else:
                if y in path:
                    raise ValueError("Kreis in B")
                st.append((path + (y,), y, p * q))
    return res


def do_joint(K, W, pi):
    """(Z_0, N_0, X, Z_1) unter dem Eingriffsmass der Notiz: X ~ pi_B unabhaengig, Z_1 ~ h_X."""
    A, B, hit, piA = W['A'], W['B'], W['hit'], W['piA']
    piB_tot = sum((pi[x] for x in B), ZERO)
    J = {}
    for ia, a in enumerate(A):
        kA = sum((K[a][y] for y in A), ZERO)
        kB = 1 - kA
        if kA:
            for jb, a2 in enumerate(A):
                if K[a][a2]:
                    J[(a, 0, -1, a2)] = J.get((a, 0, -1, a2), 0) + piA[ia] * K[a][a2]
        if kB:
            for x in B:
                wx = pi[x] / piB_tot
                for jb, a2 in enumerate(A):
                    if hit[x][jb]:
                        key = (a, 1, x, a2)
                        J[key] = J.get(key, 0) + piA[ia] * kB * wx * hit[x][jb]
    assert sum(J.values()) == 1
    return J


def hit_joint(W, pi):
    """(X, Z) mit X ~ pi_B, Z ~ h_X: Delta = I(X;Z)."""
    B, A, hit = W['B'], W['A'], W['hit']
    piB_tot = sum((pi[x] for x in B), ZERO)
    J = {}
    for x in B:
        for j, a in enumerate(A):
            if hit[x][j]:
                J[(x, a)] = pi[x] / piB_tot * hit[x][j]
    return J


class Out:
    def __init__(self, path):
        self.path = path
        self.lines = []

    def __call__(self, *a):
        s = " ".join(str(v) for v in a)
        print(s)
        self.lines.append(s)

    def save(self):
        with open(self.path, "w") as f:
            f.write("\n".join(self.lines) + "\n")


def f(x, d=6):
    if x is None:
        return "–"
    return f"{x:.{d}g}"
