"""Pruefer, 15.12.2026. Gleichzeitige Teile: PR-Tabelle der Notiz (CHSH 4 / 2,8 / 2; e = 1; I = 0,18872 bit;
gleiche Klausel-Daten), Quantenrealisierbarkeit von v = 7/10, Lokalitaet von v = 1/2, Zahlen aus 5.2(c),
Mehrparteien-Fall k = 3 (Einzelteile abgeschottet, aber Box signalisiert an ein Paar), Beispiel 1.4."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c4_gleichzeitig.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)

h = Fr(1, 2)
q = Fr(1, 4)


def box_PR(a, b, x, y):
    return h if (a ^ b) == (x & y) else Fr(0)


def box_iso(v):
    return lambda a, b, x, y: v * box_PR(a, b, x, y) + (1 - v) * q


def st(x1, a1, x2, a2):
    return 8 * x1 + 4 * a1 + 2 * x2 + a2


def bits(w):
    return (w >> 3) & 1, (w >> 2) & 1, (w >> 1) & 1, w & 1


def flip(x, x2):
    return Fr(3, 4) if x == x2 else q


def kernel_from_box(p):
    K = [[Fr(0)] * 16 for _ in range(16)]
    for w in range(16):
        x1, a1, x2, a2 = bits(w)
        for w2 in range(16):
            y1, b1, y2, b2 = bits(w2)
            K[w][w2] = flip(x1, y1) * flip(x2, y2) * p(b1, b2, x1, x2)
    return K


lab1 = [(bits(w)[0], bits(w)[1]) for w in range(16)]
lab2 = [(bits(w)[2], bits(w)[3]) for w in range(16)]


def chsh_do(K):
    """Korrelatoren unter Eingriff X_0 = (x, a1, y, a2); prueft Unabhaengigkeit von a1, a2."""
    E = {}
    for x in (0, 1):
        for y in (0, 1):
            vals = set()
            for a1 in (0, 1):
                for a2 in (0, 1):
                    w = st(x, a1, y, a2)
                    e = sum(K[w][w2] * (1 if bits(w2)[1] == bits(w2)[3] else -1) for w2 in range(16))
                    vals.add(e)
            assert len(vals) == 1
            E[(x, y)] = vals.pop()
    return E, E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]


def chsh_obs(K, pi):
    E = {}
    for x in (0, 1):
        for y in (0, 1):
            num, den = Fr(0), Fr(0)
            for w in range(16):
                if bits(w)[0] == x and bits(w)[2] == y:
                    den += pi[w]
                    for w2 in range(16):
                        num += pi[w] * K[w][w2] * (1 if bits(w2)[1] == bits(w2)[3] else -1)
            E[(x, y)] = num / den
    return E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]


def marginal_kernel(K, lab):
    labs = sorted(set(lab))
    blocks = [[w for w in range(len(K)) if lab[w] == s] for s in labs]
    if not lumpable(K, blocks):
        return None
    return tuple(tuple(sum(K[blocks[i][0]][c] for c in blocks[j]) for j in range(len(labs))) for i in range(len(labs)))


out("=== PR-Tabelle (Notiz, Satz 7) ===")
data = {}
for name, p in (("PR", box_PR), ("isotrop v=7/10", box_iso(Fr(7, 10))), ("isotrop v=1/2", box_iso(h))):
    K = kernel_from_box(p)
    pi = stationary(K)
    irr = is_irreducible(K)
    E, chsh = chsh_do(K)
    co = chsh_obs(K, pi)
    row = {'irreduzibel': irr, 'CHSH_do': str(chsh), 'CHSH_pi': str(co), 'E': {k: str(v) for k, v in E.items()}}
    clause = []
    for i, lab in ((1, lab1), (2, lab2)):
        mk = marginal_kernel(K, lab)
        IYY, IYX = factor_mi(K, lab, pi)
        rand = {}
        for w in range(16):
            rand[lab[w]] = rand.get(lab[w], 0) + pi[w]
        row[f'S{i}'] = dict(abgeschottet=mk is not None, e=mp.nstr(IYY / IYX, 12), IYY=mp.nstr(IYY, 12))
        clause.append((mk, tuple(sorted(rand.items())), mp.nstr(IYY, 20)))
    # Zukunftsgesetze der Teile (3 Schritte) unter jedem Eingriff
    fut = tuple(tuple(sorted(word_laws(K, lab, w, 3).items())) for lab in (lab1, lab2) for w in range(16))
    # I(S1_t; S2_t) unter pi
    joint = {}
    for w in range(16):
        joint[(lab1[w], lab2[w])] = joint.get((lab1[w], lab2[w]), 0) + pi[w]
    row['I(S1;S2) unter pi'] = mp.nstr(mi_from_joint(joint), 6)
    data[name] = (tuple(clause), fut)
    out(name, row)
names = list(data)
out("Klausel-Daten (Randkerne, Randverteilungen, I(Y1;Y0)) bei allen drei Kernen gleich:",
    all(data[nm][0] == data[names[0]][0] for nm in names))
out("Zukunftsgesetze (3 Schritte) beider Teile unter allen 16 Eingriffen bei allen drei Kernen gleich:",
    all(data[nm][1] == data[names[0]][1] for nm in names))
out("1 - h(1/4) =", mp.nstr(1 - Hmp([q, 1 - q]), 12))

# ---------------------------------------------------------------- v = 7/10 quantenmechanisch, v = 1/2 lokal
out("\n=== Realisierbarkeit ===")
Z = np.array([[1, 0], [0, -1]], float)
X = np.array([[0, 1], [1, 0]], float)
A_obs = [Z, X]
B_obs = [(Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)]
phi = np.array([1, 0, 0, 1], float) / np.sqrt(2)
lam = 0.7 * np.sqrt(2)
rho = lam * np.outer(phi, phi) + (1 - lam) * np.eye(4) / 4
maxdev = 0.0
for x in (0, 1):
    for y in (0, 1):
        for a in (0, 1):
            for b in (0, 1):
                Pa = (np.eye(2) + (-1) ** a * A_obs[x]) / 2
                Pb = (np.eye(2) + (-1) ** b * B_obs[y]) / 2
                pq = np.trace(rho @ np.kron(Pa, Pb))
                maxdev = max(maxdev, abs(pq - float(box_iso(Fr(7, 10))(a, b, x, y))))
out(f"Werner-Zustand mit Gewicht {lam:.6f} (<= 1) und Tsirelson-Messungen gibt die isotrope Box v = 7/10: max. Abweichung {maxdev:.2e}")
# v = 1/2 als Gleichmischung der 8 deterministischen lokalen Strategien mit CHSH = 2
strategies = []
for a0, a1_, b0, b1 in product((0, 1), repeat=4):
    s = sum((1 if (([a0, a1_][x] ^ [b0, b1][y]) == (x & y)) else 0) for x in (0, 1) for y in (0, 1))
    if s == 3:
        strategies.append((a0, a1_, b0, b1))
mix_ok = all(sum(Fr(1, len(strategies)) * (1 if ([s_[0], s_[1]][x] == a and [s_[2], s_[3]][y] == b) else 0) for s_ in strategies)
             == box_iso(h)(a, b, x, y) for a, b, x, y in product((0, 1), repeat=4))
out(f"Anzahl deterministischer lokaler Strategien mit 3 von 4 Treffern: {len(strategies)}; Gleichmischung = isotrope Box v = 1/2: {mix_ok}")

# ---------------------------------------------------------------- 5.2(c): {0,1/2,1}-Kerne auf {0,1}^2
out("\n=== 5.2(c): irreduzible {0,1/2,1}-Kerne auf {0,1}^2 ===")
Ks = enum_half_kernels(4)
labA = [w >> 1 for w in range(4)]
labB = [w & 1 for w in range(4)]
ns = corr_pi = nonprod = 0
for K in Ks:
    if marginal_kernel(K, labA) is not None and marginal_kernel(K, labB) is not None:
        ns += 1
        pi = stationary(K)
        joint = {}
        for w in range(4):
            joint[(labA[w], labB[w])] = joint.get((labA[w], labB[w]), 0) + pi[w]
        pa = {u: sum(v for (uu, _), v in joint.items() if uu == u) for u in (0, 1)}
        pb = {u: sum(v for (_, uu), v in joint.items() if uu == u) for u in (0, 1)}
        corr_pi += any(joint.get((u, v), 0) != pa[u] * pb[v] for u in (0, 1) for v in (0, 1))
        npd = False
        for w in range(4):
            ma = {u: sum(K[w][w2] for w2 in range(4) if labA[w2] == u) for u in (0, 1)}
            mb = {u: sum(K[w][w2] for w2 in range(4) if labB[w2] == u) for u in (0, 1)}
            if any(K[w][2 * u + v] != ma[u] * mb[v] for u in (0, 1) for v in (0, 1)):
                npd = True
        nonprod += npd
out(f"Kerne: {len(Ks)}; beide Teile abgeschottet (nichtsignalisierend): {ns}; davon unter pi gleichzeitig korreliert: {corr_pi}; "
    f"mit nicht faktorisierenden Ein-Schritt-Uebergaengen: {nonprod}")

# ---------------------------------------------------------------- k = 3
out("\n=== k = 3: alle Einzelteile abgeschottet, aber die Box signalisiert von Teil 3 an das Paar {1,2} ===")
# b1' = b1 xor c1, b2' = b2 xor c2, (c1, c2) je Bern(1/4); b3 = 0: c1 = c2; b3 = 1: c1, c2 unabhaengig; b3' = b3 xor Bern(1/4)
def cpair(b3):
    if b3 == 0:
        return {(0, 0): Fr(3, 4), (1, 1): q, (0, 1): Fr(0), (1, 0): Fr(0)}
    return {(c1, c2): (q if c1 else Fr(3, 4)) * (q if c2 else Fr(3, 4)) for c1 in (0, 1) for c2 in (0, 1)}
K = [[Fr(0)] * 8 for _ in range(8)]
for w in range(8):
    b1, b2, b3 = (w >> 2) & 1, (w >> 1) & 1, w & 1
    for (c1, c2), pc in cpair(b3).items():
        for c3 in (0, 1):
            w2 = 4 * (b1 ^ c1) + 2 * (b2 ^ c2) + (b3 ^ c3)
            K[w][w2] += pc * (q if c3 else Fr(3, 4))
labs = {'{1}': [(w >> 2) & 1 for w in range(8)], '{2}': [(w >> 1) & 1 for w in range(8)], '{3}': [w & 1 for w in range(8)],
        '{1,2}': [(w >> 1) for w in range(8)]}
out("irreduzibel:", is_irreducible(K), {k: marginal_kernel(K, v) is not None for k, v in labs.items()})
# Rand von (b1', b2') aus (0,0,b3) fuer b3 = 0 und 1
for b3 in (0, 1):
    w = b3
    m = {}
    for w2 in range(8):
        m[(w2 >> 2, (w2 >> 1) & 1)] = m.get((w2 >> 2, (w2 >> 1) & 1), 0) + K[w][w2]
    out(f"  P(b1', b2' | b1=b2=0, b3={b3}) =", {k: str(v) for k, v in sorted(m.items())})

# ---------------------------------------------------------------- Beispiel 1.4
out("\n=== Beispiel 1.4 (Umgebung kopiert S) ===")
K = [[Fr(0)] * 4 for _ in range(4)]
for s in (0, 1):
    for e in (0, 1):
        p1 = Fr(1, 8) + Fr(s, 4) + Fr(e, 2)
        for s2 in (0, 1):
            K[2 * s + e][2 * s2 + s] += p1 if s2 else 1 - p1
pi = stationary(K)
labS = [w >> 1 for w in range(4)]
IYY, IYX = factor_mi(K, labS, pi)
out("pi =", [str(p) for p in pi], "| I(Y1;X0|Y0) =", mp.nstr(IYX - IYY, 8), "| e(S) =", mp.nstr(IYY / IYX, 8))
# I(Y_{t+1}; X_t | Y_{t-1}, Y_t): gemeinsames Gesetz von (X_{t-1}, X_t, X_{t+1})
j = {}
for w0 in range(4):
    for w1 in range(4):
        for w2 in range(4):
            p = pi[w0] * K[w0][w1] * K[w1][w2]
            if p:
                key = ((labS[w0], labS[w1]), (w1, labS[w2]))
                j[key] = j.get(key, 0) + p
# I(Y2; X1 | Y0, Y1) = H(Y2|Y0,Y1) - H(Y2|X1,Y0,Y1)
def cond_H(j, cond_idx):
    pass
jy = {}
jx = {}
for ((y0, y1), (w1, y2)), p in j.items():
    jy[(y0, y1, y2)] = jy.get((y0, y1, y2), 0) + p
    jx[(y0, y1, w1, y2)] = jx.get((y0, y1, w1, y2), 0) + p
def Hcond(joint, k):
    marg = {}
    for key, p in joint.items():
        marg[key[:k]] = marg.get(key[:k], 0) + p
    return Hmp(joint.values()) - Hmp(marg.values())
cmi2 = Hcond(jy, 2) - Hcond(jx, 3)
out("I(Y_{t+1}; X_t | Y_{t-1}, Y_t) =", mp.nstr(cmi2, 8), "| Transferentropie e->s mit Gedaechtnislaenge 1 = I(s_{t+1}; e_t | s_t) =",
    mp.nstr(IYX - IYY, 8))

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
