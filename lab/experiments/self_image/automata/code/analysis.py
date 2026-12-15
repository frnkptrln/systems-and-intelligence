"""analysis.py -- Zusammenfassung, Pareto-Fronten und ihre Form.

Eingaben: profile/profile_n*.csv und profile/pi_residuals_n*.csv (sweep.py).
Ausgaben in lab/experiments/self_image/automata/:
  zusammenfassung.csv  eine Zeile je Regel, n, eps, m (88 x 7 x 3 x 3 = 5544 Zeilen)
  (nach Pruefung, Nr. 2/3/9: Spalten e_ap, Z_ap, W_ap, k_W_ap unter pi_B x pi_E aus profile/profile_ap_n*.csv;
   Variante 'beobachtet' heisst jetzt 'stationaer', neue Variante 'Ay_Polani')
  pareto_punkte.csv    Mitglieder der Pareto-Front je Variante, n, m, eps
  pareto_form.csv      Formmasse der Fronten je Variante, n, m, eps

Begriffe (Block B aus m Zellen, Rest E, X = (B, E); pi = stationaer, u = gleichverteilter Eingriff):
  e      = I(B';B)/I(B';X) unter pi (wie im Bericht; undefiniert, wenn I(B';X) < 0,01 bit)
  Z      = I(B';E|B) unter pi = (1 - e) I(B';X)        (Zufluss pro Schritt)
  e_u, Z_u dasselbe unter u
  C      = I(B_t;E_t) unter pi                         (Weltbild als Korrelation)
  F_k    = I(B_{t+k};E_t|B_t) unter u                   (Weltbild unter Eingriff, Horizont k)
  W_u    = max_{1<=k<=24} F_k,  k_W_u = argmax
  L_k    = I(B_{t+k};E_t|B_t) unter pi (Mehrschritt-Leck des Berichts), W_pi = max_k L_k
  sig_k  = I(B_t;X_{t+k}) / H(X_{t+k}) unter pi         (Selbstbild), Anteile:
           Self = I(B_t;B_{t+k}), Welt = I(B_t;E_{t+k}|B_{t+k}), E = I(B_t;E_{t+k}),
           Red = Self + E - I(B_t;X_{t+k})  (Ko-Information: geteilt minus synergetisch)
Pareto-Varianten (x = Eigenanteil, y = Weltbild, beide groesser ist besser):
  stationaer  : (e,   C)          (vor der Pruefung 'beobachtet')
  Ay_Polani   : (e_ap, W_ap)     Gewichtung pi_B x pi_E (nach Pruefung)
  Eingriff    : (e_u, W_u)
  Eingriff_pi : (e,   W_pi)
  gemischt    : (e,   W_u)
"""
import glob
import os

import numpy as np
import pandas as pd

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = ['rule', 'n', 'eps', 'm']
TOL = 1e-9


def h2(p):
    return float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


def load():
    P = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(OUT, 'profile', 'profile_n*.csv')))],
                  ignore_index=True)
    R = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(OUT, 'profile', 'pi_residuals_n*.csv')))],
                  ignore_index=True)
    return P, R


def summary(P, R):
    P = P.copy()
    P['sig'] = P.Pred / P.HX
    pi1 = P[(P.ref == 'pi') & (P.k == 1)].set_index(KEY)
    u1 = P[(P.ref == 'u') & (P.k == 1)].set_index(KEY)
    pi0 = P[(P.ref == 'pi') & (P.k == 0)].set_index(KEY)
    S = pd.DataFrame(index=pi1.index)
    S['H_B'] = pi0.Rec
    S['I1'] = pi1.Rec
    S['e'] = np.where(pi1.Rec >= 0.01, pi1.Self / pi1.Rec, np.nan)
    S['Z'] = pi1.World
    S['Z_formel'] = (1 - S.e) * S.I1
    S['I1_u'] = u1.Rec
    S['e_u'] = np.where(u1.Rec >= 0.01, u1.Self / u1.Rec, np.nan)
    S['Z_u'] = u1.World
    S['C'] = pi0.PredE
    pu = P[(P.ref == 'u') & (P.k >= 1)]
    g = pu.loc[pu.groupby(KEY).World.idxmax()].set_index(KEY)
    S['W_u'] = g.World
    S['k_W_u'] = g.k
    for k in (1, 2, 3, 4, 6, 8, 12, 16, 24):
        S[f'F_{k}'] = pu[pu.k == k].set_index(KEY).World
    pp = P[(P.ref == 'pi') & (P.k >= 1)]
    g = pp.loc[pp.groupby(KEY).World.idxmax()].set_index(KEY)
    S['W_pi'] = g.World
    S['k_W_pi'] = g.k
    # Selbstbild unter pi
    S['sig1'] = pi1.sig
    S['Pred1'] = pi1.Pred
    S['Self1'] = pi1.PredSelf
    S['Welt1'] = pi1.PredWorld
    S['E1'] = pi1.PredE
    S['Red1'] = pi1.PredSelf + pi1.PredE - pi1.Pred
    g = pp.loc[pp.groupby(KEY).sig.idxmax()].set_index(KEY)
    S['k_sig'] = g.k
    S['sig_max'] = g.sig
    g = pp.loc[pp.groupby(KEY).PredWorld.idxmax()].set_index(KEY)
    S['Welt_max'] = g.PredWorld
    S['k_Welt_max'] = g.k
    g = pp.loc[pp.groupby(KEY).PredE.idxmax()].set_index(KEY)
    S['E_max'] = g.PredE
    S['k_E_max'] = g.k
    # Selbstbild unter u (Start gleichverteilt)
    S['sig1_u'] = u1.sig
    g = pu.loc[pu.groupby(KEY).sig.idxmax()].set_index(KEY)
    S['sig_u_max'] = g.sig
    S['k_sig_u'] = g.k
    # Bild der Gegenwart des Ganzen in der Zukunft des Blocks, unter u: I(B_{t+k};X_t)/n
    g = pu.loc[pu.groupby(KEY).Rec.idxmax()].set_index(KEY)
    S['Rec_u_max'] = g.Rec
    S['k_Rec_u'] = g.k
    S = S.reset_index()
    S = S.merge(R[['rule', 'n', 'eps', 'H_pi', 'residual_L1']], on=['rule', 'n', 'eps'])
    # nach Pruefung: Gewichtung pi_B x pi_E (apflow.c)
    A = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(OUT, 'profile', 'profile_ap_n*.csv')))],
                  ignore_index=True)
    a1 = A[A.k == 1].set_index(KEY)
    T = pd.DataFrame(index=a1.index)
    T['e_ap'] = np.where(a1.Rec >= 0.01, a1.Self / a1.Rec, np.nan)
    T['Z_ap'] = a1.World
    ak = A[A.k >= 1]
    g = ak.loc[ak.groupby(KEY).World.idxmax()].set_index(KEY)
    T['W_ap'] = g.World
    T['k_W_ap'] = g.k
    S = S.merge(T.reset_index(), on=KEY)
    S['sig_schranke'] = [1 - n * h2(e) / H for n, e, H in zip(S.n, S.eps, S.H_pi)]
    return S


