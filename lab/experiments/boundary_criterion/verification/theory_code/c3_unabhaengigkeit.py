"""Pruefer, 15.12.2026. Satz 6 der Notiz (= 4.4): Unabhaengigkeit der Spuren disjunkter, je abgeschotteter Fenster.
Exaktes gemeinsames Gesetz der Spurpraefixe ueber ein absorbierendes Gleichungssystem auf (Zustand, Fortschritt),
ohne Tuerformel und ohne Spurkern. Pruefung unter jedem Eingriff do(X_0 = w), auch mit Rest R und Start in R;
Gegenbeispielsuche unter pi, bei nur 'gegeneinander' abgeschotteten Fenstern und bei einem offenen Fenster."""
import sys, time, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plib import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c3_unabhaengigkeit.txt')
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    lines.append(s)


def trace_prefix_joint(K, windows, lengths, start):
    """Exaktes gemeinsames Gesetz von (Z^(i)_0 .. Z^(i)_{lengths[i]-1})_i unter P_start."""
    n = len(K)
    r = len(windows)
    win_of = {a: i for i, A in enumerate(windows) for a in A}

    def adv(p, x):
        i = win_of.get(x)
        if i is None or len(p[i]) >= lengths[i]:
            return None
        return p[:i] + (p[i] + (x,),) + p[i + 1:]

    def full(p):
        return all(len(p[i]) >= lengths[i] for i in range(r))

    memo = {}

    def f(p):
        if p in memo:
            return memo[p]
        if full(p):
            res = [{p: Fr(1)} for _ in range(n)]
            memo[p] = res
            return res
        Nset = [x for x in range(n) if adv(p, x) is None]
        idx = {x: k for k, x in enumerate(Nset)}
        c = []
        for x in range(n):
            d = {}
            for y in range(n):
                if K[x][y] == 0 or y in idx:
                    continue
                for o, v in f(adv(p, y))[y].items():
                    d[o] = d.get(o, 0) + K[x][y] * v
            c.append(d)
        outs = sorted(set(o for d in c for o in d))
        m = len(Nset)
        g = []
        if m:
            Am = [[Fr(int(i == j)) - K[Nset[i]][Nset[j]] for j in range(m)] for i in range(m)]
            Bm = [[c[x].get(o, Fr(0)) for o in outs] for x in Nset]
            g = solve(Am, Bm)
        res = []
        for x in range(n):
            vec = dict(c[x])
            for j, y in enumerate(Nset):
                if K[x][y]:
                    for k, o in enumerate(outs):
                        if g[j][k]:
                            vec[o] = vec.get(o, 0) + K[x][y] * g[j][k]
            res.append(vec)
        memo[p] = res
        return res

    p0 = tuple(((start,) if start in windows[i] else ()) for i in range(r))
    return f(p0)[start]


def marginals(joint, r):
    ms = [dict() for _ in range(r)]
    for o, v in joint.items():
        for i in range(r):
            ms[i][o[i]] = ms[i].get(o[i], 0) + v
    return ms


def factorizes(joint, r):
    ms = marginals(joint, r)
    keys = [list(m.keys()) for m in ms]
    for combo in product(*keys):
        pr = Fr(1)
        for i in range(r):
            pr *= ms[i][combo[i]]
        if joint.get(tuple(combo), Fr(0)) != pr:
            return False
    return True


def claimed_marginal(K, A, L, start):
    """Markov-Kette mit Spurkern T_A, Start in w (falls w in A) sonst in der Trefferverteilung h_w."""
    B, G, Hm, T = window(K, A)
    if start in A:
        init = {start: Fr(1)}
    else:
        row = Hm[B.index(start)]
        init = {a: row[j] for j, a in enumerate(A) if row[j]}
    law = {(a,): p for a, p in init.items()}
    for _ in range(L - 1):
        nl = {}
        for w, p in law.items():
            i = A.index(w[-1])
            for j, a in enumerate(A):
                if T[i][j]:
                    nl[w + (a,)] = nl.get(w + (a,), 0) + p * T[i][j]
        law = nl
    return law


def rand_closed_kernel(sizes, nR, rng, pzero=0.3):
    n = sum(sizes) + nR
    windows, k = [], 0
    for s in sizes:
        windows.append(list(range(k, k + s)))
        k += s
    R = list(range(k, n))
    win_of = {a: i for i, A in enumerate(windows) for a in A}
    while True:
        doors = []
        for A in windows:
            while True:
                w = [0 if rng.random() < 0.2 else rng.randint(1, 4) for _ in A]
                if sum(w):
                    break
            doors.append([Fr(v, sum(w)) for v in w])
        K = [[Fr(0)] * n for _ in range(n)]
        for z in range(n):
            own = win_of.get(z)
            targets = []
            if own is not None:
                targets += [('s', a) for a in windows[own]]
            targets += [('w', j) for j in range(len(windows)) if j != own]
            targets += [('s', y) for y in R]
            while True:
                w = [0 if rng.random() < pzero else rng.randint(1, 5) for _ in targets]
                if sum(w):
                    break
            s = sum(w)
            for (kind, t), wt in zip(targets, w):
                mass = Fr(wt, s)
                if kind == 's':
                    K[z][t] += mass
                else:
                    for a, ra in zip(windows[t], doors[t]):
                        K[z][a] += mass * ra
        if is_irreducible(K):
            return K, windows, R


