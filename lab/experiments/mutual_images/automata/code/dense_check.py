"""dense_check.py -- independent check of pi_gth, wechsel and unbedingt on small rings with the full transition matrix.

The transition matrix P (2^n x 2^n) is built densely, pi is the left eigenvector (solved as a linear system),
P^k comes from repeated multiplication, and every quantity of wechsel.c is recomputed from joint distributions with
plain numpy sums (no shared code with the C programs).

usage: python3 dense_check.py rule n eps m [K]
prints the largest deviation per quantity between this computation and the output of ./wechsel.
"""
import io
import os
import subprocess
import sys

import numpy as np

CODE = os.path.dirname(os.path.abspath(__file__))


def step(rule, n, x):
    y = 0
    for i in range(n):
        l = (x >> ((i - 1) % n)) & 1
        c = (x >> i) & 1
        r = (x >> ((i + 1) % n)) & 1
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i
    return y


def dense_P(rule, n, eps):
    N = 1 << n
    pc = np.array([bin(v).count('1') for v in range(N)])
    P = np.zeros((N, N))
    for x in range(N):
        fx = step(rule, n, x)
        d = pc[fx ^ np.arange(N)]
        P[x] = eps ** d * (1 - eps) ** (n - d)
    return P


def stationary(P):
    N = P.shape[0]
    A = np.vstack([P.T - np.eye(N), np.ones((1, N))])
    b = np.zeros(N + 1)
    b[-1] = 1
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    for _ in range(3):  # refinement by power steps
        pi = pi @ P
        pi /= pi.sum()
    return pi


def H(p):
    p = np.asarray(p, dtype=float).ravel()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def cmi(J):
    """I(A;B|C) for a joint array J[a, b, c]."""
    return H(J.sum(axis=1)) + H(J.sum(axis=0)) - H(J.sum(axis=(0, 1))) - H(J)


