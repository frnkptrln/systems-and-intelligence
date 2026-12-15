"""pipeline.py -- dokumentiert die Aufrufe, mit denen die Ergebnisdateien erzeugt wurden (gleiche Parameter).
Ein vollstaendiger Neulauf dauert etwa 30 Minuten auf einem Kern; Schritte einzeln aufrufbar: python pipeline.py <schritt>.
Kompilieren: gcc -O3 -march=native -o walls walls.c ; ebenso markov.c (-lm), penetrate.c, halfset.c, setsim.c."""
import subprocess, sys, os
import pandas as pd
CODE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(CODE)
W = os.path.join(CODE, 'walls')
sys.path.insert(0, CODE)


def mirror(r):
    return sum(1 << (4 * a + 2 * b + c) for a in range(2) for b in range(2) for c in range(2) if (r >> (4 * c + 2 * b + a)) & 1)


def compl(r):
    return sum(1 << i for i in range(8) if not ((r >> (7 - i)) & 1))


REPS = sorted({min({r, mirror(r), compl(r), mirror(compl(r))}) for r in range(256)})
NOWALL = [2, 3, 6, 7, 9, 10, 11, 14, 15, 18, 22, 24, 25, 26, 27, 30, 34, 35, 38, 41, 42, 43, 45, 46, 54, 56, 57, 58, 60, 62, 74, 90, 105, 106,
          110, 122, 126, 130, 134, 138, 142, 146, 150, 152, 154, 162, 170, 184]


def run(args, out=None, err=None):
    r = subprocess.run([W] + [str(a) for a in args], capture_output=True, text=True)
    if out:
        open(os.path.join(OUT, out), 'w').write(r.stdout)
    if err:
        open(os.path.join(OUT, err), 'w').write(r.stderr)
    return r


def step_walls():
    run(['search', 16, 16, 100000] + list(range(256)), out='search_L16_all256.csv')            # dreiwertig, alle Regeln
    run(['prove', 6, 8] + REPS, out='prove_m6_T8_reps.csv', err='prove_m6_T8_reps_summary.csv')  # exakt T=8 + Beweiser
    run(['refute', 16, 7] + NOWALL + [37], out='refute_L16_nowall.csv', err='refute_L16_nowall_unrefuted.txt')
    run(['refute', 20, 13] + NOWALL, out='refute_L20_nowall.csv', err='refute_L20_nowall_unrefuted.txt')
    run(['single', 20, 16, 100000] + NOWALL + [37], out='search3v_L20_nowall.csv')
    import abteile as ab
    pr = ab.proven_table(os.path.join(OUT, 'prove_m6_T8_reps.csv'))
    rows = []; comp = []
    for rule in sorted(pr):
        m = min(pr[rule])
        if m > 1:   # Minimalitaet: alle Woerter der Laenge m-1 widerlegen
            r = run(['refute', m - 1, 1, rule]); rows.append(r.stdout.strip().split('\n')[1] + f',{m}')
        r = run(['refute', m, 5, rule])   # Vollstaendigkeit bei m_min: bewiesen oder widerlegt
        unref = {}
        for l in r.stderr.splitlines():
            if l.startswith('UNREFUTED'):
                w = l.split()[2].split('=')[1]; cols = [int(c) for c in l.split('cols=')[1].split()]
                unref[sum(int(ch) << i for i, ch in enumerate(w))] = sum(1 << c for c in cols)
        prov = pr[rule][m]
        comp.append((rule, m, 2 ** m * m, sum(bin(v).count('1') for v in prov.values()), sum(bin(v).count('1') for v in unref.values()),
                     sum(bin(unref.get(w, 0) & ~prov.get(w, 0)).count('1') for w in set(unref) | set(prov)),
                     sum(bin(prov.get(w, 0) & ~unref.get(w, 0)).count('1') for w in prov)))
    open(os.path.join(OUT, 'refute_minimality.csv'), 'w').write('rule,L,words,unrefuted_words,unrefuted_pairs,stage1,stage2,stage3,stage4,m_min\n' + '\n'.join(rows) + '\n')
    pd.DataFrame(comp, columns=['rule', 'm_min', 'pairs', 'proven', 'unrefuted', 'unresolved', 'proven_but_refuted']).to_csv(
        os.path.join(OUT, 'minimal_words_completeness.csv'), index=False)


def step_abteile():
    import abteile as ab
    ab.main()


def step_rest():
    for s in ('eqcheck.py', 'rule37_evidence.py', 'rule73_cycles.py', 'local_info.py'):
        args = [sys.executable, os.path.join(CODE, s)]
        if s == 'eqcheck.py':
            args.append(','.join(map(str, [0, 1, 4, 5, 8, 12, 13, 19, 23, 28, 29, 32, 33, 36, 40, 44, 50, 51, 72, 73, 76, 77, 78, 94, 104, 108, 128,
                                           132, 136, 140, 156, 160, 164, 168, 172, 178, 200, 204, 232, 37, 90, 105, 150, 30, 110, 184])))
        subprocess.run(args)
    import noise_table as nt, noise_detail as nd
    nt.main(10, [0.001, 0.01, 0.1], os.path.join(OUT, 'noise_table_n10.csv'))
    nt.main(12, [0.001, 0.01, 0.1], os.path.join(OUT, 'noise_table_n12.csv'))
    nd.grid(); nd.multistep()
    subprocess.run([sys.executable, os.path.join(CODE, 'make_tables.py')])
    subprocess.run([sys.executable, os.path.join(CODE, 'make_report.py')])


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('walls', 'all'):
        step_walls()
    if which in ('abteile', 'all'):
        step_abteile()
    if which in ('rest', 'all'):
        step_rest()
