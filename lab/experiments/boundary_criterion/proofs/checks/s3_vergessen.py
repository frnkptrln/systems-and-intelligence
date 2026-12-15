# -*- coding: utf-8 -*-
"""S3 Vergessen: h(K) = pi(A) [h(T_A) + F_A],  F_A = H(E | Z0, Z1).

Gleichwertig: H(E, Z1 | Z0) = h(K)/pi(A) unter dem stationaeren Spurmass (Z0 ~ pi_A).

Pruefwege
 (1) Formelweg: Pfadentropie ueber Green-Matrix (Schritt (i)) und Zyklusformel (Schritt (ii), exakt).
     Dazu Ungleichung pi(A) h(T_A) <= h(K), Gleichheit <=> Einweg-Bedingung, Zahlen vom 14.12.
 (2) Unabhaengig: woertliches Aufzaehlen der Exkursionspfade (gruppiert nach exakter Pfadwahrscheinlichkeit)
     bis Laenge M, mit beweisbarer Restschranke; verglichen mit h(K)/pi(A) (Identitaet) und mit (i) je Start.
     Bei Kernen mit Eintraegen in {0,1/2,1} ist alles ausser der Restschranke exakt rational (bit).
 (3) Transfermatrix-Summe der Pfadentropie bis Laenge M fuer allgemeine rationale Zufallskerne.

Ausgabe: out_s3_vergessen.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s3_vergessen.txt"))


def windows_of(n):
    return [list(A) for r in range(1, n) for A in combinations(range(n), r)]


def is_dyadic(K):
    return all(x in (ZERO, HALF, ONE) for r in K for x in r)


def H_exact_dyadic(row):
    """Entropie (bit) einer Zeile mit Eintraegen in {0,1/2,1}: exakt rational."""
    return Fr(sum(1 for x in row if x == HALF), 2)


def path_entropy_formula(K, A, a, B, G):
    """(i): H_a(Pfad) = H(K(a,.)) + sum_x (v_a G)_x H(K(x,.))."""
    w = vecmat([K[a][y] for y in B], G)
    if is_dyadic(K):
        return H_exact_dyadic(K[a]) + sum((w[i] * H_exact_dyadic(K[x]) for i, x in enumerate(B)), ZERO)
    return H(K[a]) + mp.fsum(to_mpf(w[i]) * H(K[x]) for i, x in enumerate(B))


def F_formula(K, A, pi=None):
    if pi is None:
        pi = stationary(K)
    B, G, Hm = hitting(K, A)
    T = trace_kernel(K, A)
    piA = sum((pi[a] for a in A), ZERO)
    hT = mp.fsum(to_mpf(pi[a] / piA) * H(T[i]) for i, a in enumerate(A))
    Hpath = mp.mpf(0)
    for a in A:
        v = path_entropy_formula(K, A, a, B, G)
        Hpath += to_mpf(pi[a] / piA) * (v if isinstance(v, mp.mpf) else to_mpf(v))
    return hT, Hpath - hT, piA, T, B, G


def cycle_formula_exact(K, A, pi):
    """(ii) exakt: mu(y) = E_{pi_A}[#Besuche in y vor Rueckkehr] = pi(y)/pi(A)."""
    B, G, Hm = hitting(K, A)
    piA = sum((pi[a] for a in A), ZERO)
    mu = [ZERO] * len(K)
    for a in A:
        pa = pi[a] / piA
        mu[a] += pa
        w = vecmat([K[a][y] for y in B], G)
        for i, x in enumerate(B):
            mu[x] += pa * w[i]
    return all(mu[y] == pi[y] / piA for y in range(len(K)))


def walk_condition(K, A):
    """Hoechstens ein Weg a -> ... -> a' mit Innerem in B (im Traegergraphen), fuer alle a, a' in A."""
    n = len(K)
    B = complement(n, A)
    nb = len(B)
    adj = lambda x, y: 1 if K[x][y] != 0 else 0
    ABB = [[adj(x, y) for y in B] for x in B]
    P = [row[:] for row in ABB]
    S = [[1 if i == j else 0 for j in range(nb)] for i in range(nb)]
    for _ in range(nb + 1):
        if all(v == 0 for r in P for v in r):
            break
        S = [[S[i][j] + P[i][j] for j in range(nb)] for i in range(nb)]
        P = [[sum(P[i][k] * ABB[k][j] for k in range(nb)) for j in range(nb)] for i in range(nb)]
    if any(v != 0 for r in P for v in r):
        return False  # Zyklus in B: unendlich viele Wege
    for a in A:
        for a2 in A:
            cnt = adj(a, a2) + sum(adj(a, B[i]) * S[i][j] * adj(B[j], a2) for i in range(nb) for j in range(nb))
            if cnt > 1:
                return False
    return True


def tail_bound(PT, ELT, M, nstates):
    """Schranke fuer -sum p log2 p ueber Pfade der Laenge > M:
    P_T [log2(1/P_T) + log2(e mu) + E[tau|T] log2 |Omega|], mu = E[tau - M | T] >= 1."""
    if PT == 0:
        return mp.mpf(0)
    PT = PT if isinstance(PT, mp.mpf) else to_mpf(PT)
    ELT = ELT if isinstance(ELT, mp.mpf) else to_mpf(ELT)
    ET = ELT / PT
    mu = max(ET - M, mp.mpf(1))
    return PT * (mp.log(1 / PT, 2) + mp.log(mp.e * mu, 2) + ET * mp.log(nstates, 2))


def enum_dyadic(K, A, a, M, B, G):
    """Woertliche Aufzaehlung fuer Kerne mit Eintraegen in {0,1/2,1}.
    Pfade gruppiert nach Wahrscheinlichkeit 2^-k (Zaehler je Zustand und k, ganze Zahlen).
    Rueckgabe exakt: Summe -p log2 p (= sum c k 2^-k) ueber abgeschlossene Pfade der Laenge <= M,
    Masse je Eintrittszustand, Restmasse P(tau > M), E[tau 1{tau > M}]."""
    n = len(K)
    Aset = set(A)
    D = 1 << M  # gemeinsamer Nenner 2^M
    Hnum = 0
    massnum = {b: 0 for b in A}
    cnt = {}
    for y in range(n):
        k = K[a][y]
        if k == 0:
            continue
        sh = 1 if k == HALF else 0
        if y in Aset:
            Hnum += sh * (D >> sh)
            massnum[y] += D >> sh
        else:
            arr = cnt.setdefault(y, [0] * (M + 2))
            arr[sh] += 1
    for L in range(2, M + 1):
        new = {}
        for x, arr in cnt.items():
            for y in range(n):
                k = K[x][y]
                if k == 0:
                    continue
                sh = 1 if k == HALF else 0
                if y in Aset:
                    for kk in range(L):
                        c = arr[kk]
                        if c:
                            e = kk + sh
                            Hnum += c * e * (D >> e)
                            massnum[y] += c * (D >> e)
                else:
                    nar = new.setdefault(y, [0] * (M + 2))
                    for kk in range(L):
                        c = arr[kk]
                        if c:
                            nar[kk + sh] += c
        cnt = new
        if not cnt:
            break
    Bidx = {x: i for i, x in enumerate(B)}
    PT = ZERO
    ELT = ZERO
    for x, arr in cnt.items():
        mx = Fr(sum(c * (D >> kk) for kk, c in enumerate(arr) if c), D)
        PT += mx
        ELT += mx * (M + sum(G[Bidx[x]], ZERO))
    return Fr(Hnum, D), {b: Fr(v, D) for b, v in massnum.items()}, PT, ELT


def enum_general(K, A, a, M, B, G):
    """Woertliche Aufzaehlung fuer beliebige rationale Kerne (Gruppierung nach exaktem Bruch)."""
    n = len(K)
    Aset = set(A)
    Hsum = mp.mpf(0)
    massd = {b: ZERO for b in A}
    frontier = {}
    for y in range(n):
        p = K[a][y]
        if p == 0:
            continue
        if y in Aset:
            Hsum += plogp(p)
            massd[y] += p
        else:
            d = frontier.setdefault(y, {})
            d[p] = d.get(p, 0) + 1
    for L in range(2, M + 1):
        new = {}
        for x, d in frontier.items():
            for y in range(n):
                k = K[x][y]
                if k == 0:
                    continue
                if y in Aset:
                    for p, c in d.items():
                        q = p * k
                        Hsum += c * plogp(q)
                        massd[y] += c * q
                else:
                    ny = new.setdefault(y, {})
                    for p, c in d.items():
                        q = p * k
                        ny[q] = ny.get(q, 0) + c
        frontier = new
        if not frontier:
            break
    Bidx = {x: i for i, x in enumerate(B)}
    PT = ZERO
    ELT = ZERO
    for x, d in frontier.items():
        mx = sum((p * c for p, c in d.items()), ZERO)
        PT += mx
        ELT += mx * (M + sum(G[Bidx[x]], ZERO))
    return Hsum, massd, PT, ELT


def transfer(K, A, a, M, B, G):
    """Transfermatrix-Summe der Pfadentropie (Massen und Summen in mpf)."""
    n = len(K)
    Aset = set(A)
    Hsum = mp.mpf(0)
    m, s = {}, {}
    for y in range(n):
        k = K[a][y]
        if k == 0:
            continue
        if y in Aset:
            Hsum += plogp(k)
        else:
            m[y] = m.get(y, mp.mpf(0)) + to_mpf(k)
            s[y] = s.get(y, mp.mpf(0)) + plogp(k)
    for L in range(2, M + 1):
        m2, s2 = {}, {}
        for x in m:
            for y in range(n):
                k = K[x][y]
                if k == 0:
                    continue
                kk = to_mpf(k)
                contrib = kk * s[x] + m[x] * plogp(k)
                if y in Aset:
                    Hsum += contrib
                else:
                    m2[y] = m2.get(y, mp.mpf(0)) + m[x] * kk
                    s2[y] = s2.get(y, mp.mpf(0)) + contrib
        m, s = m2, s2
        if not m:
            break
    Bidx = {x: i for i, x in enumerate(B)}
    PT = mp.fsum(m.values()) if m else mp.mpf(0)
    ELT = mp.fsum(m[x] * (M + to_mpf(sum(G[Bidx[x]], ZERO))) for x in m) if m else mp.mpf(0)
    return Hsum, PT, ELT


def check_case(K, A, M, method):
    """Prueft H(E,Z1|Z0) = h(K)/pi(A) durch Aufzaehlung; zusaetzlich je Start gegen (i) und T_A gegen Massen."""
    pi = stationary(K)
    B, G, Hm = hitting(K, A)
    T = trace_kernel(K, A)
    piA = sum((pi[a] for a in A), ZERO)
    hK = entropy_rate(K, pi)
    dyad = is_dyadic(K)
    if dyad:
        hK_exact = sum((pi[x] * H_exact_dyadic(K[x]) for x in range(len(K))), ZERO)
    low_exact = ZERO
    low = mp.mpf(0)
    bnd = mp.mpf(0)
    okT = okS = True
    for i, a in enumerate(A):
        pa = pi[a] / piA
        if method == 'enum':
            if dyad:
                Hs, massd, PT, ELT = enum_dyadic(K, A, a, M, B, G)
            else:
                Hs, massd, PT, ELT = enum_general(K, A, a, M, B, G)
            for j, b in enumerate(A):
                if not (massd[b] <= T[i][j] <= massd[b] + PT):
                    okT = False
        else:
            Hs, PT, ELT = transfer(K, A, a, M, B, G)
        tb = tail_bound(PT, ELT, M, len(K))
        Hf = path_entropy_formula(K, A, a, B, G)
        Hf_m = Hf if isinstance(Hf, mp.mpf) else to_mpf(Hf)
        Hs_m = Hs if isinstance(Hs, mp.mpf) else to_mpf(Hs)
        if isinstance(Hs, Fr) and isinstance(Hf, Fr):
            if not (Hs <= Hf and to_mpf(Hf - Hs) <= tb + EPS):
                okS = False
        elif not (Hs_m - EPS <= Hf_m <= Hs_m + tb + EPS):
            okS = False
        if isinstance(Hs, Fr):
            low_exact += pa * Hs
        low += to_mpf(pa) * Hs_m
        bnd += to_mpf(pa) * tb
    target = hK / to_mpf(piA)
    if dyad and method == 'enum':
        tgt = hK_exact / piA
        inside = (low_exact <= tgt) and (to_mpf(tgt - low_exact) <= bnd + EPS)
    else:
        inside = (low - EPS <= target <= low + bnd + EPS)
    return inside, okT, okS, bnd


def run_block(label, cases, M, method, target=mp.mpf(10) ** (-12), Mmax=None):
    """Prueft alle Faelle; verdoppelt M je Fall, bis die Restschranke <= target ist (hoechstens Mmax)."""
    t0 = time.time()
    cnt = dict(cases=0, outside=0, T_bad=0, start_bad=0, bound_above_target=0)
    maxb = mp.mpf(0)
    maxM = M
    for K, A in cases:
        m = M
        while True:
            inside, okT, okS, bnd = check_case(K, A, m, method)
            if bnd <= target or Mmax is None or 2 * m > Mmax:
                break
            m *= 2
        maxM = max(maxM, m)
        cnt['cases'] += 1
        cnt['outside'] += (not inside)
        cnt['T_bad'] += (not okT)
        cnt['start_bad'] += (not okS)
        cnt['bound_above_target'] += (bnd > target)
        maxb = max(maxb, bnd)
    out(f"{label}, M={M}..{maxM}: {cnt}; groesste Restschranke {fstr(maxb, 4)} bit "
        f"(Ziel {fstr(target, 2)}); {time.time()-t0:.1f} s")


# ------------------------------------------------------------------ (1) Formelweg, Ungleichung, Gleichheit
out("=== S3 (1): Formelweg auf allen Kernen mit Eintraegen in {0,1/2,1} ===")
for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, viol_identity=0, viol_cycle=0, viol_ineq=0, equality=0, viol_eqchar=0,
              strict_per_step_viol=0, pairs_2win=0)
    maxdev = mp.mpf(0)
    for K in half_kernels(n):
        pi = stationary(K)
        hK = entropy_rate(K, pi)
        for A in windows_of(n):
            st['pairs'] += 1
            hT, FA, piA, T, B, G = F_formula(K, A, pi)
            dev = abs(hK - to_mpf(piA) * (hT + FA))
            maxdev = max(maxdev, dev)
            if dev > EPS:
                st['viol_identity'] += 1
            if not cycle_formula_exact(K, A, pi):
                st['viol_cycle'] += 1
            gap = hK - to_mpf(piA) * hT
            if gap < -EPS:
                st['viol_ineq'] += 1
            eq = abs(gap) < EPS
            st['equality'] += eq
            if eq != walk_condition(K, A):
                st['viol_eqchar'] += 1
            if n == 3 and len(A) == 2:
                st['pairs_2win'] += 1
                if hT > hK + EPS:
                    st['strict_per_step_viol'] += 1
    out(f"n={n} ({time.time()-t0:.1f} s): {st}; max |h(K) - pi(A)(h(T_A)+F_A)| = {fstr(maxdev, 3)}")
