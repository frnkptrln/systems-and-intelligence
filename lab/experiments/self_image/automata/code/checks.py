"""checks.py -- Pruefungen der Rechnung.

(a) Regel 204 (Identitaet), (b) Regel 0, (c) Regel 170 (Verschiebung): geschlossene Formeln.
(d) Abgleich mit dem Bericht: noise_table_n10.csv, noise_table_n12.csv (Einschritt-Groessen, k = m = 2..4).
(e) Abgleich mit dem Bericht: noise_multistep.csv (Mehrschritt-Leck, n = 10, m = 2 und 4, s = 1..20).
(f) Identitaeten in allen Profilen: PredSelf = Self, Rec = Self + World, H(X_{t+k}) = H(pi) unter pi,
    Datenverarbeitung: I(B_t; X_{t+k}) und I(B_{t+k}; X_t) fallen unter pi mit k.
(g) pi fuer n = 10: eigene GTH-Rechnung gegen die Dateien des Berichts.
(h) Einschritt-Groessen unter Gleichverteilung gegen die Fenster-Methode des Berichts (noise_info.block_info).
(i) Dichte Rechnung mit voller Uebergangsmatrix und Matrixpotenzen (zwei Faelle, beide Referenzen).
Ausgabe: lab/experiments/self_image/automata/checks.csv
"""
import glob
import io
import os
import subprocess
import sys

import numpy as np
import pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import pi_compute as pc  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata', 'code'))
import noise_info as ni  # noqa: E402  (nur block_info, fmap; schreibt nichts)

REP = os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata')
rows = []


def add(name, what, dev, tol, count, note=''):
    rows.append(dict(pruefung=name, groesse=what, max_abweichung=float(dev), toleranz=tol, anzahl=int(count),
                     bestanden=bool(dev <= tol), bemerkung=note))


def h2(p):
    p = np.asarray(p, float)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    return np.where((p <= 0) | (p >= 1), 0.0, r)


def load_profiles():
    fs = sorted(glob.glob(os.path.join(OUT, 'profile', 'profile_n*.csv')))
    return pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)


def load_res():
    fs = sorted(glob.glob(os.path.join(OUT, 'profile', 'pi_residuals_n*.csv')))
    return pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)


P = load_profiles()
RES = load_res()
Q = ['Rec', 'Self', 'World', 'Pred', 'HX', 'PredSelf', 'PredWorld', 'PredE']

# (a) Regel 204
d = P[P.rule == 204].copy()
ek = (1 - (1 - 2 * d.eps) ** d.k) / 2
cap = d.m * (1 - h2(ek))
exp = dict(Rec=cap, Self=cap, World=0 * cap, Pred=cap, HX=d.n.astype(float), PredSelf=cap, PredWorld=0 * cap,
           PredE=0 * cap)
for q in Q:
    add('Regel 204: I = m(1 − h(ε_k)), Welt 0', q, np.abs(d[q] - exp[q]).max(), 1e-9, len(d))

# (b) Regel 0
d = P[(P.rule == 0) & (P.k >= 1)]
for q in ['Rec', 'Self', 'World', 'Pred', 'PredSelf', 'PredWorld', 'PredE']:
    add('Regel 0: alles 0 für k ≥ 1', q, np.abs(d[q]).max(), 1e-9, len(d))
d0 = P[(P.rule == 0) & (P.k == 0) & (P.ref == 'pi')]
add('Regel 0: I(B;E) = 0 unter π (Produktmaß)', 'PredE k=0', np.abs(d0.PredE).max(), 1e-9, len(d0))
r0 = RES[RES.rule == 0]
add('Regel 0: H(π) = n·h(ε)', 'H_pi', np.abs(r0.H_pi - r0.n * h2(r0.eps)).max(), 1e-9, len(r0))

# (c) Regel 170 (Verschiebung nach links: x'_i = x_{i+1})
d = P[P.rule == 170].copy()


def ov(k, m, n):
    return sum(1 for j in range(m) if (j + k) % n < m)


d['ov'] = [ov(k, m, n) for k, m, n in zip(d.k, d.m, d.n)]
ek = (1 - (1 - 2 * d.eps) ** d.k) / 2
c1 = 1 - h2(ek)
exp = dict(Rec=d.m * c1, Self=d.ov * c1, World=(d.m - d.ov) * c1, Pred=d.m * c1, HX=d.n.astype(float),
           PredSelf=d.ov * c1, PredWorld=(d.m - d.ov) * c1, PredE=(d.m - d.ov) * c1)
for q in Q:
    add('Regel 170: Überlappungsformel', q, np.abs(d[q] - exp[q]).max(), 1e-9, len(d))

