# -*- coding: utf-8 -*-
"""Werkzeuge fuer die Pruefskripte zu ../saetze.md (Klausel 4, Selbstbild).

Baut auf lib.py auf; lib.py ist eine unveraenderte Kopie von lab/experiments/boundary_criterion/proofs/checks/lib.py
(SHA-256 02601f57...). Konventionen wie dort:
- Zustaende 0..n-1, K[x][y] = P(X_{t+1}=y | X_t=x), Wahrscheinlichkeiten exakt als Brueche.
- Entropien in bit mit mpmath (50 Stellen); Nulltests und Funktionstests exakt,
  Ungleichungen zwischen Entropien mit Toleranz TOL = 1e-30.
- Ein Faktor ist eine Etikettenliste labels (labels[x] = sigma(x) in 0..|Sigma|-1).
"""
from lib import *

TOL = mp.mpf(10) ** (-30)


# ---------------------------------------------------------------- Grundlagen
def matpow(K, k):
    R = eye(len(K))
    for _ in range(k):
        R = matmul(R, K)
    return R


def nlabels(labels):
    return max(labels) + 1


def ratio(a, b):
    return (a / b) if b > EPS else None


def h2(p):
    """Binaere Entropie (bit) eines Bruchs."""
    return H([Fr(p), 1 - Fr(p)])


def label_dist(pi, labels):
    d = {}
    for x, p in enumerate(pi):
        d[labels[x]] = d.get(labels[x], ZERO) + p
    return d


def HX_given_Y(pi, labels):
    """H(X|Y) = H(pi) - H(sigma_* pi) unter pi."""
    return H(pi) - H(label_dist(pi, labels).values())


def label_mass_row(K, x, labels, nl):
    m = [ZERO] * nl
    for z, p in enumerate(K[x]):
        if p:
            m[labels[z]] += p
    return m


def is_function_of(J, src, dst):
    """Exakt: die Komponenten dst sind fast sicher eine Funktion der Komponenten src."""
    seen = {}
    for k, p in J.items():
        if not p:
            continue
        a = tuple(k[i] for i in src)
        b = tuple(k[i] for i in dst)
        if seen.setdefault(a, b) != b:
            return False
    return True


def rows_const_on_fibers(K, labels):
    """K(w,.) = K(w',.) fuer alle w, w' derselben Faser (Partition von sigma feiner als die Zeilenpartition)."""
    rep = {}
    for x, row in enumerate(K):
        r = tuple(row)
        if rep.setdefault(labels[x], r) != r:
            return False
    return True


def row_partition(K):
    """Zeilenpartition C(K): w ~ w' gdw. K(w,.) = K(w',.) (kausale Zustaende des Ganzen)."""
    ids = {}
    return blocks_of([ids.setdefault(tuple(row), len(ids)) for row in K])


def return_words_acyclic(K, A, a):
    """Alle Rueckkehrwoerter (E_0, Z_1) ab a in A, falls der von B induzierte Teilgraph kreisfrei ist.
    Rueckgabe: dict {(Exkursion als Tupel, Z_1): Wahrscheinlichkeit} (exakt)."""
    Aset = set(A)
    res = {}
    stack = [((), a, ONE)]
    while stack:
        path, x, p = stack.pop()
        for y in range(len(K)):
            q = K[x][y]
            if not q:
                continue
            if y in Aset:
                key = (path, y)
                res[key] = res.get(key, ZERO) + p * q
            else:
                if y in path:
                    raise ValueError("Kreis in B")
                stack.append((path + (y,), y, p * q))
    return res


def b_acyclic(K, A):
    """Ist der von B = Omega \\ A induzierte Traegergraph kreisfrei?"""
    B = complement(len(K), A)
    Bs = set(B)
    color = {}

    def dfs(u):
        color[u] = 1
        for v in B:
            if K[u][v] != 0:
                if color.get(v) == 1:
                    return False
                if color.get(v) is None and not dfs(v):
                    return False
        color[u] = 2
        return True

    return all(color.get(u) == 2 or (color.get(u) is None and dfs(u)) for u in B)


def all_partitions(n, kmin=1, kmax=None):
    kmax = n if kmax is None else kmax
    return [canon(P) for P in set_partitions(range(n)) if kmin <= len(P) <= kmax]


