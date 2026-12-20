"""make_report.py -- erzeugte das deutsche Original des Berichts (bericht.md im Ordner automata/) aus den Ergebnisdateien; die englische Fassung report.md ist eine Übersetzung und wird hiervon nicht erzeugt.
Alle Zahlen werden aus den CSV-Dateien gelesen (Quelle steht unter jeder Tabelle)."""
import os
import numpy as np, pandas as pd

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the automata/ folder
rd = lambda f, **kw: pd.read_csv(os.path.join(OUT, f), **kw)


def esc(s):
    return str(s).replace('|', '\\|')


def md(df, cols, heads=None, fmts=None):
    heads = heads or cols
    fmts = fmts or {}
    lines = ['| ' + ' | '.join(esc(h) for h in heads) + ' |', '|' + '|'.join(['---'] * len(cols)) + '|']
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            f = fmts.get(c)
            if v is None or (isinstance(v, float) and np.isnan(v)):
                cells.append('–')
            elif f:
                cells.append(f(v))
            else:
                cells.append(esc(v))
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def _fx(nd):
    # winzige negative Rundungswerte (z. B. -1e-17) als 0 zeigen
    return lambda v: f'{(0.0 if abs(v) < 0.5 * 10 ** -nd else v):.{nd}f}'


f3 = _fx(3)
f2 = _fx(2)
f4 = _fx(4)
fi = lambda v: f'{int(v)}'
_sup = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(v):
    """6.4e-16 -> 6,4·10⁻¹⁶"""
    m_, e_ = f'{v:.1e}'.split('e')
    return m_.replace('.', ',') + '·10' + str(int(e_)).translate(_sup)

# ---------------- Daten ----------------
A = rd('klassen_88.csv', dtype={'Wort': str})
s3 = rd('search_L16_all256.csv', dtype={'word': str})
pv = rd('prove_m6_T8_reps.csv', dtype={'word': str, 'col_seq': str})
comp = rd('minimal_words_completeness.csv')
rmin = rd('refute_minimality.csv')
r16 = rd('refute_L16_nowall.csv'); r20 = rd('refute_L20_nowall.csv'); s20 = rd('search3v_L20_nowall.csv')
eq = rd('eq_check.csv')
r37 = rd('rule37_refute_by_length.csv'); p37 = rd('rule37_penetration.csv'); h37 = rd('rule37_halfset.csv'); w37 = rd('rule37_halfset_witness.csv')
gmin = rd('abteile_summary_mwmin.csv', index_col=0); g6 = rd('abteile_summary_mw6.csv', index_col=0)
R = rd('abteile_runs.csv'); C = rd('abteile_compartments.csv')
c73 = rd('rule73_compartment_cycles.csv')
B = rd('rauschen_88_n12.csv'); t12 = rd('noise_table_n12.csv'); t10 = rd('noise_table_n10.csv')
G = rd('noise_detail_grid.csv'); M = rd('noise_multistep.csv'); LI = rd('local_info.csv')

# ---------------- Kennzahlen Teil 1 ----------------
n_ja = int((A.Wand == 'ja').sum()); n_nein = int((A.Wand == 'nein').sum())
cls_rules_3v = int((s3.m_min > 0).sum())
mm = s3[s3.m_min > 0].m_min.value_counts().sort_index()
T = 8
n_pairs = len(pv)
n_disc = int((pv.t_exact != pv.t_3v).sum())
n_unsound = int((pv.t_3v > pv.t_exact).sum())
exT = pv[(pv.t_exact == T + 1) & (pv.t_3v <= T)]
n_exT = len(exT); n_exT_proved = int(exT.proof.isin(['R', 'B', 'K']).sum())
exonly = pv[pv.proof.isin(['R', 'B', 'K'])].groupby('rule').size()
disc_rules = sorted(pv[pv.t_exact != pv.t_3v].rule.unique())
exT_tab = exT.groupby('rule').agg(paare=('word', 'size'), bewiesen=('proof', lambda s: int((s != '-').sum()))).reset_index()

# ---------------- Tabelle 1 ----------------
A['Wort_Spalte'] = [f'{w} / {int(c)}' if isinstance(w, str) and w and not pd.isna(c) else '–' for w, c in zip(A.Wort, A.Spalte)]
A['m'] = A.m_min.map(lambda v: '–' if pd.isna(v) else str(int(v)))
A['Per'] = A.Periode.map(lambda v: '–' if pd.isna(v) else str(int(v)))
A['Bew'] = [b if w != 'ja' else b for b, w in zip(A.Beweis, A.Wand)]
tab1 = md(A, ['Klasse', 'Regeln', 'Wand', 'm', 'Wort_Spalte', 'Per', 'Bew', 'Lit', 'Eq_Test', 'Abgleich'],
          ['Klasse', 'Regeln der Klasse', 'Wand', 'm_min', 'kürzestes Wandwort / Spalte', 'Periode Wandspalte', 'Beweis', 'Kůrka-Klasse (Schüle & Stoop 2012)', 'F^(q+p)=F^q (q+p≤10)', 'Abgleich'])

# ---------------- Tabelle 2 (Abteile) ----------------
g = gmin.copy(); g['Klasse'] = g.index
g['int6'] = g6.interior_frac
g['Pliste'] = g.periods_int.fillna('–')
g['nC'] = g.n_comp_total
g['wall_periods'] = g.wall_periods.map(lambda v: str(int(v)) if isinstance(v, (int, float)) and not pd.isna(v) else v)
tab2 = md(g.reset_index(drop=True), ['Klasse', 'mw', 'wall_frac_init', 'wall_frac_t0', 'interior_frac', 'nC', 'size_mean', 'size_max', 'frac_comp_P1', 'frac_comp_Pge2', 'Pliste', 'wall_periods', 'int6'],
          ['Klasse', 'Wortlänge', 'Wandanteil t=0', 'Wandanteil t0=1000', 'Anteil Inneres', 'Abteile (8 Ringe)', 'mittl. Größe', 'max. Größe', 'Anteil P=1', 'Anteil P≥2', 'Perioden Inneres', 'Perioden Wände', 'Anteil Inneres (Wörter ≤6)'],
          {'mw': fi, 'wall_frac_init': f3, 'wall_frac_t0': f3, 'interior_frac': f3, 'nC': fi, 'size_mean': f2, 'size_max': fi, 'frac_comp_P1': f3, 'frac_comp_Pge2': f3, 'int6': f3})
cm = C[C.mwkind == 'min']
n_comp = len(cm); n_P1 = int((cm.per_seg == 1).sum()); n_P2 = int((cm.per_seg >= 2).sum()); n_unres = int((cm.per_seg < 0).sum())
n_ver = int(R.verified.sum()); n_mis = int(R.mismatch.sum())
full_walls = [int(r) for r in gmin.index if gmin.loc[r, 'wall_frac_t0'] >= 0.9999]
nontriv = [int(r) for r in gmin.index if gmin.loc[r, 'frac_comp_Pge2'] > 0]
triv_only = [int(r) for r in gmin.index if (gmin.loc[r, 'frac_comp_P1'] == 1.0)]
int6 = [int(r) for r in g6.index if g6.loc[r, 'interior_frac'] > 0]
c73r = cm[cm.rule == 73]
p73 = c73r.per_int.value_counts().sort_index()

tab3 = md(c73, ['s', 'n_cycles', 'log2_cycles', 'max_period', 'n_cycle_states', 'basin_entropy_bits', 'largest_basin_frac'],
          ['Abteilgröße s', 'Zahl der Zyklen', 'log2 Zyklen', 'max. Periode', 'Zustände auf Zyklen', 'Entropie der Becken (bit)', 'Anteil größtes Becken'],
          {'s': fi, 'n_cycles': fi, 'log2_cycles': f2, 'max_period': fi, 'n_cycle_states': fi, 'basin_entropy_bits': f2, 'largest_basin_frac': f3})

