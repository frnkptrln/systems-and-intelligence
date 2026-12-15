# -*- coding: utf-8 -*-
"""P5: Gesetzesbilder (Saetze 6.2, 6.3), eigene Rechnung des Pruefers.

(1) 6.2 mit den Kernen, die out_k5_gesetz.txt der Autoren ausgibt (als Eingabe abgeschrieben, nicht importiert):
    H(theta | X_t), I(theta; X_(0:T)) fuer T = 0..7, I(theta; Y_(0:T)) fuer sigma = {0,1}|{2}.
(2) 6.3(b) eigenes Beispiel (reduzible Welt mit Erhaltungsgroesse d).
(3) 6.3(a), Grenze der Lesart: periodische irreduzible Kette, I(X_t; X_0) faellt nicht unter log2(d);
    eine uhrabhaengige Lesung traegt die Phase dauerhaft.
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p5_gesetz.txt"))


def P(s):
    return Fr(s)


fam2 = [
    [[P('5/14'), P('2/7'), P('5/14')], [P('5/6'), P('0'), P('1/6')], [P('0'), P('1'), P('0')]],
    [[P('4/9'), P('2/9'), P('1/3')], [P('1/9'), P('1/3'), P('5/9')], [P('1/9'), P('1/3'), P('5/9')]],
]
fam3 = [
    [[P('0'), P('1/2'), P('1/2')], [P('1/4'), P('1/4'), P('1/2')], [P('0'), P('1'), P('0')]],
    [[P('1/6'), P('0'), P('5/6')], [P('3/4'), P('0'), P('1/4')], [P('0'), P('1'), P('0')]],
    [[P('0'), P('5/6'), P('1/6')], [P('4/11'), P('5/11'), P('2/11')], [P('1/5'), P('3/5'), P('1/5')]],
]


def theta_info(fam, T, lab=None):
    r = len(fam)
    res = []
    laws = []
    for K in fam:
        pi = stationary(K)
        cur = {(x,): pi[x] for x in range(3) if pi[x]}
        lt = [cur]
        for _ in range(T):
            nxt = {}
            for path, p in cur.items():
                for z, q in enumerate(K[path[-1]]):
                    if q:
                        nxt[path + (z,)] = p * q
            cur = nxt
            lt.append(cur)
        laws.append(lt)
    for t in range(T + 1):
        J = {}
        for th in range(r):
            for path, p in laws[th][t].items():
                key = (th, path if lab is None else tuple(lab[x] for x in path))
                J[key] = J.get(key, 0) + Fr(1, r) * p
        res.append(MI(J, (0,), (1,)))
    return res


out("=== P5 (1): Satz 6.2 ===")
for name, fam in (("zwei Kerne", fam2), ("drei Kerne", fam3)):
    r = len(fam)
    ok = all(irreducible(K) and is_stochastic(K) for K in fam)
    pis = [stationary(K) for K in fam]
    J = {(th, x): Fr(1, r) * pis[th][x] for th in range(r) for x in range(3)}
    nondeg = all(all(pis[th][x] > 0 for th in range(r)) for x in range(3))
    out(f"  {name}: irreduzibel und stochastisch={ok}, pi = {[[str(v) for v in p] for p in pis]}, "
        f"Posterior nicht entartet={nondeg}, H(theta|X_t) = {f(Hm(J,(0,1)) - Hm(J,(1,)), 8)} von {f(math.log2(r), 8)} bit")
    IX = theta_info(fam, 7)
    IY = theta_info(fam, 7, lab=(0, 0, 1))
    out("     I(theta;X_(0:T)), T=0..7: " + ", ".join(f(v, 6) for v in IX))
    out("     I(theta;Y_(0:T)), T=0..7: " + ", ".join(f(v, 6) for v in IY))

out("\n=== P5 (2): Satz 6.3(b), eigenes Beispiel ===")
rng = random.Random(7)


def rand_kernel(n):
    while True:
        K = []
        for _ in range(n):
            w = [rng.randint(0, 6) for _ in range(n)]
            s = sum(w)
            if s == 0:
                break
            K.append([Fr(v, s) for v in w])
        if len(K) == n and irreducible(K):
            return K


Q = [rand_kernel(3), rand_kernel(3)]
states = [(d, w) for d in (0, 1) for w in range(3)]
K = [[(Q[d][w][w2] if d2 == d else ZERO) for (d2, w2) in states] for (d, w) in states]
pis = [stationary(Q[0]), stationary(Q[1])]
mix = [HALF * pis[d][w] for (d, w) in states]
stat = all(sum(mix[i] * K[i][j] for i in range(6)) == mix[j] for j in range(6))
for nm, lab in (("Teil traegt d", [d for (d, w) in states]), ("Teil traegt nur w", [w for (d, w) in states])):
    J = {}
    for i, (d, w) in enumerate(states):
        J[(d, lab[i])] = J.get((d, lab[i]), 0) + mix[i]
    out(f"  {nm}: H(d | Y_t) = {f(Hm(J,(0,1)) - Hm(J,(1,)), 6)} bit (Mischung stationaer: {stat}, K irreduzibel: {irreducible(K)})")

out("\n=== P5 (3): 6.3(a), periodische irreduzible Kette ===")
# Zyklische Klassen {0,1} -> {2,3} -> {0,1}, innerhalb zufaellig
Kp = [[0, 0, HALF, HALF], [0, 0, Fr(1, 4), Fr(3, 4)], [Fr(1, 3), Fr(2, 3), 0, 0], [HALF, HALF, 0, 0]]
Kp = [[Fr(v) for v in r] for r in Kp]
pi = stationary(Kp)
vals = []
Pk = [[ONE if i == j else ZERO for j in range(4)] for i in range(4)]
for t in range(1, 21):
    Pk = matmul(Pk, Kp)
    J = {(x, z): pi[x] * Pk[x][z] for x in range(4) for z in range(4) if pi[x] * Pk[x][z]}
    vals.append(MI(J, (0,), (1,)))
cls = [0, 0, 1, 1]
out(f"  irreduzibel={irreducible(Kp)}; I(X_t;X_0) fuer t=1..20: " + ", ".join(f(v, 4) for v in vals))
out("  Klasse(X_t) = Klasse(X_0) + t mod 2: die uhrabhaengige Lesung traegt dauerhaft 1 bit; "
    "eine Erhaltungsgroesse c(X_{t+1}) = c(X_t) gibt es nur konstant.")
out.save()
