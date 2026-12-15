"""noise_info.py -- Eigenanteil und Leck fuer Bloecke in verrauschten ECA auf kleinen Ringen.

Kette: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) iid. Stationaere Verteilung pi exakt
(GTH auf der Bildkette, siehe markov.c). Zustandsindex: Bit i = Zelle i, Ring mit n Zellen.

Block Y = k benachbarte Zellen (Zellen 1..k), Fenster W = Zellen 0..k+1 (Block plus je ein Nachbar).
Y_{t+1} haengt von X_t nur ueber W_t ab, daher I(Y';X) = I(Y';W).
  e = I(Y_{t+1}; Y_t) / I(Y_{t+1}; X_t)
  L = I(Y_{t+1}; X_t | Y_t) = I(Y';W|Y)
Konditionale Abschottung: A_in(y) = beide Randzellen des Blocks sind Wandspalten, bewiesen durch
ein Wandwort, das ganz im Block liegt (Wort = y). Dann ist Y' (ohne Rauschen) Funktion von y,
also I(Y';W|Y=y) = 0 exakt; L = P(nicht A) * L|nicht A.
Mehrschritt-Leck: L_s = I(Y_{t+s}; X_t | Y_t), exakt ueber Rueckwaertsrekursion
g_s(x,.) = (N g_{s-1})(F(x),.) mit Kronecker-Anwendung von N.
"""
import numpy as np, subprocess, os

CODE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.path.dirname(CODE), 'pi_cache')
os.makedirs(CACHE, exist_ok=True)


def fmap(rule, n):
    x = np.arange(1 << n, dtype=np.int64)
    y = np.zeros_like(x)
    for i in range(n):
        l = (x >> ((i - 1) % n)) & 1
        c = (x >> i) & 1
        r = (x >> ((i + 1) % n)) & 1
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i
    return y


def stationary(rule, n, eps):
    fn = os.path.join(CACHE, f'pi_r{rule}_n{n}_e{eps:.6g}.bin')
    if not os.path.exists(fn):
        r = subprocess.run([os.path.join(CODE, 'markov'), str(rule), str(n), repr(float(eps)), fn],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr)
        with open(fn + '.log', 'w') as f:
            f.write(r.stdout)
    pi = np.fromfile(fn, dtype=np.float64)
    assert pi.size == (1 << n)
    return pi


def window_marginal(pi, n, K):
    """Randverteilung der Zellen 0..K-1 (Bits 0..K-1), Mittel ueber alle Ringverschiebungen."""
    N = 1 << n
    idx = np.arange(N, dtype=np.int64)
    acc = np.zeros(1 << K)
    for s in range(n):
        rot = ((idx >> s) | (idx << (n - s))) & (N - 1)   # Zelle s -> Bit 0
        acc += np.bincount(rot & ((1 << K) - 1), weights=pi, minlength=1 << K)
    return acc / n


def _wlog(p, num, den):
    """sum p * log2(num/den) ueber p > 0 (Gewichte p, Verhaeltnis bedingter Wahrscheinlichkeiten)."""
    p = np.asarray(p, float).ravel(); num = np.asarray(num, float).ravel(); den = np.asarray(den, float).ravel()
    m = p > 0
    return float(np.sum(p[m] * np.log2(num[m] / den[m])))