# (d) Bericht, Einschritt
for n in (10, 12):
    T = pd.read_csv(os.path.join(REP, f'noise_table_n{n}.csv'))
    T = T[T.k.between(2, 4)].rename(columns={'k': 'm'})
    S = P[(P.n == n) & (P.k == 1) & (P.ref == 'pi')]
    J = T.merge(S, on=['rule', 'n', 'eps', 'm'])
    add(f'Bericht n = {n}: I(B′;X)', 'Rec k=1', np.abs(J.I_YpW - J.Rec).max(), 1e-10, len(J))
    add(f'Bericht n = {n}: I(B′;B)', 'Self k=1', np.abs(J.I_YpY - J.Self).max(), 1e-10, len(J))
    add(f'Bericht n = {n}: Leck L', 'World k=1', np.abs(J.L - J.World).max(), 1e-10, len(J))
    ok = J.I_YpW >= 0.01
    add(f'Bericht n = {n}: e (wo I ≥ 0,01 bit)', 'Self/Rec', np.abs(J.e[ok] - (J.Self / J.Rec)[ok]).max(), 1e-9,
        int(ok.sum()))

# (e) Bericht, Mehrschritt
T = pd.read_csv(os.path.join(REP, 'noise_multistep.csv')).rename(columns={'k': 'm'})
S = P[(P.n == 10) & (P.ref == 'pi')].rename(columns={'k': 's'})
J = T.merge(S, on=['rule', 'n', 'eps', 'm', 's'])
add('Bericht, Mehrschritt: I(B_s;X)', 'Rec', np.abs(J.I_YsX - J.Rec).max(), 1e-10, len(J))
add('Bericht, Mehrschritt: I(B_s;B_0)', 'Self', np.abs(J.I_YsY0 - J.Self).max(), 1e-10, len(J))
add('Bericht, Mehrschritt: L_s', 'World', np.abs(J.L - J.World).max(), 1e-10, len(J))

# (f) Identitaeten
add('Identität I(B_t;B_(t+k)) vorwärts = rückwärts', 'PredSelf-Self', np.abs(P.PredSelf - P.Self).max(), 1e-10,
    len(P))
add('Kettenregel Rec = Self + World', 'Rec-Self-World', np.abs(P.Rec - P.Self - P.World).max(), 1e-10, len(P))
add('Kettenregel Pred = PredSelf + PredWorld', 'Pred-PredSelf-PredWorld',
    np.abs(P.Pred - P.PredSelf - P.PredWorld).max(), 1e-10, len(P))
pp = P[P.ref == 'pi'].merge(RES[['rule', 'n', 'eps', 'H_pi']], on=['rule', 'n', 'eps'])
add('Stationarität H(X_(t+k)) = H(π)', 'HX', np.abs(pp.HX - pp.H_pi).max(), 1e-9, len(pp))
add('Residuum ‖πP − π‖₁', 'alle π', RES.residual_L1.max(), 1e-12, len(RES))
pp = P[P.ref == 'pi'].sort_values(['rule', 'n', 'eps', 'm', 'k'])
g = pp.groupby(['rule', 'n', 'eps', 'm'])
inc_pred = (g.Pred.diff()).max()
inc_rec = (g.Rec.diff()).max()
add('Datenverarbeitung: I(B_t;X_(t+k)) fällt mit k (π)', 'größter Zuwachs', max(inc_pred, 0), 1e-10, len(pp))
add('Datenverarbeitung: I(B_(t+k);X_t) fällt mit k (π)', 'größter Zuwachs', max(inc_rec, 0), 1e-10, len(pp))

# (g) pi n = 10 gegen den Bericht
dmax, rmax, cnt = 0.0, 0.0, 0
for rule in pc.reps():
    for eps in pc.EPS:
        a = np.fromfile(pc.fname(rule, 10, eps), dtype=np.float64)
        b = np.fromfile(pc.fname(rule, 10, eps, pc.OLD), dtype=np.float64)
        dmax = max(dmax, np.abs(a - b).max())
        rmax = max(rmax, (np.abs(a - b) / np.maximum(b, 1e-300)).max())
        cnt += 1
add('π für n = 10: eigene Rechnung gegen Bericht', 'größte Differenz', dmax, 1e-12, cnt, f'größte relative Abweichung {rmax:.2e}')

# (h) Gleichverteilung: Fenster-Methode des Berichts
dev = {'Rec': 0.0, 'Self': 0.0}
cnt = 0
S = P[(P.n == 12) & (P.k == 1) & (P.ref == 'u')].set_index(['rule', 'eps', 'm'])
for (rule, eps, m), r in S.iterrows():
    pW = np.full(1 << (m + 2), 1.0 / (1 << (m + 2)))
    b = ni.block_info(int(rule), pW, int(m), float(eps))
    dev['Rec'] = max(dev['Rec'], abs(b['I_YpW'] - r.Rec))
    dev['Self'] = max(dev['Self'], abs(b['I_YpY'] - r.Self))
    cnt += 1
