"""Eigene Werkzeuge des Pruefers (15.12.2026).

Bewusst unabhaengig von theorie/pruefung/lib.py geschrieben: nichts davon wird importiert.
Exakte Rechnung mit Fraction, Entropien mit mpmath (50 Stellen) oder float64 fuer Massenlaeufe.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import math
import mpmath as mp

mp.mp.dps = 50
LOG2 = mp.log(2)


# ---------------------------------------------------------------- lineare Algebra ueber Q
def solve(A, B):
    """Loest A X = B exakt (Gauss-Jordan). A: n x n, B: n x m (Listen von Listen)."""
    n = len(A)
    if n == 0:
        return []
    m = len(B[0])
    M = [[Fr(v) for v in A[i]] + [Fr(v) for v in B[i]] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            raise ValueError("singulaer")
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        if pv != 1:
            M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [row[n:] for row in M]


def eye(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def stationary(K):
    n = len(K)
    A = [[Fr(K[j][i]) - (1 if i == j else 0) for j in range(n)] for i in range(n)]
    A[-1] = [Fr(1)] * n
    b = [[Fr(0)] for _ in range(n)]
    b[-1] = [Fr(1)]
    return [r[0] for r in solve(A, b)]


def is_stochastic(K):
    return all(all(v >= 0 for v in row) and sum(row) == 1 for row in K)


def reach(K, s, allowed=None):
    """Menge der von s aus (in >= 0 Schritten) erreichbaren Zustaende."""
    n = len(K)
    seen = {s}
    st = [s]
    while st:
        x = st.pop()
        for y in range(n):
            if K[x][y] != 0 and y not in seen and (allowed is None or y in allowed):
                seen.add(y)
                st.append(y)
    return seen


def is_irreducible(K):
    n = len(K)
    if len(reach(K, 0)) != n:
        return False
    KT = [[K[j][i] for j in range(n)] for i in range(n)]
    return len(reach(KT, 0)) == n


def enum_half_kernels(n):
    """Alle irreduziblen n x n Kerne mit Eintraegen in {0, 1/2, 1} (eigene Aufzaehlung)."""
    rows = []
    for j in range(n):
        r = [Fr(0)] * n
        r[j] = Fr(1)
        rows.append(tuple(r))
    for j, k in combinations(range(n), 2):
        r = [Fr(0)] * n
        r[j] = r[k] = Fr(1, 2)
        rows.append(tuple(r))
    out = []
    for choice in product(rows, repeat=n):
        K = [list(r) for r in choice]
        if is_irreducible(K):
            out.append(K)
    return out


# ---------------------------------------------------------------- Entropie
def Hmp(ps):
    s = mp.mpf(0)
    for p in ps:
        p = mp.mpf(p.numerator) / p.denominator if isinstance(p, Fr) else mp.mpf(p)
        if p > 0:
            s -= p * mp.log(p)
    return s / LOG2


def Hf(ps):
    s = 0.0
    for p in ps:
        p = float(p)
        if p > 0:
            s -= p * math.log2(p)
    return s


def mi_from_joint(joint, H=Hmp):
    """joint: dict (u, v) -> p. Liefert I(U;V)."""
    pu, pv = {}, {}
    for (u, v), p in joint.items():
        pu[u] = pu.get(u, 0) + p
        pv[v] = pv.get(v, 0) + p
    return H(pu.values()) + H(pv.values()) - H(joint.values())


def entropy_rate(K, pi=None, H=Hmp):
    pi = pi or stationary(K)
    return sum((mp.mpf(pi[i].numerator) / pi[i].denominator if H is Hmp else float(pi[i])) * H(K[i])
               for i in range(len(K)))


# ---------------------------------------------------------------- Fenster
def window(K, A):
    """Gibt B, G=(I-K_BB)^-1, Treffmatrix Hm (|B| x |A|), Spurkern T (|A| x |A|) exakt zurueck."""
    n = len(K)
    A = list(A)
    B = [x for x in range(n) if x not in A]
    nb = len(B)
    IK = [[Fr(int(i == j)) - K[B[i]][B[j]] for j in range(nb)] for i in range(nb)]
    G = solve(IK, eye(nb)) if nb else []
    Hm = [[sum(G[i][k] * K[B[k]][a] for k in range(nb)) for a in A] for i in range(nb)]
    T = [[K[a][a2] + sum(K[a][B[k]] * Hm[k][j] for k in range(nb)) for j, a2 in enumerate(A)] for a in A]
    return B, G, Hm, T


def window_closed(Hm):
    return all(row == Hm[0] for row in Hm)


def door_rows(K, A, B):
    q = {}
    for x in B:
        m = sum(K[x][a] for a in A)
        if m > 0:
            q[x] = tuple(K[x][a] / m for a in A)
    return q


def observed_closed(K, A, B, G):
    """(O): fuer jedes a haben alle moeglichen letzten Exkursionszustaende dieselbe Tuer-Zeile.
    Traeger von L_0 gegeben Z_0=a: x mit sum_y K(a,y) G(y,x) K(x,A) > 0 (ueber G, nicht ueber Wegsuche)."""
    q = door_rows(K, A, B)
    nb = len(B)
    for a in A:
        sup = []
        for ix, x in enumerate(B):
            mass = sum(K[a][B[iy]] * G[iy][ix] for iy in range(nb)) * sum(K[x][aa] for aa in A)
            if mass > 0:
                sup.append(x)
        if len({q[x] for x in sup}) > 1:
            return False
    return True


def observed_closed_ci(K, A, B, G, pi):
    """Unabhaengige Fassung von (O): exakter Test, ob Z_1 und L_0 gegeben (Z_0=a, N_0=1) unabhaengig sind."""
    nb = len(B)
    for a in A:
        joint = {}
        for ix, x in enumerate(B):
            w = sum(K[a][B[iy]] * G[iy][ix] for iy in range(nb))
            for a2 in A:
                v = w * K[x][a2]
                if v:
                    joint[(x, a2)] = v
        tot = sum(joint.values())
        if tot == 0:
            continue
        px, pz = {}, {}
        for (x, a2), v in joint.items():
            px[x] = px.get(x, 0) + v
            pz[a2] = pz.get(a2, 0) + v
        for x in px:
            for a2 in pz:
                if joint.get((x, a2), 0) * tot != px[x] * pz[a2]:
                    return False
    return True


def forgetting_doob(K, A, B, Hm, T, pi, num=float):
    """F_A = H(E_0 | Z_0, Z_1) unter dem stationaeren Spurmass, berechnet ueber die bedingte
    (Doob-transformierte) Exkursionskette -- ohne Kac-Formel und ohne die Identitaet selbst.
    num=float: float64; num='mp': mpmath."""
    if num == 'mp':
        cv = lambda f: mp.mpf(f.numerator) / f.denominator
        H = Hmp
        zero = mp.mpf(0)
    else:
        cv = float
        H = Hf
        zero = 0.0
    piA = sum(pi[a] for a in A)
    nb = len(B)
    total = zero
    for i, a in enumerate(A):
        wa = pi[a] / piA
        for j, a2 in enumerate(A):
            tA = T[i][j]
            if tA == 0:
                continue
            u = [Hm[k][j] for k in range(nb)]  # u(x) = P_x(Eintritt bei a2)
            live = [k for k in range(nb) if u[k] > 0]
            # bedingte Kette in B: x -> y mit K(x,y)u(y)/u(x), Ende mit K(x,a2)/u(x)
            # S(x) = H(naechster Schritt) + sum_y K^u(x,y) S(y)
            if live:
                L = len(live)
                M = [[(1.0 if num != 'mp' else mp.mpf(1)) * int(r == c) for c in range(L)] for r in range(L)]
                rhs = []
                for r, kx in enumerate(live):
                    x = B[kx]
                    probs = [K[x][B[ky]] * u[ky] / u[kx] for ky in live] + [K[x][a2] / u[kx]]
                    assert sum(probs) == 1
                    rhs.append(H(probs))
                    for c, ky in enumerate(live):
                        M[r][c] -= cv(K[x][B[ky]] * u[ky] / u[kx])
                if num == 'mp':
                    S = mp.lu_solve(mp.matrix(M), mp.matrix(rhs))
                    S = [S[r] for r in range(L)]
                else:
                    import numpy as np
                    S = list(np.linalg.solve(np.array(M, dtype=float), np.array(rhs, dtype=float)))
            else:
                S = []
            first = [K[a][a2] / tA] + [K[a][B[k]] * u[k] / tA for k in live]
            assert sum(first) == 1
            h = H(first) + sum(cv(K[a][B[k]] * u[k] / tA) * S[r] for r, k in enumerate(live))
            total += cv(wa * tA) * h
    return total


def path_counts_unique(K, A, B):
    """True, wenn fuer alle a, a2 in A hoechstens ein Weg a -> B* -> a2 (direkter Schritt mitgezaehlt) existiert."""
    nb = len(B)
    adj = lambda x, y: 1 if K[x][y] != 0 else 0
    for a in A:
        cnt = {a2: adj(a, a2) for a2 in A}          # Wege ohne Zwischenzustand (m = 0)
        v = [adj(a, y) for y in B]                    # v_k(y): Wege a -> y_1 .. y_k = y in B, k = 1
        for k in range(1, nb + 2):
            if k == nb + 1:
                # ein Weg mit nb+1 Zustaenden in B wiederholt einen Zustand: Kreis in B auf einer Route
                # von a aus; wegen Irreduzibilitaet erreicht jeder B-Zustand A ueber B -> unendlich viele Wege
                if any(v):
                    return False
                break
            for a2 in A:
                cnt[a2] += sum(v[i] * adj(y, a2) for i, y in enumerate(B))
            v = [sum(v[i] * adj(z, y) for i, z in enumerate(B)) for y in B]
        if any(c > 1 for c in cnt.values()):
            return False
    return True


# ---------------------------------------------------------------- Faktoren
def lumpable(K, blocks):
    for blk in blocks:
        for C in blocks:
            vals = {sum(K[w][c] for c in C) for w in blk}
            if len(vals) > 1:
                return False
    return True


def blocks_of(lab):
    d = {}
    for i, s in enumerate(lab):
        d.setdefault(s, []).append(i)
    return sorted(d.values())


def word_laws(K, lab, start, L):
    """Gesetz von (Y_1..Y_L) unter P_start als dict Wort -> Wahrscheinlichkeit (exakt)."""
    n = len(K)
    cur = {(): {start: Fr(1)}}
    for _ in range(L):
        nxt = {}
        for w, vec in cur.items():
            for x, p in vec.items():
                for y in range(n):
                    if K[x][y]:
                        w2 = w + (lab[y],)
                        d = nxt.setdefault(w2, {})
                        d[y] = d.get(y, 0) + p * K[x][y]
        cur = nxt
    return {w: sum(v.values()) for w, v in cur.items()}


def perspective_factor(K, lab, L=None):
    n = len(K)
    L = L or n
    keys = {}
    for x in range(n):
        law = tuple(sorted(word_laws(K, lab, x, L).items()))
        keys.setdefault((lab[x], law), []).append(x)
    return sorted(keys.values())


def bisimulation(K, lab):
    part = blocks_of(lab)
    while True:
        new = []
        for blk in part:
            sig = {}
            for w in blk:
                key = tuple(sum(K[w][c] for c in C) for C in part)
                sig.setdefault(key, []).append(w)
            new.extend(sig.values())
        new = sorted(sorted(b) for b in new)
        if new == part:
            return part
        part = new


def factor_mi(K, lab, pi, H=Hmp):
    """I(Y1;Y0), I(Y1;X0) unter P_pi."""
    n = len(K)
    jYY, jYX = {}, {}
    for x in range(n):
        for y in range(n):
            p = pi[x] * K[x][y]
            if p:
                jYY[(lab[x], lab[y])] = jYY.get((lab[x], lab[y]), 0) + p
                jYX[(x, lab[y])] = jYX.get((x, lab[y]), 0) + p
    return mi_from_joint(jYY, H), mi_from_joint(jYX, H)
