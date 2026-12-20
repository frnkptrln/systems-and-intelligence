# -*- coding: utf-8 -*-
"""K7 Nachpruefung: Zahlen, die nach dem Pruefbericht (../../pruefung/pruefbericht-theorie.md) neu in ../saetze.md stehen.

(1) B1  Gegenbeispiel zu "gutes Zustandsbild => hoher Eigenanteil": N = y xor e, c ~ Bern(1/2 + delta(2N-1)),
        delta = 2/5, n ~ Bern(eta) frisch, (y', e') = (c, c xor n).
(2) B5  Zwei-Bit-Kern der Literaturpruefung (a = b = 1/4) plus mit W. r ein Schritt Y' = Y, E' = 1 - Y.
(3) B12 Infimum 0 fuer einen festen echten Faktor: 5 Zustaende, Fasern {0,1}|{2,3,4}, Sprung zum Vertreter
        der Zielfaser nach Q, dazu eps Gleichverteilung.
(4) B9  periodische irreduzible Kette: I(X_t; X_0) faellt nicht unter 1 bit.
(5) B6  Zaehlung: W_k = k Z (k >= 2) und I(Y_(1:k); X_0 | Y_0) = k Z (k >= 2), {0,1/2,1}-Kerne, n = 3, 4.
(6) B2/B3 Fenster, alle {0,1/2,1}-Kerne auf 4 Zustaenden, alle Fenster:
        offene Fenster mit Rueckblick-Verlust h(K)/pi(A) < Zufluss p_out Delta(A); davon verlustfrei;
        Bildziele: letzter Besuch H(Z_m|Z_(m+1)) = h(T_A), Umgebung H(E_m|Z_(m+1)), Weg h(K)/pi(A), Exkursion F_A.
        H(E_m | Z_(m+1)) = h(K)/pi(A) - H(Z_m | X_(tau+1)), weil Z_m gegeben den ersten Folgezustand vom Rest
        des Rueckkehrworts unabhaengig ist; Kontrolle durch woertliches Aufzaehlen bei kreisfreiem B.

Ausgabe: out_k7_nachpruefung.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k7_nachpruefung.txt"))
T0 = time.time()

# ------------------------------------------------------------------ (1) B1
out("=== K7 (1): B1, gutes Zustandsbild bei e = 0 ===")
delta = Fr(2, 5)
for eta in (Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    def step(s, eta=eta):
        N = s[0] ^ s[1]
        pc1 = HALF + delta * (2 * N - 1)
        d = {}
        for c in (0, 1):
            pc = pc1 if c == 1 else 1 - pc1
            for nn in (0, 1):
                pn = eta if nn == 1 else 1 - eta
                d[(c, c ^ nn)] = d.get((c, c ^ nn), ZERO) + pc * pn
        return d
    K, states = product_kernel((2, 2), step)
    assert is_irreducible(K)
    lS = coord_labels(states, (0,))
    m = pred_measures(K, lS)
    out(f"  eta={eta}: H(X|Y) = {fstr(m['HXgY'])} (h(eta) = {fstr(h2(eta))}), I(Y1;Y0) = 0 exakt: {m['Iown_zero']}, "
        f"e = {fstr(m['e'])}, q = {fstr(m['q'])}, Zufluss = {fstr(m['inflow'])}, I(Y1;X0) = {fstr(m['I_Y1X0'])}, "
        f"Schranke 1 - H(X|Y)/I(Y1;X0) = {fstr(1 - m['HXgY'] / m['I_Y1X0'])}")

# ------------------------------------------------------------------ (2) B5
out("\n=== K7 (2): B5, Fall (i) von 4.3 mit gemeinsamem Zufall ===")
a = b = Fr(1, 4)
for r in (ZERO, Fr(1, 20), Fr(1, 10)):
    def step(s, r=r):
        d = {}
        for c in (0, 1):
            d[(c, c)] = d.get((c, c), ZERO) + a / 2
            for c2 in (0, 1):
                d[(c, c2)] = d.get((c, c2), ZERO) + b / 4
        t = (s[0], 1 - s[0])
        d[t] = d.get(t, ZERO) + r
        d[s] = d.get(s, ZERO) + (1 - a - b - r)
        return d
    K, states = product_kernel((2, 2), step)
    assert is_irreducible(K)
    lS, lE = coord_labels(states, (0,)), coord_labels(states, (1,))
    pi = stationary(K)
    J = {}
    for x in range(4):
        J[(lS[x], lE[x])] = J.get((lS[x], lE[x]), ZERO) + pi[x]
    peq = sum((pi[x] for x in range(4) if states[x][0] == states[x][1]), ZERO)
    JE = factor_joint(K, lE, pi)
    out(f"  r={r}: S abgeschottet={is_lumpable(K, blocks_of(lS))}, E abgeschottet={is_lumpable(K, blocks_of(lE))}, "
        f"P(Y=E) = {peq}, I(Y;E) = {fstr(MI(J, (0,), (1,)))}, Zufluss zu E = {fstr(CMI(JE, (2,), (1,), (0,)))}")

# ------------------------------------------------------------------ (3) B12
out("\n=== K7 (3): B12, Infimum 0 fuer einen festen echten Faktor (5 Zustaende, Fasern {0,1}|{2,3,4}) ===")
lab5 = [0, 0, 1, 1, 1]
rep = {0: 0, 1: 2}
Q = [[Fr(1, 3), Fr(2, 3)], [HALF, HALF]]
for eps in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**5)):
    K = [[(1 - eps) * (Q[lab5[w]][lab5[z]] if z == rep[lab5[z]] else ZERO) + eps / 5 for z in range(5)]
         for w in range(5)]
    assert is_stochastic(K) and is_irreducible(K)
    pi = stationary(K)
    nonrep_ok = all(pi[z] == eps / 5 for z in range(5) if z not in rep.values())
    out(f"  eps={eps}: H(X|Y) = {fstr(HX_given_Y(pi, lab5), 6)} bit; pi(Nicht-Vertreter) = eps/5 exakt: {nonrep_ok}")

# ------------------------------------------------------------------ (4) B9
out("\n=== K7 (4): B9, periodische irreduzible Kette (Klassen {0,1} -> {2,3} -> {0,1}) ===")
Kp = [[ZERO, ZERO, HALF, HALF], [ZERO, ZERO, Fr(1, 4), Fr(3, 4)], [Fr(1, 3), Fr(2, 3), ZERO, ZERO], [HALF, HALF, ZERO, ZERO]]
pi = stationary(Kp)
vals = []
P = eye(4)
for t in range(1, 21):
    P = matmul(P, Kp)
    J = {(x, z): pi[x] * P[x][z] for x in range(4) for z in range(4) if pi[x] * P[x][z]}
    vals.append(MI(J, (0,), (1,)))
out(f"  irreduzibel={is_irreducible(Kp)}; I(X_t;X_0), t = 1..20: " + ", ".join(fstr(v, 5) for v in vals))
out(f"  kleinster Wert ab t = 3: {fstr(min(vals[2:]), 8)} bit")

# ------------------------------------------------------------------ (5) B6
out("\n=== K7 (5): B6, Schaerfe von W_k <= k Z fuer k >= 2 ===")
for n in (3, 4):
    t0 = time.time()
    parts = all_partitions(n, 2, n - 1)
    st = dict(pairs=0, Zpos=0, W_eq_kZ=0, C_eq_kZ=0)
    for K in half_kernels(n):
        pi = stationary(K)
        for P_ in parts:
            lab = labels_of(P_, n)
            st['pairs'] += 1
            J = factor_joint_n(K, lab, 4, pi)
            Z = CMI(J, (2,), (1,), (0,))
            if Z <= TOL:
                continue
            st['Zpos'] += 1
            for k in (2, 3, 4):
                W = CMI(J, (k + 1,), (1,), (0,))
                C = CMI(J, tuple(range(2, k + 2)), (1,), (0,))
                if abs(W - k * Z) < TOL:
                    st['W_eq_kZ'] += 1
                if abs(C - k * Z) < TOL:
                    st['C_eq_kZ'] += 1
    out(f"  n={n}: {st}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (6) B2, B3
out("\n=== K7 (6): B2/B3, Fenster auf 4 Zustaenden ===")


def H_Z_given_first(K, A, pi):
    """H(Z_m | X_(tau+1)) unter dem stationaeren Spurmass: (Z_m, erster Folgezustand) ~ pi_A(a) K(a, y)."""
    piA = sum((pi[a] for a in A), ZERO)
    J = {}
    for a in A:
        for y in range(len(K)):
            if K[a][y]:
                J[(a, y)] = pi[a] / piA * K[a][y]
    return Hj(J, (0, 1)) - Hj(J, (1,))


t0 = time.time()
st = dict(windows=0, open=0, retro_lt_inflow=0, retro_lt_inflow_lossless=0, hK_pos=0, F0=0, hT0=0, Eimg0=0,
          enum_checked=0, viol_enum=0)
for K in half_kernels(4):
    pi = stationary(K)
    for r in (1, 2, 3):
        for A in combinations(range(4), r):
            A = list(A)
            st['windows'] += 1
            d = window_extra(K, A, pi)
            Delta = MI(hit_joint(K, A, pi), (0,), (1,))
            retro = d['hK'] / to_mpf(d['piA'])
            if Delta > TOL:
                st['open'] += 1
                if retro < d['inflow_do'] - TOL:
                    st['retro_lt_inflow'] += 1
                    if retro < TOL:
                        st['retro_lt_inflow_lossless'] += 1
            if d['hK'] > TOL:
                st['hK_pos'] += 1
                HE = retro - H_Z_given_first(K, A, pi)      # H(E_m | Z_(m+1))
                st['F0'] += abs(d['F_A']) < TOL
                st['hT0'] += d['hT'] < TOL
                st['Eimg0'] += abs(HE) < TOL
                if b_acyclic(K, A):
                    st['enum_checked'] += 1
                    Jw = {}
                    for a0 in A:
                        for (exc, z1), p in return_words_acyclic(K, A, a0).items():
                            Jw[(a0, exc, z1)] = pi[a0] / d['piA'] * p
                    if abs((Hj(Jw, (1, 2)) - Hj(Jw, (2,))) - HE) > TOL:
                        st['viol_enum'] += 1
out(f"  {st}; {time.time()-t0:.1f} s")

out("  Beispiele (bit): h(K), h(T_A) [letzter Besuch], H(E_m|Z_(m+1)) [Umgebung], h(K)/pi(A) [Weg], F_A [Exkursion bei bekanntem Vorzustand]")
ex = []
K = [[ZERO, ONE, ZERO], [ZERO, ZERO, ONE], [HALF, ZERO, HALF]]          # a -> b -> c, c -> {a, c}
ex.append(("14.12., A = {c, a}", K, [2, 0]))
ex.append(("14.12., A = {c}", K, [2]))
K2 = [[ZERO, ZERO, HALF, HALF], [HALF, HALF, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO]]
ex.append(("zwei Wege, A = {a, a'}", K2, [0, 1]))
# a1 -> {a1, a2}, a2 -> b -> a3 -> a1; Zustaende a1=0, a2=1, b=2, a3=3
K3 = [[HALF, HALF, ZERO, ZERO], [ZERO, ZERO, ONE, ZERO], [ZERO, ZERO, ZERO, ONE], [ONE, ZERO, ZERO, ZERO]]
ex.append(("a1 -> {a1, a2}, a2 -> b -> a3 -> a1, A = {a1, a2, a3}", K3, [0, 1, 3]))
K4 = [[ZERO] * 4 for _ in range(4)]
for i in range(4):
    K4[i][(i + 1) % 4] = ONE
ex.append(("4-Zyklus, A = {a1, a2}", K4, [0, 2]))
for name, K, A in ex:
    assert is_irreducible(K)
    pi = stationary(K)
    d = window_extra(K, A, pi)
    retro = d['hK'] / to_mpf(d['piA'])
    HE = retro - H_Z_given_first(K, A, pi)
    out(f"   {name}: h(K) = {fstr(d['hK'])}, h(T_A) = {fstr(d['hT'])}, H(E_m|Z_(m+1)) = {fstr(HE)}, "
        f"h(K)/pi(A) = {fstr(retro)}, F_A = {fstr(d['F_A'])}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
