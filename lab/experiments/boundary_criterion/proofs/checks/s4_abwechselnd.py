# -*- coding: utf-8 -*-
"""S4 Zerfall, abwechselnd: Omega = A_1 u ... u A_k.

Prueft: alle Fenster abgeschottet <=> Bloecke K_{A_j A_i} = e_ji rho_i^T (gemeinsames rho_i);
Spurformel; Uebergabekette Markov mit M(i,j) = rho_i^T (I-K_ii)^{-1} e_ij ab dem ersten Wechsel;
Gegenbeispiele zur Umkehrung; Unabhaengigkeit der Spuren abgeschotteter disjunkter Fenster.

Die Spur-Praefixgesetze werden unabhaengig vom Satz berechnet: rekursiv ueber 'naechster Besuch in S'
(Treffverteilungen auf Mengen S), ohne Tuerformel.

Ausgabe: out_s4_abwechselnd.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s4_abwechselnd.txt"))


def next_visit_kernel(K, S):
    """N(x, s) = P_x(erster Besuch in S zu einer Zeit >= 1 ist s), fuer alle x."""
    n = len(K)
    S = list(S)
    Ss = set(S)
    C = [x for x in range(n) if x not in Ss]
    if C:
        G = inv([[(ONE if i == j else ZERO) - K[c][d] for j, d in enumerate(C)] for i, c in enumerate(C)])
        GK = matmul(G, [[K[c][s] for s in S] for c in C])
    N = {}
    for x in range(n):
        row = {}
        for j, s in enumerate(S):
            v = K[x][s]
            if C:
                v += sum((K[x][c] * GK[i][j] for i, c in enumerate(C)), ZERO)
            if v:
                row[s] = v
        N[x] = row
    return N


def prefix_joint(K, windows, lens, start):
    """Gemeinsames Gesetz der ersten lens[i] Besuche in windows[i] (Besuche ab Zeit 0), exakt."""
    win_of = {}
    for i, W in enumerate(windows):
        for x in W:
            win_of[x] = i
    cache = {}

    def nv(key):
        if key not in cache:
            S = [x for i in key for x in windows[i]]
            cache[key] = next_visit_kernel(K, S)
        return cache[key]

    acc = {}

    def rec(x, recs, p):
        i = win_of.get(x)
        if i is not None and len(recs[i]) < lens[i]:
            recs = recs[:i] + (recs[i] + (x,),) + recs[i + 1:]
        open_ = tuple(i for i in range(len(windows)) if len(recs[i]) < lens[i])
        if not open_:
            acc[recs] = acc.get(recs, ZERO) + p
            return
        for s, q in nv(open_)[x].items():
            rec(s, recs, p * q)

    rec(start, tuple(() for _ in windows), ONE)
    return acc


def independent(J, k):
    """Faktorisiert das gemeinsame Gesetz J (Schluessel: Tupel von k Praefixen)?"""
    margs = []
    for i in range(k):
        m = {}
        for key, p in J.items():
            m[key[i]] = m.get(key[i], ZERO) + p
        margs.append(m)
    keys = list(product(*[list(m.keys()) for m in margs]))
    for key in keys:
        prod_ = ONE
        for i in range(k):
            prod_ *= margs[i][key[i]]
        if J.get(key, ZERO) != prod_:
            return False
    return True


def blocks_closed(K, blocks):
    return all(window_closed(K, list(b)) for b in blocks)


def rank_condition(K, blocks):
    """Fuer jedes i: alle Zeilen x ausserhalb A_i mit K(x,A_i)>0 haben dieselbe normierte Einschraenkung auf A_i."""
    n = len(K)
    for b in blocks:
        rows = set()
        for x in range(n):
            if x in b:
                continue
            m = mass(K, x, b)
            if m:
                rows.add(tuple(K[x][a] / m for a in b))
        if len(rows) > 1:
            return False
    return True


def handover_kernel(K, blocks):
    """M(i,j) = rho_i^T (I-K_ii)^{-1} e_ij (nur bei Abschottung aller Fenster definiert)."""
    k = len(blocks)
    M = [[ZERO] * k for _ in range(k)]
    rhos = []
    for i, b in enumerate(blocks):
        dr = doors(K, list(b))
        rho = list(dr.values())[0]
        rhos.append(rho)
        Kii = [[K[x][y] for y in b] for x in b]
        Gi = inv([[(ONE if r == c else ZERO) - Kii[r][c] for c in range(len(b))] for r in range(len(b))])
        for j, c in enumerate(blocks):
            if j == i:
                continue
            e = [mass(K, x, c) for x in b]
            M[i][j] = sum((rho[r] * sum((Gi[r][s] * e[s] for s in range(len(b))), ZERO) for r in range(len(b))), ZERO)
    return M, rhos


def exit_lumpable(K, blocks):
    """P_x(naechstes Fenster = j) konstant auf jedem Block (=> Uebergabekette Markov fuer jeden Start)."""
    for i, b in enumerate(blocks):
        for j in range(len(blocks)):
            if j == i:
                continue
            vals = {handover_prob(K, blocks, x, [j]) for x in b}
            if len(vals) > 1:
                return False
    return True


def check_handover(K, blocks, M):
    k = len(blocks)
    n = len(K)
    for start in range(n):
        p1 = {j: handover_prob(K, blocks, start, [j]) for j in range(k)}
        for seq in product(range(k), repeat=3):
            if seq[0] == seq[1] or seq[1] == seq[2]:
                continue
            p = handover_prob(K, blocks, start, list(seq))
            if p != p1[seq[0]] * M[seq[0]][seq[1]] * M[seq[1]][seq[2]]:
                return False
    return True


def check_trace_formula(K, blocks):
    for b in blocks:
        b = list(b)
        T = trace_kernel(K, b)
        rho = list(doors(K, b).values())[0]
        T2 = [[K[x][y] + (1 - mass(K, x, b)) * rho[j] for j, y in enumerate(b)] for x in b]
        if T != T2:
            return False
    return True


def check_independence(K, wins, lens=None):
    """Unabhaengigkeit der Spur-Praefixe (Laenge 2) fuer alle Starts."""
    if lens is None:
        lens = [2] * len(wins)
    for start in range(len(K)):
        J = prefix_joint(K, wins, lens, start)
        if not independent(J, len(wins)):
            return False
    return True


# ------------------------------------------------------------------ erschoepfend n = 3, 4
out("=== S4: erschoepfend, Kerne mit Eintraegen in {0,1/2,1}, alle Partitionen mit k >= 2 Bloecken ===")
for n in (3, 4):
    t0 = time.time()
    parts = [canon(P) for P in set_partitions(range(n)) if len(P) >= 2]
    st = dict(pairs=0, all_closed=0, viol_rank=0, viol_formula=0, viol_handover=0,
              viol_door_start=0, nontriv_indep_checked=0, viol_indep=0,
              notclosed_nontriv=0, notclosed_dependent=0, notclosed_independent=0,
              exitlump_not_closed=0, exitlump_not_closed_k3=0, closed_not_exitlump=0)
    ex_dep = None
    ex_indep_open = None
    for K in half_kernels(n):
        for P in parts:
            st['pairs'] += 1
            ac = blocks_closed(K, P)
            if ac != rank_condition(K, P):
                st['viol_rank'] += 1
            el = exit_lumpable(K, P)
            if el and not ac:
                st['exitlump_not_closed'] += 1
                if len(P) >= 3:
                    st['exitlump_not_closed_k3'] += 1
            if ac and not el:
                st['closed_not_exitlump'] += 1
            big = [list(b) for b in P if len(b) >= 2]
            if ac:
                st['all_closed'] += 1
                if not check_trace_formula(K, P):
                    st['viol_formula'] += 1
                M, rhos = handover_kernel(K, P)
                if not check_handover(K, P, M):
                    st['viol_handover'] += 1
                # Start in der Tuer: P_rho_i(J_1 = j) = M(i,j)
                for i, b in enumerate(P):
                    for j in range(len(P)):
                        if j != i:
                            p = sum((rhos[i][r] * handover_prob(K, P, x, [j]) for r, x in enumerate(b)), ZERO)
                            if p != M[i][j]:
                                st['viol_door_start'] += 1
                if len(big) >= 2:
                    st['nontriv_indep_checked'] += 1
                    if not check_independence(K, big[:2]):
                        st['viol_indep'] += 1
            elif len(big) >= 2:
                st['notclosed_nontriv'] += 1
                if check_independence(K, big[:2]):
                    st['notclosed_independent'] += 1
                    if ex_indep_open is None:
                        ex_indep_open = (K, P)
                else:
                    st['notclosed_dependent'] += 1
                    if ex_dep is None:
                        ex_dep = (K, P)
    out(f"n={n} ({time.time()-t0:.1f} s): {st}")
    if ex_dep:
        out("  Beispiel offen und abhaengig:", [[str(x) for x in r] for r in ex_dep[0]], ex_dep[1])
    if ex_indep_open:
        out("  Beispiel offen, aber unabhaengig:", [[str(x) for x in r] for r in ex_indep_open[0]], ex_indep_open[1])

# ------------------------------------------------------------------ Gegenbeispiel k=3 zur Umkehrung
out("\n=== Gegenbeispiel zur Umkehrung (k=3): Uebergabekette Markov fuer jeden Start, Fenster 1 nicht abgeschottet ===")
# a=0, a'=1 (Fenster 1), b=2 (Fenster 2), c=3 (Fenster 3)
Kc = [[ZERO] * 4 for _ in range(4)]
Kc[0][2] = HALF; Kc[0][3] = HALF
Kc[1][2] = HALF; Kc[1][3] = HALF
Kc[2][0] = HALF; Kc[2][3] = HALF
Kc[3][1] = HALF; Kc[3][2] = HALF
Pc = canon([[0, 1], [2], [3]])
assert is_stochastic(Kc) and is_irreducible(Kc)
B, G, Hm = hitting(Kc, [0, 1])
out("h_b, h_c (Eintritt in {a,a'}):", [[str(v) for v in r] for r in Hm])
out("Fenster {a,a'} abgeschottet?", window_closed(Kc, [0, 1]), "| exit-lumpbar:", exit_lumpable(Kc, Pc))
ok = True
for start in range(4):
    for seq in product(range(3), repeat=3):
        if seq[0] == seq[1] or seq[1] == seq[2]:
            continue
        p = handover_prob(Kc, Pc, start, list(seq))
        if p != handover_prob(Kc, Pc, start, [seq[0]]) * Fr(1, 4):
            ok = False
out("P_w(J1,J2,J3) = P_w(J1) * 1/2 * 1/2 fuer alle Starts und Folgen:", ok)

# ------------------------------------------------------------------ Zufallskonstruktionen n = 5, 6
out("\n=== Zufallskonstruktionen: vollstaendig abgeschottete Zerlegungen und disjunkte abgeschottete Fenster ===")
rng = random.Random(4)


def rand_weights(m, zero=0.3, maxw=4):
    w = [0 if rng.random() < zero else rng.randint(1, maxw) for _ in range(m)]
    if sum(w) == 0:
        w[rng.randrange(m)] = 1
    return w


def build_closed_partition(blocks):
    """Kern mit K_{A_j A_i} = e_ji rho_i^T fuer alle i != j (gemeinsame Tueren rho_i)."""
    n = sum(len(b) for b in blocks)
    rhos = []
    for b in blocks:
        w = rand_weights(len(b))
        s = sum(w)
        rhos.append([Fr(v, s) for v in w])
    while True:
        K = [[ZERO] * n for _ in range(n)]
        for i, b in enumerate(blocks):
            for x in b:
                wi = rand_weights(len(b), zero=0.4)
                we = rand_weights(len(blocks), zero=0.3)
                we[i] = 0
                if sum(we) == 0:
                    we[(i + 1) % len(blocks)] = 1
                tot = sum(wi) + sum(we)
                for r, y in enumerate(b):
                    K[x][y] = Fr(wi[r], tot)
                for j, c in enumerate(blocks):
                    if j != i:
                        for r, y in enumerate(c):
                            K[x][y] = Fr(we[j], tot) * rhos[j][r]
        if is_stochastic(K) and is_irreducible(K):
            return K


cnt = dict(cases=0, all_closed=0, handover_ok=0, indep_ok=0, formula_ok=0)
t0 = time.time()
for blocks in ([[0, 1], [2, 3], [4]], [[0, 1, 2], [3, 4]], [[0, 1], [2, 3], [4, 5]], [[0, 1, 2], [3, 4, 5]]):
    for _ in range(6):
        K = build_closed_partition(blocks)
        P = canon(blocks)
        cnt['cases'] += 1
        cnt['all_closed'] += blocks_closed(K, P)
        cnt['formula_ok'] += check_trace_formula(K, P)
        M, rhos = handover_kernel(K, P)
        cnt['handover_ok'] += check_handover(K, P, M)
        big = [list(b) for b in P if len(b) >= 2]
        cnt['indep_ok'] += check_independence(K, big[:2])
out(f"vollstaendig abgeschottete Zerlegungen (n=5,6): {cnt}; {time.time()-t0:.1f} s")


def build_two_closed_windows(n, A1, A2):
    """A1, A2 disjunkt und abgeschottet; Rest R beliebig (nicht abgeschottet erzwungen)."""
    R = [x for x in range(n) if x not in A1 and x not in A2]
    r1 = rand_weights(len(A1)); s1 = sum(r1); rho1 = [Fr(v, s1) for v in r1]
    r2 = rand_weights(len(A2)); s2 = sum(r2); rho2 = [Fr(v, s2) for v in r2]
    while True:
        K = [[ZERO] * n for _ in range(n)]
        for x in range(n):
            # Gewichte: auf A1 (als Block), A2 (als Block), einzelne Ziele in R, intern
            w = {}
            if x in A1:
                for y in A1:
                    w[y] = rng.randint(0, 3)
                wA2 = rng.randint(0, 2)
                wR = {y: rng.randint(0, 3) for y in R}
                tot = sum(w.values()) + wA2 + sum(wR.values())
                if tot == 0:
                    continue
                for y in A1:
                    K[x][y] = Fr(w[y], tot)
                for r, y in enumerate(A2):
                    K[x][y] = Fr(wA2, tot) * rho2[r]
                for y in R:
                    K[x][y] = Fr(wR[y], tot)
            elif x in A2:
                for y in A2:
                    w[y] = rng.randint(0, 3)
                wA1 = rng.randint(0, 2)
                wR = {y: rng.randint(0, 3) for y in R}
                tot = sum(w.values()) + wA1 + sum(wR.values())
                if tot == 0:
                    continue
                for y in A2:
                    K[x][y] = Fr(w[y], tot)
                for r, y in enumerate(A1):
                    K[x][y] = Fr(wA1, tot) * rho1[r]
                for y in R:
                    K[x][y] = Fr(wR[y], tot)
            else:
                wA1 = rng.randint(0, 3)
                wA2 = rng.randint(0, 3)
                wR = {y: rng.randint(0, 3) for y in R}
                tot = wA1 + wA2 + sum(wR.values())
                if tot == 0:
                    continue
                for r, y in enumerate(A1):
                    K[x][y] = Fr(wA1, tot) * rho1[r]
                for r, y in enumerate(A2):
                    K[x][y] = Fr(wA2, tot) * rho2[r]
                for y in R:
                    K[x][y] = Fr(wR[y], tot)
        if is_stochastic(K) and is_irreducible(K) and (len(R) < 2 or not window_closed(K, R)):
            return K


cnt = dict(cases=0, A1_closed=0, A2_closed=0, R_open=0, indep_ok=0)
t0 = time.time()
for (n, A1, A2) in ((5, [0, 1], [2, 3]), (6, [0, 1], [2, 3]), (7, [0, 1], [2, 3, 4]), (7, [0, 1, 2], [3, 4])):
    for _ in range(6):
        K = build_two_closed_windows(n, A1, A2)
        R = [x for x in range(n) if x not in A1 and x not in A2]
        cnt['cases'] += 1
        cnt['A1_closed'] += window_closed(K, A1)
        cnt['A2_closed'] += window_closed(K, A2)
        cnt['R_open'] += (not window_closed(K, R))
        cnt['indep_ok'] += check_independence(K, [A1, A2])
out(f"zwei disjunkte abgeschottete Fenster neben einem Rest R (n=5,6,7; R offen erzwungen, wenn |R| >= 2): {cnt}; {time.time()-t0:.1f} s")

# ------------------------------------------------------------------ Beispiel mit Zahlen
out("\n=== Beispiel: vollstaendig abgeschottete Zerlegung in drei Fenster (n=5) ===")
rng = random.Random(11)
K = build_closed_partition([[0, 1], [2, 3], [4]])
P = canon([[0, 1], [2, 3], [4]])
out("K =", [[str(x) for x in r] for r in K])
M, rhos = handover_kernel(K, P)
out("Tueren rho_i:", [[str(v) for v in r] for r in rhos])
out("Uebergabekern M:", [[str(v) for v in r] for r in M])
for b in P:
    out(f"T_{list(b)} =", [[str(v) for v in r] for r in trace_kernel(K, list(b))])
J = prefix_joint(K, [[0, 1], [2, 3]], [2, 2], 4)
out("Start in 4: gemeinsames Gesetz der Spur-Praefixe faktorisiert:", independent(J, 2), "| Eintraege:", len(J))
out.save()