out("  strict_per_step_viol: Faelle h(T_A) > h(K) bei 3 Zustaenden und |A|=2 (Literaturpruefung: 69 von 195).")

# ------------------------------------------------------------------ Beispiel vom 14.12.
out("\n=== Beispiel vom 14.12.: a->b->c, c->{a,c} je 1/2, Fenster {c,a} ===")
K = [[ZERO, ONE, ZERO], [ZERO, ZERO, ONE], [HALF, ZERO, HALF]]
pi = stationary(K)
A = [0, 2]
hK = entropy_rate(K, pi)
hT, FA, piA, T, B, G = F_formula(K, A, pi)
out("pi =", [str(x) for x in pi], "| T_A (Reihenfolge a,c) =", [[str(x) for x in r] for r in T])
out("h(K) =", fstr(hK), "bit; h(T_A) =", fstr(hT), "bit; pi(A) =", piA, "; pi(A) h(T_A) =", fstr(to_mpf(piA) * hT),
    "; F_A =", fstr(FA), "; Einweg-Bedingung:", walk_condition(K, A))
A = [0]
hT, FA, piA, T, B, G = F_formula(K, A, pi)
out("Fenster {a}: h(T_A) =", fstr(hT), "; F_A =", fstr(FA), "= h(K)/pi(a) =", fstr(hK / to_mpf(piA)), "(Ekroot-Cover-Fall)")

