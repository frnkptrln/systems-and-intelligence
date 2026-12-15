"""Pruefer: ECA mit unabhaengigem Zell-Rauschen auf dem Ring, eigene Implementierung
(nicht markov.c / noise_info.py).

X_{t+1} = F(X_t) xor eta, eta_i iid Bernoulli(eps).
Stationaere Verteilung: dichte Uebergangsmatrix (n <= 10) und eigenes GTH-Verfahren;
Kontrolle: Residuum ||pi P - pi||_1 und Vergleich mit Loesung des linearen Gleichungssystems.
Block Y = Zellen [0,k), Fenster W = Zellen [-1, k] (k+2 Zellen), Y' = Block zur Zeit t+1.
I(Y';X) = I(Y';W), L = I(Y';W|Y), e = I(Y';Y)/I(Y';W).
A = beide Randzellen des Blocks sind Wandspalten, bescheinigt durch ein (bewiesenes) Wandwort,
das ganz im Block liegt.
"""
import numpy as np

def popcount(a):
    a = a.astype(np.int64)
    c = np.zeros_like(a)
    while np.any(a):
        c += a & 1
        a >>= 1
    return c

def ring_F(rule, n):
    S = 1 << n
    st = np.arange(S)
    bits = (st[:, None] >> np.arange(n)) & 1
    l = np.roll(bits, 1, axis=1)   # l[:, i] = Zelle i-1
    r = np.roll(bits, -1, axis=1)  # r[:, i] = Zelle i+1
    tab = np.array([(rule >> i) & 1 for i in range(8)])
    Fb = tab[4 * l + 2 * bits + r]
    return (Fb << np.arange(n)).sum(1)

def trans_matrix(rule, n, eps):
    S = 1 << n
    Fx = ring_F(rule, n)
    d = popcount(Fx[:, None] ^ np.arange(S)[None, :])
    return (eps ** d) * ((1 - eps) ** (n - d))

def gth(P):
    A = P.astype(np.float64).copy()
    N = A.shape[0]
    for k in range(N - 1, 0, -1):
        s = A[k, :k].sum()
        A[:k, k] /= s
        A[:k, :k] += np.outer(A[:k, k], A[k, :k])
    pi = np.zeros(N); pi[0] = 1.0
    for j in range(1, N):
        pi[j] = pi[:j] @ A[:j, j]
    return pi / pi.sum()

def stationary(rule, n, eps):
    P = trans_matrix(rule, n, eps)
    pi = gth(P)
    res = np.abs(pi @ P - pi).sum()
    # Kontrolle per linearem Gleichungssystem
    S = P.shape[0]
    M = (P.T - np.eye(S)); M[-1, :] = 1.0
    b = np.zeros(S); b[-1] = 1.0
    try:
        pi2 = np.linalg.solve(M, b); dev = np.abs(pi2 - pi).sum()
    except Exception:
        dev = np.nan
    return pi, res, dev

def H(p):
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())

def block_info(rule, n, eps, k, pi, wall_pairs=None):
    """Gibt dict mit I(Y';W), I(Y';Y), L, e, P(A), L|A, L|notA."""
    S = 1 << n
    st = np.arange(S)
    cells = [(c % n) for c in range(-1, k + 1)]  # Fenster: n-1, 0, ..., k
    wcode = np.zeros(S, dtype=np.int64)
    for j, c in enumerate(cells):
        wcode |= ((st >> c) & 1) << j
    m = k + 2
    pW = np.bincount(wcode, weights=pi, minlength=1 << m)
    tab = np.array([(rule >> i) & 1 for i in range(8)])
    # P(Y'|W): fuer jedes w: Bitvektor f(w) im Block
    wv = np.arange(1 << m)
    wb = (wv[:, None] >> np.arange(m)) & 1  # (2^m, m), Spalte j = Zelle cells[j]
    fy = np.zeros(1 << m, dtype=np.int64)
    for i in range(k):  # Blockzelle i ist Fensterindex i+1
        v = tab[4 * wb[:, i] + 2 * wb[:, i + 1] + wb[:, i + 2]]
        fy |= v << i
    yv = np.arange(1 << k)
    d = popcount(fy[:, None] ^ yv[None, :])
    PYpW = (eps ** d) * ((1 - eps) ** (k - d))          # (2^m, 2^k)
    joint = pW[:, None] * PYpW                            # P(w, y')
    pYp = joint.sum(0)
    ycode = (wv >> 1) & ((1 << k) - 1)                     # Blockzustand y aus w
    pY = np.bincount(ycode, weights=pW, minlength=1 << k)
    jointYYp = np.zeros((1 << k, 1 << k))
    np.add.at(jointYYp, ycode, joint)
    HYp = H(pYp)
    HYp_W = float(sum(pW[w] * H(PYpW[w]) for w in range(1 << m) if pW[w] > 0))
    HYp_Y = float(sum(pY[y] * H(jointYYp[y] / pY[y]) for y in range(1 << k) if pY[y] > 0))
    I_W = HYp - HYp_W
    I_Y = HYp - HYp_Y
    Lk = I_W - I_Y
    e = I_Y / I_W if I_W > 0.01 else np.nan
    out = dict(rule=rule, n=n, eps=eps, k=k, I_YpW=I_W, I_YpY=I_Y, L=Lk, e=e, H_Yp=HYp)
    # bedingt auf A
    if wall_pairs is not None:
        def in_A(y):
            ys = ''.join(str((y >> i) & 1) for i in range(k))
            cov = set()
            for (w, p) in wall_pairs:
                mlen = len(w)
                for s0 in range(0, k - mlen + 1):
                    if ys[s0:s0 + mlen] == w:
                        cov.add(s0 + p)
            return (0 in cov) and ((k - 1) in cov)
        Aset = [y for y in range(1 << k) if in_A(y)]
        PA = float(sum(pY[y] for y in Aset))
        # I(Y';W|Y=y) je y
        Ly = np.zeros(1 << k)
        for y in range(1 << k):
            if pY[y] <= 0: continue
            ws = np.nonzero((ycode == y) & (pW > 0))[0]
            pw_y = pW[ws] / pY[y]
            pyp_y = jointYYp[y] / pY[y]
            val = 0.0
            for w, q in zip(ws, pw_y):
                pr = PYpW[w]
                mask = pr > 0
                val += q * float((pr[mask] * np.log2(pr[mask] / pyp_y[mask])).sum())
            Ly[y] = val
        LA = float(sum(pY[y] * Ly[y] for y in Aset) / PA) if PA > 0 else np.nan
        notA = [y for y in range(1 << k) if y not in Aset]
        PnA = 1 - PA
        LnA = float(sum(pY[y] * Ly[y] for y in notA) / PnA) if PnA > 0 else np.nan
        out.update(P_A=PA, L_given_A=LA, L_given_notA=LnA, A_states=Aset,
                   max_abs_Ly_on_A=float(max([abs(Ly[y]) for y in Aset], default=0.0)),
                   L_check=float((pY * Ly).sum()))
    return out
