# -*- coding: utf-8 -*-
"""K5 Gesetzesbilder (Abschnitt 6 von ../saetze.md).

(1) Satz 6.2 (kein Zustand kennt sein Gesetz): Familien irreduzibler Kerne K_theta auf demselben Omega,
    Gleichverteilung auf theta, theta fest gezogen. Unter der stationaeren Mischung:
      H(theta | X_t) > 0 (jede A-posteriori-Verteilung nicht entartet, exakt geprueft);
      I(theta; X_(0:T)) waechst mit T gegen H(theta) (exakte Pfadaufzaehlung bis T = 7);
      ein Teil: I(theta; Y_(0:T)) <= I(theta; X_(0:T)).
(2) Satz 6.3: Beschreibung als Erhaltungsgroesse in einer reduziblen Welt (d bleibt fest):
    ein Teil, der d traegt, haelt das Gesetz verlustfrei; einer, der d nicht traegt, nicht.

Ausgabe: out_k5_gesetz.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k5_gesetz.txt"))
T0 = time.time()


def path_laws(K, pi, T):
    cur = {(x,): pi[x] for x in range(len(K)) if pi[x]}
    laws = [cur]
    for _ in range(T):
        nxt = {}
        for path, p in cur.items():
            x = path[-1]
            for z in range(len(K)):
                if K[x][z]:
                    nxt[path + (z,)] = p * K[x][z]
        cur = nxt
        laws.append(cur)
    return laws


def info_about_theta(kernels, T, lab=None):
    """[I(theta; X_(0:t)) fuer t = 0..T] (bzw. Y_(0:t) mit Etiketten lab), Gleichverteilung auf theta."""
    r = len(kernels)
    allLaws = [path_laws(K, stationary(K), T) for K in kernels]
    Hth = mp.log(r, 2)
    res = []
    for t in range(T + 1):
        J = {}
        for th in range(r):
            for path, p in allLaws[th][t].items():
                key = (th, path if lab is None else tuple(lab[x] for x in path))
                J[key] = J.get(key, ZERO) + Fr(1, r) * p
        res.append(Hth - (Hj(J, (0, 1)) - Hj(J, (1,))))
    return res


rng = random.Random(11)
out("=== K5 (1): Satz 6.2 ===")
for r in (2, 3):
    kernels = [random_kernel(rng, 3) for _ in range(r)]
    pis = [stationary(K) for K in kernels]
    nondeg = all(sum(1 for th in range(r) if pis[th][x] > 0) >= 2 for x in range(3))
    J = {}
    for th in range(r):
        for x in range(3):
            J[(th, x)] = Fr(1, r) * pis[th][x]
    Hcond = Hj(J, (0, 1)) - Hj(J, (1,))
    out(f"  {r} Kerne auf 3 Zustaenden: alle irreduzibel={all(is_irreducible(K) for K in kernels)}, paarweise verschieden="
        f"{len({tuple(map(tuple, K)) for K in kernels}) == r}")
    for th, K in enumerate(kernels):
        out(f"     K_{th} = {[[str(v) for v in row] for row in K]}, pi = {[str(v) for v in pis[th]]}")
    out(f"     jede A-posteriori-Verteilung P(theta | X_t = x) nicht entartet: {nondeg}; "
        f"H(theta) = {fstr(mp.log(r, 2))}, H(theta | X_t) = {fstr(Hcond)} bit")
    I_X = info_about_theta(kernels, 7)
    lab = [0, 0, 1]
    I_Y = info_about_theta(kernels, 7, lab)
    out("     I(theta; X_(0:T)) fuer T = 0..7: " + ", ".join(fstr(v, 6) for v in I_X))
    out("     I(theta; Y_(0:T)) fuer sigma = {0,1}|{2}: " + ", ".join(fstr(v, 6) for v in I_Y))
    out(f"     monoton wachsend: {all(I_X[i] <= I_X[i+1] + TOL for i in range(7))}; Teil <= Ganzes: "
        f"{all(I_Y[i] <= I_X[i] + TOL for i in range(8))}")

out("\n=== K5 (2): Satz 6.3, Beschreibung als Erhaltungsgroesse (reduzible Welt) ===")
Q = [random_kernel(rng, 3), random_kernel(rng, 3)]
states = [(d, w) for d in (0, 1) for w in range(3)]
K = [[ZERO] * 6 for _ in range(6)]
for i, (d, w) in enumerate(states):
    for j, (d2, w2) in enumerate(states):
        if d2 == d:
            K[i][j] = Q[d][w][w2]
pis = [stationary(Q[0]), stationary(Q[1])]
mix = [HALF * pis[d][w] for (d, w) in states]
assert sum(mix) == 1
out(f"  K irreduzibel: {is_irreducible(K)}; d ist Erhaltungsgroesse; Mischung der beiden stationaeren Verteilungen ist stationaer: "
    f"{vecmat(mix, K) == mix}")
# [nach Pruefung, B14]: die beiden Kerne auf w ausgeben, damit die Zahl reproduzierbar ist
for d_, Qd in enumerate(Q):
    out(f"     Q_{d_} = {[[str(v) for v in row] for row in Qd]}, pi = {[str(v) for v in pis[d_]]}")
for name, lab in (("Teil traegt d", [d for (d, w) in states]), ("Teil traegt nur w", [w for (d, w) in states])):
    J = {}
    for i, (d, w) in enumerate(states):
        J[(d, lab[i])] = J.get((d, lab[i]), ZERO) + mix[i]
    out(f"  {name}: H(d | Y_t) = {fstr(Hj(J, (0, 1)) - Hj(J, (1,)))} bit (H(d) = 1)")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
