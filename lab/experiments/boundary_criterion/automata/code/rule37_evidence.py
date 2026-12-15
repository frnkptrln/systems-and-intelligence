"""rule37_evidence.py -- alle Befunde zu Regel 37 reproduzierbar in Dateien.
1) exakte Widerlegung nach Wortlaenge (walls refute), 2) erschoepfende Eindringtiefe (penetrate),
3) Mengen-Simulation mit beliebiger Randeingabe (halfset) und Realisierbarkeit des Zeugen,
4) Kontrollen (Regeln 184, 54, 62, 27, 35, 110).
"""
import subprocess, os, sys, re
import pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(CODE)


def refute_by_length():
    rows = []
    for L in range(4, 15):
        r = subprocess.run([os.path.join(CODE, 'walls'), 'refute', str(L), '11', '37'], capture_output=True, text=True)
        f = r.stdout.strip().split('\n')[1].split(',')
        unref = [l for l in r.stderr.splitlines() if l.startswith('UNREFUTED')]
        ex = '; '.join(l.replace('UNREFUTED rule=37 ', '') for l in unref[:3])
        rows.append(dict(L=L, words=int(f[2]), unrefuted_words=int(f[3]), unrefuted_pairs=int(f[4]), examples=ex))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'rule37_refute_by_length.csv'), index=False)


def penetration():
    rows = []
    for rule, bg, l in [(37, '0', 8), (37, '0', 12), (37, '0', 16), (37, '0', 20), (37, '0', 22), (37, '1', 8), (37, '1', 16), (37, '1', 20),
                        (184, '0', 16), (54, '0', 16), (62, '0', 16), (27, '0', 16), (35, '0', 16), (110, '0', 16)]:
        r = subprocess.run([os.path.join(CODE, 'penetrate'), str(rule), str(l), '60', bg], capture_output=True, text=True)
        line = r.stdout.splitlines()[0]
        md = int(re.search(r'max_depth=(-?\d+)', line).group(1))
        wit = line.split('=')[-1]
        rows.append(dict(rule=rule, background=bg, left_len=l, T=60, max_depth=md, witness=wit))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'rule37_penetration.csv'), index=False)


def halfset_runs():
    rows = []
    for bg in (0, 1):
        for k in (2, 4, 6, 8, 12, 16):
            r = subprocess.run([os.path.join(CODE, 'halfset'), '37', str(bg), str(k), '8', '5000'], capture_output=True, text=True)
            rows.append(dict(bg=bg, k=k, D=8, result=r.stdout.strip()))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'rule37_halfset.csv'), index=False)


def witness_realizable():
    """Zeuge der Mengen-Simulation (k=8, D=8, bg=0) rekonstruieren und Realisierbarkeit pruefen."""
    rule = 37
    f = lambda a, b, c: (rule >> (4 * a + 2 * b + c)) & 1
    k, D, bg0 = 8, 8, 0
    Wd = k + D + 1
    bg = [bg0]
    for _ in range(300):
        b = bg[-1]; bg.append(f(b, b, b))
    init = [tuple(((b >> i) & 1) for i in range(k)) + (bg0,) * (D + 1) for b in range(1 << k)]
    layers = [{s: None for s in init}]
    found = None
    for t in range(200):
        nxt = {}
        for s in layers[-1]:
            for a in (0, 1):
                ext = (a,) + s + (bg[t],)
                y = tuple(f(ext[i], ext[i + 1], ext[i + 2]) for i in range(Wd))
                if y not in nxt:
                    nxt[y] = (s, a)
        layers.append(nxt)
        for y in nxt:
            if any(y[k + i] != bg[t + 1] for i in range(D, D + 1)):
                found = (t + 1, y); break
        if found:
            break
    T, y = found
    seq = []; st = y
    for tt in range(T, 0, -1):
        p, a = layers[tt][st]; seq.append(a); st = p
    u = seq[::-1]; init_state = st
    reg = [list(init_state)]
    for t in range(T):
        s = reg[-1]; ext = [u[t]] + s + [bg[t]]
        reg.append([f(ext[i], ext[i + 1], ext[i + 2]) for i in range(len(s))])
    colm8 = [reg[t][0] for t in range(T + 1)]
    import itertools
    best = [0]
    def search(cols, j):
        best[0] = max(best[0], j)
        tmax = T - 1 - j
        if tmax < 0:
            return True
        cm1, cm2 = cols[-1], cols[-2]
        opts = []
        for t in range(tmax + 1):
            o = [a for a in (0, 1) if f(a, cm1[t], cm2[t]) == cm1[t + 1]]
            if not o:
                return False
            opts.append(o)
        free = [t for t in range(tmax + 1) if len(opts[t]) == 2]
        base = [opts[t][0] for t in range(tmax + 1)]
        it = itertools.product((0, 1), repeat=len(free)) if len(free) <= 14 else [tuple(((i >> b) & 1) for b in range(len(free))) for i in range(1 << 14)]
        for comb in it:
            c = base[:]
            for p, v in zip(free, comb):
                c[p] = v
            if search(cols + [c], j + 1):
                return True
        return False
    ok = search([colm8, u], 1)
    pd.DataFrame([dict(T_reach_depth_D=T, input_sequence=''.join(map(str, u)), initial_buffer=''.join(map(str, init_state[:k])),
                       realizable=ok, deepest_level=best[0])]).to_csv(os.path.join(OUT, 'rule37_halfset_witness.csv'), index=False)


if __name__ == '__main__':
    refute_by_length(); penetration(); halfset_runs(); witness_realizable()
    for fn in ('rule37_refute_by_length.csv', 'rule37_penetration.csv', 'rule37_halfset.csv', 'rule37_halfset_witness.csv'):
        print(open(os.path.join(OUT, fn)).read())
