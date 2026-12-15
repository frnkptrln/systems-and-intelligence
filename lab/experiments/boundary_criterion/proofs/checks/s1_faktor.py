# -*- coding: utf-8 -*-
"""S1 Faktor: Abschottung = starke Lumpbarkeit = I(Y1;X0|Y0)=0 = e(S)=1; Pi_S vs. Bisimulation;
Beobachtung (eigene Vergangenheit) vs. Eingriff beim Faktor.

Ausgabe: out_s1_faktor.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s1_faktor.txt"))


def markov_under(K, labels, mu):
    """Ist Y = sigma(X) unter Startverteilung mu eine homogene Markov-Kette (alle Ordnungen)?"""
    n = len(K)
    nl = max(labels) + 1
    spans = [Span(n) for _ in range(nl)]
    queue = [(s, [mu[w] if labels[w] == s else ZERO for w in range(n)]) for s in range(nl)]
    while queue:
        s, v = queue.pop()
        if spans[s].add(v):
            vK = vecmat(v, K)
            for s2 in range(nl):
                queue.append((s2, [vK[w] if labels[w] == s2 else ZERO for w in range(n)]))
    # Uebergangswahrscheinlichkeiten aus den Einwort-Vektoren mu D_s
    Pbar = {}
    for s in range(nl):
        v = [mu[w] if labels[w] == s else ZERO for w in range(n)]
        z = sum(v, ZERO)
        if z == 0:
            continue
        vK = vecmat(v, K)
        for s2 in range(nl):
            Pbar[(s, s2)] = sum((vK[w] for w in range(n) if labels[w] == s2), ZERO) / z
    for s in range(nl):
        for v in spans[s].basis():
            z = sum(v, ZERO)
            vK = vecmat(v, K)
            for s2 in range(nl):
                lhs = sum((vK[w] for w in range(n) if labels[w] == s2), ZERO)
                if lhs != z * Pbar.get((s, s2), ZERO):
                    return False
    return True


def run_exhaustive(n):
    t0 = time.time()
    parts = [P for P in set_partitions(range(n)) if 2 <= len(P) <= n - 1]
    stats = dict(pairs=0, closed=0, viol_equiv=0, viol_e=0, den_zero=0, viol_order=0,
                 viol_lumpPi=0, Pi_ne_bis=0, Pi_lumpable_cases=0, viol_prefix=0,
                 weak_not_strong=0, viol_e2=0)
    examples_Pi_ne_bis = []
    examples_weak = []
    nk = 0
    for K in half_kernels(n):
        nk += 1
        pi = stationary(K)
        for P in parts:
            P = canon(P)
            lab = labels_of(P, n)
            stats['pairs'] += 1
            PiS = perspective_factor(K, lab)
            closed = (PiS == P)
            lump = is_lumpable(K, P)
            J = factor_joint(K, lab, pi)
            ci = cond_indep(J, (2,), (1,), (0,))
            num, den, cmi = eigenanteil_factor(K, lab, pi)
            den_zero = cond_indep(J, (2,), (1,), ())  # Y1 unabhaengig von X0 (exakt)
            if den_zero:
                stats['den_zero'] += 1
                e_one = None
            else:
                e_one = abs(num / den - 1) < EPS
            if closed:
                stats['closed'] += 1
            if not (closed == lump == ci):
                stats['viol_equiv'] += 1
            if (den_zero and not lump) or (e_one is not None and e_one != lump) or (abs(cmi) < EPS) != ci:
                stats['viol_e'] += 1
            bis = bisimulation(K, P)
            if not (finer_eq(bis, PiS) and finer_eq(PiS, P)):
                stats['viol_order'] += 1
            lumpPi = is_lumpable(K, PiS)
            if lumpPi:
                stats['Pi_lumpable_cases'] += 1
            if lumpPi != (PiS == bis):
                stats['viol_lumpPi'] += 1
            if PiS != bis:
                stats['Pi_ne_bis'] += 1
                if len(examples_Pi_ne_bis) < 3:
                    examples_Pi_ne_bis.append((K, P, PiS, bis))
            # unabhaengige Kontrolle von Pi_S: Gesetze von (Y_1..Y_{n-1}) direkt
            laws = {w: factor_law(K, lab, w, n - 1) for w in range(n)}
            cls = {}
            for w in range(n):
                cls.setdefault((lab[w], tuple(sorted(laws[w].items()))), []).append(w)
            if canon(cls.values()) != PiS:
                stats['viol_prefix'] += 1
            # Fassung mit zwei Schritten: e_2 = 1 <=> abgeschottet
            J2 = factor_joint_n(K, lab, 2, pi)
            ci2 = cond_indep(J2, (2, 3), (1,), (0,))
            if ci2 != lump:
                stats['viol_e2'] += 1
            # schwache Lumpbarkeit (Y Markov unter pi) ohne starke
            if not lump and markov_under(K, lab, pi):
                stats['weak_not_strong'] += 1
                if len(examples_weak) < 2:
                    examples_weak.append((K, P))
    out(f"n={n}: {nk} irreduzible Kerne, {len(parts)} nichttriviale Faktoren je Kern, {time.time()-t0:.1f} s")
    for k, v in stats.items():
        out(f"  {k}: {v}")
    for K, P, PiS, bis in examples_Pi_ne_bis:
        out("  Beispiel Pi_S != Bisim:", "K=", [[str(x) for x in r] for r in K], "sigma=", P, "Pi_S=", PiS, "Bisim=", bis)
    for K, P in examples_weak:
        out("  Beispiel schwach, nicht stark lumpbar:", [[str(x) for x in r] for r in K], "sigma=", P)
    return stats


out("=== S1 Faktor: erschoepfende Pruefung auf Kernen mit Eintraegen in {0,1/2,1} ===")
out("Pruefungen je (Kern, Faktor sigma mit 2..n-1 Bloecken):")
out("  closed (Pi_S = sigma, ueber Zukunftsgesetze) == stark lumpbar == I(Y1;X0|Y0)=0 exakt;")
out("  e(S)=1 (hochgenau) <=> lumpbar bei Nenner>0; Nenner=0 => lumpbar;")
out("  Bisim feiner/gleich Pi_S feiner/gleich sigma; Pi_S lumpbar <=> Pi_S = Bisim;")
out("  Pi_S unabhaengig nachgerechnet ueber direkte Gesetze von (Y_1..Y_{n-1});")
out("  zwei-Schritt-Fassung: I(Y1,Y2;X0|Y0)=0 <=> lumpbar; Zaehlung 'schwach (Y Markov unter pi), nicht stark'.")
s3 = run_exhaustive(3)
s4 = run_exhaustive(4)

# ------------------------------------------------------------------ Beispiel Pi_S nicht lumpbar
out("\n=== Beispiel: Pi_S ist nicht lumpbar (6 Zustaende) ===")
# 0=u, 1=v (Etikett a), 2=x1, 3=x2, 4=y (Etikett b), 5=c (Etikett c)
K6 = [[ZERO] * 6 for _ in range(6)]
K6[0][2] = HALF; K6[0][3] = HALF      # u -> x1, x2
K6[1][4] = ONE                        # v -> y
K6[2][5] = ONE                        # x1 -> c
K6[3][0] = ONE                        # x2 -> u
K6[4][5] = HALF; K6[4][0] = HALF      # y -> c, u
K6[5][1] = ONE                        # c -> v
lab6 = [0, 0, 1, 1, 1, 2]
assert is_stochastic(K6) and is_irreducible(K6)
P6 = blocks_of(lab6)
Pi6 = perspective_factor(K6, lab6)
bis6 = bisimulation(K6, P6)
out("sigma-Bloecke:", P6)
out("Pi_S      :", Pi6)
out("Bisim     :", bis6)
out("Pi_S lumpbar?", is_lumpable(K6, Pi6), "| K(u,{y}) =", K6[0][4], " K(v,{y}) =", K6[1][4])
lu = factor_law(K6, lab6, 0, 5)
lv = factor_law(K6, lab6, 1, 5)
out("Gesetz von (Y_1..Y_5) aus u und aus v gleich:", lu == lv, "| Woerter mit P>0:", len(lu))
out("abgeschottet (Pi_S = sigma)?", Pi6 == P6)

# ------------------------------------------------------------------ Beobachtung vs. Eingriff beim Faktor
out("\n=== Zusatz: externes Gedaechtnis beim Faktor (Beobachtung ueber eigene Vergangenheit != Eingriff) ===")
# Zustand (s, e), Index 2s+e. s' ~ Bern(1/8 + s/4 + e/2), e' = s  (die Umgebung kopiert S).
Km = [[ZERO] * 4 for _ in range(4)]
for s in (0, 1):
    for e in (0, 1):
        p1 = Fr(1, 8) + Fr(s, 4) + Fr(e, 2)
        for s2 in (0, 1):
            Km[2 * s + e][2 * s2 + s] += p1 if s2 == 1 else 1 - p1
assert is_stochastic(Km) and is_irreducible(Km)
labm = [0, 0, 1, 1]
pim = stationary(Km)
out("pi =", [str(x) for x in pim])
out("abgeschottet (lumpbar)?", is_lumpable(Km, blocks_of(labm)), "| Pi_S =", perspective_factor(Km, labm))
num, den, cmi = eigenanteil_factor(Km, labm, pim)
out("e(S) = I(Y1;Y0)/I(Y1;X0) =", fstr(num / den), "  I(Y1;X0|Y0) =", fstr(cmi), "bit")
# gemeinsame Verteilung (X_{t-1}, X_t, X_{t+1}) unter pi
J3 = {}
for x0 in range(4):
    for x1 in range(4):
        for x2 in range(4):
            p = pim[x0] * Km[x0][x1] * Km[x1][x2]
            if p:
                J3[(labm[x0], labm[x1], x1, labm[x2])] = J3.get((labm[x0], labm[x1], x1, labm[x2]), ZERO) + p
out("I(Y_{t+1}; X_t | Y_t)          =", fstr(CMI(J3, (3,), (2,), (1,))), "bit; exakt 0?", cond_indep(J3, (3,), (2,), (1,)))
out("I(Y_{t+1}; X_t | Y_{t-1}, Y_t) =", fstr(CMI(J3, (3,), (2,), (0, 1))), "bit; exakt 0?", cond_indep(J3, (3,), (2,), (0, 1)))
out("Y Markov (Ordnung 1) unter pi?", markov_under(Km, labm, pim))
out.save()
