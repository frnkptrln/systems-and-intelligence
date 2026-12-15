"""Pruefer, 15.12.2026. Zu saetze.md 7.1(b): C_h ist stetig, aber auf einer Schicht mit festem Nullmuster
nicht notwendig reell-analytisch. Familie K_t (alle t in (0,1) mit demselben Nullmuster):
a1, a2 -> x1, x2, x3 je 1/3; x1 -> (9/10, 1/10), x2 -> (1/10, 9/10), x3 -> (t, 1-t) auf (a1, a2).
Dann h_{x_i} = q_i, und C_h(t) ist auf [1/10, 9/10] konstant, fuer t > 9/10 groesser."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c9_kapazitaet.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

def blahut_arimoto(W, iters=20000):
    W = np.asarray(W, float)
    p = np.ones(W.shape[0]) / W.shape[0]
    for _ in range(iters):
        qy = p @ W
        D = np.array([np.sum(w[w > 0] * np.log2(w[w > 0] / qy[w > 0])) for w in W])
        p = p * np.exp2(D)
        p /= p.sum()
    qy = p @ W
    D = np.array([np.sum(w[w > 0] * np.log2(w[w > 0] / qy[w > 0])) for w in W])
    return float(p @ D), float(D.max())   # untere und obere Schranke

third = Fr(1, 3)
for t in (Fr(1, 2), Fr(4, 5), Fr(9, 10), Fr(23, 25), Fr(19, 20), Fr(99, 100)):
    K = [[0, 0, third, third, third], [0, 0, third, third, third],
         [Fr(9, 10), Fr(1, 10), 0, 0, 0], [Fr(1, 10), Fr(9, 10), 0, 0, 0], [t, 1 - t, 0, 0, 0]]
    K = [[Fr(v) for v in r] for r in K]
    B, G, Hm, T = window(K, [0, 1])
    lo, hi = blahut_arimoto([[float(v) for v in r] for r in Hm])
    out(f"t = {str(t):>6}: irreduzibel={is_irreducible(K)}, Treffzeilen={[[str(v) for v in r] for r in Hm]}, C_h in [{lo:.9f}, {hi:.9f}]")
out("1 - h(1/10) =", mp.nstr(1 - Hmp([Fr(1, 10), Fr(9, 10)]), 10))

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
