"""Pruefer, Regel 37: Zusatzrechnungen (Eindringtiefe je Wellenlaenge, Trefferquote zufaelliger
Ergaenzungen, kompakte exakte Zeugen im Lichtkegel). Eigene Implementierung.
Ergebnisse: r37_zeugen_kompakt.json; Konsolenausgabe."""
import numpy as np, json, os

tab = np.array([(37 >> i) & 1 for i in range(8)], dtype=np.uint8)
def F(x): return tab[4 * np.roll(x, 1) + 2 * x + np.roll(x, -1)]
def step_open(seg): return tab[4 * seg[:-2] + 2 * seg[1:-1] + seg[2:]]
W = '###.#.#.....#...####.'
def s2a(s): return np.array([1 if c in '#1' else 0 for c in s], dtype=np.uint8)

# 1) Eindringtiefe eines Wellenzugs aus k Perioden in einen Nullbereich (beste Rotation)
for k in [1, 2, 3, 4, 5, 6, 8, 12]:
    best = None
    for rot in range(21):
        pat = W[rot:] + W[:rot]
        left = np.concatenate([s2a(pat)] * k); L0 = len(left)
        x = np.zeros(L0 + 2000, dtype=np.uint8); x[:L0] = left; x = np.roll(x, 600)
        start = 600 + L0; d = 0; dep = {}
        for t in range(1, 1201):
            x = F(x); dev = np.nonzero(x[start:start + 400] != t % 2)[0]
            if len(dev): d = max(d, dev.max() + 1)
            if t in (60, 200, 1200): dep[t] = d
        if best is None or dep[1200] > best[1][1200]: best = (rot, dep)
    print(f'k={k:2d} ({21*k:4d} Zellen): Tiefe bis t=60: {best[1][60]}, t=200: {best[1][200]}, t=1200: {best[1][1200]}')

# 2) Trefferquote zufaelliger zweiseitiger Ergaenzungen im Lichtkegel
def frac(word, col, T, nsamp, seed=0):
    rng = np.random.default_rng(seed); m = len(word); wv = s2a(word)
    left = T - col; right = T - (m - 1 - col)
    Z = np.zeros((1, left + m + right), dtype=np.uint8); Z[:, left:left + m] = wv; cz = left + col; ref = [Z[0, cz]]
    for t in range(1, T + 1): Z = tab[4 * Z[:, :-2] + 2 * Z[:, 1:-1] + Z[:, 2:]]; cz -= 1; ref.append(Z[0, cz])
    ref = np.array(ref, dtype=np.uint8); hits = 0; done = 0
    while done < nsamp:
        b = min(20000, nsamp - done)
        X = rng.integers(0, 2, (b, left + m + right), dtype=np.uint8); X[:, left:left + m] = wv
        c = left + col; tr = np.empty((b, T + 1), dtype=np.uint8); tr[:, 0] = X[:, c]
        for t in range(1, T + 1): X = tab[4 * X[:, :-2] + 2 * X[:, 1:-1] + X[:, 2:]]; c -= 1; tr[:, t] = X[:, c]
        hits += int((tr != ref).any(axis=1).sum()); done += b
    return hits / nsamp
for word, col in [('111111111', 4), ('00000000000', 5)]:
    for T in [22, 40, 64, 128]:
        print(word, col, 'T=', T, 'Trefferquote:', frac(word, col, T, 200000 if T <= 64 else 60000))

# 3) kompakte exakte Zeugen (Lichtkegel, ausserhalb beliebig)
def traj(left, word, right, col, T):
    s = s2a(left + word + right); c = len(left) + col; tr = [int(s[c])]
    assert T <= min(len(left) + col, len(right) + len(word) - 1 - col)
    for t in range(1, T + 1): s = step_open(s); c -= 1; tr.append(int(s[c]))
    return tr
out = {}
a = traj('00010110010110', '111111111', '01011110100000', 4, 18); b = traj('0' * 14, '111111111', '0' * 14, 4, 18)
out['1^9 Spalte 4'] = dict(links='00010110010110', rechts='01011110100000', Referenz='Nullen', erste_Abweichung=[t for t in range(19) if a[t] != b[t]][0])
Wb = W.replace('#', '1').replace('.', '0')
for col in [4, 5, 6]:
    best = None
    for k in range(1, 6):
        for r in range(21):
            left = (Wb[r:] + Wb[:r]) * k; T = min(len(left) + col, 200); right = '0' * T
            a = traj(left, '0' * 11, right, col, T); b = traj('0' * len(left), '0' * 11, right, col, T)
            d = [t for t in range(T + 1) if a[t] != b[t]]
            if d and (best is None or (len(left), d[0]) < best[:2]): best = (len(left), d[0], left)
        if best: break
    out[f'0^11 Spalte {col}'] = dict(links=best[2], rechts='Nullen', Referenz='Nullen', erste_Abweichung=best[1])
for k_, v in out.items(): print(k_, v)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r37_zeugen_kompakt.json'), 'w'), indent=1, ensure_ascii=False)
