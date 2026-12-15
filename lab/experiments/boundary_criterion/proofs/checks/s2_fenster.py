# -*- coding: utf-8 -*-
"""S2 Fenster: Lemma (Pi_A ueber h_x), Satz 'eine Tuer', Beobachtung != Eingriff, graduelle Masse.

Ausgabe: out_s2_fenster.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s2_fenster.txt"))


def windows_of(n):
    return [list(A) for r in range(1, n) for A in combinations(range(n), r)]


def redirect_invariant(K, A):
    """Ist T_A invariant, wenn eine Zeile a die gesamte Austrittsmasse K(a,B) auf einen einzigen x in B lenkt?"""
    n = len(K)
    B = complement(n, A)
    a = next(a for a in A if mass(K, a, B) > 0)
    rows = set()
    for x in B:
        K2 = [list(r) for r in K]
        m = mass(K, a, B)
        for y in B:
            K2[a][y] = ZERO
        K2[a][x] = m
        T2 = trace_kernel(K2, A)
        rows.add(tuple(T2[A.index(a)]))
    return len(rows) == 1


def run(n, lemma_every):
    t0 = time.time()
    st = dict(pairs=0, closed=0, viol_rank=0, viol_door=0, viol_redirect=0, viol_formula=0,
              viol_lemma=0, lemma_checked=0, obs=0, obs_not_closed=0, viol_obs_char=0,
              viol_Delta=0, viol_D=0, viol_edo=0, viol_ehat=0, ehat_one_not_closed=0,
              viol_decomp=0, viol_numeric=0, ehat_none=0, edo_none=0)
    ex_obs = []
    by_size = {}
    for kidx, K in enumerate(half_kernels(n)):
        pi = stationary(K)
        for A in windows_of(n):
            st['pairs'] += 1
            B, G, Hm = hitting(K, A)
            closed = len({tuple(r) for r in Hm}) == 1
            st['closed'] += closed
            by_size.setdefault(len(A), [0, 0])
            by_size[len(A)][0] += 1
            by_size[len(A)][1] += closed
            # (b) Rang
            KBA = [[K[x][a] for a in A] for x in B]
            if (rank(KBA) == 1) != closed:
                st['viol_rank'] += 1
            # (c) gemeinsame Tuer
            dr = doors(K, A)
            if (len(set(dr.values())) == 1) != closed:
                st['viol_door'] += 1
            # (d) Umlenkungs-Invarianz
            if redirect_invariant(K, A) != closed:
                st['viol_redirect'] += 1
            # Formel T_A = K_AA + (K_AB 1) rho^T
            T = trace_kernel(K, A)
            if closed:
                rho = list(dr.values())[0]
                T2 = [[K[a][a2] + mass(K, a, B) * rho[j] for j, a2 in enumerate(A)] for a in A]
                if T2 != T:
                    st['viol_formula'] += 1
            # Lemma: h_x = h_y <=> gleiche Spurgesetze (Praefix Laenge 2, unabhaengige Rechnung)
            if kidx % lemma_every == 0 and len(B) >= 2:
                st['lemma_checked'] += 1
                words = list(product(A, repeat=2))
                laws = {x: tuple(joint_trace_prob(K, [A], [w], x) for w in words) for x in B}
                for i, x in enumerate(B):
                    for j, y in enumerate(B):
                        if j <= i:
                            continue
                        if (Hm[i] == Hm[j]) != (laws[x] == laws[y]):
                            st['viol_lemma'] += 1
            # Masse
            M = window_measures(K, A, pi)
            obs = M['obs_exact']
            st['obs'] += obs
            if obs and not closed:
                st['obs_not_closed'] += 1
                if len(ex_obs) < 4:
                    ex_obs.append((K, A))
            # Charakterisierung von (O): auf jedem L(a) eine einzige Tuer
            Ls = last_state_sets(K, A)
            char = all(len({dr[x] for x in Ls[a]}) <= 1 for a in A)
            if char != obs:
                st['viol_obs_char'] += 1
            # Delta, D: = 0 <=> abgeschottet (exakt ueber Unabhaengigkeit, numerisch kontrolliert)
            dz = cond_indep(hit_joint(K, A, pi), (0,), (1,))
            Dz = cond_indep(door_joint(K, A, pi), (0,), (1,))
            if dz != closed:
                st['viol_Delta'] += 1
            if Dz != closed:
                st['viol_D'] += 1
            if (abs(M['Delta']) < EPS) != dz or (abs(M['D']) < EPS) != Dz:
                st['viol_numeric'] += 1
            # e_do = 1 <=> abgeschottet; e_hat = 1 <= abgeschottet
            if M['e_do'] is None:
                st['edo_none'] += 1
            elif (abs(M['e_do'] - 1) < EPS) != closed or M['do_exact'] != closed:
                st['viol_edo'] += 1
            if M['e_hat'] is None:
                st['ehat_none'] += 1
            else:
                one = abs(M['e_hat'] - 1) < EPS
                if closed and not one:
                    st['viol_ehat'] += 1
                if one and not closed:
                    st['ehat_one_not_closed'] += 1
            # Zerlegung h(T_A) = I(ob) + I(was) + H(Tuerrauschen)
            if abs(M['h_T'] - (M['I_ob'] + M['I_was'] + M['H_tuer'])) > EPS:
                st['viol_decomp'] += 1
    out(f"n={n}: {time.time()-t0:.1f} s")
    for k, v in st.items():
        out(f"  {k}: {v}")
    out("  abgeschottete Fenster nach |A|:", {k: f"{v[1]}/{v[0]}" for k, v in sorted(by_size.items())})
    for K, A in ex_obs:
        out("  Beispiel (O) ohne Abschottung:", [[str(x) for x in r] for r in K], "A=", A)
    return st


out("=== S2 Fenster: erschoepfende Pruefung, Eintraege in {0,1/2,1} ===")
out("Je (Kern, Fenster A): abgeschottet (alle h_x gleich) <=> Rang K_BA = 1 <=> gemeinsame Tuer <=> Umlenkungs-Invarianz;")
out("T_A = K_AA + (K_AB 1) rho^T; Lemma ueber unabhaengig berechnete Spurgesetze; (O) = I(Z1;E|Z0,N)=0 und seine Charakterisierung;")
out("Delta=0, D=0, e_do=1 jeweils <=> abgeschottet; e_hat=1 <= abgeschottet; Zerlegung h(T_A) = ob + was + Tuerrauschen.")
run(3, 1)
run(4, 7)

# ------------------------------------------------------------------ Beispiele: Beobachtung != Eingriff
def report(name, K, A):
    out(f"\n--- {name}: A = {A}")
    out("K =", [[str(x) for x in r] for r in K])
    assert is_stochastic(K) and is_irreducible(K)
    pi = stationary(K)
    B, G, Hm = hitting(K, A)
    out("pi =", [str(x) for x in pi])
    out("h_x (x in B):", {x: [str(v) for v in Hm[i]] for i, x in enumerate(B)})
    out("Tuer-Zeilen q_x:", {x: [str(v) for v in q] for x, q in doors(K, A).items()})
    out("abgeschottet?", window_closed(K, A), "| Pi_A =", perspective_window(K, A))
    out("T_A =", [[str(x) for x in r] for r in trace_kernel(K, A)])
    M = window_measures(K, A, pi)
    for k in ('h_T', 'I_ob', 'I_was', 'H_tuer', 'e_hat', 'e_do', 'Delta', 'D'):
        out(f"  {k} = {fstr(M[k])}")
    out("  (O) exakt: I(Z1;E|Z0,N) = 0 ?", M['obs_exact'])
    Wd = list(doors(K, A).values())
    out("  C_door (Blahut-Arimoto, Schranken):", [fstr(x) for x in capacity(Wd)])
    out("  C_h    (Blahut-Arimoto, Schranken):", [fstr(x) for x in capacity(Hm)])


out("\n=== Gegenbeispiele zur beobachtenden Fassung ===")
# deterministischer 4-Zyklus a1 -> b1 -> a2 -> b2 -> a1; Indizes a1=0, a2=1, b1=2, b2=3
C4 = [[ZERO] * 4 for _ in range(4)]
C4[0][2] = ONE; C4[2][1] = ONE; C4[1][3] = ONE; C4[3][0] = ONE
report("deterministischer 4-Zyklus", C4, [0, 1])
# stochastisch, aperiodisch: a1 -> {a1, b1}, b1 -> {b1, a2}, a2 -> {a2, b2}, b2 -> {b2, a1}, je 1/2
S4 = [[ZERO] * 4 for _ in range(4)]
S4[0][0] = HALF; S4[0][2] = HALF
S4[2][2] = HALF; S4[2][1] = HALF
S4[1][1] = HALF; S4[1][3] = HALF
S4[3][3] = HALF; S4[3][0] = HALF
report("stochastisch, aperiodisch (geometrische Exkursionen)", S4, [0, 1])
# Vergleich: gleiche Struktur, aber gemeinsame Tuer (abgeschottet): b1, b2 treten je zur Haelfte in a1, a2 ein
S4c = [[ZERO] * 4 for _ in range(4)]
S4c[0][0] = HALF; S4c[0][2] = HALF
S4c[2][2] = HALF; S4c[2][0] = Fr(1, 4); S4c[2][1] = Fr(1, 4)
S4c[1][1] = HALF; S4c[1][3] = HALF
S4c[3][3] = HALF; S4c[3][0] = Fr(1, 4); S4c[3][1] = Fr(1, 4)
report("Vergleich mit gemeinsamer Tuer (abgeschottet)", S4c, [0, 1])
out.save()
