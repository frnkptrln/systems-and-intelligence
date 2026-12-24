"""Abschnitt 6 und 5.4(d),(e): letzte Besuche. Weg: letzter-Austritts-Zerlegung vorwaerts (ohne Zeitumkehr), exakt;
Umkehrkette zum Vergleich. Traeger- und Zyklusaussagen rein graphentheoretisch."""
import random, time
from collections import Counter
from vt import *
t0 = time.time()
def reach_back(S, a, stop):              # Quellen in stop fuer Eintritt nach a, Zwischenzustaende ausserhalb stop
    src, seen, st = set(), set(), [a]
    while st:
        z = st.pop()
        for x in np.nonzero(S[:, z])[0]:
            x = int(x)
            if x in stop: src.add(x)
            elif x not in seen: seen.add(x); st.append(x)
    return src
def last_visit_forward(M, D, pi, A1, A2): # P(X_t=a, letzter Besuch b) = pi(b) K_bN (I-K_NN)^-1, N = Omega\A2
    n = len(M); N = [x for x in range(n) if x not in A2]
    A = [[(1 if i == j else 0)-F(int(M[N[j]][N[i]]), D) for j in range(len(N))] for i in range(len(N))]   # transponiert
    X = solve(A, [[pi[b]*F(int(M[b][x]), D) for b in A2] for x in N])
    return {(a, b): X[N.index(a)][j] for a in A1 for j, b in enumerate(A2)}
def hit_rev(M, D, pi, A1, A2):           # Trefferverteilung der Umkehrkette
    n = len(M); Kh = [[pi[y]*F(int(M[y][x]), D)/pi[x] for y in range(n)] for x in range(n)]; N = [x for x in range(n) if x not in A2]
    X = solve([[(1 if x == y else 0)-Kh[x][y] for y in N] for x in N], [[Kh[x][b] for b in A2] for x in N])
    return {(a, b): X[N.index(a)][j] for a in A1 for j, b in enumerate(A2)}
def trace_support(S, U):                 # Traeger des Spurkerns auf U
    T = {}
    for x in U:
        out, seen, st = set(), set(), [x]
        while st:
            for z in np.nonzero(S[st.pop()])[0]:
                z = int(z)
                if z in U: out.add(z)
                elif z not in seen: seen.add(z); st.append(z)
        T[x] = out
    return T
def sojourn_words(S, a, own, oth):       # Rueckwaerts: ganze letzte Aufenthalte des anderen Fensters (deckend)
    ent = {a}; st = [a]
    while st:
        for x in np.nonzero(S[:, st.pop()])[0]:
            if int(x) in own and int(x) not in ent: ent.add(int(x)); st.append(int(x))
    front = {(int(b),) for e in ent for b in np.nonzero(S[:, e])[0] if int(b) in oth}; words = set()
    for _ in range(2*len(oth)+2):
        nxt = set()
        for w in front:
            for x in np.nonzero(S[:, w[-1]])[0]:
                if int(x) in own: words.add(w)
                else: nxt.add(w+(int(x),))
        if len(words) > 1: return words
        front = nxt
    return words if not front else words | {None}
