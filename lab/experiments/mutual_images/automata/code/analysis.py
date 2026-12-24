"""analysis.py -- summaries of the profiles.

Inputs: profile/profile_n*.csv, profile/stat_n*.csv (sweep.py), exakt_nullen.csv (run_exakt.py), pi_log.csv.
Outputs in the study folder:
  zusammenfassung.csv   one row per rule, n, eps, m, g (gap to the right of the observer block), ref
  anordnungen.csv       one row per rule, n, eps, m, d (arrangement B1 | gap d | B2, d <= d' = n - 2m - d), ref
  klassenzahlen.csv     number of classes that carry a mutual image, per n, m, eps, d, ref and threshold
  unbedingt_anordnungen.csv   the unconditional image I(B1_(t+k); B2_t) per arrangement (from profile/unbedingt_n*.csv)

Terms (observer block O = cells 0..m-1, source block S(g) = cells m+g..2m+g-1, rest R; see wechsel.c):
  F_k = I(O_{t+k}; S_t | O_t)        image of S in O under intervention, rest averaged out
  G_k = I(O_{t+k}; S_t | O_t, R_t)   the same with the rest held fixed
  WF = max_{1<=k<=24} F_k, kF = argmax (first maximum); WG, kG likewise
  e  = I(O_{t+1}; O_t) / I(O_{t+1}; X_t) under the reference; undefined (empty) if I(O_{t+1}; X_t) < 0.01 bit
  references: u (uniform), pi (stationary), pm3 (pi_B1 x pi_B2 x pi_R), pm2 (pi_B x pi_E), pc (single-cell marginals)
Arrangement d (B1 = cells 0..m-1, B2 = cells m+d..2m+d-1, d' = n - 2m - d):
  direction 21 = image of B2 in B1 = (O, S(d));  direction 12 = image of B1 in B2 = (O, S(d'))
  mutF = min(WF21, WF12), mutG = min(WG21, WG12); "carries a mutual image" means mutF > 0.01 bit
  simF = max_k min(F21_k, F12_k) (both images at the same horizon), k_sim, self_sim = max(Self21, Self12) at k_sim
"""
import glob
import os

import numpy as np
import pandas as pd

import common as c

TOL = 1e-12      # threshold for "numerically zero" (total variation DF, DG)
THR = 0.01       # bit: threshold for "carries an image" (as in the self-image study)
KEY = ['rule', 'n', 'eps', 'm', 'g', 'ref']


def load():
    P = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(c.PROF, 'profile_n*.csv')))],
                  ignore_index=True)
    S = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(c.PROF, 'stat_n*.csv')))], ignore_index=True)
    return P, S


def lit_classes():
    K = pd.read_csv(os.path.join(c.REPO, 'lab/experiments/boundary_criterion/automata/klassen_88.csv'))
    return dict(zip(K.Klasse, K.Lit))


