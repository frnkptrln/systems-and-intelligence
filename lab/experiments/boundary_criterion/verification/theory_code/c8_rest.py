"""Pruefer, 15.12.2026. Restliche Kontrollen:
(1) Spurformel der Notiz T_A = K_AA + ((I-K_AA)1) rho^T auf zufaelligen abgeschotteten Fenstern;
(2) 'Keine Aenderung der Aussendynamik aendert T_A, solange die Tuer bleibt' -- Gegenbeispiel ohne Irreduzibilitaet;
(3) e(S) an der iid-Menge richtungsabhaengig (7.1(c)), also eine zweite Ausnahme neben C_door."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c8_rest.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

rng = random.Random(11)
ok = tot = 0
for _ in range(200):
    n = rng.randint(4, 7)
    k = rng.randint(2, n - 2)
    A = list(range(k))
    B = list(range(k, n))
    w = [rng.randint(0, 4) for _ in A]
    if sum(w) == 0:
        w[0] = 1
    rho = [Fr(v, sum(w)) for v in w]
    K = []
    for z in range(n):
        while True:
            wt = [rng.randint(0, 5) for _ in range(n)]
            if sum(wt):
                break
        row = [Fr(v, sum(wt)) for v in wt]
        if z in B:
            mA = sum(row[a] for a in A)
            for j, a in enumerate(A):
                row[a] = mA * rho[j]
        K.append(row)
    if not is_irreducible(K):
        continue
    Bw, G, Hm, T = window(K, A)
    assert window_closed(Hm)
    T2 = [[K[a][a2] + (1 - sum(K[a][c] for c in A)) * rho[j] for j, a2 in enumerate(A)] for a in A]
    tot += 1
    ok += (T == T2)
out(f"(1) Spurformel mit (I-K_AA)1: {ok} von {tot} zufaelligen abgeschotteten Fenstern stimmen exakt")

h, q = Fr(1, 2), Fr(1, 4)
# A = {0,1}, B = {2,3}; Tuer rho = (1/2,1/2); Original irreduzibel
K = [[h, 0, h, 0], [0, h, 0, h], [q, q, h, 0], [q, q, 0, h]]
K = [[Fr(v) for v in r] for r in K]
_, _, Hm, T = window(K, [0, 1])
# Aussendynamik geaendert: Zustand 3 wird absorbierend (keine Rueckkehr nach A), Tuer-Zeilen dort, wo K(x,A)>0, unveraendert
K2 = [r[:] for r in K]
K2[3] = [Fr(0), Fr(0), Fr(0), Fr(1)]
B = [2, 3]
IK = [[Fr(int(i == j)) - K2[B[i]][B[j]] for j in range(2)] for i in range(2)]
try:
    G2 = solve(IK, eye(2))
    msg = "G existiert"
except ValueError:
    msg = "I - K_BB singulaer: von Zustand 3 aus wird A nie erreicht, T_A ist nicht definiert"
# Wahrscheinlichkeit, nach Austritt aus a = 0 je nach A zurueckzukehren (Aufzaehlung, 200 Schritte)
def ret_prob(K, a, A, steps=200):
    dist = {a: Fr(1)}
    back = Fr(0)
    for _ in range(steps):
        nd = {}
        for x, p in dist.items():
            for y in range(len(K)):
                if K[x][y]:
                    if y in A:
                        back += p * K[x][y]
                    else:
                        nd[y] = nd.get(y, 0) + p * K[x][y]
        dist = nd
    return back
out("(2) T_A vorher:", [[str(v) for v in r] for r in T], "| nach Aenderung von K_BB (Zustand 3 absorbierend, Tuer-Zeilen mit K(x,A)>0 unveraendert):",
    msg, "| irreduzibel:", is_irreducible(K2), "| P(Rueckkehr nach A | Start a=1) nach 200 Schritten:",
    float(ret_prob(K2, 1, [0, 1])), "(vorher", float(ret_prob(K, 1, [0, 1])), ")")

# (3) e(S) nahe der iid-Menge
def eS(alpha, beta):
    K = [[Fr(0)] * 4 for _ in range(4)]
    for s in (0, 1):
        for e in (0, 1):
            p1 = h + alpha * (s - h) + beta * (e - h)
            for s2 in (0, 1):
                for e2 in (0, 1):
                    K[2 * s + e][2 * s2 + e2] = (p1 if s2 else 1 - p1) * h
    pi = stationary(K)
    IYY, IYX = factor_mi(K, [w >> 1 for w in range(4)], pi)
    return IYY / IYX
t = Fr(1, 10000)
out("(3) e(S) bei t = 1/10000 in Richtung (1,1), (1,2), (2,1):", [mp.nstr(eS(t * a, t * b), 8) for a, b in ((1, 1), (1, 2), (2, 1))])

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
