"""2.3/2.4 auf deterministischen Kreisen Z_n, n=3..7, alle geordneten Faktorpaare. Schneller Weg: v ist gehalten von u bei k
und umgekehrt <=> Partition(v) = Partition(u) um k verschoben (2.3(a),(d)); fuer n<=5 zusaetzlich direkt geprueft."""
from vt import *
from collections import Counter
def canon(l):
    d = {}; return tuple(d.setdefault(x, len(d)) for x in l)
for n in range(3, 8):
    P = partitions(n); S = set(P); c = Counter(Paare=len(P)**2)
    for u in P:
        orb = {}
        for k in range(n): orb.setdefault(canon([u[(x+k) % n] for x in range(n)]), []).append(k)
        for v, ks in orb.items():
            c['wechselseitig'] += 1; c['verschieden'] += v != u
            f = len(set(zip(u, v))) == (max(u)+1)*(max(v)+1); c['frei'] += f
            vs = [k for k in range(n) if canon([v[(x+k) % n] for x in range(n)]) == u]
            c['frei (1,1)'] += f and 1 in ks and 1 in vs
            sh = lambda w: is_fun(w, [w[(x+1) % n] for x in range(n)])
            if v != u: c['V (f)'] += sh(u) or sh(v)
    if n <= 5:
        m = sum(1 for u in P for v in P if any(is_fun([u[(x+k) % n] for x in range(n)], v) for k in range(n)) and any(is_fun([v[(x+k) % n] for x in range(n)], u) for k in range(n)))
        c['direkt gezaehlt'] = m
    print(n, dict(c))