def summary(P, S):
    k1 = P[P.k == 1].set_index(KEY)
    Q = P[P.k >= 1]
    grp = Q.groupby(KEY, sort=False)
    Z = pd.DataFrame(index=k1.index)
    Z['Rec1'] = k1.Rec
    Z['Self1'] = k1.Self
    Z['e'] = np.where(k1.Rec >= THR, k1.Self / k1.Rec, np.nan)
    Z['F1'] = k1.F
    Z['G1'] = k1.G
    iF = grp.F.idxmax()
    Z['WF'] = Q.loc[iF].set_index(KEY).F
    Z['kF'] = Q.loc[iF].set_index(KEY).k
    iG = grp.G.idxmax()
    Z['WG'] = Q.loc[iG].set_index(KEY).G
    Z['kG'] = Q.loc[iG].set_index(KEY).k
    Z['WFR'] = grp.FR.max()
    Z['WSelf'] = grp.Self.max()
    Q2 = Q.assign(SF=Q.Self + Q.F, Fpos=Q.DF > TOL, Gpos=Q.DG > TOL, enc=(Q.DF <= TOL) & (Q.G > THR))
    g2 = Q2.groupby(KEY, sort=False)
    Z['SelfF_max'] = g2.SF.max()
    Z['Rec_max'] = g2.Rec.max()
    Z['first_F'] = Q2[Q2.Fpos].groupby(KEY, sort=False).k.min()
    Z['first_G'] = Q2[Q2.Gpos].groupby(KEY, sort=False).k.min()
    Z['n_F0'] = g2.Fpos.apply(lambda s: int((~s).sum()))
    Z['n_enc'] = g2.enc.sum().astype(int)
    Z = Z.reset_index()
    Z['first_F'] = Z.first_F.fillna(-1).astype(int)      # -1: numerically zero at all horizons 1..24
    Z['first_G'] = Z.first_G.fillna(-1).astype(int)
    Z['D'] = Z.n - 2 * Z.m
    lit = lit_classes()
    Z['lit'] = Z.rule.map(lit)
    Z['kind'] = Z.rule.map(c.kind)
    Z['lam_l'] = Z.rule.map(c.lam_l)
    Z['lam_r'] = Z.rule.map(c.lam_r)
    Z = Z.merge(S[['rule', 'n', 'eps', 'm', 'g', 'H_O', 'H_pi', 'I_OS', 'I_OS_R', 'I_OE', 'I_OR']],
                on=['rule', 'n', 'eps', 'm', 'g'])
    # exact zero tests (independent of eps and of the reference for G; for F only the uniform reference)
    E = pd.read_csv(os.path.join(c.OUT, 'exakt_nullen.csv'))
    ek = ['rule', 'n', 'm', 'g']
    X = pd.DataFrame(index=E.groupby(ek).size().index)
    X['x_first_G'] = E[E.zG_A == 0].groupby(ek).k.min()
    X['x_first_Fu'] = E[E.zF_A == 0].groupby(ek).k.min()
    X['x_n_enc'] = E[(E.zF_A == 1) & (E.zG_A == 0)].groupby(ek).size()
    X['x_n_G0'] = E[E.zG_A == 1].groupby(ek).size()
    X = X.fillna({'x_first_G': -1, 'x_first_Fu': -1, 'x_n_enc': 0, 'x_n_G0': 0}).astype(int).reset_index()
    Z = Z.merge(X, on=ek)
    cols = ['rule', 'n', 'eps', 'm', 'g', 'ref', 'D', 'lit', 'kind', 'lam_l', 'lam_r', 'Rec1', 'Self1', 'e', 'F1', 'G1',
            'WF', 'kF', 'WG', 'kG', 'WFR', 'WSelf', 'SelfF_max', 'Rec_max', 'first_F', 'first_G', 'n_F0', 'n_enc',
            'x_first_G', 'x_first_Fu', 'x_n_enc', 'x_n_G0', 'H_O', 'H_pi', 'I_OS', 'I_OS_R', 'I_OE', 'I_OR']
    return Z[cols].sort_values(['n', 'm', 'eps', 'rule', 'ref', 'g']).reset_index(drop=True)


