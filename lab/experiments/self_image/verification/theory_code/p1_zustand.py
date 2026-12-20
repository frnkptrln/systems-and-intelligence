# -*- coding: utf-8 -*-
"""P1: Zustandsbilder und Fenster (Saetze 2.1-2.4, 7.3), eigene Rechnung des Pruefers.

(1) 2.1 und 2.2 auf allen irreduziblen Kernen mit Eintraegen in {0,1/2,1} (n = 3, 4) und
    zusaetzlich mit Eintraegen in {0,1/4,...,1} (n = 3), alle echten Faktoren, Versaetze -3..3.
(2) 2.2 Produktform-Zusatz auf {0,1}^2 (beide Rollen): H(E_t|Y_{t+k}) = 0 => H(Y_t|Y_{t+k}) >= H(X|Y).
(3) 2.3 Thermometer, Rauschboden (eigene Zufallskerne), Infimum 0 fuer einen festen Faktor auf 5 Zustaenden.
(4) 2.4 und 7.3: alle Fenster; Rueckblick-Verlust zweifach (Pfadentropie per Gleichungssystem ohne
    Kac-Formel; woertliches Aufzaehlen bei kreisfreiem B), H(Z0|Z1) = h(T_A), verlustfrei <=> Permutation,
    eps(A) = 1 <=> Wegbedingung.
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *
import numpy as np

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p1_zustand.txt"))
T0 = time.time()


def check_21_22(K, pi, labs, lags=range(-3, 4), st=None, mingap=None):
    n = len(K)
    hK = entropy_rate(K, pi)
    P = {k: matpow(K, k) for k in range(0, 4)}
    for lab in labs:
        st['pairs'] += 1
        hxy = HXgY(pi, lab)
        if not hxy > TOL:
            st['hxy_not_pos'] += 1
        for lag in lags:
            J = joint_lag(K, lab, pi, lag, P[abs(lag)])
            val = Hm(J, (1, 2)) - Hm(J, (2,))
            fn = is_fn(J, (1,), (2,))
            st['lag_checks'] += 1
            if val < hxy - TOL:
                st['viol_21'] += 1
            if (abs(val - hxy) < TOL) != fn:
                st['viol_21_eq'] += 1
            if fn and lag != 0:
                st['eq_lag_nonzero'] += 1
            if not fn:
                g = val - hxy
                mingap[0] = g if mingap[0] is None else min(mingap[0], g)
            if lag >= 1:
                W = CMI(J, (2,), (1,), (0,))
                SF = Hm(J, (0, 2)) - Hm(J, (2,))
                st['w_checks'] += 1
                st['w_pos'] += W > TOL
                if W > SF + TOL:
                    st['viol_22'] += 1
                eq = abs(W - SF) < TOL
                st['eq_22'] += eq
                if eq != fn:
                    st['viol_22_eq'] += 1
        # 2.1(d)
        Jl = {}
        for x in range(n):
            for z in range(n):
                p = pi[x] * K[x][z]
                if p:
                    Jl[(x, z, lab[z])] = p
        if abs(Hm(Jl, (0, 1, 2)) - Hm(Jl, (2,)) - (hxy + hK)) > TOL:
            st['viol_21d'] += 1


out("=== P1 (1): Saetze 2.1, 2.2 ===")
for n, d in ((3, 2), (4, 2), (3, 4)):
    t0 = time.time()
    labs = label_partitions(n, 2, n - 1)
    st = dict(kernels=0, pairs=0, lag_checks=0, viol_21=0, viol_21_eq=0, eq_lag_nonzero=0, viol_21d=0,
              w_checks=0, w_pos=0, viol_22=0, eq_22=0, viol_22_eq=0, hxy_not_pos=0)
    mingap = [None]
    for K in grid_kernels(n, d):
        st['kernels'] += 1
        pi = stationary(K)
        check_21_22(K, pi, labs, st=st, mingap=mingap)
    out(f"n={n}, Raster 1/{d}: {st}")
    out(f"   kleinster Abstand H(X_t|Y_s) - H(X|Y) ohne Gleichheit: {f(mingap[0], 8)} bit; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ (2) Produktform-Zusatz
out("\n=== P1 (2): Satz 2.2, Umgebung allein (Produktform {0,1}^2, beide Rollen, Raster 1/2) ===")
states = [(y, e) for y in (0, 1) for e in (0, 1)]
roles = (("S=y", coord_lab(states, (0,)), coord_lab(states, (1,))),
         ("S=e", coord_lab(states, (1,)), coord_lab(states, (0,))))
st = dict(cases=0, env_lossless=0, viol=0, min_margin=None)
for K in grid_kernels(4, 2):
    pi = stationary(K)
    P = {k: matpow(K, k) for k in (1, 2, 3)}
    for name, lS, lE in roles:
        hxy = HXgY(pi, lS)
        for k in (1, 2, 3):
            st['cases'] += 1
            # (E_t, Y_t, Y_{t+k})
            J = {}
            for x in range(4):
                for z in range(4):
                    p = pi[x] * P[k][x][z]
                    if p:
                        key = (lE[x], lS[x], lS[z])
                        J[key] = J.get(key, 0) + p
            if is_fn(J, (2,), (0,)):
                st['env_lossless'] += 1
                sf = Hm(J, (1, 2)) - Hm(J, (2,))
                mrg = sf - hxy
                st['min_margin'] = mrg if st['min_margin'] is None else min(st['min_margin'], mrg)
                if mrg < -TOL:
                    st['viol'] += 1
out(f"{st}")

# ------------------------------------------------------------------ (3) Satz 2.3
out("\n=== P1 (3): Satz 2.3 ===")
for eps in (Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**6)):
    K = kernel_from_step(states, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    pi = stationary(K)
    lS = coord_lab(states, (0,))
    hxy = HXgY(pi, lS)
    out(f"  Thermometer eps={eps}: H(X|Y) = {f(hxy, 8)}, h(eps) = {f(h2(eps), 8)}")

# Infimum 0 fuer einen festen echten Faktor auf 5 Zustaenden: Fasern {0,1} | {2,3,4}
out("  fester Faktor auf 5 Zustaenden, Fasern {0,1}|{2,3,4}: Kern 'springe zum Vertreter der Zielfaser' + eps-Rauschen")
lab5 = (0, 0, 1, 1, 1)
rep = {0: 0, 1: 2}
Q = [[Fr(1, 3), Fr(2, 3)], [Fr(1, 2), Fr(1, 2)]]
for eps in (Fr(1, 10), Fr(1, 100), Fr(1, 1000), Fr(1, 10**5)):
    K = [[(1 - eps) * (Q[lab5[w]][lab5[z]] if z == rep[lab5[z]] else 0) + eps / 5 for z in range(5)] for w in range(5)]
    assert is_stochastic(K) and irreducible(K)
    pi = stationary(K)
    hxy = HXgY(pi, lab5)
    out(f"    eps={eps}: H(X|Y) = {f(hxy, 6)} bit")

# Rauschboden mit eigenen Zufallskernen (float)
rng = random.Random(20261215)
worst = None
cnt = viol = 0
for n in (3, 4, 5, 6):
    for delta in (0.01, 0.05, 0.1):
        if delta * n > 1:
            continue
        for _ in range(60):
            R = np.array([[rng.random() for _ in range(n)] for _ in range(n)])
            R = R / R.sum(axis=1, keepdims=True)
            Kf = (1 - n * delta) * R + delta
            w, v = np.linalg.eig(Kf.T)
            pv = np.real(v[:, np.argmin(abs(w - 1))])
            pv = pv / pv.sum()
            nbk = rng.randint(1, n - 1)
            while True:
                lab = [rng.randrange(nbk) for _ in range(n)]
                if len(set(lab)) == nbk:
                    break
            Hx = -sum(p * math.log2(p) for p in pv)
            py = {}
            for x, p in enumerate(pv):
                py[lab[x]] = py.get(lab[x], 0) + p
            Hy = -sum(p * math.log2(p) for p in py.values())
            sizes = [lab.count(s) for s in set(lab)]
            m_ns = sum(1 for s in sizes if s >= 2)
            hd = -delta * math.log2(delta) - (1 - delta) * math.log2(1 - delta)
            bound = (n - nbk + m_ns) * delta * hd
            cnt += 1
            if Hx - Hy < bound - 1e-12 or Hx - Hy < 2 * delta * hd - 1e-12:
                viol += 1
            r = (Hx - Hy) / bound
            worst = r if worst is None else min(worst, r)
out(f"  Rauschboden: {cnt} Zufallskerne (eigener Seed), Verletzungen {viol}, kleinstes Verhaeltnis zur verfeinerten Schranke {f(worst, 5)}")

# ------------------------------------------------------------------ (4) Satz 2.4, 7.3
out("\n=== P1 (4): Satz 2.4 und 7.3, alle Fenster (Raster 1/2, n = 3, 4) ===")


def path_condition(K, A, B):
    """Wegbedingung exakt: B kreisfrei und je (a, a') hoechstens ein Wort."""
    if not b_acyclic(K, B):
        return False
    for a in A:
        cnt = {}
        for (exc, z1), p in return_words(K, A, a).items():
            cnt[z1] = cnt.get(z1, 0) + 1
        if any(c > 1 for c in cnt.values()):
            return False
    return True


for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, viol_HZ0gZ1=0, viol_dp=0, max_dp_dev=0.0, lossless=0, perm_pairs=0, viol_lossless_perm=0,
              acyclic=0, viol_enum=0, viol_enumFA=0, hK_pos=0, viol_eps_range=0, eps1=0, viol_eps1_F0=0,
              viol_F0_path=0, F0_and_hKpos=0, hT0_and_hKpos=0)
    for K in grid_kernels(n, 2):
        pi = stationary(K)
        hK = entropy_rate(K, pi)
        perm = is_perm(K)
        for r in range(1, n):
            for A in combinations(range(n), r):
                st['pairs'] += 1
                W = window(K, A, pi)
                A_, B, T, piA = W['A'], W['B'], W['T'], W['piA']
                JZ = {}
                for i, a in enumerate(A_):
                    for j, a2 in enumerate(A_):
                        if piA[i] * T[i][j]:
                            JZ[(a, a2)] = piA[i] * T[i][j]
                hT = math.fsum(float(piA[i]) * H(T[i]) for i in range(len(A_)))
                if abs((Hm(JZ, (0, 1)) - Hm(JZ, (1,))) - hT) > TOL:
                    st['viol_HZ0gZ1'] += 1
                retro = hK / float(W['piA_tot'])
                dp = path_entropy_dp(K, A_, B)
                retro_dp = math.fsum(float(piA[i]) * dp[a] for i, a in enumerate(A_))
                st['max_dp_dev'] = max(st['max_dp_dev'], abs(retro_dp - retro))
                if abs(retro_dp - retro) > 1e-9:
                    st['viol_dp'] += 1
                FA = retro - hT
                lossless = retro < TOL
                st['lossless'] += lossless
                st['perm_pairs'] += perm
                if lossless != perm:
                    st['viol_lossless_perm'] += 1
                pc = path_condition(K, A_, B)
                if (abs(FA) < 1e-9) != pc:
                    st['viol_F0_path'] += 1
                if b_acyclic(K, B):
                    st['acyclic'] += 1
                    Jw = {}
                    for i, a in enumerate(A_):
                        for (exc, z1), p in return_words(K, A_, a).items():
                            Jw[(a, exc, z1)] = piA[i] * p
                    assert sum(Jw.values()) == 1
                    if abs(Hm(Jw, (0, 1, 2)) - Hm(Jw, (2,)) - retro) > TOL:
                        st['viol_enum'] += 1
                    if abs(Hm(Jw, (0, 1, 2)) - Hm(Jw, (0, 2)) - FA) > TOL:
                        st['viol_enumFA'] += 1
                if hK > TOL:
                    st['hK_pos'] += 1
                    epsA = float(W['piA_tot']) * hT / hK
                    if epsA < -TOL or epsA > 1 + TOL:
                        st['viol_eps_range'] += 1
                    e1 = abs(epsA - 1) < 1e-9
                    st['eps1'] += e1
                    if e1 != pc:
                        st['viol_eps1_F0'] += 1
                    st['F0_and_hKpos'] += pc
                    st['hT0_and_hKpos'] += hT < TOL
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")

out("\nBeispiele (Fenster):")
ex = {
    "14.12.: a->b->c, c->{a,c}; A={c,a}": ([[0, 1, 0], [0, 0, 1], [HALF, 0, HALF]], (0, 2)),
    "zwei Wege a->{b1,b2}->a', a'->{a,a'}; A={a,a'}": ([[0, 0, HALF, HALF], [HALF, HALF, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]], (0, 1)),
    "4-Zyklus; A={a1,a2}": ([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]], (0, 2)),
}
for name, (K, A) in ex.items():
    K = [[Fr(v) for v in r] for r in K]
    pi = stationary(K)
    W = window(K, A, pi)
    hK = entropy_rate(K, pi)
    hT = math.fsum(float(W['piA'][i]) * H(W['T'][i]) for i in range(len(A)))
    out(f"  {name}: h(K)={f(hK)}, pi(A)={W['piA_tot']}, Verlust h(K)/pi(A)={f(hK/float(W['piA_tot']))}, "
        f"h(T_A)={f(hT)}, F_A={f(hK/float(W['piA_tot'])-hT, 6)}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
