"""Nachpruefung: Lemma 1.4, 2.1(e), 2.6(c), 2.7, 4.2(f), 7.4, 8.1(d), Huellen, 8.2-Bemerkung. Eigener Code."""
import random, time
from collections import Counter
from vt import *
src = open('v2_uhren.py').read(); exec(src.split("print('A.")[0].split('t0 = time.time()')[1])
t0 = time.time(); rnd = random.Random(4242); c = Counter()
def P(*a): print(*a, f'[{time.time()-t0:.0f}s]', flush=True)
# --- Lemma 1.4: (i) ueber die Unterteilungskonstruktion (exakt), (ii) Traeger j=1..24, (iii) Phase
def rate_zero(M, lab):
    """h(Y)=0 exakt: Teilmengenautomat vom vollen Zustandsraum aus; Rate 0 <=> auf den rekurrenten Beobachtungsmengen
    ist das naechste Zeichen eindeutig (stationaer fast sicher)."""
    n = len(M); S = [frozenset(int(z) for z in np.nonzero(M[x])[0]) for x in range(n)]; lab = list(map(int, lab))
    def nxt(A):
        o = {}
        for x in A:
            for z in S[x]: o.setdefault(lab[z], set()).add(z)
        return [frozenset(v) for v in o.values()]
    G = {}; st = [frozenset(x for x in range(n) if lab[x] == s) for s in set(lab)]
    while st:
        A = st.pop()
        if A not in G: G[A] = nxt(A); st += G[A]
    def reach(A):
        R = {A}; q = [A]
        while q:
            for B in G[q.pop()]:
                if B not in R: R.add(B); q.append(B)
        return R
    RR = {A: reach(A) for A in G}
    rec = [A for A in G if all(A in RR[B] for B in RR[A])]
    return all(len(G[A]) == 1 for A in rec)
for n in (3, 4):
    c = Counter()
    for M, D in half_kernels(n):
        d, ph = phase(M); Rk = [None]; R = (M > 0).astype(np.int64); X = np.eye(n, dtype=np.int64)
        for j in range(24): X = ((X@R) > 0).astype(np.int64); Rk.append(X)
        det = all((M[x] > 0).sum() == 1 for x in range(n))
        for p in partitions(n):
            iii = is_fun(ph, p); ii = all((((Rk[j]@ind(p)) > 0).sum(1) == 1).all() for j in range(1, 25)); i = rate_zero(M, p)
            c['Faktoren'] += 1; c['ohne Neues'] += iii; c['V'] += not (i == ii == iii); c['V aperiodisch'] += d == 1 and i; c['V determin.'] += det and not i
    P('Lemma 1.4, n =', n, dict(c))
v = m = 0
for _ in range(300):   # Ungleichung H(Y_t|X_{t-j}) <= j H(Y_t|Y_{t-i-1:t-1})
    n = rnd.choice([3, 4, 5]); M = np.zeros((n, n), np.int64)
    while not irreducible(M):
        M = np.zeros((n, n), np.int64)
        for x in range(n):
            t = rnd.sample(range(n), rnd.randint(1, 2)); M[x, t[0]] = 6 if len(t) == 1 else rnd.randint(1, 5)
            if len(t) == 2: M[x, t[1]] = 6-M[x, t[0]]
    p = rnd.choice(partitions(n)); K = M/6; pi = np.array([float(x) for x in stat(M, 6)]); S = ind(p).astype(float)
    T = pi[:, None]*S; T = T.T; T = T.reshape(-1, n); Hs = [H(T.sum(1))]
    for _i in range(7): T = np.einsum('hx,xz,zs->hsz', T, K, S).reshape(-1, n); Hs.append(H(T.sum(1)))
    for j in range(1, 7):
        Kj = np.linalg.matrix_power(K, j)@S; L = sum(pi[x]*H(Kj[x]) for x in range(n))
        for i in range(1, 7): m += 1; v += L > j*(Hs[i+1]-Hs[i])+TOL
P('Lemma 1.4 Ungleichung', m, 'Pruefungen, V', v)
# --- 2.1(e)
v = 0
for _ in range(60):
    n = rnd.choice([3, 4]); M = np.array([[rnd.randint(1, 5) for _ in range(n)] for _ in range(n)])
    for k in (1, 2, 3):
        X = np.linalg.matrix_power(M, k) > 0
        for p in partitions(n):
            for q in partitions(n): v += is_fun([p[z] for x in range(n) for z in range(n)], [q[x] for x in range(n) for z in range(n)])