def arrangements(P, Z):
    rows = []
    Q = P[P.k >= 1][['rule', 'n', 'eps', 'm', 'g', 'ref', 'k', 'F', 'G', 'Self']]
    zi = Z.set_index(['n', 'm', 'g', 'rule', 'eps', 'ref'])
    for (n, m), q in Q.groupby(['n', 'm']):
        D = n - 2 * m
        for d in range(0, D // 2 + 1):
            a = q[q.g == d].set_index(['rule', 'eps', 'ref', 'k']).sort_index()
            b = q[q.g == D - d].set_index(['rule', 'eps', 'ref', 'k']).sort_index()
            t = pd.DataFrame({'sim': np.minimum(a.F, b.F), 'simG': np.minimum(a.G, b.G),
                              'selfmax': np.maximum(a.Self, b.Self)}).reset_index()
            i = t.groupby(['rule', 'eps', 'ref']).sim.idxmax()
            best = t.loc[i, ['rule', 'eps', 'ref', 'k', 'sim', 'selfmax']].rename(
                columns={'k': 'k_sim', 'sim': 'simF', 'selfmax': 'self_sim'})
            j = t.groupby(['rule', 'eps', 'ref']).simG.idxmax()
            bestG = t.loc[j, ['rule', 'eps', 'ref', 'k', 'simG']].rename(columns={'k': 'k_simG'})
            za = zi.loc[(n, m, d)].reset_index()
            zb = zi.loc[(n, m, D - d)].reset_index()
            A = za[['rule', 'eps', 'ref', 'e', 'F1', 'G1', 'WF', 'kF', 'WG', 'kG', 'first_F', 'first_G', 'n_enc',
                    'x_first_G', 'x_first_Fu', 'x_n_enc', 'H_O', 'I_OS', 'I_OS_R', 'lit', 'kind']].merge(
                zb[['rule', 'eps', 'ref', 'e', 'F1', 'G1', 'WF', 'kF', 'WG', 'kG', 'first_F', 'first_G', 'n_enc',
                    'x_first_G', 'x_first_Fu', 'x_n_enc']], on=['rule', 'eps', 'ref'], suffixes=('21', '12'))
            A = A.merge(best, on=['rule', 'eps', 'ref']).merge(bestG, on=['rule', 'eps', 'ref'])
            A.insert(0, 'n', n)
            A.insert(1, 'm', m)
            A.insert(2, 'd', d)
            A.insert(3, 'dprime', D - d)
            rows.append(A)
    A = pd.concat(rows, ignore_index=True)
    A['mutF'] = np.minimum(A.WF21, A.WF12)
    A['mutG'] = np.minimum(A.WG21, A.WG12)
    A['e_min'] = np.minimum(A.e21, A.e12)
    A['e_max'] = np.maximum(A.e21, A.e12)
    cols = ['rule', 'n', 'eps', 'm', 'd', 'dprime', 'ref', 'lit', 'kind', 'e21', 'e12', 'e_min', 'e_max',
            'F121', 'F112', 'G121', 'G112', 'WF21', 'kF21', 'WF12', 'kF12', 'WG21', 'kG21', 'WG12', 'kG12',
            'mutF', 'mutG', 'simF', 'k_sim', 'self_sim', 'simG', 'k_simG', 'first_F21', 'first_F12', 'first_G21',
            'first_G12', 'n_enc21', 'n_enc12', 'x_first_G21', 'x_first_G12', 'x_first_Fu21', 'x_first_Fu12',
            'x_n_enc21', 'x_n_enc12', 'H_O', 'I_OS', 'I_OS_R']
    return A[cols].sort_values(['n', 'm', 'eps', 'ref', 'd', 'rule']).reset_index(drop=True)


def unconditional():
    """Arrangements for the unconditional image U_k = I(B1_(t+k); B2_t) of unbedingt.c (references u, pi, pm3).
    One row per rule, n, eps, m, d (d <= d'), ref:
      HS = H(B2) under the reference; U0 = I(B1_t; B2_t) (k = 0; zero under u and pm3, the correlation of the blocks under pi)
      WU21, kU21 = max over k = 1..24 of U for the image of B2 in B1 and its horizon; WU12, kU12 the other direction
      mutU = min(WU21, WU12); simU = max_k min(U21_k, U12_k) with its horizon k_simU"""
    U = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(c.PROF, 'unbedingt_n*.csv')))], ignore_index=True)
    key = ['rule', 'eps', 'ref']
    rows = []
    for (n, m), q in U.groupby(['n', 'm']):
        D = n - 2 * m
        for d in range(0, D // 2 + 1):
            a, b = q[q.g == d], q[q.g == D - d]
            a1, b1 = a[a.k >= 1], b[b.k >= 1]
            ia, ib = a1.groupby(key).U.idxmax(), b1.groupby(key).U.idxmax()
            A = a1.loc[ia, key + ['U', 'k', 'HS']].rename(columns={'U': 'WU21', 'k': 'kU21'}).merge(
                b1.loc[ib, key + ['U', 'k']].rename(columns={'U': 'WU12', 'k': 'kU12'}), on=key)
            A = A.merge(a[a.k == 0][key + ['U']].rename(columns={'U': 'U0'}), on=key)
            t = a1.merge(b1, on=key + ['k'], suffixes=('a', 'b'))
            t['sim'] = np.minimum(t.Ua, t.Ub)
            j = t.groupby(key).sim.idxmax()
            A = A.merge(t.loc[j, key + ['sim', 'k']].rename(columns={'sim': 'simU', 'k': 'k_simU'}), on=key)
            A.insert(0, 'n', n)
            A.insert(1, 'm', m)
            A.insert(2, 'd', d)
            A.insert(3, 'dprime', D - d)
            rows.append(A)
    A = pd.concat(rows, ignore_index=True)
    A['mutU'] = np.minimum(A.WU21, A.WU12)
    cols = ['rule', 'n', 'eps', 'm', 'd', 'dprime', 'ref', 'HS', 'U0', 'WU21', 'kU21', 'WU12', 'kU12', 'mutU', 'simU', 'k_simU']
    return A[cols].sort_values(['n', 'm', 'eps', 'ref', 'd', 'rule']).reset_index(drop=True)


def class_counts(A):
    rows = []
    for (n, m, eps, ref, d), t in A.groupby(['n', 'm', 'eps', 'ref', 'd']):
        rec = dict(n=n, m=m, eps=eps, ref=ref, d=d, dprime=int(t.dprime.iloc[0]))
        for thr in (0.001, 0.005, 0.01, 0.02, 0.05, 0.1):
            rec[f'mutF>{thr:g}'] = int((t.mutF > thr).sum())
            rec[f'mutG>{thr:g}'] = int((t.mutG > thr).sum())
        rows.append(rec)
    return pd.DataFrame(rows)


if __name__ == '__main__':
    P, S = load()
    Z = summary(P, S)
    Z.to_csv(os.path.join(c.OUT, 'zusammenfassung.csv'), index=False, float_format='%.12g')
    A = arrangements(P, Z)
    A.to_csv(os.path.join(c.OUT, 'anordnungen.csv'), index=False, float_format='%.12g')
    C = class_counts(A)
    C.to_csv(os.path.join(c.OUT, 'klassenzahlen.csv'), index=False)
    UA = unconditional()
    UA.to_csv(os.path.join(c.OUT, 'unbedingt_anordnungen.csv'), index=False, float_format='%.12g')
    print(len(Z), len(A), len(C), len(UA))
    t = C[(C.n == 12) & (C.m == 2) & (C.ref == 'u')]
    print(t[['eps', 'd', 'mutF>0.01', 'mutG>0.01']].to_string(index=False))
