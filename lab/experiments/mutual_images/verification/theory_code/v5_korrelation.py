"""Abschnitt 8 und Gegenbeispiele zu den Wortfassungen."""
import random, time
from collections import Counter
from vt import *
t0 = time.time(); rnd = random.Random(99)
def indep_int(A):                         # exakt: Rang-1-Test einer Tafel aus Fractions/ints
    A = [list(r) for r in A]; r = [sum(x) for x in A]; c = [sum(x) for x in zip(*A)]; s = sum(r)
    return all(A[i][j]*s == r[i]*c[j] for i in range(len(r)) for j in range(len(c)))
def joint(M, pi, s1, s2, k):              # (Y1_t, Y2_{t+k}), exakt
    n = len(M); R = np.linalg.matrix_power(np.array(M, dtype=object), abs(k)); J = [[F(0)]*(max(s2)+1) for _ in range(max(s1)+1)]
    for x in range(n):
        for z in range(n):
            if R[x, z]: 
                if k >= 0: J[s1[x]][s2[z]] += pi[x]*int(R[x, z])
                else: J[s1[z]][s2[x]] += pi[x]*int(R[x, z])
    return J
def product_step(M, D, s1, s2):
    R = np.asarray(M)@ind([a*(max(s2)+1)+b for a, b in zip(s1, s2)], (max(s1)+1)*(max(s2)+1)); R = R.reshape(len(M), max(s1)+1, -1)
    return bool((R*D == R.sum(2)[:, :, None]*R.sum(1)[:, None, :]).all())
c = Counter(); st = list(itertools.product((0, 1), repeat=2)); s1 = [w[0] for w in st]; s2 = [w[1] for w in st]; Ps = partitions(4)
for M, D in half_kernels(4):
    pi = stat(M, D); o1, o2 = not sealed(M, s1), not sealed(M, s2); pr = product_step(M, D, s1, s2); I0 = not indep_int(joint(M, pi, s1, s2, 0)); lag = any(not indep_int(joint(M, pi, s1, s2, k)) for k in range(-3, 4))
    c['korreliert gleichzeitig'] += I0; c['  Teil 1 offen'] += I0 and o1; c['  Teil 2 offen'] += I0 and o2; c['  beide zu, gem. Rauschen'] += I0 and not o1 and not o2 and not pr
    c['V 8.1c'] += (I0 or lag) and not (o1 or o2) and pr; c['korreliert bei Versatz -3..3'] += lag; c['korreliert bei Versatz 0..3'] += any(not indep_int(joint(M, pi, s1, s2, k)) for k in range(4)); c['korreliert bei Versatz 0..-3'] += any(not indep_int(joint(M, pi, s1, s2, -k)) for k in range(4))
    sl = [p for p in Ps if sealed(M, p)]
    for p, q in itertools.combinations(sl, 2):
        if len(set(zip(p, q))) == (max(p)+1)*(max(q)+1) and product_step(M, D, p, q):
            c['8.1a Paare'] += 1; c['V 8.1a'] += any(not indep_int(joint(M, pi, p, q, k)) for k in range(-3, 4))
print('8.1 auf 2325 Kernen', dict(c), f'{time.time()-t0:.0f}s', flush=True)
c = Counter(); st = list(itertools.product((0, 1), repeat=4))
for _ in range(300):                      # 8.1(b)
    pa = [sorted(rnd.sample(range(4), rnd.choice([1, 1, 2]))) for _ in range(4)]; tab = [{k: rnd.randint(1, 5) for k in itertools.product((0, 1), repeat=len(p))} for p in pa]
    def an(v):
        S = {v}; q = [v]
        for x in q: q += [u for u in pa[x] if u not in S]; S |= set(pa[x])
        return S
    M, D = prod_kernel(st, lambda w: [(z, math.prod(t[tuple(w[u] for u in p)] if z[v] else 6-t[tuple(w[u] for u in p)] for v, (p, t) in enumerate(zip(pa, tab)))) for z in st])
    if an(0) & an(1): c['Vorfahren gemeinsam'] += 1; continue
    pi = stat(M, D); c['disjunkt'] += 1; c['V 8.1b'] += any(not indep_int(joint(M, pi, [w[0] for w in st], [w[1] for w in st], k)) for k in range(-2, 3))