# ------------------------------------------------------------------ (2) Aufzaehlung mit Restschranke
out("\n=== S3 (2): woertliche Aufzaehlung der Exkursionen, Vergleich mit h(K)/pi(A) und (i) je Start ===")
cases3 = [(K, A) for K in half_kernels(3) for A in windows_of(3)]
run_block("n=3, alle 65 Kerne x 6 Fenster (exakt rational + Restschranke)", cases3, 160, 'enum',
          target=mp.mpf(10) ** (-12), Mmax=1280)
k4 = list(half_kernels(4))
cases4 = [(K, A) for K in k4 for A in windows_of(4)]
run_block(f"n=4, alle {len(k4)} Kerne x 14 Fenster (exakt rational + Restschranke)", cases4, 150, 'enum',
          target=mp.mpf(10) ** (-12), Mmax=1200)
rng = random.Random(20261215)


def fast_exit_kernel(n, A, maxw=3):
    """Allgemeiner rationaler Zufallskern; jede B-Zeile hat Austrittsmasse >= 2/3 (schneller Abfall)."""
    B = complement(n, A)
    while True:
        K = []
        for x in range(n):
            if x in B:
                w = [0] * n
                for a in A:
                    w[a] = rng.randint(0, maxw)
                if sum(w[a] for a in A) == 0:
                    w[rng.choice(A)] = 1
                budget = sum(w[a] for a in A) // 2      # interne Masse <= Austrittsmasse/2
                for b in B:
                    if budget > 0 and rng.random() < 0.6:
                        v = rng.randint(1, budget)
                        w[b] = v
                        budget -= v
            else:
                w = [0 if rng.random() < 0.3 else rng.randint(1, maxw) for _ in range(n)]
                if sum(w) == 0:
                    w[rng.randrange(n)] = 1
            s = sum(w)
            K.append([Fr(v, s) for v in w])
        if len(K) == n and is_irreducible(K):
            return K


casesR = []
for n in (4, 5):
    for _ in range(30):
        r = rng.randint(1, n - 1)
        A = sorted(rng.sample(range(n), r))
        casesR.append((fast_exit_kernel(n, A), A))
run_block("allgemeine rationale Zufallskerne mit schnellem Austritt, n=4,5 (je 30)", casesR, 30, 'enum',
          target=mp.mpf(10) ** (-12), Mmax=120)

# ------------------------------------------------------------------ (3) Transfermatrix
out("\n=== S3 (3): Transfermatrix-Summe der Pfadentropie (allgemeine rationale Zufallskerne) ===")
casesT = []
for n in (4, 5, 6):
    for _ in range(15):
        K = random_kernel(rng, n, maxw=5)
        for A in rng.sample(windows_of(n), 3):
            casesT.append((K, A))
run_block("Zufallskerne n=4,5,6 (Gewichte 0..5), je 15 Kerne x 3 Fenster", casesT, 300, 'transfer',
          target=mp.mpf(10) ** (-15), Mmax=40000)
out.save()
