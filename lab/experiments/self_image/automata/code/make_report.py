"""make_report.py -- schreibt lab/experiments/self_image/automata/bericht.md aus den CSV-Dateien.
Jede Zahl im Text wird hier aus einer CSV-Datei gelesen oder berechnet.
"""
import os

import numpy as np
import pandas as pd

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = pd.read_csv(os.path.join(OUT, 'zusammenfassung.csv'))
PF = pd.read_csv(os.path.join(OUT, 'pareto_form.csv'))
PP = pd.read_csv(os.path.join(OUT, 'pareto_punkte.csv'))
CH = pd.read_csv(os.path.join(OUT, 'checks.csv'))
AB = pd.read_csv(os.path.join(OUT, 'abteile_k4.csv'), dtype={'Lword': str, 'Rword': str})
P12 = pd.read_csv(os.path.join(OUT, 'profile', 'profile_n12.csv'))
ABK = pd.read_csv(os.path.join(OUT, 'profile', 'abteile_k4_k.csv'))

SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def de(x, nd=3):
    """Zahl im Fliesstext: Dezimalkomma."""
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return '–'
    return f'{x:.{nd}f}'.replace('.', ',').replace('-', '−')


def sci(x, nd=1):
    """wissenschaftlich im Text, z. B. 5,1·10⁻¹²."""
    if x == 0:
        return '0'
    e = int(np.floor(np.log10(abs(x))))
    mant = x / 10 ** e
    if abs(round(mant, nd)) >= 10:
        e += 1
        mant = x / 10 ** e
    return f'{mant:.{nd}f}'.replace('.', ',') + '·10' + str(e).translate(SUP)


def deps(x):
    """Rauschstaerke wie im Text: 0,001, 0,01, 0,1."""
    return f'{x:g}'.replace('.', ',')


def tf(x, nd=3):
    """Zahl in Tabellen: Dezimalpunkt wie in den CSV-Dateien."""
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return '–'
    v = round(float(x), nd)
    if v == 0:
        v = 0.0
    return f'{v:.{nd}f}'


def te(x):
    if not np.isfinite(x):
        return '–'
    return f'{x:.1e}'


def ig(v):
    return f'{int(v):,}'.replace(',', ' ')


def h2(p):
    return float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


def row(cells):
    return '| ' + ' | '.join(str(c).replace('|', '\\|') for c in cells) + ' |'


def table(header, rows):
    out = [row(header), row(['---'] * len(header))]
    out += [row(r) for r in rows]
    return '\n'.join(out)


def q(rule, n=12, m=4, eps=0.01):
    r = S[(S.rule == rule) & (S.n == n) & (S.m == m) & (S.eps == eps)]
    return r.iloc[0]


L = []  # Zeilen des Berichts
w = L.append

# ---------------------------------------------------------------- Kennzahlen
n12 = S[(S.n == 12) & (S.m == 4) & (S.eps == 0.01)].set_index('rule')
undef = sorted(n12[~np.isfinite(n12.e)].index)
nontriv = n12.drop(index=[51, 204])
eu_max = nontriv.e_u.max()
eu_max_rules = sorted(nontriv[nontriv.e_u >= eu_max - 1e-9].index)
eu_max_rule = '/'.join(str(r) for r in eu_max_rules)
eu_min = nontriv.e_u.min()
zu_min = nontriv.Z_u[nontriv.Z_u > 1e-9].min()
C_max_rule = '/'.join(str(r) for r in sorted(n12[n12.C >= n12.C.max() - 1e-9].index))
unif = sorted(n12[(n12.H_pi - 12).abs() < 1e-9].index)
W_zero = sorted(n12[n12.W_u.abs() < 1e-9].index)
W_max_rule = n12.W_u.idxmax()
chk_all = bool(CH.bestanden.all())
chk_rep = CH[CH.pruefung.str.startswith('Bericht')].max_abweichung.max()
chk_dense = CH[CH.pruefung.str.startswith('Dichte')].max_abweichung.max()
res_max = CH[CH.pruefung.str.startswith('Residuum')].max_abweichung.max()
zid = CH[CH.pruefung.str.startswith('Kettenregel Rec')].max_abweichung.max()
dpi = CH[CH.pruefung.str.startswith('Datenverarbeitung')].max_abweichung.max()

# Selbstbild
sig12 = n12.sig1
sig_unif = 4 * (1 - h2(0.01)) / 12
allpi = S.copy()
top = allpi.loc[allpi.sig1.idxmax()]
wshare = (n12.Welt1 / n12.Pred1).where(n12.Pred1 >= 0.01)
ws_rule = wshare.idxmax()
sigu_k = S[(S.k_sig_u != 1) & (S.sig_u_max > 1e-9)]
kpi_bad = S[(S.k_sig != 1)]
assert set(kpi_bad.rule) <= {0}
dpi_gap = float((S.sig_max - S.sig1).max())
sig_eps = {eps: S[(S.m == 4) & (S.eps == eps)].groupby('n').sig1.max() for eps in (0.001, 0.01, 0.1)}

# Abteile
ok = AB[AB.status == 'ok']
det = ok[ok.eps == 0]
n_conf = len(det)
n_states = int(det.nA.sum())
viol = int(det.viol_det.sum()) + int(det.viol_wall.sum())
noisy = ok[ok.eps > 0]
ibo_top = noisy.loc[noisy.I_BO_A.idxmax()]
z1 = noisy[(noisy.eps == 0.001) & (noisy.I_BO_A > 1e-3)].copy()
z1['ratio'] = z1.I_BO_A / z1.maxF
n_corr = len(z1)
frac_corr = float((z1.ratio > 1).mean())
med_ratio = float(z1.ratio.median())
low_ratio_rules = sorted(z1[z1.ratio < 3].rule.unique())
all1 = noisy[noisy.eps == 0.001]
n_all1 = len(all1)
n_f_gt = int((all1.maxF > all1.I_BO_A + 1e-12).sum())
skipped = AB[(AB.status != 'ok')].drop_duplicates(['rule', 'n', 'm'])
# Flaeche unter der Front: Spannweite ueber n >= 2m
def spread(var, m, eps, n0):
    d = PF[(PF.variante == var) & (PF.m == m) & (PF.eps == eps) & (PF.n >= n0)].HV_norm
    return float(d.max() - d.min())
spr_int = max(spread('Eingriff', m, eps, 2 * m) for m in (2, 3, 4) for eps in (0.001, 0.01, 0.1))
spr_obs = max(spread('stationaer', m, eps, 2 * m) for m in (2, 3, 4) for eps in (0.001, 0.01, 0.1))


# ---------------------------------------------------------------- nach Pruefung: zusaetzliche Kennzahlen
def NP(nr):
    return f'*[nach Prüfung, {nr}]*'


# (1) Selbstbild je Blockgroesse (Faelle mit Bild_1 >= 0,1 bit)
selb = []
for mm in (2, 3, 4):
    d = S[(S.m == mm) & (S.Pred1 >= 0.1)].copy()
    d['share'] = d.Welt1 / d.Pred1
    t = d.loc[d.share.idxmax()]
    selb.append(dict(m=mm, faelle=len(d), ueber_halb=int((d.share > 0.5 + 1e-9).sum()), genau_halb=int(((d.share - 0.5).abs() <= 1e-9).sum()),
                     median=float(d.share.median()),
                     maxs=float(d.share.max()), max_rule=int(t.rule), max_n=int(t.n), max_eps=float(t.eps), max_bild=float(t.Pred1)))
SELB = pd.DataFrame(selb).set_index('m')
r90m2 = S[(S.rule == 90) & (S.n == 12) & (S.m == 2) & (S.eps == 0.01)].iloc[0]
dyall = S[S.rule.isin([8, 32, 40, 128, 136, 160, 168])]
dytop = dyall.loc[dyall.sig1.idxmax()]
# (2) Knick ueber m, Gewichtung pi_B x pi_E
KM = pd.read_csv(os.path.join(OUT, 'knick_m_front.csv')).set_index(['m', 'eps'])
ap4 = S[(S.n == 12) & (S.m == 4) & ~S.rule.isin([0, 51, 204])]
apa = {e: ap4[(ap4.eps == e) & (ap4.e_ap > 0.865)] for e in (0.001, 0.01)}
apw = {e: apa[e][apa[e].W_ap > 0.01] for e in (0.001, 0.01)}
fap = PF[(PF.variante == 'Ay_Polani') & (PF.n == 12) & (PF.m == 4)].set_index('eps')
spr_ap = max(spread('Ay_Polani', mm, e, 2 * mm) for mm in (2, 3, 4) for e in (0.001, 0.01, 0.1))
# (4) Weltbild am Knick ueber n (Regel 35, m = 4)
w35a = S[(S.rule == 35) & (S.m == 4) & (S.eps == 0.001)].set_index('n').sort_index()
w35b = S[(S.rule == 35) & (S.m == 4) & (S.eps == 0.01)].set_index('n').sort_index()
# (5) Abteile im Grenzfall eps -> 0 (n = 10, 12)
GF = pd.read_csv(os.path.join(OUT, 'abteile_grenzfall.csv'))
gk = GF[GF['korreliert_1e-3']]
gk_keep = gk[gk.korrelation_bleibt]
gk_gone = gk[~gk.korrelation_bleibt]
gk_pa = gk[gk.PA_faellt]
g13 = GF[(GF.rule == 13) & (GF.m == 3)]
r13 = [float(v) for e in (0.001, 0.0001, 1e-05) for v in (g13[f'maxF_{e:g}'] / g13[f'I_BO_A_{e:g}'])]
r13min, r13max = min(r13), max(r13)
g94 = GF[(GF.rule == 94) & (GF.n == 10) & (GF.m == 2)].iloc[0]
g73 = GF[(GF.rule == 73) & (GF.n == 12) & (GF.m == 3)].iloc[0]
# (8) kleinere
red_neg = n12[n12.Red1 < -1e-9]
red_clear = red_neg[red_neg.Red1 < -1e-3].sort_values('Red1')
red_weak = red_neg[red_neg.Red1 >= -1e-3]

# ---------------------------------------------------------------- Kopf
w('# Klausel 4 in elementaren zellulären Automaten: Selbstbild, Weltbild und Eigenanteil')
w('')
w('Teilbericht „Automaten" zur vierten Klausel des Entwurfs „Information für S" (S trägt ein Bild eines Ganzen, in dem S vorkommt), '
  'im Anschluss an die Notiz zum Grenzkriterium (`../../../../theory/identity/the-boundary-criterion.md`) und den Automaten-Bericht '
  '(`../../boundary_criterion/automata/report.md`, mit dessen Korrekturkasten). Stand 15.12.2026. Gerechnet im Container, ein Prozess je Lauf.')
w('')
w('Jede Zahl stammt aus einer Datei in `./`; unter jeder Tabelle stehen die CSV-Datei und das Skript, '
  'das sie erzeugt hat. Die Skripte liegen in `code/`. Im Fließtext steht das Dezimalkomma, in den Tabellen der Dezimalpunkt wie in den CSV-Dateien. '
  'Alle Informationsgrößen in bit.')
w('')
w('**Nach unabhängiger Prüfung überarbeitet** (`../pruefung/pruefbericht-automaten.md`, Code in `../pruefung/automaten/`). Der Prüfer hat alle Tabellen, '
  'Profile und Zahlen des Fließtexts mit eigenem Code nachgerechnet (größte Abweichung 5·10⁻¹¹ bit) und die vier Sätze bewiesen. Er fand einen Fehler, '
  'drei Lücken und neun Ungenauigkeiten. Jede Änderung ist mit *[nach Prüfung, Nr.]* markiert; die Nummern folgen Abschnitt 6 des Prüfberichts '
  '(1 bis 8 verlangt; 9a und 9b empfohlen: Begründung des Selbstbilds mit Aufzeichnungs-Variante, „stationär" statt „beobachtet"). Neu gerechnet '
  'wurden dafür die Gewichtung π_B ⊗ π_E (`apflow.c`), der Knick für Blöcke bis 14 Zellen (`knick_m.py`) und die Abteile bei ε = 10⁻⁴ und 10⁻⁵ '
  '(`abteile_eps.py`).')
w('')