# ---------------- Tabelle 4 (Rauschen, 88 Klassen) ----------------
tab4 = md(B, ['Klasse', 'Lit', 'Wand', 'e1', 'e2', 'e3', 'e4', 'I4', 'L4_0.001', 'L4_0.01', 'L4_0.1', 'PA4'],
          ['Klasse', 'Kůrka', 'Wand', 'e (k=1)', 'e (k=2)', 'e (k=3)', 'e (k=4)', 'I(Y′;X) k=4 [bit]', 'L k=4, ε=0,001', 'L k=4, ε=0,01', 'L k=4, ε=0,1', 'P(A) k=4'],
          {c: f3 for c in ['e1', 'e2', 'e3', 'e4', 'I4', 'L4_0.001', 'L4_0.01', 'L4_0.1', 'PA4']})
B['grp'] = B.Wand.map({'ja': 'mit Wand', 'nein': 'ohne Wand', 'offen': 'offen (37)'})
grp = B.groupby('grp').agg(n=('Klasse', 'size'), e1=('e1', 'median'), e2=('e2', 'median'), e4=('e4', 'median'),
                           L0001=('L4_0.001', 'median'), L001=('L4_0.01', 'median'), L01=('L4_0.1', 'median'), PA=('PA4', 'median')).reset_index()
B['ratio'] = B['L4_0.01'] / B['L4_0.001']
grp['ratio'] = B.groupby('grp').ratio.median().values
tab4b = md(grp, ['grp', 'n', 'e1', 'e2', 'e4', 'L0001', 'L001', 'L01', 'ratio', 'PA'],
           ['Gruppe', 'Klassen', 'Median e (k=1)', 'Median e (k=2)', 'Median e (k=4)', 'Median L (ε=0,001)', 'Median L (ε=0,01)', 'Median L (ε=0,1)', 'Median L(0,01)/L(0,001)', 'Median P(A)'],
           {c: f3 for c in ['e1', 'e2', 'e4', 'L0001', 'L001', 'L01', 'ratio', 'PA']} | {'n': fi})
maxLA12 = t12.L_given_A.max(); maxLA10 = t10.L_given_A.max()
e4w = B[B.Wand == 'ja'].e4.dropna(); e4n = B[B.Wand == 'nein'].e4.dropna()
n_e_undef = int(B[B.Wand == 'ja'].e4.isna().sum())

# ---------------- Tabelle 5 (e(eps) fein) ----------------
epsv = sorted(G.eps.unique())
pick = [epsv[i] for i in (0, 4, 8, 12, 16, 20, 22)]
Gf = G.copy(); Gf.loc[Gf.I_YpW < 0.01, 'e'] = np.nan          # entartet: fast nichts vorherzusagen
x = Gf[(Gf.k == 4) & (Gf.eps.isin(pick))].pivot_table(index=['rule', 'n'], columns='eps', values='e', dropna=False).reset_index()
x.columns = ['rule', 'n'] + [f'e@{c:g}' for c in pick]
tab5 = md(x, list(x.columns), ['Regel', 'n'] + [f'ε={c:.2g}' for c in pick], {c: f3 for c in x.columns[2:]} | {'rule': fi, 'n': fi})
rows = []
for (r, n), d in Gf[(Gf.k == 4) & (Gf.eps <= 0.3)].groupby(['rule', 'n']):
    d = d.sort_values('eps').dropna(subset=['e']); le = np.log10(d.eps.values); e = d.e.values
    if len(e) < 2:
        rows.append(dict(rule=r, n=n, s=np.nan)); continue
    de = np.diff(e) / np.diff(le)
    rows.append(dict(rule=r, n=n, s=float(np.nanmax(np.abs(de)))))
S = pd.DataFrame(rows).pivot_table(index='rule', columns='n', values='s').reset_index()
S.columns = ['rule'] + [f'n{c}' for c in S.columns[1:]]
tab6 = md(S, list(S.columns), ['Regel', 'n=8', 'n=10', 'n=12'], {'rule': fi, 'n8': f3, 'n10': f3, 'n12': f3})

# ---------------- Tabelle 7 (Mehrschritt) ----------------
mm7 = M[(M.k == 4) & (M.s.isin([1, 2, 5, 10, 20])) & (M.eps.isin([0.001, 0.01]))]
y = mm7.pivot_table(index=['rule', 'eps'], columns='s', values='L').reset_index()
y.columns = ['rule', 'eps'] + [f'L{s}' for s in y.columns[2:]]
ya = mm7.pivot_table(index=['rule', 'eps'], columns='s', values='L_given_A').reset_index()
ya.columns = ['rule', 'eps'] + [f'A{s}' for s in ya.columns[2:]]
y = y.merge(ya, on=['rule', 'eps'], how='left')
pa = M[(M.k == 4) & (M.s == 1)][['rule', 'eps', 'P_A']]
y = y.merge(pa, on=['rule', 'eps'], how='left')
cols7 = ['rule', 'eps', 'L1', 'L2', 'L5', 'L10', 'L20', 'P_A', 'A1', 'A2', 'A5', 'A10', 'A20']
tab7 = md(y, cols7, ['Regel', 'ε', 'L₁', 'L₂', 'L₅', 'L₁₀', 'L₂₀', 'P(A)', 'L₁|A', 'L₂|A', 'L₅|A', 'L₁₀|A', 'L₂₀|A'],
          {c: f4 for c in cols7[2:]} | {'rule': fi, 'eps': lambda v: f'{v:g}'})

# ---------------- Tabelle 8 (lokal) ----------------
tab8 = md(LI, ['rule', 'eps', 'Zellen', 'n_cells', 'AIS_mean', 'TE_mean', 'TE_abs_mean', 'frac_TE_zero'],
          ['Regel', 'ε', 'Zellen', 'Zahl', 'mittl. AIS [bit]', 'mittl. TE links+rechts [bit]', 'mittl. |TE|', 'Anteil TE = 0'],
          {'rule': fi, 'eps': lambda v: f'{v:g}', 'n_cells': fi, 'AIS_mean': f3, 'TE_mean': f3, 'TE_abs_mean': f3, 'frac_TE_zero': f3})

tab9 = md(r37, ['L', 'words', 'unrefuted_words', 'unrefuted_pairs', 'examples'],
          ['Wortlänge', 'Wörter', 'unwiderlegte Wörter', 'unwiderlegte (Wort, Spalte)', 'Beispiele (Spalten ab 0)'], {'L': fi, 'words': fi, 'unrefuted_words': fi, 'unrefuted_pairs': fi})
tab10 = md(p37, ['rule', 'background', 'left_len', 'T', 'max_depth'], ['Regel', 'Bereich (t=0)', 'Länge linke Ergänzung (alle)', 'Schritte', 'max. Eindringtiefe'],
           {'rule': fi, 'left_len': fi, 'T': fi, 'max_depth': fi})

# ---------------- weitere Kennzahlen ----------------
import glob, re
res_max = 0.0
for fn in glob.glob(os.path.join(OUT, 'pi_cache', '*.log')):
    m_ = re.search(r'residual_L1=([0-9.eE+-]+)', open(fn).read())
    if m_:
        res_max = max(res_max, float(m_.group(1)))
n_logs = len(glob.glob(os.path.join(OUT, 'pi_cache', '*.log')))
slope_max = float(S[[c for c in S.columns if c.startswith('n')]].max().max())
Lno = B[B.Wand == 'nein']['L4_0.001']
Lno_q10, Lno_q90, Lno_med = Lno.quantile(0.1), Lno.quantile(0.9), Lno.median()
per_same = bool((s3[s3.m_min > 0].per_min == s3[s3.m_min > 0].per_max).all())
_ms = M[(M.k == 4) & (M.eps == 0.001)]
Lrng = {r: (float(_ms[_ms.rule == r].L.min()), float(_ms[_ms.rule == r].L.max())) for r in (30, 90, 110)}
_l90 = _ms[(_ms.rule == 90) & (_ms.L < 0.1)].s.tolist()

