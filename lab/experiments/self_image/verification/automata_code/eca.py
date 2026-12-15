
"""eca.py -- unabhaengige Pruefung des Berichts 'Klausel 4 in elementaren zellulaeren Automaten'.
Eigener Code (Claude, Pruefer), ohne Import des Berichtscodes.

Kette: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) unabhaengig. Zustand x in [0, 2^n), Bit i = Zelle i,
f(l,c,r) = Bit 4l+2c+r der Regelnummer, l = Zelle i-1, r = Zelle i+1 (Ring).
Block B = Zellen 0..m-1 (niedrige Bits), Rest E = Zellen m..n-1.
Stationaere Verteilung: eigene Rechnung ueber die Kette der Bilder A_t = F(X_t) mit dichter LU-Zerlegung
(LAPACK) und Nachiteration, pi = mu N. (Der Bericht nutzt GTH; hier ein anderes Verfahren.)
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.linalg import lu_factor, lu_solve

def rule_bits(rule):
    return np.array([(rule >> i) & 1 for i in range(8)], dtype=np.int64)

def refl(f):
    return sum(((f >> (4*l + 2*c + r)) & 1) << (4*r + 2*c + l) for l in (0, 1) for c in (0, 1) for r in (0, 1))

def comp(f):
    return sum((1 - ((f >> (4*(1-l) + 2*(1-c) + (1-r))) & 1)) << (4*l + 2*c + r)
               for l in (0, 1) for c in (0, 1) for r in (0, 1))

def reps88():
    return sorted({min(f, refl(f), comp(f), refl(comp(f))) for f in range(256)})

def fmap(rule, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    fb = rule_bits(rule)
    y = np.zeros(N, dtype=np.int64)
    for i in range(n):
        l = (x >> ((i - 1) % n)) & 1
        c = (x >> i) & 1
        r = (x >> ((i + 1) % n)) & 1
        y |= fb[4*l + 2*c + r] << i
    return y

def lam(rule):
    fb = rule_bits(rule)
    ll = sum(fb[4*0 + 2*c + r] != fb[4*1 + 2*c + r] for c in (0, 1) for r in (0, 1)) / 4
    lr = sum(fb[4*l + 2*c + 0] != fb[4*l + 2*c + 1] for l in (0, 1) for c in (0, 1)) / 4
    return ll, lr

def h2(p):
    p = np.asarray(p, float)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = -(p*np.log2(p) + (1-p)*np.log2(1-p))
    return np.where((p <= 0) | (p >= 1), 0.0, r)

def noise_apply(A, n, eps):
    """N @ A fuer A der Form (2^n,) oder (2^n, K); N = Kronecker-Produkt der 2x2-Kippmatrizen (symmetrisch)."""
    one = (A.ndim == 1)
    N = 1 << n
    A = A.reshape(N, -1)
    K = A.shape[1]
    a, b = 1.0 - eps, eps
    for i in range(n):
        A = A.reshape(N >> (i + 1), 2, (1 << i) * K)
        A0 = A[:, 0, :]; A1 = A[:, 1, :]
        B = np.empty_like(A)
        B[:, 0, :] = a*A0 + b*A1
        B[:, 1, :] = b*A0 + a*A1
        A = B
    A = A.reshape(N, K)
    return A[:, 0] if one else A

def push(V, F):
    """U[z] = sum_{x: F(x) = z} V[x]"""
    U = np.zeros_like(V)
    np.add.at(U, F, V)
    return U

def stationary(rule, n, eps, refine=2):
    N = 1 << n
    F = fmap(rule, n)
    img = np.unique(F)
    M = len(img)
    if M == N:          # F bijektiv: P doppelt stochastisch, pi gleichverteilt
        return np.full(N, 1.0 / N), M
    idx = -np.ones(N, dtype=np.int64); idx[img] = np.arange(M)
    C = np.zeros((N, M)); C[np.arange(N), idx[F]] = 1.0
    NC = noise_apply(C, n, eps); del C
    Q = NC[img].copy(); del NC          # Q(a, j) = P(F(a xor eta) = img[j])
    A = Q.T - np.eye(M); A[-1, :] = 1.0; del Q
    rhs = np.zeros(M); rhs[-1] = 1.0
    lu = lu_factor(A)
    mu = lu_solve(lu, rhs)
    for _ in range(refine):
        mu = mu + lu_solve(lu, rhs - A @ mu)
    mu = np.clip(mu, 0.0, None); mu /= mu.sum()
    full = np.zeros(N); full[img] = mu
    pi = noise_apply(full, n, eps)
    return pi / pi.sum(), M

def residual(pi, F, n, eps):
    t = noise_apply(push(pi, F), n, eps)
    return float(np.abs(t - pi).sum())

def H(p):
    p = p[p > 0]
    return float(-(p*np.log2(p)).sum())

def mi(J):
    J = J / J.sum()
    a = J.sum(1, keepdims=True); b = J.sum(0, keepdims=True)
    m = J > 0
    return float((J[m] * np.log2(J[m] / (a @ b)[m])).sum())

def onehot(idx, K):
    O = np.zeros((len(idx), K)); O[np.arange(len(idx)), idx] = 1.0
    return O

def back_stats(G, w, OB, Bidx):
    """G[x,b'] = P(B_{t+k}=b'|X_t=x); w Gewichtung von X_t. -> Rec, Self, World"""
    J = w[:, None] * G
    pbp = J.sum(0)
    JB = OB.T @ J                          # [b, b']
    pB = JB.sum(1)
    with np.errstate(divide='ignore', invalid='ignore'):
        m = J > 0
        Rec = float((J[m] * np.log2((G / pbp[None, :])[m])).sum())
        World = float((J[m] * np.log2((G * pB[Bidx][:, None] / JB[Bidx, :])[m])).sum())
    Self = mi(JB)
    return Rec, Self, World

def fwd_stats(V, OB, OE, Bidx):
    """V[y,b] = P(X_{t+k}=y, B_t=b). -> Pred, HX, PredSelf, PredWorld, PredE"""
    pX = V.sum(1); pBt = V.sum(0)
    HX = H(pX)
    JBpB = OB.T @ V                        # [b', b]
    pBp = JBpB.sum(1)
    with np.errstate(divide='ignore', invalid='ignore'):
        m = V > 0
        Pred = float((V[m] * np.log2((V / (pX[:, None] * pBt[None, :]))[m])).sum())
        PW = float((V[m] * np.log2((V * pBp[Bidx][:, None] / (JBpB[Bidx, :] * pX[:, None]))[m])).sum())
    PS = mi(JBpB)
    PE = mi(OE.T @ V)
    return Pred, HX, PS, PW, PE

COLS = ['rule', 'n', 'eps', 'm', 'ref', 'k', 'Rec', 'Self', 'World', 'Pred', 'HX', 'PredSelf', 'PredWorld', 'PredE']

def profile(rule, n, eps, pi, ms=(2, 3, 4), K=24):
    N = 1 << n
    F = fmap(rule, n)
    x = np.arange(N)
    u = np.full(N, 1.0 / N)
    rows = []
    for m in ms:
        M = 1 << m
        Bidx = x & (M - 1); Eidx = x >> m
        OB = onehot(Bidx, M); OE = onehot(Eidx, N >> m)
        G = OB.copy()
        Vs = {'pi': pi[:, None] * OB, 'u': u[:, None] * OB}
        for k in range(K + 1):
            if k > 0:
                G = noise_apply(G, n, eps)[F]
                for r in Vs:
                    Vs[r] = noise_apply(push(Vs[r], F), n, eps)
            for r, w in (('pi', pi), ('u', u)):
                rows.append([rule, n, eps, m, r, k, *back_stats(G, w, OB, Bidx), *fwd_stats(Vs[r], OB, OE, Bidx)])
    return rows