# ---------------------------------------------------------------- Kurzfassung
r35_1 = q(35, eps=0.001)
r3_1 = q(3, eps=0.001)
r232 = q(232)
f_int = PF[(PF.variante == 'Eingriff') & (PF.m == 4)]
f_obs = PF[(PF.variante == 'stationaer') & (PF.m == 4)]
hv_int = f_int[(f_int.eps == 0.01)].set_index('n').HV_norm
hv_obs = f_obs[(f_obs.eps == 0.01)].set_index('n').HV_norm
fpi12 = PF[(PF.variante == 'Eingriff_pi') & (PF.m == 4) & (PF.n == 12)].set_index('eps')
fob12 = PF[(PF.variante == 'stationaer') & (PF.m == 4) & (PF.n == 12)].set_index('eps')
w('## 0. Kurzfassung')
w('')
w(f'1. **Prüfung.** Alle {len(CH)} Prüfungen bestehen. Geprüft sind die Regeln 204, 0 und 170 gegen geschlossene Formeln, der Zufluss unter '
  f'Eingriff gegen eine geschlossene Formel, drei Fälle gegen eine Rechnung mit voller Übergangsmatrix und alle Überschneidungen mit dem Bericht '
  f'(Einschritt- und Mehrschritt-Größen bei n = 10 und 12); die größte Abweichung vom Bericht ist {sci(chk_rep)} bit. Die Residuen der stationären '
  f'Verteilungen sind höchstens {sci(res_max, 2)} {NP(8)}.')
w(f'2. **Eigenanteil und Zufluss.** Z = I(B′;E|B) = (1 − e)·I(B′;X) gilt identisch und stimmt mit dem Bericht überein. Unter Eingriff '
  f'(gleichverteilte Startzustände) ist der Zufluss nur eine Eigenschaft der Regel: Z_u = (λ_l + λ_r)(1 − h(ε)), λ = Anteil der '
  f'Nachbarschaften, in denen f vom linken bzw. rechten Nachbarn abhängt. Außer 51 und 204 (e_u = 1) liegt e_u bei m = 4 zwischen '
  f'{de(eu_min)} und {de(eu_max)} (Regeln {eu_max_rule}); unter π liegt e bei erstarrenden Regeln viel höher (Regel 76: {de(q(76).e)} gegen {de(q(76).e_u)}). '
  f'Weil λ_l + λ_r für jede nicht abgeschottete Klasse mindestens ½ ist, gilt e_u ≤ 1 − 1/(2m) {NP(2)}.')
w(f'3. **Weltbild.** Unter π reicht die Korrelation I(B;E) bei n = 12, m = 4, ε = 0,01 von 0 (gleichverteiltes π) bis '
  f'{de(n12.C.max())} bit (Regeln {C_max_rule}). Unter Eingriff ist das Weltbild F_k = I(B_(t+k);E_t|B_t) genau bei '
  f'{", ".join(str(r) for r in W_zero)} für alle k null, unter jeder Gewichtung mit voller Stützung {NP(3)}; mit gleichverteiltem Eingriff erreicht '
  f'es sonst bis {de(n12.W_u.max())} bit (Regel {W_max_rule}). Förderband-Regeln sammeln es langsam: Regel 35 hat bei ε = 0,001 einen Zufluss von '
  f'{de(r35_1.Z_u)} bit pro Schritt und ein Weltbild von {de(r35_1.W_u)} bit nach k = {int(r35_1.k_W_u)} Schritten. Das ist der Wert für n = 12; '
  f'für n = 8 bis 12 liegt er zwischen {de(w35a.loc[8:].W_u.min())} und {de(w35a.loc[8:].W_u.max())} bit, und das Maximum liegt bei n = 12 schon im '
  f'Bereich des Ringumlaufs (k ≥ n − m) {NP(4)}.')
w(f'4. **Selbstbild.** σ_k = I(B_t;X_(t+k))/H(X_(t+k)) ist unter π immer bei k = 1 am größten (Datenverarbeitung; in den Daten übertrifft kein '
  f'σ_k den Wert σ₁ um mehr als {sci(max(dpi_gap, 1e-16))}). Bei n = 12, m = 4, ε = 0,01 liegt σ₁ zwischen 0 und {de(sig12.max())} (Regel {sig12.idxmax()}); gleichverteiltes π gibt '
  f'{de(sig_unif)}. Bei Blöcken aus 4 Zellen geht das Bild überwiegend über B selbst (über den Rest bei k = 1 höchstens {de(wshare.max() * 100, 0)} % bei n = 12, ε = 0,01, '
  f'Regel {ws_rule}; über alle n und ε höchstens {de(SELB.loc[4].maxs * 100, 1)} %); bei 2 Zellen nicht: Dort geht in {int(SELB.loc[2].ueber_halb)} von {int(SELB.loc[2].faelle)} Fällen mehr als die '
  f'Hälfte über den Rest (in {int(SELB.loc[2].genau_halb)} weiteren genau die Hälfte), bei Regel 90 alles {NP(1)}. Bei Förderbändern wandert das Bild mit k in den Rest. Fast verlustfrei wird es nur, wenn das '
  f'Ganze kaum Entropie hat; das folgt schon aus σ ≤ H(B)/H(π) {NP("9a")}: σ₁ = {de(top.sig1)} bei Regel {int(top.rule)}, '
  f'n = {int(top.n)}, ε = {deps(top.eps)}, m = {int(top.m)}; die Schranke 1 − n·h(ε)/H(π) liegt dort bei {de(top.sig_schranke)}.')
r150a, r150b = q(150, eps=0.001), q(150)
w(f'5. **Zielkonflikt.** Unter π gibt es hohen Eigenanteil mit viel Welt: e = {de(r232.e)} mit I(B;E) = {de(r232.C)} bit (Regeln 23/77/178/232), '
  f'e = {de(r150a.e)} mit {de(r150a.C)} bit (105/150 bei ε = 0,001). Bei 23/77/178/232 ist das gemeinsame Phase, kein Empfang: Der π-gewichtete Fluss ist '
  f'nur {de(r232.W_pi)} bit. Bei 105/150 ist „kein Empfang" eine Deutung (Fluss {de(r150a.W_pi)} bit bei ε = 0,001, {de(r150b.W_pi)} bit bei ε = 0,01) '
  f'{NP(6)}. Ob es den Zielkonflikt unter Eingriff gibt, hängt an drei Wahlen {NP(2)}. (a) Mit gleichverteiltem Eingriff, dem Eigenanteil unter derselben '
  f'Gewichtung und m = 4 liegen oberhalb von e_u = {de(eu_max)} nur 51 und 204, ohne Weltbild; die Front ist eine Treppe mit einer Lücke von e = 1 bis '
  f'{de(eu_max)} und einem steilen Anstieg bei Regel 35. Die Lücke folgt aus e_u ≤ 1 − 1/(2m) und schrumpft mit m: Der Knick liegt bei '
  f'{de(KM.loc[(2, 0.01)].knick)}, {de(KM.loc[(4, 0.01)].knick)}, {de(KM.loc[(8, 0.01)].knick)} und {de(KM.loc[(14, 0.01)].knick)} für m = 2, 4, 8 und 14. '
  f'(b) Mit der Gewichtung π_B ⊗ π_E, die die Definition von Ay und Polani im stationären Prozess ergibt, gibt es keine Lücke: Oberhalb von 0,865 liegen '
  f'{len(apa[0.01])} Klassen, {len(apw[0.01])} davon mit {de(apw[0.01].W_ap.min())} bis {de(apw[0.01].W_ap.max())} bit Weltbild (n = 12, m = 4, ε = 0,01); '
  f'die Front fällt steil ab. (c) Mit dem Eigenanteil der Notiz (unter π) hat Regel 164 e = {de(q(164).e)} bei {de(q(164).W_u)} bit Weltbild unter '
  f'gleichverteiltem Eingriff. Ab n = 2m hängen die Eingriffs-Fronten kaum an der Ringgröße (Fläche schwankt um höchstens {de(spr_int)}, unter π_B ⊗ π_E '
  f'um {de(spr_ap)}); die Front unter π schwankt um bis {de(spr_obs)}, mit der Teilbarkeit von n.')
w(f'6. **Abteile.** In {n_conf} Konfigurationen (39 Wandklassen, n = 10 bis 12, Abteile aus 2 bis 4 Zellen) ändert ohne Rauschen keine Änderung jenseits '
  f'der Wandwörter die Bahn des Abteils: {viol} Abweichungen bei {ig(n_states)} Startzuständen und je 2^n Schritten. Eine stationäre Verteilung gibt es aber '
  f'nur mit Rauschen, und dann ist auch das Bild positiv. „Korreliert, aber kein Bild" gilt deshalb als Grenzfall ε → 0 {NP(5)}: Von den {len(gk)} '
  f'Konfigurationen (n = 10, 12) mit I(B;O|A) > 0,001 bit bei ε = 0,001 behalten {len(gk_keep)} bei ε = 10⁻⁵ mehr als 0,001 bit, während das größte F_k '
  f'dort höchstens {de(gk_keep["F_durch_I_1e-5"].max() * 100, 1)} % davon ist und mit ε fällt. Ausnahmen: In {len(gk_gone)} Konfigurationen (Regeln '
  f'{", ".join(str(r) for r in sorted(gk_gone.rule.unique()))}) verschwindet die Korrelation selbst mit ε, und bei Regel 13 (m = 3) ist das Bild bei jedem ε '
  f'{de(r13min, 0)}- bis {de(r13max, 0)}-mal größer als die Korrelation.')
w('')

# ---------------------------------------------------------------- 1. Größen
w('## 1. Rahmen und Größen')
w('')
w('Der Ring hat n Zellen, Bit i des Zustands ist Zelle i, Regeln nach Wolfram. Die Kette ist X_(t+1) = F(X_t) ⊕ η_t; jede Zelle kippt nach dem Schritt '
  'unabhängig mit Wahrscheinlichkeit ε. Für ε > 0 sind alle Übergänge möglich, π ist eindeutig und verschiebungsinvariant; die Lage des Blocks spielt '
  'keine Rolle. Der Block B sind m benachbarte Zellen, E ist der Rest des Rings, X = (B, E). Gerechnet wird für die 88 Klassenvertreter, m = 2, 3, 4, '
  'n = 6 bis 12, ε ∈ {0,001; 0,01; 0,1} und Horizonte k = 0 bis 24. Spiegelung und Komplement lassen alle Größen unverändert (das Rauschen ist '
  'symmetrisch, π und u gehen in sich über), deshalb genügen die Vertreter.')
w('')
w('**Eingriff.** Ein Eingriff setzt den vollen Zustand X_t = x (Start in x). Weil X_t der volle Zustand einer Markov-Kette ist, ist das Gesetz von '
  'X_(t+k) nach dem Setzen dasselbe wie nach dem Bedingen: P^k(x, ·). Unterschiede zwischen „stationär gewichtet" und „gleichverteilt gesetzt" entstehen '
  'nur durch die Gewichtung der gesetzten Zustände. Gerechnet werden drei Gewichtungen: π (so oft, wie die Dynamik die Zustände selbst besucht), u, die '
  'Gleichverteilung auf allen 2^n Zuständen (jede Alternative, die die Dynamik zulässt, einmal; B_t und E_t unabhängig), und π_B ⊗ π_E, die '
  f'Randverteilungen von Block und Rest unter π, unabhängig zusammengesetzt {NP(3)}. Die Paarung unter π hieß vor der Prüfung „beobachtet". In der Notiz '
  f'(Satz 3) heißt „beobachtet" aber: bedingt auf die eigene Geschichte des Teils statt auf den Weltzustand. Hier ist immer auf den vollen Weltzustand '
  f'bedingt, und die Paarung heißt jetzt „stationär" {NP("9b")}.')
