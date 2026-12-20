# -*- coding: utf-8 -*-
"""Gemeinsame exakte Werkzeuge fuer die Pruefskripte zu ../saetze.md.

Konventionen
- Zustaende sind 0..n-1, ein Kern K ist eine Liste von Zeilen, K[x][y] = P(X_{t+1}=y | X_t=x).
- Wahrscheinlichkeiten exakt als fractions.Fraction.
- Entropien in bit mit mpmath (mp.dps = 50); Nulltests primaer exakt (Bruchrechnung),
  hochgenaue Werte nur zur Kontrolle (Schwelle EPS = 1e-35).
"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import product, combinations
import mpmath as mp

mp.mp.dps = 50
ZERO, ONE, HALF = Fr(0), Fr(1), Fr(1, 2)
EPS = mp.mpf(10) ** (-35)
LOG2 = mp.log(2)


# ---------------------------------------------------------------- lineare Algebra ueber Q
def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def matmul(A, B):
    if not A:
        return []
    m = len(B)
    p = len(B[0]) if m else 0
    return [[sum((A[i][k] * B[k][j] for k in range(m) if A[i][k]), ZERO) for j in range(p)]
            for i in range(len(A))]


def matvec(A, v):
    return [sum((a * b for a, b in zip(row, v) if a), ZERO) for row in A]


def vecmat(v, A):
    if not A:
        return []
    p = len(A[0])
    return [sum((v[k] * A[k][j] for k in range(len(v)) if v[k]), ZERO) for j in range(p)]


def _eliminate(M, n):
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            raise ZeroDivisionError("singulaere Matrix")
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        if pv != 1:
            M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return M


def inv(A):
    n = len(A)
    if n == 0:
        return []
    M = [[Fr(x) for x in A[i]] + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    _eliminate(M, n)
    return [row[n:] for row in M]


def solve(A, b):
    """Loest A x = b exakt (A quadratisch, regulaer)."""
    n = len(A)
    M = [[Fr(x) for x in A[i]] + [Fr(b[i])] for i in range(n)]
    _eliminate(M, n)
    return [M[i][n] for i in range(n)]


def rank(M):
    M = [[Fr(x) for x in row] for row in M]
    if not M or not M[0]:
        return 0
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r + 1, rows):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


class Span:
    """Unterraum von Q^d in reduzierter Stufenform (fuer Abschlussrechnungen)."""

    def __init__(self, d):
        self.d = d
        self.rows = []  # (Pivot, Vektor)

    def reduce(self, v):
        v = list(v)
        for p, b in self.rows:
            if v[p] != 0:
                f = v[p]
                v = [x - f * y for x, y in zip(v, b)]
        return v

    def add(self, v):
        v = self.reduce(v)
        p = next((i for i, x in enumerate(v) if x != 0), None)
        if p is None:
            return False
        pv = v[p]
        v = [x / pv for x in v]
        rows = []
        for q, b in self.rows:
            if b[p] != 0:
                f = b[p]
                b = [x - f * y for x, y in zip(b, v)]
            rows.append((q, b))
        rows.append((p, v))
        self.rows = rows
        return True

    def basis(self):
        return [b for _, b in self.rows]


# ---------------------------------------------------------------- Markov-Grundlagen
def reach(K, s, allowed=None):
    n = len(K)
    seen = {s}
    st = [s]
    while st:
        u = st.pop()
        for v in range(n):
            if K[u][v] != 0 and v not in seen and (allowed is None or v in allowed):
                seen.add(v)
                st.append(v)
    return seen


def is_irreducible(K):
    n = len(K)
    return all(len(reach(K, s)) == n for s in range(n))


def is_stochastic(K):
    return all(min(r) >= 0 and sum(r) == 1 for r in K)


def stationary(K):
    n = len(K)
    A = [[K[j][i] - (ONE if i == j else ZERO) for j in range(n)] for i in range(n)]
    A[-1] = [ONE] * n
    b = [ZERO] * (n - 1) + [ONE]
    return solve(A, b)


def half_rows(n):
    rows = []
    for i in range(n):
        r = [ZERO] * n
        r[i] = ONE
        rows.append(tuple(r))
    for i, j in combinations(range(n), 2):
        r = [ZERO] * n
        r[i] = HALF
        r[j] = HALF
        rows.append(tuple(r))
    return rows


def half_kernels(n):
    """Alle irreduziblen Kerne auf n Zustaenden mit Eintraegen in {0, 1/2, 1}."""
    rows = half_rows(n)
    for ks in product(rows, repeat=n):
        K = [list(r) for r in ks]
        if is_irreducible(K):
            yield K


def random_kernel(rng, n, maxw=5, pzero=0.35):
    """Zufaelliger irreduzibler rationaler Kern (Gewichte 0..maxw, normiert)."""
    while True:
        K = []
        for _ in range(n):
            w = [0 if rng.random() < pzero else rng.randint(1, maxw) for _ in range(n)]
            if sum(w) == 0:
                w[rng.randrange(n)] = 1
            s = sum(w)
            K.append([Fr(x, s) for x in w])
        if is_irreducible(K):
            return K


# ---------------------------------------------------------------- Entropie (bit)
@lru_cache(maxsize=None)
def plogp(p):
    """-p log2 p fuer einen Bruch p."""
    if p == 0:
        return mp.mpf(0)
    q = mp.mpf(p.numerator) / p.denominator
    return -q * mp.log(q) / LOG2


def to_mpf(p):
    return mp.mpf(p.numerator) / p.denominator


def H(ps):
    return mp.fsum(plogp(Fr(p)) for p in ps)


def entropy_rate(K, pi=None):
    if pi is None:
        pi = stationary(K)
    return mp.fsum(to_mpf(pi[x]) * H(K[x]) for x in range(len(K)))


def marg(J, idx):
    out = {}
    for k, p in J.items():
        kk = tuple(k[i] for i in idx)
        out[kk] = out.get(kk, ZERO) + p
    return out


def Hj(J, idx):
    return H(marg(J, idx).values()) if idx else mp.mpf(0)


def MI(J, a, b):
    return Hj(J, a) + Hj(J, b) - Hj(J, a + b)


def CMI(J, a, b, c):
    return Hj(J, a + c) + Hj(J, b + c) - Hj(J, a + b + c) - Hj(J, c)


def cond_indep(J, a, b, c=()):
    """Exakter Test: X_a unabhaengig von X_b gegeben X_c (gemeinsame Verteilung J)."""
    pabc = marg(J, a + b + c)
    pac = marg(J, a + c)
    pbc = marg(J, b + c)
    pc = marg(J, c)
    la, lb = len(a), len(b)
    bya, byb = {}, {}
    for k, p in pac.items():
        if p:
            bya.setdefault(k[la:], []).append((k[:la], p))
    for k, p in pbc.items():
        if p:
            byb.setdefault(k[lb:], []).append((k[:lb], p))
    for cc, z in pc.items():
        if z == 0:
            continue
        for xa, pa in bya.get(cc, []):
            for xb, pb in byb.get(cc, []):
                if pabc.get(xa + xb + cc, ZERO) * z != pa * pb:
                    return False
    return True


def capacity(W, iters=20000, tol=mp.mpf(10) ** (-25)):
    """Kapazitaet (bit) eines Kanals mit Zeilen W (Blahut-Arimoto); gibt (untere, obere) Schranke."""
    rows = [[to_mpf(Fr(x)) for x in r] for r in W]
    m = len(rows)
    if m <= 1 or all(r == rows[0] for r in rows):
        return mp.mpf(0), mp.mpf(0)
    k = len(rows[0])
    p = [mp.mpf(1) / m] * m
    lo = hi = None
    for _ in range(iters):
        q = [mp.fsum(p[i] * rows[i][j] for i in range(m)) for j in range(k)]
        D = [mp.fsum(rows[i][j] * mp.log(rows[i][j] / q[j]) for j in range(k) if rows[i][j] > 0)
             for i in range(m)]
        c = [mp.e ** d for d in D]
        Z = mp.fsum(p[i] * c[i] for i in range(m))
        lo, hi = mp.log(Z) / LOG2, max(D) / LOG2
        if hi - lo < tol:
            break
        p = [p[i] * c[i] / Z for i in range(m)]
    return lo, hi


# ---------------------------------------------------------------- Partitionen, Faktoren
def set_partitions(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    first = elems[0]
    for smaller in set_partitions(elems[1:]):
        for i in range(len(smaller)):
            yield smaller[:i] + [[first] + smaller[i]] + smaller[i + 1:]
        yield [[first]] + smaller


def canon(blocks):
    return tuple(sorted(tuple(sorted(b)) for b in blocks))


def labels_of(blocks, n):
    lab = [None] * n
    for b, bl in enumerate(blocks):
        for w in bl:
            lab[w] = b
    return lab


def blocks_of(labels):
    d = {}
    for w, s in enumerate(labels):
        d.setdefault(s, []).append(w)
    return canon(d.values())


def finer_eq(P, Q):
    """P feiner oder gleich Q (jeder Block von P liegt in einem Block von Q)."""
    return all(any(set(b) <= set(c) for c in Q) for b in P)


def mass(K, x, block):
    return sum((K[x][y] for y in block), ZERO)


def is_lumpable(K, blocks):
    for bl in blocks:
        for tg in blocks:
            v0 = mass(K, bl[0], tg)
            if any(mass(K, x, tg) != v0 for x in bl[1:]):
                return False
    return True


def bisimulation(K, blocks):
    """Groebste lumpbare Verfeinerung (Partitionsverfeinerung, Larsen-Skou)."""
    part = [list(b) for b in blocks]
    while True:
        new = []
        for bl in part:
            sig = {}
            for x in bl:
                sig.setdefault(tuple(mass(K, x, tg) for tg in part), []).append(x)
            new.extend(sig.values())
        if len(new) == len(part):
            return canon(new)
        part = new


def future_span(K, labels):
    """Spann der Vektoren K D_{s1} K D_{s2} ... K D_{sm} 1 (m >= 0)."""
    n = len(K)
    nl = max(labels) + 1
    S = Span(n)
    queue = [[ONE] * n]
    while queue:
        v = queue.pop()
        if S.add(v):
            for s in range(nl):
                queue.append(matvec(K, [v[w] if labels[w] == s else ZERO for w in range(n)]))
    return S.basis()


def perspective_factor(K, labels):
    """Pi_S: w ~ w' gdw. gleiches Etikett und gleiches Gesetz von (Y_1, Y_2, ...) unter P_w."""
    W = future_span(K, labels)
    cls = {}
    for w in range(len(K)):
        cls.setdefault((labels[w],) + tuple(b[w] for b in W), []).append(w)
    return canon(cls.values())