def block_info(rule, pW, k, eps, Ain=None):
    """pW: Verteilung des Fensters W (k+2 Zellen, Bit j = Zelle j; Block = Bits 1..k).
    Ain: Menge (bool-Array Laenge 2^k) der Blockwoerter mit Waenden an beiden Raendern (im Block bewiesen)."""
    K = k + 2
    Wv = np.arange(1 << K)
    bits = (Wv[:, None] >> np.arange(K)[None, :]) & 1
    z = np.zeros(1 << K, dtype=np.int64)
    for j in range(1, k + 1):
        zj = (rule >> (4 * bits[:, j - 1] + 2 * bits[:, j] + bits[:, j + 1])) & 1
        z |= zj << (j - 1)
    y = (Wv >> 1) & ((1 << k) - 1)
    yp = np.arange(1 << k)
    d = np.array([[bin(a ^ b).count('1') for b in yp] for a in range(1 << k)])
    Nk = (eps ** d) * ((1 - eps) ** (k - d))               # Nk[z, y'] = P(Y'=y'|Z=z)
    PyW = Nk[z]                                             # [W, y']
    joint = pW[:, None] * PyW                               # P(W, y')
    Pyp = joint.sum(0)
    # P(y'|Y)
    PY = np.bincount(y, weights=pW, minlength=1 << k)
    jYy = np.zeros((1 << k, 1 << k))
    np.add.at(jYy, y, joint)
    PypY = np.divide(jYy, PY[:, None], out=np.zeros_like(jYy), where=PY[:, None] > 0)
    PypB = np.broadcast_to(Pyp[None, :], joint.shape)
    I_YpW = _wlog(joint, PyW, PypB)                                  # I(Y';W)
    I_YpY = _wlog(jYy, PypY, np.broadcast_to(Pyp[None, :], jYy.shape))  # I(Y';Y)
    L = _wlog(joint, PyW, PypY[y])                                   # I(Y';W|Y)
    out = dict(I_YpW=I_YpW, I_YpY=I_YpY, L=L, e=(I_YpY / I_YpW if I_YpW > 1e-300 else np.nan),
               H_Yp=float(-np.sum(Pyp[Pyp > 0] * np.log2(Pyp[Pyp > 0]))))
    if Ain is not None:
        inA = Ain[y]
        PA = float(pW[inA].sum())
        # Leck je Blockwert y: I(Y';W|Y=y) * P(y)
        contrib = np.zeros(1 << k)
        for yy in range(1 << k):
            m = (y == yy)
            if PY[yy] <= 0:
                continue
            contrib[yy] = _wlog(joint[m], PyW[m], np.broadcast_to(PypY[yy][None, :], PyW[m].shape))
        LA = float(contrib[Ain].sum() / PA) if PA > 0 else np.nan
        LnA = float(contrib[~Ain].sum() / (1 - PA)) if PA < 1 else np.nan
        out.update(P_A=PA, L_given_A=LA, L_given_notA=LnA)
    return out


def noise_kron(v, n, eps):
    """Wendet N (Kronecker-Produkt) auf Spalten von v an (v: [2^n, c])."""
    v = v.reshape((2,) * n + (-1,))
    for ax in range(n):
        a = np.take(v, 0, axis=n - 1 - ax)
        b = np.take(v, 1, axis=n - 1 - ax)
        v = np.stack([(1 - eps) * a + eps * b, eps * a + (1 - eps) * b], axis=n - 1 - ax)
    return v.reshape(1 << n, -1)


def multistep_leak(rule, n, eps, k, smax, Ain=None, pi=None):
    """L_s = I(Y_{t+s}; X_t | Y_t) fuer s = 1..smax, Block = Zellen 0..k-1; dazu I(Y_s;X), I(Y_s;Y_0),
    und bedingt auf A_in(Y_t)."""
    if pi is None:
        pi = stationary(rule, n, eps)
    F = fmap(rule, n)
    N = 1 << n
    xb = np.arange(N) & ((1 << k) - 1)
    g = np.zeros((N, 1 << k))
    g[np.arange(N), xb] = 1.0
    res = []
    for s in range(1, smax + 1):
        g = noise_kron(g, n, eps)[F]                         # g_s(x, .) = (N g_{s-1})(F(x), .)
        joint = pi[:, None] * g                              # P(X_t = x, Y_{t+s} = y)
        Pys = joint.sum(0)
        jY = np.zeros((1 << k, 1 << k))
        np.add.at(jY, xb, joint)
        PY = jY.sum(1)
        cond = np.divide(jY, PY[:, None], out=np.zeros_like(jY), where=PY[:, None] > 0)
        I_X = _wlog(joint, g, np.broadcast_to(Pys[None, :], g.shape))
        I_Y = _wlog(jY, cond, np.broadcast_to(Pys[None, :], cond.shape))
        Lterm = np.where(joint > 0, joint * np.log2(np.where(joint > 0, g, 1) / np.where(cond[xb] > 0, cond[xb], 1)), 0.0)
        Lx = Lterm.sum(1)                                    # Beitrag je x
        L = float(Lx.sum())
        row = dict(s=s, I_YsX=I_X, I_YsY0=I_Y, L=L)
        if Ain is not None:
            inA = Ain[xb]
            PA = float(pi[inA].sum())
            row.update(P_A=PA, L_given_A=float(Lx[inA].sum() / PA) if PA > 0 else np.nan,
                       L_given_notA=float(Lx[~inA].sum() / (1 - PA)) if PA < 1 else np.nan)
        res.append(row)
    return res