w('')
w('**Größen.** Alle exakt aus der Übergangsmatrix, ohne Stichproben.')
w('')
w(table(['Größe', 'Definition', 'Rolle'], [
    ['e', 'I(B′;B)/I(B′;X) unter π; undefiniert bei I(B′;X) < 0,01 bit', 'Eigenanteil (Klausel 2), wie im Bericht'],
    ['Z', 'I(B′;E|B) = I(B′;X) − I(B′;B) = (1 − e)·I(B′;X)', 'Zufluss pro Schritt (Leck L des Berichts)'],
    ['e_u, Z_u', 'dasselbe unter u', 'Eigenanteil und Zufluss unter Eingriff'],
    ['I(B;E)', 'I(B_t;E_t) unter π', 'Weltbild als Korrelation'],
    ['F_k', 'I(B_(t+k);E_t|B_t) unter u', 'Weltbild unter Eingriff, Horizont k (Klausel 1)'],
    ['W_u', 'max F_k über k = 1..24', 'Weltbild unter Eingriff, ein Wert je Block'],
    ['L_k, W_π', 'I(B_(t+k);E_t|B_t) unter π, max über k', 'Mehrschritt-Leck des Berichts = Eingriff mit π-Gewichten'],
    ['e_ap, W_ap', f'e und max_k I(B_(t+k);E_t|B_t) unter π_B ⊗ π_E {NP(2)}', 'Eingriff mit der Gewichtung nach Ay und Polani'],
    ['σ_k', 'I(B_t;X_(t+k))/H(X_(t+k)) unter π', 'Selbstbild (Klausel 4)'],
    ['Selbst_k', 'I(B_t;B_(t+k))', 'Anteil des Bildes über B selbst'],
    ['Welt_k', 'I(B_t;E_(t+k)|B_(t+k)) = I(B_t;X_(t+k)) − Selbst_k', 'Anteil über den Rest'],
    ['Red_k', 'Selbst_k + I(B_t;E_(t+k)) − I(B_t;X_(t+k))', 'Ko-Information: was B über sich und den Rest doppelt weiß'],
]))
w('')
w('**Warum F_k als Maß unter Eingriff.** (i) F_k hat die Form des Informationsflusses von Ay und Polani (2008) von E_t nach B_(t+k) bei festgehaltenem '
  'B_t, ausgewertet mit einer gesetzten gleichverteilten Referenz. Ihre Definition legt die Referenz selbst fest: die festgehaltene Größe nach ihrer '
  'beobachteten Verteilung, die Quelle nach ihrer Verteilung unter Eingriff in die festgehaltene Größe. Im stationären Prozess, als Kausalnetz über die '
  'Zeit gelesen, ist E_t kein Nachfahre von B_t; das ergibt π_B ⊗ π_E (Lesart des Prüfers, Befund 6; die Quelle ist hier nicht neu gelesen). Die '
  'Gleichverteilung ist also eine Setzung, wie die Referenz größter Entropie bei der effektiven Information. Nicht von ihr hängen die Nullstellen von F_k '
  'ab (0, 51, 204 unter jeder Gewichtung mit voller Stützung); von ihr hängen alle Zahlenwerte ab, die Lücke, der Knick und der harte Zielkonflikt '
  f'(Abschnitt 4). Deshalb steht π_B ⊗ π_E jetzt daneben {NP(3)}. F_k ist die mittlere Kullback-Leibler-Abweichung des Gesetzes von B_(t+k) bei gesetztem E_t von seinem Mittel '
  'über alle E_t, also genau „wie stark sich die Verteilung von B_(t+k) ändert, wenn man E_t ändert". (ii) Weil u volle Stützung hat, ist F_k = 0 '
  'genau dann, wenn das Gesetz von B_(t+k) für kein b von E_t abhängt; das ist das Kriterium von Klausel 1 am Horizont k. '
  '(iii) Die Einheit bit macht F_k mit I(B;E) und Z vergleichbar, und F_1 = Z_u. (iv) Unter u sind B_t und E_t unabhängig; die Korrelation, die π '
  'zwischen ihnen aufbaut, kann nicht als Wirkung erscheinen. Mit π als Gewichtung entsteht L_k, das Mehrschritt-Leck des Berichts; es steht in '
  'allen Tabellen daneben. Für die Abteile (Teil 5), wo es um exakte Null geht, kommt der schlimmste Fall hinzu: '
  'D_k = max über b und Paare e, e′ der Totalvariation zwischen den Gesetzen von B_(t+k); er braucht keine Gewichtung.')
w('')
w('**Selbstbild und Schranken.** B_t ist eine Funktion von X_t, und X_t → X_(t+k) → X_(t+k+1) ist eine Markov-Kette. Deshalb fällt I(B_t;X_(t+k)) '
  'mit k, bei jeder Startverteilung; unter π ist H(X_(t+k)) = H(π) fest, also ist σ_k bei k = 1 am größten. Außerdem gilt '
  'σ_k ≤ H(B)/H(π) und σ_1 ≤ I(X_t;X_(t+1))/H(π) = 1 − n·h(ε)/H(π), denn gegeben X_t hat X_(t+1) genau n·h(ε) bit Entropie.')
w('')
w(f'**Warum σ_k, und was daran gesetzt ist** {NP("9a")}. σ_k misst, welcher Anteil der Unbestimmtheit des künftigen Ganzen im heutigen Block steckt: ein '
  'Bild des Ganzen, in dem der Block vorkommt, als Vorhersage. Drei Wahlen stecken darin. Richtung: „S trägt ein Bild" kann ebenso Aufzeichnung heißen, '
  'I(B_(t+k);X_t), das frühere Ganze im heutigen Block; unter gleichverteiltem Eingriff zerfällt diese Größe genau in Selbst und das Weltbild F_k und '
  'schließt Klausel 4 an Klausel 1 an (Abschnitt 3.4). Referenz: σ ist eine Korrelation unter π; sein Weltanteil kann gemeinsame Herkunft sein, und Red '
  'zeigt nur die Ko-Information, keine Herkunft. Normierung: Durch H(X_(t+k)) ist σ vor allem ein Größenverhältnis; bei gleichverteiltem π ist '
  'σ₁ = m(1 − h(ε))/n genau, und σ_k ≤ H(B)/H(π) gilt immer. Die Aussagen zum Selbstbild gelten für diese Wahl.')
w('')

# ---------------------------------------------------------------- 2. Methode und Prüfung
w('## 2. Methode und Prüfung')
w('')
w('- **Stationäre Verteilung:** `markov.c`, unverändert aus dem Bericht übernommen (GTH-Verfahren auf der Kette des Bildes von F). Für n = 6 bis 11 '
  'neu gerechnet, für n = 12 die Dateien des Berichts gelesen; das Residuum ‖πP − π‖₁ rechnet `selfimage` bei jedem Lauf selbst nach.')
w('- **Profile:** `selfimage.c`. Rückwärts g_k(x, ·) = P(B_(t+k) = · | X_t = x) über g_k(x, ·) = (N g_(k−1))(F(x), ·), mit der Rauschmatrix N als '
  'Kronecker-Produkt, nie dicht. Vorwärts V_k(y, b) = P(B_t = b, X_(t+k) = y) über V_k = N·(V_(k−1) durch F geschoben). Beides für beide Gewichtungen '
  'π und u, k = 0 bis 24, m = 2, 3, 4. Ein Lauf für n = 12 und ein ε braucht etwa 0,2 s; alle 88 Klassen und sieben Ringgrößen etwa zwei Minuten.')
w('- **Abteile:** `abteil.c` (Teil 5).')
w('- **Auswertung:** `analysis.py` (Zusammenfassung, Pareto-Fronten), `figure.py` (Abbildung 1), dieser Bericht `make_report.py`.')
w(f'- **Nach der Prüfung** {NP("2, 3, 5")}: `apflow.c` mit `sweep_ap.py` (Gewichtung π_B ⊗ π_E, alle 88 Klassen, n = 6 bis 12), `knick_m.py` (e_u '
  'für Blöcke bis 14 Zellen über das Fenster aus m + 2 Zellen, an m = 2 bis 4 gegen die Ringrechnung geprüft) und `abteile_eps.py` (π bei ε = 10⁻⁴ und '
  '10⁻⁵ mit `markov.c`, Abteile für n = 10 und 12).')
w('')
w('**Tabelle 1.** Prüfungen. „Größte Abweichung" ist der Betrag in bit (bei σ und e dimensionslos); die Ausgabe hat zwölf gültige Stellen, '
  'daher Abweichungen um 10⁻¹¹.')
w('')
grp = CH.groupby('pruefung', sort=False).agg(groessen=('groesse', lambda s: ', '.join(dict.fromkeys(s))),
                                             anzahl=('anzahl', 'sum'), dev=('max_abweichung', 'max'),
                                             tol=('toleranz', 'max'), ok=('bestanden', 'all'), bem=('bemerkung', 'first'))
rows = []
for name, r in grp.iterrows():
    g = r.groessen if len(r.groessen) < 60 else 'alle 8 Größen'
    if name.startswith('π für n = 10'):
        name = name + f' (Wiederholung mit demselben `markov.c`, keine unabhängige Prüfung; unabhängig bestätigt im Prüfbericht, Befund 1) {NP(8)}'
    rows.append([name, g, r.anzahl, te(r.dev), te(r.tol), 'ja' if r.ok else 'nein'])
w(table(['Prüfung', 'Größen', 'Fälle', 'größte Abweichung', 'Toleranz', 'bestanden'], rows))
w('')
w('Quelle: `checks.csv`, erzeugt von `code/checks.py` (aus `profile/profile_n*.csv` von `code/sweep.py` und den Dateien des Berichts).')
w('')
w('Die Spaltennamen der Profile (`profile/profile_n*.csv`, Spalte `ref` = `pi` oder `u`): `Rec` = I(B_(t+k);X_t), `Self` = I(B_(t+k);B_t), '
  '`World` = I(B_(t+k);E_t|B_t) (unter u: F_k, unter π: L_k), `Pred` = I(B_t;X_(t+k)), `HX` = H(X_(t+k)), `PredSelf` = Selbst_k, '
  '`PredWorld` = Welt_k, `PredE` = I(B_t;E_(t+k)).')
w('')
w('Die geschlossenen Formeln: Bei Regel 204 ist I(B_(t+k);X_t) = I(B_t;X_(t+k)) = m·(1 − h(ε_k)) mit ε_k = (1 − (1 − 2ε)^k)/2, alles über B selbst, '
  'nichts über den Rest. Bei Regel 0 ist alles für k ≥ 1 null und H(π) = n·h(ε). Bei Regel 170 (Verschiebung, x′_i = x_(i+1)) liegen in B_(t+k) die '
  'Zellen k bis k + m − 1 von X_t; der Teil davon, der in B_t lag, gibt Selbst_k, der Rest Welt_k, je mal (1 − h(ε_k)), auch nach dem Umlauf um den Ring.')
w('')

# ---------------------------------------------------------------- 3. Teil 1 und 2: Tabelle aller Klassen
w('## 3. Teile 1 bis 3: alle 88 Klassen bei n = 12')
w('')
pi0 = [np.fromfile(os.path.join(os.path.dirname(os.path.dirname(OUT)), 'boundary_criterion', 'automata', 'pi_cache', f'pi_r{r}_n12_e0.01.bin'), dtype=np.float64)[0] for r in undef]
w(f'Tabelle 2 zeigt alle Größen für einen Block aus m = 4 Zellen auf dem Ring mit 12 Zellen bei ε = 0,01. Dieselben Größen für m = 2, 3, '
  f'n = 6 bis 12 und alle drei ε stehen in `zusammenfassung.csv`. e ist bei {len(undef)} Klassen nicht definiert ({", ".join(str(r) for r in undef)}): '
  f'π hat dort {de(min(pi0))} bis {de(max(pi0))} seiner Masse auf dem Nullzustand ((1 − ε)^12 = {de(0.99 ** 12)}), der Rest sind Rauschnachbarn, und der '
  f'Block hat nichts vorherzusagen.')
w('')
w(f'**Tabelle 2.** n = 12, m = 4, ε = 0,01. k_u, k_π: Horizont des Maximums. e_ap, W_ap: unter π_B ⊗ π_E {NP(2)}. Weltanteil = Welt₁/I(B_t;X_(t+1)), '
  'nur wo dieses Bild mindestens 0,01 bit hat.')
w('')
rows = []
for rule, r in n12.iterrows():
    share = r.Welt1 / r.Pred1 if r.Pred1 >= 0.01 else np.nan
    rows.append([rule, tf(r.e), tf(r.Z), tf(r.e_u), tf(r.Z_u), tf(r.C), tf(r.W_u), int(r.k_W_u) if r.W_u > 1e-9 else '–',
                 tf(r.W_pi), int(r.k_W_pi) if r.W_pi > 1e-9 else '–', tf(r.e_ap), tf(r.W_ap), tf(r.sig1), tf(share, 2), tf(r.Red1)])
