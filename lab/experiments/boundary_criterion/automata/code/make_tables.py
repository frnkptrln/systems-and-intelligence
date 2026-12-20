"""make_tables.py -- stellt die Klassentabellen zusammen:
klassen_88.csv (Waende, Literatur, K1/K2-Test) und rauschen_88_n12.csv (e, L, P(A) je Klasse, n = 12).
Quellen: search_L16_all256.csv, prove_m6_T8_reps.csv, refute_L20_nowall.csv, eq_check.csv, noise_table_n12.csv.
Literatur: Schuele & Stoop (2012), Table I (K1, K2, K4 wie unten; alle uebrigen K3)."""
import os
import numpy as np, pandas as pd
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the automata/ folder


def mirror(r):
    s = 0
    for a in range(2):
        for b in range(2):
            for c in range(2):
                if (r >> (4 * c + 2 * b + a)) & 1:
                    s |= 1 << (4 * a + 2 * b + c)
    return s


def compl(r):
    return sum(1 << i for i in range(8) if not ((r >> (7 - i)) & 1))


K1 = [0, 1, 4, 5, 8, 12, 19, 29, 36, 51, 72, 76, 108, 200, 204]
K2 = [13, 23, 28, 32, 33, 40, 44, 50, 73, 77, 78, 94, 104, 128, 132, 136, 140, 156, 160, 164, 168, 172, 178, 232]
K4 = [90, 105, 150]
LIT = {**{r: 'K1' for r in K1}, **{r: 'K2' for r in K2}, **{r: 'K4' for r in K4}}


def klassen():
    members = {}
    for r in range(256):
        rep = min({r, mirror(r), compl(r), mirror(compl(r))})
        members.setdefault(rep, set()).add(r)
    pv = pd.read_csv(os.path.join(OUT, 'prove_m6_T8_reps.csv'), dtype={'word': str, 'col_seq': str})
    s3 = pd.read_csv(os.path.join(OUT, 'search_L16_all256.csv'), dtype={'word': str}).set_index('rule')
    eq = pd.read_csv(os.path.join(OUT, 'eq_check.csv')).set_index('rule')
    r20 = pd.read_csv(os.path.join(OUT, 'refute_L20_nowall.csv')).set_index('rule')
    rows = []
    for rep in sorted(members):
        d = pv[(pv.rule == rep) & (pv.proof != '-')]
        row = dict(Klasse=rep, Regeln=' '.join(str(x) for x in sorted(members[rep])), Lit=LIT.get(rep, 'K3'))
        if len(d):
            m = d.m.min(); dm = d[d.m == m].sort_values(['word', 'col']); w = dm.iloc[0]; kinds = set(dm.proof)
            if rep in s3.index and s3.loc[rep, 'm_min'] == m and w.proof == '3':
                per = int(s3.loc[rep, 'col_period']); pmin = int(s3.loc[rep, 'per_min']); pmax = int(s3.loc[rep, 'per_max'])
            else:
                seq = w.col_seq
                per = next(p for p in range(1, len(seq)) if all(seq[i] == seq[i + p] for i in range(len(seq) - p))); pmin = pmax = per
            row.update(Wand='ja', m_min=int(m), Wort=w.word, Spalte=int(w.col), Periode=per, Perioden_alle=f'{pmin}' if pmin == pmax else f'{pmin}-{pmax}',
                       n_Wort_Spalte=len(dm), Beweis='dreiwertig' if kinds == {'3'} else ('exakt' if '3' not in kinds else 'beides'))
        else:
            if rep == 37:
                b = 'keine Wand bis Länge 8 exakt; ab 9 unwiderlegte Kandidaten'
            elif rep in r20.index and r20.loc[rep, 'unrefuted_words'] == 0:
                b = 'keine Wand bis Länge 20 (exakt widerlegt)'
            else:
                b = '?'
            row.update(Wand='offen' if rep == 37 else 'nein', m_min=None, Wort='', Spalte=None, Periode=None, Perioden_alle='', n_Wort_Spalte=0, Beweis=b)
        if rep in eq.index:
            q, p = eq.loc[rep, 'eq_q'], eq.loc[rep, 'eq_p']
            row['Eq_Test'] = f'F^{int(q) + int(p)}=F^{int(q)}' if pd.notna(q) else 'nein (q+p<=10)'
        else:
            row['Eq_Test'] = ''
        ours = 'K1/K2' if row['Wand'] == 'ja' else ('?' if row['Wand'] == 'offen' else 'K3/K4')
        litc = 'K1/K2' if row['Lit'] in ('K1', 'K2') else 'K3/K4'
        row['Abgleich'] = 'stimmt' if ours == litc else ('offen' if ours == '?' else 'ABWEICHUNG')
        if row['Wand'] == 'ja' and (row['Eq_Test'].startswith('F^')) != (row['Lit'] == 'K1'):
            row['Abgleich'] += ' (K1/K2-Trennung abweichend)'
        rows.append(row)
    A = pd.DataFrame(rows)
    A.to_csv(os.path.join(OUT, 'klassen_88.csv'), index=False)
    return A


def rauschen(A):
    t12 = pd.read_csv(os.path.join(OUT, 'noise_table_n12.csv'))
    rows = []
    Ai = A.set_index('Klasse')
    for rep in A.Klasse:
        d = t12[t12.rule == rep]
        g = lambda eps, k, c: d[(d.eps == eps) & (d.k == k)][c].iloc[0]
        row = dict(Klasse=rep, Lit=Ai.loc[rep, 'Lit'], Wand=Ai.loc[rep, 'Wand'])
        for k in (1, 2, 3, 4):
            row[f'e{k}'] = np.nan if g(0.01, k, 'I_YpW') < 0.01 else g(0.01, k, 'e')
        row['I4'] = g(0.01, 4, 'I_YpW')
        for eps in (0.001, 0.01, 0.1):
            row[f'L4_{eps}'] = g(eps, 4, 'L')
        row['e4_0.001'] = np.nan if g(0.001, 4, 'I_YpW') < 0.01 else g(0.001, 4, 'e')
        row['e4_0.1'] = np.nan if g(0.1, 4, 'I_YpW') < 0.01 else g(0.1, 4, 'e')
        row['PA4'] = g(0.01, 4, 'P_A'); row['LA4_max'] = d['L_given_A'].max()
        rows.append(row)
    B = pd.DataFrame(rows)
    B.to_csv(os.path.join(OUT, 'rauschen_88_n12.csv'), index=False)
    return B


if __name__ == '__main__':
    A = klassen(); B = rauschen(A)
    print(A.Wand.value_counts().to_dict(), A.Abgleich.value_counts().to_dict(), len(B))