print('8.1(b)', dict(c), f'{time.time()-t0:.0f}s', flush=True)
def world(sh, step):
    s = list(itertools.product(*map(range, sh))); M, D = prod_kernel(s, step); assert irreducible(M); return s, M, D, stat(M, D)
MI = lambda J: (lambda A: (lambda A: H(A.sum(0))+H(A.sum(1))-H(A))(A/A.sum()))(np.array([[float(x) for x in r] for r in J]))
b2 = (0, 1)
def rep(name, sh, step):
    s, M, D, pi = world(sh, step); s1, s2 = [w[0] for w in s], [w[1] for w in s]; n = len(s); P = np.array([float(x) for x in pi]); K = M/D
    J = P.reshape(sh+(1,)*len(sh))*K.reshape(sh+sh); N = len(sh); R = list(range(2, N))
    d12 = cmi(J, [N], [1], [0]+R); d21 = cmi(J, [N+1], [0], [1]+R)
    print(f'  {name}: n={n} I(Y1_t;Y2_t)={MI(joint(M,pi,s1,s2,0)):.6f} abgeschottet {sealed(M,s1)},{sealed(M,s2)} Schritt Produkt {product_step(M,D,s1,s2)} direkter Fluss 2->1 {d12:.6f}, 1->2 {d21:.6f}'
          + (f' I(Y1;Y2|R_t)={cmi(P.reshape(sh),[0],[1],R):.6f}' if N > 2 else '')); return s, M, D, pi
fl = lambda x, y, p, q: p if x == y else q
rep('8.2a Fluss', (2, 2), lambda w: [((w[1], b), fl(b, w[1], 9, 1)) for b in b2])
rep('8.2a Quelle', (2, 2, 2), lambda w: [((a, b, r), fl(a, w[2], 99, 1)*fl(b, w[2], 99, 1)*fl(r, w[2], 9, 1)) for a in b2 for b in b2 for r in b2])
rep('8.2a Rauschen', (2, 2), lambda w: [((x, x), 18) for x in b2]+[((a, b), 1) for a in b2 for b in b2])
s, M, D, pi = rep('8.2c Kollider', (2, 2, 2), lambda w: [((a, b, r), fl(r, w[0] ^ w[1], 9, 1)) for a in b2 for b in b2 for r in b2])
J = np.array([float(x) for x in pi]).reshape(2, 2, 2, 1, 1, 1)*(M/D).reshape((2,)*6); print('     I(Y1_t;Y2_t|R_{t+1})=%.6f' % cmi(J, [0], [1], [5]))
print('  8.2d 12-Kreis: I=%.6f, gegeben c mod 2: %.6f' % (MI([[sum(1 for x in range(12) if x % 4 == a and x % 6 == b) for b in range(6)] for a in range(4)] and [[F(sum(1 for x in range(12) if x % 4 == a and x % 6 == b), 12) for b in range(6)] for a in range(4)]),
      cmi(np.array([[[sum(1 for x in range(12) if x % 4 == a and x % 6 == b and x % 2 == g)/12 for g in b2] for b in range(6)] for a in range(4)]), [0], [1], [2])))
