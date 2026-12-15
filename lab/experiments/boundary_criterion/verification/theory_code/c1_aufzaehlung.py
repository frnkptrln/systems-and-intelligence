"""Pruefer, 15.12.2026. Aufzaehlung der {0,1/2,1}-Kerne auf 3 und 4 Zustaenden:
Zaehlungen (65/2325 Kerne, 390/32550/32940 Paare), Abschottung, (O) ohne Abschottung (1056?),
69 von 195, Gleichheitsfall, Vergessens-Identitaet ueber die Doob-Route (unabhaengig von Kac)."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c1_aufzaehlung.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

t0 = time.time()
res = {}
for n in (3, 4):
    Ks = enum_half_kernels(n)
    st = dict(kernels=len(Ks), pairs=0, closed=0, closed_by_size={}, obs=0, obs_not_closed=0,
              obs_methods_disagree=0, eq_doob=0, eq_paths=0, eq_disagree=0, max_identity_dev=0.0,
              strict_viol_2win=0, pairs_2win=0, ineq_viol=0)
    for K in Ks:
        pi = stationary(K)
        hK = entropy_rate(K, pi, H=Hf)
        for r in range(1, n):
            for A in combinations(range(n), r):
                A = list(A)
                B, G, Hm, T = window(K, A)
                st['pairs'] += 1
                cl = window_closed(Hm)
                st['closed'] += cl
                d = st['closed_by_size'].setdefault(r, [0, 0])
                d[0] += cl
                d[1] += 1
                o1 = observed_closed(K, A, B, G)
                o2 = observed_closed_ci(K, A, B, G, pi)
                st['obs_methods_disagree'] += (o1 != o2)
                st['obs'] += o1
                st['obs_not_closed'] += (o1 and not cl)
                piA = sum(pi[a] for a in A)
                piAn = [pi[a] / piA for a in A]
                hT = sum(float(piAn[i]) * Hf(T[i]) for i in range(len(A)))
                FA = forgetting_doob(K, A, B, Hm, T, pi, num=float)
                dev = abs(hK - float(piA) * (hT + FA))
                st['max_identity_dev'] = max(st['max_identity_dev'], dev)
                eqd = FA < 1e-12
                eqp = path_counts_unique(K, A, B)
                st['eq_doob'] += eqd
                st['eq_paths'] += eqp
                st['eq_disagree'] += (eqd != eqp)
                st['ineq_viol'] += (float(piA) * hT > hK + 1e-12)
                if r == 2 and n == 3:
                    st['pairs_2win'] += 1
                    st['strict_viol_2win'] += (hT > hK + 1e-12)
    res[n] = st
    out(f"n={n}: {st}  ({time.time()-t0:.1f} s)")

out("Summe Paare n=3 und n=4:", res[3]['pairs'] + res[4]['pairs'])

# ---------------------------------------------------------------- Beispiel vom 14.12.
out("\n=== Beispiel 14.12.: a->b->c, c->{a,c} je 1/2, Fenster {c,a} (mpmath, 50 Stellen) ===")
h = Fr(1, 2)
K = [[0, 1, 0], [0, 0, 1], [h, 0, h]]
K = [[Fr(v) for v in r] for r in K]
pi = stationary(K)
hK = entropy_rate(K, pi)
for A in ([0, 2], [0]):
    B, G, Hm, T = window(K, A)
    piA = sum(pi[a] for a in A)
    hT = sum((mp.mpf((pi[a] / piA).numerator) / (pi[a] / piA).denominator) * Hmp(T[i]) for i, a in enumerate(A))
    FA = forgetting_doob(K, A, B, Hm, T, pi, num='mp')
    out(f"A={A}: pi={pi}, pi(A)={piA}, T_A={T}, h(K)={mp.nstr(hK, 15)}, h(T_A)={mp.nstr(hT, 15)}, "
        f"F_A(Doob)={mp.nstr(FA, 15)}, pi(A)[h(T_A)+F_A]={mp.nstr((mp.mpf(piA.numerator)/piA.denominator)*(hT+FA), 15)}, "
        f"Wege eindeutig={path_counts_unique(K, A, B)}")

# ---------------------------------------------------------------- Gegenbeispiel zur Formulierung der Notiz
out("\n=== 'hoechstens ein Weg durch die Umgebung' (Notiz) gegen 'm >= 0' (saetze 3.2) ===")
# Zustaende a=0, a'=1, x=2; a -> a' (1/2), a -> x (1/2), x -> a' (1), a' -> a (1); A = {a, a'}
K = [[0, h, h], [1, 0, 0], [0, 1, 0]]
K = [[Fr(v) for v in r] for r in K]
pi = stationary(K)
A = [0, 1]
B, G, Hm, T = window(K, A)
hK = entropy_rate(K, pi)
piA = sum(pi[a] for a in A)
hT = sum((mp.mpf((pi[a] / piA).numerator) / (pi[a] / piA).denominator) * Hmp(T[i]) for i, a in enumerate(A))
FA = forgetting_doob(K, A, B, Hm, T, pi, num='mp')
out(f"pi={pi}, T_A={T}, h(K)={mp.nstr(hK, 12)}, pi(A)h(T_A)={mp.nstr((mp.mpf(piA.numerator)/piA.denominator)*hT, 12)}, "
    f"F_A={mp.nstr(FA, 12)}; Wege durch B je Paar: hoechstens 1 (a->x->a'); Wege mit m>=0 eindeutig: {path_counts_unique(K, A, B)}")

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
