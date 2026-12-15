"""Pruefer, 15.12.2026. Fenster-Gradmasse nach den Definitionen in saetze.md 1.4, eigene Umsetzung:
beobachteter Eigenanteil e^(A), Eigenanteil unter Eingriff e(A) fuer den 4-Zyklus und das stochastische Beispiel;
Transferentropie in eigener Zeit ohne Bedingen auf N_0 bei einem abgeschotteten Fenster."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c7_fenstermasse.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

def measures(K, A):
    n = len(K)
    pi = stationary(K)
    B, G, Hm, T = window(K, A)
    piA = sum(pi[a] for a in A)
    piB = sum(pi[x] for x in B)
    nb = len(B)
    obs = {}   # (Z0, N0, L0, Z1) -> p   (stationaeres Spurmass)
    do = {}    # (Z0, N0, X, Z1) -> p    (Eingriffsmass P^do)
    for a in A:
        wa = pi[a] / piA
        for a2 in A:
            if K[a][a2]:
                obs[(a, 0, None, a2)] = obs.get((a, 0, None, a2), 0) + wa * K[a][a2]
                do[(a, 0, None, a2)] = do.get((a, 0, None, a2), 0) + wa * K[a][a2]
        for ix, x in enumerate(B):
            w = sum(K[a][B[iy]] * G[iy][ix] for iy in range(nb))
            for a2 in A:
                if w * K[x][a2]:
                    obs[(a, 1, x, a2)] = obs.get((a, 1, x, a2), 0) + wa * w * K[x][a2]
        KaB = sum(K[a][x] for x in B)
        for ix, x in enumerate(B):
            for j, a2 in enumerate(A):
                p = wa * KaB * (pi[x] / piB) * Hm[ix][j]
                if p:
                    do[(a, 1, x, a2)] = do.get((a, 1, x, a2), 0) + p
    def I(joint, left):
        j = {}
        for k, p in joint.items():
            key = (tuple(k[i] for i in left), k[3])
            j[key] = j.get(key, 0) + p
        return mi_from_joint(j)
    ob_num, ob_den = I(obs, (0, 1)), I(obs, (0, 1, 2))
    do_num, do_den = I(do, (0, 1)), I(do, (0, 1, 2))
    I_Z1_Z0 = I(obs, (0,))
    return dict(closed=window_closed(Hm),
                e_hat=mp.nstr(ob_num / ob_den, 8) if ob_den > 1e-40 else None,
                e_do=mp.nstr(do_num / do_den, 8) if do_den > 1e-40 else None,
                ob=mp.nstr(ob_num - I_Z1_Z0, 8),
                TE_ohne_N=mp.nstr(ob_den - I_Z1_Z0, 8),
                was=mp.nstr(ob_den - ob_num, 8))

h, q = Fr(1, 2), Fr(1, 4)
F = lambda M: [[Fr(v) for v in r] for r in M]
cases = {
    "deterministischer 4-Zyklus a1->b1->a2->b2->a1, A={a1,a2}": (F([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]), [0, 2]),
    "stochastisch (alle 1/2): a1->{a1,b1}, b1->{b1,a2}, a2->{a2,b2}, b2->{b2,a1}": (F([[h, h, 0, 0], [0, h, h, 0], [0, 0, h, h], [h, 0, 0, h]]), [0, 2]),
    "gemeinsame Tuer (abgeschottet)": (F([[h, 0, h, 0], [0, h, 0, h], [q, q, h, 0], [q, q, 0, h]]), [0, 1]),
}
for name, (K, A) in cases.items():
    out(name, measures(K, A))
out("Spalten: e_hat = I(Z1;Z0,N0)/I(Z1;Z0,E0); e_do = Eigenanteil unter Eingriff; ob = I(Z1;N0|Z0);"
    " TE_ohne_N = I(Z1;E0|Z0) (Transferentropie in eigener Zeit, nur auf die eigene Spur bedingt); was = I(Z1;E0|Z0,N0)")

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