P('2.1(e) V', v)
# --- 2.6(c)
u = [int(x) for x in '000211102221']; pos = {}
for cc in range(12): pos.setdefault((u[cc], u[(cc+2) % 12]), []).append(cc)
st = [(a, b, r) for a in range(3) for b in range(3) for r in range(2)]; clk = {w: pos[w[:2]][w[2] % len(pos[w[:2]])] for w in st}
M, D = prod_kernel(st, lambda w: [(z, 12//sum(1 for y in st if clk[y] == (clk[w]+1) % 12)) for z in st if clk[z] == (clk[w]+1) % 12])
pi = stat(M, D); hK = sum(float(pi[x])*H(M[x]/D) for x in range(18))
def ll(M, h, t, k):
    R = np.linalg.matrix_power(np.array(M > 0, dtype=object), k) > 0; prs = list(zip(*np.nonzero(R))); return is_fun([h[z] for x, z in prs], [t[x] for x, z in prs])
A = [w[0] for w in st]; B = [w[1] for w in st]
P('2.6(c): irreduzibel', irreducible(M), 'Periode', phase(M)[0], 'h(K)=%.6f' % hK, 'Paare doppelt', sorted(k for k, x in pos.items() if len(x) == 2), 'Versaetze', [k for k in range(1, 13) if ll(M, A, B, k)], [k for k in range(1, 13) if ll(M, B, A, k)], 'p', next(k for k in range(1, 13) if ll(M, A, A, k)))
# --- 2.7
def cyc(u, p):
    f = {u[x]: u[(x+p) % len(u)] for x in range(len(u))}; out = []; seen = set()
    for a in f:
        if a not in seen:
            l = 0
            while a not in seen: seen.add(a); a = f[a]; l += 1
            out.append(l)
    return out
def cong(k, q, p):
    L, e = q*q//p, p//q; return k % L == (0 if (L % 2 or e % 2 == 0) else L//2)
def chk27(u, k):
    q = max(u)+1; n = len(u); assert n == q*q
    if len({(u[x], u[(x+k) % n]) for x in range(n)}) < n: return None
    p = lagp(u); return p, set(cyc(u, p)) == {q*q//p} and p % q == 0, cong(k, q, p)
W = [('0001223211103323', 2, 8), ('445531032202553342140010334450251121', 3, 12), ('445031022140042352554120133051153243', 1, 18), ('4153012341717777526012305242444463712301635355557042301270606666', 8, 16), ('0001220144016623224522674445666711103310551077323354337655547776', 2, 32), ('060564506337720487273150641171375317448801568084231752282483428556612376165042830', 3, 27), ('7970485056954623172491833082996437713674001255398168615941478457320635809221938875266027651103442890', 1, 50)]
for s, k, p in W: r = chk27([int(x) for x in s], k); assert r == (p, True, True), (s, r)
P('2.7: alle Zeugen bestaetigt', [w[2] for w in W])
c = Counter()
for q in (2, 3):
    for t in itertools.product(range(q), repeat=q*q):
        if set(t) != set(range(q)): continue
        for k in range(1, q*q):
            r = chk27(t, k)
            if r: c[(q, r[0], k % q)] += 1; c['V'] += not (r[1] and r[2])
P('2.7(a),(d) vollstaendig q=2,3', dict(c))
c = Counter()                      # q=4, zufaellige Welten ohne Vorgabe von p: verallgemeinerte de-Bruijn-Zyklen durch zufaellige Euler-Tour je Restklasse
def rand_world(q, k, tries=20000):
    n = q*q; g = math.gcd(k, n); L = n//g
    for _ in range(tries):
        E = {a: rnd.sample(range(q), q) for a in range(q)}; u = [None]*n; ok = True
        for r in range(g):
            a0 = a = rnd.randrange(q)
            for i in range(L):
                u[(r+i*k) % n] = a
                if not E[a]: ok = False; break
                a = E[a].pop()
            if not ok or a != a0: ok = False; break
        if ok: return u
for q in (4, 5, 6, 8, 9):
    for k in range(1, q*q//2+1):
        if q*q//math.gcd(k, q*q) < 3: continue
        for _ in range(12 if q == 4 else 3):
            u = rand_world(q, k, 1500)
            if u and set(u) == set(range(q)): r = chk27(u, k); c[(q, 'p', r[0])] += 1; c['V'] += not (r[1] and r[2])
P('2.7(a),(d) zufaellige Welten', dict(c))
# --- 7.4
for s, th, q in [('000001020111112101222220212', (0, 3, 6), 3), ('0000010011111011', (0, 2, 4, 6), 2), ('00000001001110001111111011000111', (0, 2, 4, 6, 8), 2)]:
    u = [int(x) for x in s]; n = len(u); N = len(th); assert n == q**N and len({tuple(u[(x+t) % n] for t in th) for x in range(n)}) == n and lagp(u) == q**(N-1)
    vs = [[u[(x+t) % n] for x in range(n)] for t in th]; assert all(min(a+b for a in offs(vs[i], vs[j]) for b in offs(vs[j], vs[i])) == q**(N-1) for i in range(N) for j in range(i))
for q, N in [(2, 3), (2, 4), (3, 3)]:
    p = q**(N-1); A_ = np.array(list(itertools.product(range(q), repeat=p-1))); A_ = np.hstack([np.zeros((len(A_), 1), int), A_]); res = {}
    for ks in itertools.combinations(range(1, p), N-1):
        code = np.zeros_like(A_)
        for k in ks: j = np.arange(p); code = code*q+(A_[:, (j+k) % p]-A_+(j+k)//p) % q
        s = int((np.sort(code, 1) == np.arange(p)).all(1).sum())
        if s: res[ks] = s
    P('7.4', (q, N), 'Loesungen nach Positionen', res)
A_ = np.array(list(itertools.product((0, 1), repeat=15)), dtype=np.int8); A_ = np.hstack([np.zeros((len(A_), 1), np.int8), A_]); j = np.arange(16); dif = {k: (A_[:, (j+k) % 16]-A_+(j+k)//16) % 2 for k in range(1, 16)}; res = {}
for ks in itertools.combinations(range(1, 16), 4):   # alle Positionen, auch ungerade
    code = sum(dif[k].astype(np.int32) << i for i, k in enumerate(ks)); s = int((np.bitwise_or.reduce(1 << code, 1) == 65535).sum())
    if s: res[ks] = s
P('7.4 (2,5), alle', math.comb(15, 4), 'Positionsmengen: mit Loesung', len(res), 'Loesungen', sum(res.values()), 'ungerade Position dabei', any(k % 2 for ks in res for k in ks))
# --- 4.2(f)
def Iw(nu, K, SU, k):              # I_nu(U_{t+k};X_t|U_t)
    Kk = np.linalg.matrix_power(K, k)@SU; J = SU.T@(nu[:, None]*Kk); return H(J)-H(nu@SU)-sum(nu[x]*H(Kk[x]) for x in range(len(nu)))
c = Counter()
for _ in range(400):
    M = np.zeros((8, 8), np.int64)
    for x in range(8):
        for z in rnd.sample(range(8), rnd.randint(1, 3)): M[x, z] = rnd.randint(1, 4)
    K = M/M.sum(1, keepdims=True); s = list(itertools.product((0, 1), repeat=3)); nu = np.random.default_rng(_).dirichlet(np.ones(8)*.5)
    for U in ([0], [0, 2]):
        SU = ind([int(''.join(str(w[i]) for i in U), 2) for w in s], 2**len(U)).astype(float)
        for k in range(1, 5):
            J = np.zeros((2,)*4); Kk = np.linalg.matrix_power(K, k)
            for x, w in enumerate(s):
                for z, y in enumerate(s): J[w[0], w[1], w[2], y[0]] += nu[x]*Kk[x, z]
            Wk = cmi(J, [3], [1], [0, 2]); I = Iw(nu, K, SU, k); su = 0; mu = nu
            for _j in range(k): su += Iw(mu, K, SU, 1); mu = mu@K
            c['Pruefungen'] += 1; c['V'] += Wk > I+TOL or I > su+TOL
P('4.2(f), beliebiges nu, Kerne auch reduzibel', dict(c))
def g(w): b, h = w[1] % 2, w[1]//2; return [((b, x+2*y), 2) for x in (0, 1) for y in (1, 2, 3)] if h == 0 else [((a, b), 6) for a in (0, 1)]
s = list(itertools.product(range(2), range(8))); M, D = prod_kernel(s, g); K = M/D; S1 = ind([w[0] for w in s]).astype(float); u = np.ones(16)/16; mu = u; out = []
for _j in range(4): out.append(round(Iw(mu, K, S1, 1), 6)); mu = mu@K
P('Schleuse: A2 laengs u K^j', out, 'W_k(u)', [round(Iw(u, K, S1, k), 6) for k in range(1, 5)])
# --- 8.1(d), Huellen
def hull(M, lab):
    lab = list(lab)
    while True:
        R = M@ind(np.unique(lab, return_inverse=True)[1]); sig = [(a,)+tuple(r) for a, r in zip(lab, R.tolist())]; u = {v: i for i, v in enumerate(sorted(set(sig)))}; new = [u[x] for x in sig]
        if len(u) == len(set(lab)): return new
        lab = new
same = lambda a, b: is_fun(a, b) and is_fun(b, a)
def stepprod(M, D, a, b):
    a, b = np.unique(a, return_inverse=True)[1], np.unique(b, return_inverse=True)[1]; m = b.max()+1; R = (M@ind(a*m+b, (a.max()+1)*m)).reshape(len(M), -1, m); return bool((R*D == R.sum(2)[:, :, None]*R.sum(1)[:, None, :]).all())
s = list(itertools.product((0, 1), repeat=3))
f1 = lambda w: [((w[2], nb, r), 5 if act == 2 else (9 if r == act else 1)) for act in (0, 1, 2) for nb in [act if act < 2 else w[1]] for r in (0, 1)]
f2 = lambda w: [((w[1] ^ w[2], b, r), 1) for b in (0, 1) for r in (0, 1)]
for nm, f, exp in (('8.1(d)', f1, [(w[0], w[2]) for w in s]), ('X4', f2, [(w[0], w[1] ^ w[2]) for w in s])):
    M, D = prod_kernel(s, f); h1, h2_ = hull(M, [w[0] for w in s]), hull(M, [w[1] for w in s]); ex = [2*a+b for a, b in exp]; pi = stat(M, D)
    P(nm, 'Huelle 1 wie im Text', same(h1, ex), 'Huelle 2 = Teil 2', same(h2_, [w[1] for w in s]), 'frei', len(set(zip(h1, h2_))) == len(set(h1))*len(set(h2_)), 'Schritt der Huellen Produkt', stepprod(M, D, h1, h2_), 'Schritt der Teile Produkt', stepprod(M, D, [w[0] for w in s], [w[1] for w in s]), 'h(K)=%.5f' % sum(float(pi[x])*H(M[x]/D) for x in range(8)))
# --- 8.2 Bemerkung: 5 Koordinaten 1,2 (0,1), Vorfahr c=2, Zwischenknoten 3 (nur 0), Hoerer 4 (hoert 0,1)
v = kor = 0
for _ in range(6):
    pa = {0: [0, 2, 3], 1: [1, 2], 2: [2], 3: [2, 3], 4: [0, 1]}; tb = {x: {k: rnd.randint(1, 5) for k in itertools.product((0, 1), repeat=len(pa[x]))} for x in pa}; s = list(itertools.product((0, 1), repeat=5))
    M, D = prod_kernel(s, lambda w: [(z, math.prod(tb[x][tuple(w[y] for y in pa[x])] if z[x] else 6-tb[x][tuple(w[y] for y in pa[x])] for x in pa)) for z in s]); K = M/D; p0 = np.array([float(x) for x in stat(M, D)])
    J = p0.reshape((2,)*5); G = J[None]; I = [cmi(J, [0], [1])]; Kt = K.reshape(32, 32)
    for t in range(1, 9):
        T = np.einsum('hx,xz->hxz', G.reshape(-1, 32), Kt).reshape(-1, 2, 2, 2, 2, 2, 32); T = T.sum((1, 2, 4, 5)).reshape(-1, 32); G = T   # merke Bahn von c
        q = G.reshape(-1, 2, 2, 2, 2, 2).sum((3, 4, 5)); I.append(sum(H(m.sum(0))+H(m.sum(1))-H(m)-H([m.sum()]) for m in q))
    kor += I[0] > 1e-9; v += I[-1] > max(1e-9, I[1]*.2)
    if _ < 3: print('   I(1;2|Bahn von C der Laenge T), T=0..8:', ['%.2e' % abs(x) for x in I])
P('8.2 Bemerkung: korreliert', kor, 'von 6, nicht fallend', v)