def factor_law(K, labels, start, m):
    """Gesetz von (Y_1..Y_m) unter P_start, direkt durch Vorwaertsrechnung (dict Wort -> P)."""
    n = len(K)
    cur = {(): {start: ONE}}
    for _ in range(m):
        nxt = {}
        for word, dist in cur.items():
            for x, px in dist.items():
                for y in range(n):
                    if K[x][y]:
                        d = nxt.setdefault(word + (labels[y],), {})
                        d[y] = d.get(y, ZERO) + px * K[x][y]
        cur = nxt
    return {w: sum(d.values(), ZERO) for w, d in cur.items()}


def factor_joint(K, labels, pi=None):
    """Gemeinsame Verteilung (Y_0, X_0, Y_1) unter pi."""
    n = len(K)
    if pi is None:
        pi = stationary(K)
    nl = max(labels) + 1
    J = {}
    for x in range(n):
        for s in range(nl):
            m = sum((K[x][y] for y in range(n) if labels[y] == s), ZERO)
            if m and pi[x]:
                J[(labels[x], x, s)] = pi[x] * m
    return J


def factor_joint_n(K, labels, nsteps, pi=None):
    """Gemeinsame Verteilung (Y_0, X_0, Y_1, ..., Y_n) unter pi."""
    n = len(K)
    if pi is None:
        pi = stationary(K)
    J = {}
    for x in range(n):
        if not pi[x]:
            continue
        for word, p in factor_law(K, labels, x, nsteps).items():
            J[(labels[x], x) + word] = pi[x] * p
    return J