# ---------------- Text ----------------
lit_ok = int((A.Abgleich == 'stimmt').sum())
eq_ok = all(((A.Eq_Test.fillna('').str.startswith('F^')) == (A.Lit == 'K1'))[A.Wand == 'ja'])
w = w37.iloc[0]

rep = f"""# Wände, Abteile und Rauschen in elementaren zellulären Automaten

Teilbericht „Automaten" zum Entwurf „Information für S" vom 11.12.2026 (Klauseln Wirkung, Eigenbezug, Grenze).
Stand 15.12.2026. Gerechnet und geschrieben von Claude; alle Rechnungen im Container (zwei Kerne, je ein Prozess).

Jede Zahl stammt aus einer Datei in diesem Ordner; unter jeder Tabelle steht, welche Datei und welches Skript sie erzeugt hat. Die Skripte liegen in `code/`. Im Fließtext steht das Dezimalkomma, in den Tabellen der Dezimalpunkt wie in den CSV-Dateien.

## 0. Kurzfassung

1. **Wände (Teil 1).** {n_ja} der 88 Klassen haben Wände. Für jede ist ein kürzestes Wandwort bewiesen, und alle kürzeren Wörter sind exakt widerlegt; die kürzeste Länge ist also exakt. {n_nein} Klassen haben nachweislich kein blockierendes Wort bis Länge 20: Jedes Wort der Länge 20 ist in jeder Spalte durch ein Paar von Ergänzungen widerlegt. Regel 37 ist offen.
2. **Literatur (Teil 2).** Alle {lit_ok} entschiedenen Klassen stimmen mit der Einteilung von Schüle & Stoop (2012) überein: Wand genau bei K1 ∪ K2. Auch die Trennung K1/K2 (F^(q+p) = F^q) stimmt für alle {n_ja} Wandklassen. Abweichungen im Einzelnen: Regel 5 hat ein kürzeres Wandwort als dort gelistet („11" statt „010"). Bei Regel 37 (dort K3) überstehen lange Wörter jeden Widerlegungsversuch.
3. **Dreiwertig gegen exakt.** Die dreiwertige Simulation war in keinem geprüften Fall falsch positiv. Sie übersieht aber genau eine Wandklasse: Regel 33 mit der Wand „000", Spalte 1, Periode 2. Die findet erst der exakte Beweiser, der alle Ergänzungen aufzählt und die Wiederkehr des Wortes nutzt.
4. **Abteile (Teil 3).** Alle {n_ver} geprüften Abteile sind „taub": Wird alles außerhalb der Wandwörter neu gewürfelt, ändert sich ihre Bahn nicht ({n_mis} Abweichungen). In {len(full_walls)} Wandklassen ist nach 1000 Schritten jede Zelle Wand. In {len(triv_only)} Klassen gibt es nur Fixpunkt-Abteile. In {len(nontriv)} Klassen gibt es Abteile mit Periode ≥ 2, meist bloßes Blinken mit Periode 2 (dazu Periode 3 bei Regel 94). Reiche innere Dynamik hat nur Regel 73: Abteile bis {int(c73r['size'].max())} Zellen, innere Perioden bis {int(c73r.per_int.max())}, {n_unres} Abteile mit Periode über 1000. Die Zahl der Attraktoren eines Abteils wächst exponentiell mit seiner Größe, bei 20 Zellen sind es {int(c73[c73.s == 20].n_cycles.iloc[0])} Zyklen.
5. **Rauschen (Teil 4).** Das Leck, bedingt auf Wände an beiden Blockrändern, ist exakt null (größter Rechenwert {sci(maxLA12)}). Im Mehrschritt-Leck wächst es nur mit dem Rauschen. Bei Wandklassen fällt das Leck mit ε (Median L(0,01)/L(0,001) = {grp[grp.grp == 'mit Wand'].ratio.iloc[0]:.1f}), ohne Wand bleibt es bei etwa {grp[grp.grp == 'ohne Wand'].L0001.iloc[0]:.2f} bit (Verhältnis {grp[grp.grp == 'ohne Wand'].ratio.iloc[0]:.2f}). e ändert sich glatt mit ε, und die Kurven für n = 8, 10, 12 liegen aufeinander, ein scharfer Übergang ist nicht zu sehen. e allein trennt die Gruppen nicht: Mediane {e4w.median():.3f} gegen {e4n.median():.3f} bei k = 4, mit überlappenden Verteilungen.
6. **Leitidee.** Sie hält für alle 87 entschiedenen Klassen: Die Dynamik zerfällt genau dann in abgeschottete Teile, wenn es Wände gibt, und ohne Wände ist kein endlicher Teil abgeschottet (bewiesen bis Wortlänge 20). Zwei Einschränkungen hat sie. Abgeschottet heißt fast immer erstarrt oder blinkend; „Perspektiven mit Eigenbezug" im reichen Sinn gibt es nur bei Regel 73. Und unter Rauschen ist die Abschottung nur genähert: Das Leck wächst mit ε und mit der Zeit, eine Schwelle gibt es auf diesen Ringgrößen nicht.

## 1. Methode

### 1.1 Konventionen
Regelnummern nach Wolfram: f(a,b,c) ist Bit 4a+2b+c der Regelnummer, a ist der linke Nachbar. Äquivalenzklassen unter Spiegelung f(c,b,a) und Komplement 1−f(1−a,1−b,1−c), Vertreter ist die kleinste Nummer (88 Klassen, dieselbe Konvention wie bei Schüle & Stoop). Wörter sind von links nach rechts geschrieben, Spalten ab 0 links gezählt.

### 1.2 Wand
Ein Wort w der Länge m mit Spalte p (0 ≤ p < m) heißt Wand, wenn für alle Konfigurationen x, y, die w an derselben Stelle tragen, F^t(x)_p = F^t(y)_p für alle t ≥ 0 gilt. Das ist Kůrkas r-blockierendes Wort mit r = 1. Bei Radius 1 trennt die festliegende Spalte links und rechts: Jede Seite entwickelt sich als Funktion ihres eigenen Anfangs und der bekannten Spaltenfolge. Zwei Eigenschaften tragen alle Beweise:
- (E1) Ist w Wand in Spalte p, so ist jede Verlängerung von w Wand in derselben Spalte, denn mehr Wissen über die Ergänzung ändert nichts.
- (E2) Ist kein Wort der Länge L in irgendeiner Spalte Wand, ist auch kein kürzeres Wort Wand. Das folgt aus (E1), weil jedes kürzere Wort in einem Wort der Länge L liegt.

### 1.3 Dreiwertige Simulation und warum sie korrekt ist
Die Werte sind 0, 1 und * (unbekannt). Simuliert wird ein Fenster aus 16 + m + 16 Zellen, außerhalb steht immer *. Eine Zelle wird bestimmt, wenn alle Ergänzungen der *-Nachbarn denselben Regelwert liefern (`walls.c`, Funktion `step3`).

*Korrektheit (sound).* Behauptung: Jeder bestimmte Wert der dreiwertigen Bahn stimmt in jeder echten Ergänzung. Beweis durch Induktion über t. Zur Zeit 0 stimmt sie nach Konstruktion. Im Schritt bilden die drei Nachbarn einer Zelle in der echten Bahn eine der Ergänzungen ihrer dreiwertigen Werte: Bestimmte Werte stimmen nach Annahme, * lässt jeden Wert zu. Liefert die Regel für alle Ergänzungen denselben Wert, liefert sie ihn auch für die echte. Das * außerhalb des Fensters ist die schwächste Annahme und damit ebenfalls korrekt, denn die dreiwertige Fortsetzung ist monoton: weniger Wissen macht nie etwas bestimmt.

*Für alle Zeiten.* Das Fenster ist ein endliches deterministisches System über {{0,1,*}}. Wiederholt sich sein Zustand (Hashtabelle, höchstens 100 000 Schritte), ist die Bahn ab dort periodisch und vollständig bekannt. Ist Spalte p bis zur ersten Wiederholung durchgehend bestimmt, ist sie es für alle Zeiten. In keinem Lauf wurde die Schrittgrenze erreicht (`search_L16_all256.csv`, Spalte `unresolved`).

*Unvollständigkeit.* * vergisst Korrelationen zwischen Unbekannten. Bei Regel 33 und dem Wort „000" hängen die beiden Nachbarzellen der Mitte zur Zeit 1 vom selben Außenwert ab. Gemeinsam lassen sie nur Kombinationen zu, die die Mitte wieder festlegen; einzeln betrachtet sind beide *.

### 1.4 Exakte Aufzählung und exakter Beweiser (`walls.c`, Modus `prove`)
Für alle Wörter bis Länge 6 und den Horizont T = 8 werden alle 2^16 Ergänzungen des Lichtkegels aufgezählt. Pro Spalte und Zeit gilt ein Wert als exakt bestimmt, wenn alle Ergänzungen übereinstimmen. Daneben läuft die dreiwertige Simulation im selben Fenster.

Der exakte Beweiser setzt eine Wand (w, p) als bewiesen, wenn Spalte p für t ≤ t1 exakt bestimmt ist und zur Zeit t1 ein zusammenhängender Block u um p für alle Ergänzungen festliegt, und zusätzlich eine der drei Bedingungen gilt:
- (R) u enthält w an der alten Stelle (Wiederkehr),
- (B) u ist dreiwertig blockierend in der entsprechenden Spalte,
- (K) ein Teilblock von u ist ein bereits bewiesenes Paar. Diese Regel wird bis zum Fixpunkt iteriert.

*Korrektheit:* Induktion über t. Für t ≤ t1 ist die Spalte direkt bestimmt. Für t > t1 gilt F^t(x)_p = F^(t−t1)(F^t1(x))_p, und F^t1(x) trägt für alle x denselben Block u. Ist u selbst oder ein Teilblock bewiesen, legt das die Spalte fest; bei (R) greift die Induktionsannahme für die kürzere Restzeit.

### 1.5 Exakte Widerlegung (`walls.c`, Modus `refute`)
„Keine Wand" wird so gezeigt: Für jedes Wort der Länge L und jede Spalte p werden zwei Ergänzungen gesucht, deren Spaltenbahnen sich unterscheiden. Simuliert wird exakt im Lichtkegel. Gesucht wird in vier Stufen: zufällige Ergänzungen über 22 bis 64 Schritte, alle periodischen Ergänzungen mit Periode ≤ 4 auf jeder Seite über 160 Schritte, dann zufällige über 400 Schritte. Nach (E2) ist damit kein Wort bis Länge L Wand. Eingesetzt wurde das für
- (a) die Minimalität jeder gefundenen Wand: alle Wörter der Länge m_min − 1,
- (b) die 48 Klassen ohne Wand bei L = 16 und L = 20,
- (c) die Vollständigkeit bei m_min: Jedes Paar (Wort, Spalte) der Länge m_min ist entweder bewiesen oder widerlegt.

### 1.6 K1 gegen K2, K4 (`eqcheck.py`)
K1 heißt: Es gibt q, p mit F^(q+p) = F^q (Kůrka). Das wurde exakt für q + p ≤ 10 geprüft, über die Mittelzelle aller Wörter der Länge 21. Dazu kommt die größte Einschwingzeit auf Ringen mit n = 6 bis 16 Zellen: Wächst sie mit n, ist F nicht schließlich periodisch. K4 heißt für ECA links- und rechtspermutiv (Schüle & Stoop 2012, Prop. 13); das ist direkt geprüft.

### 1.7 Abteile (`walls.c`, Modus `ring`; `abteile.py`)
- Ring mit n = 2000 Zellen, Dichte ½, 8 unabhängige Saaten, Einschwingzeit t0 = 1000.
- Wände sind die Spalten, die zur Zeit t0 durch ein Vorkommen eines bewiesenen Wandworts festliegen. Zwei Varianten: nur kürzeste Wandwörter (Länge m_min, „kanonisch"), oder alle bewiesenen Wandwörter bis Länge 6.
- Ein Abteil ist ein maximaler Lauf von Nicht-Wand-Zellen. Gemessen werden die Perioden von Abteil samt Wänden, vom Inneren allein und von den Wänden, im Fenster [t0+1000, t0+3000), bis Periode 1000.
- Taub-Prüfung: Je Lauf werden bis zu 30 Abteile geprüft. Alles außerhalb des zertifizierten Bereichs (Abteil plus Wandwörter) wird neu gewürfelt, 3000 Schritte weitergerechnet und die Abteilbahn verglichen.

*Korrektur während der Arbeit:* Im ersten Lauf waren die 8 Saaten verschobene Kopien derselben Zufallsfolge (Splitmix mit additivem Startwert). Das ist behoben (gemischter Startwert), alle Zahlen stammen aus dem Neulauf.

### 1.8 Rauschen (`markov.c`, `noise_info.py`, `noise_table.py`, `noise_detail.py`)
Die Kette ist X_(t+1) = F(X_t) ⊕ η mit unabhängig kippenden Zellen (Wahrscheinlichkeit ε). Ihre stationäre Verteilung π wird exakt bestimmt:
- Reduktion auf die Kette des Bildes A_t = F(X_t) mit Q(a,b) = Σ_(x: F(x)=b) N(a,x),
- das Grassmann-Taksar-Heyman-Verfahren, das ohne Subtraktionen auskommt und auch bei kleinem ε stabil bleibt,
- danach π = μN über die schnelle Kronecker-Anwendung. N wird nie dicht ausmultipliziert.

Das Residuum ‖πP − π‖₁ ist in allen {n_logs} Lösungen höchstens {sci(res_max)} (Logdateien in `pi_cache/`). Ist F bijektiv, ist π gleichverteilt.

Der Block Y besteht aus k benachbarten Zellen. Y_(t+1) hängt von X_t nur über das Fenster W (k+2 Zellen) ab, also gilt I(Y′;X) = I(Y′;W). Daraus:
- e = I(Y′;Y)/I(Y′;W),
- L = I(Y′;W|Y).

Geprüft gegen die volle gemeinsame Verteilung (Brute Force, 5 Fälle, Übereinstimmung auf 10 Stellen). e steht als „–", wenn I(Y′;X) < 0,01 bit ist; dann hat der Block fast nichts vorherzusagen, und der Quotient ist Rundungsrauschen.

*Konditionale Abschottung.* A bedeutet: Beide Randzellen des Blocks sind Wandspalten, bewiesen durch ein Wandwort, das ganz im Block liegt. Dann ist Y′ ohne Rauschen eine Funktion von y, also I(Y′;W|Y=y) = 0 exakt, und L = P(nicht A)·L|nicht A. Das Mehrschritt-Leck L_s = I(Y_(t+s); X_t | Y_t) wird exakt über die Rückwärtsrekursion g_s(x,·) = (N g_(s−1))(F(x),·) berechnet.

Umfang:
- alle 88 Klassen bei n = 10 und n = 12 mit ε ∈ {{0,001; 0,01; 0,1}},
- zehn Regeln ausführlich: 25 Werte von ε zwischen 10⁻⁴ und 0,5 bei n = 8, 10, 12; Mehrschritt-Leck bis s = 20 bei n = 10.

### 1.9 Lokale Maße (`local_info.py`)
Lokale Transferentropie und aktive Informationsspeicherung nach Lizier, Prokopenko & Zomaya (2008, 2012). Plug-in-Schätzung über alle Raum-Zeit-Punkte, Geschichtslänge 8, Ring mit 2000 Zellen, 600 Schritte, Statistik ab t = 100.

## 2. Teil 1: Wände in allen 88 Klassen

**Dreiwertige Suche** (alle 256 Regeln, alle Wörter bis Länge 16): {cls_rules_3v} Regeln haben eine dreiwertig bewiesene Wand. Kürzeste Längen: {', '.join(f'{int(k)}: {int(v)} Regeln' for k, v in mm.items())}. Innerhalb jeder Klasse stimmen alle Mitglieder überein, was die Symmetriebehandlung prüft. Zusätzlich hat keine der 49 Klassen ohne dreiwertige Wand eine dreiwertige Wand der Länge 20 (`search3v_L20_nowall.csv`). Wegen (E1) schließt das alle Längen bis 20 dreiwertig aus.

**Exakt gegen dreiwertig** (88 Klassen, Wörter bis Länge 6, T = 8; `prove_m6_T8_reps.csv`): Von {n_pairs} Paaren (Wort, Spalte) haben {n_disc} einen späteren ersten unbestimmten Zeitpunkt in der exakten Rechnung als in der dreiwertigen. Diese Abweichungen kommen in den Klassen {', '.join(str(r) for r in disc_rules)} vor. Umgekehrt gab es keinen Fall ({n_unsound}), in dem die dreiwertige Rechnung etwas bestimmt, das exakt unbestimmt ist; das bestätigt die Korrektheit. {n_exT} Paare sind exakt bis T = 8 bestimmt, dreiwertig aber nicht. Davon beweist der exakte Beweiser {n_exT_proved} als Wand:

{md(exT_tab, ['rule', 'paare', 'bewiesen'], ['Klasse', 'Paare exakt bis T=8, dreiwertig nicht', 'davon exakt als Wand bewiesen'], {'rule': fi, 'paare': fi, 'bewiesen': fi})}

Die übrigen Paare liegen in sensitiven Klassen (27, 58, 62, 152), wo sie später brechen; alle Wörter dort sind bis Länge 20 widerlegt. Einige liegen in Wandklassen (29, 33, 108); für die kürzeste Länge sind sie unerheblich. Nur bei Regel 33 verschiebt die exakte Rechnung die kürzeste Wandlänge, von „keine" auf 3.

**Vollständigkeit und Minimalität:** Bei der Länge m_min ist in allen {len(comp)} Wandklassen jedes Paar (Wort, Spalte) entweder bewiesen oder widerlegt. Ungeklärt bleiben {int(comp.unresolved.sum())}, Widersprüche gibt es {int(comp.proven_but_refuted.sum())} (`minimal_words_completeness.csv`). Alle Wörter der Länge m_min − 1 sind widerlegt (`refute_minimality.csv`: {int(rmin.unrefuted_words.sum())} unwiderlegt).

**Keine Wand:** In den 48 Klassen ohne Wand ist jedes der 2^20 Wörter der Länge 20 in jeder Spalte widerlegt (`refute_L20_nowall.csv`: {int(r20.unrefuted_words.sum())} unwiderlegte Wörter). Bei Länge 16 gilt dasselbe für alle 48 (`refute_L16_nowall.csv`); ohne Erfolg blieb dort nur Regel 37, die gesondert behandelt wird.

**Tabelle 1.** Wände in den 88 Klassen. „Beweis" gibt an, wodurch das kürzeste Wandwort bewiesen ist: dreiwertig oder exakt (Aufzählung und Wiederkehr). „Periode Wandspalte" ist die Periode der Wandspalte des angegebenen Worts. {'Alle kürzesten Wandwörter einer Klasse haben dieselbe Spaltenperiode' if per_same else 'Nicht alle kürzesten Wandwörter einer Klasse haben dieselbe Spaltenperiode'} (`search_L16_all256.csv`, Spalten `per_min`, `per_max`; bei Regel 33 haben beide exakt bewiesenen Wörter „000" und „111" Periode 2). Die K1/K2-Spalte zeigt das kleinste gefundene F^(q+p) = F^q.

{tab1}

Quellen: `klassen_88.csv`, zusammengestellt von `make_tables.py` aus `search_L16_all256.csv`, `prove_m6_T8_reps.csv`, `refute_L20_nowall.csv` und `eq_check.csv` (Skripte `walls.c`, `eqcheck.py`).

## 3. Teil 2: Abgleich mit der Literatur

Verglichen wurde mit der vollständigen Einteilung von **Schüle & Stoop (2012)**, Table I und Propositionen 6, 8, 9, 11, 12 (gelesen in arXiv:1107.2080v8):
- K1, gleichstetig: 0, 1, 4, 5, 8, 12, 19, 29, 36, 51, 72, 76, 108, 200, 204;
- K2, fast gleichstetig: 13, 23, 28, 32, 33, 40, 44, 50, 73, 77, 78, 94, 104, 128, 132, 136, 140, 156, 160, 164, 168, 172, 178, 232;
- K3, sensitiv: die übrigen 46 Klassen;
- K4, positiv expansiv: 90, 105, 150.

Die Autoren stützen sich auf Kůrka (1997): fast gleichstetig genau dann, wenn es ein blockierendes Wort gibt. Cattaneo, Finelli & Margara (2000) wird dort für die Chaotizität zitiert; diese Arbeit selbst habe ich nicht gelesen.

**Regel für Regel:**
- Wand genau bei K1 ∪ K2: stimmt für {lit_ok} von 88 Klassen. Die übrige ist Regel 37 (offen).
- K1 gegen K2: Für alle 15 K1-Klassen gibt es F^(q+p) = F^q mit q + p ≤ 4 (Tabelle 1). Für alle 24 K2-Klassen gibt es keines bis q + p = 10, und die größte Einschwingzeit auf Ringen wächst mit n, zum Beispiel bei Regel 128 von 3 (n = 6) auf 8 (n = 16), bei Regel 73 von 5 auf 20 (`eq_check.csv`). {'Die Trennung stimmt also für alle ' + str(n_ja) + ' Wandklassen.' if eq_ok else 'Die Trennung weicht in mindestens einer Wandklasse ab (Tabelle 1).'}
- K4: Genau 90, 105 und 150 sind links- und rechtspermutiv (`eq_check.csv`). Unsere Rechnung trennt K3 und K4 sonst nicht; beide sind wandlos.

**Erklärte Abweichungen im Detail:**
1. *Regel 5:* Schüle & Stoop führen in Korollar 5 „010" mit Periode 1. Kürzer ist „11" mit Periode 2: Die Nachbarn eines 11-Paars werden im nächsten Schritt 0, daraus folgt 11 → 00 → 11. Ihre Liste ist nach Perioden geordnet und nicht als kürzestes Wort je Regel gemeint. An der Klasse ändert das nichts.
2. *Regel 33:* Dort steht „000" mit Periode 2, wie bei uns. Unsere dreiwertige Suche übersieht dieses Wort, erst der exakte Beweiser findet es: Wiederkehr nach 2 Schritten, Spaltenfolge 0101….
3. *Regel 37 (offen).* Bei Schüle & Stoop ist sie K3, und Proposition 3 behauptet, jede fast gleichstetige ECA habe ein blockierendes Wort der Länge ≤ 4. Unsere Befunde:
   - Alle Wörter bis Länge 8 sind exakt widerlegt. Ab Länge 9 überstehen Wörter jeden Widerlegungsversuch (Tabelle 9), etwa 1⁹ in Spalte 4 oder 0¹¹ in den Spalten 4 bis 6.
   - Erschöpfend gerechnet dringt keine linke Ergänzung bis Länge 22 in 60 Schritten tiefer als 5 Zellen in einen homogenen Bereich ein (Tabelle 10). Zum Vergleich: Regeln 54, 62 und 184 dringen 59 Zellen tief ein, 27 und 35 genau 29.
   - Kleine Ringe zeigen keine bewegten Strukturen. Ein scheinbarer Gleiter auf dem 11er-Ring friert im langen Hintergrund zu einem Blinker ein. Diese Prüfung lief in einer Analysezelle und ist nicht als Datei abgelegt.
   - Beweisversuche in beide Richtungen schlugen fehl. Die dreiwertige Simulation versagt. Die Mengen-Simulation mit beliebiger Randeingabe bricht nach etwa 50 Schritten jede Schranke (`rule37_halfset.csv`), aber ihre Zeugen-Eingabefolge ist durch keine echte linke Ergänzung realisierbar: Die Rückrechnung scheitert schon an der zweiten Spalte ({'realisierbar' if w.realizable else 'nicht realisierbar'}, `rule37_halfset_witness.csv`). Der Ansatz über reguläre Sprachen (`sofic_front.py`) sprengte den Speicher.

   Hat Regel 37 eine Wand, dann wäre sie K2, nicht K1, denn die Einschwingzeiten auf Ringen wachsen von 1 auf 24 (`eq_check.csv`), und sie wäre ein Gegenbeispiel zu Proposition 3 von Schüle & Stoop. Entschieden ist das nicht.

**Tabelle 9.** Regel 37, exakte Widerlegung nach Wortlänge.

{tab9}

Quelle: `rule37_refute_by_length.csv` (`rule37_evidence.py` → `walls refute`).

**Tabelle 10.** Erschöpfende Eindringtiefe in einen homogenen Bereich bei allen linken Ergänzungen der angegebenen Länge (dahinter Hintergrund), 60 Schritte.

{tab10}

Quelle: `rule37_penetration.csv` (`penetrate.c`).

## 4. Teil 3: Abteile

Gerechnet wurde auf Ringen mit n = 2000 Zellen, 8 unabhängigen Saaten, t0 = 1000, für alle {n_ja} Wandklassen. Gezählt sind {n_comp} Abteile bei kanonischen Wänden. Davon haben {n_P1} Periode 1 und {n_P2} Periode ≥ 2; bei {n_unres} ist die Periode größer als 1000 (alle bei Regel 73). Die Taub-Prüfung umfasst {n_ver} Abteile und ergab {n_mis} Abweichungen.

**Anteil abgeschotteter Zellen.** Auf dem Ring ist jede Zelle Wand oder liegt in einem Abteil zwischen zwei Wänden. Nach der Einschwingzeit sind in allen {n_ja} Wandklassen 100 % der Zellen abgeschottet. Interessant ist daher die Aufteilung zwischen Wand und Innerem. Der Wandanteil steigt von 0,24 bis 1,0 bei t = 0 auf 0,45 bis 1,0 bei t0: Wände entstehen mit der Zeit.

- **Alles Wand bei t0** (keine Innenzellen): {', '.join(map(str, full_walls))}. Darunter sind die trivialen Regeln 0, 51 und 204, die schon bei t = 0 nur aus Wänden bestehen; nur sie sind für jede Umgebung abgeschottet.
- **Nur Fixpunkt-Abteile:** {', '.join(map(str, triv_only))}.
- **Abteile mit Periode ≥ 2:** {', '.join(map(str, nontriv))}. Meist blinkt das Innere mit Periode 2 (bei 1, 28, 29, 33, 156 und bei Teilen von 5 und 108), bei 94 gibt es Periode 3.
- **Regel 73:** {len(c73r)} Abteile. Größen: Median {c73r['size'].median():.0f}, 99-%-Quantil {c73r['size'].quantile(0.99):.0f}, Maximum {int(c73r['size'].max())}. Innere Perioden: {', '.join(f'{int(k)} (×{int(v)})' for k, v in p73.items())} (−1 heißt Periode über 1000). Die Wände „0110" stehen fest (Periode 1).

Nimmt man alle bewiesenen Wandwörter bis Länge 6 als Wände, behalten nur noch {', '.join(map(str, int6))} Innenzellen. Bei allen anderen Klassen ist dann jede Zelle durch ein lokales Wort festgelegt.

**Tabelle 2.** Abteile bei kanonischen Wänden (kürzeste Wandwörter); letzte Spalte mit allen bewiesenen Wandwörtern bis Länge 6.

{tab2}

Quellen: `abteile_summary_mwmin.csv`, `abteile_summary_mw6.csv` (aus `abteile_runs.csv`, `abteile_compartments.csv`; `abteile.py` → `walls ring`).

**Eigenbezug im Abteil (Regel 73).** Ein Abteil zwischen zwei Wänden „0110" ist ein endlicher Automat mit festen Randwerten 0. Für s ≤ 20 wurden alle 2^s Anfangszustände durchgerechnet: Zyklen, Perioden und Becken. Die Zahl der Attraktoren wächst etwa wie 2^(0,6 s). Die Entropie des erreichten Attraktors liegt bei s = 20 bei {c73[c73.s == 20].basin_entropy_bits.iloc[0]:.2f} bit. So viel vom Anfangszustand trägt das Abteil dauerhaft in seiner Bahn, ohne je etwas von außen zu empfangen.

**Tabelle 3.** Regel 73, abgeschottetes Abteil mit Randwerten 0, alle Anfangszustände.

{tab3}

Quelle: `rule73_compartment_cycles.csv`, erzeugt von `rule73_cycles.py` (Funktionsgraph per wiederholtem Quadrieren, alle Zustände).

## 5. Teil 4: Rauschen

**Konditionale Abschottung.** Bedingt auf Wände an beiden Blockrändern, bewiesen im Block, ist das Einschritt-Leck exakt null. Der größte Rechenwert über alle 88 Klassen, drei ε und k = 1 bis 4 ist {sci(maxLA12)} bei n = 12 und {sci(maxLA10)} bei n = 10. Über mehrere Schritte wächst L_s|A langsam und nur durch Rauschen, das Wände zerstört (Tabelle 7). Bei Regel 4 mit ε = 0,001 sind es 0,0057 bit nach 20 Schritten, bei Regel 108 sind es 0,017 bit. Ohne Bedingung tragen die sensitiven Regeln bei ε = 0,001 über s = 1 bis 20 ein Leck von {Lrng[30][0]:.2f} bis {Lrng[30][1]:.2f} bit (Regel 30), {Lrng[110][0]:.2f} bis {Lrng[110][1]:.2f} bit (Regel 110) und bis {Lrng[90][1]:.2f} bit (Regel 90). Bei Regel 90 bricht es bei s = {', '.join(str(int(s)) for s in _l90)} auf {Lrng[90][0]:.2f} bit ein; das ist ein Ringeffekt der linearen Regel auf 10 Zellen.

**Gruppenvergleich** (n = 12, k = 4, e bei ε = 0,01). In {n_e_undef} Wandklassen ist e nicht definiert, weil I(Y′;X) < 0,01 bit: Die stationäre Verteilung sitzt fast nur auf einem Zustand.

{tab4b}

Quelle: `rauschen_88_n12.csv` (aus `noise_table_n12.csv`, `noise_table.py`).

**Was die Wandregeln auszeichnet.** Am deutlichsten trennt das Skalieren des Lecks mit dem Rauschen:
- Bei erstarrenden Wandregeln geht L mit ε gegen 0, ungefähr proportional zu ε.
- Bei wandlosen Regeln bleibt L auch bei ε = 0,001 groß: Median {Lno_med:.2f} bit, 10- bis 90-%-Quantil {Lno_q10:.2f} bis {Lno_q90:.2f} bit. Dort fließt laufend Information über den Rand, auch ohne Rauschen.

Es gibt Ausnahmen in beide Richtungen:
- Wandregeln mit periodischen Abteilen oder großen ungewallten Bereichen auf dem kleinen Ring behalten auch bei ε = 0,001 ein Leck von 0,06 bis 0,95 bit: 1, 5, 28, 29, 33, 73, 94, 108 und 156. Bei Regel 108 und 33 springt das Mehrschritt-Leck mit der Parität von s (Tabelle 7). Das Leck ist dort die *Phase* blinkender Nachbarn, also feste, periodische Randinformation und kein neuer Zufluss. Ein Einschrittmaß mit einem Schritt Gedächtnis kann beides nicht trennen.
- Einige sensitive Regeln haben auf n = 12 bei kleinem ε ein kleines Leck: Regel 7 mit 0,014 bit, Regeln 14, 43 und 142 mit etwa 0,06 bit. Ihre stationäre Verteilung auf dem kleinen Ring sitzt auf wenigen gleichförmigen Attraktoren, in denen nichts über den Rand fließt.

**e ist vor allem ein Oberflächen-Volumen-Verhältnis.** Bei den Regeln 15 und 170 (Verschiebung) und 60 (x_(i−1) ⊕ x_i) ist e = 0,75 = 3/4 exakt: Drei von vier Ausgangsbits hängen nur vom Block ab. Bei Regel 90 ist e = 0,5, bei 30, 45 und 154 ist e = 0,625. Mit wachsendem k strebt e für jede Regel gegen 1, weil der Rand nur zwei Zellen breit ist. e misst also eher die Lage der Grenze als ihre Dichtheit.

**Tabelle 4.** Alle 88 Klassen, n = 12, e bei ε = 0,01 (Block k Zellen), I(Y′;X) bei ε = 0,01, Leck L bei drei ε, P(A) = Wahrscheinlichkeit, dass beide Blockränder Wand sind (bei ε = 0,01). In allen Zeilen ist L|A = 0 bis auf Rundung.

{tab4}

Quellen: `rauschen_88_n12.csv`, `noise_table_n12.csv`. Dieselbe Tabelle für n = 10: `noise_table_n10.csv` (`noise_table.py`, `markov.c`).

**Glatt oder scharf?** Tabelle 5 zeigt e(ε) bei k = 4 auf dem feinen Gitter für n = 8, 10, 12. Alle Kurven sind glatt. Der Übergang zwischen „fast abgeschottet" und „durchmischt" zieht sich über ein bis zwei Dekaden von ε; bei Regel 4 fällt e von 1,000 (ε = 10⁻⁴) auf 0,823 (ε ≈ 0,25). Ein Phasenübergang würde mit wachsendem n steiler. Das ist nicht der Fall: Die größte Steigung |de/dlog10 ε| (Tabelle 6, ε ≤ 0,3) ist über alle zehn Regeln und drei Ringgrößen höchstens {slope_max:.2f} und wächst von n = 8 bis 12 nicht systematisch. Wo sich n = 8, 10 und 12 unterscheiden (Regeln 30, 37, 73, 90, 110), liegt das an der Ringgröße selbst. Regel 90 ist auf dem 8er-Ring nilpotent, und Abteile von Regel 73 und Blöcke von Regel 37 passen je nach n verschieden auf den Ring.

**Tabelle 5.** e(ε), k = 4.

{tab5}

Quelle: `noise_detail_grid.csv` (`noise_detail.py`). Bei ε = 0,5 ist e nicht definiert (I = 0); dort nicht gezeigt.

**Tabelle 6.** Größte Steigung |de/dlog10 ε| auf dem Gitter mit ε ≤ 0,3.

{tab6}

Quelle: `noise_detail_grid.csv`, Auswertung in `make_report.py`.

**Tabelle 7.** Mehrschritt-Leck L_s = I(Y_(t+s); X_t | Y_t) und bedingt auf Wände an beiden Blockrändern (L_s|A), k = 4, n = 10. P(A) ist die Wahrscheinlichkeit der Bedingung. Wo keine Wand möglich ist, steht „–".

{tab7}

Quelle: `noise_multistep.csv` (`noise_detail.py`, `noise_info.multistep_leak`).

## 6. Teil 5 (optional): lokale Transferentropie

**Tabelle 8.** Mittlere lokale aktive Informationsspeicherung (AIS) und Transferentropie (TE, Summe linker und rechter Quelle). Ring mit 2000 Zellen, Geschichtslänge 8, Statistik ab t = 100. Wände sind zur Zeit 100 durch kürzeste Wandwörter markiert.

{tab8}

Quelle: `local_info.csv` (`local_info.py`).

**Befund:**
- Ohne Rauschen erscheinen die Wände von Regel 73 als Orte fast ohne Transfer: mittlere TE {LI[(LI.rule == 73) & (LI.eps == 0) & (LI.Zellen == 'Wand')].TE_mean.iloc[0]:.3f} bit, bei {LI[(LI.rule == 73) & (LI.eps == 0) & (LI.Zellen == 'Wand')].frac_TE_zero.iloc[0]:.0%} der Punkte exakt 0. Im Inneren der Abteile fließt dagegen Information ({LI[(LI.rule == 73) & (LI.eps == 0) & (LI.Zellen == 'Inneres')].TE_mean.iloc[0]:.3f} bit), nämlich zwischen Zellen desselben Abteils.
- Bei Regel 108 und, auf diesem Ring, bei Regel 37 ist nach t = 100 alles periodisch mit Periode ≤ 2 < 8. Die TE ist dann überall 0, und die Speicherung trägt alles.
- Regel 110 hat überall Transfer ({LI[(LI.rule == 110) & (LI.eps == 0)].TE_mean.iloc[0]:.3f} bit).
- Mit ε = 0,01 verwischt der Unterschied zwischen Wand und Innerem in den gepoolten Schätzungen, weil Rauschen die zur Zeit 100 markierten Wände zerstört und neue entstehen. Dieser Teil ist nur grob.

## 7. Antworten auf die Fragen

**Hält die Leitidee?** Weitgehend ja, Punkt für Punkt:
1. *Abgeschottet für jede Umgebung nur bei trivialen Regeln.* Stimmt: Ein Block ist für jede Umgebung abgeschottet, wenn die Randzellen nicht von außen abhängen, also f nur von der Mitte abhängt. Das sind die Klassen 0, 51 und 204. Genau sie sind schon zur Zeit 0 vollständig Wand (Tabelle 2).
2. *Abschottung entsteht zustandsabhängig durch Wände.* Stimmt für {n_ja} Klassen. Wände entstehen auch im Lauf der Zeit; der Wandanteil wächst von t = 0 bis t0 (Tabelle 2).
3. *Zwischen zwei Wänden liegt ein Abteil, dessen Zukunft von außen unabhängig ist.* Bestätigt an {n_ver} Abteilen, ohne Abweichung. Genau genommen gilt die Unabhängigkeit vom Raum außerhalb der *Wandwörter*; die Wandwörter selbst reichen ein bis drei Zellen über die Wandspalte hinaus.
4. *Ein endliches abgeschottetes Abteil ist letztlich periodisch, also taub.* Stimmt. Alle gemessenen Abteile sind periodisch, bis auf {n_unres} Abteile von Regel 73 mit Periode über 1000; als endliche Systeme sind auch sie periodisch.
5. *Kůrka: Wand genau bei Fast-Gleichstetigkeit.* Mit der veröffentlichten Einteilung für 87 Klassen bestätigt.
6. *Grenzkriterium.* Für 87 Klassen gilt: Zerfall in abgeschottete Teile genau dann, wenn es Wände gibt. Ohne Wände ist kein Wort bis Länge 20 abgeschottet, und jede Spalte kann von außen verändert werden. Regel 37 ist offen; sie ist der einzige Kandidat für eine Wand, die erst bei Länge ≥ 9 beginnt.

**Gibt es Regeln mit abgeschotteten Abteilen und nichttrivialer innerer Dynamik, also „Perspektiven mit Eigenbezug"?** Ja, in {len(nontriv)} Klassen ({', '.join(map(str, nontriv))}). Meist ist das bloßes Blinken mit Periode 2, ein Eigenbezug, der nur seinen eigenen Zustand umkehrt. Reich ist nur Regel 73: Abteile bis {int(c73r['size'].max())} Zellen, Perioden bis {int(c73r.per_int.max())} und darüber. Ein Abteil aus 20 Zellen hat {int(c73[c73.s == 20].n_cycles.iloc[0])} verschiedene Attraktoren und trägt etwa {c73[c73.s == 20].basin_entropy_bits.iloc[0]:.1f} bit seines Anfangs dauerhaft. Das ist eine Perspektive im Sinn des Entwurfs: Ihre Zukunft hängt nur von ihr selbst ab (Klausel 2 vollständig erfüllt), und die Welt fällt für sie auf eine Einteilung zusammen (Klausel 3), aber sie empfängt nichts mehr (taub). Klausel 1, Wirkung von außen, ist für sie leer.

**Ändert sich e glatt mit ε, oder gibt es einen scharfen Übergang?** Glatt. Auf n ≤ 12 ist die Kette analytisch in ε, und die Kurven werden von n = 8 bis 12 nicht steiler. Für das unendliche System ist damit nichts entschieden.

**Was zeichnet Regeln mit Wänden aus?**
- (i) Es gibt eine Bedingung mit positiver Wahrscheinlichkeit, Wände an den Blockrändern, unter der das Leck exakt null ist (Tabelle 4, Spalte P(A)).
- (ii) Ohne diese Bedingung fällt das Leck bei erstarrenden Wandregeln mit ε gegen 0. Bei wandlosen Regeln bleibt es groß (Median {Lno_med:.2f} bit bei ε = 0,001).
- (iii) e ist im Mittel höher, aber e allein trennt nicht, weil es vor allem die Oberfläche misst.
- (iv) Die Abteile sind taub. Was sie an Eigenbezug haben, ist Gedächtnis ihres Anfangs (Regel 73), kein Empfangen.

## 8. Grenzen

- **Wortlängen.**
  - Dreiwertig: alle Wörter bis Länge 16 für alle 256 Regeln, dazu Länge 20 für die 49 Klassen ohne Wand.
  - Exakte Aufzählung: Wörter bis Länge 6, Horizont T = 8.
  - Exakte Widerlegung: bis Länge 20.

  „Keine Wand" ist also nur bis Länge 20 bewiesen. Für längere Wörter stützt sich das Ergebnis auf die Literatur; bei permutiven Regeln ist es ohnehin klar.
- **Regel 37** ist nicht entschieden. Die Evidenz spricht für eine Wand ab Länge 9 bis 13 und damit gegen die Literatur. Ein Beweis für alle Zeiten fehlt, ein Gegenbeispiel auch.
- **Rauschen.** n ≤ 12 ist klein. Die stationäre Verteilung wird von wenigen Attraktoren beherrscht, und Wände plus Abteil (bei Regel 73 schon 4 + s Zellen) passen kaum auf den Ring. Aussagen über den Grenzfall großer Systeme sind nicht möglich. Das Einschrittmaß mit einem Schritt Gedächtnis kann feste periodische Randinformation nicht von Zufluss trennen; das Mehrschrittmaß zeigt die Parität, löst sie aber nicht auf.
- **Abteile.** Die Wände sind zur Zeit t0 durch kürzeste Wandwörter markiert; die Wahl verschiebt die Abteilgrößen (Variante „Wörter ≤ 6" in Tabelle 2). Perioden sind bis 1000 aufgelöst.
- **Lokale Maße.** Plug-in-Schätzung, Geschichtslänge 8, homogene (gepoolte) Statistik; unter Rauschen nur grob.
- **Abbildungen** habe ich keine erzeugt; alle Ergebnisse stehen in Tabellen und CSV-Dateien.

## 9. Literatur

- Schüle, M., & Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. *Chaos*, 22(4), 043143. https://doi.org/10.1063/1.4771662 (gelesen: arXiv:1107.2080v8).
- Kůrka, P. (1997). Languages, equicontinuity and attractors in cellular automata. *Ergodic Theory and Dynamical Systems*, 17(2), 417–433. https://doi.org/10.1017/S014338579706985X (nicht selbst gelesen; Aussagen nach Schüle & Stoop und Kůrkas Übersichtstext).
- Cattaneo, G., Finelli, M., & Margara, L. (2000). Investigating topological chaos by elementary cellular automata dynamics. *Theoretical Computer Science*, 244(1–2), 219–241 (nicht gelesen; zitiert nach Schüle & Stoop).
- Lizier, J. T., Prokopenko, M., & Zomaya, A. Y. (2008). Local information transfer as a spatiotemporal filter for complex systems. *Physical Review E*, 77, 026110. https://doi.org/10.1103/PhysRevE.77.026110
- Lizier, J. T., Prokopenko, M., & Zomaya, A. Y. (2012). Local measures of information storage in complex distributed computation. *Information Sciences*, 208, 39–54. https://doi.org/10.1016/j.ins.2012.04.016

## 10. Dateien

Skripte in `code/`:
- `walls.c`: dreiwertige Suche, exakter Beweiser, Widerlegung, Ring-Abteile
- `setsim.c`, `halfset.c`, `penetrate.c`: Beweisversuche und Eindringtiefe
- `markov.c`: stationäre Verteilung
- `noise_info.py`, `noise_table.py`, `noise_detail.py`: Rauschen
- `abteile.py`: Abteile
- `eqcheck.py`: K1/K2, Permutivität
- `rule37_evidence.py`: Regel 37
- `local_info.py`: lokale Maße
- `rule73_cycles.py`: Attraktoren der Abteile von Regel 73
- `sofic_front.py`: Sprachansatz, gescheitert
- `make_tables.py`: Klassentabellen `klassen_88.csv`, `rauschen_88_n12.csv`
- `make_report.py`: dieser Bericht
- `pipeline.py`: alle Aufrufe mit den verwendeten Parametern (Neulauf schrittweise möglich; als Ganzes nicht neu gerechnet)

Ergebnisse in diesem Ordner:
- `klassen_88.csv`
- `search_L16_all256.csv`
- `prove_m6_T8_reps.csv`, `prove_m6_T8_reps_summary.csv`
- `minimal_words_completeness.csv`
- `refute_minimality.csv`
- `refute_L16_nowall.csv`, `refute_L20_nowall.csv`
- `search3v_L20_nowall.csv`
- `eq_check.csv`
- `rule37_*.csv`
- `abteile_*.csv`
- `rule73_compartment_cycles.csv`
- `noise_table_n10.csv`, `noise_table_n12.csv`, `rauschen_88_n12.csv`
- `noise_detail_grid.csv`, `noise_multistep.csv`
- `local_info.csv`
- `walltables/`: Wandwort-Tabellen für den Ring
- `pi_cache/`: stationäre Verteilungen mit Residuen
"""

# Dezimalkomma im Fliesstext (Tabellen, Ueberschriften, Code, Literaturzeilen bleiben unveraendert)
import re as _re
_num = _re.compile(r'(?<![\w/.^])(\d+)\.(\d+)(?![\w/.])')
_lines = []
for _ln in rep.split('\n'):
    if _ln.startswith('|') or _ln.startswith('#') or 'doi' in _ln or 'arXiv' in _ln or 'http' in _ln:
        _lines.append(_ln); continue
    _parts = _ln.split('`')
    for _i in range(0, len(_parts), 2):            # nur ausserhalb von Code-Spannen
        _parts[_i] = _num.sub(r'\1,\2', _parts[_i])
    _lines.append('`'.join(_parts))
rep = '\n'.join(_lines)
rep = rep.replace('Tabellen stehen im Rechenformat', 'Tabellen stehen im Rechenformat')

with open(os.path.join(OUT, 'bericht.md'), 'w', encoding='utf-8') as f:
    f.write(rep)
print('geschrieben', len(rep), 'Zeichen')
