# -*- coding: utf-8 -*-
"""P3: Bild unter Eingriff (Saetze 4.1, 4.3, 4.4, 4.5), Literaturbeispiel, eigene Rechnung des Pruefers.

(1) 4.1: abgeschottet <=> Gesetze von (Y1,Y2,Y3) auf jeder Faser gleich <=> Z = 0 (exakt);
    Raster 1/2 (n = 4) und Raster 1/4 (n = 3).
(2) 4.3 und 4.4(d) auf {0,1}^2, beide Rollen, Raster 1/2 und Raster 1/3.
(3) Zwei-Bit-Beispiel der Literaturpruefung (gemeinsamer Zufall).
(4) 4.4: Thermometer unter pi und mit Produktreferenz; Abstand zur Abschottung per linearem Programm.
(5) Notiz Satz 9 (Kopplung c): e unter pi gegen e_perp.
(6) 4.5: verrauschtes Thermometer, Pi_S diskret, H(X_0 | Y_(0:k)).
(7) 4.3, Deutung "im Fall (i) ist die Korrelation ein Bild fuer E": Beispiel mit beiden Mechanismen.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p3_eingriff.txt"))
T0 = time.time()


def future_label_law(K, lab, w, k):
    """P_w(Y_1..Y_k = Wort) exakt."""
    cur = {((), w): ONE}
    for _ in range(k):
        nxt = {}
        for (word, x), p in cur.items():
            for z, q in enumerate(K[x]):
                if q:
                    key = (word + (lab[z],), z)
                    nxt[key] = nxt.get(key, 0) + p * q
        cur = nxt
    law = {}
    for (word, x), p in cur.items():
        law[word] = law.get(word, 0) + p
    return law


out("=== P3 (1): Satz 4.1 ===")
for n, d in ((4, 2), (3, 4)):
    t0 = time.time()
    labs = label_partitions(n, 2, n - 1)
    st = dict(pairs=0, closed=0, viol=0)
    for K in grid_kernels(n, d):
        pi = stationary(K)
        for lab in labs:
            st['pairs'] += 1
            c = closed(K, lab)
            st['closed'] += c
            same = True
            for s in range(nl(lab)):
                fib = [x for x in range(n) if lab[x] == s]
                ref = future_label_law(K, lab, fib[0], 3)
                if any(future_label_law(K, lab, w, 3) != ref for w in fib[1:]):
                    same = False
                    break
            J = joint_step(K, lab, pi)
            z0 = cond_indep(J, (2,), (1,), (0,))
            if not (c == same == z0):
                st['viol'] += 1
    out(f"n={n}, Raster 1/{d}: {st}; {time.time()-t0:.1f} s")

out("\n=== P3 (2): Saetze 4.3 und 4.4(d) auf {0,1}^2, beide Rollen ===")
states = [(y, e) for y in (0, 1) for e in (0, 1)]
lY, lEe = coord_lab(states, (0,)), coord_lab(states, (1,))
roles = (("S=y", lY, lEe), ("S=e", lEe, lY))


def marg_rows(K, lab):
    k = nl(lab)
    R = {}
    for x in range(len(K)):
        R[lab[x]] = tuple(label_mass(K, x, lab, k))
    return R


for d in (2, 3):
    t0 = time.time()
    st = dict(kernels=0, cases=0, S_closed=0, corr=0, corr_E_open=0, corr_E_closed_nonprod=0, corr_E_closed_prod=0,
              both=0, e_def=0, eperp_def=0, viol_e1=0, viol_ep1=0, viol_def=0, ep_gt=0, ep_lt=0, ep_eq=0)
    maxdiff = 0.0
    for K in grid_kernels(4, d):
        st['kernels'] += 1
        pi = stationary(K)
        for name, lS, lE in roles:
            st['cases'] += 1
            cS = closed(K, lS)
            # 4.4(d)
            J = joint_step(K, lS, pi)
            IY1X0 = MI(J, (2,), (1,))
            e = MI(J, (2,), (0,)) / IY1X0 if IY1X0 > TOL else None
            ep = e_perp(K, lS, lE, pi)[0]
            st['e_def'] += e is not None
            st['eperp_def'] += ep is not None
            if (e is None) != (ep is None):
                st['viol_def'] += 1
            if e is not None and (abs(e - 1) < 1e-9) != cS:
                st['viol_e1'] += 1
            if ep is not None and (abs(ep - 1) < 1e-9) != cS:
                st['viol_ep1'] += 1
            if e is not None and ep is not None:
                dd = e - ep
                maxdiff = max(maxdiff, abs(dd))
                if dd > 1e-9:
                    st['ep_lt'] += 1
                elif dd < -1e-9:
                    st['ep_gt'] += 1
                else:
                    st['ep_eq'] += 1
            # 4.3
            if not cS:
                continue
            st['S_closed'] += 1
            JYE = {}
            for x in range(4):
                JYE[(lS[x], lE[x])] = JYE.get((lS[x], lE[x]), 0) + pi[x]
            corr = not cond_indep(JYE, (0,), (1,))
            cE = closed(K, lE)
            prod = False
            if cE:
                RS, RE = marg_rows(K, lS), marg_rows(K, lE)
                prod = all(K[i][j] == RS[lS[i]][lS[j]] * RE[lE[i]][lE[j]] for i in range(4) for j in range(4))
            if corr:
                st['corr'] += 1
                if not cE:
                    st['corr_E_open'] += 1
                    # auch nicht-Produkt im Sinne "gemeinsamer Zufall"? E offen: Randkern von E nicht definiert
                elif not prod:
                    st['corr_E_closed_nonprod'] += 1
                else:
                    st['corr_E_closed_prod'] += 1
    out(f"Raster 1/{d}: {st}; groesste |e - e_perp| = {f(maxdiff, 6)}; {time.time()-t0:.1f} s")

out("\n=== P3 (3): Zwei-Bit-Beispiel der Literaturpruefung ===")
out("  mit W. a: beide Bits = dieselbe frische Muenze; mit W. b: zwei unabhaengige Muenzen; sonst bleiben beide")
for a, b in ((Fr(1, 4), Fr(1, 4)), (Fr(1, 3), Fr(1, 6)), (Fr(1, 10), Fr(1, 100))):
    def step(s, a=a, b=b):
        d = {}
        for c in (0, 1):
            d[(c, c)] = d.get((c, c), 0) + a / 2
        for c1 in (0, 1):
            for c2 in (0, 1):
                d[(c1, c2)] = d.get((c1, c2), 0) + b / 4
        d[s] = d.get(s, 0) + (1 - a - b)
        return d
    K = kernel_from_step(states, step)
    pi = stationary(K)
    JYE = {(states[x][0], states[x][1]): pi[x] for x in range(4)}
    PYeqE = pi[0] + pi[3]
    J = joint_step(K, lY, pi)
    # I(Y';E) unter pi
    JYpE = {}
    for x in range(4):
        for z in range(4):
            p = pi[x] * K[x][z]
            if p:
                JYpE[(states[z][0], states[x][1])] = JYpE.get((states[z][0], states[x][1]), 0) + p
    RS, RE = marg_rows(K, lY), marg_rows(K, lEe)
    prod = all(K[i][j] == RS[lY[i]][lY[j]] * RE[lEe[i]][lEe[j]] for i in range(4) for j in range(4))
    IY1X0 = MI(J, (2,), (1,))
    out(f"  a={a}, b={b}: irreduzibel={irreducible(K)}, S abgeschottet={closed(K, lY)}, E abgeschottet={closed(K, lEe)}, "
        f"Produkt der Randkerne={prod}; P(Y=E)={PYeqE} (Formel {(a + b/2)/(a + b)}); I(Y;E)={f(MI(JYE,(0,),(1,)))}; "
        f"I(Y';E)={f(MI(JYpE,(0,),(1,)))}; nC=I(Y';E|Y)={f(CMI(J,(2,),(1,),(0,)))}; e={f(MI(J,(2,),(0,))/IY1X0)}")

out("\n=== P3 (4): Satz 4.4, Thermometer ===")
for eps in (Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    K = kernel_from_step(states, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
    pi = stationary(K)
    m = step_measures(K, lY, pi)
    ep, Is, Ia, Zp, _ = e_perp(K, lY, lEe, pi)
    out(f"  eps={eps}: e={f(m['e'])}, e_perp={f(ep)}, Z unter pi={f(m['Z'])}, Z mit Produktreferenz={f(Zp)}, "
        f"H(X|Y)={f(m['HXgY'])}, L={f(m['L'])}, q={f(m['q'])}")

# Abstand zur Abschottung: min ueber abgeschottete K' von max_Zeile TV(K'(w,.), K_eps(w,.)), lineares Programm
try:
    from scipy.optimize import linprog
    import numpy as np
    for eps in (Fr(1, 10), Fr(1, 1000)):
        K = kernel_from_step(states, lambda s, eps=eps: {(s[1], s[1]): 1 - eps, (s[1], 1 - s[1]): eps})
        Kf = np.array([[float(v) for v in r] for r in K])
        # Variablen: K' (16), u (16) mit u >= |K' - K|, t
        nv = 16 + 16 + 1
        c = np.zeros(nv); c[-1] = 1
        A_ub, b_ub, A_eq, b_eq = [], [], [], []
        for i in range(4):
            for j in range(4):
                k = 4 * i + j
                r1 = np.zeros(nv); r1[k] = 1; r1[16 + k] = -1; A_ub.append(r1); b_ub.append(Kf[i, j])
                r2 = np.zeros(nv); r2[k] = -1; r2[16 + k] = -1; A_ub.append(r2); b_ub.append(-Kf[i, j])
            r3 = np.zeros(nv); r3[16 + 4 * i:16 + 4 * i + 4] = 0.5; r3[-1] = -1; A_ub.append(r3); b_ub.append(0)
            r4 = np.zeros(nv); r4[4 * i:4 * i + 4] = 1; A_eq.append(r4); b_eq.append(1)
        # Abschottung von S = y: K'((y,0), F_1) = K'((y,1), F_1), F_1 = {(1,0),(1,1)} = Indizes 2,3
        for y in (0, 1):
            i0, i1 = states.index((y, 0)), states.index((y, 1))
            r = np.zeros(nv); r[4 * i0 + 2] = 1; r[4 * i0 + 3] = 1; r[4 * i1 + 2] = -1; r[4 * i1 + 3] = -1
            A_eq.append(r); b_eq.append(0)
        res = linprog(c, A_ub=np.array(A_ub), b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq,
                      bounds=[(0, 1)] * 16 + [(0, None)] * 17, method="highs")
        out(f"  LP eps={eps}: kleinster maximaler Zeilen-Variationsabstand zu einem abgeschotteten Kern = {res.fun:.6f}")
except Exception as ex:
    out("  LP nicht gerechnet:", ex)

out("\n=== P3 (5): Beispiel aus Notiz Satz 9: P(s'=1|s,e) = 1/4 + s/2 + c(2e-1)/8; e behaelt seinen Wert mit 3/4 ===")
for c in (Fr(0), Fr(1, 1000), Fr(1, 100), Fr(1, 10), Fr(1, 4), Fr(1, 2), Fr(1)):
    def step(s, c=c):
        p1 = Fr(1, 4) + Fr(s[0], 2) + c * (2 * s[1] - 1) / 8
        d = {}
        for y2 in (0, 1):
            py = p1 if y2 == 1 else 1 - p1
            for e2 in (0, 1):
                pe = Fr(3, 4) if e2 == s[1] else Fr(1, 4)
                d[(y2, e2)] = d.get((y2, e2), 0) + py * pe
        return d
    K = kernel_from_step(states, step)
    pi = stationary(K)
    m = step_measures(K, lY, pi)
    ep = e_perp(K, lY, lEe, pi)[0]
    out(f"  c={c}: e unter pi = {f(m['e'], 8)}, e_perp = {f(ep, 8)}")

out("\n=== P3 (6): Satz 4.5, verrauschtes Thermometer y' = e + Bern(eta), e' = e + Bern(eps) ===")


def perspective_singletons(K, lab, L=3):
    laws = []
    for w in range(len(K)):
        law = future_label_law(K, lab, w, L)
        laws.append((lab[w], tuple(sorted(law.items()))))
    return len(set(laws)) == len(K)


for eta, eps in ((Fr(0), Fr(1, 10)), (Fr(1, 10), Fr(1, 10)), (Fr(1, 4), Fr(1, 100))):
    def step(s, eta=eta, eps=eps):
        d = {}
        for a_ in (0, 1):
            for b_ in (0, 1):
                p = (eta if a_ != s[1] else 1 - eta) * (eps if b_ != s[1] else 1 - eps)
                if p:
                    d[(a_, b_)] = d.get((a_, b_), 0) + p
        return d
    K = kernel_from_step(states, step)
    pi = stationary(K)
    vals = []
    for k in (0, 1, 2, 4, 10):
        J = {}
        for x0 in range(4):
            for word, p in future_label_law(K, lY, x0, k).items():
                J[(x0, (lY[x0],) + word)] = pi[x0] * p
        vals.append(f"k={k}: {f(Hm(J, (0, 1)) - Hm(J, (1,)), 8)}")
    Jb = {}
    for x0 in range(4):
        for x1 in range(4):
            if pi[x0] * K[x0][x1]:
                Jb[(x0, lY[x0], x1)] = pi[x0] * K[x0][x1]
    lb = Hm(Jb, (0, 1, 2)) - Hm(Jb, (1, 2))
    out(f"  eta={eta}, eps={eps}: Pi_S diskret={perspective_singletons(K, lY)}; H(X_0|Y_(0:k)): " + "; ".join(vals)
        + f"; H(X_0|Y_0,X_1) = {f(lb, 8)}")

out("\n=== P3 (7): 4.3, Fall (i) und (ii) zugleich: E hoert S gegenlaeufig, gemeinsamer Zufall gleichlaeufig ===")
out("  mit W. a: (Y',E') = (c,c); mit W. b: unabhaengige Muenzen; mit W. r: Y' = Y, E' = 1-Y (E hoert S, gegenlaeufig);"
    " sonst bleibt alles")
for a, b, r in ((Fr(1, 4), Fr(1, 4), Fr(0)), (Fr(1, 4), Fr(1, 4), Fr(1, 20)), (Fr(1, 4), Fr(1, 4), Fr(1, 10))):
    def step(s, a=a, b=b, r=r):
        d = {}
        for c in (0, 1):
            d[(c, c)] = d.get((c, c), 0) + a / 2
            for c2 in (0, 1):
                d[(c, c2)] = d.get((c, c2), 0) + b / 4
        t = (s[0], 1 - s[0])
        d[t] = d.get(t, 0) + r
        d[s] = d.get(s, 0) + (1 - a - b - r)
        return d
    K = kernel_from_step(states, step)
    pi = stationary(K)
    JYE = {(states[x][0], states[x][1]): pi[x] for x in range(4)}
    JE = joint_step(K, lEe, pi)
    out(f"  r={r}: S abgeschottet={closed(K, lY)}, E abgeschottet={closed(K, lEe)}, P(Y=E)={pi[0]+pi[3]}, "
        f"I(Y;E)={f(MI(JYE,(0,),(1,)))}, Zufluss zu E={f(CMI(JE,(2,),(1,),(0,)))}")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
