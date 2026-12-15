"""Pruefer: Abteile auf Ringen, eigene Implementierung (nicht abteile.py / walls.c).

- Ring n=2000, Dichte 1/2, eigene Saaten (numpy default_rng, Saaten 9001..9008), t0=1000.
- Wandzellen zur Zeit t0: Zellen, die von einem Vorkommen eines kanonischen bewiesenen
  (Wort, Spalte)-Paars (Laenge m_min; canonical_walls.json, von wallprove bewiesen) als Spalte
  getroffen werden.
- Abteil: maximaler Lauf von Nicht-Wandzellen (zyklisch).
- Perioden im Fenster [t0+1000, t0+3000), kleinste Periode <= 1000 (sonst -1).
- Regel 73: zusaetzlich exakte Periode jedes Abteils durch Isolation (Randwerte 0) und Brent.
- Taub-Pruefung (Regeln 73, 108, 33): je Ring bis zu 30 Abteile; alles ausserhalb von Abteil
  und den beiden bescheinigenden Wandwort-Vorkommen wird neu gewuerfelt, 3000 Schritte, Vergleich
  der Abteilbahn (und der Wandspalten).
"""
import numpy as np, json, sys, csv, time

def mktab(rule):
    return np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)

def step(x, tab):
    return tab[4 * np.roll(x, 1, axis=-1) + 2 * x + np.roll(x, -1, axis=-1)]

def wall_mask(x, pairs):
    """x: 1D ring state. pairs: list of (word, col). returns bool mask of wall cells and, per cell,
    one certifying occurrence (start index, length) for later use."""
    n = len(x)
    mask = np.zeros(n, bool)
    cert = {}
    for (w, p) in pairs:
        m = len(w)
        wa = np.array([int(c) for c in w], dtype=np.uint8)
        ok = np.ones(n, bool)
        for q in range(m):
            ok &= (np.roll(x, -q) == wa[q])  # ok[i]: word starts at i
        starts = np.nonzero(ok)[0]
        for s in starts:
            c = (s + p) % n
            mask[c] = True
            if c not in cert:
                cert[c] = (s, m)
    return mask, cert

def compartments(mask):
    n = len(mask)
    if mask.all():
        return []
    if not mask.any():
        return [(0, n)]  # whole ring, no wall
    # rotate so that index 0 is a wall
    first_wall = int(np.argmax(mask))
    comps = []
    i = 0
    while i < n:
        j = (first_wall + i) % n
        if not mask[j]:
            start = j; length = 0
            while not mask[(first_wall + i) % n] and i < n:
                length += 1; i += 1
            comps.append((start, length))
        else:
            i += 1
    return comps

def period_of(codes, maxp=1000):
    T = len(codes)
    cands = np.nonzero(codes[1:maxp + 1] == codes[0])[0] + 1
    for P in cands:
        if P >= T: break
        if np.array_equal(codes[P:], codes[:T - P]):
            return int(P)
    return -1

def rows_to_codes(sub):
    # sub: (T, s) uint8 -> hashable codes per row
    if sub.shape[1] == 0:
        return np.zeros(sub.shape[0], dtype=np.int64)
    packed = np.packbits(sub, axis=1)
    # combine bytes into a single hash via polynomial with python ints only if needed
    if packed.shape[1] <= 8:
        pad = np.zeros((packed.shape[0], 8), dtype=np.uint8); pad[:, :packed.shape[1]] = packed
        return pad.view(np.uint64).ravel()
    v = packed.view(np.uint8)
    return np.array([hash(bytes(r)) for r in v], dtype=np.int64)