def eigenanteil_factor(K, labels, pi=None):
    """(I(Y1;Y0), I(Y1;X0), I(Y1;X0|Y0)) unter pi, in bit."""
    J = factor_joint(K, labels, pi)
    return MI(J, (2,), (0,)), MI(J, (2,), (1,)), CMI(J, (2,), (1,), (0,))


# ---------------------------------------------------------------- Fenster
def complement(n, A):
    s = set(A)
    return [x for x in range(n) if x not in s]


def hitting(K, A):
    """B, Green-Matrix G = (I-K_BB)^{-1}, Treffmatrix H (Zeilen B, Spalten A)."""
    n = len(K)
    A = list(A)
    B = complement(n, A)
    KBB = [[K[x][y] for y in B] for x in B]
    KBA = [[K[x][a] for a in A] for x in B]
    G = inv([[(ONE if i == j else ZERO) - KBB[i][j] for j in range(len(B))] for i in range(len(B))])
    return B, G, matmul(G, KBA)


def trace_kernel(K, A):
    A = list(A)
    B, G, Hm = hitting(K, A)
    return [[K[a][a2] + sum((K[a][x] * Hm[i][j] for i, x in enumerate(B)), ZERO)
             for j, a2 in enumerate(A)] for a in A]


def window_closed(K, A):
    """Fenster A abgeschottet: alle Treffverteilungen h_x (x in B) gleich."""
    B, G, Hm = hitting(K, A)
    return len({tuple(r) for r in Hm}) == 1