w(table(['Klasse', 'e', 'Z', 'e_u', 'Z_u', 'I(B;E)', 'W_u', 'k_u', 'W_π', 'k_π', 'e_ap', 'W_ap', 'σ₁', 'Weltanteil', 'Red₁'], rows))
w('')
w('Quelle: `zusammenfassung.csv`, erzeugt von `code/analysis.py` (aus `profile/profile_n12.csv`, `code/sweep.py` mit `code/selfimage.c`).')
w('')

# ---------------------------------------------------------------- Teil 1
r76, r164 = q(76), q(164)
dying = sorted(set(undef) - {0})
eu_dying = n12.loc[dying].e_u
w('### 3.1 Eigenanteil und Zufluss')
w('')
w(f'- **Übereinstimmung mit dem Bericht.** e, I(B′;X) und Z für m = 2 bis 4 bei n = 10 und 12 sind dieselben Zahlen wie in Tabelle 4 des Berichts '
  f'(Tabelle 1 hier). Z = (1 − e)·I(B′;X) gilt identisch, größte Abweichung {sci(zid)}.')
w(f'- **Unter Eingriff ist der Zufluss lokal.** Unter u hängt die Randzelle B′_0 nur über x_(−1) vom Rest ab, und x_(−1) ist gleichverteilt. Hängt f '
  f'bei gegebenem (c, r) vom linken Argument ab, trägt B′_0 genau 1 − h(ε) bit über x_(−1), sonst nichts. Daraus Z_u = (λ_l + λ_r)(1 − h(ε)) für m ≥ 2, '
  f'unabhängig von n und m; geprüft an allen 5544 Fällen. Bei ε = 0,01 ist der kleinste Zufluss einer nicht abgeschotteten Klasse {de(zu_min)} bit.')
w(f'- **Schranke für e_u** {NP(2)}. Die Beiträge der beiden Ränder addieren sich, weil die Randzellen x_(−1) und x_m verschieden und unter u unabhängig '
  'sind (n ≥ m + 2). Ist λ_r = 0, hängt f nicht von r ab, und die Paare (c, r), in denen l umschaltet, kommen für r = 0 und r = 1 doppelt vor; also ist '
  'λ_l ∈ {0, ½, 1}, und ebenso umgekehrt. Sind beide positiv, ist jedes mindestens ¼. Für jede nicht abgeschottete Klasse gilt daher λ_l + λ_r ≥ ½ und '
  'Z_u ≥ (1 − h(ε))/2, und mit I_u(B′;X) ≤ m(1 − h(ε)) folgt e_u ≤ 1 − 1/(2m) (Prüfbericht, 3.2). Weil e_u nur vom Fenster aus m + 2 Zellen abhängt, '
  'hängt es nicht von n ab.')
w(f'- **e unter π und unter Eingriff.** Bei erstarrenden Regeln ist e viel größer als e_u: Regel 76 {de(r76.e)} gegen {de(r76.e_u)}, Regel 164 '
  f'{de(r164.e)} gegen {de(r164.e_u)}. π sitzt auf Zuständen, in denen die Nachbarn des Blocks keine Rolle spielen; unter Eingriff kommen alle Zustände vor. '
  f'Bei den sieben sterbenden Klassen ({", ".join(str(r) for r in dying)}) ist e undefiniert, e_u aber {de(eu_dying.min())} bis {de(eu_dying.max())}: '
  f'Aus einem beliebigen Start fließt Information, bevor alles erlischt. Außer 51 und 204 erreicht keine Klasse unter Eingriff mehr als e_u = {de(eu_max)}; '
  f'diesen Wert teilen die Regeln {" und ".join(str(r) for r in eu_max_rules)}.')
w('')

# ---------------------------------------------------------------- Teil 2
w('### 3.2 Weltbild unter π und unter Eingriff')
w('')
dyC = n12.loc[dying].C
w(f'**Unter π (Korrelation).** I(B;E) ist null bei {", ".join(str(r) for r in unif)} (F auf 12 Zellen bijektiv, π gleichverteilt) und bei Regel 0 '
  f'(Produktmaß), unter {de(max(dyC.max(), 0.001))} bit bei den sterbenden Klassen, und am größten bei den Regeln {C_max_rule} ({de(n12.C.max())} bit). '
  f'Die Regeln 23/77/178/232 haben {de(r232.C)} bit. Bei der Mehrheitsregel 232 liegt π überwiegend auf den beiden homogenen Zuständen und ihren '
  f'Rauschnachbarn, und der Block weiß, auf welcher Seite der Ring ist.')
w('')
w(f'**Unter Eingriff.** F_k (Tabelle 3) ist bei {", ".join(str(r) for r in W_zero)} für alle k null; das sind genau die Klassen, die nach dem Bericht '
  f'(Abschnitt 7) für jede Umgebung abgeschottet sind. Sonst gibt es drei Verläufe:')
w('')
r15_1 = q(15, eps=0.001)
r90 = q(90)
w(f'- **Sofort und abklingend:** chaotische und lineare Regeln (30, 90, 110) erreichen ihr Maximum nach 2 bis 6 Schritten '
  f'(Regel 90: {de(r90.W_u)} bit bei k = {int(r90.k_W_u)}), dann frisst das Rauschen es auf.')
w(f'- **Förderband:** Bei der Verschiebung (15/170) wächst F_k = k·(1 − h(ε_k)) bis k = m ({de(r15_1.W_u)} bit bei ε = 0,001). Die Regeln 3 und 35 '
  f'bekommen pro Schritt halb so viel Zufluss ({de(r35_1.Z_u)} gegen {de(r15_1.Z_u)} bit) und sammeln länger: Maximum {de(r35_1.W_u)} bit bei Regel 35 '
  f'(k = {int(r35_1.k_W_u)}) und {de(r3_1.W_u)} bit bei Regel 3 (k = {int(r3_1.k_W_u)}), jeweils ε = 0,001 und n = 12. Das Maximum liegt damit im '
  f'Bereich des Ringumlaufs (k ≥ n − m = 8). Über n = 8 bis 12 liegt das Weltbild von Regel 35 zwischen {de(w35a.loc[8:].W_u.min())} und '
  f'{de(w35a.loc[8:].W_u.max())} bit (ε = 0,001) bzw. {de(w35b.loc[8:].W_u.min())} und {de(w35b.loc[8:].W_u.max())} bit (ε = 0,01); der Prüfer fand mit '
  f'eigenem Code für n = 14, 16 und 18 die Werte 2,889, 2,867 und 2,844 bit (ε = 0,001) {NP(4)}.')
f164 = P12[(P12.rule == 164) & (P12.m == 4) & (P12.eps == 0.001) & (P12.ref == 'u')].set_index('k').World
f232 = P12[(P12.rule == 232) & (P12.m == 4) & (P12.eps == 0.001) & (P12.ref == 'u') & (P12.k >= 1)].World
w(f'- **Erstarrend:** Regel 164 hat ihr Maximum bei k = 2, danach fällt F_k langsam (ε = 0,001: von {de(f164.loc[2])} auf {de(f164.loc[24])} bit bei '
  f'k = 24). Bei der Mehrheitsregel 232 bleibt F_k bei ε = 0,001 über alle k zwischen {de(f232.min())} und {de(f232.max())} bit: Was der Eingriff an der '
  f'Phase festlegt, bleibt stehen.')
w('')
w(f'Das Beispiel 232 trennt die drei Begriffe (ε = 0,01): Unter π ist I(B;E) = {de(r232.C)} bit und e = {de(r232.e)}, der π-gewichtete Fluss aber nur '
  f'W_π = {de(r232.W_pi)} bit. Im stationären Betrieb ändert die Umgebung den Block kaum; die Korrelation ist die gemeinsame Phase. Aus beliebigen '
  f'Starts ändert sie ihn dagegen: W_u = {de(r232.W_u)} bit, schon bei k = {int(r232.k_W_u)}.')
w('')
w('**Tabelle 3.** Weltbild unter Eingriff F_k (bit), n = 12, m = 4.')
w('')
ks = [1, 2, 3, 4, 6, 8, 12, 16, 24]
sel = [204, 232, 164, 3, 35, 15, 30, 110, 90, 73]
rows = []
for eps in (0.001, 0.01):
    for rule in sel:
        d = P12[(P12.rule == rule) & (P12.m == 4) & (P12.eps == eps) & (P12.ref == 'u')].set_index('k').World
        rows.append([rule, f'{eps:g}', *[tf(d.loc[k]) for k in ks]])
w(table(['Klasse', 'ε', *[f'k={k}' for k in ks]], rows))
w('')
w('Quelle: `profile/profile_n12.csv` (Spalte `World`, `ref = u`), erzeugt von `code/sweep.py` mit `code/selfimage.c`.')
w('')
w('Bei der Verschiebung ist F_12 = 0: Nach einem Umlauf um den Ring mit 12 Zellen steht der alte Blockinhalt wieder im Block, und E_t ist bei '
  'gegebenem B_t ohne Bedeutung. Das ist ein Ringeffekt.')
w('')

# ---------------------------------------------------------------- Teil 3
w('### 3.3 Selbstbild')
w('')
ms = sorted(sigu_k.m.unique())
es = sorted(sigu_k.eps.unique())
w(f'**Das Maximum über k liegt immer bei k = 1.** Unter π ist das ein Satz (Abschnitt 1). In den Daten übertrifft kein σ_k den Wert σ₁ um mehr als '
  f'{sci(max(dpi_gap, 1e-16))}; das argmax weicht nur bei Regel 0 ab, wo σ überall null ist ({len(kpi_bad)} Fälle). Auch bei gleichverteiltem Start, '
  f'wo H(X_(t+k)) mit k sinkt, liegt das Maximum des Quotienten in {len(S) - len(sigu_k)} von {len(S)} Fällen bei k = 1; die {len(sigu_k)} Ausnahmen '
  f'(Regeln {", ".join(str(r) for r in sorted(sigu_k.rule.unique()))}, m = {", ".join(str(v) for v in ms)}, ε = {", ".join(de(v) for v in es)}) '
  f'gewinnen bis {de((sigu_k.sig_u_max - sigu_k.sig1_u).max())}. Die angeregte Maximierung über k liefert also σ₁; aussagekräftig sind das Profil über k '
  f'und die Aufteilung.')
w('')
w(f'**Wie groß.** Bei n = 12, m = 4, ε = 0,01 liegt σ₁ zwischen 0 (Regel 0) und {de(sig12.max())} (Regel {sig12.idxmax()}). Bei gleichverteiltem π '
  f'({", ".join(str(r) for r in unif)}) ist σ₁ = m·(1 − h(ε))/n = {de(sig_unif)}: Der Block hält 4 von 12 Zellen, verrauscht. Größer wird σ₁, wenn π '
  f'wenig Entropie hat und der Block viel davon kennt.')
w('')
w(f'**Über B selbst oder über den Rest.** Bei Blöcken aus 4 Zellen (n = 12, ε = 0,01) geht das Bild bei k = 1 überwiegend über B: Der Weltanteil '
  f'Welt₁/I(B_t;X_(t+1)) ist bei 51 und 204 null und höchstens {de(wshare.max(), 2)} (Regel {ws_rule}); über alle n und ε bleibt er für m = 4 unter der Hälfte (höchstens {de(SELB.loc[4].maxs, 3)}). Für kleinere Blöcke gilt das nicht (Tabelle 4a) '
  f'{NP(1)}: Bei m = 2 geht in {int(SELB.loc[2].ueber_halb)} von {int(SELB.loc[2].faelle)} Fällen mit Bild₁ ≥ 0,1 bit mehr als die Hälfte über den Rest '
  f'(in {int(SELB.loc[2].genau_halb)} weiteren, alle bei der Verschiebung, genau die Hälfte; der Prüfer zählt 397; der Unterschied liegt in diesen '
  f'Gleichständen, die je nach Rundung knapp über oder unter ½ fallen), '
  f'bei Regel 90 (n = 12, ε = 0,01) das ganze Bild ({de(r90m2.Pred1)} bit, davon {de(abs(r90m2.Self1))} bit über B selbst). Mit wachsendem k wandert das Bild bei Förderbändern ganz in den Rest: bei 15/170 ab k = m, '
  f'mit Welt_k = {de(q(170).Welt_max)} bit bei k = {int(q(170).k_Welt_max)}. Bei den Zwei-Phasen-Regeln weiß der Block über sich und den Rest dasselbe: '
  f'Red₁ = {de(r232.Red1)} bit bei Regel 232, zwei Drittel des Bildes ({de(r232.Red1 / r232.Pred1 * 100, 0)} % von {de(r232.Pred1)} bit) {NP(8)}. Das '
  f'gemeinsame Bit ist die Phase. Deutlich negativ (unter −0,001 bit) ist Red₁ bei {len(red_clear)} Klassen ({", ".join(str(r) for r in red_clear.index)}; '
  f'am stärksten Regel {red_clear.index[0]} mit {de(red_clear.Red1.iloc[0])} bit), {len(red_weak)} weitere liegen nur knapp unter null {NP(8)}. Dort weiß '
  f'der Block etwas über das Paar aus eigener und fremder Zukunft, das in keinem Teil allein steckt.')
