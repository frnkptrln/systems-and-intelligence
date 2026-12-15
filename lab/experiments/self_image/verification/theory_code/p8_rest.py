# -*- coding: utf-8 -*-
"""P8: restliche Zahlen (Saetze 4.3, 5.5(e)), eigene Rechnung des Pruefers.

(1) 4.3 Fall (i): y' = y + Bern(d), e' = y: I(Y;E), Zufluss zu S und zu E.
(2) 4.3 Fall (ii): PR-Kern mit 16 Zustaenden (Einstellungsbits kippen mit 1/4): beide Teile abgeschottet,
    kein Produkt der Randkerne, I(S1;S2).
(3) 5.5(e): Thermometer mit Produktreferenz, W_k = I(Y_k; E_0 | Y_0) fuer k = 1..3, eps = 1/10.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p8_rest.txt"))
states = [(y, e) for y in (0, 1) for e in (0, 1)]
lY, lE = coord_lab(states, (0,)), coord_lab(states, (1,))

out("=== P8 (1): 4.3 Fall (i), Umgebung kopiert langsames S ===")
for d in (Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    K = kernel_from_step(states, lambda s, d=d: {(s[0], s[0]): 1 - d, (1 - s[0], s[0]): d})
    pi = stationary(K)
    JYE = {(states[x][0], states[x][1]): pi[x] for x in range(4)}
    JS, JE = joint_step(K, lY, pi), joint_step(K, lE, pi)
    out(f"  d={d}: S abgeschottet={closed(K, lY)}, E abgeschottet={closed(K, lE)}, I(Y;E)={f(MI(JYE,(0,),(1,)), 6)}, "
        f"1-h(d)={f(1-h2(d), 6)}, Zufluss zu S={f(CMI(JS,(2,),(1,),(0,)), 6)}, Zufluss zu E={f(CMI(JE,(2,),(1,),(0,)), 6)}, h(d)={f(h2(d), 6)}")

out("\n=== P8 (2): PR-Kern ===")
# Zustand (x1, a1, x2, a2); x_i Einstellungsbit (kippt mit 1/4), a_i Ergebnisbit; Box PR: a1' xor a2' = x1 x2, Raender gleichverteilt
st16 = [(x1, a1, x2, a2) for x1 in (0, 1) for a1 in (0, 1) for x2 in (0, 1) for a2 in (0, 1)]


def step(s):
    x1, a1, x2, a2 = s
    d = {}
    for y1 in (0, 1):
        for y2 in (0, 1):
            p = (Fr(1, 4) if y1 != x1 else Fr(3, 4)) * (Fr(1, 4) if y2 != x2 else Fr(3, 4))
            for b1 in (0, 1):
                for b2 in (0, 1):
                    if (b1 ^ b2) == (x1 & x2):
                        d[(y1, b1, y2, b2)] = d.get((y1, b1, y2, b2), 0) + p * HALF
    return d


K = kernel_from_step(st16, step)
pi = stationary(K)
L1 = coord_lab(st16, (0, 1))
L2 = coord_lab(st16, (2, 3))
k1, k2 = nl(L1), nl(L2)
R1 = {L1[x]: tuple(label_mass(K, x, L1, k1)) for x in range(16)}
R2 = {L2[x]: tuple(label_mass(K, x, L2, k2)) for x in range(16)}
prod = all(K[i][j] == R1[L1[i]][L1[j]] * R2[L2[i]][L2[j]] for i in range(16) for j in range(16))
J = {}
for x in range(16):
    J[(L1[x], L2[x])] = J.get((L1[x], L2[x]), 0) + pi[x]
out(f"  irreduzibel={irreducible(K)}, Teil 1 abgeschottet={closed(K, L1)}, Teil 2 abgeschottet={closed(K, L2)}, "
    f"Produkt der Randkerne={prod}, I(S1;S2)={f(MI(J,(0,),(1,)), 6)} bit")

out("\n=== P8 (3): 5.5(e), Thermometer mit Produktreferenz ===")
for eps in (Fr(1, 10),):
    K = kernel_from_step(states, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    pi = stationary(K)
    pY, pE = label_dist(pi, lY), label_dist(pi, lE)
    Pk = [[ONE if i == j else ZERO for j in range(4)] for i in range(4)]
    vals = []
    for k in (1, 2, 3):
        Pk = matmul(Pk, K)
        J = {}
        for x in range(4):
            w = pY[lY[x]] * pE[lE[x]]
            for z in range(4):
                if Pk[x][z]:
                    key = (lY[x], lE[x], lY[z])
                    J[key] = J.get(key, 0) + w * Pk[x][z]
        vals.append(f"k={k}: W_k={f(CMI(J,(2,),(1,),(0,)), 6)}")
    out(f"  eps={eps}: " + "; ".join(vals))
out.save()