def perspective_window(K, A):
    """Pi_A: Einzelzustaende auf A, Klassen gleicher h_x auf B."""
    A = list(A)
    B, G, Hm = hitting(K, A)
    cls = {}
    for i, x in enumerate(B):
        cls.setdefault(tuple(Hm[i]), []).append(x)
    return canon([[a] for a in A] + list(cls.values()))


def doors(K, A):
    """Tuer-Zeilen q_x = K(x,.)|_A / K(x,A) fuer x in B mit K(x,A) > 0."""
    A = list(A)
    out = {}
    for x in complement(len(K), A):
        m = mass(K, x, A)
        if m:
            out[x] = tuple(K[x][a] / m for a in A)
    return out


def last_state_sets(K, A):
    """L(a): moegliche letzte Exkursionszustaende nach Austritt aus a (Traeger)."""
    A = list(A)
    B = complement(len(K), A)
    Bs = set(B)
    res = {}
    for a in A:
        start = [y for y in B if K[a][y] != 0]
        seen = set(start)
        st = list(start)
        while st:
            u = st.pop()
            for v in B:
                if K[u][v] != 0 and v not in seen:
                    seen.add(v)
                    st.append(v)
        res[a] = {x for x in seen if any(K[x][b] != 0 for b in A)}
    return res


def trace_joint(K, A, pi=None):
    """Stationaeres Spurmass: gemeinsame Verteilung (Z0, N, L, Z1); L = letzter Exkursionszustand (-1 bei N=0)."""
    A = list(A)
    if pi is None:
        pi = stationary(K)
    B, G, Hm = hitting(K, A)
    piA = sum((pi[a] for a in A), ZERO)
    J = {}
    for a in A:
        pa = pi[a] / piA
        for a2 in A:
            if K[a][a2]:
                J[(a, 0, -1, a2)] = pa * K[a][a2]
        w = vecmat([K[a][y] for y in B], G)
        for i, x in enumerate(B):
            if w[i] == 0:
                continue
            for a2 in A:
                if K[x][a2]:
                    J[(a, 1, x, a2)] = pa * w[i] * K[x][a2]
    return J


def do_joint(K, A, pi=None):
    """Eingriffsmass: bei Austritt wird die Welt in X ~ pi_B versetzt, unabhaengig von Z0."""
    A = list(A)
    if pi is None:
        pi = stationary(K)
    B, G, Hm = hitting(K, A)
    piA = sum((pi[a] for a in A), ZERO)
    piB = 1 - piA
    J = {}
    for a in A:
        pa = pi[a] / piA
        for a2 in A:
            if K[a][a2]:
                J[(a, 0, -1, a2)] = pa * K[a][a2]
        kaB = mass(K, a, B)
        if kaB == 0:
            continue
        for i, x in enumerate(B):
            for j, a2 in enumerate(A):
                if Hm[i][j]:
                    J[(a, 1, x, a2)] = pa * kaB * (pi[x] / piB) * Hm[i][j]
    return J


def hit_joint(K, A, pi=None):
    """(X, Eintritt) mit X ~ pi_B, Eintritt ~ h_X  (Delta(A) = I darauf)."""
    A = list(A)
    if pi is None:
        pi = stationary(K)
    B, G, Hm = hitting(K, A)
    piB = sum((pi[x] for x in B), ZERO)
    return {(x, a2): (pi[x] / piB) * Hm[i][j] for i, x in enumerate(B) for j, a2 in enumerate(A) if Hm[i][j]}


def door_joint(K, A, pi=None):
    """(X_t, X_{t+1}) gegeben X_t in B, X_{t+1} in A unter pi  (D(A) = I darauf)."""
    A = list(A)
    if pi is None:
        pi = stationary(K)
    B = complement(len(K), A)
    tot = sum((pi[x] * K[x][a] for x in B for a in A), ZERO)
    return {(x, a): pi[x] * K[x][a] / tot for x in B for a in A if K[x][a] and pi[x]}


