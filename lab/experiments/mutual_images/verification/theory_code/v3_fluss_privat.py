"""Abschnitte 4 und 5: Schranken, Relais, Lichtkegel, Privatheitskette, X1-X5, 5.3, 5.4; Gegenbeispiele des Pruefers."""
import random, time
from collections import Counter
from vt import *
t0 = time.time(); rnd = random.Random(20261224)
class W:                                   # Welt in Produktform (q1,q2,qR)
    def __init__(s, M, D, sh):
        s.M, s.D, s.sh, s.n = M, D, sh, len(M); s.K = M/D; s.pi = np.array([float(x) for x in stat(M, D)]).reshape(sh)
        s.st = list(itertools.product(*map(range, sh))); s.y1 = [w[0] for w in s.st]; s.S1 = ind(s.y1, sh[0])
        s.P = [np.eye(s.n, dtype=object)]
    def Mk(s, k):
        while len(s.P) <= k: s.P.append(s.P[-1].dot(s.M.astype(object)))
        return s.P[k]
    def J(s, k, rho=None):                 # Achsen a,b,r,a'
        rho = s.pi if rho is None else rho
        return rho[..., None]*(np.linalg.matrix_power(s.K, k)@s.S1).reshape(s.sh+(s.sh[0],))
    def flows(s, rho=None):
        r = s.pi if rho is None else rho
        JX = r[..., None, None, None]*s.K.reshape(s.sh+s.sh)     # a b r a' b' r'
        return dict(Z1=cmi(JX, [3], [1, 2], [0]), A2=cmi(JX, [3, 5], [1], [0, 2]), D=cmi(JX, [3], [1], [0, 2]), IR=cmi(JX, [2], [1], [0]),
                    IX=cmi(JX, [3], [0, 1, 2]), S=cmi(JX, [3], [0]), HY1=H(r.sum((1, 2))), HY2=H(r.sum((0, 2))), H21=H(r.sum(2))-H(r.sum((1, 2))))
    def pathinfo(s, k, rho=None):          # (I(Y1_{1:k};Y2_0|Y1_0), gerichtete Information)
        r = (s.pi if rho is None else rho).ravel(); a, b = s.sh[:2]; S12 = ind([w[0]*b+w[1] for w in s.st], a*b).astype(float)
        T = r[None, :]; di = 0
        for j in range(1, k+1):            # T[Geschichte(0..j-2), x_{j-1}]
            G = np.einsum('hx,xc,xz->hcz', T, S12, s.K).reshape(-1, s.n)
            Q = (G@s.S1).reshape([a, b]*j+[a])
            di += cmi(Q, [2*j], [2*i+1 for i in range(j)], [2*i for i in range(j)]); T = G
        return cmi(Q, [2*i for i in range(1, k+1)], [1], [0]), di
def cond_indep(sh, nb, probs, own=False):  # bedingt unabhaengige Koordinaten
    N = len(sh); st = list(itertools.product(*map(range, sh)))
    while True:
        pa = [sorted(set(rnd.sample(range(N), rnd.randint(0, nb))) | ({v} if own else set())) for v in range(N)]
        tab = [{} for _ in range(N)]; D = 4
        def row(v, w):
            key = tuple(w[u] for u in pa[v])
            if key not in tab[v]:
                if sh[v] == 2: p = rnd.choice(probs); tab[v][key] = [D-p, p]
                else: tab[v][key] = rnd.choice([[4, 0, 0], [0, 4, 0], [0, 0, 4], [2, 2, 0], [0, 2, 2], [2, 0, 2], [1, 1, 2]])
            return tab[v][key]
        M, DD = prod_kernel(st, lambda w: [(z, math.prod(row(v, w)[z[v]] for v in range(N))) for z in st])
        if irreducible(M): return M, DD, pa
def sparse(n):
    while True:
        M = np.zeros((n, n), np.int64)
        for x in range(n):
            t = rnd.sample(range(n), rnd.choice([1, 2, 2, 3, 4]))
            for z, p in zip(t, {1: [4], 2: [2, 2], 3: [1, 1, 2], 4: [1]*4}[len(t)]): M[x, z] = p
        if irreducible(M): return M, 4
