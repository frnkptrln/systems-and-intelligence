"""2.3(d)-(i), 2.4, 2.5, 7.1-7.3; Verschaerfung |m|>=q fuer freie Teile mit beliebigem Rest; Schranke 7.3 bei N>=3."""
import random, time
from collections import Counter
from vt import *
t0 = time.time()
def offs(u, v):  # Versaetze k mod P, bei denen u (Halter) v haelt: v(c)=f(u(c+k))
    P = len(u); return [k for k in range(P) if is_fun([u[(c+k) % P] for c in range(P)], v)]
def lagp(u):     # kleinster Zeitabstand p>=1 mit u(c+p) Funktion von u(c)
    P = len(u); return next(j for j in range(1, P+1) if is_fun(u, [u[(c+j) % P] for c in range(P)]))
print('A. alle zyklischen Ordnungen geschlossener Welten')
for sz in [(2, 2), (3, 3), (2, 3), (2, 4), (2, 2, 2)]:
    Om = list(itertools.product(*map(range, sz))); c = Counter(); N = len(sz)
    for perm in itertools.permutations(Om[1:]):
        cyc = (Om[0],)+perm; P = len(cyc); u = [[w[i] for w in cyc] for i in range(N)]; c['Ordnungen'] += 1
        o = {(i, j): offs(u[i], u[j]) for i in range(N) for j in range(N) if i != j}
        mut = [(i, j) for i in range(N) for j in range(i+1, N) if o[i, j] and o[j, i]]
        rt = lambda i, j: min((a or P)+(b or P) for a in o[i, j] for b in o[j, i])
        if len(mut) == N*(N-1)//2:
            ps = {lagp(x) for x in u}; p = ps.pop(); assert not ps
            c['alle wechselseitig'] += 1; c[f'  p={p}, Rundweg={min(rt(i, j) for i, j in mut)}'] += 1
            for (i, j) in o: assert len({k % p for k in o[i, j]}) == 1 and len(o[i, j]) == P//p
            for i, j, l in itertools.permutations(range(N), 3): assert (o[i, j][0]+o[j, l][0]-o[i, l][0]) % p == 0
            if N == 2: c[f'  Versatz(1,1): {1 in o[0,1] and 1 in o[1,0]}'] += 1
        elif mut: c['nur manche'] += 1; assert len(mut) == 1; c[f'  Paar neben Rest: Rundweg {rt(*mut[0])}'] += 1
    print('  ', sz, dict(c), f'{time.time()-t0:.0f}s', flush=True)
print('B. p=q in geschlossener Zweiteilwelt, u1(j+q i)=al_j+i, vollstaendig')
for q in (2, 3, 4, 5, 6):
    al = np.array(list(itertools.product(range(q), repeat=q))); n = 0; ks = set()
    for k in range(q*q):
        j = np.arange(q); i2 = (j+k) % q; w = (j+k)//q; d = (al[:, i2]-al+w) % q
        ok = (np.sort(d, 1) == np.arange(q)).all(1).sum(); n += int(ok); ks |= {k % q} if ok else set()
    print(f'   q={q}: Loesungen (al,k mod q^2) {n}, k mod q in {ks}')
