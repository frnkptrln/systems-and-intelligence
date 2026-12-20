# -*- coding: utf-8 -*-
"""S5 Zerfall, gleichzeitig: Omega = Sigma_1 x Sigma_2.

(1) erschoepfend auf {0,1}^2 (4-Zustands-Kerne mit Eintraegen in {0,1/2,1}):
    beide Faktoren abgeschottet <=> nichtsignalisierend; Autonomie; Korrelation trotz Abschottung.
(2) PR-Kern (16 Zustaende): Einstellungsbit mit eigener Dynamik + Ergebnisbit je Teil;
    Nichtsignalisierung, Pi_S, Eigenanteile, CHSH unter Eingriff und unter Beobachtung.
(3) gleiche Raender, verschiedene Boxen (PR, isotrop v=7/10, lokal): gleiche Klausel-Daten, CHSH 4 / 2,8 / 2.
(4) Leser R (32 Zustaende): r' = a1 xor a2; fuer R ist die Korrelation Information.
(5) Bell-Kontrolle: lokal erzeugte Kerne haben CHSH <= 2 (exakt, Optimierung ueber Eingaben und Ausgabefunktionen).

Ausgabe: out_s5_gleichzeitig.txt
"""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
out = Out(os.path.join(HERE, "out_s5_gleichzeitig.txt"))


# ------------------------------------------------------------------ (1) erschoepfend auf {0,1}^2
def nonsignaling(K, labs):
    """Fuer jeden Teil i: K(w, sigma_i^{-1}(v)) haengt nur von sigma_i(w) ab."""
    n = len(K)
    for lab in labs:
        nl = max(lab) + 1
        for v in range(nl):
            seen = {}
            for w in range(n):
                m = sum((K[w][y] for y in range(n) if lab[y] == v), ZERO)
                if seen.setdefault(lab[w], m) != m:
                    return False
    return True


def marginal_kernel(K, lab):
    n = len(K)
    nl = max(lab) + 1
    Ki = [[None] * nl for _ in range(nl)]
    for w in range(n):
        for v in range(nl):
            Ki[lab[w]][v] = sum((K[w][y] for y in range(n) if lab[y] == v), ZERO)
    return Ki