w('')
w(f'**Tabelle 4a.** Weltanteil des Selbstbilds bei k = 1 nach Blockgröße, über alle n = 6 bis 12 und alle ε, Fälle mit Bild₁ ≥ 0,1 bit {NP(1)}.')
w('')
w(table(['m', 'Fälle', 'Weltanteil > 0.5', 'genau 0.5', 'Median', 'Höchstwert', 'bei'], [
    [mm, int(r.faelle), int(r.ueber_halb), int(r.genau_halb), tf(r['median'], 2), tf(r['maxs'], 3), f'Regel {int(r.max_rule)}, n = {int(r.max_n)}, ε = {r.max_eps:g}']
    for mm, r in SELB.iterrows()]))
w('')
w('Quelle: `zusammenfassung.csv` (Spalten `Welt1`, `Pred1`), erzeugt von `code/analysis.py`.')
w('')
w('**Tabelle 4.** Selbstbild unter π, n = 12, m = 4, ε = 0,01. Bild₁ = I(B_t;X_(t+1)); Schranke = 1 − n·h(ε)/H(π); E₁ = I(B_t;E_(t+1)).')
w('')
sel = [204, 170, 90, 30, 110, 14, 232, 19, 73, 108, 4, 35, 3]
rows = []
for rule in sel:
    r = q(rule)
    rows.append([rule, tf(r.H_pi), tf(r.Pred1), tf(r.sig1), tf(r.sig_schranke), tf(r.H_B / r.H_pi), tf(r.Self1), tf(r.Welt1), tf(r.E1), tf(r.Red1),
                 tf(r.Welt_max), int(r.k_Welt_max) if r.Welt_max > 1e-9 else '–'])
w(table(['Klasse', 'H(π)', 'Bild₁', 'σ₁', 'Schranke', 'H(B)/H(π)', 'Selbst₁', 'Welt₁', 'E₁', 'Red₁', 'max Welt_k', 'k'], rows))
w('')
w('Quelle: `zusammenfassung.csv`, erzeugt von `code/analysis.py`.')
w('')
s1, s2, s3 = sig_eps[0.1], sig_eps[0.01], sig_eps[0.001]
mono = bool((np.diff(s1.values) <= 1e-12).all() and (np.diff(s2.values) <= 1e-12).all())
fall = 'und es fällt mit jedem Schritt in n' if mono else 'und es fällt im Ganzen mit n (nicht in jedem Schritt)'
w(f'**Verlustfrei wird das Bild nur, wenn das Ganze fast leer ist.** Tabelle 5 zeigt das größte σ₁ je Ringgröße und ε. Bei ε = 0,1 liegt es zwischen '
  f'{de(s1.min())} und {de(s1.max())}, bei ε = 0,01 zwischen {de(s2.min())} und {de(s2.max())}, {fall}. Bei ε = 0,001 erreicht es auf kleinen '
  f'Ringen {de(s3.max())}, und zwar dort, wo π auf wenigen Makrozuständen sitzt (lineare Regeln mit großem Kern, Zwei-Phasen-Regeln). Die Schranke '
  f'1 − n·h(ε)/H(π) wird dann fast erreicht. Ein Teil hält ein fast verlustfreies Bild nur von einem Ganzen, das kaum mehr Entropie hat, als der Teil '
  f'fassen kann; mit wachsendem n fällt σ₁ auch dort (Regel 232 bei ε = 0,001: von {de(S[(S.rule == 232) & (S.m == 4) & (S.eps == 0.001) & (S.n == 6)].sig1.iloc[0])} '
  f'bei n = 6 auf {de(S[(S.rule == 232) & (S.m == 4) & (S.eps == 0.001) & (S.n == 12)].sig1.iloc[0])} bei n = 12). Das folgt schon aus der Schranke '
  f'σ_k ≤ H(B)/H(π) und ist kein eigener Befund {NP("9a")}.')
w('')
w('**Tabelle 5.** Größtes σ₁ über alle 88 Klassen (m = 4) und die Klasse, die es erreicht; dazu σ₁ der Zwei-Phasen-Regel 232.')
w('')
rows = []
for eps in (0.001, 0.01, 0.1):
    for n in range(6, 13):
        d = S[(S.n == n) & (S.m == 4) & (S.eps == eps)]
        t = d.loc[d.sig1.idxmax()]
        rules = '/'.join(str(v) for v in sorted(d[d.sig1 >= t.sig1 - 1e-9].rule))
        r = d[d.rule == 232].iloc[0]
        rows.append([f'{eps:g}', n, tf(t.sig1), rules, tf(t.H_pi), tf(t.sig_schranke), tf(r.sig1), tf(r.H_pi)])
w(table(['ε', 'n', 'max σ₁', 'Klasse', 'H(π)', 'Schranke', 'σ₁ (232)', 'H(π) (232)'], rows))
w('')
w('Quelle: `zusammenfassung.csv`, erzeugt von `code/analysis.py`.')
w('')

# ---------------------------------------------------------------- 3.4 Aufzeichnung (nach Pruefung, 9a)
pu = P12[P12.ref == 'u']
cnt = {}
for mm in (2, 4):
    d = pu[(pu.m == mm) & (pu.k == 1) & (pu.Rec >= 0.1)]
    cnt[mm] = (len(d), int((d.World / d.Rec > 0.5).sum()))
w('### 3.4 Aufzeichnung unter Eingriff ' + NP('9a'))
w('')
w(f'Die Aufzeichnungs-Variante fragt, wie viel vom heutigen Ganzen X_t, in dem B_t vorkommt, in der Zukunft des Blocks steht. Unter gleichverteiltem '
  f'Eingriff zerfällt sie genau in Eigenbezug und Weltbild: I_u(B_(t+k);X_t) = I_u(B_(t+k);B_t) + F_k. Ein Selbstbild in diesem Sinn ist also Eigenbezug '
  f'(Klausel 2) plus Weltbild unter Eingriff (Klausel 1). Bei n = 12 und k = 1 geht dabei in {cnt[4][1]} von {cnt[4][0]} Fällen (m = 4) und {cnt[2][1]} von '
  f'{cnt[2][0]} Fällen (m = 2) mit mindestens 0,1 bit mehr als die Hälfte über den Rest. Unter Eingriff ist das Bild kleiner Blöcke also oft vor allem '
  f'Weltbild, das großer vor allem Selbst; bei 204 ist es ganz Selbst, bei der Verschiebung ab k = m ganz Welt.')
w('')
w('**Tabelle 4b.** Aufzeichnung unter gleichverteiltem Eingriff, n = 12, ε = 0,01: I_u(B_(t+1);X_t) = Selbst + F_1, Weltanteil = F_1 durch das Bild, '
  'dazu das Maximum des Bildes über k = 1 bis 24.')
w('')
rows = []
for mm in (4, 2):
    for rule in (204, 170, 90, 30, 110, 232, 164, 35, 73):
        d = pu[(pu.rule == rule) & (pu.m == mm) & (pu.eps == 0.01)].set_index('k')
        r1 = d.loc[1]
        km = int(d.loc[1:].Rec.idxmax())
        rows.append([rule, mm, tf(r1.Rec), tf(r1.Self), tf(r1.World), tf(r1.World / r1.Rec, 2) if r1.Rec >= 0.01 else '–', tf(d.loc[km].Rec), km])
w(table(['Klasse', 'm', 'Bild I_u(B_(t+1);X_t)', 'Selbst', 'F_1', 'Weltanteil', 'max Bild', 'k'], rows))
w('')
w('Quelle: `profile/profile_n12.csv` (Spalten `Rec`, `Self`, `World`, `ref = u`), erzeugt von `code/sweep.py` mit `code/selfimage.c`.')
w('')

# ---------------------------------------------------------------- 4. Zielkonflikt
w('## 4. Teil 4: Zielkonflikt zwischen Eigenanteil und Weltbild')
w('')
w('Eine Klasse liegt auf der Pareto-Front, wenn keine andere zugleich mindestens so viel Eigenanteil und mindestens so viel Weltbild hat und in '
  'einem davon mehr. Gleiche Werte sind zusammengefasst (z. B. 23/77/178/232). Fünf Paarungen:')
w('')
w(f'- **stationär** (vor der Prüfung „beobachtet") {NP("9b")}: (e, I(B;E)), beides unter π;')
w('- **Eingriff:** (e_u, W_u), beides unter gleichverteiltem Eingriff;')
w(f'- **Eingriff (π_B ⊗ π_E):** (e_ap, W_ap), beides unter der Gewichtung nach Ay und Polani {NP(2)};')
w('- **Eingriff mit π-Gewichten:** (e, W_π);')
w('- **gemischt:** (e, W_u), der Eigenanteil der Notiz gegen das Weltbild unter gleichverteiltem Eingriff.')
w('')
w('![Weltbild gegen Eigenanteil](pareto_fronten.png)')
w('')
w('Abbildung 1. Weltbild gegen Eigenanteil für einen Block aus m = 4 Zellen bei ε = 0,01. Graue Punkte: Klassen auf dem Ring mit 12 Zellen '
  f'(a: {int(PF[(PF.variante == "stationaer") & (PF.n == 12) & (PF.m == 4) & (PF.eps == 0.01)].n_punkte.iloc[0])} Klassen mit definiertem e; '
  f'b: {int(PF[(PF.variante == "Eingriff") & (PF.n == 12) & (PF.m == 4) & (PF.eps == 0.01)].n_punkte.iloc[0])} Klassen). Linien: Pareto-Front '
  'für n = 12 (durchgezogen, Punkte) und n = 8 (gestrichelt). (a) Korrelation unter π gegen den Eigenanteil unter π. (b) Weltbild unter '
  'gleichverteiltem Eingriff (Maximum von F_k über k = 1 bis 24) gegen den Eigenanteil unter demselben Eingriff; gepunktet die Front unter π_B ⊗ π_E '
  f'(n = 12), die keine Lücke hat {NP(2)}. Erzeugt von `code/figure.py` aus `zusammenfassung.csv` und `pareto_punkte.csv`.')
w('')
w('**Tabelle 6.** Form der Fronten bei n = 12. „bestes Weltbild ab e" = größtes Weltbild unter allen Klassen mit Eigenanteil ≥ der Schwelle '
  '(bei e = 1 sind das 51/204 mit 0). Fläche = Fläche unter der Front im Bereich e ∈ [0, 1], geteilt durch m. Unter gleichverteiltem Eingriff ist das '
  f'größte e mit Weltbild > 0,01 bit der Knick der Front. Die Zeilen „Eingriff (π_B ⊗ π_E)" sind nach der Prüfung hinzugekommen {NP(2)}.')
w('')
rows = []
names = {'stationaer': 'stationär', 'Eingriff': 'Eingriff', 'Ay_Polani': 'Eingriff (π_B ⊗ π_E)', 'Eingriff_pi': 'Eingriff (π)', 'gemischt': 'gemischt'}
for var in ('stationaer', 'Eingriff', 'Ay_Polani', 'Eingriff_pi', 'gemischt'):
    for m in (2, 3, 4):
        for eps in (0.001, 0.01, 0.1):
            r = PF[(PF.variante == var) & (PF.n == 12) & (PF.m == m) & (PF.eps == eps)].iloc[0]
            def best(thr):
                y = r[f'y_ab_{thr}']
                rr = r[f'regel_ab_{thr}']
                return f'{tf(y)} ({rr})' if np.isfinite(y) else '–'
            rows.append([names[var], m, f'{eps:g}', int(r.n_front), tf(r.HV_norm), best(0.95), best(0.9), best(0.75), tf(r['x_max_y>0.01'])])
