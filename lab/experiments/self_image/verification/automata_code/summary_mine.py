
"""summary_mine.py -- eigene Zusammenfassung, Pareto-Fronten, Abgleich mit Profilen und Tabellen des Berichts (Pruefer)."""
import os, sys, re, glob
import numpy as np, pandas as pd
D = os.path.dirname(os.path.abspath(__file__))
REP = os.path.join(os.path.dirname(os.path.dirname(D)), 'automata')
sys.path.insert(0, D)
import eca
KEY = ['rule', 'n', 'eps', 'm']
Q8 = ['Rec', 'Self', 'World', 'Pred', 'HX', 'PredSelf', 'PredWorld', 'PredE']

def load_mine():
    P = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/profile_mine_n*.csv'))], ignore_index=True)
    Rp = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/pi_mine_n*.csv'))], ignore_index=True)
    return P, Rp

def summarize(P, Rp):
    P = P.copy()
    P['sig'] = P.Pred / P.HX
    def sel(ref, k):
        return P[(P.ref == ref) & (P.k == k)].set_index(KEY).sort_index()
    pi1, u1, pi0 = sel('pi', 1), sel('u', 1), sel('pi', 0)
    S = pd.DataFrame(index=pi1.index)
    S['H_B'] = pi0.Rec
    S['I1'] = pi1.Rec
    S['e'] = np.where(pi1.Rec >= 0.01, pi1.Self / pi1.Rec, np.nan)
    S['Z'] = pi1.World
    S['I1_u'] = u1.Rec
    S['e_u'] = np.where(u1.Rec >= 0.01, u1.Self / u1.Rec, np.nan)
    S['Z_u'] = u1.World
    S['C'] = pi0.PredE
    for ref in ('u', 'pi'):
        q = P[(P.ref == ref) & (P.k >= 1)]
        piv = q.pivot_table(index=KEY, columns='k', values='World')
        S[f'W_{ref}'] = piv.max(axis=1); S[f'k_W_{ref}'] = piv.idxmax(axis=1)
        if ref == 'u':
            for k in (1, 2, 3, 4, 6, 8, 12, 16, 24):
                S[f'F_{k}'] = piv[k]
    q = P[(P.ref == 'pi') & (P.k >= 1)]
    sig = q.pivot_table(index=KEY, columns='k', values='sig')
    S['sig1'] = sig[1]; S['sig_max'] = sig.max(axis=1); S['k_sig'] = sig.idxmax(axis=1)
    S['sig_excess'] = sig.max(axis=1) - sig[1]
    S['Pred1'] = pi1.Pred; S['Self1'] = pi1.PredSelf; S['Welt1'] = pi1.PredWorld; S['E1'] = pi1.PredE
    S['Red1'] = pi1.PredSelf + pi1.PredE - pi1.Pred
    pw = q.pivot_table(index=KEY, columns='k', values='PredWorld')
    S['Welt_max'] = pw.max(axis=1); S['k_Welt_max'] = pw.idxmax(axis=1)
    qu = P[(P.ref == 'u') & (P.k >= 1)]
    sigu = qu.pivot_table(index=KEY, columns='k', values='sig')
    S['sig1_u'] = sigu[1]; S['sig_u_max'] = sigu.max(axis=1); S['k_sig_u'] = sigu.idxmax(axis=1)
    S = S.reset_index().merge(Rp[['rule', 'n', 'eps', 'H_pi', 'residual', 'pi0', 'image']], on=['rule', 'n', 'eps'])
    S['schranke'] = 1 - S.n * eca.h2(S.eps.values) / S.H_pi
    S['HB_Hpi'] = S.H_B / S.H_pi
    S['weltanteil'] = np.where(S.Pred1 >= 0.01, S.Welt1 / S.Pred1, np.nan)
    return S

VAR = {'beobachtet': ('e', 'C'), 'Eingriff': ('e_u', 'W_u'), 'Eingriff (π)': ('e', 'W_pi'), 'gemischt': ('e', 'W_u')}
TOL = 1e-9

def front_of(df, x, y):
    d = df[np.isfinite(df[x]) & np.isfinite(df[y])][['rule', x, y]].rename(columns={x: 'x', y: 'y'}).reset_index(drop=True)
    X, Y = d.x.values, d.y.values
    keep = [i for i in range(len(d))
            if not ((X >= X[i] - TOL) & (Y >= Y[i] - TOL) & ((X > X[i] + TOL) | (Y > Y[i] + TOL))).any()]
    groups = []
    for _, r in d.loc[keep].sort_values(['x', 'y'], ascending=[False, True]).iterrows():
        for g in groups:
            if abs(g['x'] - r.x) <= 1e-9 and abs(g['y'] - r.y) <= 1e-9:
                g['rules'].append(int(r.rule)); break
        else:
            groups.append(dict(x=float(r.x), y=float(r.y), rules=[int(r.rule)]))
    groups.sort(key=lambda g: -g['x'])
    xs = [g['x'] for g in groups] + [0.0]
    area = sum((xs[i] - xs[i + 1]) * groups[i]['y'] for i in range(len(groups)))
    return d, groups, area

def best_from(d, thr):
    s = d[d.x >= thr - TOL]
    if not len(s):
        return np.nan, ''
    ym = s.y.max()
    return float(ym), '/'.join(str(int(v)) for v in sorted(s[s.y >= ym - TOL].rule))

def fronts(S):
    out = []
    for (n, m, eps), df in S.groupby(['n', 'm', 'eps']):
        for name, (x, y) in VAR.items():
            d, g, area = front_of(df, x, y)
            rec = dict(variante=name, n=n, m=m, eps=eps, n_front=len(g), flaeche=area / m,
                       front=' '.join(f"{'/'.join(map(str, sorted(gg['rules'])))}({gg['x']:.3f}; {gg['y']:.3f})" for gg in g))
            for thr in (0.95, 0.9, 0.75):
                rec[f'y_ab_{thr}'], rec[f'r_ab_{thr}'] = best_from(d, thr)
            nt = d[d.y > 0.01]
            rec['x_max_y>0.01'] = float(nt.x.max()) if len(nt) else np.nan
            out.append(rec)
    return pd.DataFrame(out)
