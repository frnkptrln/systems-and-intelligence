"""rule73_cycles.py -- Regel 73: abgeschottetes Abteil der Groesse s zwischen zwei Waenden "0110".
Die Wandzellen am Abteilrand tragen fuer immer 0, also ist das Abteil ein endlicher Automat mit Randwerten 0.
Fuer s = 1..20: alle 2^s Anfangszustaende, Zyklen (Attraktoren), Perioden, Becken und deren Entropie.
Ausgabe: rule73_compartment_cycles.csv"""
import numpy as np, pandas as pd, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the automata/ folder


def seg_map(rule, s, left=0, right=0):
    x = np.arange(1 << s, dtype=np.int64); y = np.zeros_like(x)
    for i in range(s):
        l = (x >> (i - 1)) & 1 if i > 0 else np.full_like(x, left)
        c = (x >> i) & 1
        r = (x >> (i + 1)) & 1 if i < s - 1 else np.full_like(x, right)
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i
    return y


def cycle_structure(F):
    N = len(F); s = int(np.log2(N))
    G = F.copy()
    for _ in range(s + 1):
        G = G[G]                      # G = F^(2^(s+1)), laenger als jede Einschwingzeit
    cyc = np.unique(G)
    lab = -np.ones(N, np.int64); periods = []
    for s0 in cyc:
        if lab[s0] >= 0:
            continue
        z = s0; p = 0
        while True:
            lab[z] = len(periods); z = F[z]; p += 1
            if z == s0:
                break
        periods.append(p)
    basin = np.bincount(lab[G], minlength=len(periods))
    return periods, basin


if __name__ == '__main__':
    rows = []
    for s in range(1, 21):
        per, basin = cycle_structure(seg_map(73, s))
        pc = pd.Series(per).value_counts().sort_index()
        pb = basin / basin.sum(); H = -(pb * np.log2(pb)).sum()
        rows.append(dict(s=s, n_cycles=len(per), log2_cycles=np.log2(len(per)), max_period=max(per), n_cycle_states=sum(per),
                         basin_entropy_bits=H, largest_basin_frac=basin.max() / basin.sum(),
                         periods=';'.join(f'{k}:{v}' for k, v in pc.items())))
    df = pd.DataFrame(rows); df.to_csv(os.path.join(OUT, 'rule73_compartment_cycles.csv'), index=False)
    print(df[['s', 'n_cycles', 'max_period', 'basin_entropy_bits']].to_string())
