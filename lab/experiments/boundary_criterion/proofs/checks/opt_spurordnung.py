# -*- coding: utf-8 -*-
"""Optional: Abschottung und Hoffmans trace order (A ⊆ A').

(t1) Turmeigenschaft T_A(T_{A'}(K)) = T_A(K)  (bekannt: Meyer 1989 / induzierte Ketten).
(t2) A abgeschottet in K  =>  A abgeschottet in T_{A'} (gleiche Tuer); Umkehrung?
(t3) A' abgeschottet => A abgeschottet?  A abgeschottet => A' abgeschottet?

Ausgabe: out_opt_spurordnung.txt
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_opt_spurordnung.txt"))

t0 = time.time()
st = dict(pairs=0, viol_tower=0, closed_K=0, viol_inherit=0, viol_same_door=0, closed_in_trace_not_in_K=0,
          Aprime_closed_A_open=0, A_closed_Aprime_open=0)
ex = {}
n = 4
for K in half_kernels(n):
    for rp in (2, 3):
        for Ap in combinations(range(n), rp):
            Ap = list(Ap)
            TAp = trace_kernel(K, Ap)          # Kern auf A' (Indizes 0..|A'|-1)
            closed_Ap = window_closed(K, Ap)
            for r in range(1, rp):
                for A in combinations(Ap, r):
                    A = list(A)
                    st['pairs'] += 1
                    idx = [Ap.index(a) for a in A]
                    T1 = trace_kernel(TAp, idx)
                    T2 = trace_kernel(K, A)
                    if T1 != T2:
                        st['viol_tower'] += 1
                    cK = window_closed(K, A)
                    cT = window_closed(TAp, idx)
                    if cK:
                        st['closed_K'] += 1
                        if not cT:
                            st['viol_inherit'] += 1
                        elif set(doors(K, A).values()) != set(doors(TAp, idx).values()):
                            st['viol_same_door'] += 1
                    if cT and not cK:
                        st['closed_in_trace_not_in_K'] += 1
                        ex.setdefault('cT_not_cK', (K, A, Ap))
                    if closed_Ap and not cK:
                        st['Aprime_closed_A_open'] += 1
                        ex.setdefault('Ap_closed_A_open', (K, A, Ap))
                    if cK and not closed_Ap:
                        st['A_closed_Aprime_open'] += 1
                        ex.setdefault('A_closed_Ap_open', (K, A, Ap))
out(f"n=4, alle Kerne mit Eintraegen in {{0,1/2,1}}, alle A ⊊ A' ⊊ Omega: {st}; {time.time()-t0:.1f} s")
for k, (K, A, Ap) in ex.items():
    out(f"  Beispiel {k}: K={[[str(x) for x in r] for r in K]}, A={A}, A'={Ap}")
out.save()
