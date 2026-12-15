"""abteile.py -- Teil 3: Waende und Abteile auf grossen Ringen.

Waende = Vorkommen bewiesener blockierender Woerter (dreiwertig oder exakt bewiesen, prove_m6_T8_reps.csv).
mw = m_min: nur kuerzeste Wandwoerter (kanonische Waende); mw = 6: Abschluss aller bewiesenen Woerter bis Laenge 6.
Ring n = 2000, Dichte 1/2, Einschwingzeit t0, dann Periodenmessung im Fenster [t0+T1, t0+T1+T2).
Pruefung "taub": Inhalt ausserhalb des zertifizierten Bereichs zufaellig neu -> Abteil-Bahn muss gleich bleiben.
"""
import subprocess, os, sys, itertools
import numpy as np, pandas as pd

CODE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(CODE)


def proven_table(prove_csv):
    d = pd.read_csv(prove_csv, dtype={'word': str, 'col_seq': str})
    d = d[d.proof != '-']
    pr = {}
    for r, m, w, c in zip(d.rule, d.m, d.word, d.col):
        idx = sum(int(ch) << i for i, ch in enumerate(w))
        pr.setdefault(r, {}).setdefault(m, {})
        pr[r][m][idx] = pr[r][m].get(idx, 0) | (1 << int(c))
    return pr


def closure_table(prr, L):
    """Spaltenmaske fuer alle Woerter der Laenge L aus allen bewiesenen Teilwoertern (Laenge <= L)."""
    tab = np.zeros(1 << L, dtype=np.int64)
    for u in range(1 << L):
        mask = 0
        for l in range(1, L + 1):
            if l not in prr:
                continue
            for a in range(0, L - l + 1):
                v = (u >> a) & ((1 << l) - 1)
                cm = prr[l].get(v, 0)
                if cm:
                    mask |= cm << a
        tab[u] = mask
    return tab


def write_table(tab, fn):
    with open(fn, 'w') as f:
        for w, m in enumerate(tab):
            if m:
                f.write(f'{w} {int(m)}\n')


def summarize(R, C, kind, n=2000):
    r = R[R.mwkind == kind]; c = C[C.mwkind == kind]
    g = r.groupby('rule').agg(mw=('mw', 'first'), wall_frac_init=('walls_init', lambda x: x.mean() / n), wall_frac_t0=('walls_t0', lambda x: x.mean() / n),
                              wall_frac_t0_sd=('walls_t0', lambda x: x.std() / n), n_comp=('n_comp', 'mean'), interior_frac=('interior', lambda x: x.mean() / n),
                              verified=('verified', 'sum'), mismatch=('mismatch', 'sum'))
    cc = c.groupby('rule')
    g['n_comp_total'] = cc.size()
    g['size_mean'] = cc['size'].mean(); g['size_max'] = cc['size'].max()
    g['frac_comp_P1'] = cc.apply(lambda d: (d.per_seg == 1).mean(), include_groups=False)
    g['frac_comp_Pge2'] = cc.apply(lambda d: (d.per_seg >= 2).mean(), include_groups=False)
    g['frac_comp_unres'] = cc.apply(lambda d: (d.per_seg < 0).mean(), include_groups=False)
    g['frac_int_cells_nontriv'] = cc.apply(lambda d: (d['size'] * (d.per_int >= 2)).sum() / max(d['size'].sum(), 1), include_groups=False)
    g['periods_int'] = cc.apply(lambda d: ','.join(str(p) for p in sorted(d.per_int.unique())), include_groups=False)
    g['wall_periods'] = cc.apply(lambda d: ','.join(str(p) for p in sorted(set(d.per_wl) | set(d.per_wr))), include_groups=False)
    g['max_per_int'] = cc['per_int'].max()
    return g


def main(n=2000, t0=1000, T1=1000, T2=2000, seeds=range(1, 9)):
    """Lauf, der abteile_runs.csv, abteile_compartments.csv und die Zusammenfassungen erzeugt."""
    pr = proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    tabdir = os.path.join(OUT, 'walltables'); os.makedirs(tabdir, exist_ok=True)
    runs, comps = [], []
    for rule in sorted(pr):
        for mwkind in ('min', '6'):
            mw = min(pr[rule]) if mwkind == 'min' else 6
            fn = os.path.join(tabdir, f'r{rule}_mw{mw}.txt'); write_table(closure_table(pr[rule], mw), fn)
            for s in seeds:
                S, C, V = ring_run(rule, n, s, t0, T1, T2, mw, fn, nverify=30)
                runs.append(dict(rule=rule, mwkind=mwkind, mw=mw, seed=s, walls_t0=int(S['walls_t0']), walls_init=int(S['walls0']),
                                 n_comp=len(C), interior=sum(c['size'] for c in C), verified=V[0], mismatch=V[1]))
                for c in C:
                    comps.append(dict(rule=rule, mwkind=mwkind, mw=mw, seed=s, **c))
    R = pd.DataFrame(runs); Cd = pd.DataFrame(comps)
    R.to_csv(os.path.join(OUT, 'abteile_runs.csv'), index=False); Cd.to_csv(os.path.join(OUT, 'abteile_compartments.csv'), index=False)
    summarize(R, Cd, 'min', n).to_csv(os.path.join(OUT, 'abteile_summary_mwmin.csv'))
    summarize(R, Cd, '6', n).to_csv(os.path.join(OUT, 'abteile_summary_mw6.csv'))


def ring_run(rule, n, seed, t0, T1, T2, mw, tabfile, nverify=30):
    r = subprocess.run([os.path.join(CODE, 'walls'), 'ring', str(rule), str(n), str(seed), str(t0), str(T1), str(T2),
                        str(mw), '16', str(nverify), tabfile], capture_output=True, text=True)
    S = None; comps = []; V = None
    for line in r.stdout.splitlines():
        if line.startswith('S '):
            S = dict(kv.split('=') for kv in line[2:].split())
        elif line.startswith('C '):
            p = line.split()
            comps.append(dict(size=int(p[1]), per_seg=int(p[2]), frozen=int(p[3]), state=int(p[4]),
                              per_int=int(p[5]), per_wl=int(p[6]), per_wr=int(p[7])))
        elif line.startswith('V '):
            p = line.split(); V = (int(p[1]), int(p[2]))
        elif line.startswith('NOWALLS'):
            V = (0, 0)
    return S, comps, V
