
"""abteile_mine.py -- Teil 5 unabhaengig nachgerechnet (Pruefer).
Waende nach Tabelle 9 des Berichts (Wort/Wandspalte), linke Wandspalte = Zelle n-1, rechte = Zelle m, Block = Zellen 0..m-1.
A = Zustaende mit beiden Woertern; O = Zellen ausserhalb von Block und Woertern.
(1) ohne Rauschen: alle x in A, 2^n Schritte; Bahn von B nur von x_B abhaengig? Wandspalten fuer alle x gleich?
(2) mit Rauschen (eigenes pi): P(A), I(B;O|A), I(B;E), H(B|A); fuer k=1..24: D_A(k) (groesste Totalvariation bei gleichem b),
    F_A(k) = I(B_{t+k};O_t|B_t) mit X_t gleichverteilt auf A, L_A(k) dasselbe mit pi|A.
"""
import os, re, numpy as np, pandas as pd, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import eca

def words_from_report(path=os.path.join(os.path.dirname(os.path.dirname(D)), 'automata', 'bericht.md')):
    W = {}
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'\| (\d+) \| ([01]+)/(\d+) · ([01]+)/(\d+) \|', ln)
        if m:
            W[int(m.group(1))] = ((m.group(2), int(m.group(3))), (m.group(4), int(m.group(5))))
    return W

def place(word, col, wallcell, n, fm, fv):
    conflict = False
    start = wallcell - col
    for j, ch in enumerate(word):
        cell = (start + j) % n; bit = int(ch)
        if (fm >> cell) & 1 and ((fv >> cell) & 1) != bit: conflict = True
        fm |= 1 << cell; fv |= bit << cell
    return fm, fv, conflict

def config(rule, n, m, L, R):
    fm, fv, c1 = place(L[0], L[1], n - 1, n, 0, 0)
    fm, fv, c2 = place(R[0], R[1], m, n, fm, fv)
    Bmask = (1 << m) - 1
    Omask = ((1 << n) - 1) & ~(fm | Bmask)
    x = np.arange(1 << n)
    A = x[(x & fm) == fv]
    return dict(fm=fm, fv=fv, conflict=(c1 or c2), Bmask=Bmask, Omask=Omask, nO=bin(Omask).count('1'), A=A)

def det_check(F, A, n, m, Bmask, K):
    b0 = A & Bmask
    X = A.copy()
    viol_b = viol_w = 0
    order = np.argsort(b0, kind='stable'); bs = b0[order]
    starts = np.r_[0, np.flatnonzero(np.diff(bs)) + 1]
    first = order[starts]                     # Referenz je b
    ref_of = np.empty(len(A), dtype=np.int64)
    for s, e, f in zip(starts, np.r_[starts[1:], len(A)], first): ref_of[order[s:e]] = f
    for k in range(1, K + 1):
        X = F[X]
        Bk = X & Bmask
        viol_b += int((Bk != Bk[ref_of]).sum())
        wl = (X >> (n - 1)) & 1; wr = (X >> m) & 1
        viol_w += int(((wl != wl[0]) | (wr != wr[0])).sum())
    return viol_b, viol_w

def noisy(rule, n, m, eps, cfg, pi, K=24):
    N = 1 << n; M = 1 << m
    F = eca.fmap(rule, n)
    A = cfg['A']; Bmask, Omask = cfg['Bmask'], cfg['Omask']
    x = np.arange(N)
    PA = float(pi[A].sum())
    p = pi[A] / PA
    bA, oA = A & Bmask, A & Omask
    pb = np.bincount(bA, weights=p, minlength=M)
    _, oinv = np.unique(oA, return_inverse=True)
    po = np.bincount(oinv, weights=p)
    IBO = float(np.sum(p * np.log2(p / (pb[bA] * po[oinv]))))
    HBA = eca.H(pb)
    IBE = eca.mi(np.bincount((x & Bmask) * (N >> m) + (x >> m), weights=pi, minlength=N).reshape(M, N >> m))
    G = eca.onehot(x & Bmask, M)
    groups = [A[bA == b] for b in range(M) if (bA == b).any()]
    rows = []
    for k in range(1, K + 1):
        G = eca.noise_apply(G, n, eps)[F]
        Dk = Fu = Lp = 0.0
        for g in groups:
            Gg = G[g]
            if len(g) > 1:
                tv = 0.5 * np.abs(Gg[:, None, :] - Gg[None, :, :]).sum(2)
                Dk = max(Dk, float(tv.max()))
            mu = Gg.mean(0)
            w = pi[g] / pi[g].sum()
            mp = w @ Gg
            with np.errstate(divide='ignore', invalid='ignore'):
                kl_u = np.where(Gg > 0, Gg * np.log2(Gg / mu[None, :]), 0).sum(1)
                kl_p = np.where(Gg > 0, Gg * np.log2(Gg / mp[None, :]), 0).sum(1)
            Fu += kl_u.mean() * len(g) / len(A)
            Lp += float(w @ kl_p) * pi[g].sum() / PA
        rows.append(dict(rule=rule, n=n, m=m, eps=eps, k=k, D_A=Dk, F_A=Fu, L_A=Lp))
    return dict(P_A=PA, I_BO_A=IBO, I_BE=IBE, H_B_A=HBA), rows