add('Gleichverteilung: Fenster-Methode des Berichts', 'Rec k=1', dev['Rec'], 1e-10, cnt)
add('Gleichverteilung: Fenster-Methode des Berichts', 'Self k=1', dev['Self'], 1e-10, cnt)


# (i) dichte Rechnung
def mi2(J):
    J = J / J.sum()
    a = J.sum(1, keepdims=True)
    b = J.sum(0, keepdims=True)
    m = J > 0
    return float(np.sum(J[m] * np.log2(J[m] / (a @ b)[m])))


def dense_case(rule, n, eps, m, K):
    N = 1 << n
    F = ni.fmap(rule, n)
    x = np.arange(N)
    dd = np.array([[bin(i ^ j).count('1') for j in range(N)] for i in range(N)])
    Nm = eps ** dd * (1 - eps) ** (n - dd)
    Pm = Nm[F]
    A = Pm.T - np.eye(N)
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    fn = os.path.join(os.environ.get('TMPDIR', '/tmp'), f'dense_pi_{rule}_{n}.bin')
    pi.astype(np.float64).tofile(fn)
    r = subprocess.run([os.path.join(CODE, 'selfimage'), str(rule), str(n), repr(float(eps)), fn, str(K), str(m)],
                       capture_output=True, text=True)
    C = pd.read_csv(io.StringIO(r.stdout))
    b = x & ((1 << m) - 1)
    e = x >> m
    Bo = np.eye(1 << m)[b]                     # [x, b]
    Eo = np.eye(1 << (n - m))[e]                 # [x, e]
    devmax = 0.0
    Pk = np.eye(N)
    for k in range(K + 1):
        if k > 0:
            Pk = Pk @ Pm
        for ref, w in (('pi', pi), ('u', np.full(N, 1.0 / N))):
            J = w[:, None] * Pk                  # P(X_t = x, X_t+k = y)
            Jxb = J @ Bo                         # [x, b']
            Jbb = Bo.T @ Jxb                     # [b, b']
            Rec = mi2(Jxb)
            Self = mi2(Jbb)
            # World = sum_b P(b) I(B'; E | B=b)
            World = 0.0
            for bb in range(1 << m):
                sel = b == bb
                Wb = Jxb[sel]
                if Wb.sum() > 0:
                    World += Wb.sum() * mi2(Wb)
            Jby = Bo.T @ J                        # [b, y]
            Pred = mi2(Jby)
            py = J.sum(0)
            HX = float(-np.sum(py[py > 0] * np.log2(py[py > 0])))
            PredE = mi2(Jby @ Eo)
            PredSelf = mi2(Jby @ Bo)
            PredWorld = 0.0
            for bb in range(1 << m):
                sel = b == bb                     # B_t+k = bb  -> Spalten y mit y_B = bb
                Wb = Jby[:, sel]
                if Wb.sum() > 0:
                    PredWorld += Wb.sum() * mi2(Wb)
            c = C[(C.k == k) & (C.ref == ref)].iloc[0]
            for q, v in dict(Rec=Rec, Self=Self, World=World, Pred=Pred, HX=HX, PredSelf=PredSelf,
                             PredWorld=PredWorld, PredE=PredE).items():
                devmax = max(devmax, abs(c[q] - v))
    return devmax, (K + 1) * 2 * 8


for (rule, n, eps, m, K) in ((110, 7, 0.1, 3, 8), (73, 8, 0.01, 2, 8), (184, 8, 0.001, 4, 6)):
    dv, ct = dense_case(rule, n, eps, m, K)
    add(f'Dichte Rechnung: Regel {rule}, n = {n}, ε = {eps}, m = {m}', 'alle 8 Größen, beide Gewichtungen', dv, 1e-9, ct)

# (j) Einschritt-Zufluss unter Gleichverteilung in geschlossener Form: Z_u = (lam_l + lam_r) (1 - h(eps)),
#     lam_l = Anteil der (c, r), fuer die f(0,c,r) != f(1,c,r); lam_r entsprechend (gilt fuer m >= 2)
def lam(rule):
    f = lambda l, c, r: (rule >> (4 * l + 2 * c + r)) & 1
    ll = sum(f(0, c, r) != f(1, c, r) for c in (0, 1) for r in (0, 1)) / 4
    lr = sum(f(l, c, 0) != f(l, c, 1) for l in (0, 1) for c in (0, 1)) / 4
    return ll + lr


d = P[(P.ref == 'u') & (P.k == 1)]
expZ = np.array([lam(r) for r in d.rule]) * (1 - h2(d.eps.values))
add('Zufluss unter Gleichverteilung: (λ_l + λ_r)(1 − h(ε))', 'World u k=1', np.abs(d.World.values - expZ).max(),
    1e-9, len(d))

df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, 'checks.csv'), index=False)
pd.set_option('display.width', 250)
print(df.to_string())
print('alle bestanden:', bool(df.bestanden.all()))