c = Counter()
def bounds(w, tag):
    f = w.flows(); c[tag+' Welten'] += 1
    for k in range(1, 5):
        J = w.J(k); Wk = cmi(J, [3], [1], [0, 2]); Wb = cmi(J, [3], [1], [0]); sm = cmi(J, [3], [0]); c[tag+' Pruefungen'] += 1
        pI, di = w.pathinfo(k)
        c['V 4.1'] += sm+cmi(J, [3], [2], [0])+Wk > f['HY1']+TOL or sm+Wb > f['HY1']+TOL
        c['V 4.2a'] += Wb > pI+TOL or pI > di+TOL
        c['V 4.2b'] += Wk > k*min(f['Z1'], f['A2'])+TOL or Wb > k*f['Z1']+TOL
        c['V 4.2e'] += Wb > f['IR']+k*f['A2']+TOL
        c['V 4.3'] += Wb > k*(f['IX']-f['S'])+TOL
        c['V W̄<=Z1-Form'] += abs(f['Z1']-(f['IX']-f['S'])) > TOL
        c[tag+' naive Abflussschranke fuer W̄(pi) verletzt'] += Wb > k*f['A2']+TOL
        c[tag+' W > gerichtete Information'] += Wk > di+TOL
        c[tag+' W > k*D'] += Wk > k*f['D']+TOL
        L = cmi(J, [1], [0, 2, 1], [3]); 
        if L < TOL: c[tag+' verlustfrei'] += 1; c['V 4.3a'] += k*f['Z1'] < f['H21']-TOL or abs(Wb-f['H21']) > TOL
        # Produktreferenz
        m = [w.pi.sum((1, 2)), w.pi.sum((0, 2)), w.pi.sum((0, 1))]
        for rho in (np.full(w.sh, 1/w.n), np.einsum('a,b,c->abc', *m)):
            Jr = w.J(k, rho); a, b = cmi(Jr, [3], [1], [0]), cmi(Jr, [3], [1], [0, 2])
            c['V W̄<=W (Produktref.)'] += a > b+TOL; pI, di = w.pathinfo(k, rho); c['V 4.2a (Produktref.)'] += a > pI+TOL or pI > di+TOL
            JE = rho[..., None, None, None]*np.linalg.matrix_power(w.K, k).reshape(w.sh*2); c['V 4.2e (Produktref.)'] += b > cmi(JE, [3, 5], [1], [0, 2])+TOL
            c[tag+' W(rho) > k*A2(rho)'] += b > k*w.flows(rho)['A2']+TOL
for M, D in half_kernels(4):
    bounds(W(M, D, (2, 2, 1)), 'F0'); p = [0, 2, 1, 3]; bounds(W(M[np.ix_(p, p)], D, (2, 2, 1)), 'F0')
for _ in range(400): M, D, _p = cond_indep((2, 2, 2), 3, [0, 1, 2, 3, 4]); bounds(W(M, D, (2, 2, 2)), 'F1')
for _ in range(400): bounds(W(*sparse(8), (2, 2, 2)), 'F2')
print('Abschnitt 4'); [print('  ', a, b) for a, b in c.items()]; print(f'  {time.time()-t0:.0f}s', flush=True)
# 4.2(b) alle Schnitte, 4.2(d) Lichtkegel auf {0,1}^4
c = Counter()
for _ in range(150):
    M, D, pa = cond_indep((2,)*4, 2, [0, 1, 2, 3, 4], own=True); w = W(M, D, (2, 2, 4)); st = list(itertools.product((0, 1), repeat=4))
    dist = {0: 0}; q = [0]
    for v in q:
        for u in pa[v]:
            if u not in dist: dist[u] = dist[v]+1; q.append(u)
    for k in range(1, 5):
        Wk = cmi(w.J(k), [3], [1], [0, 2])
        for U in ([0], [0, 2], [0, 3], [0, 2, 3]):
            lab = [int(''.join(str(s[i]) for i in U), 2) for s in st]; SU = ind(lab); pi = w.pi.ravel(); JU = SU.T@(pi[:, None]*w.K)
            Z = H((pi@w.K@SU)[None])  # H(U')
            Z = H(SU.T@(pi[:, None]*(w.K@SU)))-H(pi@SU)-sum(pi[x]*H(w.K[x]@SU) for x in range(16)); c['Schnitte'] += 1; c['V Schnitt'] += Wk > k*Z+TOL
        if k < dist.get(1, 99):
            G = w.Mk(k).dot(w.S1.astype(object)).reshape(2, 2, 4, 2); c['Lichtkegel'] += 1; c['V Lichtkegel'] += bool((G[:, 0] != G[:, 1]).any())
