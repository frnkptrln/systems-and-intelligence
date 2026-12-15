# -*- coding: utf-8 -*-
"""K1 Zustandsbilder (Abschnitt 2 von ../saetze.md).

(1) Satz 2.1 (Schubfach fuer alle Zeitversaetze), alle irreduziblen Kerne mit Eintraegen in {0,1/2,1}
    auf 3 und 4 Zustaenden, alle echten Faktoren (2..n-1 Fasern), Versaetze -3..3:
      H(X_t | Y_{t+k}) >= H(X|Y) > 0, Gleichheit <=> Y_{t+k} f.s. Funktion von X_t (exakt geprueft).
    Dazu die Identitaet H(X_t, X_{t+1} | Y_{t+1}) = H(X|Y) + h(K).
(2) Satz 2.2 (Weltbild <= Selbstvergessen), dieselben Paare, k = 1..3:
      I(Y_{t+k}; X_t | Y_t) <= H(Y_t | Y_{t+k}), Gleichheit <=> Y_{t+k} Funktion von X_t.
(3) Satz 2.3: Thermometer (Infimum 0) und Rauschboden H(X|Y) >= 2 delta h(delta) bei min K >= delta.
(4) Satz 2.4 (Fenster): H(Z_0 | Z_1) = h(T_A); Rueckblick-Verlust H(Z_0, E_0 | Z_1) = h(K)/pi(A);
    unabhaengig durch woertliches Aufzaehlen aller Rueckkehrwoerter, wo der B-Graph kreisfrei ist;
    verlustfrei <=> h(K) = 0 <=> K Permutation; Erlebnisanteil eps(A) = pi(A) h(T_A)/h(K).

Ausgabe: out_k1_zustand.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib4 import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_k1_zustand.txt"))
T0 = time.time()

# ------------------------------------------------------------------ (1)+(2)
out("=== K1 (1)+(2): Satz 2.1 und 2.2, alle {0,1/2,1}-Kerne, alle echten Faktoren ===")
for n in (3, 4):
    t0 = time.time()
    parts = all_partitions(n, 2, n - 1)
    st = dict(kernels=0, pairs=0, lag_checks=0, viol_ineq=0, viol_eqcase=0, eq_lag0=0, eq_lag_nonzero=0,
              viol_last_step=0, viol_world_self=0, viol_world_self_eq=0, world_self_eq=0, world_pos=0)
    min_gap = None
    for K in half_kernels(n):
        st['kernels'] += 1
        pi = stationary(K)
        hK = entropy_rate(K, pi)
        Ppow = {k: matpow(K, k) for k in range(0, 4)}
        for P in parts:
            lab = labels_of(P, n)
            st['pairs'] += 1
            hxy = HX_given_Y(pi, lab)
            assert hxy > EPS, "echter Faktor muss H(X|Y) > 0 haben"
            for lag in range(-3, 4):
                J = lag_joint(K, lab, pi, lag, Ppow[abs(lag)])          # (Y_t, X_t, Y_{t+lag})
                val = Hj(J, (1, 2)) - Hj(J, (2,))                      # H(X_t | Y_{t+lag})
                fn = is_function_of(J, (1,), (2,))
                st['lag_checks'] += 1
                if val < hxy - TOL:
                    st['viol_ineq'] += 1
                if (abs(val - hxy) < TOL) != fn:
                    st['viol_eqcase'] += 1
                if fn:
                    st['eq_lag0' if lag == 0 else 'eq_lag_nonzero'] += 1
                else:
                    gap = val - hxy
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                if lag >= 1:
                    world = CMI(J, (2,), (1,), (0,))                  # I(Y_{t+k}; X_t | Y_t)
                    selfforget = Hj(J, (0, 2)) - Hj(J, (2,))          # H(Y_t | Y_{t+k})
                    if world > TOL:
                        st['world_pos'] += 1
                    if world > selfforget + TOL:
                        st['viol_world_self'] += 1
                    eqws = abs(world - selfforget) < TOL
                    st['world_self_eq'] += eqws
                    if eqws != fn:
                        st['viol_world_self_eq'] += 1
            # letzter Schritt
            Jl = {}
            for x in range(n):
                for z in range(n):
                    if pi[x] * K[x][z]:
                        Jl[(x, z, lab[z])] = pi[x] * K[x][z]
            v = Hj(Jl, (0, 1, 2)) - Hj(Jl, (2,))
            if abs(v - (hxy + hK)) > TOL:
                st['viol_last_step'] += 1
    out(f"n={n}: {st}")
    out(f"   kleinster Abstand H(X_t|Y_s) - H(X|Y) im Nicht-Gleichheitsfall: {fstr(min_gap)} bit; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (3) Thermometer, Rauschboden
out("\n=== K1 (3): Satz 2.3 ===")
out("Thermometer y' = e, e' = e xor Bern(eps): H(X|Y) = h(eps) -> 0 (Infimum 0, nicht angenommen)")


def thermometer(eps):
    eps = Fr(eps)
    return product_kernel((2, 2), lambda s: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})


for eps in (Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**6)):
    K, states = thermometer(eps)
    assert is_irreducible(K)
    pi = stationary(K)
    labS = coord_labels(states, (0,))
    v = HX_given_Y(pi, labS)
    out(f"  eps={eps}: H(X|Y) = {fstr(v)} bit, h(eps) = {fstr(h2(eps))}, Differenz {fstr(abs(v - h2(eps)), 3)}")

out("Rauschboden: Zufallskerne mit min K >= delta, zufaellige echte Faktoren; Schranke 2 delta h(delta)")
rng = random.Random(4)
worst = None
cnt = 0
for n in (3, 4, 5, 6):
    for delta in (Fr(1, 100), Fr(1, 20), Fr(1, 10)):
        if delta * n > 1:
            continue
        for _ in range(40):
            R = random_kernel(rng, n)
            K = [[(1 - n * delta) * R[x][y] + delta for y in range(n)] for x in range(n)]
            assert is_stochastic(K) and min(min(r) for r in K) >= delta
            pi = stationary(K)
            nb = rng.randint(1, n - 1)
            while True:
                lab = [rng.randrange(nb) for _ in range(n)]
                if len(set(lab)) == nb:
                    break
            # Etiketten neu nummerieren
            ren = {v: i for i, v in enumerate(dict.fromkeys(lab))}
            lab = [ren[v] for v in lab]
            v = HX_given_Y(pi, lab)
            sizes = [lab.count(s) for s in range(nb)]
            m_ns = sum(1 for s in sizes if s >= 2)
            b_simple = 2 * to_mpf(delta) * h2(delta)
            b_refined = (n - nb + m_ns) * to_mpf(delta) * h2(delta)
            cnt += 1
            if v < b_refined - TOL or v < b_simple - TOL:
                out("  VERLETZT", n, delta, lab)
            r = v / b_refined
            worst = r if worst is None else min(worst, r)
out(f"  {cnt} Faelle, keine Verletzung; kleinstes Verhaeltnis H(X|Y) / verfeinerte Schranke = {fstr(worst, 6)}")

# ------------------------------------------------------------------ (4) Fenster
out("\n=== K1 (4): Satz 2.4, Fenster, alle {0,1/2,1}-Kerne auf 3 und 4 Zustaenden, alle Fenster ===")
for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, viol_retro_self=0, lossless=0, perm_kernels=0, viol_lossless_iff_perm=0,
              acyclic_enum=0, viol_enum=0, eps_eq1=0, viol_eps_range=0, viol_eps_iff_F0=0)
    for K in half_kernels(n):
        pi = stationary(K)
        is_perm = all(sum(1 for v in r if v) == 1 for r in K)
        st['perm_kernels'] += is_perm
        for r in range(1, n):
            for A in combinations(range(n), r):
                A = list(A)
                st['pairs'] += 1
                d = window_extra(K, A, pi)
                if abs(d['H_Z0_gZ1'] - d['hT']) > TOL:
                    st['viol_retro_self'] += 1
                retro = d['hK'] / to_mpf(d['piA'])               # = H(Z0,E0|Z1) nach 3.1 + Stationaritaet
                lossless = retro < TOL
                st['lossless'] += lossless
                if lossless != is_perm:
                    st['viol_lossless_iff_perm'] += 1
                if b_acyclic(K, A):
                    # unabhaengig: woertliches Aufzaehlen von (Z0, E0, Z1) unter dem stationaeren Spurmass
                    st['acyclic_enum'] += 1
                    piA = d['piA']
                    Jw = {}
                    for a in A:
                        for (exc, z1), p in return_words_acyclic(K, A, a).items():
                            Jw[(a, exc, z1)] = pi[a] / piA * p
                    assert sum(Jw.values()) == 1
                    val = Hj(Jw, (0, 1, 2)) - Hj(Jw, (2,))
                    if abs(val - retro) > TOL:
                        st['viol_enum'] += 1
                if d['hK'] > EPS:
                    eps_A = to_mpf(d['piA']) * d['hT'] / d['hK']
                    if eps_A < -TOL or eps_A > 1 + TOL:
                        st['viol_eps_range'] += 1
                    e1 = abs(eps_A - 1) < TOL
                    st['eps_eq1'] += e1
                    if e1 != (abs(d['F_A']) < TOL):
                        st['viol_eps_iff_F0'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

out("\nBeispiele (Fenster):")
# Beispiel vom 14.12.: a -> b -> c, c -> {a, c} je 1/2; Fenster {c, a}
a, b, c = 0, 1, 2
K = [[ZERO, ONE, ZERO], [ZERO, ZERO, ONE], [HALF, ZERO, HALF]]
d = window_extra(K, [c, a])
out(f"  14.12.: h(K) = {fstr(d['hK'])}, pi(A) = {d['piA']}, Verlust h(K)/pi(A) = {fstr(d['hK']/to_mpf(d['piA']))}"
    f" = h(T_A) {fstr(d['hT'])} (selbst) + F_A {fstr(d['F_A'], 6)} (Welt)")
# zwei Wege zwischen denselben Endpunkten: a -> {b1, b2} je 1/2, b1 -> a', b2 -> a', a' -> {a, a'} je 1/2
K = [[ZERO, ZERO, HALF, HALF], [HALF, HALF, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO]]
assert is_irreducible(K)
d = window_extra(K, [0, 1])
pi = stationary(K)
Jw = {}
for a0 in (0, 1):
    for (exc, z1), p in return_words_acyclic(K, [0, 1], a0).items():
        Jw[(a0, exc, z1)] = pi[a0] / d['piA'] * p
out(f"  Zwei Wege a->b1->a', a->b2->a': h(K) = {fstr(d['hK'])}, pi(A) = {d['piA']}, "
    f"H(Z0,E0|Z1) aufgezaehlt = {fstr(Hj(Jw,(0,1,2)) - Hj(Jw,(2,)))}, h(K)/pi(A) = {fstr(d['hK']/to_mpf(d['piA']))}, "
    f"h(T_A) = {fstr(d['hT'])}, F_A = {fstr(d['F_A'])}")
# deterministischer 4-Zyklus a1 -> b1 -> a2 -> b2 -> a1, A = {a1, a2}
K = [[ZERO] * 4 for _ in range(4)]
for i in range(4):
    K[i][(i + 1) % 4] = ONE
d = window_extra(K, [0, 2])
out(f"  4-Zyklus, A = {{a1, a2}}: h(K) = {fstr(d['hK'])}, Rueckblick-Verlust 0; offen: Delta > 0 (siehe k4); "
    f"unter Eingriff H(X | Z0, N0, Z1) = {fstr(d['H_X_gZ'])}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