w(table(['Paarung', 'm', 'ε', 'Frontpunkte', 'Fläche', 'bestes Weltbild ab e = 0.95', 'ab 0.9', 'ab 0.75', 'größtes e mit Weltbild > 0.01'], rows))
w('')
w('Quelle: `pareto_form.csv`, erzeugt von `code/analysis.py`.')
w('')
w('**Tabelle 7.** Die Fronten selbst, n = 12, m = 4: Klasse (Eigenanteil; Weltbild), nach Eigenanteil absteigend.')
w('')
rows = []
for var in ('stationaer', 'Eingriff', 'Ay_Polani', 'Eingriff_pi'):
    for eps in (0.001, 0.01, 0.1):
        r = PF[(PF.variante == var) & (PF.n == 12) & (PF.m == 4) & (PF.eps == eps)].iloc[0]
        rows.append([names[var], f'{eps:g}', r.front.replace(';', '; ')])
w(table(['Paarung', 'ε', 'Front'], rows))
w('')
w('Quelle: `pareto_form.csv` (Spalte `front`; die einzelnen Punkte in `pareto_punkte.csv`), erzeugt von `code/analysis.py`.')
w('')
fi12 = PF[(PF.variante == 'Eingriff') & (PF.n == 12)].set_index(['m', 'eps'])
kn = fi12['x_max_y>0.01']
r58 = q(58, eps=0.001)
r11 = q(11, eps=0.001)
w('**Gibt es Regeln, die bei hohem Eigenanteil viel Welt abbilden?** Es kommt darauf an, was „Welt abbilden" heißt.')
w('')
w(f'- **Als Korrelation: ja.** Bei e ≥ 0,95 haben die Zwei-Phasen-Regeln I(B;E) ≈ 1 bit ({de(fob12.loc[0.01]["y_ab_0.95"])} bit bei ε = 0,01), bei ε = 0,001 '
  f'kommt die Front bis e = {de(q(150, eps=0.001).e)} mit {de(q(150, eps=0.001).C)} bit (105/150). Die Front unter π ist oben fast flach: Hoher Eigenanteil '
  f'und viel Korrelation schließen sich nicht aus. Bei 23/77/178/232 stützt der π-gewichtete Fluss die Deutung „gemeinsame Phase, kein Empfang" '
  f'(W_π = {de(r232.W_pi)} gegen I(B;E) = {de(r232.C)} bit). Bei 105/150 ist sie nur eine Deutung: W_π = {de(r150a.W_pi)} gegen {de(r150a.C)} bit '
  f'(ε = 0,001) und {de(r150b.W_pi)} gegen {de(r150b.C)} bit (ε = 0,01). Eine gleichzeitige Korrelation ist nie selbst Empfang, kann aber aus Empfang '
  f'entstanden sein; zerlegt ist das hier nicht {NP(6)}.')
knr = {m: '/'.join(str(r) for r in sorted(S[(S.n == 12) & (S.m == m) & (S.eps == 0.01) & ~S.rule.isin([51, 204]) &
                                            (S.e_u >= kn.loc[(m, 0.01)] - 1e-9)].rule)) for m in (2, 3, 4)}
kn4 = [kn.loc[(4, e)] for e in (0.001, 0.01, 0.1)]
w(f'- **Unter gleichverteiltem Eingriff, mit dem Eigenanteil unter derselben Gewichtung: nein, für kleine Blöcke** {NP(2)}. Oberhalb des Knicks liegen '
  f'nur 51 und 204, ohne Weltbild. Der Knick liegt bei e_u = {de(kn.loc[(2, 0.01)])}, {de(kn.loc[(3, 0.01)])} und {de(kn.loc[(4, 0.01)])} für m = 2, 3, 4 '
  f'(Regeln {knr[2]}; auf der Front steht 35, weil sie mehr Weltbild hat) und hängt kaum von ε ab ({de(min(kn4))} bis {de(max(kn4))} bei m = 4). Die '
  f'Lücke ist eine Folge von e_u ≤ 1 − 1/(2m) (Abschnitt 3.1) und schrumpft mit m (Tabelle 6a): Sie ist eine Eigenschaft kleiner Blöcke. Am Knick ist das '
  f'Weltbild schon groß: {de(r35_1.W_u)} bit bei ε = 0,001 für m = 4 und n = 12, gesammelt über {int(r35_1.k_W_u)} Schritte {NP(4)}. Die Front ist eine '
  f'Treppe: ein einzelner Punkt bei e = 1, eine Lücke, ein steiler Anstieg am Knick. Bei ε = 0,001 und 0,01 folgt ein flacher Anstieg nahe m·(1 − h(ε_m)) '
  f'von der Verschiebung (e = (m − 1)/m) bis zu den XOR-Regeln (e = (m − 2)/m); bei ε = 0,01 und m = 4 steigt er von {de(q(170).W_u)} auf {de(q(90).W_u)} bit '
  f'{NP(8)}. Bei ε = 0,1 steigt die Front bis zu den XOR-Regeln deutlich weiter an (Tabelle 7).')
w(f'- **Unter Eingriff mit der Gewichtung π_B ⊗ π_E: keine Lücke, aber ein steiler Abfall** {NP(2)}. Bei n = 12, m = 4 und ε = 0,01 liegen oberhalb '
  f'von 0,865 {len(apa[0.01])} Klassen; {len(apw[0.01])} davon haben {de(apw[0.01].W_ap.min())} bis {de(apw[0.01].W_ap.max())} bit Weltbild (größtes e mit '
  f'Weltbild über 0,01 bit: {de(fap.loc[0.01]["x_max_y>0.01"])}), die übrigen {len(apa[0.01]) - len(apw[0.01])} unter 0,01 bit. Bei ε = 0,001 sind es '
  f'{len(apa[0.001])} Klassen, {len(apw[0.001])} davon mit bis {de(apw[0.001].W_ap.max())} bit. Ab e = 0,9 bleibt das Weltbild bei höchstens '
  f'{de(fap.loc[0.01]["y_ab_0.9"])} bit (ε = 0,01); darunter springt die Front wie unter Gleichverteilung auf 1,5 bis 3,3 bit, getragen von den '
  f'Förderbändern 35 und 3, dann 34, 162, 15/170 und 90 (Tabelle 7). Regel 164 liegt hier bei e = {de(q(164).e_ap)} und W = {de(q(164).W_ap)} bit.')
w(f'- **Unter Eingriff mit π-Gewichten: kaum.** Ab e = 0,95 höchstens {de(fpi12.loc[0.001]["y_ab_0.95"])} bit (Regel {fpi12.loc[0.001]["regel_ab_0.95"]}, '
  f'ε = 0,001), ab e = 0,9 höchstens {de(fpi12.loc[0.001]["y_ab_0.9"])} bit (Regel {fpi12.loc[0.001]["regel_ab_0.9"]}). Darunter springt die Front bei '
  f'e = {de(q(35, eps=0.001).e)} auf {de(q(35, eps=0.001).W_pi)} bit (Regel 35) und bei e = {de(q(3, eps=0.001).e)} auf {de(q(3, eps=0.001).W_pi)} bit '
  f'(Regel 3). Die Treppe hat hier mehr Stufen; den steilen Anstieg tragen dieselben Förderband-Regeln.')
w(f'- **Gemischt** (Eigenanteil der Notiz gegen Weltbild unter gleichverteiltem Eingriff): Hier gibt es hohen Eigenanteil mit viel Welt {NP(2)}. Regel '
  f'164 hat e = {de(r164.e)} und W_u = {de(r164.W_u)} bit, die Regeln 43/142 bei ε = 0,001 e = {de(q(43, eps=0.001).e)} und {de(q(43, eps=0.001).W_u)} bit. '
  f'Im stationären Betrieb sind sie fast taub, aus beliebigen Starts nicht. Der Eigenanteil unter π misst den erreichten Zustand, nicht das, was die '
  f'Dynamik kann.')
w('')
w(f'**Tabelle 6a.** Knick der Front unter gleichverteiltem Eingriff (größtes e_u außer 51/204) für Blöcke aus m Zellen, über das Fenster aus m + 2 Zellen '
  f'gerechnet, und die Schranke 1 − 1/(2m) {NP(2)}.')
w('')
ms_k = [2, 3, 4, 5, 6, 8, 10, 12, 14]
w(table(['', *[f'm={mm}' for mm in ms_k]], [
    [f'Knick, ε = {e:g}', *[tf(KM.loc[(mm, e)].knick) for mm in ms_k]] for e in (0.001, 0.01, 0.1)] + [
    ['Regeln', *[KM.loc[(mm, 0.01)].regeln for mm in ms_k]],
    ['Schranke 1 − 1/(2m)', *[tf(1 - 1 / (2 * mm)) for mm in ms_k]]]))
w('')
w('Quelle: `knick_m_front.csv` (alle Klassen: `knick_m.csv`), erzeugt von `code/knick_m.py`; für m = 2 bis 4 stimmt es mit der Ringrechnung überein '
  '(größte Abweichung 5·10⁻¹²).')
w('')
w(f'Mit größerem Block rückt der Knick gegen 1, und die Lücke wird schmal: Sie ist rund 0,55/m breit {NP(2)}. Hoher Eigenanteil mit viel Welt ist unter '
  f'gleichverteiltem Eingriff also eine Frage der Blockgröße und des Horizonts: e ist ein Oberflächen-Volumen-Verhältnis (wie im Bericht), und ein '
  f'Förderband sammelt über viele Schritte, was pro Schritt wenig ist. Das Weltbild am Knick ist nur für m ≤ 4 gerechnet; ob es für große m bei festem ε '
  f'trägt, wo das Rauschen auf dem längeren Weg mehr zerstört, ist offen.')
w('')
w('**Hängt die Front an der Ringgröße?** Tabelle 8.')
w('')
w('**Tabelle 8.** Fläche unter der Front (geteilt durch m) für n = 6 bis 12, m = 4.')
w('')
rows = []
for var in ('stationaer', 'Eingriff', 'Ay_Polani', 'Eingriff_pi', 'gemischt'):
    for eps in (0.001, 0.01, 0.1):
        d = PF[(PF.variante == var) & (PF.m == 4) & (PF.eps == eps)].set_index('n').HV_norm
        rows.append([names[var], f'{eps:g}', *[tf(d.loc[n]) for n in range(6, 13)]])
w(table(['Paarung', 'ε', *[f'n={n}' for n in range(6, 13)]], rows))
w('')
w('Quelle: `pareto_form.csv`, erzeugt von `code/analysis.py`.')
w('')
r150n = S[(S.rule == 150) & (S.m == 4) & (S.eps == 0.01)].set_index('n').C
kn_n = PF[(PF.variante == 'Eingriff')].groupby(['m', 'eps'])['x_max_y>0.01'].agg(lambda s: s.max() - s.min()).max()
hv4 = PF[(PF.variante == 'Eingriff') & (PF.m == 4) & (PF.eps == 0.01)].set_index('n').HV_norm
w(f'- **Unter Eingriff kaum, sobald der Ring mindestens 2m Zellen hat.** Ab n = 2m ändert sich die Fläche über alle m und ε um höchstens {de(spr_int)}; '
  f'für m = 4 und ε = 0,01 liegt sie bei n = 8 bis 12 zwischen {de(hv4.loc[8:].min())} und {de(hv4.loc[8:].max())}, bei n = 6 und 7 darunter '
  f'({de(hv4.loc[6])}, {de(hv4.loc[7])}): Kleinere Ringe sind zu kurz, um den Block mit Welt zu füllen. Der Knick hängt gar nicht an n (Spannweite über n '
  f'{sci(max(kn_n, 1e-16))}), denn e_u ist eine Eigenschaft der lokalen Regel. Unter gleichverteiltem Eingriff ist der Zielkonflikt lokal. Unter '
  f'π_B ⊗ π_E schwankt die Fläche ab n = 2m um höchstens {de(spr_ap)} {NP(2)}. Der Prüfer fand die Fläche der gleichverteilten Front auch bei n = 14 und '
  f'16 stabil (0,810 und 0,809 bei ε = 0,001), mit einer anderen Zusammensetzung: Bei n = 14 fällt Regel 3 heraus.')