out("=== S5 (1): erschoepfend, Omega = {0,1}^2, Eintraege in {0,1/2,1} ===")
lab1 = [w // 2 for w in range(4)]
lab2 = [w % 2 for w in range(4)]
st = dict(kernels=0, both_closed=0, viol_ns=0, viol_autonomy=0, corr_equal_time=0, corr_process=0,
          kernel_not_product=0)
t0 = time.time()
for K in half_kernels(4):
    st['kernels'] += 1
    c1 = perspective_factor(K, lab1) == blocks_of(lab1)
    c2 = perspective_factor(K, lab2) == blocks_of(lab2)
    both = c1 and c2
    if both != nonsignaling(K, [lab1, lab2]):
        st['viol_ns'] += 1
    if not both:
        continue
    st['both_closed'] += 1
    # (a) Autonomie: Gesetz von (S^i_1..S^i_3) unter P_w = Gesetz der Kette K_i aus w_i
    for lab in (lab1, lab2):
        Ki = marginal_kernel(K, lab)
        for w in range(4):
            law = factor_law(K, lab, w, 3)
            law_i = factor_law(Ki, [0, 1], lab[w], 3)
            if law != law_i:
                st['viol_autonomy'] += 1
    pi = stationary(K)
    J0 = {(lab1[w], lab2[w]): pi[w] for w in range(4) if pi[w]}
    if not cond_indep(J0, (0,), (1,)):
        st['corr_equal_time'] += 1
    J1 = {}
    for w in range(4):
        for y in range(4):
            p = pi[w] * K[w][y]
            if p:
                key = (lab1[w], lab1[y], lab2[w], lab2[y])
                J1[key] = J1.get(key, ZERO) + p
    if not cond_indep(J1, (0, 1), (2, 3)):
        st['corr_process'] += 1
    # Kern selbst kein Produkt seiner Raender
    K1 = marginal_kernel(K, lab1)
    K2 = marginal_kernel(K, lab2)
    if any(K[w][y] != K1[lab1[w]][lab1[y]] * K2[lab2[w]][lab2[y]] for w in range(4) for y in range(4)):
        st['kernel_not_product'] += 1
out(f"{st}; {time.time()-t0:.1f} s")


# ------------------------------------------------------------------ (2) PR-Kern
def bits(w):
    return (w >> 3) & 1, (w >> 2) & 1, (w >> 1) & 1, w & 1   # x1, a1, x2, a2


def box_PR(a, b, x, y):
    return HALF if (a ^ b) == (x & y) else ZERO


def box_iso(v):
    return lambda a, b, x, y: v * box_PR(a, b, x, y) + (1 - v) * Fr(1, 4)


def box_local(a, b, x, y):
    return HALF if a == b else ZERO


def box_kernel(box, p1=Fr(1, 4), p2=Fr(1, 4)):
    """Zustand (x1,a1,x2,a2): Einstellungen kippen unabhaengig mit p1, p2; Ergebnisse ~ box(.,.|x1,x2)."""
    K = [[ZERO] * 16 for _ in range(16)]
    for w in range(16):
        x1, a1, x2, a2 = bits(w)
        for w2 in range(16):
            y1, b1, y2, b2 = bits(w2)
            K[w][w2] = ((p1 if y1 != x1 else 1 - p1) * (p2 if y2 != x2 else 1 - p2) * box(b1, b2, x1, x2))
    return K


L1 = [2 * bits(w)[0] + bits(w)[1] for w in range(16)]   # Teil 1: (x1, a1)
L2 = [2 * bits(w)[2] + bits(w)[3] for w in range(16)]   # Teil 2: (x2, a2)


def chsh_do(K):
    E = {}
    consistent = True
    for x in (0, 1):
        for y in (0, 1):
            vals = set()
            for w in range(16):
                x1, a1, x2, a2 = bits(w)
                if (x1, x2) != (x, y):
                    continue
                vals.add(sum((K[w][w2] * (1 if (bits(w2)[1] ^ bits(w2)[3]) == 0 else -1) for w2 in range(16)), ZERO))
            consistent &= (len(vals) == 1)
            E[(x, y)] = vals.pop()
    return E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)], E, consistent


def chsh_obs(K, pi):
    E = {}
    for x in (0, 1):
        for y in (0, 1):
            num = ZERO
            den = ZERO
            for w in range(16):
                x1, a1, x2, a2 = bits(w)
                if (x1, x2) != (x, y):
                    continue
                den += pi[w]
                num += pi[w] * sum((K[w][w2] * (1 if (bits(w2)[1] ^ bits(w2)[3]) == 0 else -1) for w2 in range(16)), ZERO)
            E[(x, y)] = num / den
    return E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]


def klausel_data(K):
    pi = stationary(K)
    d = {}
    for name, lab in (('S1', L1), ('S2', L2)):
        Pi = perspective_factor(K, lab)
        num, den, cmi = eigenanteil_factor(K, lab, pi)
        Ki = marginal_kernel(K, lab)
        pii = [sum((pi[w] for w in range(16) if lab[w] == v), ZERO) for v in range(4)]
        d[name] = dict(Pi=Pi, closed=(Pi == blocks_of(lab)), e=num / den, I_own=num, I_all=den,
                       Ki=tuple(tuple(r) for r in Ki), pi_i=tuple(pii))
    return d, pi


out("\n=== S5 (2)+(3): PR-Kern und Vergleichskerne mit gleichen Raendern ===")
kernels = {'PR': box_kernel(box_PR), 'isotrop v=7/10 (quantenrealisierbar)': box_kernel(box_iso(Fr(7, 10))),
           'isotrop v=1/2 (lokal)': box_kernel(box_iso(HALF))}
# Hinweis: die lokale Box a=b ergibt einen nicht irreduziblen Kern (Zustaende mit a1 != a2 transient);
# deshalb dient die isotrope Box mit v = 1/2 (Mischung von 8 deterministischen lokalen Boxen) als lokaler Vergleich.
Kab = box_kernel(box_local)
out("Kontrolle: Kern zur Box a=b irreduzibel?", is_irreducible(Kab), "| CHSH =", chsh_do(Kab)[0])


