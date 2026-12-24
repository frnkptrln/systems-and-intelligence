"""forward_check.py -- independent check of the profiles on 12 cells by a forward method in numpy.

wechsel.c works backward: g_k(x, c) = P(O_{t+k} = c | X_t = x) by g_k = D N g_{k-1}.  Here every start x is pushed
forward: M_0 = identity, M_{k+1}[x, .] = noise(push_F(M_k[x, .])), a batch of 2^n distributions; then
g_k(x, c) = sum of M_k[x, y] over y with y_O = c.  F, G, Self, Rec and FR are recomputed from joint tables with numpy
(no code shared with the C program) for the references u and pm3 (pi from pi_cache, checked here by pi M_1 = pi).
The unconditional image U = I(O_{t+k}; S_t) of unbedingt.c is recomputed in the same way for u, pm3 and pi.

usage: python3 forward_check.py rule eps [K] [n] [m]       (defaults K = 6, n = 12, m = 2)
appends one line per run to forward_check.csv: rule,n,eps,m,K,cases,max deviation per quantity,residual,cases_U,dev_U
"""
import os
import sys

import numpy as np
import pandas as pd

import common as c


def step(rule, n):
    x = np.arange(1 << n)
    l = np.zeros_like(x)
    y = np.zeros_like(x)
    for i in range(n):
        lft = (x >> ((i - 1) % n)) & 1
        cen = (x >> i) & 1
        rgt = (x >> ((i + 1) % n)) & 1
        y |= ((rule >> (4 * lft + 2 * cen + rgt)) & 1) << i
    return y


def noise(Mx, n, eps):
    """apply the cell-wise noise to every row of Mx (rows = distributions over 2^n states)"""
    B = Mx.shape[0]
    T = Mx.reshape((B,) + (2,) * n)
    for ax in range(1, n + 1):
        a = np.take(T, 0, axis=ax)
        b = np.take(T, 1, axis=ax)
        T = np.stack([(1 - eps) * a + eps * b, eps * a + (1 - eps) * b], axis=ax)
    return T.reshape(B, -1)


def H(p):
    p = np.asarray(p, dtype=float).ravel()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def main():
    rule, eps = int(sys.argv[1]), float(sys.argv[2])
    K = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    m = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    N, M = 1 << n, 1 << m
    Fx = step(rule, n)
    xs = np.arange(N)
    O = xs & (M - 1)
    pi = np.fromfile(c.pi_file(rule, n, eps))
    prof = pd.read_csv(os.path.join(c.PROF, f'profile_n{n}.csv'))
    prof = prof[(prof.rule == rule) & np.isclose(prof.eps, eps) & (prof.m == m)]
    unb = pd.read_csv(os.path.join(c.PROF, f'unbedingt_n{n}.csv'))
    unb = unb[(unb.rule == rule) & np.isclose(unb.eps, eps) & (unb.m == m)]
    Mk = np.eye(N)
    # aggregation matrix states -> block content
    dev = dict(Rec=0.0, Self=0.0, F=0.0, G=0.0, FR=0.0)
    dev_U, cases_U = 0.0, 0
    cases = 0
    res_pi = None
    for k in range(1, K + 1):
        # push forward: column index F(y) collects mass of y
        nxt = np.zeros_like(Mk)
        np.add.at(nxt.T, Fx, Mk.T)          # nxt[:, F(y)] += Mk[:, y]
        Mk = noise(nxt, n, eps)
        if k == 1:
            res_pi = float(np.abs(pi @ Mk - pi).sum())
        gk = np.zeros((N, M))
        for cc in range(M):
            gk[:, cc] = Mk[:, O == cc].sum(axis=1)
        for g in range(n - 2 * m + 1):
            S = (xs >> (m + g)) & (M - 1)
            R = ((xs >> m) & ((1 << g) - 1)) | ((xs >> (2 * m + g)) << g)
            NR = 1 << (n - 2 * m)
            pO = np.bincount(O, weights=pi, minlength=M)
            pS = np.bincount(S, weights=pi, minlength=M)
            pR = np.bincount(R, weights=pi, minlength=NR)
            for name, w in (('u', np.full(N, 1.0 / N)), ('pm3', pO[O] * pS[S] * pR[R])):
                J = np.zeros((M, M, M, NR))                 # [c, b1, b2, r]
                for cc in range(M):
                    np.add.at(J[cc], (O, S, R), w * gk[:, cc])
                Hc_x = H(J) - H(J.sum(axis=0))                               # H(C | O,S,R)
                Hc_or = H(J.sum(axis=2)) - H(J.sum(axis=(0, 2)))             # H(C | O,R)
                Hc_os = H(J.sum(axis=3)) - H(J.sum(axis=(0, 3)))             # H(C | O,S)
                Hc_o = H(J.sum(axis=(2, 3))) - H(J.sum(axis=(0, 2, 3)))      # H(C | O)
                Hc = H(J.sum(axis=(1, 2, 3)))
                mine = dict(Rec=Hc - Hc_x, Self=Hc - Hc_o, F=Hc_o - Hc_os, G=Hc_or - Hc_x, FR=Hc_o - Hc_or)
                row = prof[(prof.g == g) & (prof.ref == name) & (prof.k == k)].iloc[0]
                for q in dev:
                    dev[q] = max(dev[q], abs(mine[q] - row[q]))
                cases += 1
                # unconditional image I(C; S) = H(C) - H(C | S)
                Jcs = J.sum(axis=(1, 3))
                urow = unb[(unb.g == g) & (unb.ref == name) & (unb.k == k)].iloc[0]
                dev_U = max(dev_U, abs(Hc - (H(Jcs) - H(Jcs.sum(axis=0))) - urow.U))
                cases_U += 1
            # the same under pi (the stationary process)
            Jp = np.zeros((M, M))
            for cc in range(M):
                Jp[cc] = np.bincount(S, weights=pi * gk[:, cc], minlength=M)
            urow = unb[(unb.g == g) & (unb.ref == 'pi') & (unb.k == k)].iloc[0]
            dev_U = max(dev_U, abs(H(Jp.sum(axis=1)) + H(Jp.sum(axis=0)) - H(Jp) - urow.U))
            cases_U += 1
    line = f'{rule},{n},{eps:g},{m},{K},{cases},' + ','.join(f'{dev[q]:.3e}' for q in ('Rec', 'Self', 'F', 'G', 'FR')) \
           + f',{res_pi:.3e},{cases_U},{dev_U:.3e}'
    print(line)
    out = os.path.join(c.OUT, 'forward_check.csv')
    new = not os.path.exists(out)
    with open(out, 'a') as fh:
        if new:
            fh.write('rule,n,eps,m,K,cases,dev_Rec,dev_Self,dev_F,dev_G,dev_FR,residual_pi,cases_U,dev_U\n')
        fh.write(line + '\n')


if __name__ == '__main__':
    main()
