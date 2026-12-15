"""Pruefer, 15.12.2026. Vergessens-Identitaet h(K) = pi(A)[h(T_A) + F_A] auf eigenen Zufallskernen
mit 5 und 6 Zustaenden (rational, mit Nullen), F_A ueber die bedingte Exkursionskette (Doob) in mpmath,
dazu woertliche Pfadaufzaehlung als Kontrolle der Doob-Route."""
import sys, time, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c2_vergessen.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

def rand_kernel(n, rng, pzero=0.35, wmax=6):
    while True:
        K = []
        for i in range(n):
            while True:
                w = [0 if rng.random() < pzero else rng.randint(1, wmax) for _ in range(n)]
                if sum(w) > 0:
                    break
            s = sum(w)
            K.append([Fr(v, s) for v in w])
        if is_irreducible(K):
            return K

def tofl(f):
    return mp.mpf(f.numerator) / f.denominator

rng = random.Random(20261215)
t0 = time.time()
for n, nk in ((5, 40), (6, 25)):
    st = dict(kernels=0, windows=0, max_dev=mp.mpf(0), ineq_viol=0, eq=0, eq_disagree=0)
    for _ in range(nk):
        K = rand_kernel(n, rng)
        pi = stationary(K)
        hK = entropy_rate(K, pi)
        st['kernels'] += 1
        for r in range(1, n):
            for A in combinations(range(n), r):
                A = list(A)
                B, G, Hm, T = window(K, A)
                piA = sum(pi[a] for a in A)
                hT = sum(tofl(pi[a] / piA) * Hmp(T[i]) for i, a in enumerate(A))
                FA = forgetting_doob(K, A, B, Hm, T, pi, num='mp')
                dev = abs(hK - tofl(piA) * (hT + FA))
                st['windows'] += 1
                st['max_dev'] = max(st['max_dev'], dev)
                st['ineq_viol'] += (tofl(piA) * hT > hK + mp.mpf(10) ** -40)
                eqd = FA < mp.mpf(10) ** -40
                st['eq'] += eqd
                st['eq_disagree'] += (eqd != path_counts_unique(K, A, B))
    out(f"n={n}: kernels={st['kernels']}, windows={st['windows']}, max |h(K)-pi(A)(h(T_A)+F_A)| = {mp.nstr(st['max_dev'], 5)}, "
        f"Ungleichung verletzt: {st['ineq_viol']}, Gleichheit (F_A=0): {st['eq']}, Abweichung zur Wegbedingung: {st['eq_disagree']}  ({time.time()-t0:.1f} s)")

# ---------------------------------------------------------------- woertliche Aufzaehlung als Kontrolle
with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')

out("\n=== Kontrolle: woertliche Aufzaehlung der Rueckkehrwoerter, gruppiert nach (Zustand, exakte Pfadwahrscheinlichkeit) ===")
def enum_return_entropy(K, a, A, depth):
    """Summe -P log2 P ueber alle Rueckkehrwoerter mit hoechstens depth Zwischenzustaenden; Rest = Masse der laengeren."""
    n = len(K)
    Aset = set(A)
    Hsum = mp.mpf(0)
    cur = {}
    for y in range(n):
        if K[a][y]:
            if y in Aset:
                p = K[a][y]
                Hsum -= tofl(p) * mp.log(tofl(p)) / LOG2
            else:
                cur[(y, K[a][y])] = cur.get((y, K[a][y]), 0) + 1
    for _ in range(depth):
        nxt = {}
        for (x, p), m in cur.items():
            for y in range(n):
                if K[x][y]:
                    q = p * K[x][y]
                    if y in Aset:
                        Hsum -= m * tofl(q) * mp.log(tofl(q)) / LOG2
                    else:
                        nxt[(y, q)] = nxt.get((y, q), 0) + m
        cur = nxt
    rest = sum(m * p for (x, p), m in cur.items())
    return Hsum, rest

rng2 = random.Random(7)
q4 = [Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)]
done = 0
while done < 5:
    n = 4
    K = []
    for i in range(n):
        while True:
            w = [rng2.randint(0, 2) for _ in range(n)]
            if sum(w) in (2, 4):
                break
        s = sum(w)
        K.append([Fr(v, s) for v in w])
    if not is_irreducible(K):
        continue
    done += 1
    pi = stationary(K)
    hK = entropy_rate(K, pi)
    for A in ([0, 1], [0, 2, 3]):
        piA = sum(pi[a] for a in A)
        tot, rest = mp.mpf(0), Fr(0)
        for a in A:
            Ha, ra = enum_return_entropy(K, a, A, depth=60)
            tot += tofl(pi[a] / piA) * Ha
            rest += pi[a] / piA * ra
        out(f"Kern {done} {[[str(v) for v in r] for r in K]}, A={A}: Aufzaehlung (bis 60 Zwischenzustaende) "
            f"H(Z1,E0|Z0) >= {mp.nstr(tot, 14)}, Restmasse {float(rest):.1e}; h(K)/pi(A) = {mp.nstr(hK / tofl(piA), 14)}")

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