def local_mixture_check():
    """P_{1/2} = Gleichmischung der 8 deterministischen Strategien mit CHSH = 2 (exakt)."""
    strategies = []
    for b in (1, -1):
        for s in (1, -1):
            strategies.append(((b, s), (b, b)))       # A0=b, A1=s, B0=B1=b
            strategies.append(((s, b), (b, -b)))      # A1=b, A0=s, B0=b, B1=-b
    ok = True
    for x in (0, 1):
        for y in (0, 1):
            for a in (0, 1):
                for bb in (0, 1):
                    p = sum((Fr(1, 8) for (A, Bv) in strategies
                             if (1 - A[x]) // 2 == a and (1 - Bv[y]) // 2 == bb), ZERO)
                    if p != box_iso(HALF)(a, bb, x, y):
                        ok = False
    return ok


out("Isotrope Box v=1/2 ist Gleichmischung von 8 deterministischen lokalen Boxen:", local_mixture_check())
datas = {}
for name, K in kernels.items():
    assert is_stochastic(K)
    d, pi = klausel_data(K)
    datas[name] = d
    ch, E, cons = chsh_do(K)
    J0 = {(L1[w], L2[w]): pi[w] for w in range(16) if pi[w]}
    out(f"--- {name}: irreduzibel={is_irreducible(K)}, nichtsignalisierend={nonsignaling(K, [L1, L2])}")
    out(f"  CHSH unter Eingriff = {ch}  (E00,E01,E10,E11 = {[str(E[k]) for k in sorted(E)]}, unabhaengig von a1,a2: {cons})")
    out(f"  CHSH beobachtet unter pi = {chsh_obs(K, pi)}")
    for part in ('S1', 'S2'):
        dd = d[part]
        out(f"  {part}: abgeschottet={dd['closed']}, e={fstr(dd['e'])}, I(Y1;Y0)={fstr(dd['I_own'])} bit, "
            f"I(Y1;X0)={fstr(dd['I_all'])} bit, Rand pi_i={[str(v) for v in dd['pi_i']]}")
    out(f"  I(S1_t; S2_t) unter pi = {fstr(MI(J0, (0,), (1,)))} bit")
same = all(datas[k]['S1']['Pi'] == datas['PR']['S1']['Pi'] and datas[k]['S2']['Pi'] == datas['PR']['S2']['Pi']
           and datas[k]['S1']['Ki'] == datas['PR']['S1']['Ki'] and datas[k]['S2']['Ki'] == datas['PR']['S2']['Ki']
           and datas[k]['S1']['pi_i'] == datas['PR']['S1']['pi_i'] and datas[k]['S2']['pi_i'] == datas['PR']['S2']['pi_i']
           and abs(datas[k]['S1']['e'] - datas['PR']['S1']['e']) < EPS
           and abs(datas[k]['S1']['I_own'] - datas['PR']['S1']['I_own']) < EPS
           for k in datas)
out("Klausel-Daten (Pi_S, Randkerne, Randverteilungen, e, I(Y1;Y0)) bei allen drei Kernen gleich:", same)
# Zukunftsgesetze der Teile unter jedem Eingriff gleich
eqlaw = True
for w in range(16):
    for lab in (L1, L2):
        ref = factor_law(kernels['PR'], lab, w, 3)
        for k in kernels:
            if factor_law(kernels[k], lab, w, 3) != ref:
                eqlaw = False
out("Gesetz von (S^i_1..S^i_3) unter jedem do(X_0=w) bei allen drei Kernen gleich:", eqlaw)

# ------------------------------------------------------------------ (4) Leser
out("\n=== S5 (4): Leser R mit r' = a1 xor a2 (32 Zustaende) ===")


def with_reader(K):
    KR = [[ZERO] * 32 for _ in range(32)]
    for w in range(16):
        x1, a1, x2, a2 = bits(w)
        for r in (0, 1):
            for w2 in range(16):
                KR[2 * w + r][2 * w2 + (a1 ^ a2)] += K[w][w2]
    return KR


LR = [s % 2 for s in range(32)]
L1R = [L1[s // 2] for s in range(32)]
L2R = [L2[s // 2] for s in range(32)]
for name in ('PR', 'isotrop v=1/2 (lokal)'):
    KR = with_reader(kernels[name])
    out(f"--- {name}: irreduzibel={is_irreducible(KR)}")
    out("  S1 abgeschottet:", perspective_factor(KR, L1R) == blocks_of(L1R),
        "| S2 abgeschottet:", perspective_factor(KR, L2R) == blocks_of(L2R),
        "| R abgeschottet:", perspective_factor(KR, LR) == blocks_of(LR))
    out("  Klassen von Pi_R:", len(perspective_factor(KR, LR)))
s0 = 2 * int('1010', 2)  # x1=1, a1=0, x2=1, a2=0, r=0
lawPR = factor_law(with_reader(kernels['PR']), LR, s0, 3)
lawL = factor_law(with_reader(kernels['isotrop v=1/2 (lokal)']), LR, s0, 3)
out("Start x1=x2=1, a1=a2=0, r=0: Gesetz von (R_1,R_2,R_3) unter PR:", {k: str(v) for k, v in lawPR.items()})
out("                                   unter isotrop v=1/2 (lokal):", {k: str(v) for k, v in lawL.items()})
# S1, S2: Zukunftsgesetze im System mit Leser unter beiden Boxen gleich
eq = all(factor_law(with_reader(kernels['PR']), lab, s, 3) == factor_law(with_reader(kernels['isotrop v=1/2 (lokal)']), lab, s, 3)
         for s in range(32) for lab in (L1R, L2R))
out("Gesetze von S1-, S2-Zukunft unter jedem Start bei beiden Boxen gleich:", eq)


# ------------------------------------------------------------------ (5) Bell-Kontrolle
out("\n=== S5 (5): lokal erzeugte Kerne (Mischung von Produkten lokaler Kerne): max CHSH <= 2 ===")


def max_chsh(K, labA, labB):
    """Maximum von |CHSH| ueber Eingaben (je 2 verschiedene lokale Zustaende) und +-1-Ausgabefunktionen
    der naechsten lokalen Zustaende (abhaengig von der Eingabe); exakt."""
    n = len(K)
    nA, nB = max(labA) + 1, max(labB) + 1
    # p(a', b' | w) fuer einen Repraesentanten w je Paar lokaler Zustaende
    rep = {}
    for w in range(n):
        rep.setdefault((labA[w], labB[w]), w)
    P = {}
    for (u, v), w in rep.items():
        d = {}
        for y in range(n):
            if K[w][y]:
                d[(labA[y], labB[y])] = d.get((labA[y], labB[y]), ZERO) + K[w][y]
        P[(u, v)] = d
    funcs = list(product((1, -1), repeat=nA))
    best = ZERO
    sgn = {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}
    for u0, u1 in product(range(nA), repeat=2):
        if u0 == u1:
            continue
        for v0, v1 in product(range(nB), repeat=2):
            if v0 == v1:
                continue
            us, vs = (u0, u1), (v0, v1)
            for f0 in funcs:
                for f1 in funcs:
                    fs = (f0, f1)
                    total = ZERO
                    for yy in (0, 1):
                        c = [ZERO] * nB
                        for xx in (0, 1):
                            for (a, b), p in P[(us[xx], vs[yy])].items():
                                c[b] += sgn[(xx, yy)] * p * fs[xx][a]
                        total += sum((abs(t) for t in c), ZERO)
                    if total > best:
                        best = total
    return best


rng = random.Random(7)


def rand_stoch(m):
    rows = []
    for _ in range(m):
        w = [rng.randint(0, 4) for _ in range(m)]
        if sum(w) == 0:
            w[rng.randrange(m)] = 1
        s = sum(w)
        rows.append([Fr(v, s) for v in w])
    return rows


t0 = time.time()
mx = ZERO
for _ in range(4):
    L = rng.randint(2, 3)
    mus = [Fr(rng.randint(1, 3)) for _ in range(L)]
    smu = sum(mus)
    mus = [m / smu for m in mus]
    loc = [(rand_stoch(4), rand_stoch(4)) for _ in range(L)]
    K = [[ZERO] * 16 for _ in range(16)]
    for w in range(16):
        u, v = L1[w], L2[w]
        for y in range(16):
            K[w][y] = sum((mus[l] * loc[l][0][u][L1[y]] * loc[l][1][v][L2[y]] for l in range(L)), ZERO)
    c = max_chsh(K, L1, L2)
    mx = max(mx, c)
out(f"4 zufaellige lokal erzeugte Kerne: groesstes CHSH = {mx} ({fstr(to_mpf(mx))}); {time.time()-t0:.1f} s")
t0 = time.time()
for name, K in kernels.items():
    out(f"Kontrolle des Optimierers: max CHSH({name}) = {max_chsh(K, L1, L2)}")
out(f"({time.time()-t0:.1f} s)")

# ------------------------------------------------------------------ (6) Vereinigung und Durchschnitt
out("\n=== S5 (6): Abschottung von Koordinatenmengen: Durchschnitt ja, Vereinigung nein ===")


def bit3(x, i):
    return (x >> (2 - i)) & 1


def coord_labels(S):
    return [sum(bit3(x, i) << k for k, i in enumerate(S)) for x in range(8)]


def closed_set(K, S):
    lab = coord_labels(S)
    return perspective_factor(K, lab) == blocks_of(lab)


# b1' = b1 xor c1, b2' = b2 xor c2, b3' = b3 xor d; c1, c2 je Bern(1/4); ihre Kopplung haengt von b3 ab; d ~ Bern(1/4)
def joint_c(b3):
    if b3 == 0:
        return {(0, 0): Fr(3, 4), (1, 1): Fr(1, 4)}
    return {(0, 0): HALF, (1, 0): Fr(1, 4), (0, 1): Fr(1, 4)}


K3 = [[ZERO] * 8 for _ in range(8)]
for x in range(8):
    b1, b2, b3 = bit3(x, 0), bit3(x, 1), bit3(x, 2)
    for (c1, c2), pc in joint_c(b3).items():
        for d, pd in ((0, Fr(3, 4)), (1, Fr(1, 4))):
            y = ((b1 ^ c1) << 2) | ((b2 ^ c2) << 1) | (b3 ^ d)
            K3[x][y] += pc * pd
assert is_stochastic(K3) and is_irreducible(K3)
names = {(0,): '1', (1,): '2', (2,): '3', (0, 1): '12', (0, 2): '13', (1, 2): '23'}
res = {names[S]: closed_set(K3, list(S)) for S in names}
out("abgeschottet:", res)
for S in ((0,), (1,)):
    num, den, cmi = eigenanteil_factor(K3, coord_labels(list(S)))
    out(f"  Teil {names[S]}: e = {fstr(num/den)}, I(Y1;Y0) = {fstr(num)} bit")

# Durchschnitt: Zufallskerne auf 3 Bits, alle Paare abgeschotteter Koordinatenmengen
rng = random.Random(5)
st = dict(kernels=0, closed_pairs=0, viol_intersection=0, union_not_closed=0)
for _ in range(400):
    # Kerne mit vielen Abschottungen: jede Koordinate haengt nur von einer zufaelligen Teilmenge ab
    deps = [sorted(rng.sample(range(3), rng.randint(1, 2))) for _ in range(3)]
    tab = [{} for _ in range(3)]
    K = [[ONE] * 8 for _ in range(8)]
    for x in range(8):
        for y in range(8):
            v = ONE
            for i in range(3):
                key = tuple(bit3(x, j) for j in deps[i])
                if key not in tab[i]:
                    tab[i][key] = Fr(rng.randint(1, 7), 8)
                q = tab[i][key]
                v *= q if bit3(y, i) else 1 - q
            K[x][y] = v
    if not is_irreducible(K):
        continue
    st['kernels'] += 1
    cl = {S: closed_set(K, list(S)) for S in names}
    for S, T in combinations(names, 2):
        if cl[S] and cl[T]:
            st['closed_pairs'] += 1
            I = tuple(sorted(set(S) & set(T)))
            if I and not cl[I]:
                st['viol_intersection'] += 1
            U = tuple(sorted(set(S) | set(T)))
            if len(U) < 3 and not cl[U]:
                st['union_not_closed'] += 1
out("Zufallskerne (bedingt unabhaengige Bits; Durchschnitt muss abgeschottet sein):", st)
out.save()
