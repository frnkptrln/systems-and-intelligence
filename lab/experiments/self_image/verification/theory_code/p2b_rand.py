# -*- coding: utf-8 -*-
"""P2b: Satz 7.2(b) mit hoher Genauigkeit (mpmath, 80 Stellen), weil q dort aus sehr kleinen
Transinformationen gebildet wird und float-Rechnung bei t <= 1/1000 nicht reicht."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *
import mpmath as mp

mp.mp.dps = 80
out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p2b_rand.txt"))


def Hmp(ps):
    s = mp.mpf(0)
    for p in ps:
        if p:
            x = mp.mpf(p.numerator) / p.denominator
            s -= x * mp.log(x, 2)
    return s


def Hmm(J, idx):
    return Hmp(marg(J, idx).values())


states = [(y, e) for y in (0, 1) for e in (0, 1)]
lS = coord_lab(states, (0,))
U = [[Fr(1, 4)] * 4 for _ in range(4)]


def detK(fn):
    return kernel_from_step(states, lambda s: {fn(*s): 1})


M1 = detK(lambda y, e: (y, y))
M2 = detK(lambda y, e: (e, e))
M3 = [[HALF * M1[i][j] + HALF * M2[i][j] for j in range(4)] for i in range(4)]
out("=== 7.2(b): q(K_t), K_t = (1-t) U + t M, S = y, mpmath 80 Stellen ===")
for name, M in (("M1", M1), ("M2", M2), ("M3", M3)):
    row = []
    for t in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**4)):
        K = [[(1 - t) * U[i][j] + t * M[i][j] for j in range(4)] for i in range(4)]
        pi = stationary(K)
        J = joint_step(K, lS, pi)
        IX1X0 = Hmm(J, (3,)) + Hmm(J, (1,)) - Hmm(J, (1, 3))
        IX1Y0 = Hmm(J, (3,)) + Hmm(J, (0,)) - Hmm(J, (0, 3))
        row.append(f"t={t}: q={mp.nstr(IX1Y0 / IX1X0, 8)}")
    out(f"  {name}: " + "; ".join(row))
out.save()
