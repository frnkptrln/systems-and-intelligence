"""local_info.py -- Teil 5 (optional): lokale Transferentropie und aktive Informationsspeicherung
(Lizier, Prokopenko & Zomaya 2008/2012) auf Raum-Zeit-Bildern; Vergleich Wandzellen / Abteilinneres.

Plug-in-Schaetzung ueber alle Raum-Zeit-Punkte (homogene Statistik), Geschichtslaenge k.
  a(i,t+1) = log2 p(x_{t+1} | x^(k)_t) / p(x_{t+1})
  T_L(i,t+1) = log2 p(x_{t+1} | x^(k)_t, x_{i-1,t}) / p(x_{t+1} | x^(k)_t)   (analog rechts)
Waende: Spalten, die zur Zeit t0 durch ein bewiesenes kuerzestes Wandwort festgelegt sind.
"""
import numpy as np, pandas as pd, os, sys
CODE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
import abteile as ab


def spacetime(rule, n, T, seed, eps=0.0):
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 2, n).astype(np.int64)
    rows = [x]
    for _ in range(T):
        l = np.roll(x, 1); r = np.roll(x, -1)
        x = (rule >> (4 * l + 2 * x + r)) & 1
        if eps > 0:
            x = x ^ (rng.random(n) < eps)
        rows.append(x)
    return np.array(rows, dtype=np.int64)


def local_measures(X, k, t_from):
    T1, n = X.shape
    # Geschichte bis t (inkl.), Ziel t+1
    H = np.zeros((T1, n), np.int64)
    for j in range(k):
        H[k - 1:] |= X[k - 1 - j:T1 - j] << j
    ts = np.arange(max(k - 1, t_from), T1 - 1)
    h = H[ts]; nxt = X[ts + 1]; sl = np.roll(X, 1, axis=1)[ts]; sr = np.roll(X, -1, axis=1)[ts]
    def cnt(*keys):
        code = np.zeros_like(keys[0])
        for kk, bits in keys:
            code = (code << bits) | kk
        return code
    hk = 1 << k
    c_hn = np.bincount((h * 2 + nxt).ravel(), minlength=2 * hk).astype(float)
    c_h = np.bincount(h.ravel(), minlength=hk).astype(float)
    c_n = np.bincount(nxt.ravel(), minlength=2).astype(float)
    N = nxt.size
    p_n_h = c_hn[h * 2 + nxt] / c_h[h]
    ais = np.log2(p_n_h / (c_n[nxt] / N))
    out = {'ais': ais}
    for name, s in (('teL', sl), ('teR', sr)):
        c_hsn = np.bincount(((h * 2 + s) * 2 + nxt).ravel(), minlength=4 * hk).astype(float)
        c_hs = np.bincount((h * 2 + s).ravel(), minlength=2 * hk).astype(float)
        out[name] = np.log2((c_hsn[(h * 2 + s) * 2 + nxt] / c_hs[h * 2 + s]) / p_n_h)
    return ts, out


def run(rules=(73, 108, 110, 37), n=2000, T=600, k=8, t0=100, seed=3, eps=0.0):
    pr = ab.proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    rows = []
    for rule in rules:
        X = spacetime(rule, n, T, seed, eps)
        wall = np.zeros(n, bool)
        if rule in pr:
            mw = min(pr[rule]); tab = ab.closure_table(pr[rule], mw)
            x0 = X[t0]
            for s0 in range(n):
                w = sum(int(x0[(s0 + j) % n]) << j for j in range(mw))
                cm = int(tab[w])
                for j in range(mw):
                    if (cm >> j) & 1:
                        wall[(s0 + j) % n] = True
        ts, M = local_measures(X, k, t0)
        te = M['teL'] + M['teR']
        for lab, mask in (('Wand', wall), ('Inneres', ~wall), ('alle', np.ones(n, bool))):
            if mask.sum() == 0:
                continue
            a = M['ais'][:, mask]; tt = te[:, mask]
            rows.append(dict(rule=rule, eps=eps, k=k, Zellen=lab, n_cells=int(mask.sum()), AIS_mean=a.mean(),
                             TE_mean=tt.mean(), TE_abs_mean=np.abs(tt).mean(), frac_TE_zero=(np.abs(tt) < 1e-9).mean()))
    return pd.DataFrame(rows)


if __name__ == '__main__':
    df = pd.concat([run(eps=0.0), run(eps=0.01)])
    df.to_csv(os.path.join(OUT, 'local_info.csv'), index=False)
    print(df.round(4).to_string())