# ---------------------------------------------------------------- Zustandsbilder
def lag_joint(K, labels, pi, lag, P=None):
    """Gemeinsame Verteilung (Y_t, X_t, Y_{t+lag}) unter pi, lag ganzzahlig. dict {(y_t, x_t, y_s): p}.
    P: optional vorab berechnete Potenz K^|lag|."""
    n = len(K)
    if P is None:
        P = matpow(K, abs(lag))
    J = {}
    if lag >= 0:
        for x in range(n):
            if not pi[x]:
                continue
            for z in range(n):
                p = pi[x] * P[x][z]
                if p:
                    key = (labels[x], x, labels[z])
                    J[key] = J.get(key, ZERO) + p
    else:
        for z in range(n):          # z = X_{t+lag}, x = X_t
            if not pi[z]:
                continue
            for x in range(n):
                p = pi[z] * P[z][x]
                if p:
                    key = (labels[x], x, labels[z])
                    J[key] = J.get(key, ZERO) + p
    return J


# ---------------------------------------------------------------- Vorhersagebilder
def pred_joint(K, labels, pi):
    """(Y_0, X_0, Y_1, X_1) unter pi."""
    n = len(K)
    J = {}
    for x in range(n):
        if not pi[x]:
            continue
        for z in range(n):
            if K[x][z]:
                J[(labels[x], x, labels[z], z)] = pi[x] * K[x][z]
    return J


def pred_measures(K, labels, pi=None):
    """Alle Ein-Schritt-Groessen zu Klausel 2 und 4 (bit) samt exakter Nulltests."""
    if pi is None:
        pi = stationary(K)
    J = pred_joint(K, labels, pi)
    m = {}
    m['HX'] = Hj(J, (1,))
    m['HY'] = Hj(J, (0,))
    m['HXgY'] = m['HX'] - m['HY']                     # H(X|Y): Verlust des Zustandsbilds
    m['h'] = Hj(J, (1, 3)) - Hj(J, (1,))              # Entropierate h(K)
    m['I_X1X0'] = MI(J, (3,), (1,))
    m['I_X1Y0'] = MI(J, (3,), (0,))
    m['q'] = ratio(m['I_X1Y0'], m['I_X1X0'])          # Bildguete des Ganzen
    m['Lpred'] = CMI(J, (3,), (1,), (0,))             # I(X1;X0|Y0): Verlust des Vorhersagebilds
    m['inflow'] = CMI(J, (2,), (1,), (0,))            # I(Y1;X0|Y0): Zufluss
    m['rest'] = CMI(J, (3,), (1,), (0, 2))            # I(X1;X0|Y0,Y1)
    m['I_Y1X0'] = MI(J, (2,), (1,))
    m['I_Y1Y0'] = MI(J, (2,), (0,))
    m['e'] = ratio(m['I_Y1Y0'], m['I_Y1X0'])          # Eigenanteil
    m['Lpred_zero'] = cond_indep(J, (3,), (1,), (0,))
    m['inflow_zero'] = cond_indep(J, (2,), (1,), (0,))
    m['q_zero'] = cond_indep(J, (3,), (0,))           # Y0 unabhaengig von X1
    m['Iown_zero'] = cond_indep(J, (2,), (0,))        # Y0 unabhaengig von Y1
    m['rest_zero'] = cond_indep(J, (3,), (1,), (0, 2))
    m['X0_fn_X1Y0'] = is_function_of(J, (3, 0), (1,))  # Gleichheitsfall L_pred = H(X|Y)
    return m


# ---------------------------------------------------------------- Mehrschrittgroessen
def hist_state(K, labels, pi, m):
    """{((y_0..y_m), x_m): p} unter pi."""
    n = len(K)
    cur = {}
    for x in range(n):
        if pi[x]:
            cur[((labels[x],), x)] = pi[x]
    for _ in range(m):
        nxt = {}
        for (hst, x), p in cur.items():
            for z in range(n):
                if K[x][z]:
                    key = (hst + (labels[z],), z)
                    nxt[key] = nxt.get(key, ZERO) + p * K[x][z]
        cur = nxt
    return cur


def directed_terms(K, labels, pi, k):
    """[I(Y_j; X_{j-1} | Y_{0:j-1}) fuer j = 1..k] unter pi (gerichtete Information, Markov-Form)."""
    nl = nlabels(labels)
    out = []
    for j in range(1, k + 1):
        HS = hist_state(K, labels, pi, j - 1)
        J = {}
        for (hst, x), p in HS.items():
            for s, ms in enumerate(label_mass_row(K, x, labels, nl)):
                if ms:
                    J[(hst, x, s)] = p * ms
        out.append(CMI(J, (2,), (1,), (0,)))
    return out