t0 = time.time()
rng = random.Random(4711)
configs = [((2, 2), 0), ((2, 2), 1), ((2, 2), 2), ((2, 2), 3), ((2, 3), 1), ((3, 2), 2), ((2, 2, 2), 0), ((2, 2, 2), 1)]
tot = dict(kernels=0, starts=0, closed_ok=0, indep_viol=0, marg_viol=0, R_open=0, pi_dependent=0)
for sizes, nR in configs:
    for rep in range(6):
        K, windows, R = rand_closed_kernel(sizes, nR, rng)
        n = len(K)
        closed = all(window_closed(window(K, A)[2]) for A in windows)
        tot['closed_ok'] += closed
        if len(R) >= 2:
            tot['R_open'] += not window_closed(window(K, R)[2])
        lengths = [3 if len(A) == 2 else 2 for A in windows] if len(windows) == 2 else [2] * len(windows)
        pi = stationary(K)
        joint_pi = {}
        for w in range(n):
            J = trace_prefix_joint(K, windows, lengths, w)
            assert sum(J.values()) == 1
            tot['starts'] += 1
            tot['indep_viol'] += not factorizes(J, len(windows))
            ms = marginals(J, len(windows))
            for i, A in enumerate(windows):
                cm = claimed_marginal(K, A, lengths[i], w)
                if {k: v for k, v in ms[i].items() if v} != {k: v for k, v in cm.items() if v}:
                    tot['marg_viol'] += 1
            for o, v in J.items():
                joint_pi[o] = joint_pi.get(o, 0) + pi[w] * v
        tot['pi_dependent'] += not factorizes(joint_pi, len(windows))
        tot['kernels'] += 1
out(f"Zufallskerne mit je abgeschotteten disjunkten Fenstern (Konfigurationen {configs}, je 6 Kerne): {tot}  ({time.time()-t0:.1f} s)")
out("  (indep_viol: Starts, unter denen das gemeinsame Gesetz NICHT faktorisiert; marg_viol: Rand != Markov(T_A, Start/Tuer);"
    " pi_dependent: Kerne, bei denen die Spuren unter Start ~ pi abhaengig sind)")

# ---------------------------------------------------------------- Beispiel: abhaengig unter pi
out("\n=== Zwei abgeschottete Fenster, Start ~ pi ===")
h = Fr(1, 2)
K = [[0, h, h, 0], [h, 0, h, 0], [h, 0, 0, h], [h, 0, h, 0]]
K = [[Fr(v) for v in r] for r in K]
windows = [[0, 1], [2, 3]]
pi = stationary(K)
out("K =", [[str(v) for v in r] for r in K], "Fenster", windows, "pi =", [str(p) for p in pi])
out("abgeschottet:", [window_closed(window(K, A)[2]) for A in windows])
joint_pi = {}
for w in range(4):
    J = trace_prefix_joint(K, windows, [1, 1], w)
    out(f"  do(X0={w}): Gesetz von (Z1_0, Z2_0) = { {k: str(v) for k, v in J.items()} }, faktorisiert: {factorizes(J, 2)}")
    for o, v in J.items():
        joint_pi[o] = joint_pi.get(o, 0) + pi[w] * v
out("  unter pi:", {k: str(v) for k, v in sorted(joint_pi.items())}, "faktorisiert:", factorizes(joint_pi, 2))

# ---------------------------------------------------------------- Beispiel: nur 'gegeneinander' abgeschottet, R traegt Gedaechtnis
out("\n=== Keine direkten Uebergaenge zwischen den Fenstern (K_A1A2 = K_A2A1 = 0), aber der Rest R kopiert ===")
n = 8
K = [[Fr(0)] * n for _ in range(n)]
K[0][1] = h; K[0][4] = h; K[1][0] = h; K[1][5] = h; K[4][2] = Fr(1); K[5][3] = Fr(1)
K[2][3] = h; K[2][6] = h; K[3][2] = h; K[3][7] = h; K[6][0] = Fr(1); K[7][1] = Fr(1)
windows = [[0, 1], [2, 3]]
out("irreduzibel:", is_irreducible(K), "| abgeschottet gegen das ganze Komplement:", [window_closed(window(K, A)[2]) for A in windows])
bad = []
for w in range(n):
    J = trace_prefix_joint(K, windows, [3, 3], w)
    if not factorizes(J, 2):
        bad.append(w)
out("Starts mit abhaengigen Spuren:", bad)
J = trace_prefix_joint(K, windows, [2, 1], 0)
out("  Beispiel do(X0=0): Gesetz von ((Z1_0,Z1_1),(Z2_0,)) =", {k: str(v) for k, v in sorted(J.items())})

# ---------------------------------------------------------------- ein Fenster offen
out("\n=== Ein Fenster abgeschottet, eines offen (A2 wird ueber R mit Gedaechtnis betreten) ===")
n = 6
K = [[Fr(0)] * n for _ in range(n)]
K[0][1] = h; K[0][4] = h; K[1][0] = h; K[1][5] = h; K[4][2] = Fr(1); K[5][3] = Fr(1)
K[2][3] = h; K[2][0] = h; K[3][2] = h; K[3][0] = h
windows = [[0, 1], [2, 3]]
out("irreduzibel:", is_irreducible(K), "| abgeschottet:", [window_closed(window(K, A)[2]) for A in windows])
bad = [w for w in range(n) if not factorizes(trace_prefix_joint(K, windows, [3, 3], w), 2)]
out("Starts mit abhaengigen Spuren:", bad)

with open(OUT, 'w') as f:
    f.write('\n'.join(lines) + '\n')