print('4.2(b),(d) auf {0,1}^4', dict(c), flush=True)
# ---------- Abschnitt 5
def words(w, m):
    V = np.ones((1, w.n), dtype=object); out = []
    for _ in range(m): V = np.concatenate([(V*np.array([y == s for y in w.y1], dtype=object)).dot(w.M.T.astype(object)) for s in range(w.sh[0])]); out.append(V)
    return out
def predicates(w, rhos):
    n, (qa, qb, qr) = w.n, w.sh; M = w.M; cube = lambda v: v.reshape(w.sh)
    env = ind([s[0]*qr+s[2] for s in w.st], qa*qr); G = (M@env).reshape(w.sh+(-1,)); P0 = bool((G == G[:, :1]).all())
    lab = np.array(w.y1)                                      # Bisimulation
    while True:
        sig = [(int(l),)+tuple(r) for l, r in zip(lab, (M@ind(lab, n)).tolist())]; u = {v: i for i, v in enumerate(sorted(set(sig)))}; new = np.array([u[v] for v in sig])
        if len(u) == len(set(lab.tolist())): break
        lab = new
    B = cube(lab); P1 = bool((B == B[:, :1]).all())
    V = words(w, min(n-1, 7 if n <= 8 else 8))[-1]; VV = V.T.reshape(w.sh+(-1,)); P2 = bool((VV == VV[:, :1]).all())
    cl = [[[tuple(VV[a, b, r]) for b in range(qb)] for r in range(qr)] for a in range(qa)]
    Gk = [w.Mk(k).dot(w.S1.astype(object)).reshape(w.sh+(qa,)) for k in range(1, 2*n+1)]
    p3 = [bool((g == g[:, :1]).all()) for g in Gk]; P3 = all(p3[:n]); assert P3 == all(p3)
    P4 = []
    for r in rhos:                                             # ganzzahlige Restgewichte
        p4 = [bool((np.tensordot(g, np.array(r, dtype=object), axes=([2], [0])) == np.tensordot(g, np.array(r, dtype=object), axes=([2], [0]))[:, :1]).all()) for g in Gk]
        assert all(p4[:n]) == all(p4); P4.append(all(p4))
    return [P0, P1, P2, P3]+P4+[p3[0]], cl, VV