def check(M, D, A1, A2, c, exact=True, tag=''):
    S = np.asarray(M) > 0; n = len(M); d = None
    src1 = {a: reach_back(S, a, set(A2)) for a in A1}; src2 = {b: reach_back(S, b, set(A1)) for b in A2}
    l1 = all(len(v) == 1 for v in src1.values()); l2 = all(len(v) == 1 for v in src2.values()); c['Paare'] += 1
    if exact:
        pi = check.pi; f = last_visit_forward(M, D, pi, A1, A2); h = hit_rev(M, D, pi, A1, A2)
        c['V 6.1a'] += any(f[a, b] != pi[a]*h[a, b] for a, b in f) or any(sum(f[a, b] for b in A2) != pi[a] for a in A1)
        c['V 6.1b'] += any({b for b in A2 if f[a, b] > 0} != src1[a] for a in A1)
    if not l1: return False
    c['einseitig verlustfrei'] += 1; v1 = {next(iter(v)) for v in src1.values()}
    if len(v1) > 1:
        c['  mit >=2 Werten'] += 1; B = [x for x in range(n) if x not in A1]     # Fenster 1 abgeschottet <=> eine gemeinsame Tuer
        rows = {tuple(F(int(M[x][a]), int(sum(M[x][k] for k in A1))) for a in A1) for x in B if any(M[x][k] for k in A1)}
        c['V 6.1c'] += len(rows) == 1
    if not l2: return False
    c['beidseitig'] += 1; T = trace_support(S, set(A1) | set(A2)); b1 = {a: next(iter(v)) for a, v in src1.items()}; b2 = {b: next(iter(v)) for b, v in src2.items()}
    E1 = {a for a in A1 if T[a] & set(A2)}; E2 = {b for b in A2 if T[b] & set(A1)}
    ok = set(b1.values()) == E2 and set(b2.values()) == E1 and len(E1) == len(E2)
    for be, E, Eo, own in ((b1, E1, E2, A1), (b2, E2, E1, A2)):
        for x in own:
            for z in T[x]: ok &= (be[z] == be[x]) if z in be else True
        for b in Eo:
            ok &= all(be[z] == b for z in T[b] if z in be) and sum(1 for x in E if be[x] == b) == 1
    c['V 6.2a,b'] += not ok
    e1 = {b1[a]: a for a in E1}; e2 = {b2[b]: b for b in E2}; b = b0 = min(E2); k = 0
    while True:
        b = e2[e1[b]]; k += 1
        if b == b0: break
    c['V 6.2c'] += k != len(E2)
    if exact:                                # 6.2(d): Trefferverteilungen auf A1 vorwaerts
        N = [x for x in range(n) if x not in A1]; X = solve([[(1 if x == y else 0)-F(int(M[x][y]), D) for y in N] for x in N], [[F(int(M[x][a]), D) for a in A1] for x in N])
        hb = {b: tuple(X[N.index(b)]) for b in A2}
        for x in A2:
            for y in A2: c['V 6.2d'] += (hb[x] != hb[y]) if b2[x] == b2[y] else any(p > 0 and q > 0 for p, q in zip(hb[x], hb[y]))
    if len(E1) > 1: c['beidseitig, >=2 Werte'] += 1; det = all((np.asarray(M[x]) > 0).sum() == 1 for x in range(n)); c['  davon h(K)>0'] += not det; c['  davon h(K)>0, aperiodisch'] += (not det) and phase(M)[0] == 1; c['  davon |E|=n (faule Kreise)'] += len(E1)+len(E2) == n
    elif not all((np.asarray(M[x]) > 0).sum() == 1 for x in range(n)): c['beidseitig, nur 1 Wert, h(K)>0'] += 1
    return True
def windows(n):
    for lab in itertools.product((0, 1, 2), repeat=n):
        A1 = [x for x in range(n) if lab[x] == 1]; A2 = [x for x in range(n) if lab[x] == 2]
        if A1 and A2: yield A1, A2
def full(M, D, c, exact=True):
    if exact: check.pi = stat(M, D)
    n = len(M); perm = (np.asarray(M) > 0).sum() == n
    for A1, A2 in windows(n):
        both = check(M, D, A1, A2, c, exact)
        if len(A1)+len(A2) == n:
            S = np.asarray(M) > 0; w1 = all(len(sojourn_words(S, a, set(A1), set(A2))) == 1 for a in A1); w2 = all(len(sojourn_words(S, b, set(A2), set(A1))) == 1 for b in A2)
            c['deckend'] += 1; c['ganzer Aufenthalt beidseitig'] += w1 and w2; c['V 6.3b'] += (w1 and w2) != perm; c['nur einseitig, h(K)>0'] += (w1 != w2) and not perm
for n in (3, 4):
    c = Counter()
    for M, D in half_kernels(n): full(M, D, c)
    print(f'n={n}', *(f'  {a}: {b}' for a, b in c.items()), f'  {time.time()-t0:.0f}s', sep='\n', flush=True)