VARIANTS = {'stationaer': ('e', 'C'), 'Eingriff': ('e_u', 'W_u'), 'Eingriff_pi': ('e', 'W_pi'),
            'gemischt': ('e', 'W_u'), 'Ay_Polani': ('e_ap', 'W_ap')}


def front(df, x, y):
    d = df[np.isfinite(df[x]) & np.isfinite(df[y])][['rule', x, y]].rename(columns={x: 'x', y: 'y'})
    keep = []
    for i, r in d.iterrows():
        dom = ((d.x >= r.x - TOL) & (d.y >= r.y - TOL) & ((d.x > r.x + TOL) | (d.y > r.y + TOL))).any()
        if not dom:
            keep.append(i)
    return d, d.loc[keep].sort_values(['x', 'y', 'rule'], ascending=[False, True, True])


def form(d, f, m):
    # verschiedene Frontpunkte (gleiche Werte zusammengefasst), nach x absteigend
    u = f.groupby([f.x.round(9), f.y.round(9)]).rule.apply(lambda s: '/'.join(str(v) for v in sorted(s)))
    u = u.reset_index().sort_values('x', ascending=False)
    xs = list(u.x) + [0.0]
    hv = sum((xs[i] - xs[i + 1]) * u.y.iloc[i] for i in range(len(u)))
    out = dict(n_punkte=len(d), n_front=len(u), HV=hv, HV_norm=hv / m,
               front=' '.join(f'{r}({x:.3f};{y:.3f})' for r, x, y in zip(u.rule, u.x, u.y)))
    for thr in (0.95, 0.9, 0.8, 0.75, 0.5):
        sel = d[d.x >= thr - TOL]
        out[f'y_ab_{thr}'] = float(sel.y.max()) if len(sel) else np.nan
        out[f'regel_ab_{thr}'] = ('/'.join(str(v) for v in sorted(sel[sel.y >= sel.y.max() - TOL].rule))
                                  if len(sel) else '')
    nontriv = d[d.y > 0.01]
    out['x_max_y>0.01'] = float(nontriv.x.max()) if len(nontriv) else np.nan
    return out


def pareto(S):
    pts, frm = [], []
    for (n, m, eps), df in S.groupby(['n', 'm', 'eps']):
        for name, (x, y) in VARIANTS.items():
            d, f = front(df, x, y)
            for _, r in f.iterrows():
                pts.append(dict(variante=name, n=n, m=m, eps=eps, rule=int(r.rule), x=r.x, y=r.y))
            frm.append(dict(variante=name, n=n, m=m, eps=eps, **form(d, f, m)))
    return pd.DataFrame(pts), pd.DataFrame(frm)


if __name__ == '__main__':
    P, R = load()
    S = summary(P, R)
    S.to_csv(os.path.join(OUT, 'zusammenfassung.csv'), index=False)
    pts, frm = pareto(S)
    pts.to_csv(os.path.join(OUT, 'pareto_punkte.csv'), index=False)
    frm.to_csv(os.path.join(OUT, 'pareto_form.csv'), index=False)
    print(len(S), len(pts), len(frm))
    print('Zufluss-Identitaet max |Z - (1-e) I1|:', float(np.nanmax(np.abs(S.Z - S.Z_formel))))
    print('argmax sig (pi) != 1:', int((S.k_sig != 1).sum()), ' argmax sig (u) != 1 bei sig_u_max > 1e-9:',
          int(((S.k_sig_u != 1) & (S.sig_u_max > 1e-9)).sum()))
