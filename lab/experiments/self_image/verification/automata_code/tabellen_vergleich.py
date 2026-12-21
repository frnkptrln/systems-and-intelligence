
"""tabellen_vergleich.py -- liest die Markdown-Tabellen des Berichts und vergleicht jede Zelle der Tabellen 2 bis 8
mit eigenen Werten (zusammenfassung_mine.csv, fronten_mine.csv, profile_mine_n12.csv). Toleranz: halbe letzte Stelle."""
import os, re, numpy as np, pandas as pd
D = os.path.dirname(os.path.abspath(__file__))

def split_row(r):
    parts = re.split(r'(?<!\\)\|', r.strip())
    return [p.strip().replace('\\|', '|') for p in parts[1:-1]]

def tables(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    tabs, cur = [], []
    for ln in lines:
        if ln.startswith('|'): cur.append(ln)
        elif cur: tabs.append(cur); cur = []
    if cur: tabs.append(cur)
    return [(split_row(t[0]), [split_row(r) for r in t[2:]]) for t in tabs]

def num(s):
    s = s.strip()
    if s in ('–', '-', ''): return np.nan, None
    m = re.fullmatch(r'(-?\d+)(?:\.(\d+))?(?:e([-+]\d+))?', s)
    if not m: return None, None
    dec = len(m.group(2) or '')
    tol = 0.5 * 10**(-dec) * (10**int(m.group(3)) if m.group(3) else 1)
    return float(s), tol

class Cmp:
    def __init__(self): self.rows = []
    def __call__(self, table, key, col, rep, mine):
        if isinstance(mine, str):
            ok = (mine == rep)
        else:
            v, tol = num(rep)
            if v is None: ok = False
            elif np.isnan(v): ok = mine is None or np.isnan(mine)
            else: ok = mine is not None and np.isfinite(mine) and abs(mine - v) <= tol + 1e-9
        self.rows.append(dict(tabelle=table, zeile=key, spalte=col, bericht=rep, eigen=mine, ok=bool(ok)))