for q in (2, 4, 6, 8, 10):
    a = [0]*(q//2)+list(range(q//2)); u = [(c//q-a[c % q]) % q for c in range(q*q)]; v = [u[(c+q//2) % (q*q)] for c in range(q*q)]
    assert len(set(zip(u, v))) == q*q and lagp(u) == q and q//2 in offs(u, v) and q//2 in offs(v, u)
print('   Konstruktion 2.5(c) fuer q=2,4,6,8,10 bestaetigt')
print('C. de Bruijn (7.2) mit eigener Erzeugung (gieriger Algorithmus)')
def debruijn(q, N):
    s = [0]*N; seen = {tuple(s)}
    while True:
        for x in range(q-1, -1, -1):
            w = tuple((s+[x])[-N:])
            if w not in seen: seen.add(w); s.append(x); break
        else: break
    s = s[:q**N]; assert len({tuple((s+s)[i:i+N]) for i in range(q**N)}) == q**N; return s
for q, N in [(2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (4, 2), (5, 2)]:
    s = debruijn(q, N); P = q**N; u = [[s[(c+i) % P] for c in range(P)] for i in range(N)]
    for i in range(N):
        for j in range(N):
            if i != j: assert (j-i) % P in offs(u[i], u[j])
    pr = Counter((s[c], s[(c+1) % P]) for c in range(P)); assert set(pr.values()) == {P//q**2}
    print(f'   q={q},N={N}: ok, p={lagp(s)}, kleinste Versaetze 1<-2: {offs(u[0],u[1])[0]}, 2<-1: {offs(u[1],u[0])[0]}')
for j in (1, 2, 3):   # 4.3(c)
    s = debruijn(2, 2*j); P = 4**j; b = lambda c: tuple(s[(c+i) % P] for i in range(j)); u = [b(c) for c in range(P)]; v = [b(c+j) for c in range(P)]
    I = lambda x, y: H(list(Counter(x).values()/np.float64(P)) if 0 else [z/P for z in Counter(x).values()])+H([z/P for z in Counter(y).values()])-H([z/P for z in Counter(zip(x, y)).values()])
    n1 = u[1:]+u[:1]; print(f'   4.3(c) j={j}: e={I(n1,u)/H([z/P for z in Counter(n1).values()]):.6f}, Versaetze 1<-2 {offs(u,v)[0]}, 2<-1 {offs(v,u)[0]}')
print('D. Verschaerfung: freie Teile, beliebiger Rest (Uhr der Laenge P, u:Z_P->Z_q, v=u(.+k)): p>=q ?')
for q, Pm in [(2, 14), (3, 12)]:
    res = Counter()
    for P in range(q*q, Pm+1):
        U = np.indices((q,)*(P-1), dtype=np.int8).reshape(P-1, -1).T; U = np.hstack([np.zeros((len(U), 1), np.int8), U])
        pp = np.zeros(len(U), int)                       # kleinster Selbstbestimmungsabstand
        for j in range(P, 0, -1):
            Vv = np.roll(U, -j, 1); m = np.zeros((len(U), q), int)
            code = U*q+Vv; bits = np.bitwise_or.reduce(1 << code.astype(np.int64), 1)
            ok = np.ones(len(U), bool)
            for a in range(q):
                r = (bits >> (a*q)) & ((1 << q)-1); ok &= (r & (r-1)) == 0
            pp[ok] = j
        for k in range(1, P):
            code = U*q+np.roll(U, -k, 1); bits = np.bitwise_or.reduce(1 << code.astype(np.int64), 1); fr = bits == (1 << (q*q))-1
            for p, n in zip(*np.unique(pp[fr], return_counts=True)): res[(P, int(p))] += int(n)
    ps = sorted({p for _, p in res}); print(f'   q={q}, P bis {Pm}: freie wechselseitige Paare {sum(res.values())}, vorkommende p: {ps}, kleinstes p={ps[0]}; (P,p) mit p<=q+2: {[x for x in sorted(res) if x[1]<=q+2]}', flush=True)
def orbits(phi):
    q = len(phi); seen = set(); n = 0
    for x in itertools.product(range(q), repeat=2):
        if x not in seen:
            n += 1
            while x not in seen: seen.add(x); x = (phi[x[0]], phi[x[1]])
    return n
for q in range(2, 9):
    o = Counter(orbits(f) for f in itertools.permutations(range(q)))
    print(f'   Bahnen von phi x phi ueber alle Permutationen von {q}: Minimum {min(o)} (= q: {min(o)==q}), so oft wie q-Zyklen: {o[q]} von {math.factorial(q-1)}')
# Beispiel q=3, m=4 mit Rest: Uhr der Laenge 12
for a in itertools.product(range(3), repeat=4):
    u = [(a[c % 4]+c//4) % 3 for c in range(12)]
    ks = [k for k in range(1, 4) if len({(u[c], u[(c+k) % 12]) for c in range(12)}) == 9]
    if ks: v = [u[(c+ks[0]) % 12] for c in range(12)]; print('   q=3 mit Rest, Folge', u, 'k', offs(u, v), 'l', offs(v, u), 'p', lagp(u)); break
print('E. 7.3: wird p=q^(N-1) fuer N>=3 angenommen?')
def closed_ok(u, th):
    P = len(u); return len({tuple(u[(c+t) % P] for t in th) for c in range(P)}) == P
for q, N in [(2, 3), (2, 4), (3, 3)]:
    p = q**(N-1); sol = 0; ex = None
    A = np.array(list(itertools.product(range(q), repeat=p-1))); A = np.hstack([np.zeros((len(A), 1), int), A])
    for ks in itertools.combinations(range(1, p), N-1):
        code = np.zeros_like(A)
        for k in ks:
            j = np.arange(p); code = code*q+(A[:, (j+k) % p]-A+(j+k)//p) % q
        ok = (np.sort(code, 1) == np.arange(p)).all(1); sol += int(ok.sum())
        if ok.any() and ex is None: ex = (ks, A[np.argmax(ok)].tolist())
    print(f'   q={q},N={N}: Loesungen {sol}, Beispiel (Versaetze, al) {ex}')
    if ex:
        ks, a = ex; u = [(a[c % p]+c//p) % q for c in range(p*q)]; th = (0,)+ks
        assert closed_ok(u, th) and lagp(u) == p; vs = [[u[(c+t) % (p*q)] for c in range(p*q)] for t in th]
        o = {(i+1, j+1): offs(vs[i], vs[j]) for i in range(N) for j in range(N) if i != j}
        print('      Folge', ''.join(map(str, u)), 'Weltzyklus eindeutig:', True, 'Halteversaetze', o, 'Rundwege', {(i, j): min(a+b for a in o[i, j] for b in o[j, i]) for (i, j) in o if i < j})
def trails(q):   # Kanten Z_q x Z_q in q geschlossene Zuege der Laenge q, Summe = 1 mod q -> p=q^2 bei N=3
    E = set(itertools.product(range(q), repeat=2)); out = []
    def walk(st, path):
        if len(path) == q:
            if (path[-1], path[0]) in E and sum(path) % q == 1:
                E.remove((path[-1], path[0])); out.append(path[:])
                if step(): return True
                out.pop(); E.add((path[-1], path[0]))
            return False
        for y in range(q):
            e = (path[-1], y)
            if e in E:
                E.remove(e)
                if walk(st, path+[y]): return True
                E.add(e)
        return False
    def step():
        if not E: return True
        x = min(E)[0]; return walk(x, [x])
    return out if step() else None
for q in (2, 3, 4, 5, 6):
    T = trails(q)
    if not T: print(f'   N=3, q={q}: keine Zerlegung in Zuege'); continue
    P = q**3; u = [0]*P
    for r, inc in enumerate(T):
        x = 0
        for i in range(q*q): u[r+q*i] = x % q; x += inc[i % q]
    assert closed_ok(u, (0, q, 2*q)) and lagp(u) == q*q
    print(f'   N=3, q={q}: p=q^2={q*q} angenommen, Positionen 0,{q},{2*q}; Zuege {T}; Folge {"".join(map(str, u))}')
print(f'{time.time()-t0:.0f}s')
