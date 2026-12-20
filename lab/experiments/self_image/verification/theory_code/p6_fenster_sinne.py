# -*- coding: utf-8 -*-
"""P6: Zu Pruefauftrag 4(a): Was ein Fenster verlustfrei abbildet, je nach Sinn von "Bild".

Fuer Beispielfenster werden die Verluste verschiedener Bilder berechnet (exakte Verteilungen, Aufzaehlung):
  Lesart von Z_{m+1} (ein Zustand):   Gegenwart (0), vorheriger Besuch Z_m, Weg seit dem letzten Besuch (Z_m, E_m),
                                       Umgebung allein E_m;
  Lesart von (Z_m, Z_{m+1}):          Exkursion E_m (= F_A);
  Lesart der ganzen Spur Z_(0:M):     Weltweg E_(0:M-1) (= M F_A, geprueft fuer M = 1..3).
Dazu Zaehlungen ueber alle Fenster (Raster 1/2, n = 3, 4) und die Pruefung der Deutung 8.5 an Fenstern.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mk import *

out = Out(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p6_fenster_sinne.txt"))
T0 = time.time()


def trace_path_joint(K, A, pi, M):
    """Stationaeres Spurmass: {(Z_0, E_0, Z_1, E_1, ..., Z_M): P}, B kreisfrei (exakte Aufzaehlung)."""
    W = window(K, A, pi)
    words = {a: return_words(K, W['A'], a) for a in W['A']}
    cur = {(a,): W['piA'][i] for i, a in enumerate(W['A'])}
    for _ in range(M):
        nxt = {}
        for path, p in cur.items():
            for (exc, z1), q in words[path[-1]].items():
                nxt[path + (exc, z1)] = p * q
        cur = nxt
    return cur, W


def senses(K, A):
    pi = stationary(K)
    hK = entropy_rate(K, pi)
    J1, W = trace_path_joint(K, A, pi, 1)          # (Z0, E0, Z1)
    d = {}
    d['h(K)'] = hK
    d['pi(A)'] = W['piA_tot']
    d['Gegenwart'] = 0.0
    d['vorheriger Besuch H(Z_m|Z_m+1)'] = Hm(J1, (0, 2)) - Hm(J1, (2,))
    d['Weg seit letztem Besuch H(Z_m,E_m|Z_m+1)'] = Hm(J1, (0, 1, 2)) - Hm(J1, (2,))
    d['Umgebung allein H(E_m|Z_m+1)'] = Hm(J1, (1, 2)) - Hm(J1, (2,))
    d['Exkursion bei zwei Besuchen F_A'] = Hm(J1, (0, 1, 2)) - Hm(J1, (0, 2))
    for M in (2, 3):
        JM, _ = trace_path_joint(K, A, pi, M)
        Zi = tuple(range(0, 2 * M + 1, 2))
        Ei = tuple(range(1, 2 * M, 2))
        d[f'ganze Spur, M={M}: H(E_(0:M-1)|Z_(0:M))'] = Hm(JM, Zi + Ei) - Hm(JM, Zi)
    # Zufluss unter Eingriff p_out Delta
    Jd = do_joint(K, W, pi)
    d['Zufluss p_out*Delta'] = CMI(Jd, (3,), (2,), (0, 1))
    return d


ex = {
    "14.12.: a->b->c, c->{a,c}; A={c,a}": ([[0, 1, 0], [0, 0, 1], [HALF, 0, HALF]], (0, 2)),
    "14.12.-Kern, A={c}": ([[0, 1, 0], [0, 0, 1], [HALF, 0, HALF]], (2,)),
    "zwei Wege a->{b1,b2}->a', a'->{a,a'}; A={a,a'}": ([[0, 0, HALF, HALF], [HALF, HALF, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]], (0, 1)),
    "4-Zyklus; A={a1,a2}": ([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]], (0, 2)),
    "Zufallsausgang: a1->{a1,a2}, a2->b->a3, a3->a1; A={a1,a2,a3}": ([[HALF, HALF, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0]], (0, 1, 2)),
}
out("=== P6 (1): Verluste je Sinn von 'Bild' (bit, pro eigenem Schritt bzw. fuer M Schritte) ===")
for name, (K, A) in ex.items():
    K = [[Fr(v) for v in r] for r in K]
    assert irreducible(K)
    d = senses(K, A)
    out(f"  {name}:")
    for k, v in d.items():
        out(f"     {k}: {v if isinstance(v, Fr) else f(v, 6)}")

out("\n=== P6 (2): Zaehlungen ueber alle Fenster (Raster 1/2) ===")
for n in (3, 4):
    t0 = time.time()
    st = dict(pairs=0, hK_pos=0, F0_hKpos=0, envonly0_hKpos=0, open_=0, open_retro_lt_inflow=0, open_lossless_retro=0)
    for K in grid_kernels(n, 2):
        pi = stationary(K)
        hK = entropy_rate(K, pi)
        for r in range(1, n):
            for A in combinations(range(n), r):
                st['pairs'] += 1
                W = window(K, A, pi)
                retro = hK / float(W['piA_tot'])
                hT = math.fsum(float(W['piA'][i]) * H(W['T'][i]) for i in range(len(W['A'])))
                FA = retro - hT
                if hK > TOL:
                    st['hK_pos'] += 1
                    if abs(FA) < 1e-9:
                        st['F0_hKpos'] += 1
                    if b_acyclic(K, W['B']):
                        J1 = {}
                        for i, a in enumerate(W['A']):
                            for (exc, z1), p in return_words(K, W['A'], a).items():
                                J1[(a, exc, z1)] = J1.get((a, exc, z1), 0) + W['piA'][i] * p
                        if is_fn(J1, (2,), (1,)):
                            st['envonly0_hKpos'] += 1
                Delta = MI(hit_joint(W, pi), (0,), (1,))
                if Delta > TOL:
                    st['open_'] += 1
                    Jd = do_joint(K, W, pi)
                    inflow = CMI(Jd, (3,), (2,), (0, 1))
                    if retro < inflow - TOL:
                        st['open_retro_lt_inflow'] += 1
                    if retro < TOL:
                        st['open_lossless_retro'] += 1
    out(f"n={n}: {st}; {time.time()-t0:.1f} s")
out(f"\nGesamtlaufzeit {time.time()-T0:.1f} s")
out.save()
