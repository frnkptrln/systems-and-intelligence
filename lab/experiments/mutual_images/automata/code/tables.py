"""tables.py -- the tables of the report as CSV files in tabellen/ (read by make_report.py).

Inputs: zusammenfassung.csv, anordnungen.csv, exakt_nullen.csv, privat_ohne_rauschen.csv, privat_waende.csv,
profile/profile_n12.csv, profile/profile_k48_n12.csv, profile/profile_u_n14.csv, profile/profile_u_n16.csv.
usage: python3 tables.py
"""
import os

import numpy as np
import pandas as pd

import common as c
from checks import gf2_criterion, gf2_uncond, pad_lemma

TAB = os.path.join(c.OUT, 'tabellen')
THR = 0.01
FLOW_RIGHT = [3, 12, 15, 60]      # depend on (l, c): information moves to the right
FLOW_LEFT = [34, 136, 170]        # depend on (c, r): information moves to the left


def save(df, name):
    df.to_csv(os.path.join(TAB, name), index=False, float_format='%.10g')
    print(name, len(df))


def mutual_counts(P, n, m, eps, col='F', kmax=24, thr=THR, gap_only=False):
    """number of classes with min over both directions of max_k col > thr, for d = 0..4.
    gap_only: only horizons k <= d' = n - 2m - d, at which nothing can have come the other way round the ring."""
    q = P[(P.m == m) & np.isclose(P.eps, eps) & (P.k >= 1) & (P.k <= kmax)]
    D = n - 2 * m
    out = []
    for d in range(0, min(4, D // 2) + 1):
        qq = q[q.k <= D - d] if gap_only else q
        a = qq[qq.g == d].groupby('rule')[col].max()
        b = qq[qq.g == D - d].groupby('rule')[col].max()
        out.append(int((np.minimum(a, b) > thr).sum()) if len(a) else 0)
    return out + [np.nan] * (5 - len(out))


def same_counts(P, n, m, eps, kmax=24, thr=THR):
    """as mutual_counts, but both images at one common horizon: max_k min(F_k(2->1), F_k(1->2)) > thr"""
    q = P[(P.m == m) & np.isclose(P.eps, eps) & (P.k >= 1) & (P.k <= kmax)]
    D = n - 2 * m
    out = []
    for d in range(0, min(4, D // 2) + 1):
        a = q[q.g == d].set_index(['rule', 'k']).F
        b = q[q.g == D - d].set_index(['rule', 'k']).F
        out.append(int((np.minimum(a, b).groupby('rule').max() > thr).sum()))
    return out


if __name__ == '__main__':
    os.makedirs(TAB, exist_ok=True)
    Z = pd.read_csv(os.path.join(c.OUT, 'zusammenfassung.csv'))
    A = pd.read_csv(os.path.join(c.OUT, 'anordnungen.csv'))
    E = pd.read_csv(os.path.join(c.OUT, 'exakt_nullen.csv'))
    reps = c.reps()

    # ---- t02: adjacent blocks, closed form
    rows = []
    for rule in reps:
        a, b = sorted([c.lam_l(rule), c.lam_r(rule)])
        rows.append(dict(rule=rule, lam_min=a, lam_max=b))
    L = pd.DataFrame(rows)
    t = L.groupby(['lam_min', 'lam_max']).rule.apply(lambda s: ' '.join(str(v) for v in s)).reset_index()
    t['classes'] = t.rule.str.split().str.len()
    for eps in c.EPS:
        t[f'image_min_eps{eps:g}'] = t.lam_min * (1 - c.h2(eps))
        t[f'image_max_eps{eps:g}'] = t.lam_max * (1 - c.h2(eps))
    save(t[['lam_min', 'lam_max', 'classes'] + [x for x in t.columns if x.startswith('image')] + ['rule']], 't02_benachbart.csv')

    # ---- t03: numbers of classes with a mutual image
    P12 = pd.read_csv(os.path.join(c.PROF, 'profile_n12.csv'))
    P48 = pd.read_csv(os.path.join(c.PROF, 'profile_k48_n12.csv'))
    rows = []

    def addrow(variant, n, m, eps, vals):
        rows.append(dict(variant=variant, n=n, m=m, eps=eps, **{f'd{i}': v for i, v in enumerate(vals)}))
    for m in (2, 3):
        for eps in c.EPS:
            u = P12[P12.ref == 'u']
            addrow('document: F under u, > 0.01 bit, k <= 24', 12, m, eps, mutual_counts(u, 12, m, eps))
            addrow('threshold 0.005 bit', 12, m, eps, mutual_counts(u, 12, m, eps, thr=0.005))
            addrow('threshold 0.02 bit', 12, m, eps, mutual_counts(u, 12, m, eps, thr=0.02))
            addrow('G instead of F (rest held fixed)', 12, m, eps, mutual_counts(u, 12, m, eps, col='G'))
            addrow('horizon k <= 12', 12, m, eps, mutual_counts(u, 12, m, eps, kmax=12))
            addrow('horizon k <= 48', 12, m, eps, mutual_counts(P48[P48.ref == 'u'], 12, m, eps, kmax=48))
            addrow('reference pm3 (product of the marginals)', 12, m, eps, mutual_counts(P12[P12.ref == 'pm3'], 12, m, eps))
            addrow('through the gap alone, k <= d\'', 12, m, eps, mutual_counts(u, 12, m, eps, gap_only=True))
    for n in (14, 16):
        f = os.path.join(c.PROF, f'profile_u_n{n}.csv')
        if os.path.exists(f):
            Pn = pd.read_csv(f)
            for m in (2, 3):
                for eps in c.EPS:
                    addrow(f'ring of {n} cells, k <= 24', n, m, eps, mutual_counts(Pn, n, m, eps))
                    addrow(f'ring of {n} cells, k <= 48', n, m, eps, mutual_counts(Pn, n, m, eps, kmax=48))
                    addrow('through the gap alone, k <= d\'', n, m, eps, mutual_counts(Pn, n, m, eps, kmax=48, gap_only=True))
    for n in (8, 9, 10, 11):
        Pn = pd.read_csv(os.path.join(c.PROF, f'profile_n{n}.csv'))
        Pn = Pn[Pn.ref == 'u']
        for eps in c.EPS:
            addrow(f'ring of {n} cells, k <= 24', n, 2, eps, mutual_counts(Pn, n, 2, eps))
    save(pd.DataFrame(rows), 't03_klassenzahlen.csv')

    # ---- t03b: through the gap alone (horizons k <= d'): mutual, one-way, none; and the classes the section counts in addition
    rows = []
    u12 = P12[(P12.ref == 'u') & (P12.k >= 1)]
    for n in (12, 14, 16):
        f = os.path.join(c.PROF, f'profile_u_n{n}.csv')
        Pn = pd.read_csv(f) if n > 12 else u12
        Pn = Pn[Pn.k >= 1]
        for m in (2, 3):
            D = n - 2 * m
            for eps in c.EPS:
                q = Pn[(Pn.m == m) & np.isclose(Pn.eps, eps)]
                q12 = u12[(u12.m == m) & np.isclose(u12.eps, eps)]
                for d in range(0, min(4, (12 - 2 * m) // 2) + 1):
                    dp = D - d
                    a = q[(q.g == d) & (q.k <= dp)].groupby('rule').F.max().reindex(reps).fillna(0.0)
                    b = q[(q.g == dp) & (q.k <= dp)].groupby('rule').F.max().reindex(reps).fillna(0.0)
                    both = set(a.index[(a > THR) & (b > THR)])
                    one = set(a.index[(a > THR) ^ (b > THR)])
                    sa = q12[q12.g == d].groupby('rule').F.max()
                    sb = q12[q12.g == 12 - 2 * m - d].groupby('rule').F.max()
                    sec = set(sa.index[(sa > THR) & (sb > THR)])
                    extra = sec - both
                    # on 12 cells: first horizon at which the weaker direction (weaker through the gap on n cells) exceeds the threshold
                    dp12 = 12 - 2 * m - d
                    late = 0
                    for rule in extra:
                        gw = d if a[rule] <= b[rule] else dp12
                        s12 = q12[(q12.rule == rule) & (q12.g == gw) & (q12.F > THR)]
                        late += int(s12.k.min() > dp12)
                    rows.append(dict(n=n, m=m, eps=eps, d=d, horizon=dp, mutual=len(both), one_way=len(one),
                                     none=88 - len(both) - len(one), section_count_n12=len(sec), counted_in_addition=len(extra),
                                     of_these_one_way=len(extra & one), of_these_second_image_only_after_ring_closes_n12=late,
                                     classes_in_addition=' '.join(str(v) for v in sorted(extra))))
    save(pd.DataFrame(rows), 't03b_durch_die_luecke.csv')

    # ---- t03c: the classes closest to the threshold (12 cells, reference u): how safe are the counts?
    rows = []
    a12 = A[(A.n == 12) & (A.ref == 'u') & (A.d <= 4)]
    for m in (2, 3):
        for eps in c.EPS:
            q = a12[(a12.m == m) & np.isclose(a12.eps, eps)].copy()
            q['distance'] = (q.mutF - THR).abs()
            for _, r in q.sort_values('distance').head(6).iterrows():
                rows.append(dict(n=12, m=m, eps=eps, rule=int(r.rule), d=int(r.d), WF21=r.WF21, WF12=r.WF12, mutF=r.mutF,
                                 counted=int(r.mutF > THR), distance=r.distance))
    save(pd.DataFrame(rows), 't03c_schwellennah.csv')

    # ---- t04: all classes, n = 12, eps = 0.01
    for m in (2, 3):
        a = A[(A.n == 12) & (A.m == m) & np.isclose(A.eps, 0.01)]
        u = a[a.ref == 'u']
        t = pd.DataFrame({'rule': reps})
        t['lit'] = t.rule.map(dict(zip(u.rule, u.lit)))
        t['kind'] = t.rule.map(c.kind)
        t['lam_l'] = t.rule.map(c.lam_l)
        t['lam_r'] = t.rule.map(c.lam_r)
        for d in sorted(u.d.unique()):
            ud = u[u.d == d].set_index('rule')
            t[f'F21_d{d}'] = t.rule.map(ud.WF21)
            t[f'F12_d{d}'] = t.rule.map(ud.WF12)
        for d in sorted(u.d.unique()):
            ud = u[u.d == d].set_index('rule')
            t[f'mutF_d{d}'] = t.rule.map(ud.mutF)
        for d in sorted(u.d.unique()):
            ud = u[u.d == d].set_index('rule')
            t[f'mutG_d{d}'] = t.rule.map(ud.mutG)
        save(t, f't04_klassen_n12_m{m}.csv')

    # ---- t05: closest to a lossless mutual image
    u = A[A.ref == 'u'].copy()
    u['sim_m'] = u.simF / u.m
    u['mut_m'] = u.mutF / u.m
    rows = []
    for (n, eps), t in u.groupby(['n', 'eps']):
        top = t[t.sim_m >= t.sim_m.max() - 1e-9]
        top2 = t[t.mut_m >= t.mut_m.max() - 1e-9]
        rows.append(dict(n=n, eps=eps, best_same_horizon=t.sim_m.max(),
                         classes='/'.join(str(v) for v in sorted(top.rule.unique())),
                         arrangements=' '.join(f'm={a},d={b}' for a, b in sorted(set(zip(top.m, top.d)))),
                         k=int(top.k_sim.iloc[0]), self_at_k=float(top.self_sim.max()),
                         best_separate_horizons=t.mut_m.max(),
                         classes_separate='/'.join(str(v) for v in sorted(top2.rule.unique())),
                         shift_symmetric_formula=(1 - c.h2(c.eps_k(eps, n // 2))) if n % 2 == 0 else np.nan))
    save(pd.DataFrame(rows), 't05_am_naechsten.csv')

    # ---- t05c: closest by the unconditional image U = I(B1'; B2) (the loss of Definition 1 of the theory is H(B2) - U)
    UA = pd.read_csv(os.path.join(c.OUT, 'unbedingt_anordnungen.csv'))
    hs = UA.HS.where(UA.HS > 1e-6)
    UA['sim_s'], UA['mut_s'], UA['u0_s'] = UA.simU / hs, UA.mutU / hs, UA.U0 / hs
    rows = []
    for scope, sel in (('m = 2 and 3', UA), ('m = 2', UA[UA.m == 2])):
        for (ref, n, eps), t in sel.groupby(['ref', 'n', 'eps']):
            top = t[t.sim_s >= t.sim_s.max() - 1e-9]
            top2 = t[t.mut_s >= t.mut_s.max() - 1e-9]
            sh = t[t.rule.isin([15, 170])]
            xor = t[t.rule.isin([90, 105, 150])]
            rows.append(dict(scope=scope, ref=ref, n=n, eps=eps, best_same_horizon=t.sim_s.max(),
                             classes='/'.join(str(v) for v in sorted(top.rule.unique())),
                             arrangements=' '.join(f'm={a},d={b}' for a, b in sorted(set(zip(top.m, top.d)))),
                             k=int(top.k_simU.iloc[0]), share_at_k0=float(top.u0_s.max()),
                             best_separate_horizons=t.mut_s.max(),
                             classes_separate='/'.join(str(v) for v in sorted(top2.rule.unique())),
                             shifts_same_horizon=sh.sim_s.max(), shifts_separate_horizons=sh.mut_s.max(),
                             xor_same_horizon=xor.sim_s.max(), xor_separate_horizons=xor.mut_s.max()))
    save(pd.DataFrame(rows), 't05c_am_naechsten_unbedingt.csv')

    # ---- t05d: additive classes, uniform reference: is the unconditional image exactly zero at every horizon?
    # U_k = 0  <=>  im A_2 is contained in im A_1 + im A_R (checks.py: gf2_uncond); checked over preperiod and period of the
    # matrix powers, so "every horizon" means every k >= 1.
    rows = []
    for rule in (15, 60, 90, 105, 150, 170):
        for n_ in c.NS:
            for m in c.MS:
                if 2 * m > n_:
                    continue
                res = [gf2_uncond(rule, n_, m, g) for g in range(n_ - 2 * m + 1)]
                rows.append(dict(rule=rule, n=n_, m=m, arrangements=len(res), U_zero_at_every_horizon=sum(1 for r in res if not r[0]),
                                 gaps_with_image=' '.join(str(g) for g, r in enumerate(res) if r[0]),
                                 horizons_with_image=' | '.join(' '.join(str(k) for k in r[0]) for r in res if r[0]),
                                 longest_period=max(r[2] for r in res)))
    save(pd.DataFrame(rows), 't05d_additiv_unbedingt.csv')

    # ---- t05b: bounds (all n, m, eps): how close do the quantities come to the bounds
    import glob
    Pall = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(c.PROF, 'profile_n*.csv')))], ignore_index=True)
    Pall = Pall[(Pall.k >= 1) & Pall.ref.isin(['u', 'pm3'])]
    Pall['bound'] = Pall.m * (1 - Pall.eps.map(c.h2))
    HO = Z[Z.ref == 'u'].set_index(['rule', 'n', 'eps', 'm', 'g']).H_O
    Pall['H_B2'] = np.where(Pall.ref == 'u', Pall.m.astype(float),
                            HO.reindex(pd.MultiIndex.from_frame(Pall[['rule', 'n', 'eps', 'm', 'g']])).values)
    rows = []
    for ref in ('u', 'pm3'):
        q = Pall[Pall.ref == ref]
        for name, v in (('Rec / m(1-h(eps))', q.Rec / q.bound), ('(Self + F) / m(1-h(eps))', (q.Self + q.F) / q.bound),
                        ('(Self + G) / m(1-h(eps))', (q.Self + q.G) / q.bound), ('F / H(B2)', q.F / q.H_B2.where(q.H_B2 > 1e-6)),
                        ('G / H(B2)', q.G / q.H_B2.where(q.H_B2 > 1e-6))):
            i = v.idxmax()
            rows.append(dict(ref=ref, quantity=name, largest=float(v.max()), rule=int(q.loc[i, 'rule']), n=int(q.loc[i, 'n']),
                             eps=float(q.loc[i, 'eps']), m=int(q.loc[i, 'm']), g=int(q.loc[i, 'g']), k=int(q.loc[i, 'k'])))
    save(pd.DataFrame(rows), 't05b_schranken.csv')
    del Pall

    # ---- t06: one-sided classes
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            a = A[(A.n == 12) & (A.m == m) & np.isclose(A.eps, eps) & (A.ref == 'u') & A.rule.isin(FLOW_RIGHT + FLOW_LEFT)]
            for _, r in a.iterrows():
                right = r.rule in FLOW_RIGHT
                w, ag = ('12', '21') if right else ('21', '12')       # with the flow / against the flow
                rows.append(dict(rule=int(r.rule), n=12, m=m, eps=eps, d=int(r.d), dprime=int(r.dprime),
                                 flow='right' if right else 'left',
                                 first_with=int(r[f'x_first_G{w}']), first_F_with=int(r[f'x_first_Fu{w}']),
                                 WF_with=r[f'WF{w}'], WG_with=r[f'WG{w}'],
                                 first_against=int(r[f'x_first_G{ag}']), first_F_against=int(r[f'x_first_Fu{ag}']),
                                 WF_against=r[f'WF{ag}'], WG_against=r[f'WG{ag}']))
    save(pd.DataFrame(rows), 't06_einseitig.csv')

    # ---- t07: two-phase rules
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            a = A[(A.n == 12) & (A.m == m) & np.isclose(A.eps, eps) & (A.rule == 232)]
            for d in sorted(a.d.unique()):
                rec = dict(rules='23/77/178/232', n=12, m=m, eps=eps, d=int(d))
                for ref in ('u', 'pm3', 'pi'):
                    r = a[(a.d == d) & (a.ref == ref)].iloc[0]
                    rec.update({'I_B1B2': r.I_OS, 'I_B1B2_given_R': r.I_OS_R, 'H_B': r.H_O,
                                f'WF_{ref}': max(r.WF21, r.WF12), f'WG_{ref}': max(r.WG21, r.WG12)})
                rows.append(rec)
    t7 = pd.DataFrame(rows)
    # the four classes agree?
    chk = A[(A.n == 12) & A.rule.isin(c.TWO_PHASE)].groupby(['m', 'eps', 'd', 'ref'])[['I_OS', 'I_OS_R', 'WF21', 'WG21', 'WF12', 'WG12']].agg(
        lambda s: s.max() - s.min())
    print('two-phase classes: largest difference between the four classes:', float(chk.max().max()))
    save(t7, 't07_zweiphasen.csv')

    # ---- t08: encrypted images
    ek = ['rule', 'n', 'm', 'g']
    t = E.groupby(ek).agg(allF0=('zF_A', 'min'), allG0=('zG_A', 'min')).reset_index()
    enc = E[(E.zF_A == 1) & (E.zG_A == 0)].groupby(ek).size().rename('n_enc').reset_index()
    t = t.merge(enc, on=ek, how='left').fillna({'n_enc': 0})
    t['n_enc'] = t.n_enc.astype(int)
    t['full'] = (t.allF0 == 1) & (t.allG0 == 0)
    zu = Z[Z.ref == 'u'][ek + ['eps', 'WF', 'WG', 'kG']]
    rows = []
    for rule in (60, 90, 105, 150, 30, 45, 106, 154):
        for m in (2, 3):
            q = t[(t.rule == rule) & (t.m == m)]
            rec = dict(rule=rule, m=m, arrangements=len(q), F_zero_all_horizons=int(q.full.sum()),
                       some_horizon_encrypted=int((q.n_enc > 0).sum()), most_encrypted_horizons=int(q.n_enc.max()),
                       where_all=' '.join(f'n{n_}:g' + ','.join(str(g) for g in sorted(q[(q.n == n_) & q.full].g))
                                          for n_ in c.NS if q[(q.n == n_) & q.full].shape[0]))
            for eps in c.EPS:
                w = zu[np.isclose(zu.eps, eps)].merge(q[q.full][ek], on=ek)
                rec[f'maxWG_eps{eps:g}'] = float(w.WG.max()) if len(w) else np.nan
            rows.append(rec)
    save(pd.DataFrame(rows), 't08_verschluesselt.csv')
    # where is the largest G among the arrangements with F = 0 at all horizons
    full = t[t.full][ek]
    w = zu.merge(full, on=ek)
    rows = []
    for eps in c.EPS:
        for sel, name in ((w, 'all n, m'), (w[(w.n == 12) & (w.m == 2)], 'n = 12, m = 2'), (w[(w.n == 12) & (w.m == 3)], 'n = 12, m = 3')):
            q = sel[np.isclose(sel.eps, eps)]
            i = q.WG.idxmax()
            best = q[q.WG >= q.WG.max() - 1e-9]
            rows.append(dict(scope=name, eps=eps, maxWG=q.loc[i, 'WG'], k=int(q.loc[i, 'kG']), n=int(q.loc[i, 'n']), m=int(q.loc[i, 'm']),
                             classes='/'.join(str(v) for v in sorted(best.rule.unique())),
                             gaps=','.join(str(v) for v in sorted(best.g.unique())), largest_F=float(q.WF.abs().max())))
    save(pd.DataFrame(rows), 't08a_groesstes_G.csv')
    # the other reading: largest G_k at a single encrypted horizon (F_k exactly zero, G_k > 0), whatever F does at other horizons
    parts = []
    for n_ in c.NS:
        q = pd.read_csv(os.path.join(c.PROF, f'profile_n{n_}.csv'), usecols=['rule', 'n', 'eps', 'm', 'g', 'ref', 'k', 'F', 'G'])
        parts.append(q[(q.ref == 'u') & q.rule.isin([30, 45, 60, 90, 105, 106, 150, 154]) & (q.k >= 1)])
    pu = pd.concat(parts).merge(E[(E.zF_A == 1) & (E.zG_A == 0)][ek + ['k']], on=ek + ['k'])
    pu['d'] = np.minimum(pu.g, pu.n - 2 * pu.m - pu.g)
    rows = []
    for eps in c.EPS:
        for sel, name in ((pu, 'all n, m'), (pu[(pu.n == 12) & (pu.m == 2)], 'n = 12, m = 2'), (pu[(pu.n == 12) & (pu.m == 3)], 'n = 12, m = 3'),
                          (pu[pu.rule.isin([30, 45, 106, 154])], 'classes 30, 45, 106, 154: all n, m')):
            q = sel[np.isclose(sel.eps, eps)]
            best = q[q.G >= q.G.max() - 1e-9]
            rows.append(dict(scope=name, eps=eps, encrypted_horizons=len(q), maxG=float(q.G.max()),
                             k=' '.join(str(v) for v in sorted(best.k.unique())), m=' '.join(str(v) for v in sorted(best.m.unique())),
                             classes='/'.join(str(v) for v in sorted(best.rule.unique())),
                             rings=' '.join(str(v) for v in sorted(best.n.unique())), d=' '.join(str(v) for v in sorted(best.d.unique())),
                             largest_F_there=float(best.F.abs().max())))
    save(pd.DataFrame(rows), 't08c_groesstes_G_einzelhorizont.csv')
    # n = 12, m = 2: pattern per rule and gap
    rows = []
    e12 = E[(E.n == 12) & (E.m == 2)]
    p12u = P12[(P12.ref == 'u') & (P12.m == 2) & np.isclose(P12.eps, 0.01)].set_index(['rule', 'g', 'k'])
    for rule in (60, 90, 105, 150, 30, 45, 106, 154):
        for g in range(9):
            q = e12[(e12.rule == rule) & (e12.g == g)]
            ks = sorted(q[(q.zF_A == 1) & (q.zG_A == 0)].k)
            kz = sorted(q[q.zG_A == 1].k)
            gmax = max([p12u.loc[(rule, g, k), 'G'] for k in ks]) if ks else np.nan
            rows.append({'rule': rule, 'g': g, 'd': min(g, 8 - g), 'side': 'right' if g <= 4 else 'left',
                         'n_encrypted': len(ks), 'encrypted_horizons': ' '.join(str(k) for k in ks),
                         'G_zero_horizons': ' '.join(str(k) for k in kz), 'largest_G_while_F_zero_eps0.01': gmax,
                         'lemma_all': int(all(pad_lemma(rule, 12, 2, g, k) for k in ks)) if ks else np.nan})
    save(pd.DataFrame(rows), 't08b_muster_n12_m2.csv')

    # ---- t09: privacy without noise
    W = pd.read_csv(os.path.join(c.OUT, 'privat_waende.csv'))
    W['share'] = np.minimum(W.private_21, W.private_12) / W.groups
    W['share_rests'] = np.minimum(W.private_rests_21, W.private_rests_12) / W.rests
    W['walled'] = W.walled_rests / W.rests
    rows = []
    for (n, m) in ((12, 2), (12, 3), (11, 2), (10, 2), (10, 3)):
        w = W[(W.n == n) & (W.m == m)]
        for d in sorted(w.d.unique()):
            q = w[w.d == d]
            k2, k1, k34 = q[q.lit == 'K2'], q[q.lit == 'K1'], q[q.lit.isin(['K3', 'K4'])]
            rows.append(dict(n=n, m=m, d=int(d), dprime=int(q.dprime.iloc[0]), K2_classes=len(k2),
                             K2_private_in_most_states=int((k2.share > 0.5).sum()),
                             K2_not=' '.join(str(v) for v in sorted(k2[k2.share <= 0.5].rule)),
                             K2_private_in_all_states=int((k2.share == 1).sum()),
                             K1_private_in_most_states=int((k1.share > 0.5).sum()),
                             K1_private_in_all_states=int((k1.share == 1).sum()),
                             no_wall_largest_share=float(k34.share.max()),
                             K2_most_rest_states=int((k2.share_rests > 0.5).sum()),
                             violations_walled=int(q.violations.sum())))
    save(pd.DataFrame(rows), 't09a_privat_zahlen.csv')
    w = W[(W.n == 12) & (W.m == 2) & W.lit.isin(['K1', 'K2'])]
    t = w.pivot(index='rule', columns='d', values='share')
    t.columns = [f'share_d{d}' for d in t.columns]
    t2 = w.pivot(index='rule', columns='d', values='walled')
    t2.columns = [f'walled_d{d}' for d in t2.columns]
    t = t.join(t2)
    t.insert(0, 'lit', w.drop_duplicates('rule').set_index('rule').lit)
    save(t.reset_index(), 't09_privat_wandklassen_n12_m2.csv')

    # ---- t09b: images that are exactly positive but numerically invisible
    import glob as _g
    Pu = pd.concat([pd.read_csv(f) for f in sorted(_g.glob(os.path.join(c.PROF, 'profile_n*.csv')))], ignore_index=True)
    Pu = Pu[(Pu.ref == 'u') & (Pu.k >= 1)][['rule', 'n', 'eps', 'm', 'g', 'k', 'F', 'G', 'DF', 'DG']].merge(
        E[['rule', 'n', 'm', 'g', 'k', 'zG_A', 'zF_A']], on=['rule', 'n', 'm', 'g', 'k'])
    rows = []
    for eps in c.EPS:
        q = Pu[np.isclose(Pu.eps, eps)]
        pos = q[q.zG_A == 0]
        rows.append(dict(eps=eps, cases=len(q), G_exactly_zero=int((q.zG_A == 1).sum()), G_exactly_positive=len(pos),
                         positive_but_DG_below_1e12=int((pos.DG <= 1e-12).sum()),
                         positive_but_G_below_1e12_bit=int((pos.G <= 1e-12).sum()),
                         positive_but_G_below_001_bit=int((pos.G <= 0.01).sum()),
                         largest_DG_on_exact_zeros=float(q[q.zG_A == 1].DG.max()),
                         F_exactly_zero=int((q.zF_A == 1).sum()), F_zero_G_positive=int(((q.zF_A == 1) & (q.zG_A == 0)).sum())))
    save(pd.DataFrame(rows), 't09b_unsichtbar.csv')
    del Pu

    # ---- t06b: one-sided classes with the flow: is the image permanent from the first horizon k = d + 1 on?  (exact tests, all rings)
    rows = []
    for rule in FLOW_RIGHT + FLOW_LEFT:
        e = E[E.rule == rule].copy()
        D = e.n - 2 * e.m
        e['d_with'] = (D - e.g) if rule in FLOW_RIGHT else e.g           # gap between source (upstream) and observer
        late = e[e.k >= e.d_with + 1]
        first = e[e.k == e.d_with + 1]
        rows.append(dict(rule=rule, flow='right' if rule in FLOW_RIGHT else 'left', additive=int(c.additive(rule)),
                         arrangements=int(e.groupby(['n', 'm', 'g']).ngroups), G_positive_at_first_horizon=int((first.zG_A == 0).sum()),
                         cases_from_first_horizon_on=len(late), G_zero_later=int(late.zG_A.sum()), F_zero_later=int(late.zF_A.sum())))
    save(pd.DataFrame(rows), 't06b_mit_dem_fluss.csv')
    ex = E[(E.n == 12) & (E.m == 2)]
    rows = []
    for rule, g, what in ((170, 1, 'with the flow, d = 1'), (15, 7, 'with the flow, d = 1'), (60, 8, 'with the flow, d = 0'),
                          (60, 4, 'd = 4 (symmetric)')):
        q = ex[(ex.rule == rule) & (ex.g == g)]
        rows.append(dict(rule=rule, n=12, m=2, g=g, arrangement=what, G_positive_at_k=' '.join(str(k) for k in q[q.zG_A == 0].k),
                         F_positive_at_k=' '.join(str(k) for k in q[q.zF_A == 0].k)))
    save(pd.DataFrame(rows), 't06c_beispiele_mit_dem_fluss.csv')

    # ---- t13: other readings of the parameters that the section does not name: which of them give the section's number?
    rows = []

    def lesart(number, reading, value, fits):
        rows.append(dict(number=number, reading=reading, value=value, gives_the_number=int(bool(fits))))
    DOC10 = {0.01: [82, 74, 53, 42, 46], 0.1: [80, 42, 8, 7, 10]}
    u48 = P48[(P48.ref == 'u')]
    okK = [K_ for K_ in range(1, 49) if all(mutual_counts(u48, 12, 2, e_, kmax=K_) == DOC10[e_] for e_ in DOC10)]
    lesart('ten counts', 'F under u, threshold 0.01 bit: horizon limits K (k <= K) that give all ten counts', f'{min(okK)} to {max(okK)}',
           okK == list(range(min(okK), max(okK) + 1)))
    lo, hi = 0.0, 9.0
    for e_ in DOC10:
        q = u12[(u12.m == 2) & np.isclose(u12.eps, e_)]
        for d in range(5):
            v = np.minimum(q[q.g == d].groupby('rule').F.max(), q[q.g == 8 - d].groupby('rule').F.max()).sort_values(ascending=False)
            hi, lo = min(hi, v.iloc[DOC10[e_][d] - 1]), max(lo, v.iloc[DOC10[e_][d]])
    lesart('ten counts', 'F under u, k <= 24: thresholds t that give all ten counts (lower end included, upper end excluded)',
           f'{lo:.5f} to {hi:.5f} bit', lo < 0.01 <= hi or lo <= 0.01 < hi)
    for name, vals in (('G instead of F', [mutual_counts(u12, 12, 2, e_, col='G') for e_ in DOC10]),
                       ('both images at the same horizon', [same_counts(u12, 12, 2, e_) for e_ in DOC10])):
        lesart('ten counts', f'under u, 0.01 bit, k <= 24: {name}', '; '.join(', '.join(str(v) for v in vv) for vv in vals),
               vals == list(DOC10.values()))
    for ref in ('pi', 'pm3', 'pm2', 'pc'):
        vals = [mutual_counts(P12[P12.ref == ref], 12, 2, e_) for e_ in DOC10]
        lesart('ten counts', f'F under the reference {ref}, 0.01 bit, k <= 24', '; '.join(', '.join(str(v) for v in vv) for vv in vals),
               vals == list(DOC10.values()))
    a2 = A[(A.n == 12) & (A.m == 2) & np.isclose(A.eps, 0.01)]
    for ref in ('pm3', 'pc', 'pm2', 'pi', 'u'):
        for col, name in (('mutF', 'F'), ('mutG', 'G'), ('simF', 'F at one common horizon')):
            ks = []
            for d in range(5):
                q = a2[(a2.ref == ref) & (a2.d == d) & (a2[col] > THR) & a2.e_min.notna()]
                ks.append(q.e_min.max())
            lesart('kink 0.704 from d = 2 on', f'reference {ref}, mutual image by {name}: kink at d = 0, 1, 2, 3, 4',
                   ', '.join(f'{v:.4f}' for v in ks), all(f'{v:.3f}' == '0.704' for v in ks[2:]) and f'{ks[1]:.3f}' != '0.704')
    a7 = A[(A.rule == 7) & (A.n == 12) & (A.m == 3) & np.isclose(A.eps, 0.01)]
    for ref in ('pm3', 'u', 'pc', 'pm2', 'pi'):
        for col, name in (('mutF', 'F'), ('mutG', 'G'), ('simF', 'F at one common horizon')):
            v = a7[a7.ref == ref].sort_values('d')[col].tolist()
            lesart('rule 7: 0.661 bit', f'reference {ref}, mutual image by {name}: d = 0, 1, 2, 3', ', '.join(f'{x:.4f}' for x in v),
                   any(f'{x:.3f}' == '0.661' for x in v))
    tw = []
    for n_ in c.NS:
        st = pd.read_csv(os.path.join(c.PROF, f'stat_n{n_}.csv'))
        st = st[st.rule.isin(c.TWO_PHASE) & np.isclose(st.eps, 0.01)]
        st = st[st.g <= (st.n - 2 * st.m) - st.g]
        tw.append(st)
    tw = pd.concat(tw)
    for col, target, nd in (('I_OS', '0.643', 3), ('I_OS_R', '0.0023', 4)):
        hit = tw[[f'{v:.{nd}f}' == target for v in tw[col]]]
        where = sorted({(int(r.n), int(r.m), int(r.g)) for r in hit.itertuples()})
        lesart(f'two-phase rules: {target} bit', f'rings, block sizes and gaps (n, m, d) at eps = 0.01 on which the value rounds to {target} '
               f'(for at least one of the four classes)', ' '.join(f'({a},{b},{d})' for a, b, d in where), (12, 2, 1) in where)
        part = sorted({(int(r.n), int(r.m), int(r.g)) for r in hit.itertuples()
                       if len(hit[(hit.n == r.n) & (hit.m == r.m) & (hit.g == r.g)]) < 4})
        lesart(f'two-phase rules: {target} bit', 'of these, only for some of the four classes (which)',
               '; '.join(f'({a},{b},{d}): ' + ' '.join(str(int(v)) for v in sorted(hit[(hit.n == a) & (hit.m == b) & (hit.g == d)].rule))
                         for a, b, d in part) or 'none', 0)
    Pr = pd.read_csv(os.path.join(c.OUT, 'privat_ohne_rauschen.csv'))
    lit = dict(zip(Z.rule, Z.lit))
    Pr = Pr[Pr.rule.map(lit) == 'K2'].copy()
    Pr['d'] = np.minimum(Pr.g, Pr.n - 2 * Pr.m - Pr.g)
    Pr['s'] = Pr.private_groups / Pr.groups
    tt = Pr.groupby(['n', 'm', 'd', 'rule']).s.agg(['min', 'max', 'mean']).reset_index()
    for col, name in (('min', 'in both directions'), ('max', 'in at least one direction'), ('mean', 'in the mean of the two directions')):
        cnts = tt.assign(ok=tt[col] > 0.5).groupby(['n', 'm', 'd']).ok.sum()
        where = [k_ for k_, v in cnts.items() if v == 23]
        lesart('23 of 24 wall classes', f'K2 classes private in more than half of the states {name}: arrangements (n, m, d) with exactly 23',
               ' '.join(f'({a},{b},{d})' for a, b, d in where), (12, 2, 3) in where and (12, 2, 4) in where)
    save(pd.DataFrame(rows), 't13_lesarten.csv')

    # ---- t10: trade-off
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            for ref in ('u', 'pm3'):
                a = A[(A.n == 12) & (A.m == m) & np.isclose(A.eps, eps) & (A.ref == ref)]
                for d, q in a.groupby('d'):
                    s = q[(q.mutF > THR) & q.e_min.notna()]
                    i = s.e_min.idxmax()
                    top = s[s.e_min >= s.e_min.max() - 1e-9]
                    rows.append(dict(n=12, m=m, eps=eps, ref=ref, d=int(d), kink=s.loc[i, 'e_min'],
                                     classes='/'.join(str(v) for v in sorted(top.rule)), mutual_image=s.loc[i, 'mutF'],
                                     classes_with_mutual_image=len(s), bound=1 - 1 / (2 * m),
                                     above_bound=' '.join(str(v) for v in sorted(q[q.e_min > 1 - 1 / (2 * m) + 1e-12].rule)),
                                     above_bound_with_image=' '.join(str(v) for v in sorted(
                                         q[(q.e_min > 1 - 1 / (2 * m) + 1e-12) & (q.mutF > THR)].rule))))
    save(pd.DataFrame(rows), 't10_knick.csv')
    for m in (2, 3):
        a = A[(A.n == 12) & (A.m == m) & np.isclose(A.eps, 0.01)]
        zz = Z[(Z.n == 12) & (Z.m == m) & np.isclose(Z.eps, 0.01)]
        t = pd.DataFrame({'rule': reps})
        t['e_u'] = t.rule.map(zz[(zz.ref == 'u') & (zz.g == 1)].set_index('rule').e)
        t['e_pm3_d0'] = t.rule.map(zz[(zz.ref == 'pm3') & (zz.g == 0)].set_index('rule').e)
        t['e_pm3'] = t.rule.map(zz[(zz.ref == 'pm3') & (zz.g == 1)].set_index('rule').e)
        t['e_pi'] = t.rule.map(zz[(zz.ref == 'pi') & (zz.g == 1)].set_index('rule').e)
        for ref in ('u', 'pm3'):
            for d in sorted(a.d.unique()):
                t[f'mutF_{ref}_d{d}'] = t.rule.map(a[(a.ref == ref) & (a.d == d)].set_index('rule').mutF)
        save(t, f't10b_zielkonflikt_n12_m{m}.csv')
    print('fertig')