# ---------------------------------------------------------------- Produktraeume
def product_kernel(dims, step):
    """Kern auf prod(range(d) for d in dims); step(s) -> dict {t: Bruch}."""
    states = list(product(*[range(d) for d in dims]))
    idx = {s: i for i, s in enumerate(states)}
    K = [[ZERO] * len(states) for _ in states]
    for s in states:
        for t, p in step(s).items():
            if p:
                K[idx[s]][idx[t]] += p
    assert is_stochastic(K), "kein stochastischer Kern"
    return K, states


def coord_labels(states, coords):
    vals = {}
    return [vals.setdefault(tuple(s[i] for i in coords), len(vals)) for s in states]


def bern(p, bit=1):
    """Verteilung eines Bits: P(bit) = p, P(1-bit) = 1-p, als dict."""
    p = Fr(p)
    return {bit: p, 1 - bit: 1 - p}


def e_product_reference(K, labS, labE, pi):
    """Eigenanteil mit Produktreferenz: (Y_0, E_0) ~ pi_Y x pi_E unabhaengig, X_0 = (Y_0, E_0).
    Verlangt Produktstruktur: (labS, labE) bijektiv auf die Zustaende.
    Rueckgabe: (e_perp, I(Y1;Y0), I(Y1;Y0,E0), I(Y1;E0|Y0))."""
    n = len(K)
    idx = {(labS[i], labE[i]): i for i in range(n)}
    assert len(idx) == n == nlabels(labS) * nlabels(labE), "keine Produktstruktur"
    pY, pE = label_dist(pi, labS), label_dist(pi, labE)
    nl = nlabels(labS)
    J = {}
    for (y, e), i in idx.items():
        w = pY[y] * pE[e]
        for s, ms in enumerate(label_mass_row(K, i, labS, nl)):
            if ms and w:
                J[(y, e, s)] = J.get((y, e, s), ZERO) + w * ms
    I_self = MI(J, (2,), (0,))
    I_all = MI(J, (2,), (0, 1))
    return ratio(I_self, I_all), I_self, I_all, CMI(J, (2,), (1,), (0,))


def marginal_rows(K, labels):
    """Fuer einen abgeschotteten Faktor: Randkern Kbar(s, s'); sonst None."""
    nl = nlabels(labels)
    Kb = {}
    for x in range(len(K)):
        r = tuple(label_mass_row(K, x, labels, nl))
        if Kb.setdefault(labels[x], r) != r:
            return None
    return [list(Kb[s]) for s in range(nl)]


# ---------------------------------------------------------------- Fenster
def p_out(K, A, pi):
    A = list(A)
    B = complement(len(K), A)
    piA = sum((pi[a] for a in A), ZERO)
    return sum((pi[a] / piA * mass(K, a, B) for a in A), ZERO)


def window_extra(K, A, pi=None):
    """Zusatzgroessen fuer Klausel 4 am Fenster (bit)."""
    if pi is None:
        pi = stationary(K)
    A = list(A)
    J = trace_joint(K, A, pi)          # (Z0, N0, L0, Z1) stationaer
    Jd = do_joint(K, A, pi)            # (Z0, N0, X, Z1) unter Eingriff
    piA = sum((pi[a] for a in A), ZERO)
    d = {}
    d['piA'] = piA
    d['hK'] = entropy_rate(K, pi)
    d['hT'] = Hj(J, (0, 3)) - Hj(J, (0,))           # H(Z1|Z0)
    d['H_Z0_gZ1'] = Hj(J, (0, 3)) - Hj(J, (3,))     # H(Z0|Z1)
    d['F_A'] = d['hK'] / to_mpf(piA) - d['hT']       # aus der Vergessens-Identitaet
    d['pout'] = p_out(K, A, pi)
    d['inflow_do'] = CMI(Jd, (3,), (2,), (0, 1))    # I^do(Z1; X | Z0, N0)
    d['I_do_all'] = MI(Jd, (3,), (0, 1, 2))
    d['I_do_own'] = MI(Jd, (3,), (0, 1))
    d['e_do'] = ratio(d['I_do_own'], d['I_do_all'])
    d['H_X_gZ'] = Hj(Jd, (0, 1, 2, 3)) - Hj(Jd, (0, 1, 3))   # H(X | Z0, N0, Z1) unter Eingriff
    return d