rnd = random.Random(5); c = Counter()
for _ in range(400):
    n = rnd.choice([5, 5, 6])
    while True:
        M = np.zeros((n, n), np.int64)
        for x in range(n):
            t = rnd.sample(range(n), rnd.choice([1, 1, 2, 2, 3]))
            for z, p in zip(t, {1: [6], 2: rnd.choice([[3, 3], [1, 5]]), 3: [1, 2, 3]}[len(t)]): M[x, z] = p
        if irreducible(M): break
    full(M, 6, c, exact=n == 5)
print('zufaellig n=5,6', *(f'  {a}: {b}' for a, b in c.items()), f'  {time.time()-t0:.0f}s', sep='\n', flush=True)
# konstruierte Welten nach 6.2 (Uebergabekreis mit Klassen, p=2..4, auch mit Rest)
c = Counter()
for _ in range(150):
    p = rnd.choice([2, 2, 3, 4]); sz = [rnd.randint(1, 2) for _ in range(2*p)]; cl = []; m = 0
    for s in sz: cl.append(list(range(m, m+s))); m += s
    rest = rnd.random() < .5; n = m+rest; D = 60; M = np.zeros((n, n), np.int64)
    for i in range(2*p):
        nx = cl[(i+1) % (2*p)]
        for x in cl[i]:
            tg = list(cl[i])+(nx if x == cl[i][-1] else [])
            if rest and i == 2*p-1 and x == cl[i][-1]: tg = list(cl[i])+[n-1]
            wt = [rnd.choice([1, 2, 3]) for _ in tg]; s = sum(wt)
            for z, q in zip(tg, wt): M[x, z] += 0
            for z, q in zip(tg, wt): M[x, z] = q
    if rest:
        M[n-1, n-1] = 1; M[n-1, cl[0][0]] = 1
    L = math.lcm(*[int(r.sum()) for r in M]); M = np.array([r*(L//int(r.sum())) for r in M])
    if not irreducible(M): continue
    A1 = [x for i in range(0, 2*p, 2) for x in cl[i]]; A2 = [x for i in range(1, 2*p, 2) for x in cl[i]]
    check.pi = stat(M, L); c['erwartet beidseitig'] += 1; check(M, L, A1, A2, c)
print('konstruiert', *(f'  {a}: {b}' for a, b in c.items()), sep='\n')
print('Beispiele')
def ex(name, names, tr, A1, A2):
    ix = {a: i for i, a in enumerate(names)}; D = 4; M = np.zeros((len(names),)*2, np.int64)
    for x, l in tr.items():
        for z, p in l: M[ix[x], ix[z]] += int(D*p)
    pi = check.pi = stat(M, D); hK = sum(float(pi[x])*H(M[x]/D) for x in range(len(names))); I1, I2 = [ix[a] for a in A1], [ix[a] for a in A2]
    f = last_visit_forward(M, D, pi, I1, I2); g = last_visit_forward(M, D, pi, I2, I1)
    def loss(f, A, B): s = float(sum(f.values())); J = np.array([[float(f[a, b])/s for b in B] for a in A]); return H(J)-H(J.sum(1)), H(J.sum(0))
    print(f'  {name}: pi={[str(x) for x in pi]} Periode {phase(M)[0]} h(K)={hK:.6f} Verlust 1<-2 {loss(f,I1,I2)[0]:.6f} von {loss(f,I1,I2)[1]:.6f}, 2<-1 {loss(g,I2,I1)[0]:.6f} von {loss(g,I2,I1)[1]:.6f}')
    for A, B in ((I1, I2), (I2, I1)):   # Entropierate der Spur
        N = [x for x in range(len(names)) if x not in A]; X = solve([[(1 if x == y else 0)-F(int(M[x][y]), D) for y in N] for x in N], [[F(int(M[x][a]), D) for a in A] for x in N])
        T = [[F(int(M[a][b]), D)+sum(F(int(M[a][x]), D)*X[i][j] for i, x in enumerate(N)) for j, b in enumerate(A)] for a in A]; s = sum(pi[a] for a in A)
        print('     h(Spur)=%.6f' % sum(float(pi[a]/s)*H([float(v) for v in T[i]]) for i, a in enumerate(A)), 'Aufenthalt des anderen bestimmt:', all(len(sojourn_words(M > 0, a, set(A), set(B))) == 1 for a in A) if len(A)+len(B) == len(names) else '(mit Rest)', 'Treffer vom anderen aus:', {names[x]: [str(v) for v in X[N.index(x)]] for x in B})
N4 = ['a1', 'b1', 'a2', 'b2']
cyc = lambda s: {x: ([(x, s.get(x, 0))] if s.get(x) else [])+[(N4[(i+1) % 4], 1-s.get(x, 0))] for i, x in enumerate(N4)}
ex('4-Kreis', N4, cyc({}), ['a1', 'a2'], ['b1', 'b2']); ex('ein fauler Zustand', N4, cyc({'a1': .5}), ['a1', 'a2'], ['b1', 'b2']); ex('alle faul', N4, cyc({x: .5 for x in N4}), ['a1', 'a2'], ['b1', 'b2'])
ex('fuenf Zustaende', ['a1', 'c', 'a2', 'b1', 'b2'], {'b2': [('a1', .5), ('c', .5)], 'c': [('a1', .5), ('c', .5)], 'a1': [('b1', .5), ('c', .5)], 'b1': [('a2', 1)], 'a2': [('b2', 1)]}, ['a1', 'c', 'a2'], ['b1', 'b2'])
ex('6.1(d)', ['a1', 'a2', 'b1', 'b2'], {'a1': [('b1', .5), ('b2', .5)], 'a2': [('b1', .5), ('b2', .5)], 'b1': [('a1', 1)], 'b2': [('a2', 1)]}, ['a1', 'a2'], ['b1', 'b2'])
ex('6.3(d) mit Rest', ['a1', 'b1', 'a2', 'b2', 'r'], {'a1': [('b1', 1)], 'b1': [('a2', 1)], 'a2': [('b2', 1)], 'b2': [('r', 1)], 'r': [('r', .5), ('a1', .5)]}, ['a1', 'a2'], ['b1', 'b2'])
ex('Zweizustandswelt, triviale Bilder', ['a', 'b'], {'a': [('a', .5), ('b', .5)], 'b': [('a', 1)]}, ['a'], ['b'])
ex('Dauer an Austritt gebunden (Pruefer)', ['a1', 'b1', 'a2', 'c', 'b2'], {'a1': [('a1', .5), ('b1', .5)], 'b1': [('a2', 1)], 'a2': [('c', 1)], 'c': [('b2', 1)], 'b2': [('a1', 1)]}, ['a1', 'a2'], ['b1', 'c', 'b2'])
print('  h(K) des 4-Kreises mit einem faulen Zustand, h(s)/(4-3s):', {s: round(h2(s)/(4-3*s), 6) for s in (.001, .01, .1, .5, .6, .7)})
# 5.4(e) in Form der ganzen Welt: Vergangenheit unabh. Zukunft gegeben X_t=b und F (Zufallskerne, exakt)
v = 0; m = 0
for M, D in itertools.islice(half_kernels(4), 0, None, 5):
    pi = stat(M, D)
    for A2 in ([0, 1], [0], [0, 1, 2]):
        for b in A2:
            fut = {(x, y): int(M[b][x]*M[x][y]) for x in range(4) for y in range(4) if x not in A2}; past = {(x, y): pi[x]*int(M[x][y]*M[y][b]) for x in range(4) for y in range(4)}
            if sum(fut.values()): m += 1    # gemeinsame Masse ist Produkt past*fut -> Faktorisierung; direkt ueber Pfade nachgerechnet
            tot = {(p, q): pi[p[0]]*int(M[p[0]][p[1]]*M[p[1]][b]*M[b][q[0]]*M[q[0]][q[1]]) for p in past for q in fut}; s = sum(tot.values())
            if s:
                mp = Counter(); mq = Counter()
                for (p, q), z in tot.items(): mp[p] += z; mq[q] += z
                v += any(z*s != mp[p]*mq[q] for (p, q), z in tot.items())
print('5.4(e):', m, 'Pruefungen, Verletzungen', v, f'{time.time()-t0:.0f}s')