c = Counter()
def priv(M, D, sh, tag, ref=True):
    w = W(M, D, sh); qr = sh[2]; rr = [rnd.randint(1, 9) for _ in range(qr)]
    P, cl, VV = predicates(w, [[1]*qr, rr]); P0, P1, P2, P3, P4u, P4r, P5 = P; c[tag+' Welten'] += 1
    for nm, v in zip(['P0', 'P1', 'P2', 'P3', 'P4u', 'P4zufaellig', 'P5'], P): c[f'{tag} {nm}'] += v
    c['V Kette'] += (P0 and not P1) or (P1 and not P2) or (P2 and not P3) or (P3 and not (P4u and P4r and P5))
    for nm, v in [('P1 ohne P0', P1 and not P0), ('P2 ohne P1', P2 and not P1), ('P3 ohne P2', P3 and not P2), ('P4u ohne P3', P4u and not P3), ('P4u und P4zuf. ohne P3', P4u and P4r and not P3), ('P5 ohne P3', P5 and not P3)]: c[f'{tag} {nm}'] += v
    if sealed(M, w.y1): c['5.4a'] += 1; c['V 5.4a'] += not P2
    lossl = False
    for k in (1, 2, 3):
        G = w.Mk(k).dot(w.S1.astype(object)).reshape(sh+(sh[0],)).sum((0, 2)) > 0
        lossl |= bool((G.sum(0) <= 1).all())
    glob = [tuple(cl[a][r][b] for a in range(sh[0]) for r in range(qr)) for b in range(sh[1])]
    if lossl: c['5.4c'] += 1; c['V 5.4c'] += len(set(glob)) < sh[1]
    if not ref: return
    rho1 = np.random.default_rng(rnd.randrange(10**9)).dirichlet(np.ones(w.n)).reshape(sh); u = np.full(sh, 1/w.n)
    for rho, isprod in ((u, True), (np.einsum('a,b,c->abc', *[np.random.default_rng(rnd.randrange(10**9)).dirichlet(np.ones(q)) for q in sh]), True), (rho1, False), (w.pi, False)):
        for m in (1, 2, 3):
            law = np.concatenate([x[None] for x in words(w, m)[-1]]).astype(float).T.reshape(sh+(-1,))/float(D)**m
            J = rho[..., None]*law; traj = cmi(J, [3], [1], [0, 2])
            loc = {}; ids = [[[loc.setdefault(cl[a][r][b], len(loc)) for b in range(sh[1])] for r in range(qr)] for a in range(sh[0])]
            g = {}; gi = [g.setdefault(x, len(g)) for x in glob]
            Hl = sum(H(np.bincount([ids[a][r][b] for b in range(sh[1])], rho[a, :, r]))-H([rho[a, :, r].sum()]) for a in range(sh[0]) for r in range(qr))
            r2 = rho.sum((0, 2)); Hg = H(np.bincount(gi, r2)); c['5.3 Pruefungen'] += 1
            c['V 5.3'] += traj > Hl+TOL or Hl > Hg+TOL
            if isprod:
                ps = H(r2)-Hg; Jk = w.J(m, rho); c['V 5.3 Produkt'] += (H(Jk.sum((0, 2)))-H(Jk.sum((0, 1, 2)))) < ps-TOL
for _ in range(1500): M, D, _p = cond_indep((2, 2, 2), 2, [0, 2, 4]); priv(M, D, (2, 2, 2), 'G1', _ % 5 == 0)
for _ in range(200): priv(*sparse(8), (2, 2, 2), 'G2', _ % 5 == 0)
for _ in range(150): M, D, _p = cond_indep((2, 2, 3), 2, [0, 2, 4]); priv(M, D, (2, 2, 3), 'G3', False)
print('Abschnitt 5'); [print('  ', a, b) for a, b in c.items()]; print(f'  {time.time()-t0:.0f}s', flush=True)
def X(name, sh, step, rk=None):
    st = list(itertools.product(*map(range, sh))); M, D = prod_kernel(st, step); assert irreducible(M); w = W(M, D, sh); u = np.full(sh, 1/w.n)
    P, cl, VV = predicates(w, [[1]*sh[2]]+([rk] if rk else [])); pr = np.einsum('a,b,c->abc', w.pi.sum((1, 2)), w.pi.sum((0, 2)), w.pi.sum((0, 1)))
    f = w.flows(); print(f'  {name}: n={w.n} P0,P1,P2,P3,P4..,P5={P} pi Produkt {np.allclose(pr, w.pi)} | u: W={[round(cmi(w.J(k,u),[3],[1],[0,2]),6) for k in (1,2,3)]} W̄={[round(cmi(w.J(k,u),[3],[1],[0]),6) for k in (1,2,3)]} Traj={[round(w.pathinfo(1,u)[0],6)]+[round(cmi(u[...,None]*np.array(words(w,m)[-1].T,float).reshape(sh+(-1,))/float(D)**m,[3],[1],[0,2]),6) for m in (2,3)]}')
    print(f'      pi: Z1={f["Z1"]:.6f} A2={f["A2"]:.6f} D={f["D"]:.6f} I(R;Y2|Y1)={f["IR"]:.7f} e={f["S"]/f["IX"] if f["IX"]>1e-12 else float("nan"):.6f} W={[round(cmi(w.J(k),[3],[1],[0,2]),8) for k in (1,2,3,4)]} W̄={[round(cmi(w.J(k),[3],[1],[0]),8) for k in (1,2,3,4)]}'); return w
