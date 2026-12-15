
"""extra.py -- Zusatzpruefungen (Pruefer).
weighted_profile: Rueckwaertsgroessen Rec, Self, World je Horizont unter beliebiger Gewichtung w von X_t
                  (u = gleichverteilt; pi_B x pi_E = Ay-Polani im stationaeren Netz, siehe Pruefbericht).
F_u_profile: dasselbe unter Gleichverteilung (kein pi noetig, daher auch fuer n > 12).
e_u_window: e_u exakt ueber das Fenster aus m+2 Zellen: I(B';X) = H(B') - m h(eps), Z_u = (lam_l+lam_r)(1-h(eps)),
            e_u = 1 - Z_u / I(B';X)  (gilt fuer m >= 2, n >= m+2; geprueft gegen die Profile).
"""
import numpy as np, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import eca

def weighted_profile(rule, n, eps, m, w, K=24):
    N = 1 << n; M = 1 << m
    F = eca.fmap(rule, n); x = np.arange(N); Bidx = x & (M - 1)
    OB = eca.onehot(Bidx, M); G = OB.copy()
    out = []
    for k in range(K + 1):
        if k > 0: G = eca.noise_apply(G, n, eps)[F]
        out.append(eca.back_stats(G, w, OB, Bidx))
    return np.array(out)

def F_u_profile(rule, n, eps, m, K=24):
    return weighted_profile(rule, n, eps, m, np.full(1 << n, 1.0 / (1 << n)), K)

def e_u_window(rule, m, eps):
    fb = eca.rule_bits(rule)
    L = m + 2
    w = np.arange(1 << L)
    bits = [(w >> j) & 1 for j in range(L)]
    y = np.zeros_like(w)
    for i in range(m):
        y |= fb[4*bits[i] + 2*bits[i+1] + bits[i+2]] << i
    pY = np.bincount(y, minlength=1 << m) / len(w)
    I_X = eca.H(eca.noise_apply(pY, m, eps)) - m * float(eca.h2(eps))
    Zu = sum(eca.lam(rule)) * (1 - float(eca.h2(eps)))
    return (1 - Zu / I_X if I_X >= 0.01 else np.nan), I_X, I_X - Zu