w(f'- **Unter π stark und unregelmäßig.** Ab n = 2m schwankt die Fläche um bis {de(spr_obs)}; bei m = 4, ε = 0,01 und n ≥ 8 zwischen '
  f'{de(hv_obs.loc[8:].min())} und {de(hv_obs.loc[8:].max())} {NP(8)}, ohne Trend. Den Ausschlag gibt die Arithmetik von n. Regel 150 hat I(B;E) = 0 bei n = '
  f'{", ".join(str(n) for n in sorted(r150n.index) if abs(r150n.loc[n]) < 1e-9)} (dort ist F bijektiv, π gleichverteilt; das ist der Fall, wenn 3 kein Teiler '
  f'von n ist) und {de(r150n.loc[6])} bit (n = 6), {de(r150n.loc[9])} bit (n = 9), {de(r150n.loc[12])} bit (n = 12). Die stationäre Front misst auf '
  f'diesen Ringen vor allem globale Zwangsbedingungen.')
w('')

# ---------------------------------------------------------------- 5. Abteile
w('## 5. Teil 5: Abteile tragen unter Eingriff kein Bild der Umgebung')
w('')
w(f'Ohne Rauschen ist das Bild der Umgebung exakt null. Eine stationäre Verteilung gibt es aber nur mit Rauschen, und dann ist auch das Bild positiv. '
  f'Die Aussage „korreliert, aber kein Bild" ist deshalb als Grenzfall ε → 0 gemeint und gilt mit Ausnahmen {NP(5)}.')
w('')
w('**Aufbau.** Block B = Zellen 0 bis m − 1. Die linke Wandspalte ist Zelle n − 1, die rechte Zelle m; beide werden durch bewiesene Wandwörter '
  'aus dem Bericht gesichert (`prove_m6_T8_reps.csv`): links das kürzeste Wort, dessen Wandspalte sein letztes Zeichen ist, rechts das kürzeste, '
  'dessen Wandspalte sein erstes ist. Bei Regel 33 gibt es solche Wörter bis Länge 6 nicht; dort reicht „000" (Wandspalte Mitte) eine Zelle in den '
  'Block hinein. A ist die Menge der Zustände, die beide Wörter tragen; in A ist B ein Abteil. O ist der Rest außerhalb von B und den Wörtern.')
w('')
w(f'- **Ohne Rauschen (Eingriff, schlimmster Fall).** Für jeden Zustand in A wurde die Bahn 2^n Schritte verfolgt. Bei gleichem Inhalt von B war die Bahn '
  f'von B in allen {n_conf} Konfigurationen und {ig(n_states)} Startzuständen gleich, und die beiden Wandspalten trugen in A stets dieselbe Folge: {viol} '
  f'Abweichungen. Also D_k = F_k = 0 für alle k ≤ 2^n: Kein Unterschied in O ändert die Zukunft des Abteils. Das folgt aus der Definition der Wand; '
  f'die Rechnung prüft Wandtabellen und Code. {len(skipped)} Konfigurationen entfallen, weil auf dem Ring kein Platz für O bleibt oder sich die Wörter widersprechen '
  f'(Regel 73 bei kleinem n, Regel 94 bei n = 10, m = 4).')
w(f'- **Unter π sind die Abteile korreliert.** Ohne Bedingung bis I(B;E) = {de(noisy.I_BE.max())} bit; das schließt die Wände selbst ein. Bedingt auf '
  f'die Wände, also auf A, bis I(B;O|A) = {de(ibo_top.I_BO_A)} bit (Regel {int(ibo_top.rule)}, n = {int(ibo_top.n)}, m = {int(ibo_top.m)}, '
  f'ε = {deps(ibo_top.eps)}). Als Deutung: Abteil und Rest tragen Spuren aus der Zeit, bevor die Wände (wieder) standen; taub heißt nicht unkorreliert '
  f'(Satz 8 der Notiz).')
dmax = {e: float(noisy[noisy.eps == e].maxD.max()) for e in (0.001, 0.01, 0.1)}
fmax = {e: float(noisy[noisy.eps == e].maxF.max()) for e in (0.001, 0.01, 0.1)}
w(f'- **Mit Rauschen.** Rauschen kann Wandzellen kippen, und dann kommt Welt herein: F_k und D_k sind für ε > 0 positiv. Bis k = 24 ist das größte F_k '
  f'{sci(fmax[0.001])}, {sci(fmax[0.01])} und {sci(fmax[0.1])} bit bei ε = 0,001, 0,01 und 0,1, der schlimmste Fall D_k bis {de(dmax[0.001])}, '
  f'{de(dmax[0.01])} und {de(dmax[0.1])}. Bei ε = 0,001 haben {n_corr} Konfigurationen eine Korrelation I(B;O|A) über 0,001 bit; in '
  f'{de(frac_corr * 100, 0)} % davon ist sie größer als das größte F_k, im Median {de(med_ratio, 0)}-mal so groß. Ein Verhältnis unter 3 haben nur die '
  f'Regeln {" und ".join(str(r) for r in low_ratio_rules)} (Tabelle 9). Bei kleinerer Korrelation kann das Rauschbild überwiegen: Über alle '
  f'{n_all1} Konfigurationen bei ε = 0,001 ist das größte F_k in {n_f_gt} Fällen größer als I(B;O|A) (gezählt mit einer Schwelle von 10⁻¹²; ohne sie '
  f'kämen Fälle hinzu, in denen beide Werte Rundungsrauschen sind), etwa bei Regel 13 (Tabelle 9).')
w(f'- **Grenzfall ε → 0** {NP(5)}. Gerechnet für n = 10 und 12, alle m, mit π bei ε = 10⁻⁴ und 10⁻⁵ (`abteile_grenzfall.csv`). Ausgangspunkt sind die '
  f'{len(gk)} Konfigurationen mit I(B;O|A) > 0,001 bit bei ε = 0,001.')
w(f'  - Die Aussage hält in {len(gk_keep)} davon: Sie haben bei ε = 10⁻⁵ noch mehr als 0,001 bit Korrelation; das größte F_k ist dort höchstens '
  f'{de(gk_keep["F_durch_I_1e-5"].max() * 100, 1)} % davon und fällt in allen {int(gk_keep.F_faellt.sum())} mit ε. Beispiel Regel 94 (n = 10, m = 2): '
  f'{de(g94["I_BO_A_1e-05"])} bit Korrelation bei F = {sci(g94["maxF_1e-05"])} bit.')
w(f'  - In {len(gk_gone)} Konfigurationen ist die Korrelation selbst ein Rauscheffekt und verschwindet mit ε: '
  f'{"; ".join(f"Regel {int(r.rule)} (n = {int(r.n)}, m = {int(r.m)})" for _, r in gk_gone.iterrows())}.')
w(f'  - In {len(gk_pa)} Konfigurationen (Regeln {", ".join(str(r) for r in sorted(gk_pa.rule.unique()))}) wird die Bedingung selbst selten: P(A) fällt mit ε.')
w(f'  - Regel 13 (m = 3) widerspricht der Aussage bei jedem ε: Korrelation und Bild fallen beide wie ε, und das Bild ist {de(r13min, 0)}- bis '
  f'{de(r13max, 0)}-mal größer.')
w('')
w('**Tabelle 9.** Abteile aus m = 3 Zellen auf dem Ring mit 12 Zellen, je Wandklasse. |O| = Zellen außerhalb von Abteil und Wörtern; '
  'Starts = Zustände in A; Abw. = Abweichungen ohne Rauschen (Bahn und Wandspalten, k ≤ 4096); P(A), I(B;E), I(B;O|A) unter π; '
  'max F, max D = größtes F_k bzw. D_k bis k = 24.')
w('')
rows = []
z = ok[(ok.n == 12) & (ok.m == 3)]
for rule in sorted(z.rule.unique()):
    d0 = z[(z.rule == rule) & (z.eps == 0)].iloc[0]
    a = z[(z.rule == rule) & (z.eps == 0.001)].iloc[0]
    b = z[(z.rule == rule) & (z.eps == 0.01)].iloc[0]
    words = f'{d0.Lword}/{d0.Lcol} · {d0.Rword}/{d0.Rcol}'
    t0 = lambda v: '0' if abs(v) < 1e-12 else te(v)
    rows.append([rule, words, int(d0.nO), int(d0.nA), int(d0.viol_det + d0.viol_wall), tf(a.P_A), tf(a.I_BE), t0(a.I_BO_A),
                 t0(a.maxF), tf(a.maxD), t0(b.I_BO_A), t0(b.maxF), tf(b.maxD)])
w(table(['Klasse', 'Wörter (Wort/Wandspalte)', '|O|', 'Starts', 'Abw.', 'P(A) ε=.001', 'I(B;E) ε=.001', 'I(B;O|A) ε=.001', 'max F ε=.001',
         'max D ε=.001', 'I(B;O|A) ε=.01', 'max F ε=.01', 'max D ε=.01'], rows))
w('')
w('Quelle: `abteile_k4.csv` (je Horizont: `profile/abteile_k4_k.csv`), erzeugt von `code/abteile_k4.py` mit `code/abteil.c`. '
  'Werte unter 10⁻¹² stehen als 0; sie sind Rundungsrauschen um null.')
w('')
r73 = ok[(ok.rule == 73) & (ok.n == 12) & (ok.m == 3)].set_index('eps')
w(f'**Regel 73.** Auf dem Ring mit 12 Zellen passen zwei Wände „0110" und ein Abteil aus höchstens drei Zellen mit einer freien Zelle O. Ohne Rauschen '
  f'ist das Abteil taub (0 Abweichungen). Unter π ist es mit dem Rest stark korreliert, I(B;E) = {de(r73.loc[0.001].I_BE)} bit bei ε = 0,001, aber kaum mit O, '
  f'wenn man die Wände festhält: I(B;O|A) = {sci(r73.loc[0.001].I_BO_A)} bit. Die beiden Zahlen messen Verschiedenes: O ist eine Zelle, E sind neun, und A '
  f'hat unter π die Wahrscheinlichkeit {de(r73.loc[0.001].P_A)}; wo die Korrelation sitzt, folgt aus ihnen nicht {NP(7)}. Bei festen Wänden ist die '
  f'Korrelation mit O hier selbst ein Rauscheffekt: Sie fällt von {sci(g73["I_BO_A_0.001"])} bit bei ε = 10⁻³ auf {sci(g73["I_BO_A_1e-05"])} bit bei '
  f'ε = 10⁻⁵, das größte F_k von {sci(g73["maxF_0.001"])} auf {sci(g73["maxF_1e-05"])} bit {NP(5)}. Die reichen Innenwelten des Berichts (Abteile bis 85 Zellen) liegen weit jenseits von '
  f'n = 12; für sie folgt die Taubheit ohne Rauschen ebenso aus der Definition, ihre Korrelation unter π ist hier nicht gerechnet.')
w('')

# ---------------------------------------------------------------- 6. Antworten
w('## 6. Antworten')
w('')
w(f'1. **Eigenanteil und Zufluss** stimmen mit dem Bericht überein; Z = (1 − e)·I(B′;X) ist eine Identität. Unter Eingriff ist der Zufluss lokal und '
  f'geschlossen berechenbar, Z_u = (λ_l + λ_r)(1 − h(ε)), und daraus folgt e_u ≤ 1 − 1/(2m) {NP(2)}. e unter π liegt bei erstarrenden Regeln weit über '
  f'e_u, weil π die Zustände meidet, in denen die Nachbarn zählen.')
w(f'2. **Weltbild.** Korrelation und Bild unter Eingriff sind verschiedene Dinge. Die Zwei-Phasen-Regeln haben unter π {de(r232.C)} bit Korrelation und '
  f'{de(r232.W_pi)} bit π-gewichteten Fluss; aus beliebigen Starts {de(r232.W_u)} bit. Unter Eingriff ist das Weltbild genau bei '
  f'{", ".join(str(r) for r in W_zero)} für alle Horizonte null, unter jeder Gewichtung mit voller Stützung {NP(3)}. Förderbänder sammeln ein großes '
  f'Weltbild aus kleinem Zufluss.')