b2 = (0, 1)
print('Beispiele')
X('X1', (2, 2, 4), lambda w: [((w[2] % 2, b, 2*w[1]+c), 1) for b in b2 for c in b2])
X('X2', (2, 2, 3), lambda w: [((w[2]-1, b, 0), 4) for b in b2] if w[2] else ([((a, b, 1+x), 2) for a in b2 for b in b2 for x in b2][:0]+[((a, b, 1+x), 1) for a in b2 for b in b2 for x in b2] if w[1] == 0 else [((a, b, 0), 2) for a in b2 for b in b2]))
X('X3', (2, 2, 3), lambda w: [((w[0] ^ (w[2]-1), b, 0), 2) for b in b2] if w[2] else [((a, b, 1+w[1]), 1) for a in b2 for b in b2])
w = X('X4', (2, 2, 2), lambda w: [((w[1] ^ w[2], b, r), 1) for b in b2 for r in b2], [1, 3])
rho = np.einsum('a,b,c->abc', [.5, .5], [.5, .5], [.25, .75]); print('      X4, Schluessel 1/4,3/4: W̄_1=%.6f, 1-h(1/4)=%.6f; gerichtete Inf. (u) k=1: %.6f gegen W_1=1' % (cmi(w.J(1, rho), [3], [1], [0]), 1-h2(.25), w.pathinfo(1, np.full((2, 2, 2), 1/8))[1]))
X('X5 Relais', (2, 2, 2), lambda w: [((w[2], b, w[1]), 1) for b in b2])
fl = lambda x, y, p, q: p if x == y else q
tt = X('zwei Thermometer', (2, 2, 2), lambda w: [((a, b, r), fl(a, w[2], 3, 1)*fl(b, w[2], 3, 1)*fl(r, w[2], 3, 1)) for a in b2 for b in b2 for r in b2]); print('      I(Y1;Y2)=%.6f' % cmi(tt.pi, [0], [1]))
X('Thermometer vertauscht (1=e,2=y)', (2, 2, 1), lambda w: [((w[0], w[0], 0), 9), ((1-w[0], w[0], 0), 1)])
print('Gegenbeispiele des Pruefers')
# (i) W(rho)<=k*A2(rho) unter Gleichverteilung falsch: Teil 2 = (b, g), g=0 offen, g=1..3 wartet
def step(w):
    b, g = w[1] % 2, w[1]//2
    if g == 0: return [((b, x+2*gg, 0), 2) for x in b2 for gg in (1, 2, 3)]
    return [((a, b, 0), 6) for a in b2]
w = X('Schleuse', (2, 8, 1), step); u = np.full((2, 8, 1), 1/16)
print('      Schleuse, Gleichverteilung: A2(u)=%.6f, 2*A2(u)=%.6f < W_2(u)=%.6f=W̄_2(u)=%.6f' % (w.flows(u)['A2'], 2*w.flows(u)['A2'], cmi(w.J(2, u), [3], [1], [0, 2]), cmi(w.J(2, u), [3], [1], [0])))
# (ii) e <= 1-(1-I/H)/k ohne gleiche Groesse falsch: Teil 1=(y,z), y'=b, z' = z+Bern(1/10); Teil 2 frische Muenze
w = X('y neben eigenem Gedaechtnis', (4, 2, 1), lambda w: [((2*w[1]+z, b, 0), fl(z, w[0] % 2, 9, 1)) for z in b2 for b in b2])
print(f'  {time.time()-t0:.0f}s')