def main():
    rule, n, eps, m = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    K = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    N, M = 1 << n, 1 << m
    P = dense_P(rule, n, eps)
    pi = stationary(P)
    xs = np.arange(N)
    O = xs & (M - 1)
    # C programs
    scratch = os.path.join(os.path.dirname(CODE), 'logs', 'scratch')
    os.makedirs(scratch, exist_ok=True)
    pif = os.path.join(scratch, f'dc_pi_{rule}_{n}_{eps}.bin')
    r = subprocess.run([os.path.join(CODE, 'pi_gth'), str(rule), str(n), repr(eps), pif], capture_output=True, text=True)
    pic = np.fromfile(pif)
    print('pi: max |dense - gth| =', float(np.abs(pi - pic).max()), ' residual dense', float(np.abs(pi @ P - pi).sum()))
    r = subprocess.run([os.path.join(CODE, 'wechsel'), str(rule), str(n), repr(eps), pif, str(K), str(m)],
                       capture_output=True, text=True)
    ru = subprocess.run([os.path.join(CODE, 'unbedingt'), str(rule), str(n), repr(eps), pif, str(K), str(m)],
                        capture_output=True, text=True)
    os.remove(pif)
    rowsU = {}
    for ln in ru.stdout.splitlines():
        p = ln.split(',')
        if p[0] == 'U':
            rowsU[(int(p[5]), p[6], int(p[7]))] = float(p[8])
    rowsK = {}
    rowsS = {}
    for ln in r.stdout.splitlines():
        p = ln.split(',')
        if p[0] == 'K':
            rowsK[(int(p[5]), p[6], int(p[7]))] = [float(v) for v in p[8:15]]
        elif p[0] == 'S':
            rowsS[int(p[5])] = [float(v) for v in p[6:13]]
    # single-cell product
    p1 = np.array([pi[(xs >> i) & 1 == 1].sum() for i in range(n)])
    wpc = np.ones(N)
    for i in range(n):
        wpc *= np.where((xs >> i) & 1 == 1, p1[i], 1 - p1[i])
    E = xs >> m
    pO = np.bincount(O, weights=pi, minlength=M)
    pE = np.bincount(E, weights=pi, minlength=N >> m)
    wpm2 = pO[O] * pE[E]
    dev = dict(Rec=0.0, Self=0.0, F=0.0, G=0.0, FR=0.0, DF=0.0, DG=0.0, S=0.0, U=0.0)
    # g_k via matrix powers
    ind = np.zeros((N, M))
    ind[xs, O] = 1.0
    Pk = np.eye(N)
    gks = []
    for k in range(K + 1):
        gks.append(Pk @ ind)
        Pk = Pk @ P
    for g in range(n - 2 * m + 1):
        S = (xs >> (m + g)) & (M - 1)
        R = ((xs >> m) & ((1 << g) - 1)) | ((xs >> (2 * m + g)) << g)
        NR = 1 << (n - 2 * m)
        pS = np.bincount(S, weights=pi, minlength=M)
        pR = np.bincount(R, weights=pi, minlength=NR)
        wpm3 = pO[O] * pS[S] * pR[R]
        # stationary quantities
        JOS = np.zeros((M, M)); np.add.at(JOS, (O, S), pi)
        JOR = np.zeros((M, NR)); np.add.at(JOR, (O, R), pi)
        JSR = np.zeros((M, NR)); np.add.at(JSR, (S, R), pi)
        st = [H(pO), H(pR), H(pi), H(pO) + H(pS) - H(JOS), H(JOR) + H(JSR) - H(pR) - H(pi), H(pO) + H(pE) - H(pi),
              H(pO) + H(pR) - H(JOR)]
        dev['S'] = max(dev['S'], float(np.abs(np.array(st) - np.array(rowsS[g])).max()))
        for name, w in (('u', np.full(N, 1.0 / N)), ('pi', pi), ('pm3', wpm3), ('pm2', wpm2), ('pc', wpc)):
            for k in range(K + 1):
                gk = gks[k]
                J = np.zeros((M, M, NR, M))  # [c, b1, r, b2]
                for c in range(M):
                    np.add.at(J[c], (O, R, S), w * gk[:, c])
                # Rec = I(C; (O,R,S))
                Rec = H(J.sum(axis=(1, 2, 3))) + H(J.sum(axis=0)) - H(J)
                JcO = J.sum(axis=(2, 3))
                Self = H(JcO.sum(axis=1)) + H(JcO.sum(axis=0)) - H(JcO)
                JcSO = J.sum(axis=2).transpose(0, 2, 1)      # [c, b2, b1]
                Fv = cmi(JcSO)
                # G = I(C; S | O, R): combine (O,R)
                JcS_OR = J.transpose(0, 3, 1, 2).reshape(M, M, M * NR)
                Gv = cmi(JcS_OR)
                JcRO = J.sum(axis=3).transpose(0, 2, 1)      # [c, r, b1]
                FRv = cmi(JcRO)
                # DF, DG
                DF = 0.0
                p12 = J.sum(axis=(0, 2))                     # [b1, b2]
                for b1 in range(M):
                    for b2 in range(M):
                        for b3 in range(b2 + 1, M):
                            if p12[b1, b2] > 0 and p12[b1, b3] > 0:
                                tv = 0.5 * np.abs(JcSO[:, b2, b1] / p12[b1, b2] - JcSO[:, b3, b1] / p12[b1, b3]).sum()
                                DF = max(DF, tv)
                DG = 0.0
                idx = {}
                for x in range(N):
                    idx.setdefault((int(O[x]), int(R[x])), []).append(x)
                for lst in idx.values():
                    for i in range(len(lst)):
                        for j in range(i + 1, len(lst)):
                            DG = max(DG, 0.5 * np.abs(gk[lst[i]] - gk[lst[j]]).sum())
                if (g, name, k) in rowsU:        # unconditional image I(C; S), references u, pi, pm3
                    JcS = J.sum(axis=(1, 2))
                    dev['U'] = max(dev['U'], abs(H(JcS.sum(axis=1)) + H(JcS.sum(axis=0)) - H(JcS) - rowsU[(g, name, k)]))
                mine = dict(Rec=Rec, Self=Self, F=Fv, G=Gv, FR=FRv, DF=DF, DG=DG)
                c = rowsK[(g, name, k)]
                for i, q in enumerate(('Rec', 'Self', 'F', 'G', 'FR', 'DF', 'DG')):
                    tol = 1 if q in ('DF', 'DG') else 1
                    dev[q] = max(dev[q], abs(mine[q] - c[i]) * tol)
    print('rule', rule, 'n', n, 'eps', eps, 'm', m, 'K', K, 'largest deviations:',
          ' '.join(f'{q}={v:.2e}' for q, v in dev.items()))


if __name__ == '__main__':
    main()
