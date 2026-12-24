"""Eigene Werkzeuge des Pruefers. Exakt: Kerne als ganzzahlige Matrizen M mit Nenner D
(K = M/D), stationaere Verteilung als Fraction, Null-/Funktionstests ueber ganze Zahlen.
Entropien: float64."""
import itertools, math
from fractions import Fraction as F
import numpy as np
TOL = 1e-9

def H(p):
    p = np.asarray(p, float).ravel(); p = p[p > 0]
    return float(-(p*np.log2(p)).sum())
def h2(x): return H([x, 1-x])
def Hax(J):                      # Entropie ueber die letzten zwei Achsen
    L = np.where(J > 0, J, 1.0); return -(J*np.log2(L)).sum(axis=(-1, -2))
def cmi(J, A, B, C=()):          # I(A;B|C), J Tafel, Achsenlisten
    A, B, C = tuple(A), tuple(B), tuple(C); al = range(J.ndim)
    m = lambda S: H(J.sum(axis=tuple(a for a in al if a not in S)))
    return m(A+C)+m(B+C)-m(A+B+C)-(m(C) if C else 0.0)

def solve(A, b):                 # Gauss in Fractions, A quadratisch, b Matrix
    n = len(A); M = [list(map(F, A[i]))+list(map(F, b[i])) for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        iv = 1/M[c][c]; M[c] = [v*iv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x-f*y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]
def stat(M, D):
    n = len(M)
    A = [[F(int(M[j][i]), D)-(1 if i == j else 0) for j in range(n)] for i in range(n)]
    A[-1] = [F(1)]*n; b = [[F(0)] for _ in range(n)]; b[-1] = [F(1)]
    return [r[0] for r in solve(A, b)]
def irreducible(M):
    n = len(M); R = (np.array(M) > 0) | np.eye(n, dtype=bool)
    for _ in range(max(1, math.ceil(math.log2(n)))): R = (R.astype(int)@R.astype(int)) > 0
    return bool(R.all())
def phase(M):
    n = len(M); d = {0: 0}; st = [0]; g = 0
    while st:
        x = st.pop()
        for z in np.nonzero(np.asarray(M[x]))[0]:
            z = int(z)
            if z not in d: d[z] = d[x]+1; st.append(z)
            else: g = math.gcd(g, d[x]+1-d[z])
    g = abs(g); return g, [d[x] % g for x in range(n)]
def partitions(n):
    def rec(i, lab, m):
        if i == n: yield tuple(lab); return
        for v in range(m+1): yield from rec(i+1, lab+[v], max(m, v+1))
    return [p for p in rec(0, [], 0) if max(p) >= 1]
def half_kernels(n):
    rows = []
    for i in range(n): r = [0]*n; r[i] = 2; rows.append(r)
    for i, j in itertools.combinations(range(n), 2): r = [0]*n; r[i] = r[j] = 1; rows.append(r)
    for c in itertools.product(rows, repeat=n):
        M = np.array(c, dtype=np.int64)
        if irreducible(M): yield M, 2
def ind(lab, m=None):
    lab = np.asarray(lab); m = m or lab.max()+1
    S = np.zeros((len(lab), m), dtype=np.int64); S[np.arange(len(lab)), lab] = 1; return S
def sealed(M, lab):              # exakte starke Lumpbarkeit
    R = np.asarray(M)@ind(lab); lab = np.asarray(lab)
    return all((R[lab == s] == R[lab == s][0]).all() for s in set(lab.tolist()))
def is_fun(a, b):                # b Funktion von a (Etikettenlisten)
    d = {}
    return all(d.setdefault(x, y) == y for x, y in zip(a, b))
def prod_kernel(states, step):
    """step(w) -> Liste (w', ganzzahliges Gewicht), Zeilensumme D fuer alle w."""
    ix = {w: i for i, w in enumerate(states)}; M = np.zeros((len(states),)*2, dtype=np.int64)
    for w in states:
        for z, p in step(w): M[ix[w], ix[z]] += p
    s = M.sum(1); assert (s == s[0]).all(); return M, int(s[0])