def window_measures(K, A, pi=None):
    """Alle Fenster-Groessen (bit) in einem dict."""
    if pi is None:
        pi = stationary(K)
    J = trace_joint(K, A, pi)
    Jd = do_joint(K, A, pi)
    out = {}
    out['h_T'] = Hj(J, (0, 3)) - Hj(J, (0,))
    out['I_ob'] = CMI(J, (3,), (1,), (0,))           # I(Z1; N | Z0)
    out['I_was'] = CMI(J, (3,), (2,), (0, 1))         # I(Z1; E | Z0, N) = I(Z1; L | Z0, N)
    out['H_tuer'] = Hj(J, (0, 1, 2, 3)) - Hj(J, (0, 1, 2))  # H(Z1 | Z0, N, L)
    num = MI(J, (3,), (0, 1))
    den = MI(J, (3,), (0, 1, 2))
    out['e_hat'] = (num / den) if den > EPS else None
    numd = MI(Jd, (3,), (0, 1))
    dend = MI(Jd, (3,), (0, 1, 2))
    out['e_do'] = (numd / dend) if dend > EPS else None
    out['Delta'] = MI(hit_joint(K, A, pi), (0,), (1,))
    out['D'] = MI(door_joint(K, A, pi), (0,), (1,))
    out['obs_exact'] = cond_indep(J, (3,), (2,), (0, 1))
    out['do_exact'] = cond_indep(Jd, (3,), (2,), (0, 1))
    return out


# ---------------------------------------------------------------- Spurprozesse (exakte Pfadrechnung)
def joint_trace_prob(K, windows, targets, start):
    """P_start(die ersten len(targets[i]) Besuche in windows[i] ergeben targets[i], fuer alle i).

    windows: Liste paarweise disjunkter Zustandsmengen; targets: Liste von Tupeln.
    Gezaehlt werden Besuche ab Zeit 0 (der Startzustand zaehlt mit).
    Exakt durch Loesen eines linearen Gleichungssystems ueber (Zustand, Zaehlerstaende).
    """
    n = len(K)
    win_of = {}
    for i, W in enumerate(windows):
        for x in W:
            win_of[x] = i
    lens = [len(t) for t in targets]
    counts = list(product(*[range(L + 1) for L in lens]))
    complete = tuple(lens)
    idx = {}
    for c in counts:
        if c == complete:
            continue
        for x in range(n):
            idx[(x, c)] = len(idx)
    N = len(idx)
    if N == 0:
        return ONE
    # g(x,c) = Erfolgswahrscheinlichkeit, wenn gerade x betreten wird (noch nicht verbucht), Zaehler c.
    A = [[ZERO] * N for _ in range(N)]
    b = [ZERO] * N

    def coeffs(x, c):
        """Liefert (Faktor fuer Fortsetzung, neues c) oder None bei Misserfolg / 'done'."""
        i = win_of.get(x)
        if i is not None and c[i] < lens[i]:
            if x != targets[i][c[i]]:
                return None
            c2 = list(c)
            c2[i] += 1
            c2 = tuple(c2)
            if c2 == complete:
                return 'done'
            return c2
        return c

    for (x, c), r in idx.items():
        A[r][r] += ONE
        res = coeffs(x, c)
        if res is None:
            continue
        if res == 'done':
            b[r] += ONE
            continue
        for y in range(n):
            if K[x][y]:
                A[r][idx[(y, res)]] -= K[x][y]
    sol = solve(A, b)
    return sol[idx[(start, tuple(0 for _ in lens))]]


def handover_prob(K, blocks, start, targets):
    """P_start(die ersten len(targets) Fensterwechsel fuehren nacheinander in targets[0], targets[1], ...)."""
    n = len(K)
    bl = labels_of(blocks, n)
    m = len(targets)
    g_next = [ONE] * n
    for k in range(m - 1, -1, -1):
        # g_k(x) = sum_y K(x,y) [bl(y)==bl(x)] g_k(y) + sum_y K(x,y) [bl(y)!=bl(x), bl(y)==targets[k]] g_{k+1}(y)
        A = [[(ONE if i == j else ZERO) - (K[i][j] if bl[i] == bl[j] else ZERO) for j in range(n)]
             for i in range(n)]
        rhs = [sum((K[i][j] * g_next[j] for j in range(n) if bl[j] != bl[i] and bl[j] == targets[k]), ZERO)
               for i in range(n)]
        g_next = solve(A, rhs)
    return g_next[start]


# ---------------------------------------------------------------- Ausgabe
class Out:
    def __init__(self, path):
        self.path = path
        self.lines = []

    def __call__(self, *args):
        s = " ".join(str(a) for a in args)
        print(s)
        self.lines.append(s)

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")


def fstr(x, k=12):
    """mpf/Fraction kompakt formatieren."""
    if x is None:
        return "None"
    if isinstance(x, Fr):
        return str(x)
    return mp.nstr(x, k)
