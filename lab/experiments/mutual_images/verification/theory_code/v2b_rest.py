"""q=9 mit p=27 (offener Punkt 5); zufaellige periodische Kerne mit Zufall in den Klassen (2.3); Beispiele 2.3(i), 2.4 mit Rest, verrauschter Tausch."""
import random
from collections import Counter
from vt import *
exec(open('v2_uhren.py').read().split("print('A.")[0].split('t0 = time.time()')[1])
import sys; sys.setrecursionlimit(10000); rnd = random.Random(7)
def search():
    while True:                         # 27 Kanten (t,t',d) in 3 geschlossene Zuege der Laenge 9 mit Summe 1 mod 3
        E = set(itertools.product(range(3), range(3), range(3))); T = []
        for r in range(3):
            v = s = rnd.randrange(3); tr = []
            for _ in range(9):
                ch = [e for e in E if e[0] == v]
                if not ch: break
                e = rnd.choice(ch); E.remove(e); tr.append(e); v = e[1]
            if len(tr) < 9 or v != s or sum(e[2] for e in tr) % 3 != 1: break
            T.append(tr)
        if len(T) == 3: return T
T = search(); u = [None]*81
for r, tr in enumerate(T):
    x = 0
    for i in range(27): t, _, d = tr[i % 9]; u[r+3*i] = 3*t+x % 3; x += d
v = [u[(c+3) % 81] for c in range(81)]
assert len(set(zip(u, v))) == 81
print('q=9: geschlossene Zweiteilwelt mit p =', lagp(u), '; Versaetze', offs(u, v), offs(v, u), '; Folge', ''.join(map(str, u)))
def lossless(M, h, tg, k):   # haelt h das Ziel tg bei Versatz k?
    R = np.linalg.matrix_power((np.asarray(M) > 0).astype(np.int64), abs(k)) > 0
    prs = [(x, z) for x, z in zip(*np.nonzero(R))]
    return is_fun([h[z] for x, z in prs], [tg[x] for x, z in prs]) if k >= 0 else is_fun([h[x] for x, z in prs], [tg[z] for x, z in prs])
c = Counter()
for _ in range(400):
    d = rnd.choice([2, 3, 4]); n = rnd.randint(d+1, 7); cl = list(range(d))+[rnd.randrange(d) for _ in range(n-d)]
    M = np.zeros((n, n), np.int64)
    for x in range(n):
        for z in range(n):
            if cl[z] == (cl[x]+1) % d: M[x, z] = rnd.choice([0, 1, 1, 2])
    if not irreducible(M) or phase(M)[0] != d: continue
    ph = phase(M)[1]; c['Kerne'] += 1; Ps = partitions(n)
    if len(Ps) > 210: Ps = rnd.sample(Ps, 210)+[p for p in Ps if is_fun(ph, p)]
    LL = {}
    R = {k: np.linalg.matrix_power((M > 0).astype(np.int64), k) > 0 for k in range(5)}
    Sg = [ind(p, n) for p in Ps]; SS = np.stack(Sg)
    for k in range(-4, 5):
        G = R[k].T if k >= 0 else R[-k]
        LL[k] = (np.einsum('ixa,xy,jyb->ijab', SS, G.astype(np.int64), SS, optimize=True) > 0).sum(-1).max(-1) <= 1
    for k in LL:
        for l in LL:
            if k+l == 0: continue
            for i, j in zip(*np.nonzero(LL[k] & LL[l].T)):
                c['wechselseitig'] += 1; ok = is_fun(ph, Ps[i]) and is_fun(ph, Ps[j]) and max(Ps[i]) == max(Ps[j]); c['Verletzung 2.3'] += not ok
                if len(set(zip(Ps[i], Ps[j]))) == (max(Ps[i])+1)**2: c['frei'] += 1; c['Verletzung |m|>=q'] += abs(k+l) < max(Ps[i])+1
                if set(zip(Ps[i], Ps[j])) and not (is_fun(Ps[i], Ps[j]) and is_fun(Ps[j], Ps[i])):
                    c['verschieden'] += 1; c['Verletzung (f)'] += sealed(M, Ps[i]) or sealed(M, Ps[j])
print(dict(c))
def info(M, D, s1, s2, name, ks):
    pi = np.array([float(x) for x in stat(M, D)]); K = M/D; a, b = max(s1)+1, max(s2)+1
    print(name, 'h(K)=%.6f' % sum(pi[x]*H(K[x]) for x in range(len(pi))), 'Periode', phase(M)[0], 'pi', [str(x) for x in stat(M, D)][:8])
    I = lambda J: H(J.sum(0))+H(J.sum(1))-H(J)
    J0 = ind(s1).T@np.diag(pi)@ind(s2); JJ = [ind(s).T@(pi[:, None]*K)@ind(s) for s in (s1, s2)]
    Ix = [H(pi@K@ind(s))-sum(pi[x]*H(K[x]@ind(s)) for x in range(len(pi))) for s in (s1, s2)]
    print('   H=%.6f/%.6f I=%.6f e=%s abgeschottet %s' % (H(J0.sum(1)), H(J0.sum(0)), I(J0), ['%.6f' % (I(j)/x) if x > 1e-12 else '-' for j, x in zip(JJ, Ix)], [sealed(M, s1), sealed(M, s2)]))
    for k in ks:
        J = pi[:, None]*np.linalg.matrix_power(K, k)
        A = ind(s1).T@J.T@ind(s2); B = ind(s2).T@J.T@ind(s1); S1 = ind(s1).T@J.T@ind(s1)
        print(f'   k={k}: L12={H(A)-H(A.sum(1)):.6g} L21={H(B)-H(B.sum(1)):.6g} Selbstvergessen1={H(S1)-H(S1.sum(1)):.6g} exakt {lossless(M,s1,s2,k)},{lossless(M,s2,s1,k)}')
M = np.array([[0,0,0,2],[0,0,0,2],[1,1,0,0],[0,0,2,0]]); info(M, 2, (0,0,0,1), (0,0,1,0), '2.3(i)', [1, 2, 3])
st = list(itertools.product((0, 1), repeat=2))
for e in (2, 4, 10, 100, 1000):
    M, D = prod_kernel(st, lambda w: [((w[1]^n, 1-w[0]^m), (e-1 if not n else 1)*(e-1 if not m else 1)) for n in (0, 1) for m in (0, 1)])
    info(M, D, [w[0] for w in st], [w[1] for w in st], f'verrauschter Tausch eps=1/{e}: h(eps)={h2(1/e):.6g}, h(2eps(1-eps))={h2(2/e*(1-1/e)):.6g}', [1, 2])
for e in (10, 1000):
    M, D = prod_kernel(st, lambda w: [((w[1], w[1]), e-1), ((w[1], 1-w[1]), 1)])
    info(M, D, [w[0] for w in st], [w[1] for w in st], f'Thermometer eps=1/{e}, h={h2(1/e):.6g}', [1, 2])
st = list(itertools.product((0, 1), repeat=3)); M, D = prod_kernel(st, lambda w: [((w[1], 1-w[0], r), 1) for r in (0, 1)])
info(M, D, [w[0] for w in st], [w[1] for w in st], 'Tausch neben Muenze', [1, 2])
src = open('v2_uhren.py').read(); exec(src[src.index('def debruijn'):src.index('for q, N in [(2, 2), (2, 3), (2, 4), (2, 5)')])
print('q=9, de Bruijn N=2: p =', lagp(debruijn(9, 2)))
