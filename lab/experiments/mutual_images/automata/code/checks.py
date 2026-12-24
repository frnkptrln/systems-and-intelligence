"""checks.py -- checks of the computation (Table 1 of the report).  Writes checks.csv.

Closed formulas, identities, comparison with the self-image study, independent methods (dense matrix, forward
batch), symmetries on non-representatives, exact zero tests.
usage: python3 checks.py
"""
import io
import os
import subprocess

import numpy as np
import pandas as pd

import common as c
from analysis import load

ROWS = []


def add(name, quant, cases, dev, tol, ok=None):
    ROWS.append(dict(check=name, quantities=quant, cases=int(cases), largest_deviation=float(dev), tolerance=tol,
                     passed='yes' if (ok if ok is not None else dev <= tol) else 'NO'))
    print(ROWS[-1], flush=True)


def lin_parts(rule):
    a0 = c.f(rule, 0, 0, 0)
    return c.f(rule, 1, 0, 0) ^ a0, c.f(rule, 0, 1, 0) ^ a0, c.f(rule, 0, 0, 1) ^ a0


def rank_gf2(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        p = max(rows)
        rows.remove(p)
        rk += 1
        hb = p.bit_length() - 1
        rows = [r ^ p if (r >> hb) & 1 else r for r in rows]
        rows = [r for r in rows if r]
    return rk


def gf2_criterion(rule, n, m, K=24):
    """additive rules: G_k = 0 iff A_S = 0; F_k = 0 (uniform reference) iff Im(A_S) is contained in Im(A_R),
    where O_{t+k} = A_O b1 + A_S b2 + A_R r + const + noise over GF(2)."""
    al, ac, ar = lin_parts(rule)
    rows = [1 << i for i in range(n)]
    out = {}
    for k in range(1, K + 1):
        rows = [(rows[(i - 1) % n] if al else 0) ^ (rows[i] if ac else 0) ^ (rows[(i + 1) % n] if ar else 0)
                for i in range(n)]
        for g in range(n - 2 * m + 1):
            Sm = ((1 << m) - 1) << (m + g)
            Rm = ((1 << n) - 1) & ~Sm & ~((1 << m) - 1)
            AS = [rows[i] & Sm for i in range(m)]
            AR = [rows[i] & Rm for i in range(m)]
            out[(g, k)] = (int(all(a == 0 for a in AS)), int(rank_gf2(AR) == rank_gf2([a | b for a, b in zip(AR, AS)])))
    return out


def additive_closed_form(rule, n, m, K=24):
    """Additive rules, uniform reference, independent of the C programs.
    O_{t+k} = A_O b1 + A_S b2 + A_R r + const + xi over GF(2).  xi is a sum of independent noise bits; the bit added to
    cell c after the step t+k-j reaches the cells of O given by column c of the j-th power of the rule's matrix (its
    "pattern").  The law of xi follows from its Fourier coefficients phi(a) = (1 - 2 eps)^(number of noise bits whose
    pattern has odd overlap with a).  With uniform independent b1, b2, r the law of O_{t+k} given some of them is the
    law of xi averaged over the span of the columns of the others, hence
        Rec = H(all) - H(xi),  Self = H(all) - H(S, R),  F = H(S, R) - H(R),  G = H(S) - H(xi),
        U = I(O_{t+k}; S_t) = H(all) - H(O, R)     (unconditional image of unbedingt.c),
    where H(C) is the entropy of the law of xi averaged over the span of the columns in C.
    Returns {(eps, g, k): (Rec, Self, F, G, U)}."""
    al, ac, ar = lin_parts(rule)
    rows = [1 << i for i in range(n)]
    M = 1 << m
    par = [[bin(a & v).count('1') & 1 for v in range(M)] for a in range(M)]
    cnt = [0] * M
    out = {}

    def span(vecs):
        sp = {0}
        for v in vecs:
            if v not in sp:
                sp |= {x ^ v for x in sp}
        return sorted(sp)

    def ent(p):
        p = p[p > 0]
        return float(-(p * np.log2(p)).sum())

    for k in range(1, K + 1):
        for cell in range(n):       # noise that still has k-1 steps to go: patterns from the rows before the update
            pat = sum(((rows[i] >> cell) & 1) << i for i in range(m))
            for a in range(M):
                cnt[a] += par[a][pat]
        rows = [(rows[(i - 1) % n] if al else 0) ^ (rows[i] if ac else 0) ^ (rows[(i + 1) % n] if ar else 0)
                for i in range(n)]
        cols = [sum(((rows[i] >> cell) & 1) << i for i in range(m)) for cell in range(n)]
        for eps in c.EPS:
            phi = [(1 - 2 * eps) ** cnt[a] for a in range(M)]
            pxi = np.array([sum((-1) ** par[a][v] * phi[a] for a in range(M)) / M for v in range(M)])

            def H(cells):
                sp = span([cols[x] for x in cells])
                return ent(np.array([np.mean([pxi[w ^ v] for v in sp]) for w in range(M)]))
            hxi = ent(pxi)
            O = list(range(m))
            for g in range(n - 2 * m + 1):
                S = list(range(m + g, 2 * m + g))
                R = [x for x in range(n) if x not in O and x not in S]
                h_all, h_sr, h_r, h_s = H(O + S + R), H(S + R), H(R), H(S)
                out[(eps, g, k)] = (h_all - hxi, h_all - h_sr, h_sr - h_r, h_s - hxi, h_all - H(O + R))
    return out


def gf2_uncond(rule, n, m, g):
    """Additive rules, uniform reference: the unconditional image U_k = I(O_{t+k}; S_t) is zero if and only if
    im A_S is contained in im A_O + im A_R (then the law of O_{t+k} given b2 does not depend on b2; same Fourier
    argument as for F).  Returns (horizons k with U_k > 0 within one run through preperiod and period of the matrix
    powers, first index of the repeat, period); an empty list means: zero at every horizon k >= 1."""
    al, ac, ar = lin_parts(rule)
    rows = [1 << i for i in range(n)]
    Sm = ((1 << m) - 1) << (m + g)
    seen, pos, k = {}, [], 0
    while True:
        rows = [(rows[(i - 1) % n] if al else 0) ^ (rows[i] if ac else 0) ^ (rows[(i + 1) % n] if ar else 0)
                for i in range(n)]
        k += 1
        key = tuple(rows)
        if key in seen:
            return pos, seen[key], k - seen[key]
        seen[key] = k
        if rank_gf2([rows[i] & ~Sm for i in range(m)]) != rank_gf2([rows[i] for i in range(m)]):
            pos.append(k)


def gf2_full_period(rule, n, m, g):
    """Additive rules: the criterion of gf2_criterion over preperiod and period of the matrix powers.
    Returns (F_k = 0 at every horizon k >= 1, G_k > 0 at some horizon)."""
    al, ac, ar = lin_parts(rule)
    rows = [1 << i for i in range(n)]
    Sm = ((1 << m) - 1) << (m + g)
    Rm = ((1 << n) - 1) & ~Sm & ~((1 << m) - 1)
    seen, allF0, anyG = set(), True, False
    while True:
        rows = [(rows[(i - 1) % n] if al else 0) ^ (rows[i] if ac else 0) ^ (rows[(i + 1) % n] if ar else 0)
                for i in range(n)]
        key = tuple(rows)
        if key in seen:
            return allF0, anyG
        seen.add(key)
        AS = [rows[i] & Sm for i in range(m)]
        AR = [rows[i] & Rm for i in range(m)]
        anyG = anyG or any(AS)
        allF0 = allF0 and rank_gf2(AR) == rank_gf2([a | b for a, b in zip(AR, AS)])


def pad_lemma(rule, n, m, g, k):
    """one-time pad: sufficient condition for F_k = 0 under the uniform reference (permutive rules)"""
    D = n - 2 * m
    dl = D - g
    if not (m + 2 * k <= n and k >= m):
        return False
    if c.lam_l(rule) == 1 and (k <= dl or k >= dl + 2 * m):
        return True
    if c.lam_r(rule) == 1 and (k <= g or k >= g + 2 * m):
        return True
    return False


def cone_first(rule, n, m, g):
    """first horizon at which S(g) lies in the dependency cone of O; -1 if never"""
    D = n - 2 * m
    cand = []
    if c.lam_r(rule) > 0:
        cand.append(g + 1)
    if c.lam_l(rule) > 0:
        cand.append(D - g + 1)
    return min(cand) if cand else -1


if __name__ == '__main__':
    os.makedirs(c.SCRATCH, exist_ok=True)
    P, S = load()
    P['hk'] = [1 - c.h2(c.eps_k(e, k)) for e, k in zip(P.eps, P.k)]
    P['D'] = P.n - 2 * P.m
    QS = ['Rec', 'Self', 'F', 'G', 'FR']

    # 1. rule 204
    t = P[P.rule == 204]
    dev = max((t.Self - t.m * t.hk).abs().max(), (t.Rec - t.m * t.hk).abs().max(), t.F.abs().max(), t.G.abs().max(),
              t.FR.abs().max())
    add('Rule 204: Self = Rec = m(1 - h(eps_k)), F = G = FR = 0 (all references)', 'Rec, Self, F, G, FR', len(t), dev, 1e-9)
    # 2. rule 0
    t = P[(P.rule == 0) & (P.k >= 1)]
    add('Rule 0: everything 0 for k >= 1 (all references)', 'Rec, Self, F, G, FR', len(t), t[QS].abs().max().max(), 1e-9)
    # 3. shifts
    for rule, sgn in ((170, +1), (15, -1)):
        t = P[(P.rule == rule) & (P.ref == 'u')].copy()
        ov_o, ov_s = [], []
        for n, m, g, k in zip(t.n, t.m, t.g, t.k):
            cells = {(sgn * k + i) % n for i in range(m)}
            ov_o.append(len(cells & set(range(m))))
            ov_s.append(len(cells & {m + g + i for i in range(m)}))
        t['po'] = np.array(ov_o) * t.hk
        t['ps'] = np.array(ov_s) * t.hk
        dev = max((t.Self - t.po).abs().max(), (t.F - t.ps).abs().max(), (t.G - t.ps).abs().max(),
                  (t.FR - (t.m * t.hk - t.po - t.ps)).abs().max(), (t.Rec - t.m * t.hk).abs().max())
        add(f'Rule {rule}: overlap formula (shift), uniform reference', 'Rec, Self, F, G, FR', len(t), dev, 1e-9)
    # 3b. additive rules: closed form over GF(2) (Fourier), independent of the C programs
    pu = P[(P.ref == 'u') & (P.k >= 1)]
    UB = pd.concat([pd.read_csv(os.path.join(c.PROF, f'unbedingt_n{n_}.csv')) for n_ in c.NS], ignore_index=True)
    uu = UB[(UB.ref == 'u') & (UB.k >= 1)]
    dev, cases, devU, casesU = 0.0, 0, 0.0, 0
    for rule in [r for r in c.reps() if c.additive(r)]:
        pr, ur = pu[pu.rule == rule], uu[uu.rule == rule]
        for n_ in c.NS:
            for m_ in c.MS:
                if 2 * m_ > n_:
                    continue
                cf = additive_closed_form(rule, n_, m_)
                t = pr[(pr.n == n_) & (pr.m == m_)]
                pred = np.array([cf[(min(c.EPS, key=lambda e: abs(e - eps)), g, k)] for eps, g, k in zip(t.eps, t.g, t.k)])
                dev = max(dev, float(np.abs(t[['Rec', 'Self', 'F', 'G']].to_numpy() - pred[:, :4]).max()))
                cases += 4 * len(t)
                t = ur[(ur.n == n_) & (ur.m == m_)]
                pred = np.array([cf[(min(c.EPS, key=lambda e: abs(e - eps)), g, k)][4] for eps, g, k in zip(t.eps, t.g, t.k)])
                devU = max(devU, float(np.abs(t.U.to_numpy() - pred).max()))
                casesU += len(t)
    add('Additive classes (0, 15, 51, 60, 90, 105, 150, 170, 204): closed form over GF(2), uniform reference',
        'Rec, Self, F, G', cases, dev, 1e-9)
    # 3c. the unconditional image U = I(B1'; B2) of unbedingt.c
    add('Unconditional image, additive classes: closed form over GF(2), uniform reference', 'U', casesU, devU, 1e-9)
    mm = UB.merge(P[['rule', 'n', 'eps', 'm', 'g', 'ref', 'k', 'F']], on=['rule', 'n', 'eps', 'm', 'g', 'ref', 'k'],
                  suffixes=('', '_w'))
    add('Unconditional image: F recomputed by unbedingt.c agrees with wechsel.c (u, pi, pm3)', 'F', len(mm),
        float((mm.F - mm.F_w).abs().max()), 1e-10, ok=bool(len(mm) == len(UB) and (mm.F - mm.F_w).abs().max() <= 1e-10))
    k0 = UB[(UB.ref == 'pi') & (UB.k == 0)].merge(S[['rule', 'n', 'eps', 'm', 'g', 'I_OS']], on=['rule', 'n', 'eps', 'm', 'g'])
    add('Unconditional image at k = 0 under pi equals I(B1;B2) of the stationary rows', 'U', len(k0),
        float((k0.U - k0.I_OS).abs().max()), 1e-10)
    pr_ = UB[UB.ref.isin(['u', 'pm3']) & (UB.k >= 1)]
    add('Unconditional image: U <= F under product references (u, pm3); U >= 0', 'largest excess', len(pr_),
        max(0.0, float((pr_.U - pr_.F).max()), float(-UB.U.min())), 1e-10)
    t = P[P.rule.isin([15, 170])]
    w = t.pivot_table(index=['rule', 'n', 'eps', 'm', 'g', 'k'], columns='ref', values=QS)
    dev = max((w[q][r] - w[q]['u']).abs().max() for q in QS for r in ('pi', 'pm3', 'pm2', 'pc'))
    add('Rules 15, 170: all references agree with u (pi uniform)', 'Rec, Self, F, G, FR', len(w) * 4, dev, 1e-9)
    # 4. closed form k = 1
    k1 = P[(P.k == 1) & (P.ref == 'u')].copy()
    ll, lr = k1.rule.map(c.lam_l), k1.rule.map(c.lam_r)
    pred = np.where(k1.D == 0, (ll + lr), np.where(k1.g == 0, lr, np.where(k1.g == k1.D, ll, 0.0))) * k1.hk
    add('Adjacent blocks, k = 1: F = G = lam_r (1 - h(eps)) and lam_l (1 - h(eps)); zero for d >= 1',
        'F, G (u)', len(k1), max((k1.F - pred).abs().max(), (k1.G - pred).abs().max()), 1e-9)
    # 5. light cone
    t = P[(P.k >= 1) & (P.k <= np.minimum(P.g, P.D - P.g))]
    add('Light cone: G = 0 for k <= min(d, d\') (all references)', 'G, DG', len(t), max(t.G.abs().max(), t.DG.max()), 1e-12)
    tp = t[t.ref.isin(['u', 'pm3', 'pc'])]
    add('Light cone: F = 0 for k <= min(d, d\') (product references u, pm3, pc)', 'F, DF', len(tp),
        max(tp.F.abs().max(), tp.DF.max()), 1e-12)
    tn = t[t.ref.isin(['pi', 'pm2'])]
    add('For comparison, not a check: largest F inside the light cone under pi and pm2 (correlation, no image)',
        'F', len(tn), tn.F.max(), float('inf'))
    # 6. self-image study
    Zo = pd.read_csv(os.path.join(c.REPO, 'lab/experiments/self_image/automata/zusammenfassung.csv'))
    Zo = Zo[Zo.m.isin([2, 3])]
    KEY = ['rule', 'n', 'eps', 'm']
    g0 = P[P.g == 0]

    def at(ref, k):
        return g0[(g0.ref == ref) & (g0.k == k)].set_index(KEY)
    pi1, u1, ap1 = at('pi', 1), at('u', 1), at('pm2', 1)
    T = pd.DataFrame(index=pi1.index)
    T['I1'], T['Z'] = pi1.Rec, pi1.FR + pi1.G
    T['e'] = np.where(pi1.Rec >= 0.01, pi1.Self / pi1.Rec, np.nan)
    T['I1_u'], T['Z_u'] = u1.Rec, u1.FR + u1.G
    T['e_u'] = np.where(u1.Rec >= 0.01, u1.Self / u1.Rec, np.nan)
    T['Z_ap'] = ap1.FR + ap1.G
    T['e_ap'] = np.where(ap1.Rec >= 0.01, ap1.Self / ap1.Rec, np.nan)
    for ref, name in (('u', 'W_u'), ('pi', 'W_pi'), ('pm2', 'W_ap')):
        q = g0[(g0.ref == ref) & (g0.k >= 1)]
        T[name] = (q.FR + q.G).groupby([q[k] for k in KEY]).max()
    st = S[S.g == 0].set_index(KEY)
    T['C'], T['H_B'], T['H_pi'] = st.I_OE, st.H_O, st.H_pi
    T = T.reset_index().merge(Zo, on=KEY, suffixes=('', '_old'))
    for q in ('I1', 'Z', 'e', 'I1_u', 'Z_u', 'e_u', 'Z_ap', 'e_ap', 'W_u', 'W_pi', 'W_ap', 'C', 'H_B', 'H_pi'):
        d = (T[q] - T[q + '_old']).abs()
        same_nan = bool((T[q].isna() == T[q + '_old'].isna()).all())
        add(f'Self-image study (m = 2, 3; n = 6..12): {q}', q, len(T), float(np.nanmax(d)), 1e-10,
            ok=bool(np.nanmax(d) <= 1e-10 and same_nan))
    # 7. chain rule, bounds
    kk = P[P.k >= 1]
    add('Chain rule Rec = Self + FR + G', 'Rec - Self - FR - G', len(kk), (kk.Rec - kk.Self - kk.FR - kk.G).abs().max(), 1e-10)
    add('Capacity: Rec <= m (1 - h(eps))', 'largest excess', len(kk), max(0.0, (kk.Rec - kk.m * (1 - kk.eps.map(c.h2))).max()), 1e-10)
    add('Own memory plus image: Self + F <= Rec and Self + G <= Rec', 'largest excess', len(kk),
        max(0.0, (kk.Self + kk.F - kk.Rec).max(), (kk.Self + kk.G - kk.Rec).max()), 1e-10)
    pr = kk[kk.ref.isin(['u', 'pm3', 'pc'])]
    add('Product references (u, pm3, pc): F <= G', 'largest excess', len(pr), max(0.0, (pr.F - pr.G).max()), 1e-10)
    add('Non-negativity (rounding only)', 'most negative value', len(kk), max(0.0, -kk[QS].min().min()), 1e-10)
    # 8. stationary symmetry and residuals
    s2 = S.assign(g2=S.n - 2 * S.m - S.g).merge(S, left_on=['rule', 'n', 'eps', 'm', 'g2'], right_on=['rule', 'n', 'eps', 'm', 'g'])
    add('Stationary: I(B1;B2) and I(B1;B2|R) symmetric under d <-> d\'', 'I_OS, I_OS_R', len(s2),
        max((s2.I_OS_x - s2.I_OS_y).abs().max(), (s2.I_OS_R_x - s2.I_OS_R_y).abs().max()), 1e-10)
    R = pd.concat([pd.read_csv(os.path.join(c.PROF, f'pi_residuals_n{n}.csv')) for n in c.NS])
    add('Residual ||pi P - pi||_1 (recomputed by wechsel)', 'all pi', len(R), R.residual_L1.max(), 1e-12)
    # 9. dense matrix
    for args in (('110', '7', '0.1', '3', '6'), ('73', '8', '0.01', '2', '6'), ('184', '6', '0.001', '2', '8'),
                 ('232', '6', '0.01', '3', '5'), ('30', '8', '0.01', '3', '5')):
        r = subprocess.run(['python3', os.path.join(c.CODE, 'dense_check.py'), *args], capture_output=True, text=True)
        ln = [x for x in r.stdout.splitlines() if x.startswith('rule')][0]
        devs = [float(x.split('=')[1]) for x in ln.split('largest deviations:')[1].split()]
        n_, m_, K_ = int(args[1]), int(args[3]), int(args[4])
        add(f'Dense transition matrix: rule {args[0]}, n = {args[1]}, eps = {args[2]}, m = {args[3]}, k <= {args[4]}',
            'Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3)',
            (n_ - 2 * m_ + 1) * 5 * (K_ + 1) * 7 + (n_ - 2 * m_ + 1) * 3 * (K_ + 1), max(devs), 1e-9)
    # 10. forward batch on 12 cells
    fc = pd.read_csv(os.path.join(c.OUT, 'forward_check.csv'))
    for _, r in fc.iterrows():
        add(f'Forward batch (numpy): rule {int(r.rule)}, n = {int(r.n)}, eps = {r.eps:g}, m = {int(r.m)}, k <= {int(r.K)}',
            'Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi)', int(r.cases) * 5 + int(r.cases_U),
            max(r.dev_Rec, r.dev_Self, r.dev_F, r.dev_G, r.dev_FR, r.dev_U), 1e-9)
    # 11. reflection and complement on non-representatives
    n = 9
    dev, cases = 0.0, 0
    for rep in (110, 30, 2, 7, 184, 73, 60, 22, 170, 46):
        base = P[(P.rule == rep) & (P.n == n)].set_index(['eps', 'm', 'g', 'ref', 'k'])
        for mem in c.members(rep):
            if mem == rep:
                continue
            mirror = mem in (c.reflect(rep), c.reflect(c.complement(rep))) and mem != c.complement(rep)
            for eps in c.EPS:
                f = os.path.join(c.SCRATCH, f'pi_sym_{mem}_{n}_{eps:g}.bin')
                subprocess.run([os.path.join(c.CODE, 'pi_gth'), str(mem), str(n), repr(eps), f], capture_output=True)
                r = subprocess.run([os.path.join(c.CODE, 'wechsel'), str(mem), str(n), repr(eps), f, str(c.K), '2,3'],
                                   capture_output=True, text=True)
                os.remove(f)
                d = pd.read_csv(io.StringIO('\n'.join(x[2:] for x in r.stdout.splitlines() if x.startswith('K,'))),
                                names='rule,n,eps,m,g,ref,k,Rec,Self,F,G,FR,DF,DG'.split(','))
                if mirror:
                    d['g'] = (n - 2 * d.m) - d.g
                d = d.set_index(['eps', 'm', 'g', 'ref', 'k'])
                b = base.loc[d.index]
                dev = max(dev, float((d[QS] - b[QS]).abs().max().max()))
                cases += len(d) * 5
    add('Reflection and complement: non-representatives of 10 classes on 9 cells', 'Rec, Self, F, G, FR; 5 references',
        cases, dev, 1e-9)
    # 12. exact zero tests
    E = pd.read_csv(os.path.join(c.OUT, 'exakt_nullen.csv'))
    add('Exact tests: eps = 1/4 (CRT) and identity in eps (random residues) agree', 'zG, zF', len(E) * 2,
        int(((E.zG_A != E.zG_B) | (E.zF_A != E.zF_B)).sum()), 0)
    fg = E[E.zG_A == 0].groupby(['rule', 'n', 'm', 'g']).k.min()
    allg = E.groupby(['rule', 'n', 'm', 'g']).size().index
    first = pd.Series(-1, index=allg)
    first.loc[fg.index] = fg
    cone = pd.Series([cone_first(*t) for t in allg], index=allg)
    add('Exact: first horizon with G > 0 = entry of S into the dependency cone of O', 'first horizon', len(allg),
        int((first != cone).sum()), 0)
    E['cone'] = [cone.loc[(r, n_, m_, g)] for r, n_, m_, g in zip(E.rule, E.n, E.m, E.g)]
    out = E[(E.cone < 0) | (E.k < E.cone)]
    add('Exact: G = 0 at every horizon before the cone is entered', 'zG', len(out), int((out.zG_A == 0).sum()), 0)
    nonadd = E[~E.rule.map(c.additive) & (E.cone > 0) & (E.k >= E.cone)]
    add('Exact: non-additive classes have G > 0 at every horizon from the entry on', 'zG', len(nonadd),
        int((nonadd.zG_A == 1).sum()), 0)
    bad, tot = 0, 0
    for rule in [r for r in c.reps() if c.additive(r)]:
        for n_ in c.NS:
            for m_ in c.MS:
                if 2 * m_ > n_:
                    continue
                cr = gf2_criterion(rule, n_, m_)
                e = E[(E.rule == rule) & (E.n == n_) & (E.m == m_)]
                for g, k, zg, zf in zip(e.g, e.k, e.zG_A, e.zF_A):
                    tot += 1
                    bad += cr[(g, k)] != (zg, zf)
    add('Additive classes: GF(2) criterion (A_S = 0; Im A_S in Im A_R) against the exact tests', 'zG, zF', tot, bad, 0)
    # all horizons, not only k <= 24: the criterion over preperiod and period of the matrix powers
    bad, tot = 0, 0
    for rule in (15, 60, 90, 105, 150, 170):
        for n_ in c.NS:
            for m_ in c.MS:
                if 2 * m_ > n_:
                    continue
                for g in range(n_ - 2 * m_ + 1):
                    allF0, anyG = gf2_full_period(rule, n_, m_, g)
                    e = E[(E.rule == rule) & (E.n == n_) & (E.m == m_) & (E.g == g)]
                    tot += 1
                    bad += (allF0 and anyG) != bool((e.zF_A == 1).all() and (e.zG_A == 0).any())
    add('Additive classes: "F = 0 at all horizons, G > 0 at some" for k <= 24 is the same set as over the full period',
        'arrangements', tot, bad, 0)
    # unconditional image of the additive classes: exact criterion against the computed values
    uu = UB[(UB.ref == 'u') & (UB.k >= 1)]
    small, bad, tot = 9.0, 0, 0
    for rule in [r for r in c.reps() if c.additive(r)]:
        al, ac, ar = lin_parts(rule)
        for n_ in c.NS:
            for m_ in c.MS:
                if 2 * m_ > n_:
                    continue
                for g in range(n_ - 2 * m_ + 1):
                    rows = [1 << i for i in range(n_)]
                    Sm = ((1 << m_) - 1) << (m_ + g)
                    posk = set()
                    for k in range(1, c.K + 1):
                        rows = [(rows[(i - 1) % n_] if al else 0) ^ (rows[i] if ac else 0) ^ (rows[(i + 1) % n_] if ar else 0)
                                for i in range(n_)]
                        if rank_gf2([rows[i] & ~Sm for i in range(m_)]) != rank_gf2([rows[i] for i in range(m_)]):
                            posk.add(k)
                    q = uu[(uu.rule == rule) & (uu.n == n_) & (uu.m == m_) & (uu.g == g)]
                    for eps, k, v in zip(q.eps, q.k, q.U):
                        tot += 1
                        if k in posk:
                            if eps < 0.05:
                                small = min(small, v)
                                bad += v < 1e-4
                        else:
                            bad += abs(v) > 1e-12
    add('Unconditional image, additive classes: zero exactly where Im A_S lies in Im A_O + Im A_R (values <= 1e-12 there, '
        '>= 1e-4 elsewhere at eps <= 0.01)', 'U', tot, bad, 0)
    E['lem'] = [pad_lemma(*t) for t in zip(E.rule, E.n, E.m, E.g, E.k)]
    add('One-time-pad lemma (permutive classes): predicted zeros of F are exact zeros', 'zF', int(E.lem.sum()),
        int((E.lem & (E.zF_A == 0)).sum()), 0)
    pe = E[E.rule.isin([30, 45, 106, 154]) & (E.zF_A == 1) & (E.zG_A == 0)]
    add('Rules 30, 45, 106, 154: every exact zero of F with G > 0 is predicted by the lemma', 'zF', len(pe),
        int((~pe.lem).sum()), 0)
    u = P[(P.ref == 'u') & (P.k >= 1)][['rule', 'n', 'eps', 'm', 'g', 'k', 'F', 'G', 'DF', 'DG']].merge(
        E[['rule', 'n', 'm', 'g', 'k', 'zG_A', 'zF_A']], on=['rule', 'n', 'm', 'g', 'k'])
    ez, ezf = u[u.zG_A == 1], u[u.zF_A == 1]
    add('Floating point on exact zeros of G: total variation DG', 'DG', len(ez), ez.DG.max(), 1e-12)
    add('Floating point on exact zeros of G: |G|', 'G', len(ez), ez.G.abs().max(), 1e-12)
    add('Floating point on exact zeros of F (u): total variation DF', 'DF', len(ezf), ezf.DF.max(), 1e-12)
    add('Floating point on exact zeros of F (u): |F|', 'F', len(ezf), ezf.F.abs().max(), 1e-12)
    pd.DataFrame(ROWS).to_csv(os.path.join(c.OUT, 'checks.csv'), index=False)
    print(len(ROWS), 'checks,', sum(r['passed'] == 'yes' for r in ROWS), 'passed')