rep('2.4 Tausch: wechselseitig verlustfrei, aber', (2, 2), lambda w: [((w[1], 1-w[0]), 1)])
# 8.2(b): Folge I(Y1;Y2|R_{t-T:t-1}) und exakte Identitaet
def screen(name, k1, k2, kr, Dn, T=10):
    st3 = list(itertools.product(b2, repeat=3)); M, D = prod_kernel(st3, lambda w: [((a, b, r), k1(w[0], w[2], a)*k2(w[1], w[2], b)*kr(w[2], r)) for a in b2 for b in b2 for r in b2]); assert irreducible(M)
    pi = np.array([float(x) for x in stat(M, D)]).reshape(2, 2, 2); K = (M/D).reshape((2,)*6); G = pi.reshape(1, 2, 2, 2); out = [cmi(pi, [0], [1])]
    for t in range(1, T+1):
        G = np.einsum('habr,abrxyz->hrxyz', G, K).reshape(-1, 2, 2, 2); A = G.sum(3); out.append(sum((lambda m: H(m.sum(0))+H(m.sum(1))-H(m)-H([m.sum()]))(m) for m in A))
    # exakt: Bahn-Tafel t=1..3, gegeben r0..r3,a0,b0
    pf = [[x for x in r] for r in np.array(stat(M, D), dtype=object).reshape(4, 2)]; ok = True; p0 = np.array(stat(M, D), dtype=object).reshape(2, 2, 2)
    MM = M.reshape((2,)*6)
    for a0, b0, r0, r1, r2, r3 in itertools.product(b2, repeat=6):
        tb = [[p0[a0, b0, r0]*int(MM[a0, b0, r0, a[0], b[0], r1])*int(MM[a[0], b[0], r1, a[1], b[1], r2])*int(MM[a[1], b[1], r2, a[2], b[2], r3]) for b in itertools.product(b2, repeat=3)] for a in itertools.product(b2, repeat=3)]
        ok &= indep_int(tb)
    print(f'  8.2b {name}:', ['%.6g' % abs(x) for x in out], 'Identitaet t=3 exakt:', ok)
e4 = lambda r, z: fl(r, z, 3, 1)
screen('zwei Thermometer', lambda a, r, x: e4(r, x), lambda b, r, x: e4(r, x), e4, 64)
screen('faule Kopierer', lambda a, r, x: 2*(x == r)+2*(x == a), lambda b, r, x: (x == r)+3*(x == b), e4, 64)
print('Gegenbeispiele des Pruefers')
# Teil 2: b wird auf 0/1 gesetzt oder bleibt; der Rest empfaengt dasselbe Rauschen (mit Fehler 1/10), hoert b nicht; Teil 1 liest den Rest.
def g(w):
    out = []
    for act in ('0', '1', 'bleibt'):
        nb = {'0': 0, '1': 1, 'bleibt': w[1]}[act]
        for r in b2: out.append(((w[2], nb, r), 5 if act == 'bleibt' else fl(r, int(act), 9, 1)))
    return out
s, M, D, pi = rep('Rauschen Teil2-Rest, dann Fluss Rest->1', (2, 2, 2), g)
L = np.array(M).reshape(2, 2, 2, 2, 2, 2)
print('     Rest hoert Teil 2 nicht:', bool((L.sum((3, 4))[:, 0] == L.sum((3, 4))[:, 1]).all()), '; Teil 2 abgeschottet (hoert nichts):', sealed(M, [w[1] for w in s]), '; W^{1<-2}_k=0 k=1..8:', all(bool((X[:, 0] == X[:, 1]).all()) for X in [(np.linalg.matrix_power(M, k)@ind([w[0] for w in s])).reshape(2, 2, 2, 2) for k in range(1, 9)]), '; W^{2<-1}_k=0:', all(bool((X[0] == X[1]).all()) for X in [(np.linalg.matrix_power(M, k)@ind([w[1] for w in s])).reshape(2, 2, 2, 2) for k in range(1, 9)]), '; I bei Versatz -3..3:', [round(MI(joint(M, pi, [w[0] for w in s], [w[1] for w in s], k)), 6) for k in range(-3, 4)], '; pi>0:', min(pi) > 0)
print(f'{time.time()-t0:.0f}s')
