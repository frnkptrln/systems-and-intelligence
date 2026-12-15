# -*- coding: utf-8 -*-
"""P7: Abgleich der Saetze mit dem Automaten-Bericht (Pruefauftrag 5), eigene Rechnung des Pruefers.

(1) Stichprobe: elementare Automaten auf dem Ring mit n = 12 Zellen, Rauschen eps = 0.01 je Zelle,
    Block aus m = 4 Zellen: e unter pi, e_u (gleichverteilte Referenz, wie im Bericht) und e_perp
    (Produkt der pi-Raender von Block und Rest, wie Satz 4.4). Regeln 76, 164, 34, 170, 204.
(2) Aus zusammenfassung.csv des Berichts (gelesen, nicht nachgerechnet): Vorzeichen von e - e_u
    ueber alle Klassen bei n = 12, m = 4, eps = 0.01.
"""
import csv, math, os, time
import numpy as np

out_lines = []


def out(*a):
    s = " ".join(str(v) for v in a)
    print(s)
    out_lines.append(s)


n, m, eps = 12, 4, 0.01
N = 2 ** n
idx = np.arange(N)
bits = (idx[:, None] >> np.arange(n)[None, :]) & 1          # bits[x, i] = Zelle i


def F_of(rule):
    l = np.roll(bits, 1, axis=1)     # l[:, i] = x_{i-1}
    r = np.roll(bits, -1, axis=1)    # r[:, i] = x_{i+1}
    nb = 4 * l + 2 * bits + r
    new = (rule >> nb) & 1
    return (new << np.arange(n)[None, :]).sum(axis=1)


def noise(p):
    q = p.reshape((2,) * n)
    for ax in range(n):
        q = (1 - eps) * q + eps * np.flip(q, axis=ax)
    return q.reshape(N)


def stationary(Fx):
    p = np.full(N, 1.0 / N)
    for it in range(200000):
        new = noise(np.bincount(Fx, weights=p, minlength=N))
        if np.abs(new - p).sum() < 1e-14:
            return new, it
        p = new
    return p, it


def Hv(p):
    p = np.asarray(p).ravel()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def e_of(weights, Fx):
    B0 = idx & (2 ** m - 1)                    # Zellen 0..m-1
    f4 = Fx & (2 ** m - 1)
    M = np.zeros((2 ** m, 2 ** m))
    np.add.at(M, (B0, f4), weights)
    # Rauschmatrix fuer m Zellen: N4[f, b] = prod_i P(b_i | f_i)
    bb = (np.arange(2 ** m)[:, None] >> np.arange(m)[None, :]) & 1
    diff = (bb[:, None, :] != bb[None, :, :]).sum(axis=2)
    N4 = (eps ** diff) * ((1 - eps) ** (m - diff))
    J = M @ N4                                  # P(B0 = b0, B1 = b1)
    HB1 = Hv(J.sum(axis=0))
    I_B1X0 = HB1 - m * (-(eps * math.log2(eps) + (1 - eps) * math.log2(1 - eps)))
    I_B1B0 = Hv(J.sum(axis=1)) + HB1 - Hv(J)
    return I_B1B0 / I_B1X0, I_B1X0


out(f"=== P7 (1): ECA, n={n}, m={m}, eps={eps} ===")
for rule in (76, 164, 34, 170, 204):
    t0 = time.time()
    Fx = F_of(rule)
    pi, it = stationary(Fx)
    e_pi, I_pi = e_of(pi, Fx)
    e_u, I_u = e_of(np.full(N, 1.0 / N), Fx)
    B0 = idx & (2 ** m - 1)
    Erest = idx >> m
    pB = np.bincount(B0, weights=pi, minlength=2 ** m)
    pE = np.bincount(Erest, weights=pi, minlength=2 ** (n - m))
    w = pB[B0] * pE[Erest]
    e_p, I_p = e_of(w, Fx)
    res = np.abs(noise(np.bincount(Fx, weights=pi, minlength=N)) - pi).sum()
    out(f"  Regel {rule}: e(pi) = {e_pi:.4f}, e_u = {e_u:.4f}, e_perp = {e_p:.4f}  "
        f"(Iterationen {it}, Residuum {res:.1e}, {time.time()-t0:.1f} s)")

out("\n=== P7 (2): Vorzeichen von e - e_u im Bericht (zusammenfassung.csv, n=12, m=4, eps=0.01) ===")
gt = lt = eq = 0
rows_gt, rows_lt = [], []
with open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "automata", "zusammenfassung.csv")) as fh:
    for row in csv.DictReader(fh):
        if row['n'] == '12' and row['m'] == '4' and abs(float(row['eps']) - 0.01) < 1e-12:
            if row['e'] and row['e_u']:
                e, eu = float(row['e']), float(row['e_u'])
                if e > eu + 1e-6:
                    gt += 1
                    rows_gt.append(row['rule'])
                elif e < eu - 1e-6:
                    lt += 1
                    rows_lt.append(row['rule'])
                else:
                    eq += 1
out(f"  e > e_u: {gt} Klassen; e < e_u: {lt} Klassen ({', '.join(rows_lt)}); gleich: {eq}")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p7_automaten_abgleich.txt"), "w") as fh:
    fh.write("\n".join(out_lines) + "\n")