w(f'3. **Selbstbild.** Jeder Block mit Gedächtnis trägt ein Bild des Ganzen, in dem er vorkommt, auch ein abgeschotteter (Regel 204: σ₁ = '
  f'{de(q(204).sig1)}, ganz über sich selbst). Die sterbenden Klassen tragen fast keins: σ₁ ≤ {de(n12.loc[dying].sig1.max())} bei n = 12, m = 4, ε = 0,01, '
  f'über alle Parameter bis {de(dytop.sig1)} (Regel {int(dytop.rule)}, n = {int(dytop.n)}, m = {int(dytop.m)}, ε = {deps(dytop.eps)}) {NP(1)}. Bei n = 12, '
  f'm = 4, ε = 0,01 sind es bis {de(sig12.max())} der Entropie des nächsten Weltzustands. Das Maximum über k liegt immer bei k = 1. Bei Blöcken aus 4 Zellen '
  f'ist das Bild vor allem Selbstbild: Über B selbst geht bei k = 1 mindestens {de((1 - wshare.max()) * 100, 0)} % (n = 12, ε = 0,01), über alle n und ε mindestens {de((1 - SELB.loc[4].maxs) * 100, 1)} % {NP(1)}. Bei 2 Zellen gilt das nicht: In '
  f'{int(SELB.loc[2].ueber_halb)} von {int(SELB.loc[2].faelle)} Fällen geht mehr als die Hälfte über den Rest, bei Regel 90 alles {NP(1)}. Unter Eingriff, '
  f'als Aufzeichnung gelesen, zerfällt das Bild genau in Eigenbezug und Weltbild F_k {NP("9a")}. Fast verlustfrei wird es nur, wenn das Ganze kaum Entropie hat; dann '
  f'besteht es zu einem großen Teil aus dem, was Block und Rest gemeinsam haben (beim Höchstwert, Regel {int(top.rule)} auf {int(top.n)} Zellen: '
  f'Red₁ = {de(top.Red1)} von {de(top.Pred1)} bit; bei den Zwei-Phasen-Regeln Red₁ ≈ 1 bit).')
w(f'4. **Zielkonflikt.** Unter π keiner: hoher Eigenanteil und viel Korrelation gehen zusammen. Unter Eingriff hängt er an drei Wahlen {NP(2)}. Hart ist er '
  f'nur mit gleichverteilter Gewichtung, dem Eigenanteil unter derselben Gewichtung und kleinen Blöcken: Dann gibt es für m = 4 oberhalb von '
  f'e_u = {de(eu_max)} kein Weltbild, die Front ist eine Treppe mit Lücke und Knick, und die Lücke schrumpft mit m (Knick {de(KM.loc[(14, 0.01)].knick)} bei '
  f'm = 14). Mit π_B ⊗ π_E gibt es keine Lücke, aber einen steilen Abfall: oberhalb von 0,865 {len(apw[0.01])} Klassen mit {de(apw[0.01].W_ap.min())} bis '
  f'{de(apw[0.01].W_ap.max())} bit. Mit dem Eigenanteil der Notiz hat Regel 164 e = {de(q(164).e)} bei {de(q(164).W_u)} bit. Ab n = 2m hängen die '
  f'Eingriffs-Fronten kaum an der Ringgröße; die Front unter π hängt stark und unregelmäßig an n.')
w(f'5. **Abteile** tragen ohne Rauschen unter Eingriff kein Bild der Umgebung ({viol} Abweichungen in {n_conf} Konfigurationen). Unter π sind sie mit ihr '
  f'korreliert (bis {de(ibo_top.I_BO_A)} bit bei festen Wänden), aber π gibt es nur mit Rauschen, das Wände zerstört und ein kleines Bild erzeugt. Als '
  f'Grenzfall ε → 0 gilt „korreliert, aber kein Bild" für {len(gk_keep)} der {len(gk)} korrelierten Konfigurationen auf Ringen mit 10 und 12 Zellen; in {len(gk_gone)} verschwindet die '
  f'Korrelation mit ε, und bei Regel 13 (m = 3) ist das Bild bei jedem ε größer {NP(5)}.')
w('')
w('**Für Klausel 4 heißt das.** Ein Selbstbild im schwachen Sinn, Information über das Ganze einschließlich seiner selbst, hat jeder Teil mit Gedächtnis. '
  f'Bei Blöcken aus 4 Zellen ist es vor allem Bild des eigenen Zustands, bei 2 Zellen oft vor allem Bild des Rests {NP(1)}. Ein Weltbild im Sinn von Klausel 1, vom Rest bewirkt, gibt es nur mit Fremdanteil: Auf jedem Horizont k ist '
  'I(B_(t+k);X_t) = Selbst + Welt, also ist der Eigenanteil dieses Horizonts kleiner als 1, sobald Welt da ist, und bei e = 1 ist der Teil abgeschottet '
  'und hat auf keinem Horizont ein Weltbild (Sätze 1 und 8 der Notiz). Wie viel Welt bei gegebenem Einschritt-Eigenanteil möglich ist, hängt am Horizont: '
  'Förderbänder sammeln über viele Schritte ein großes Bild bei hohem Eigenanteil pro Schritt. Ob es dabei einen harten Zielkonflikt gibt, hängt an der '
  f'Gewichtung, an der Blockgröße und daran, unter welcher Gewichtung der Eigenanteil gemessen wird {NP(2)}. Was unter π wie viel Welt bei hohem '
  'Eigenanteil aussieht, ist bei der Mehrheitsregel gemeinsame Phase; bei den linearen Regeln ist „kein Empfang" nur eine Deutung, denn ihr π-gewichteter '
  f'Fluss ist nicht klein {NP(6)}.')
w('')

# ---------------------------------------------------------------- 7. Grenzen
w('## 7. Grenzen')
w('')
w('- **Kleine Ringe.** n ≤ 12. Unter π sitzen die Verteilungen auf wenigen Attraktoren; I(B;E) und σ messen dann globale Zwangsbedingungen, die mit n '
  'springen. Die Aussagen unter gleichverteiltem Eingriff sind ab n = 2m stabil, die unter π nicht.')
w(f'- **Kleine Blöcke.** Die Ringrechnung hat m ≤ 4. Die Lage des Knicks ist für m bis 14 gerechnet (Tabelle 6a) und durch e_u ≤ 1 − 1/(2m) beschränkt; '
  f'das Weltbild am Knick ist nur für m ≤ 4 gerechnet {NP(2)}.')
w(f'- **Gewichtung des Eingriffs.** Gleichverteilt ist gesetzt. Die Null von F_k hängt nicht davon ab (volle Stützung), die Zahlenwerte schon. Daneben stehen '
  f'π-Gewichte (W_π) und π_B ⊗ π_E (W_ap), die Gewichtung nach der Definition von Ay und Polani {NP(3)}. Unter π verstecken sich Wirkungen auf Zustände, '
  'die π selten besucht.')
w(f'- **Horizont.** k ≤ 24. Bei ε = 0,001 und Förderbändern liegt das Maximum bei k ≈ 8 bis 10 und damit bei n = 12 schon im Bereich des Ringumlaufs '
  f'(k ≥ n − m = 8). Das Weltbild am Knick ist deshalb ein Wert für n = 12; seine Spanne über n steht in Abschnitt 3.2 {NP(4)}.')
w(f'- **Wahl des Selbstbilds.** Richtung, Referenz und Normierung von σ sind gesetzt (Abschnitt 1); die Aufzeichnungs-Variante steht in Abschnitt 3.4 '
  f'{NP("9a")}.')
w('- **Aufteilung des Selbstbilds.** „Über B selbst" zuerst gezählt schreibt das gemeinsam Gewusste (die Phase) dem Selbst zu; Red₁ zeigt, wie viel das ist. '
  'Die andere Reihenfolge stünde in den Spalten `E1` und `Pred1` von `zusammenfassung.csv`.')
w(f'- **Abteile.** Nur die kürzesten Wandwörter, feste Lage, n = 10 bis 12; deshalb bei Regel 73 nur Abteile bis drei Zellen. Mit Rauschen ist die '
  f'Abschottung nur genähert; der Grenzfall ε → 0 ist bis ε = 10⁻⁵ gerechnet, nicht bewiesen {NP(5)}.')
w('- **Nur gleichzeitige Teile (Blöcke).** Fenster, also abwechselnde Teile, sind hier nicht gerechnet.')
w('- **Selbstbild unter Eingriff.** σ ist eine Größe unter π. Die Fassung mit gleichverteiltem Start steht in `zusammenfassung.csv` (`sig1_u`, '
  '`sig_u_max`, `k_sig_u`) und wird hier nur für die Lage des Maximums benutzt.')
w('- **Abbildung** nur eine (Abbildung 1); alle Zahlen stehen in den CSV-Dateien.')
w('')

# ---------------------------------------------------------------- 8. Literatur und Dateien
w('## 8. Literatur')
w('')
w('- Ay, N., Polani, D. (2008). Information flows in causal networks. Adv. Complex Syst. 11, 17–41. https://doi.org/10.1142/S0219525908001465 '
  '(Begriff übernommen aus der Notiz, nicht neu gelesen; die Lesart der Gewichtung π_B ⊗ π_E stammt aus dem Prüfbericht, Befund 6)')
w('- Prüfbericht zu diesem Bericht, `../verification/automata.md`.')
w('- Bericht „Wände, Abteile und Rauschen in elementaren zellulären Automaten", `../../boundary_criterion/automata/report.md`, mit Korrekturkasten.')
w('- Notiz „Das Grenzkriterium", `../../../../theory/identity/the-boundary-criterion.md`.')
w('')
w('## 9. Dateien')
w('')
w('Code in `code/`:')
w('- `selfimage.c`: Profile aller Größen (Teile 1 bis 4)')
w('- `abteil.c`: Abteile zwischen Wänden (Teil 5)')
w('- `markov.c`: stationäre Verteilung (aus dem Bericht übernommen)')
w('- `pi_compute.py`: π für n = 6 bis 11; `sweep.py`: alle Läufe von `selfimage`; `abteile_k4.py`: alle Läufe von `abteil`')
w('- `checks.py`: Prüfungen; `analysis.py`: Zusammenfassung und Pareto-Fronten; `figure.py`: Abbildung 1; `make_report.py`: dieser Bericht')
w(f'- nach der Prüfung: `apflow.c` mit `sweep_ap.py` (Gewichtung π_B ⊗ π_E), `knick_m.py` (Knick bis m = 14), `abteile_eps.py` (Abteile bei kleinem ε) {NP("2, 3, 5")}')
w('')
w('Daten in `./`:')
w('- `zusammenfassung.csv`: eine Zeile je Klasse, n, ε, m (5544 Zeilen)')
w('- `pareto_punkte.csv`, `pareto_form.csv`: Fronten und ihre Form')
w('- `abteile_k4.csv`: Abteile; `checks.csv`: Prüfungen')
w('- `profile/profile_n6.csv` bis `profile/profile_n12.csv`: alle Größen je Horizont k = 0 bis 24, beide Gewichtungen')
w('- `profile/profile_ap_n6.csv` bis `profile/profile_ap_n12.csv`: Rec, Self, World unter π_B ⊗ π_E; `knick_m.csv`, `knick_m_front.csv`: Knick bis m = 14; '
  '`abteile_grenzfall.csv`: Abteile bei ε = 10⁻² bis 10⁻⁵')
w('- `profile/pi_residuals_n*.csv`: Residuen, H(π), min π; `profile/abteile_k4_k.csv`: Abteile je Horizont')
w('- `pi_cache/`: stationäre Verteilungen für n = 6 bis 11, nach der Prüfung auch für n = 10 und 12 bei ε = 10⁻⁴ und 10⁻⁵ '
  '(n = 12 sonst aus `../../boundary_criterion/automata/pi_cache/`)')
w('- `pareto_fronten.png`: Abbildung 1')
w('')
w('Claude')
w('')

with open(os.path.join(OUT, 'bericht.md'), 'w') as f:
    f.write('\n'.join(L))
print('geschrieben', len(L), 'Zeilen')