def iso_period_73(state_bits, s, BL=0, BR=0, rule=73, maxsteps=10**7):
    """exakte Periode/Transiente des isolierten Abteils (Brent), Zustand als int (bit i = Zelle i)"""
    mask = (1 << s) - 1
    def F(x):
        L = ((x << 1) | BL) & mask
        R = (x >> 1) | (BR << (s - 1))
        nL, nC, nR = ~L & mask, ~x & mask, ~R & mask
        out = 0
        for k in range(8):
            if (rule >> k) & 1:
                a = L if k & 4 else nL; b = x if k & 2 else nC; c = R if k & 1 else nR
                out |= a & b & c
        return out & mask
    # Brent
    power = lam = 1
    tort = state_bits; hare = F(state_bits); steps = 1
    while tort != hare:
        if power == lam:
            tort = hare; power *= 2; lam = 0
        hare = F(hare); lam += 1; steps += 1
        if steps > maxsteps:
            return -1, -1
    # transient length mu
    tort = hare = state_bits
    for _ in range(lam): hare = F(hare)
    mu = 0
    while tort != hare:
        tort = F(tort); hare = F(hare); mu += 1
    return lam, mu

def run_rule(rule, pairs, seeds, n=2000, t0=1000, win=(1000, 3000), deaf=False, maxdeaf=30, iso73=False):
    tab = mktab(rule)
    out = dict(rule=rule, wall0=[], wallt0=[], comps=[], deaf_checked=0, deaf_dev=0)
    for sd in seeds:
        rng = np.random.default_rng(sd)
        x0 = rng.integers(0, 2, n).astype(np.uint8)
        m0, _ = wall_mask(x0, pairs)
        out['wall0'].append(m0.mean())
        x = x0.copy()
        for t in range(t0): x = step(x, tab)
        xt0 = x.copy()
        mask, cert = wall_mask(xt0, pairs)
        out['wallt0'].append(mask.mean())
        comps = compartments(mask)
        # window trajectory
        T = win[1]
        traj = np.empty((win[1] - win[0], n), dtype=np.uint8)
        y = xt0.copy()
        for t in range(T):
            if t >= win[0]: traj[t - win[0]] = y
            y = step(y, tab)
        for (st, ln) in comps:
            idx = np.arange(st, st + ln) % n
            widx = np.array([(st - 1) % n, (st + ln) % n])
            pin = period_of(rows_to_codes(traj[:, idx]))
            pw = period_of(rows_to_codes(traj[:, widx]))
            pall = period_of(rows_to_codes(traj[:, np.concatenate([[widx[0]], idx, [widx[1]]])]))
            rec = dict(seed=sd, start=int(st), size=int(ln), p_inner=pin, p_walls=pw, p_all=pall)
            if iso73 and rule == 73:
                bits = 0
                for q, c in enumerate(xt0[idx]):
                    bits |= int(c) << q
                lam, mu = iso_period_73(bits, ln)
                rec['p_exact'] = lam; rec['transient_exact'] = mu
            out['comps'].append(rec)
        if deaf and comps:
            sel = comps if len(comps) <= maxdeaf else [comps[i] for i in np.random.default_rng(sd + 77).choice(len(comps), maxdeaf, replace=False)]
            rows = []; keeps = []
            for (st, ln) in sel:
                keep = np.zeros(n, bool)
                keep[np.arange(st, st + ln) % n] = True
                for c in [(st - 1) % n, (st + ln) % n]:
                    s0, m = cert[c]
                    keep[np.arange(s0, s0 + m) % n] = True
                z = np.random.default_rng(sd * 1000 + st).integers(0, 2, n).astype(np.uint8)
                z[keep] = xt0[keep]
                rows.append(z); keeps.append((st, ln))
            Z = np.stack(rows); Y = np.stack([xt0] * len(rows))
            dev = np.zeros(len(rows), bool)
            for t in range(3000):
                Z = step(Z, tab); Y = step(Y, tab)
                for k, (st, ln) in enumerate(keeps):
                    idx = np.arange(st - 1, st + ln + 1) % n
                    if not dev[k] and not np.array_equal(Z[k, idx], Y[k, idx]):
                        dev[k] = True
            out['deaf_checked'] += len(rows); out['deaf_dev'] += int(dev.sum())
    return out
