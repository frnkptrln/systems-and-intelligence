"""make_report.py -- writes report.md from the CSV files.

Every number in the text is read from a file in the study folder: checks.csv, zusammenfassung.csv,
anordnungen.csv, unbedingt_anordnungen.csv, exakt_nullen.csv, pi_log.csv, forward_check.csv, recheck.csv and the
tables in tabellen/ (tables.py).  One number is quoted from the verifier's report and marked as such in the text:
its 252 encrypted cases on rings of 13 and 14 cells.
Also writes tabellen/t12_dokumentzahlen.csv: the values of the section against the recomputed values (Section 4).
zusammenfassung.csv, anordnungen.csv, unbedingt_anordnungen.csv and exakt_nullen.csv are not in the repository; run_all.sh
regenerates them.  In the study this script also wrote a summary and a list of changes in German; that part is left out here.
usage: python3 make_report.py
"""
import os

import numpy as np
import pandas as pd

import common as c

OUT = c.OUT
TAB = os.path.join(OUT, 'tabellen')
L = []


def w(s=''):
    L.append(s)


def f3(x, nd=3):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return '–'
    return f'{x:.{nd}f}'


def sci(x):
    if x == 0:
        return '0'
    m, e = f'{x:.1e}'.split('e')
    return f'{m}·10^{int(e)}'.replace('^-', '⁻').replace('^', '').translate(
        str.maketrans('0123456789', '0123456789')) if False else f'{m}e{int(e)}'


def table(head, rows):
    w('| ' + ' | '.join(head) + ' |')
    w('| ' + ' | '.join('---' for _ in head) + ' |')
    for r in rows:
        w('| ' + ' | '.join(str(v) for v in r) + ' |')
    w()


def T(name, **kw):
    return pd.read_csv(os.path.join(TAB, name), **kw)


def ints(vals):
    return ', '.join(str(int(v)) for v in vals if not (isinstance(v, float) and np.isnan(v)))


if __name__ == '__main__':
    CH = pd.read_csv(os.path.join(OUT, 'checks.csv'))
    Z = pd.read_csv(os.path.join(OUT, 'zusammenfassung.csv'))
    A = pd.read_csv(os.path.join(OUT, 'anordnungen.csv'))
    E = pd.read_csv(os.path.join(OUT, 'exakt_nullen.csv'))
    PL = pd.read_csv(os.path.join(OUT, 'pi_log.csv'))
    t02, t03, t05, t05b = T('t02_benachbart.csv'), T('t03_klassenzahlen.csv'), T('t05_am_naechsten.csv'), T('t05b_schranken.csv')
    t04 = T('t04_klassen_n12_m2.csv')
    t06, t07, t08, t08a, t08b = (T('t06_einseitig.csv'), T('t07_zweiphasen.csv'), T('t08_verschluesselt.csv'),
                                 T('t08a_groesstes_G.csv'), T('t08b_muster_n12_m2.csv', dtype={'encrypted_horizons': str, 'G_zero_horizons': str}))
    t09, t09a, t10 = T('t09_privat_wandklassen_n12_m2.csv'), T('t09a_privat_zahlen.csv'), T('t10_knick.csv')
    t03c = T('t03c_schwellennah.csv')
    t08c = T('t08c_groesstes_G_einzelhorizont.csv', dtype={'k': str, 'm': str, 'rings': str, 'd': str})
    RC = pd.read_csv(os.path.join(OUT, 'recheck.csv'))
    t05c = T('t05c_am_naechsten_unbedingt.csv')
    t05d = T('t05d_additiv_unbedingt.csv', dtype={'gaps_with_image': str, 'horizons_with_image': str})
    t06b = T('t06b_mit_dem_fluss.csv').set_index('rule')
    t06c = T('t06c_beispiele_mit_dem_fluss.csv', dtype={'G_positive_at_k': str, 'F_positive_at_k': str})
    t13 = T('t13_lesarten.csv')
    FC = pd.read_csv(os.path.join(OUT, 'forward_check.csv'))
    def link(path):
        return f'[`{path}`]({path})'
    VER = link('../verification/automata.md')
    THEO = link('../proofs/proofs.md')
    BC, SI = '../../boundary_criterion/', '../../self_image/'

    def les(number, start):
        r = t13[(t13.number == number) & t13.reading.str.startswith(start)]
        return r.iloc[0]

    def uc(ref, n, eps, scope='m = 2 and 3'):
        return t05c[(t05c.scope == scope) & (t05c.ref == ref) & (t05c.n == n) & np.isclose(t05c.eps, eps)].iloc[0]
    t10b2, t10b3 = T('t10b_zielkonflikt_n12_m2.csv'), T('t10b_zielkonflikt_n12_m3.csv')
    reps = c.reps()
    one = [r for r in reps if c.kind(r) == 'one-sided']
    two = [r for r in reps if c.kind(r) == 'two-sided']

    def arr(rule, n, eps, m, d, ref):
        return A[(A.rule == rule) & (A.n == n) & np.isclose(A.eps, eps) & (A.m == m) & (A.d == d) & (A.ref == ref)].iloc[0]

    def cnt(variant, m, eps, n=12):
        r = t03[(t03.variant == variant) & (t03.n == n) & (t03.m == m) & np.isclose(t03.eps, eps)].iloc[0]
        return [r[f'd{i}'] for i in range(5)]

    DOC = 'document: F under u, > 0.01 bit, k <= 24'
    real = CH[~CH.check.str.startswith('For comparison')]
    n_checks, n_pass = len(real), int((real.passed == 'yes').sum())
    comp = CH[CH.check.str.startswith('For comparison')].iloc[0]
    si = CH[CH.check.str.startswith('Self-image study')]
    h01 = 1 - c.h2(0.01)

    # numbers used in several places
    c001, c01, c1 = cnt(DOC, 2, 0.001), cnt(DOC, 2, 0.01), cnt(DOC, 2, 0.1)
    c48 = cnt('horizon k <= 48', 2, 0.01)
    tp = t07[(t07.m == 2) & np.isclose(t07.eps, 0.01)].set_index('d')
    sh6 = arr(170, 6, 0.001, 2, 1, 'u')
    sh12 = arr(170, 12, 0.01, 2, 4, 'u')
    r7 = arr(7, 12, 0.01, 3, 0, 'pm3')
    r7u = arr(7, 12, 0.01, 3, 0, 'u')
    e7 = Z[(Z.rule == 7) & (Z.n == 12) & np.isclose(Z.eps, 0.01) & (Z.m == 3) & (Z.ref == 'pi') & (Z.g == 1)].e.iloc[0]
    kn = t10[(t10.m == 2) & np.isclose(t10.eps, 0.01)]
    knu = kn[kn.ref == 'u'].set_index('d')
    knp = kn[kn.ref == 'pm3'].set_index('d')
    g_all = t08a[(t08a.scope == 'all n, m') & np.isclose(t08a.eps, 0.001)].iloc[0]
    g_def = t08a[(t08a.scope == 'n = 12, m = 2') & np.isclose(t08a.eps, 0.01)].iloc[0]
    gh_all = t08c[(t08c.scope == 'all n, m') & np.isclose(t08c.eps, 0.001)].iloc[0]
    gh_01 = t08c[(t08c.scope == 'all n, m') & np.isclose(t08c.eps, 0.01)].iloc[0]
    gh_def = t08c[(t08c.scope == 'n = 12, m = 2') & np.isclose(t08c.eps, 0.01)].iloc[0]
    p9 = t09a[(t09a.n == 12) & (t09a.m == 2)].set_index('d')
    ek = ['rule', 'n', 'm', 'g']
    allG0 = E.groupby('rule').zG_A.min()
    sealed_exact = sorted(allG0[allG0 == 1].index.tolist())
    n_ex = len(E)
    enc_rules = sorted(E[(E.zF_A == 1) & (E.zG_A == 0)].rule.unique().tolist())
    add_zero = E[(E.zG_A == 1)].copy()
    full8 = t08.set_index(['rule', 'm'])
    n_full = int(t08[t08.rule.isin([60, 90, 105, 150])].F_zero_all_horizons.sum())
    c14 = t03[(t03.variant == 'ring of 14 cells, k <= 24') & (t03.m == 2)]
    c16 = t03[(t03.variant == 'ring of 16 cells, k <= 24') & (t03.m == 2)]

    def c_gap(nn, eps, m=2):
        r = t03[(t03.variant == "through the gap alone, k <= d'") & (t03.n == nn) & (t03.m == m) & np.isclose(t03.eps, eps)].iloc[0]
        return [r[f'd{i}'] for i in range(5)]

    def c_n(nn, eps, k=24, m=2):
        r = t03[(t03.variant == f'ring of {nn} cells, k <= {k}') & (t03.m == m) & np.isclose(t03.eps, eps)].iloc[0]
        return [r[f'd{i}'] for i in range(5)]

    # ------------------------------------------------------------------ header
    w('# Mutual images in elementary cellular automata: two blocks on the ring')
    w()
    w('Sub-report "Automata" for the study of mutual images, following the note on the boundary criterion '
      f'({link("../../../../theory/identity/the-boundary-criterion.md")}) and the note on clause 4 '
      f'({link("../../../../theory/identity/the-self-image.md")}) with their automata reports ({link(BC + "automata/report.md")}, '
      f'{link(SI + "automata/report.md")}). "The note" is the German note of the study, "Wechselseitige Bilder: Können Teile einander '
      f'verlustfrei abbilden?", which is not in this repository; the English page here is '
      f'{link("../../../../theory/identity/mutual-images.md")}. First version 23 December 2026, '
      'revised after verification on 24 December 2026. Computed on a cloud machine with two shared cores, one process per run.')
    w()
    w('**What this report is.** The automata study on mutual images was first computed on 16 December 2026; its code and data are lost. '
      'What survives is the section "Automaten: zwei Blöcke im Ring" of the note, a summary in seven paragraphs without tables. '
      'This report computes that study anew. The numbers of the section were the test. A definition was used only if it is a definition '
      'of the two earlier studies or the plain reading of the section; where the section leaves a parameter open (a threshold, a gap, '
      'a reference), the parameter that reproduces its number is reported and marked *inferred*. No definition was changed in order to '
      'hit a number. Section 4 lists every number and every statement of the section with the recomputed value.')
    w()
    w(f'**Revision after verification (24 December 2026).** An independent verifier, who had not seen this work, recomputed the study '
      f'with its own code ({VER}). It confirms all 24 numerical values, the closed form for adjacent blocks, the criterion over GF(2) '
      f'and the one-time-pad lemma, and it found one false statement, two gaps and several inaccuracies in the wording of the first '
      f'version of this report (23 December). Every finding was checked here by a computation of its own and is corrected in this '
      f'version; no number of the section changes. Passages '
      f'that were changed or added carry the mark *[after verification, finding n]*; n is the number of the finding in section 2 of '
      f'the verifier\'s report. Where the definitions of this report differ from those of the theory ({THEO}), Section 1 says so in '
      f'a table of its own.')
    w()
    w('Every number comes from a file in this folder; below each table are the CSV file and the script that produced it. The scripts are in '
      '`code/`; `pi_gth`, `wechsel`, `unbedingt`, `exakt` and `privat` are the programs built from the `.c` sources there. Prose and tables use decimal '
      'points. All information quantities are in bit. "The section" always means the section "Automaten: zwei Blöcke im Ring" of the note.')
    w()

    # ------------------------------------------------------------------ 0 summary
    w('## 0. Summary')
    w()
    w(f'1. **Checks.** All {n_checks} checks pass (Table 1). Rules 204, 0, 15 and 170 are checked against closed formulas, all nine additive '
      f'classes against a closed form over GF(2) that shares no code with the C programs '
      f'({int(CH[CH.check.str.startswith("Additive classes (0")].cases.iloc[0]):,} values), the image of '
      f'adjacent blocks after one step against its closed form in all {int(CH[CH.check.str.startswith("Adjacent")].cases.iloc[0]):,} cases, '
      f'and every quantity that overlaps with the self-image study (m = 2 and 3, n = 6 to 12; 14 quantities, {int(si.cases.iloc[0]):,} cases each) '
      f'agrees to within {si.largest_deviation.max():.1e}. Five cases were recomputed with the full transition matrix and {len(FC)} cases on '
      f'12 cells with a forward method in numpy; reflection and complement were checked on non-representatives. The unconditional '
      f'image, added after verification, is checked in the same three ways (closed form over GF(2), full transition matrix, forward '
      f'method). Compiled anew from the delivered '
      f'sources, the programs reproduce the stored files character by character ({int(RC.files.sum()):,} files, {int(RC.different.sum())} '
      f'differences). The residuals of the '
      f'{len(PL):,} stationary distributions are at most {PL.residual_L1.max():.2e}. "Exactly zero" does not rest on floating point: '
      f'{n_ex:,} cases (class, ring, block size, gap, horizon) were decided with integer arithmetic (Section 2).')
    w(f'2. **Reproduction.** Every number of the section is reproduced; none had to be changed (Section 4: all @@NROWS@@ rows, among '
      f'them @@NNUM@@ numerical values). Six parameters that the section does not name had to be inferred: the threshold 0.01 bit and '
      f'the horizon k ≤ 24 for "carries a mutual image"; the gap d = 1 for the '
      f'three numbers on the two-phase rules; m = 3 and ε = 0.001 for the 2.709 bit; the 24 almost equicontinuous classes and the gaps '
      f'd = 3 and 4 for "23 of 24 wall classes"; the product of three marginals π_B1 ⊗ π_B2 ⊗ π_R for the kink 0.704; the gap d = 0 and '
      f'this reference for rule 7. Together the numbers fix these choices, but not each number alone *[after verification, finding 4]*: '
      f'horizon limits from {les("ten counts", "F under u, threshold").value} give the same ten counts, 0.704 results also with G in '
      f'place of F, and "23 of 24" results under three readings and on three rings (Section 1). @@NQUAL@@ rows need a qualifier or an '
      f'addition in the wording; they are named in items 3 to 9. The independent verifier recomputed all @@NNUM@@ values with its own '
      f'code and confirms them ({VER}).')
    w(f'3. **Near blocks see each other.** For adjacent blocks the image after one step is λ_r(1 − h(ε)) in one direction and '
      f'λ_l(1 − h(ε)) in the other, with the rest averaged out or held fixed, exactly (proof in 3.1). All {len(two)} classes whose rule '
      f'depends on both neighbours carry a mutual image of at least {0.25 * h01:.3f} bit per direction at ε = 0.01. With the gap the mutual '
      f'image becomes rarer: on 12 cells with m = 2 it exceeds 0.01 bit in {ints(c01)} classes for d = 0 to 4, at ε = 0.1 in {ints(c1)}. '
      f'*Qualifier:* these counts are numbers for this ring, this threshold and this horizon. With k ≤ 48 they are {ints(c48)} at ε = 0.01. '
      f'Through the gap between the blocks alone, at horizons k ≤ d′ at which nothing can have come the other way round the ring, '
      f'{ints(c_gap(16, 0.01))} classes carry a mutual image on 16 cells (the same on 14 cells; {ints(c_gap(12, 0.01))} on 12 cells). '
      f'In every class that the section counts in addition, the second image exceeds 0.01 bit only at horizons at which it can have '
      f'come round the ring; at d = 3 and 4 these are most of the counted classes ({int(c01[3] - c_gap(16, 0.01)[3])} of {int(c01[3])} and '
      f'{int(c01[4] - c_gap(16, 0.01)[4])} of {int(c01[4])}).')
    b = t05b[(t05b.ref == 'u') & (t05b.quantity == 'F / H(B2)')].iloc[0]
    t5 = t05.set_index(['n', 'eps'])
    # closeness measured by G, the rest held fixed; Table 5 compares F only [check of the note, Ü1]
    gA = A[A.ref == 'u'].copy()
    gA['shareG'] = gA.simG / gA.m                       # both directions at the same horizon, as in Table 5

    def best_g(n, eps, rules=None):
        q = gA[(gA.n == n) & np.isclose(gA.eps, eps)]
        return (q if rules is None else q[q.rule.isin(rules)]).sort_values('shareG').iloc[-1]
    for n_ in range(7, 13):                             # the sentences on G below hold only as long as this does
        for e_ in (0.001, 0.01):
            b_ = best_g(n_, e_)
            assert (int(b_.rule), int(b_.d)) == (90, 0) and b_.shareG > best_g(n_, e_, [15, 170]).shareG + 1e-6
    for e_ in (0.001, 0.01):
        assert abs(best_g(6, e_).shareG - best_g(6, e_, [15, 170]).shareG) < 1e-9
        assert abs(best_g(6, e_).shareG - best_g(6, e_, [90]).shareG) < 1e-9
    for n_ in range(6, 13):
        assert abs(best_g(n_, 0.1).shareG - t5.loc[(n_, 0.1), 'best_same_horizon']) < 1e-9
    g01, g001 = best_g(12, 0.01), best_g(12, 0.001)
    s01, s001 = best_g(12, 0.01, [15, 170]), best_g(12, 0.001, [15, 170])
    assert int(g01.m) == int(g001.m) == 2 and int(g01.k_simG) == int(g001.k_simG) == 2
    w(f'4. **Never lossless.** Own memory and image of the other together are at most m(1 − h(ε)) at every horizon, under every '
      f'reference (a theorem; largest computed excess {CH[CH.check.str.startswith("Capacity")].largest_deviation.iloc[0]:.1e}). A single '
      f'image reaches at most {b.largest:.3f} of the entropy of the other block (rule {int(b.rule)}, adjacent blocks, k = {int(b.k)}, '
      f'ε = {b.eps:g}). The shifts in symmetric position swap the contents of the two blocks: {sh6.simF / 2:.3f} of the block on 6 cells at '
      f'ε = 0.001 and {sh12.simF / 2:.3f} on 12 cells at ε = 0.01, with zero memory of themselves at that horizon. *Qualifier:* they are the '
      f'closest to a lossless mutual image on every even ring at ε = 0.001 and 0.01, but not at ε = 0.1; there the XOR rules 90, 105 and 150 '
      f'with adjacent blocks come closest after one step ({t5.loc[(12, 0.1), "best_same_horizon"]:.3f} of the block on 12 cells). '
      f'*[After verification, finding 2:]* this closeness is measured by F/H(B2), that is, with the block\'s own earlier state read '
      f'together with its later one. The theory calls an image lossless if the later state alone determines the other block '
      f'(Definition 1); measured in that way, by the unconditional image I(B1_(t+k); B2_t) under u, the shifts are again the closest '
      f'at ε = 0.001 and 0.01 on every ring and keep their values 0.971 and 0.684, the XOR rules hold nothing at all on 12 cells, and at '
      f'ε = 0.1 on 12 cells the classes {uc("u", 12, 0.1).classes} with adjacent blocks come closest ({uc("u", 12, 0.1).best_same_horizon:.3f} '
      f'of the block at k = {int(uc("u", 12, 0.1).k)}, against {uc("u", 12, 0.1).shifts_same_horizon:.3f} for the shifts). '
      f'*[After the check of the note, Ü1:]* both measures average over the rest. With the rest '
      f'held fixed (G) the shifts are not the closest: on 12 cells rule 90 with adjacent blocks holds {g01.shareG:.3f} of the block in '
      f'both directions at k = {int(g01.k_simG)} (m = 2, ε = 0.01), against {s01.shareG:.3f} for the shifts (3.2). '
      f'"The shifts come closest" is a statement about images under intervention with the rest averaged out: in the stationary process itself, where correlation '
      f'counts, rule {uc("pi", 12, 0.01).classes} holds more of the other block on 12 cells ({uc("pi", 12, 0.001).best_same_horizon:.3f} '
      f'and {uc("pi", 12, 0.01).best_same_horizon:.3f} against {uc("pi", 12, 0.001).shifts_same_horizon:.3f} and '
      f'{uc("pi", 12, 0.01).shifts_same_horizon:.3f}; Table 5a).')
    w(f'5. **One-way images.** In the seven one-sided classes (3, 12, 15, 34, 60, 136, 170) the image against the direction of flow is '
      f'exactly zero until the ring closes, that is for k ≤ d′. With the flow, k = d + 1 is the first horizon at which G is exactly '
      f'positive, in every arrangement *[after verification, finding 1; the first version said "exactly positive from k = d + 1 on", '
      f'which is false]*. In the non-additive classes 3, 12, 34 and 136 the image then stays exactly positive at every horizon up to 24; '
      f'in the additive classes 15, 60 and 170 it returns to exactly zero at later horizons ({int(t06b.loc[15, "G_zero_later"]):,} of '
      f'{int(t06b.loc[15, "cases_from_first_horizon_on"]):,} cases each for 15 and 170, {int(t06b.loc[60, "G_zero_later"]):,} for 60): the '
      f'shifted content moves on, and in class 60 it cancels. *Qualifier:* "the downstream block always sees" holds for the first '
      f'horizon: through the gap only the downstream block sees, first after d + 1 steps; the other sees only after the ring has '
      f'closed. Measured in bit and with the rest averaged out (F), class 12 has less than 0.01 bit with the flow from d = 1 on; G is '
      f'{t06[(t06.rule == 12) & (t06.n == 12) & (t06.m == 2) & np.isclose(t06.eps, 0.01) & (t06.d == 1)].WG_with.iloc[0]:.3f} bit at d = 1 '
      f'*[measure named when this folder was prepared]*. With the rest averaged out class 60 at '
      f'd = 4 carries no image in either direction at any horizon, and at d = 0 none against the flow.')
    w(f'6. **Correlation without image.** For the two-phase rules 23/77/178/232 at d = 1 the blocks are correlated with '
      f'{tp.loc[1, "I_B1B2"]:.3f} bit, F and G stay below 0.11 bit under u and π⊗ (largest: {max(tp.loc[1, "WF_u"], tp.loc[1, "WG_u"], tp.loc[1, "WF_pm3"], tp.loc[1, "WG_pm3"]):.3f} bit, '
      f'G under u), and given the rest {tp.loc[1, "I_B1B2_given_R"]:.4f} bit of the correlation remain. *Qualifier:* the section does not '
      f'name the gap; the three numbers belong to d = 1. The section says "every image"; other product references can give more, about 1 bit '
      f'if the rest and the block\'s own state are nearly fixed (`code/other_reference.py`) *[references named after the reading of the English page]*. For adjacent blocks the correlation is {tp.loc[0, "I_B1B2"]:.3f} bit, the image under u '
      f'{tp.loc[0, "WF_u"]:.3f} bit and {tp.loc[0, "I_B1B2_given_R"]:.3f} bit remain given the rest.')
    w(f'7. **Encrypted images.** Exactly the classes {ints(enc_rules)} have horizons at which F under u is exactly zero while G is '
      f'positive. For the additive rules 60, 90, 105 and 150 this holds at all horizons in {n_full} of the 280 arrangements '
      f'(ring, block size, gap; computed for k ≤ 24, and by the criterion over GF(2) for every k), on 12 cells with m = 2 for 90, 105 and 150 in every arrangement in which the blocks are not adjacent; '
      f'G reaches {g_all.maxWG:.3f} bit there (rules {g_all.classes}, 12 cells, m = {int(g_all.m)}, ε = 0.001, d = 2). For the permutive '
      f'rules 30, 45, 106 and 154 it holds at up to {int(full8.loc[(30, 2), "most_encrypted_horizons"])} horizons per arrangement, never at all. '
      f'*Qualifier:* 2.709 bit is the maximum over all computed parameters, not a value for m = 2 and ε = 0.01; there the maximum is '
      f'{g_def.maxWG:.3f} bit (rule {g_def.classes}, d = 1). And it is the maximum over the arrangements in which F is zero at all horizons; '
      f'at a single encrypted horizon G reaches {gh_all.maxG:.3f} bit (rule {gh_all.classes}, m = {gh_all.m}, adjacent blocks, k = {gh_all.k}). '
      f'A criterion over GF(2) for the additive rules and a one-time-pad lemma for the '
      f'permutive rules are proved in 3.5 and agree with the exact tests in every case.')
    w(f'8. **Privacy.** With noise a block is entirely private only in the classes {ints(sealed_exact)}, in every arrangement. What '
      f'was computed is the weaker property "no image at any single horizon", G_k exactly zero for k = 1 to 24 (P3 of the theory); '
      f'entire privacy in the sense of the theory (P2: the whole future path of the block does not depend on the other) follows for '
      f'0, 51 and 204 because the block is sealed there, and fails in every other class because P3 already fails: in no other class '
      f'is there a single arrangement without an image up to k = 24 *[after verification, finding 3]*. In all 85 other classes the '
      f'first horizon with an image is exactly the horizon at which the other block enters the dependency cone. *Qualifier:* besides the '
      f'light cone, the upstream side and the one-time pad there is a fourth kind of exact zero, additive cancellation: in classes 15, 60, '
      f'90, 105, 150 and 170 G vanishes exactly at later horizons as well; in the 79 non-additive classes it never does. Without noise, '
      f'on 12 cells with m = 2 and d = 3 or 4, a block is private in more than half of the states in '
      f'{int(p9.loc[4, "K2_private_in_most_states"])} of the 24 almost equicontinuous classes (exception: rule 73); in all 15 '
      f'equicontinuous classes it is private in every state, in the 49 classes without walls in at most '
      f'{100 * p9.loc[4, "no_wall_largest_share"]:.1f}% of the states. *Qualifier:* the count depends on the gap: '
      f'{int(p9.loc[2, "K2_private_in_most_states"])} of 24 at d = 2, {int(p9.loc[1, "K2_private_in_most_states"])} at d = 1, '
      f'{int(p9.loc[0, "K2_private_in_most_states"])} at d = 0.')
    w(f'9. **Trade-off.** Above e_u = 1 − 1/(2m) lie only the sealed rules 51 and 204, without an image (the theorem of the self-image '
      f'study, confirmed for m = 2 and 3). Under u the kink, the largest self-share with a mutual image, is {knu.loc[0, "kink"]:.3f} for '
      f'every gap (rule 35). Under the product of the marginals it is {knp.loc[0, "kink"]:.3f} at d = 0 and {knp.loc[1, "kink"]:.3f} at d = 1 '
      f'(rule 50) and {knp.loc[2, "kink"]:.3f} from d = 2 on: it is again rule 35, whose self-share is lower under this reference. With the '
      f'self-share under π, rule 7 has e = {e7:.3f} and a mutual image of {r7.mutF:.3f} bit at m = 3 (d = 0, product of the marginals; '
      f'{r7u.mutF:.3f} bit under u). *Qualifier:* "lower from d = 2 on" holds at ε = 0.001 '
      f'({t10[(t10.m == 2) & np.isclose(t10.eps, 0.001) & (t10.ref == "pm3") & (t10.d == 2)].kink.iloc[0]:.3f} against '
      f'{t10[(t10.m == 2) & np.isclose(t10.eps, 0.001) & (t10.ref == "u") & (t10.d == 2)].kink.iloc[0]:.3f}) and 0.01; at ε = 0.1 the kinks are '
      f'{t10[(t10.m == 2) & np.isclose(t10.eps, 0.1) & (t10.ref == "pm3") & (t10.d == 2)].kink.iloc[0]:.3f} against '
      f'{t10[(t10.m == 2) & np.isclose(t10.eps, 0.1) & (t10.ref == "u") & (t10.d == 2)].kink.iloc[0]:.3f} at d = 2.')
    w(f'10. **Where the definitions differ from the theory** *[after verification, finding 11]*. F and G are the degrees W̄ and W of '
      f'Definition 3 of {THEO}, and the product of the marginals, the bound, the light cone and privacy in a state are the same in both '
      f'texts. Four terms are not: "lossless" (here with the block\'s own earlier state, there without it), "mutual image" (here the '
      f'smaller of two maxima over the horizons, above 0.01 bit; there images at a pair of offsets, without a degree or a threshold), '
      f'"entirely private" (here no image at any single horizon, there the whole path) and the self-share (here also under u and π⊗, '
      f'there under π only). Section 1 has the table. The theorems of the theory on lossless images are about its Definition 1 and do '
      f'not apply to the conditional measure of this report.')
    w()

    # ------------------------------------------------------------------ 1 framework
    w('## 1. Framework and quantities')
    w()
    w('**Chain.** The ring has n cells, bit i of the state is cell i, cell i − 1 is the left neighbour. Rules after Wolfram: f(l, c, r) is '
      'bit 4l + 2c + r of the rule number. The chain is X_(t+1) = F(X_t) ⊕ η_t; after the step, each cell flips independently with '
      'probability ε. For ε > 0 all transitions are possible, π is unique and invariant under rotation. The computation covers the 88 class '
      'representatives (the smallest rule number of each class under reflection and complement), n = 6 to 12, ε ∈ {0.001, 0.01, 0.1}, '
      'blocks of m = 2 and 3 cells, horizons k = 0 to 24 and all gaps. This is the framework of the two earlier studies.')
    w()
    w('**Two blocks.** B1 consists of the cells 0 to m − 1, B2 of the cells m + d to 2m + d − 1: B2 lies to the right of B1 behind a gap of '
      'd cells. The rest R consists of these d cells and of the d′ = n − 2m − d cells on the other side of the ring. Because the ring and π '
      'are invariant under rotation, only the pair (d, d′) matters, and the arrangement (d′, d) is the arrangement (d, d′) seen from the '
      'other block. "Gap d" in the section is the smaller of the two; on 12 cells with m = 2, d = 0 to 4 means d′ = 8 to 4, and d = 4 is the '
      'symmetric position. There are two directions, the image of B2 in B1 (2→1) and the image of B1 in B2 (1→2). In the program the '
      'observer block is always the cells 0 to m − 1 and the source block lies behind a gap of g cells to its right, g = 0 to n − 2m; the '
      'direction 2→1 of the arrangement d is g = d, the direction 1→2 is g = d′. Reflection of the rule swaps the two directions, '
      'complement leaves them; statements about the pair of directions hold for the class, statements about one direction for the '
      'representative.')
    w()
    w('**Intervention and references.** As in the earlier studies, an intervention sets the full state X_t = x (start in x), and because '
      'X_t is the full state of a Markov chain the law of X_(t+k) after setting is P^k(x, ·). The reference fixes how the set states are '
      'weighted. The section names two: the uniform distribution u on all 2^n states, a stipulation, and the product of the marginals of '
      'π. The second is computed as π⊗ = π_B1 ⊗ π_B2 ⊗ π_R, the marginals of the two blocks and of the rest under π, combined '
      'independently (`pm3` in the files) *[inferred, see below]*. Both are product references: the two blocks and the rest are set '
      'independently of each other. Three more weightings are computed for comparison and are not used for any number of the section: '
      'π itself (`pi`), π_B ⊗ π_E, the weighting of the self-image study with E the complement of the block (`pm2`), and the product of '
      'the single-cell marginals (`pc`).')
    w()
    w('**Quantities.** All exact from the transition law, without sampling.')
    w()
    table(['Quantity', 'Definition', 'Role'], [
        ['F_k', 'I(B1_(t+k); B2_t \\| B1_t) under the reference', 'image of B2 in B1 under intervention at horizon k, rest averaged out'],
        ['G_k', 'I(B1_(t+k); B2_t \\| B1_t, R_t) under the reference', 'the same with the rest held fixed'],
        ['U_k', 'I(B1_(t+k); B2_t) under the reference', 'unconditional image: what the later state of B1 alone holds of B2, '
         'without its own earlier state; the loss of Definition 1 of the theory is H(B2) − U_k *[added after verification, finding 2]*'],
        ['Self_k', 'I(B1_(t+k); B1_t)', 'own memory of the block'],
        ['Rec_k', 'I(B1_(t+k); X_t) = Self_k + I(B1_(t+k); R_t \\| B1_t) + G_k', 'record of the earlier whole in the block (as in the self-image study)'],
        ['W^F, W^G', 'max of F_k, of G_k over k = 1 to 24; k^F, k^G the horizon of the maximum', 'one value per direction, as W_u in the self-image study'],
        ['mutual image', 'min(W^F(2→1), W^F(1→2)); "carries a mutual image" if > 0.01 bit, under u', 'both blocks see each other, each at its own horizon *[threshold and horizon inferred]*'],
        ['mutual image at one horizon', 'max over k of min(F_k(2→1), F_k(1→2))', 'both blocks hold an image of the other at the same time'],
        ['e, e_u, e_π⊗', 'I(B′; B)/I(B′; X) at k = 1 under π, u, π⊗; undefined if I(B′; X) < 0.01 bit', 'self-share of a block (clause 2), as in the earlier studies'],
        ['kink', 'largest self-share among the classes that carry a mutual image; self-share and image under the same reference', 'trade-off, as in the self-image study'],
        ['I(B1; B2), I(B1; B2 \\| R)', 'under π', 'correlation of the blocks, and what remains of it given the rest'],
        ['D^G_k, D^F_k', 'largest total variation between the laws of B1_(t+k) for two contents of B2, rest held fixed or averaged', 'zero tests in floating point'],
    ])
    w('**What F and G are.** F_k is the degree W_k of Definition 4 of the proofs for clause 4 (' + link(SI + 'proofs/proofs.md') + '), '
      'I(Y_(t+k); X_t | Y_t) under a stipulated reference, with B2 in place of the whole environment: the mean Kullback–Leibler divergence '
      'between the law of B1_(t+k) with B2 set and its mean over the contents of B2, the rest being drawn from the reference. G_k is the same '
      'quantity when the rest is not averaged out but held fixed, G_k = Σ_r ρ(r)·I(B1_(t+k); B2_t | B1_t, R_t = r). Three facts carry the '
      'reading:')
    w()
    w('- Under a product reference F_k ≤ G_k: I(B1′; B2 | B1, R) = I(B1′, R; B2 | B1) ≥ I(B1′; B2 | B1), because B2 and R are '
      'independent given B1. Holding the rest fixed never removes an image.')
    w('- G_k = 0 if and only if, for no content of B1 and no state of the rest, the content of B2 changes the law of B1_(t+k). This does '
      'not depend on the reference as long as it has full support. F_k = 0 under u if and only if the law of B1_(t+k), averaged over a '
      'uniformly distributed rest, does not depend on the content of B2.')
    w(f'- Under π itself or under π_B ⊗ π_E the rest is correlated with B2. Then I(B1_(t+k); B2_t | B1_t) is positive even where B2 cannot '
      f'act on B1 at all: inside the light cone it reaches {comp.largest_deviation:.3f} bit (Table 1, the row "for comparison"). This is '
      f'correlation carried by the rest, not an image. F is therefore read only under product references.')
    w()
    w(f'**Relation to the definitions of the theory** *[after verification, findings 2, 3 and 11]*. The theory of mutual images '
      f'({THEO}, read in its version of 24 December 2026, which was being corrected at the same time; its section 1.5 has the same '
      f'comparison from its side) defines some terms differently. The table states plainly where.')
    w()
    table(['Term', 'This report', 'Theory', 'Relation'], [
        ['G, F', 'I(B1′; B2 \\| B1, R) and I(B1′; B2 \\| B1) under a reference', 'W and W̄, the degrees of the image under intervention '
         '(Definition 3)', 'the same'],
        ['product of the marginals', 'π_B1 ⊗ π_B2 ⊗ π_R', 'product reference ρ_1 ⊗ ρ_2 ⊗ ρ_R, "the product of the marginals of π" '
         '(Definition 3)', 'the same'],
        ['bound, F ≤ G, light cone', '3.2, this section, 3.3', 'Theorem 4.1, Definition 3, Theorem 4.2(d)', 'the same'],
        ['lossless, "closest to lossless"', 'F_k/H(B2) close to 1; the limiting case is H(B2_t \\| B1_(t+k), B1_t) = 0: the block\'s own '
         'earlier state is read together with its later one', 'H(B2_t \\| B1_(t+k)) = 0: the later state alone determines the other block '
         '(Definition 1); a property of the support (Lemma 1.1)', '**different.** Definition 1 is stronger: with a′ = a ⊕ b, F = H(B2) '
         'and yet the later state alone holds nothing. The measure that belongs to Definition 1 is U_k (3.2, Table 5a)'],
        ['mutual image', 'the smaller of the two maxima of F_k over k = 1 to 24, one maximum per direction; "carried" if above 0.01 bit; '
         'a degree under intervention', 'images at a pair of offsets (k, l), one reading per direction, each with its loss; no degree '
         'and no threshold (Definition 2)', '**different.** The pair of horizons (k^F(2→1), k^F(1→2)) is a pair of offsets in the '
         'sense of Definition 2; the threshold and the maximum over the horizons are choices of this report'],
        ['F under π', 'not read as an image: under π the rest is correlated with B2', 'W̄(π) is the observed conditional dependence, not '
         'an image under intervention (Definition 3 in its corrected version)', 'the same'],
        ['entirely private', 'G_k = 0 at every single horizon that was computed (k ≤ 24): no image in any single state', 'never '
         'separated: the law of the whole future path of B1 does not depend on B2 (Definition 5; P2 in Theorem 5.2)',
         '**different.** The property computed here is P3 of Theorem 5.2, which is weaker than P2. The result holds for P2 as well, '
         'by an argument that the first version did not give (3.6)'],
        ['private in a state (ε = 0)', 'the trajectory of B1 is the same for all contents of B2, with (b1, r) held fixed',
         'the local relation ≈_(a,r) of Definition 5', 'the same'],
        ['encrypted at all horizons', 'F_k = 0 under u at every k while G_k > 0 at some k', 'P4(u) without P3 (Theorem 5.2; the '
         'one-time pad X4)', 'the same'],
        ['self-share', 'e under π, e_u under u and e_π⊗ under π⊗; undefined if I(B′; X) < 0.01 bit', 'e under π only',
         'this report extends the term, as the section does (e_u, kink under the product of the marginals). The delay bound 4.3 of '
         'the theory is proved for e under π only'],
    ])
    w('What follows from the differences: the theorems of the theory on lossless images (its section 2) are statements about '
      'Definition 1 and cannot be set beside the F-based numbers of this report (0.979, Table 5) without the remark that these read '
      'the block\'s own earlier state as well; the numbers that belong to Definition 1 are those of Table 5a. For the shifts the two '
      'measures agree, so 0.971 and 0.684 hold in both readings. What does apply to F and G are the bounds of the theory\'s section 4. '
      'With noise no image is lossless in either sense.')
    w()
    w('**Classes of rules.** λ_l is the share of the four pairs (c, r) with f(0, c, r) ≠ f(1, c, r), λ_r the share of the four pairs (l, c) '
      'with f(l, c, 0) ≠ f(l, c, 1), as in the self-image study.')
    w()
    w(f'- *Sealed:* f depends on no neighbour, λ_l = λ_r = 0: classes 0, 51, 204.')
    w(f'- *One-sided:* f depends on exactly one neighbour: classes {ints(one)}. The representatives 3, 12, 15 and 60 depend on the left '
      f'neighbour, information moves to the right; 34, 136 and 170 depend on the right neighbour, information moves to the left. The '
      f'section speaks of "the seven one-sided classes" and of "78 classes whose rule depends on both neighbours"; 3 + 7 + 78 = 88.')
    w(f'- *Two-sided:* the other {len(two)} classes.')
    w('- *Additive:* f is affine over GF(2): 0, 15, 51, 60, 90, 105, 150, 170, 204. *Left-permutive:* f(l, c, r) = l ⊕ φ(c, r): 15, 30, 45, '
      '60, 90, 105, 150. *Right-permutive:* f = r ⊕ φ(l, c): 90, 105, 106, 150, 154, 170.')
    w('- *Two-phase rules:* 23, 77, 178, 232, as in the self-image study.')
    w('- *Wall classes:* the 39 classes with a wall (Kůrka\'s blocking word) from the boundary-criterion study, 15 equicontinuous (K1) '
      'and 24 almost equicontinuous (K2), after Schüle and Stoop (2012) as listed in `klassen_88.csv` there.')
    w()
    w('**Exactly zero.** A mutual information computed in floating point is never exactly zero, and it scales with the square of the '
      'difference between the laws, so that a threshold cannot separate "zero" from "small". Every statement "exactly zero" in this '
      'report therefore rests on the integer test of Section 2: at ε = 1/4 all probabilities are integers over a common denominator and '
      'are compared exactly. The test is rigorous for ε = 1/4; that the zeros are identities in ε is shown for the light cone, the '
      'one-sided classes, the additive rules and the one-time pad by proof (3.1, 3.3, 3.5) and for all cases by a randomised test.')
    w()
    w('**Privacy without noise.** For ε = 0 the dynamics is the map F, and privacy is a property of the state. B2 is called *private in '
      'the state (b1, r)* if, with the content b1 of B1 and the state r of the rest held fixed, the trajectory of B1 is the same for all '
      '2^m contents of B2, at all times t ≥ 0. This is the local relation ≈_(a,r) of Definition 5 of the theory. Without noise the trajectory is a function of '
      'the state, so that it is the same as G = 0 at all horizons, state by state. "Private in most states" means: in more than '
      'half of the 2^(n−m) states (b1, r), in both directions *[inferred]*.')
    w()
    w('**What was taken over and what was inferred.**')
    w()
    w('- *From the two earlier studies:* chain, noise, ring, rule numbers and the 88 representatives; intervention as a start in a set '
      'state and the reference as a weighting; the image under intervention as a conditional mutual information at horizon k; the '
      'horizons k = 1 to 24 and the maximum over them as one value; the self-share e with its limit of definition 0.01 bit; λ_l and '
      'λ_r; the kink; the two-phase rules; the wall classes with K1 and K2. (The threshold 0.01 bit for "has an image" also comes from '
      'the self-image study; that it is the threshold of the section is an inference and is listed below, in one place only '
      '*[after verification, finding 4]*.)')
    w('- *From the section itself:* two blocks with a gap of d cells and the rest; F with the rest averaged out and G with the rest held '
      'fixed; the references u and "the product of the marginals of π"; 12 cells, m = 2 and ε = 0.01 as the default.')
    lz = lambda number, start: les(number, start).value
    # the statements of this list about other readings are checked against tabellen/t13_lesarten.csv before they are written
    for start, expect in (('reference pm3, mutual image by F:', 1), ('reference pm3, mutual image by G', 1),
                          ('reference pm3, mutual image by F at one common horizon', 1), ('reference pm2, mutual image by G', 1),
                          ('reference pm2, mutual image by F:', 0), ('reference pc, mutual image by F:', 0), ('reference u, mutual image by F:', 0)):
        assert int(les('kink 0.704 from d = 2 on', start).gives_the_number) == expect, start
    r7fit = t13[(t13.number == 'rule 7: 0.661 bit') & (t13.gives_the_number == 1)]
    assert len(r7fit) == 1 and r7fit.reading.iloc[0].startswith('reference pm3, mutual image by F:')
    tenfit = t13[(t13.number == 'ten counts') & (t13.gives_the_number == 1)]
    assert len(tenfit) == 2, 'only the two range rows may give the ten counts'
    w23 = t13[t13.number == '23 of 24 wall classes']
    assert len(w23) == 3 and (w23.value == '(10,2,3) (11,2,3) (12,2,3) (12,2,4)').all()
    assert lz('two-phase rules: 0.643 bit', 'rings, block sizes') == '(12,2,1)'
    tw_all = [v.strip('()').split(',') for v in lz('two-phase rules: 0.0023 bit', 'rings, block sizes').split()]
    tw_part = lz('two-phase rules: 0.0023 bit', 'of these, only for some')
    assert all(v[1] == '2' and v[2] == '1' for v in tw_all), 'the value 0.0023 occurs only with m = 2 at d = 1'
    part_rings = [p.split(':')[0].strip('() ').split(',')[0] for p in tw_part.split(';')]
    part_classes = sorted({p.split(':')[1].strip() for p in tw_part.split(';')})
    assert len(part_classes) == 1
    full_rings = [v[0] for v in tw_all if v[0] not in part_rings and v[0] != '12']
    r7alt = t13[t13.number == 'rule 7: 0.661 bit'].set_index('reading').value
    w(f'- *Inferred, because the section does not say it.* Together the numbers fix these choices; not every number does so alone. '
      f'The other readings that were tried are named with each item and listed in `tabellen/t13_lesarten.csv` *[after verification, '
      f'finding 4; the first version called each choice "the only one found"]*:')
    w(f'  1. "Carries a mutual image at gap d" means: W^F under u exceeds 0.01 bit in both directions, k ≤ 24. This reproduces all ten '
      f'counts ({ints(c01)} and {ints(c1)}). Threshold and horizon are those of the self-image study (its Table 6: "largest e with world '
      f'image > 0.01 bit"); that they are meant here is the inference. The threshold is narrowly fixed: only thresholds from '
      f'{lz("ten counts", "F under u, k <= 24")} give all ten counts. The horizon is not: every limit from '
      f'{lz("ten counts", "F under u, threshold")} gives them. Other measures do not: with G instead of F the counts at ε = 0.01 would be '
      f'{ints(cnt("G instead of F (rest held fixed)", 2, 0.01))}, with both images at one common horizon '
      f'{lz("ten counts", "under u, 0.01 bit, k <= 24: both").split(";")[0]}, under π⊗ {ints(cnt("reference pm3 (product of the marginals)", 2, 0.01))}; '
      f'with the threshold 0.005 bit {ints(cnt("threshold 0.005 bit", 2, 0.01))}, with 0.02 bit {ints(cnt("threshold 0.02 bit", 2, 0.01))}.')
    w(f'  2. "The product of the marginals of π" is the product of three marginals, π_B1 ⊗ π_B2 ⊗ π_R; this is also the product reference '
      f'of the theory (Definition 3). The kink 0.704 alone does not decide it: it results as well if the mutual image is measured by '
      f'G or at one common horizon, and under π_B ⊗ π_E if the image is measured by G; the single-cell marginals give '
      f'{float(lz("kink 0.704 from d = 2 on", "reference pc, mutual image by F:").split(", ")[2]):.4f}, which rounds to 0.703. With '
      f'π_B ⊗ π_E and F, the weighting of the self-image study, the kink would stay at '
      f'{Z[(Z.rule == 50) & (Z.n == 12) & np.isclose(Z.eps, 0.01) & (Z.m == 2) & (Z.ref == "pm2") & (Z.g == 1)].e.iloc[0]:.3f} for every gap. '
      f'What decides is the 0.661 bit of rule 7: it results only with F under π⊗ at d = 0 (with G '
      f'{float(r7alt["reference pm3, mutual image by G: d = 0, 1, 2, 3"].split(", ")[0]):.3f} bit; with F under u '
      f'{float(r7alt["reference u, mutual image by F: d = 0, 1, 2, 3"].split(", ")[0]):.3f}, under the single-cell marginals '
      f'{float(r7alt["reference pc, mutual image by F: d = 0, 1, 2, 3"].split(", ")[0]):.3f}, under π_B ⊗ π_E '
      f'{float(r7alt["reference pm2, mutual image by F: d = 0, 1, 2, 3"].split(", ")[0]):.3f}, with π as weights '
      f'{float(r7alt["reference pi, mutual image by F: d = 0, 1, 2, 3"].split(", ")[0]):.3f} bit).')
    w(f'  3. The three numbers on the two-phase rules belong to the gap d = 1 on 12 cells with m = 2. The 0.643 bit fix this: no other '
      f'ring, block size or gap gives them. The 0.0023 bit alone would not: at d = 1 they result for all four classes also on {" and ".join(full_rings)} '
      f'cells, and for the classes {" and ".join(part_classes[0].split())} on {", ".join(part_rings[:-1])} and {part_rings[-1]} cells.')
    w(f'  4. The 2.709 bit belong to m = 3 and ε = 0.001, although the section announces m = 2 and ε = 0.01 as the default; with two cells '
      f'G cannot exceed 2 bit. They are the largest G among the arrangements in which F is zero at all horizons, which is how the '
      f'section\'s sentence reads; the largest G at a single horizon with F_k = 0 would be {gh_all.maxG:.3f} bit. No other reading that '
      f'gives 2.709 was found.')
    w('  5. "24 wall classes" are the 24 almost equicontinuous classes (K2), the classes in which privacy without noise depends on the '
      'state at d ≥ 3; the count 23 belongs to d = 3 and d = 4 with m = 2 on 12 cells. This is weakly fixed: 23 results also if one '
      'direction suffices or if the mean of the two directions is taken, and at d = 3 on 10 and 11 cells.')
    w(f'  6. For rule 7, the self-share is taken under π, the mutual image under the product of the marginals, at d = 0. No other reading '
      f'that gives 0.661 was found (other gaps: '
      f'{", ".join(f"{float(v):.3f}" for v in r7alt["reference pm3, mutual image by F: d = 0, 1, 2, 3"].split(", ")[1:])} bit).')
    w()

    # ------------------------------------------------------------------ 2 method
    w('## 2. Method and checks')
    w()
    slow = PL[PL.n == 12]
    w(f'- **Stationary distribution:** `pi_gth.c`, written anew with the method of the two earlier studies: reduction to the chain of the '
      f'images A_t = F(X_t) on the image of F, Q(a, b) = Σ_(x: F(x) = b) N(a, x), Grassmann–Taksar–Heyman elimination without '
      f'subtractions, then π = μN by the fast Kronecker application. The noise matrix N is never formed; Q has the size of the image of F '
      f'(on 12 cells between {int(slow[slow.image > 1].image.min())} and {int(slow[slow.image < 4096].image.max())} states where F is not '
      f'bijective; bijective F gives the uniform π). {len(PL):,} solutions, residual ‖πP − π‖₁ at most {PL.residual_L1.max():.2e}, recomputed '
      f'by `wechsel` on every run; all solutions for 12 cells together took {slow.seconds.sum() / 60:.0f} minutes.')
    w('- **Profiles:** `wechsel.c`. Backward recursion g_k(x, ·) = P(B1_(t+k) = · | X_t = x) via g_k(x, ·) = (N g_(k−1))(F(x), ·), with N '
      'applied as a Kronecker product, one two-point mixing per cell; the arrays have 2^n × 2^m entries. For every gap, reference and '
      'horizon the joint tables of (B1_(t+k), B1_t, B2_t) and of (B1_(t+k), B1_t, R_t) are accumulated from g_k and the weights, and F, G, '
      'Self, Rec and the image of the rest follow from them; G is summed term by term in the Kullback–Leibler form. One run for 12 cells, '
      'one ε, both block sizes, nine or seven gaps, five references and 25 horizons takes about half a second.')
    w('- **Unconditional image** *[added after verification, finding 2]*: `unbedingt.c`. The same recursion; from the joint table of '
      '(B1_(t+k), B1_t, B2_t) it computes U_k = I(B1_(t+k); B2_t) under u, π and π⊗ and, for comparison, F_k once more. `sweep_unbedingt.py` '
      'runs it for all classes, n = 6 to 12, both block sizes and k ≤ 24 (about half a minute in all).')
    w('- **Exact zero tests:** `exakt.c`. The same recursion in integer arithmetic. *Mode A (rigorous, ε = 1/4):* the numerators '
      '4^(nk)·g_k(x, c) are integers below 2^576; they are carried modulo ten primes below 2^62 whose product exceeds 2^619, so that two '
      'numerators, or two sums of numerators over the rest, are equal as integers if and only if they agree modulo all ten primes '
      '(Chinese remainder theorem). G_k = 0 is tested as equality of g_k for all contents of B2 with B1 and rest fixed, F_k = 0 under u as '
      'equality of the sums over the rest. *Mode B (identity in ε, randomised):* the same recursion in the field of 2^61 − 1 elements '
      'with ε replaced by two pseudo-random residues; a polynomial in ε of degree at most 288 that is not zero vanishes at both with '
      'probability below 2·10⁻³². The two modes agree in all cases.')
    w('- **Privacy without noise:** `privat.c`. The classes of states with the same trajectory of B1 for all times are computed by '
      'partition refinement (c_0(x) = x_B1, c_(j+1)(x) = (c_j(x), c_j(F(x))) until the number of classes is stable); B2 is private in '
      '(b1, r) if the 2^m states with the contents of B2 lie in one class. `waende.py` repeats this in numpy and compares with the wall '
      'words proved in the boundary-criterion study.')
    w('- **Larger rings:** for 14 and 16 cells `wechsel` runs without π and with the reference u only (`sweep_gross.py`), horizons up to 48.')
    w(f'- **Reproducibility:** `build.sh` compiles the five programs, `run_all.sh` runs the whole study in order; every step skips the parts '
      f'that are finished, so an interrupted run is simply started again. `recheck.py` compiles the programs anew from the sources and '
      f'recomputes all profiles for 6 to 12 cells (k ≤ 24 and k ≤ 48), the unconditional image for 6 to 12 cells, the stationary '
      f'distributions and the exact tests for 6 to 10 cells and privacy without noise: {int(RC.files.sum()):,} files, {int(RC.different.sum())} of them different from the stored ones '
      f'(`recheck.csv`). The stored data therefore belong to the last version of the code.')
    w('- **Evaluation:** `analysis.py` (summaries), `checks.py` (Table 1), `tables.py` (the tables of this report as CSV in `tabellen/`), '
      '`make_report.py` (this text).')
    w()
    w('**Table 1.** Checks. "Largest deviation" is an absolute value in bit, for the exact tests the number of disagreements. The row '
      '"for comparison" is not a check.')
    w()
    rows = []
    for _, r in CH.iterrows():
        isx = r.tolerance == 0
        cmp_ = r.check.startswith('For comparison')
        rows.append([r.check.replace('|', '\\|'), r.quantities.replace('|', '\\|'), f'{int(r.cases):,}',
                     (f'{int(r.largest_deviation)}' if isx else (f'{r.largest_deviation:.3f}' if cmp_ else f'{r.largest_deviation:.1e}')),
                     ('0' if isx else ('–' if cmp_ else f'{r.tolerance:.0e}')), ('–' if cmp_ else r.passed)])
    table(['Check', 'Quantities', 'Cases', 'Largest deviation', 'Tolerance', 'Passed'], rows)
    w('Source: `checks.csv`, produced by `code/checks.py` (from `profile/profile_n*.csv`, `exakt_nullen.csv`, `forward_check.csv` and '
      '`lab/experiments/self_image/automata/zusammenfassung.csv` of the repository). The quantities of the self-image study, in its '
      'names: I1 = I(B′; X), Z = inflow and e = self-share under π; I1_u, Z_u, e_u the same under u; Z_ap, e_ap under π_B ⊗ π_E; W_u, '
      'W_pi, W_ap the largest world image over k = 1 to 24 under the three weightings; C = I(B; E), H_B and H_pi under π. Here they are '
      'computed from the two-block profiles (world image = image of the rest plus G). zG, zF: G, F exactly zero.')
    w()
    fz = CH[CH.check.str.startswith('Floating point on exact zeros of G: total')].iloc[0]
    w('The closed form for the additive classes (`additive_closed_form` in `checks.py`): over GF(2), B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ '
      'const ⊕ ξ, where ξ is a sum of independent noise bits; the noise bit added to cell c after the step t + k − j reaches the cells '
      'of B1 given by column c of the j-th power of the rule\'s matrix. The law of ξ follows from its Fourier coefficients '
      'φ(a) = (1 − 2ε)^(number of noise bits whose pattern has odd overlap with a), and under u the law of B1_(t+k) given some of the '
      'three parts is the law of ξ averaged over the span of the columns of the others. This gives Rec, Self, F and G for the classes '
      '0, 15, 51, 60, 90, 105, 150, 170 and 204 at every ring, block size, gap, horizon and ε without the recursion of `wechsel.c`.')
    w()
    w(f'The other closed formulas: for rule 204, Self_k = Rec_k = m(1 − h(ε_k)) with ε_k = (1 − (1 − 2ε)^k)/2 and no image of anything. For rule '
      f'0 everything is zero for k ≥ 1. For the shifts 170 (x′_i = x_(i+1)) and 15 (x′_i = 1 − x_(i−1)), B1_(t+k) consists of the cells k to '
      f'k + m − 1 (for 15: −k to −k + m − 1) of X_t; the number of these cells that lie in B1, in B2 and in the rest gives Self_k, F_k = G_k '
      f'and the image of the rest, each times (1 − h(ε_k)). On the {int(fz.cases):,} exact zeros of G (three ε each) the floating-point '
      f'total variation is at most {fz.largest_deviation:.1e}. The converse does not hold: at ε = 0.001 there are images that are exactly '
      f'positive and numerically below 10⁻¹² (Section 3.6).')
    w()

    # ------------------------------------------------------------------ 3 results
    w('## 3. Results')
    w()
    w('The seven subsections follow the seven paragraphs of the section. Unless stated otherwise the numbers are for 12 cells, m = 2 and '
      'ε = 0.01, as in the section.')
    w()
    # ---- 3.1
    w('### 3.1 Near blocks see each other')
    w()
    adj = CH[CH.check.str.startswith('Adjacent')].iloc[0]
    w('**Closed form.** Let the blocks be adjacent (d = 0), d′ ≥ 1, m ≥ 2 and the reference u. Then for every ε')
    w()
    w('    F_1(2→1) = G_1(2→1) = λ_r (1 − h(ε)),        F_1(1→2) = G_1(1→2) = λ_l (1 − h(ε)).')
    w()
    w('*Proof.* Under u all cells are independent and uniform. Given B1 = b, the cell m − 1 of B1 becomes f(b_(m−2), b_(m−1), s) ⊕ η, '
      'where s is the leftmost cell of B2; the cell 0 becomes f(x_(n−1), b_0, b_1) ⊕ η′ with x_(n−1) in the rest, and the cells in between '
      'depend on b alone. Given b the parts are independent of each other, and only the cell m − 1 depends on B2. If f(b_(m−2), b_(m−1), 0) '
      '≠ f(b_(m−2), b_(m−1), 1), this cell is a copy or a negation of the uniform bit s through a binary symmetric channel and carries '
      '1 − h(ε) bit about it; otherwise it carries nothing. The pair (b_(m−2), b_(m−1)) is uniform, so the mean is λ_r(1 − h(ε)). Holding '
      'the rest fixed changes nothing: x_(n−1) enters only the cell 0, which is independent of B2 given b. The other direction is the '
      'mirror image. ∎')
    w()
    w(f'With a gap on both sides (d ≥ 1) the image after one step is zero. If there is no rest (n = 2m, here only m = 3 on 6 cells), '
      f'both neighbours of B1 belong to B2 and the image is (λ_l + λ_r)(1 − h(ε)) in both directions. Checked in all {int(adj.cases):,} '
      f'cases (88 classes, all n, m, ε and gaps): largest deviation {adj.largest_deviation:.1e} bit. This is the closed form of the inflow '
      f'of the self-image study, Z_u = (λ_l + λ_r)(1 − h(ε)), split into its two edges.')
    w()
    w('**Table 2.** The 88 classes by the pair of shares {λ_l, λ_r} (a class contains a rule and its mirror image, so the pair is '
      'unordered), and the image of adjacent blocks after one step in the two directions.')
    w()
    rows = []
    for _, r in t02.iterrows():
        kind = 'sealed' if r.lam_max == 0 else ('one-sided' if r.lam_min == 0 else 'two-sided')
        rows.append([f'{r.lam_min:g}', f'{r.lam_max:g}', kind, int(r.classes), f3(r['image_min_eps0.01']), f3(r['image_max_eps0.01']),
                     f3(r['image_min_eps0.001']), f3(r['image_min_eps0.1']),
                     r.rule if r.classes <= 12 else ' '.join(r.rule.split()[:10]) + ' …'])
    table(['smaller λ', 'larger λ', 'kind', 'Number', 'smaller image, ε = 0.01', 'larger image, ε = 0.01', 'smaller image, ε = 0.001',
           'smaller image, ε = 0.1', 'Classes'], rows)
    w('Source: `tabellen/t02_benachbart.csv`, produced by `code/tables.py` (λ from the rule table; the images are checked against the '
      'profiles in Table 1).')
    w()
    w(f'All {len(two)} two-sided classes therefore carry a mutual image after one step. The smallest value per direction belongs to '
      f'λ = 1/4: {0.25 * h01:.3f} bit at ε = 0.01 ({0.25 * (1 - c.h2(0.001)):.3f} bit at ε = 0.001, {0.25 * (1 - c.h2(0.1)):.3f} bit at ε = 0.1).')
    w()
    w('**With the gap it becomes rarer.** A class carries a mutual image at gap d if W^F under u exceeds 0.01 bit in both directions. '
      'Table 3 shows the number of classes.')
    w()
    w('**Table 3.** Number of classes (of 88) that carry a mutual image, by gap. First block: the definition of the section. Second '
      'block: what changes if one choice is varied (12 cells, m = 2). Third block: other rings (m = 2; on 8 to 11 cells fewer gaps exist). Fourth '
      'block: only horizons k ≤ d′, at which the image cannot have come the other way round the ring.')
    w()
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            v = cnt(DOC, m, eps)
            rows.append([f'section: F under u, > 0.01 bit, k ≤ 24', 12, m, f'{eps:g}'] + [('–' if np.isnan(x) else int(x)) for x in v])
    for var, lab in (('threshold 0.005 bit', 'threshold 0.005 bit'), ('threshold 0.02 bit', 'threshold 0.02 bit'),
                     ('G instead of F (rest held fixed)', 'G instead of F'), ('horizon k <= 12', 'horizon k ≤ 12'),
                     ('horizon k <= 48', 'horizon k ≤ 48'), ('reference pm3 (product of the marginals)', 'reference π⊗ instead of u')):
        for eps in ((0.001, 0.01, 0.1) if 'horizon k <= 48' in var else (0.01, 0.1)):
            v = cnt(var, 2, eps)
            rows.append([lab, 12, 2, f'{eps:g}'] + [int(x) for x in v])
    for nn in (8, 9, 10, 11, 14, 16):
        for kk in ((24,) if nn < 12 else (24, 48)):
            for eps in (0.01, 0.1):
                q = t03[(t03.variant == f'ring of {nn} cells, k <= {kk}') & (t03.m == 2) & np.isclose(t03.eps, eps)]
                if len(q):
                    v = [q.iloc[0][f'd{i}'] for i in range(5)]
                    rows.append([f'section\'s definition, k ≤ {kk}', nn, 2, f'{eps:g}'] + [('–' if np.isnan(x) else int(x)) for x in v])
    for nn in (12, 14, 16):
        for eps in c.EPS:
            rows.append(['through the gap alone: horizons k ≤ d′', nn, 2, f'{eps:g}'] + [int(x) for x in c_gap(nn, eps)])
    table(['Definition', 'n', 'm', 'ε', 'd = 0', 'd = 1', 'd = 2', 'd = 3', 'd = 4'], rows)
    w('Source: `tabellen/t03_klassenzahlen.csv` (all variants, also m = 3 and ε = 0.001) and `tabellen/t03b_durch_die_luecke.csv` '
      '(through the gap alone: mutual, one-way, none, and the classes counted in addition), produced by `code/tables.py` from '
      '`profile/profile_n*.csv`, `profile/profile_k48_n12.csv` and `profile/profile_u_n14.csv`, `profile/profile_u_n16.csv`.')
    w()
    a01 = A[(A.n == 12) & (A.m == 2) & np.isclose(A.eps, 0.01) & (A.ref == 'u')]
    d0 = a01[a01.d == 0]
    extra0 = sorted(d0[(d0.mutF > 0.01) & (d0.kind == 'one-sided')].rule.tolist())
    notd0 = sorted(d0[(d0.mutF <= 0.01)].rule.tolist())
    P48 = pd.read_csv(os.path.join(c.PROF, 'profile_k48_n12.csv'))
    P48 = P48[(P48.ref == 'u') & (P48.m == 2) & np.isclose(P48.eps, 0.01) & (P48.k >= 1)]
    gain = {}
    for d in range(5):
        a24 = np.minimum(P48[(P48.g == d) & (P48.k <= 24)].groupby('rule').F.max(), P48[(P48.g == 8 - d) & (P48.k <= 24)].groupby('rule').F.max())
        a48 = np.minimum(P48[P48.g == d].groupby('rule').F.max(), P48[P48.g == 8 - d].groupby('rule').F.max())
        gain[d] = sorted(a24.index[(a24 <= 0.01) & (a48 > 0.01)].tolist())
        pre = np.minimum(P48[(P48.g == d) & (P48.k <= 8 - d)].groupby('rule').F.max(), P48[(P48.g == 8 - d) & (P48.k <= 8 - d)].groupby('rule').F.max())
        gain[('pre', d)] = int(((a24 > 0.01) & (pre <= 0.01)).sum())
    edge = Z[(Z.n == 12) & (Z.m == 2) & (Z.ref == 'u') & np.isclose(Z.eps, 0.01)]
    w(f'- **The section\'s ten counts are reproduced:** {ints(c01)} at ε = 0.01 and {ints(c1)} at ε = 0.1. At ε = 0.001 they are {ints(c001)}; '
      f'for blocks of 3 cells {ints(cnt(DOC, 3, 0.01))} at ε = 0.01 (d = 0 to 3; d = 3 is the symmetric position there).')
    w(f'- **Which classes.** At d = 0 these are the {len(two)} two-sided classes and the one-sided classes {ints(extra0)}, whose image against '
      f'the flow arrives the long way round the ring (3.3); missing are {ints(notd0)}. Table 4 lists every class.')
    w(f'- **Why d = 4 has more classes than d = 3.** On 12 cells with m = 2, d = 4 is the symmetric position with gaps of 4 and 4 cells; '
      f'd = 3 has gaps of 3 and 5. A class that passes information in one direction only needs the long gap for the second image.')
    g12, g14, g16 = c_gap(12, 0.01), c_gap(14, 0.01), c_gap(16, 0.01)
    tb = T('t03b_durch_die_luecke.csv')
    tb = tb[(tb.n == 16) & (tb.m == 2) & np.isclose(tb.eps, 0.01)].set_index('d')
    LATE = 'of_these_second_image_only_after_ring_closes_n12'
    w(f'- **Ring.** On a ring the second image can come the other way round. At horizons k ≤ d′ this is excluded: an image then came '
      f'through the gap between the blocks alone. Counted in this way (fourth block of Table 3), {ints(g12)} classes carry a mutual image on '
      f'12 cells, {ints(g14)} on 14 cells and {ints(g16)} on 16 cells at ε = 0.01; the counts on 14 and 16 cells agree although the '
      f'horizons differ by two steps. At d = 0 these are exactly the {len(two)} two-sided classes. The section\'s definition counts '
      f'{int(c01[1] - g16[1])}, {int(c01[2] - g16[2])}, {int(c01[3] - g16[3])} and {int(c01[4] - g16[4])} classes more at d = 1 to 4. In '
      f'{"every one" if all(int(tb.loc[d, LATE]) == int(c01[d] - g16[d]) for d in range(0, 5)) else "most"} of them the weaker of the two '
      f'images exceeds 0.01 bit on 12 cells only at horizons k > d′, at which it can have come round the ring. On 16 cells, '
      f'{int(tb.loc[1, "of_these_one_way"])}, {int(tb.loc[2, "of_these_one_way"])}, {int(tb.loc[3, "of_these_one_way"])} and '
      f'{int(tb.loc[4, "of_these_one_way"])} of them have an image through the gap in one direction only (k ≤ d′) and the others in '
      f'neither: one block sees the other through the gap, the other only at horizons that allow the way round the ring, as for the '
      f'four one-sided classes at d = 0. Through the gap alone, {ints(tb.one_way.tolist())} classes are one-way in this sense at d = 0 to 4 '
      f'and {ints(tb.none.tolist())} carry no image in either direction. With the section\'s definition the counts on 16 cells are {ints(c_n(16, 0.01))} at ε = 0.01 and {ints(c_n(16, 0.1))} at '
      f'ε = 0.1 (third block); a ring of 16 cells still closes within 24 steps. "It becomes rarer with the gap" holds more sharply '
      f'without the ring: {ints(g16)} instead of {ints(c01)}.')
    late24 = edge[(edge.kF == 24) & (edge.WF > 1e-13)]
    noise24 = edge[(edge.kF == 24) & (edge.WF <= 1e-13)]
    w(f'- **Horizon.** The images of some classes grow slowly: in {len(late24)} of the {len(edge)} pairs (class, gap) the '
      f'maximum of F_k lies at the last horizon k = 24 *[after verification, finding 7: the first version counted '
      f'{len(late24) + len(noise24)}; {"one pair" if len(noise24) == 1 else str(len(noise24)) + " pairs"}, class '
      f'{ints(noise24.rule.tolist())} at g = {ints(noise24.g.tolist())}, has values of {noise24.WF.max():.0e} bit, which is rounding]*. With k ≤ 48 the counts at ε = 0.01 are {ints(c48)}: at d = 2 the two-phase rules '
      f'{ints(gain[2])} cross 0.01 bit, at d = 3 the classes {ints(gain[3])}. At ε = 0.001 and 0.1 nothing changes.')
    near = t03c[(t03c.m == 2) & np.isclose(t03c.eps, 0.01)]
    n_in, n_out = near[near.counted == 1].iloc[0], near[near.counted == 0].iloc[0]
    near1 = t03c[(t03c.m == 2) & np.isclose(t03c.eps, 0.1)].iloc[0]
    w(f'- **Threshold.** The counts move with the threshold as Table 3 shows; the threshold 0.01 bit is the one of the self-image study. '
      f'Closest to it at ε = 0.01 are rule {int(n_in.rule)} at d = {int(n_in.d)} with {n_in.mutF:.5f} bit (counted) and rule '
      f'{int(n_out.rule)} at d = {int(n_out.d)} with {n_out.mutF:.5f} bit (not counted); at ε = 0.1 rule {int(near1.rule)} at d = '
      f'{int(near1.d)} with {near1.mutF:.5f} bit ({"counted" if near1.counted else "not counted"}). The smallest distance to the threshold, '
      f'{t03c[t03c.m == 2].distance.min():.1e} bit, is far above the rounding error, so the counts are numerically safe; a threshold '
      f'moved by a few per cent changes single counts (`tabellen/t03c_schwellennah.csv`).')
    w()
    w('**Table 4.** All 88 classes on 12 cells, m = 2, ε = 0.01, reference u: mutual image min(W^F(2→1), W^F(1→2)) and the same with the '
      'rest held fixed, by gap. Kind: S sealed, 1 one-sided, 2 two-sided; K1, K2 wall classes, K3, K4 without walls.')
    w()
    rows = []
    for _, r in t04.iterrows():
        kd = {'sealed': 'S', 'one-sided': '1', 'two-sided': '2'}[r.kind]
        rows.append([int(r.rule), f'{kd}, {r.lit}', f'{r.lam_l:g}', f'{r.lam_r:g}'] + [f3(r[f'mutF_d{d}']) for d in range(5)]
                    + [f3(r[f'mutG_d{d}']) for d in range(5)])
    table(['Class', 'Kind', 'λ_l', 'λ_r', 'F: d = 0', 'd = 1', 'd = 2', 'd = 3', 'd = 4', 'G: d = 0', 'd = 1', 'd = 2', 'd = 3', 'd = 4'], rows)
    w('Source: `tabellen/t04_klassen_n12_m2.csv` (with both directions separately; `t04_klassen_n12_m3.csv` for m = 3), produced by '
      '`code/tables.py` from `anordnungen.csv`.')
    w()

    # ---- 3.2
    w('### 3.2 It never becomes lossless')
    w()
    cap = CH[CH.check.str.startswith('Capacity')].iloc[0]
    own = CH[CH.check.str.startswith('Own memory')].iloc[0]
    w('**Bound.** For every reference, every arrangement and every horizon k ≥ 1')
    w()
    w('    Self_k + F_k ≤ Rec_k ≤ m (1 − h(ε)),        Self_k + G_k ≤ Rec_k,        F_k ≤ G_k (product references).')
    w()
    w('*Proof.* B1_(t+k) = Y ⊕ η, where η is the noise of the last step on the m cells of B1 and is independent of X_t and of Y. Hence '
      'H(B1_(t+k) | X_t) ≥ H(η) = m·h(ε) and Rec_k = H(B1_(t+k)) − H(B1_(t+k) | X_t) ≤ m − m·h(ε). Self_k + F_k = I(B1_(t+k); B1_t, B2_t) ≤ '
      'Rec_k, and Rec_k = Self_k + I(B1_(t+k); R_t | B1_t) + G_k by the chain rule. ∎')
    w()
    bb = t05b.set_index(['ref', 'quantity'])
    w(f'In the data the largest excess over the bound is {cap.largest_deviation:.1e} bit and that of Self + F or Self + G over Rec '
      f'{own.largest_deviation:.1e} bit ({int(cap.cases):,} values each), that is, rounding. The bound is attained: '
      f'(Self_k + F_k)/(m(1 − h(ε))) reaches {bb.loc[("u", "(Self + F) / m(1-h(eps))"), "largest"]:.4f}.')
    w()
    w(f'**The image stays below the entropy of the other block.** F_k and G_k are at most min(H(B2), m(1 − h(ε))), and with noise '
      f'strictly less than H(B2), because every content of B1_(t+k) has positive probability from every start. Under u the largest share '
      f'F_k/H(B2) over all classes, rings, block sizes, gaps and horizons is {bb.loc[("u", "F / H(B2)"), "largest"]:.4f} (rule '
      f'{int(bb.loc[("u", "F / H(B2)"), "rule"])}, ε = {bb.loc[("u", "F / H(B2)"), "eps"]:g}, m = {int(bb.loc[("u", "F / H(B2)"), "m"])}, adjacent blocks, '
      f'k = {int(bb.loc[("u", "F / H(B2)"), "k"])}: a shift has moved the whole neighbouring block in, 1 − h(ε_2)); under the product of the '
      f'marginals the largest share is the same ({bb.loc[("pm3", "F / H(B2)"), "largest"]:.4f}), because π is uniform for the shifts. This is a '
      f'one-way image; the other block holds nothing of the first at that horizon.')
    w()
    w('**Shifts in symmetric position.** For rule 170, B1_(t+k) consists of the cells k to k + m − 1 of X_t, each passed through k steps '
      'of noise. If the two gaps are equal, n = 2(m + d), then at k = m + d = n/2 the block B1 holds exactly the earlier content of B2 and '
      'B2 that of B1: F_k = G_k = m(1 − h(ε_(n/2))) in both directions and Self_k = 0. Rule 15 does the same with a complement.')
    w()
    w(f'- 6 cells, ε = 0.001, m = 2, d = 1, k = {int(sh6.k_sim)}: {sh6.simF:.4f} bit in each direction, {sh6.simF / 2:.4f} of the block; own memory '
      f'{abs(sh6.self_sim):.0e} bit. The same share for m = 3, d = 0.')
    w(f'- 12 cells, ε = 0.01, m = 2, d = 4, k = {int(sh12.k_sim)}: {sh12.simF:.4f} bit in each direction, {sh12.simF / 2:.4f} of the block; own memory '
      f'{abs(sh12.self_sim):.0e} bit.')
    w()
    w('**Table 5.** The class that comes closest to a lossless mutual image, per ring and ε, over all classes, m = 2 and 3 and all gaps '
      '(reference u). "Same horizon": max over k of min(F_k(2→1), F_k(1→2)), divided by m. "Own horizons": min(W^F(2→1), W^F(1→2))/m. '
      'Formula: 1 − h(ε_(n/2)) for a shift in symmetric position (even n).')
    w()
    rows = []
    for _, r in t05.iterrows():
        rows.append([int(r.n), f'{r.eps:g}', f3(r.best_same_horizon, 4), r.classes, r.arrangements, int(r.k), f3(r.shift_symmetric_formula, 4),
                     f3(r.best_separate_horizons, 4), r.classes_separate])
    table(['n', 'ε', 'Same horizon', 'Classes', 'Arrangement', 'k', 'Formula', 'Own horizons', 'Classes'], rows)
    w('Source: `tabellen/t05_am_naechsten.csv`, produced by `code/tables.py` from `anordnungen.csv`.')
    w()
    w(f'- **Even rings, ε = 0.001 and 0.01:** the shifts 15 and 170 in symmetric position are the closest in all eight cases, measured by F, with exactly '
      f'the value of the formula. The section\'s two numbers are the entries for 6 cells at ε = 0.001 and 12 cells at ε = 0.01.')
    w(f'- **ε = 0.1:** the shifts are not the closest. On 12 cells a shift in symmetric position keeps '
      f'{1 - c.h2(c.eps_k(0.1, 6)):.3f} of the block after its 6 steps; the XOR rules 90, 105 and 150 with adjacent blocks hold '
      f'{t5.loc[(12, 0.1), "best_same_horizon"]:.3f} of it after one step (λ_l = λ_r = 1: one of the two cells is a noisy copy of a cell of '
      f'the other block). The section\'s sentence "the closest are the shifts in symmetric position" needs the restriction to small noise.')
    w('- **Odd rings** have no symmetric position. At their own horizons the shifts are still the closest; at one common horizon they '
      'reach only two thirds of that, and on 7 cells rule 90 is slightly ahead.')
    w(f'- **With the rest held fixed (G) the shifts are not the closest** *[after the check of the note, Ü1]*. Table 5 compares F only. '
      f'Measured by G in the same way, both directions at the same horizon and divided by m, rule 90 with adjacent blocks is ahead of '
      f'them at ε = 0.001 and 0.01 on every ring of 7 to 12 cells; on 6 cells it ties with them. On 12 cells (m = 2, '
      f'k = {int(g01.k_simG)}) it holds {g001.shareG:.4f} and {g01.shareG:.4f} of the block, against {s001.shareG:.4f} and '
      f'{s01.shareG:.4f} for the shifts, for which G = F. After two steps each cell of B1 is there the sum of a cell of B2 and a cell of '
      f'the rest: with the rest known it is a noisy copy of the cell of B2, with the rest averaged out a fair coin (3.5). At ε = 0.1 the '
      f'rules of Table 5 lead in G as well.')
    w('- **At that horizon neither block knows anything about itself.** For the shifts this is exact: Self_k = 0 when no cell of B1_(t+k) '
      'comes from B1. The bound would allow own memory up to m(h(ε_(n/2)) − h(ε)); it is the dynamics that has moved the content away.')
    w()
    uA = pd.read_csv(os.path.join(OUT, 'unbedingt_anordnungen.csv'))
    xo12 = t05d[(t05d.n == 12) & t05d.rule.isin([90, 105, 150])]
    xoall = t05d[t05d.rule.isin([90, 105, 150])].groupby('rule')[['arrangements', 'U_zero_at_every_horizon']].sum()
    chU = CH[CH.check.str.startswith('Unconditional image')]
    u12_1, u12_01, u12_001 = uc('u', 12, 0.1), uc('u', 12, 0.01), uc('u', 12, 0.001)
    p12_1, p12_01, p12_001 = uc('pi', 12, 0.1), uc('pi', 12, 0.01), uc('pi', 12, 0.001)
    w(f'**Which measure: with or without the block\'s own earlier state** *[after verification, finding 2]*. Table 5 measures closeness '
      f'by F_k = I(B1_(t+k); B2_t | B1_t). F_k = H(B2) means H(B2_t | B1_(t+k), B1_t) = 0: the other block can be read off the later '
      f'state of B1 together with its earlier state. The theory calls an image lossless if the later state alone suffices, '
      f'H(B2_t | B1_(t+k)) = 0 (Definition 1 of {THEO}). The measure that belongs to it is the unconditional image '
      f'U_k = I(B1_(t+k); B2_t) = H(B2) − H(B2_t | B1_(t+k)). Under a product reference U_k ≤ F_k, because B2_t and B1_t are independent, '
      f'and the inequality can be strict in the extreme: for a′ = a ⊕ b, F = 1 bit and U = 0. U was computed anew for all classes, '
      f'rings, block sizes, gaps and horizons (`unbedingt.c`) under u, under π⊗ and under π, and checked in '
      f'{len(chU)} ways (Table 1).')
    w()
    w('**Table 5a.** As Table 5, with the unconditional image U_k in place of F_k, divided by H(B2) under the reference: the class '
      'that comes closest to a lossless mutual image in the sense of Definition 1 of the theory, per ring and ε, over all classes, m = 2 '
      'and 3 and all gaps. Reference u: under intervention, the blocks and the rest set independently and uniformly. Reference π: the '
      'stationary process, in which correlation counts as image; "at k = 0" is the share that the two blocks hold of each other at '
      'the same time, I(B1; B2)/H(B2), for the arrangement in the column before. "Shifts": the best value of the classes 15/170.')
    w()
    rows = []
    for ref in ('u', 'pi'):
        for _, r in t05c[(t05c.scope == 'm = 2 and 3') & (t05c.ref == ref)].sort_values(['n', 'eps']).iterrows():
            rows.append(['u' if ref == 'u' else 'π', int(r.n), f'{r.eps:g}', f3(r.best_same_horizon, 4), r.classes, r.arrangements, int(r.k),
                         (f3(abs(r.share_at_k0), 4) if ref == 'pi' else '–'), f3(r.best_separate_horizons, 4), r.classes_separate,
                         f3(r.shifts_same_horizon, 4)])
    table(['Reference', 'n', 'ε', 'Same horizon', 'Classes', 'Arrangement', 'k', 'at k = 0', 'Own horizons', 'Classes', 'Shifts, same horizon'], rows)
    w('Source: `tabellen/t05c_am_naechsten_unbedingt.csv` (also m = 2 alone and the reference π⊗), produced by `code/tables.py` from '
      '`unbedingt_anordnungen.csv` (`code/analysis.py`, from `profile/unbedingt_n*.csv`).')
    w()
    w(f'- **Under intervention (u), ε = 0.001 and 0.01:** the shifts are the closest on every ring, with the same values as in Table 5 on '
      f'the even rings. For a shift B1_(t+k) consists of earlier cells of the ring and does not depend on B1_t beyond them, so that '
      f'U = F. The section\'s 0.971 and 0.684 hold in both readings.')
    w(f'- **The XOR rules hold nothing without the block\'s own earlier state.** On 12 cells the unconditional image of the rules 90, '
      f'105 and 150 under u is exactly zero at every horizon in all {int(xo12.arrangements.sum())} arrangements '
      f'({int(xo12.U_zero_at_every_horizon.sum())} of {int(xo12.arrangements.sum())}; criterion below), also for adjacent blocks, where '
      f'F_1 = {1 - c.h2(0.1):.3f} bit at ε = 0.1: the cell of B1 next to B2 becomes the sum of a cell of B2 and of cells of B1, and without '
      f'these cells of B1 the sum is a fair coin. Their place in Table 5 at ε = 0.1 is therefore a property of the conditional measure. '
      f'On the smaller rings they do hold an unconditional image in some arrangements (rule 90: '
      f'{int(xoall.loc[90, "arrangements"] - xoall.loc[90, "U_zero_at_every_horizon"])} of {int(xoall.loc[90, "arrangements"])}; rules 105 and '
      f'150: {int(xoall.loc[105, "arrangements"] - xoall.loc[105, "U_zero_at_every_horizon"])} of {int(xoall.loc[105, "arrangements"])} each; '
      f'`tabellen/t05d_additiv_unbedingt.csv`).')
    w(f'- **Under intervention (u), ε = 0.1:** on 6 to 10 cells the shifts are still the closest; on 11 and 12 cells the classes '
      f'{u12_1.classes} with adjacent blocks are, with {u12_1.best_same_horizon:.4f} of the block at k = {int(u12_1.k)}, against '
      f'{u12_1.shifts_same_horizon:.4f} for the shifts ({uc("u", 12, 0.1, "m = 2").shifts_same_horizon:.4f} with m = 2). The restriction '
      f'"small noise only" for the section\'s sentence holds in both readings on 12 cells; which classes take the place of the shifts '
      f'depends on the reading.')
    w(f'- **In the stationary process (π)** the ranking is different, because there correlation counts: the loss of Definition 1 is '
      f'stated under π, and under π the blocks of a nearly periodic world know each other without any flow. On 12 cells rule '
      f'{p12_001.classes} at d = 4 and k = {int(p12_001.k)} reaches {p12_001.best_same_horizon:.4f} (ε = 0.001) and '
      f'{p12_01.best_same_horizon:.4f} (ε = 0.01) of the block, against {p12_001.shifts_same_horizon:.4f} and '
      f'{p12_01.shifts_same_horizon:.4f} for the shifts; {p12_001.share_at_k0:.3f} and {p12_01.share_at_k0:.3f} of the block are already '
      f'there at the same time (k = 0). This is the observed image, not an image under intervention: under u the same arrangement of '
      f'rule 7 reaches {float(uA[(uA.rule == 7) & (uA.n == 12) & (uA.m == 2) & (uA.d == 4) & (uA.ref == "u") & np.isclose(uA.eps, 0.001)].simU.iloc[0]) / 2:.3f} '
      f'and {float(uA[(uA.rule == 7) & (uA.n == 12) & (uA.m == 2) & (uA.d == 4) & (uA.ref == "u") & np.isclose(uA.eps, 0.01)].simU.iloc[0]) / 2:.3f}. '
      f'"The shifts come closest" is a statement about images under intervention. This item goes beyond the verifier\'s finding and '
      f'has not been seen by the verifier.')
    w()
    w('*Criterion for the additive classes.* With B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ const ⊕ ξ as in 3.5 and the reference u, the law of '
      'B1_(t+k) given b2 is the law of ξ averaged over im A_1 + im A_R and shifted by A_2·b2; by the Fourier argument of 3.5 it '
      'determines A_2·b2 modulo im A_1 + im A_R. Hence U_k = 0 ⇔ im A_2 ⊆ im A_1 + im A_R. The criterion was evaluated over preperiod '
      'and period of the matrix powers, so "every horizon" means every k ≥ 1, and it agrees with the computed values (Table 1).')
    w()

    # ---- 3.3
    w('### 3.3 One-way images')
    w()
    cone = CH[CH.check.str.startswith('Exact: first horizon')].iloc[0]
    w('**Dependency cone.** B1_(t+k) is a function of the noise and of those cells of X_t that lie at most k cells to the left of B1 if f '
      'depends on its left argument, and at most k cells to the right if f depends on its right argument. If f does not depend on the '
      'right neighbour, B1 never depends on cells to its right, except through the ring. Hence for a rule that depends only on the left '
      'neighbour (information moves to the right) the image of a block on the right in the block on the left is exactly zero for k ≤ d′: '
      'the content has to travel the d′ cells of the other gap. With the flow the image is zero for k ≤ d (light cone).')
    w()
    w(f'The exact tests confirm this and show that it is sharp: in all {int(cone.cases):,} cases (88 classes, n = 6 to 12, m = 2 and 3, '
      f'all gaps) the first horizon at which G is not exactly zero is the horizon at which the source block enters the dependency cone, '
      f'k = d + 1 with the flow and k = d′ + 1 against it.')
    w()
    w('**Table 6.** The seven one-sided classes on 12 cells, m = 2, ε = 0.01, reference u. "With the flow": the image of the upstream '
      'block in the downstream block. "Against the flow": the image of the downstream block in the upstream block. First k: first horizon '
      'with G exactly positive (exact test); "never" in a column W^F: F is exactly zero at all horizons 1 to 24.')
    w()
    rows = []
    q6 = t06[(t06.m == 2) & np.isclose(t06.eps, 0.01)]
    for _, r in q6.sort_values(['rule', 'd']).iterrows():
        rows.append([int(r.rule), 'right' if r.flow == 'right' else 'left', int(r.d), int(r.dprime), int(r.first_with),
                     ('never' if r.first_F_with < 0 else f3(r.WF_with)), f3(r.WG_with),
                     int(r.first_against), ('never' if r.first_F_against < 0 else f3(r.WF_against)), f3(r.WG_against)])
    table(['Class', 'Flow', 'd', 'd′', 'With: first k', 'W^F', 'W^G', 'Against: first k', 'W^F', 'W^G'], rows)
    w('Source: `tabellen/t06_einseitig.csv` (also m = 3 and the other ε), produced by `code/tables.py` from `anordnungen.csv` and '
      '`exakt_nullen.csv`.')
    w()
    q12 = q6[q6.rule == 12].set_index('d')
    q136 = q6[q6.rule == 136].set_index('d')
    w('- **Exactly zero against the flow until the ring closes:** first horizon k = d′ + 1 in all seven classes and all gaps, also for '
      'm = 3 and on all rings.')
    w('- **Which side the gap is on decides who sees whom.** In the arrangement (d, d′) the downstream block sees after d + 1 steps, the '
      'upstream block after d′ + 1; in the symmetric position both see at the same time.')
    w(f'- **How much the downstream block sees.** For adjacent blocks at least {min(q6[q6.d == 0].WF_with):.3f} bit in all seven classes '
      f'(closed form). With a gap, k = d + 1 is the first horizon with an exactly positive image with the flow, but the image need not '
      f'be large: class 12 (a wall '
      f'class whose rule satisfies F² = F) has {q12.loc[1, "WF_with"]:.4f} bit at d = 1 and {q12.loc[2, "WF_with"]:.4f} bit at d = 2; class 136 '
      f'has {q136.loc[1, "WF_with"]:.3f}, {q136.loc[2, "WF_with"]:.3f}, {q136.loc[3, "WF_with"]:.3f} and {q136.loc[4, "WF_with"]:.3f} bit at d = 1 to 4.')
    ex170 = t06c[(t06c.rule == 170)].iloc[0]
    ex60 = t06c[(t06c.rule == 60) & (t06c.g == 8)].iloc[0]
    w(f'- **The image with the flow is not permanent in the additive classes** *[after verification, finding 1; the first version said '
      f'"exactly positive from k = d + 1 on" for all seven classes]*. The dependency cone gives the zeros before k = d + 1; it does not '
      f'give positivity afterwards, and positivity does not hold in general. Over all rings, block sizes and gaps there are '
      f'{int(t06b.loc[3, "cases_from_first_horizon_on"]):,} cases (arrangement, horizon) with k ≥ d + 1 per class. In the non-additive '
      f'classes 3, 12, 34 and 136 G and F are exactly positive in all of them. In the shifts 15 and 170 G is exactly zero again in '
      f'{int(t06b.loc[15, "G_zero_later"]):,} of them: the content of the upstream block passes through the downstream block and moves '
      f'on. Rule 170 on 12 cells with m = 2 and d = 1 has an image at k = {ex170.G_positive_at_k.split()[0]} to '
      f'{ex170.G_positive_at_k.split()[2]}, none from k = {int(ex170.G_positive_at_k.split()[2]) + 1} to '
      f'{int(ex170.G_positive_at_k.split()[3]) - 1}, and again at k = {ex170.G_positive_at_k.split()[3]} to {ex170.G_positive_at_k.split()[5]}, '
      f'when the content has gone once round the ring. In class 60 G is exactly zero in {int(t06b.loc[60, "G_zero_later"]):,} of the cases '
      f'and F in {int(t06b.loc[60, "F_zero_later"]):,} (additive cancellation, 3.6): for adjacent blocks on 12 cells F with the flow is '
      f'positive only at k = {", ".join(ex60.F_positive_at_k.split())}. Source: `tabellen/t06b_mit_dem_fluss.csv`, '
      f'`tabellen/t06c_beispiele_mit_dem_fluss.csv` (from `exakt_nullen.csv`).')
    w('- **After the ring has closed** the shifts 15 and 170 and the conveyors 3 and 34 carry a large image against the flow as well; this '
      'is why they are counted at d = 0 in Table 3. Class 60 (x′_i = x_(i−1) ⊕ x_i) is additive: at d = 0 and d = 4 its image against the '
      'flow stays exactly zero with the rest averaged out, at all horizons, while G becomes positive (3.5). At d = 4, the symmetric '
      'position, the two directions are the same arrangement: there, with the rest averaged out, the downstream block sees nothing '
      'either *[after verification, finding 1]*.')
    w()

    # ---- 3.4
    w('### 3.4 Correlation without image')
    w()
    w('**Table 7.** The two-phase rules 23, 77, 178 and 232 on 12 cells, m = 2, ε = 0.01, by gap (on this ring the four classes give the same numbers; on rings '
      'with an odd number of cells 77 and 178 differ from 23 and 232). '
      'I(B1; B2) and I(B1; B2 | R) under π; W^F and W^G under u, under the product of the marginals π⊗ and with π as weights.')
    w()
    rows = []
    for d in range(5):
        r = tp.loc[d]
        rows.append([d, 8 - d, f3(r.I_B1B2, 4), f'{r.I_B1B2_given_R:.5f}', f3(r.WF_u, 4), f3(r.WG_u, 4), f3(r.WF_pm3, 4), f3(r.WG_pm3, 4),
                     f3(r.WF_pi, 4), f3(r.WG_pi, 4)])
    table(['d', 'd′', 'I(B1; B2)', 'I(B1; B2 \\| R)', 'W^F (u)', 'W^G (u)', 'W^F (π⊗)', 'W^G (π⊗)', 'W^F (π)', 'W^G (π)'], rows)
    w('Source: `tabellen/t07_zweiphasen.csv` (also m = 3 and the other ε), produced by `code/tables.py` from `anordnungen.csv`.')
    w()
    p48t = pd.read_csv(os.path.join(c.PROF, 'profile_k48_n12.csv'))
    p48t = p48t[(p48t.rule == 232) & (p48t.m == 2) & np.isclose(p48t.eps, 0.01) & (p48t.k >= 1) & (p48t.g == 1)]
    w(f'- **The section\'s three numbers belong to d = 1:** correlation {tp.loc[1, "I_B1B2"]:.4f} bit, of which '
      f'{tp.loc[1, "I_B1B2_given_R"]:.5f} bit remain given the rest; the images are {tp.loc[1, "WF_u"]:.3f} bit (F) and {tp.loc[1, "WG_u"]:.3f} bit '
      f'(G) under u and {tp.loc[1, "WF_pm3"]:.3f} and {tp.loc[1, "WG_pm3"]:.3f} bit under the product of the marginals, all below 0.11 bit. With '
      f'k ≤ 48 the largest of them is still {max(p48t[p48t.ref.isin(["u", "pm3"])].F.max(), p48t[p48t.ref.isin(["u", "pm3"])].G.max()):.3f} bit; '
      f'F under u grows slowly, from {tp.loc[1, "WF_u"]:.3f} to {p48t[p48t.ref == "u"].F.max():.3f} bit.')
    w(f'- **Adjacent blocks are different:** the image under u is {tp.loc[0, "WF_u"]:.3f} bit after one step (λ_l = λ_r = 1/2), and '
      f'{tp.loc[0, "I_B1B2_given_R"]:.3f} bit of the {tp.loc[0, "I_B1B2"]:.3f} bit of correlation remain given the rest. "Every image below '
      f'0.11 bit" does not hold for d = 0; under the product of the marginals the images are {tp.loc[0, "WF_pm3"]:.3f} and {tp.loc[0, "WG_pm3"]:.3f} bit there.')
    w(f'- **With the gap** the correlation falls slowly, to {tp.loc[4, "I_B1B2"]:.3f} bit at d = 4, while the images and the correlation given '
      f'the rest fall by orders of magnitude. The correlation is a common phase that the rest carries; this is measured under π, and where '
      f'it comes from is not decomposed here either.')
    w('- **With π as weights** (last two columns) F is not an image: B2 and the rest are correlated, and F stays near 0.02 to 0.04 bit at '
      'every gap, also inside the light cone. G with π as weights is the flow in stationary operation and is small.')
    w()
    # ---- 3.5
    w('### 3.5 Encrypted images')
    w()
    encn = E[(E.zF_A == 1) & (E.zG_A == 0)].groupby('rule').size()
    gf = CH[CH.check.str.startswith('Additive classes')].iloc[0]
    lem = CH[CH.check.str.startswith('One-time-pad lemma')].iloc[0]
    lem2 = CH[CH.check.str.startswith('Rules 30, 45, 106, 154')].iloc[0]
    w(f'An image is called encrypted at horizon k if F_k under u is exactly zero while G_k is positive: B1 depends on B2, but only '
      f'together with the rest. In the exact tests this occurs in exactly eight classes: {ints(enc_rules)} '
      f'({", ".join(f"{int(r)}: {int(v):,}" for r, v in encn.items())} cases (ring, block size, gap, horizon) of {n_ex // 88:,} per class).')
    w()
    w('**Additive rules.** Let f(l, c, r) = a_0 ⊕ a_l·l ⊕ a_c·c ⊕ a_r·r. Then B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ const ⊕ ξ over GF(2), '
      'where (A_1 | A_2 | A_R) are the rows of the k-th power of the rule\'s matrix that belong to B1, split by the columns of B1, B2 and '
      'the rest, and ξ is a sum of noise bits independent of X_t. For 0 < ε < 1/2 and the reference u:')
    w()
    w('    G_k = 0  ⇔  A_2 = 0,            F_k = 0  ⇔  im A_2 ⊆ im A_R.')
    w()
    w('*Proof.* The law of v ⊕ ξ has the Fourier coefficients (−1)^(a·v)·φ(a) with φ(a) = E(−1)^(a·ξ), a product of powers of 1 − 2ε, '
      'hence not zero; so the law determines v. With b1 and r fixed, v = A_2·b2 up to a constant: G_k = 0 exactly if A_2·b2 does not depend '
      'on b2. With r uniform, A_R·r is uniform on im A_R, and the law of A_2·b2 ⊕ A_R·r ⊕ ξ has the coefficients (−1)^(a·A_2·b2)·φ(a) for a '
      'orthogonal to im A_R and zero otherwise; it does not depend on b2 exactly if A_2·b2 lies in im A_R for every b2. ∎')
    w()
    w(f'The content of B2 arrives in B1 added to cells of the rest that are uniform and independent: a one-time pad whose key the rest '
      f'holds. The criterion agrees with the exact tests in all {int(gf.cases):,} cases of the nine additive classes.')
    w()
    w('**Permutive rules (one-time-pad lemma).** Let f be left-permutive, f(l, c, r) = l ⊕ φ(c, r), the reference u, m ≤ k and m + 2k ≤ n. '
      'If none of the cells −k, …, −k + m − 1 (mod n) belongs to B2, that is, if k ≤ d′ or k ≥ d′ + 2m for the image of the right block in '
      'the left one, then B1_(t+k) is uniform and independent of (B1_t, B2_t); in particular F_k = 0 and Self_k = 0. For right-permutive '
      'rules the same holds with the cells k, …, k + m − 1, that is, for k ≤ d or k ≥ d + 2m.')
    w()
    w('*Proof.* For 2k + 1 ≤ n, the cell i at time t + k is x_(i−k) ⊕ Ψ_i(x_(i−k+1), …, x_(i+k); noise), where x is the state at time t. '
      'For k = 1 this is the rule with its noise. If it holds for k − 1, then the cell i at time t + k is the cell i − 1 at time t + k − 1, '
      'which is x_(i−k) ⊕ Ψ(x_(i−k+1), …, x_(i+k−2)), plus φ of the cells i and i + 1 at time t + k − 1, which depend on x_(i−k+1), …, '
      'x_(i+k), plus noise. Because m + 2k ≤ n, the cells −k, …, m − 1 + k are distinct. Cell i of B1_(t+k) is p_i ⊕ Ψ_i with the pad '
      'p_i = x_(i−k), and Ψ_i contains, among the pads, only p_j with j > i. Given all other cells and the noise, the map '
      '(p_0, …, p_(m−1)) ↦ B1_(t+k) is therefore a bijection (solve from i = m − 1 downward). Because k ≥ m, no pad lies in B1; if none '
      'lies in B2, the pads are m independent uniform cells of the rest, and B1_(t+k) is uniform whatever the other cells are. ∎')
    w()
    w(f'The lemma gives zeros of F only; G is positive at these horizons as soon as B2 lies in the dependency cone (exact tests). Every '
      f'zero predicted by the lemma is an exact zero ({int(lem.cases):,} cases over all permutive classes), and for the four non-additive '
      f'permutive classes 30, 45, 106 and 154 the lemma accounts for every encrypted case found ({int(lem2.cases)} cases, '
      f'{int(lem2.cases) // 4} per class). The earlier verifier\'s proof for these rules is lost; this lemma takes its place. *[After '
      f'verification:]* the independent verifier went through the proof step by step (induction, distinctness of the cells, '
      f'triangular form, position of the pads) and found it complete and correct; with its own code it found 252 further encrypted '
      f'cases of the four classes on rings of 13 and 14 cells, all of them predicted by the lemma ({VER}, section 4; not recomputed '
      f'here). The lemma is a sufficient condition; that it also accounts for every encrypted case of these four classes remains a '
      f'finding of the computation.')
    w()
    w('**Table 8.** Encrypted images by class, over all 70 arrangements (ring n = 6 to 12, gap) per block size. "All horizons": number '
      'of arrangements in which F is exactly zero at all horizons (computed: 1 to 24; see the first item below) and G is positive at some; "some": at least one encrypted '
      'horizon; "most": largest number of encrypted horizons in one arrangement. Largest W^G over the arrangements of the column "all '
      'horizons".')
    w()
    rows = []
    for _, r in t08.iterrows():
        rows.append([int(r.rule), int(r.m), int(r.arrangements), int(r.F_zero_all_horizons), int(r.some_horizon_encrypted),
                     int(r.most_encrypted_horizons), f3(r['maxWG_eps0.001']), f3(r['maxWG_eps0.01']), f3(r['maxWG_eps0.1']),
                     (r.where_all if isinstance(r.where_all, str) and r.where_all else '–')])
    table(['Class', 'm', 'Arrangements', 'All horizons', 'Some', 'Most', 'W^G, ε = 0.001', 'ε = 0.01', 'ε = 0.1', 'Where (ring: gaps g to the right of the observer)'], rows)
    w('Source: `tabellen/t08_verschluesselt.csv`, produced by `code/tables.py` from `exakt_nullen.csv` and `zusammenfassung.csv`.')
    w()
    gm3 = t08a[(t08a.scope == 'n = 12, m = 3') & np.isclose(t08a.eps, 0.01)].iloc[0]
    w(f'- **Additive rules.** F is exactly zero at all horizons in {n_full} arrangements: 25 of 70 for each of 90, 105 and 150, 3 for '
      f'class 60. On 12 cells with m = 2 this covers every arrangement of 90, 105 and 150 in which the blocks are not adjacent (d = 1 to '
      f'4, both directions); for adjacent blocks F_1 = {h01:.3f} bit. For class 60 it covers the image against the flow at d = 0 and both '
      f'directions at d = 4. *[After verification, finding 8:]* the tests were computed for k ≤ 24, but the statement holds for every '
      f'horizon: the matrix powers of an additive rule on a finite ring are eventually periodic, and the criterion im A_2 ⊆ im A_R, '
      f'evaluated over preperiod and period, holds at every k in exactly these {n_full} arrangements; for all '
      f'{int(CH[CH.check.str.startswith("Additive classes: \"F = 0")].cases.iloc[0])} arrangements of the classes 15, 60, 90, 105, 150 and '
      f'170 the classification by k ≤ 24 is the classification by all k (Table 1). In the terms of the theory this is P4(u) without P3 '
      f'(Theorem 5.2).')
    w(f'- **G up to 2.709 bit.** The largest W^G among these arrangements is {g_all.maxWG:.4f} bit: rules {g_all.classes}, 12 cells, '
      f'm = {int(g_all.m)}, ε = {g_all.eps:g}, gap d = 2 (g = 2 and 4), horizon k = {int(g_all.k)}; F is at most {g_all.largest_F:.0e} bit '
      f'there in floating point and exactly zero in the integer test. This is the section\'s number. It is the maximum over all computed '
      f'parameters. With the section\'s default, m = 2 and ε = 0.01 on 12 cells, the maximum is {g_def.maxWG:.4f} bit (rule {g_def.classes}, '
      f'd = 1, k = {int(g_def.k)}); with m = 3 and ε = 0.01 it is {gm3.maxWG:.4f} bit.')
    w(f'- **Which maximum.** 2.709 bit is the largest G among the arrangements in which F is zero at all horizons, as the section\'s '
      f'sentence says. Taken over single encrypted horizons instead (F_k exactly zero, G_k positive, whatever F does at other horizons), '
      f'the largest G is {gh_all.maxG:.4f} bit: rule {gh_all.classes}, m = {gh_all.m}, adjacent blocks, k = {gh_all.k}, ε = 0.001, on the rings '
      f'of {gh_all.rings.replace(" ", ", ")} cells ({gh_01.maxG:.4f} bit at ε = 0.01). There all three cells of B1 carry the content of B2 '
      f'added to cells of the rest, while F_1 = {1 - c.h2(0.001):.3f} bit is not zero. With m = 2 and ε = 0.01 on 12 cells this maximum is '
      f'{gh_def.maxG:.4f} bit (rule {gh_def.classes}, adjacent blocks, k = {gh_def.k}). Source: `tabellen/t08a_groesstes_G.csv` and '
      f'`tabellen/t08c_groesstes_G_einzelhorizont.csv`.')
    w(f'- **Permutive rules 30, 45, 106, 154.** Encrypted horizons occur in {int(full8.loc[(30, 2), "some_horizon_encrypted"]) + int(full8.loc[(30, 3), "some_horizon_encrypted"])} '
      f'of the 70 arrangements of each class, at up to {int(full8.loc[(30, 2), "most_encrypted_horizons"])} horizons, never at all horizons: "at '
      f'times", as the section says. Table 8a shows the pattern on 12 cells.')
    w()
    w('**Table 8a.** 12 cells, m = 2: horizons k at which the image of the source block (gap g to the right of the observer block) is '
      'encrypted (exact), and the largest G_k at these horizons at ε = 0.01. For 30 and 45 the pads come from the left, for 106 and 154 '
      'from the right; the patterns are mirror images. For the additive classes only the number of horizons is given.')
    w()
    rows = []
    for rule in (30, 45, 106, 154):
        for g in range(9):
            r = t08b[(t08b.rule == rule) & (t08b.g == g)].iloc[0]
            rows.append([rule, g, 8 - g, (r.encrypted_horizons if isinstance(r.encrypted_horizons, str) else '–'),
                         f3(r['largest_G_while_F_zero_eps0.01'])])
    table(['Class', 'g', 'gap on the other side', 'Encrypted horizons', 'Largest G_k there'], rows)
    rows = []
    for rule in (60, 90, 105, 150):
        rr = [rule]
        for g in range(9):
            r = t08b[(t08b.rule == rule) & (t08b.g == g)].iloc[0]
            rr.append(int(r.n_encrypted))
        rows.append(rr)
    table(['Class'] + [f'g = {g}' for g in range(9)], rows)
    w('Source: `tabellen/t08b_muster_n12_m2.csv`, produced by `code/tables.py` from `exakt_nullen.csv` and `profile/profile_n12.csv`. '
      'Second part: number of encrypted horizons among k = 1 to 24.')
    w()
    w('Whether an encrypted image is an image for B1 depends on the reading, as the section says: with the rest averaged out it is '
      'none, with the rest held fixed it is one. The classes show that this is not a marginal case: for 90, 105 and 150 the two readings '
      'differ in every arrangement on 12 cells in which the blocks are not adjacent.')
    w()

    # ---- 3.6
    w('### 3.6 Privacy')
    w()
    t9b = T('t09b_unsichtbar.csv').set_index('eps')
    nonadd = CH[CH.check.str.startswith('Exact: non-additive')].iloc[0]
    addz = E[(E.zG_A == 1)].copy()
    addz['cone'] = [(-1 if c.kind(r) == 'sealed' else min([x for x in ([g + 1] if c.lam_r(r) > 0 else []) + ([n_ - 2 * m_ - g + 1] if c.lam_l(r) > 0 else [])]))
                    for r, n_, m_, g in zip(addz.rule, addz.n, addz.m, addz.g)]
    late = addz[(addz.cone > 0) & (addz.k >= addz.cone)]
    w(f'**With noise.** G is exactly zero at all horizons 1 to 24, in every arrangement, exactly in the '
      f'classes {ints(sealed_exact)}. In no other class is there a single arrangement (ring, block size, gap, direction) without an image '
      f'at all these horizons. '
      f'The first horizon with an image is, in all {int(cone.cases):,} cases, the horizon at which the other block enters the dependency '
      f'cone (3.3).')
    w()
    w(f'*What this says about entire privacy* *[after verification, finding 3]*. "G_k = 0 at every single horizon" is the property P3 '
      f'of Theorem 5.2 of the theory: no single later state of B1 holds an image of B2. The theory calls B2 entirely private for B1 '
      f'if the law of the whole future path of B1 does not depend on B2 (Definition 5; P2), and P2 is strictly stronger than P3: a '
      f'pair of later states can reveal what no single one does (example X3 there). The first version of this report wrote "entirely '
      f'private" for the weaker property and tested it up to k = 24 only. The result holds for P2 all the same, by two steps that '
      f'need no further computation. In the classes 0, 51 and 204 the rule depends on no neighbour; the next state of B1 is a '
      f'function of its own state and its own noise, B1 is sealed, and for a sealed part every other part is entirely private '
      f'(Theorem 5.4(a) of the theory): P2 holds, for all horizons and all paths. In each of the other 85 classes G_k is exactly '
      f'positive at some k ≤ 24 in every arrangement, so P3 fails, and with it P2, since P2 implies P3. This is the exact form of '
      f'"with noise a block is entirely private only in the sealed classes".')
    w()
    w('Exact privacy at single horizons has four sources, three of which the section names:')
    w()
    w('- **Light cone:** G_k = 0 for k ≤ min(d, d′), for every class.')
    w('- **Upstream, before the ring closes:** in the seven one-sided classes G_k = 0 against the flow for k ≤ d′ (3.3).')
    w('- **One-time pad:** F_k = 0 with G_k > 0, in the classes 30, 45, 60, 90, 105, 106, 150 and 154 (3.5). This is privacy only if the '
      'rest is averaged out.')
    w(f'- **Additive cancellation** (not named in the section): in the additive classes {ints(sorted(late.rule.unique()))} G_k is exactly '
      f'zero at {len(late):,} later horizons as well. For the shifts the content of the other block has passed through or not yet arrived; '
      f'for 60, 90, 105 and 150 the contributions of the other block cancel over GF(2) (A_2 = 0; for rule 90 the cell i at time t + 4 is '
      f'x_(i−4) ⊕ x_(i+4), so that after four steps a block of two cells does not depend on an adjacent block). In the 79 non-additive classes G_k is exactly positive at every horizon from the entry into the cone on '
      f'({int(nonadd.cases):,} cases).')
    w()
    w(f'Exactly positive does not mean visible. Of the exactly positive images under u, {int(t9b.loc[0.001, "positive_but_DG_below_1e12"]):,} '
      f'(ε = 0.001), {int(t9b.loc[0.01, "positive_but_DG_below_1e12"]):,} (ε = 0.01) and {int(t9b.loc[0.1, "positive_but_DG_below_1e12"]):,} (ε = 0.1) of '
      f'{int(t9b.loc[0.01, "G_exactly_positive"]):,} have a total variation below 10⁻¹², and {int(t9b.loc[0.01, "positive_but_G_below_001_bit"]):,} at '
      f'ε = 0.01 stay below 0.01 bit (`tabellen/t09b_unsichtbar.csv`). A floating-point threshold therefore cannot decide what is zero.')
    w()
    w('**Without noise.** For ε = 0 privacy is a property of the state (Section 1). Table 9 gives, for the 39 wall classes, the share of '
      'the 2^(n−m) = 1024 states (b1, r) in which B2 is private, the smaller of the two directions.')
    w()
    w('**Table 9.** Privacy without noise in the 39 wall classes, 12 cells, m = 2: share of states in which the other block is private '
      '(smaller of the two directions), by gap. "Walled, d = 4": share of the states of the rest in which each of the two gaps contains a '
      'proved wall word of the boundary-criterion study entirely.')
    w()
    rows = []
    for _, r in t09.iterrows():
        rows.append([int(r.rule), r.lit] + [f3(r[f'share_d{d}']) for d in range(5)] + [f3(r['walled_d4'])])
    table(['Class', 'Kůrka', 'd = 0', 'd = 1', 'd = 2', 'd = 3', 'd = 4', 'Walled, d = 4'], rows)
    w('Source: `tabellen/t09_privat_wandklassen_n12_m2.csv`, produced by `code/tables.py` from `privat_waende.csv` (`code/waende.py`); '
      'the counts of `code/privat.c` in `privat_ohne_rauschen.csv` agree with it in every row.')
    w()
    w('**Table 9a.** Number of almost equicontinuous classes (K2, 24 classes) and of equicontinuous classes (K1, 15) in which a block is '
      'private in more than half of the states, in both directions; in addition the largest share among the 49 classes without walls.')
    w()
    rows = []
    for _, r in t09a.iterrows():
        rows.append([int(r.n), int(r.m), int(r.d), int(r.dprime), f'{int(r.K2_private_in_most_states)} of 24',
                     (r.K2_not if isinstance(r.K2_not, str) and len(r.K2_not) < 40 else ('–' if not isinstance(r.K2_not, str) else f'{len(r.K2_not.split())} classes')),
                     f'{int(r.K1_private_in_most_states)} of 15', f'{int(r.K1_private_in_all_states)} of 15', f3(r.no_wall_largest_share),
                     f'{int(r.K2_most_rest_states)} of 24'])
    table(['n', 'm', 'd', 'd′', 'K2: private in most states', 'K2 classes that are not', 'K1: in most states', 'K1: in all states',
           'No wall: largest share', 'K2, counted over states of the rest'], rows)
    w('Source: `tabellen/t09a_privat_zahlen.csv`, produced by `code/tables.py` from `privat_waende.csv`. Last column: a state r of the '
      'rest counts if B2 is private for every content of B1.')
    w()
    viol = int(t09a.violations_walled.sum())
    w(f'- **23 of 24.** On 12 cells with m = 2, a block is private in most states in {int(p9.loc[3, "K2_private_in_most_states"])} of the 24 '
      f'almost equicontinuous classes at d = 3 and in {int(p9.loc[4, "K2_private_in_most_states"])} at d = 4; the exception is rule 73 with '
      f'{t09[t09.rule == 73].share_d3.iloc[0]:.3f} and {t09[t09.rule == 73].share_d4.iloc[0]:.3f}. This reproduces the section\'s "23 of 24 '
      f'wall classes" if the 24 are the K2 classes. In the 15 equicontinuous classes a block at d ≥ 3 is private in every state, because '
      f'their rules satisfy F^(q+p) = F^q with q + p ≤ 4 and nothing travels further than three cells; there privacy is a property of the '
      f'distance, not of the state. So all 39 wall classes but rule 73 are private in most states at d = 3 and 4.')
    w(f'- **It depends on the gap.** {int(p9.loc[2, "K2_private_in_most_states"])} of 24 at d = 2 (also rule 94), '
      f'{int(p9.loc[1, "K2_private_in_most_states"])} at d = 1, {int(p9.loc[0, "K2_private_in_most_states"])} at d = 0. With blocks of 3 cells '
      f'on 12 cells it is {int(t09a[(t09a.n == 12) & (t09a.m == 3) & (t09a.d == 3)].K2_private_in_most_states.iloc[0])} of 24 at d = 3 '
      f'(73 and 94).')
    Wn = pd.read_csv(os.path.join(OUT, 'privat_waende.csv'))
    nw = Wn[(Wn.n == 12) & (Wn.m == 2) & (Wn.d == 4) & Wn.lit.isin(['K3', 'K4'])].copy()
    nw['share'] = np.minimum(nw.private_21, nw.private_12) / nw.groups
    w(f'- **Without walls** a block is private in at most {100 * p9.loc[4, "no_wall_largest_share"]:.1f}% of the states at d = 4 '
      f'(classes {ints(sorted(nw[nw.share >= 0.1].rule))} above 10%; {int((nw.share == 0).sum())} of the 49 classes at exactly zero).')
    w(f'- **Behind walls.** A state of the rest in which both gaps contain a proved wall word is private for every content of the two '
      f'blocks; this follows from the definition of a wall and holds without exception ({viol} violations over all classes, rings of 10 '
      f'to 12 cells, both block sizes and all gaps). The converse is not true: in most classes far more states are private than are walled at '
      f'time 0 (last column of Table 9), because walls form during the first steps. For rule 232 at d = 4, '
      f'{t09[t09.rule == 232].walled_d4.iloc[0]:.3f} of the rest states are walled and {t09[t09.rule == 232].share_d4.iloc[0]:.3f} of the states are private.')
    w()

    # ---- 3.7
    w('### 3.7 Trade-off')
    w()
    zu12 = Z[(Z.n == 12) & (Z.ref == 'u') & (Z.g == 1)]
    w('**Theorem under u.** The self-image study proved e_u ≤ 1 − 1/(2m) for every class that is not sealed, because the inflow under u is '
      '(λ_l + λ_r)(1 − h(ε)) ≥ (1 − h(ε))/2 and I_u(B′; X) ≤ m(1 − h(ε)). e_u depends neither on the ring nor on the gap. Recomputed for '
      'm = 2 and 3:')
    w()
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            t = zu12[(zu12.m == m) & np.isclose(zu12.eps, eps)].set_index('rule').e
            rest = t.drop([51, 204]).dropna()
            rows.append([m, f'{eps:g}', f3(1 - 1 / (2 * m), 4), ints(sorted(t[t > 1 - 1 / (2 * m) + 1e-12].index)), f3(rest.max(), 4),
                         '/'.join(str(v) for v in sorted(rest[rest >= rest.max() - 1e-9].index))])
    table(['m', 'ε', 'Bound 1 − 1/(2m)', 'Classes above the bound', 'Largest e_u below', 'Classes'], rows)
    w('Source: `zusammenfassung.csv` (column `e`, `ref = u`), produced by `code/analysis.py`. Above the bound lie only 51 and 204; they '
      'are sealed and carry no image at any horizon.')
    w()
    w('**Kink by gap.** The kink is the largest self-share among the classes that carry a mutual image at gap d, self-share and image '
      'under the same reference. The self-share is the same for both blocks of an arrangement.')
    w()
    w('**Table 10.** Kink on 12 cells: largest self-share with a mutual image above 0.01 bit, the class that attains it, and its mutual '
      'image in bit.')
    w()
    rows = []
    for m in (2, 3):
        for eps in c.EPS:
            for ref in ('u', 'pm3'):
                q = t10[(t10.m == m) & np.isclose(t10.eps, eps) & (t10.ref == ref)].set_index('d')
                rows.append([m, f'{eps:g}', 'u' if ref == 'u' else 'π⊗'] + [
                    (f'{q.loc[d, "kink"]:.4f} ({q.loc[d, "classes"]}; {q.loc[d, "mutual_image"]:.3f})' if d in q.index else '–') for d in range(5)])
    table(['m', 'ε', 'Reference', 'd = 0', 'd = 1', 'd = 2', 'd = 3', 'd = 4'], rows)
    w('Source: `tabellen/t10_knick.csv`, produced by `code/tables.py` from `anordnungen.csv`.')
    w()
    e35u = t10b2[t10b2.rule == 35].e_u.iloc[0]
    e35p = t10b2[t10b2.rule == 35].e_pm3.iloc[0]
    m140 = t04[t04.rule == 140].iloc[0]
    w(f'- **Under u** the kink is {knu.loc[0, "kink"]:.4f} for every gap at ε = 0.01 (rule 35; rule 140 has the same self-share, but its mutual '
      f'image is {m140.mutF_d0:.3f} bit at d = 0 and {m140.mutF_d1:.4f} bit at d = 1). It lies just below the bound 0.75.')
    w(f'- **Under the product of the marginals** it is {knp.loc[0, "kink"]:.4f} at d = 0 and {knp.loc[1, "kink"]:.4f} at d = 1 (rule 50), far above '
      f'the bound of the theorem under u, and {knp.loc[2, "kink"]:.4f} at d = 2, 3 and 4. This reproduces "0.704 against 0.737 from d = 2 '
      f'on". The class at the kink is rule 35 in both cases: its self-share is {e35u:.4f} under u and {e35p:.4f} under the product of the '
      f'marginals. The classes with a high self-share under π⊗ (50, 76, 19, the two-phase rules) lose their mutual image above 0.01 bit '
      f'from d = 2 on. For d ≥ 1 the self-share under π⊗ is the e_ap of the self-image study, because both neighbours of the block then '
      f'lie in the rest.')
    w(f'- **Blocks of 3 cells** behave the same way: {t10[(t10.m == 3) & np.isclose(t10.eps, 0.01) & (t10.ref == "pm3") & (t10.d == 2)].kink.iloc[0]:.4f} '
      f'against {t10[(t10.m == 3) & np.isclose(t10.eps, 0.01) & (t10.ref == "u") & (t10.d == 2)].kink.iloc[0]:.4f} from d = 2 on.')
    w(f'- **ε = 0.1** is different: few classes keep a mutual image at d ≥ 2, the kink under u falls to '
      f'{t10[(t10.m == 2) & np.isclose(t10.eps, 0.1) & (t10.ref == "u") & (t10.d == 2)].kink.iloc[0]:.3f} (the shift) and under π⊗ it is '
      f'{t10[(t10.m == 2) & np.isclose(t10.eps, 0.1) & (t10.ref == "pm3") & (t10.d == 2)].kink.iloc[0]:.3f}. "Lower from d = 2 on" is a finding '
      f'for ε = 0.001 and 0.01, as the section says a finding and not a theorem.')
    w()
    w('**Self-share under π.** With the self-share of the note (under π) and the mutual image under intervention there is a high '
      'self-share with a mutual image. Table 11 lists the classes with e ≥ 0.85 under π that carry a mutual image under the product of '
      'the marginals, for blocks of 3 cells.')
    w()
    w('**Table 11.** 12 cells, m = 3, ε = 0.01: classes with self-share e ≥ 0.85 under π; self-shares under the three references and '
      'mutual image (bit) under π⊗ and under u by gap. Under π and under u the self-share does not depend on the gap. Under π⊗ it does: '
      'for adjacent blocks one neighbour of the block lies in the other block and is drawn independently of the other neighbour; from '
      'd = 1 on both neighbours lie in the rest *[after verification, finding 5: the first version gave one column, which held the '
      'values for d ≥ 1]*.')
    w()
    q = t10b3[(t10b3.e_pi >= 0.85)].sort_values('e_pi', ascending=False)
    rows = []
    for _, r in q.iterrows():
        if max(r[f'mutF_pm3_d{d}'] for d in range(4)) <= 0.01 and max(r[f'mutF_u_d{d}'] for d in range(4)) <= 0.01:
            continue
        rows.append([int(r.rule), f3(r.e_pi), f3(r.e_pm3_d0), f3(r.e_pm3), f3(r.e_u)] + [f3(r[f'mutF_pm3_d{d}']) for d in range(4)]
                    + [f3(r[f'mutF_u_d{d}']) for d in range(4)])
    n_t11 = len(rows)
    n_t11_diff = sum(1 for r_ in rows if r_[2] != r_[3])
    t11_diff = [(r_[0], r_[2], r_[3]) for r_ in rows if r_[2] != r_[3]]
    table(['Class', 'e (π)', 'e (π⊗), d = 0', 'e (π⊗), d ≥ 1', 'e_u', 'π⊗: d = 0', 'd = 1', 'd = 2', 'd = 3', 'u: d = 0', 'd = 1', 'd = 2', 'd = 3'], rows)
    w(f'Source: `tabellen/t10b_zielkonflikt_n12_m3.csv` (all 88 classes; `t10b_zielkonflikt_n12_m2.csv` for m = 2), produced by '
      f'`code/tables.py` from `zusammenfassung.csv` and `anordnungen.csv`. In {n_t11_diff} of the {n_t11} classes of the table the two '
      f'columns for π⊗ differ in the third digit.')
    w()
    r7row = t10b3[t10b3.rule == 7].iloc[0]
    w(f'- **Rule 7** has e = {e7:.4f} under π and a mutual image of {r7.mutF:.4f} bit under the product of the marginals at d = 0 '
      f'(directions {r7.WF21:.3f} bit at k = {int(r7.kF21)} and {r7.WF12:.3f} bit at k = {int(r7.kF12)}); this reproduces the section\'s '
      f'"e = 0.910 and 0.661 bit at m = 3". At d = 1, 2 and 3 its mutual image is {r7row.mutF_pm3_d1:.3f}, {r7row.mutF_pm3_d2:.3f} and '
      f'{r7row.mutF_pm3_d3:.3f} bit; under u it is {r7row.mutF_u_d0:.3f} to {max(r7row.mutF_u_d1, r7row.mutF_u_d2, r7row.mutF_u_d3):.3f} bit. '
      f'Under u or π⊗ its own self-share is only {r7row.e_u:.3f} (u) and {r7row.e_pm3_d0:.3f} (π⊗ at d = 0, the gap of the 0.661 bit; '
      f'{r7row.e_pm3:.3f} from d = 1 on) *[after verification, finding 5]*: under π the self-share measures what the dynamics '
      f'reaches, not what it can do, as in the self-image study.')
    w('- Among the classes with e ≥ 0.9 under π, rule 7 has by far the largest mutual image at every gap, and from d = 2 on it is the '
      'only class with e ≥ 0.85 that keeps one above 0.02 bit under π⊗.')
    w()
    # ------------------------------------------------------------------ 4 every number
    w('## 4. Every number of the section')
    w()
    w('The rows follow the text of the section. "Inferred" marks a parameter that the section does not name and that was identified '
      'from its numbers (Section 1). No value of the section had to be changed. For the rows with numerical values the word '
      '"reproduced" is set by the script and not by hand *[after verification, finding 9]*: the recomputed value, rounded to the '
      'digits of the section, is compared with the value of the section ("below 0.11 bit" is tested as an upper bound); the '
      'comparison is in `tabellen/t12_dokumentzahlen.csv`. For the rows without a number the verdict is a judgement in words, argued '
      'in Section 3.')
    w()
    two_images = max(tp.loc[1, 'WF_u'], tp.loc[1, 'WG_u'], tp.loc[1, 'WF_pm3'], tp.loc[1, 'WG_pm3'])
    nK2 = int((Z.drop_duplicates('rule').lit == 'K2').sum())
    u1_12 = uc('u', 12, 0.1)
    # (statement, value in the section, recomputed, verdict after the word "reproduced", kind, machine check: (values of the section, recomputed, decimals; -1 = upper bound))
    DOCROWS = [
        ('Image of adjacent blocks after one step', 'λ_r(1 − h(ε)), λ_l(1 − h(ε))',
         f'exact in {int(adj.cases):,} cases, largest deviation {adj.largest_deviation:.0e} bit; proof in 3.1', '', 'formula', None),
        ('Classes whose rule depends on both neighbours', '78', f'{len(two)}', '', 'number', (['78'], [len(two)], 0)),
        ('Their mutual image per direction, at least', '0.230 bit', f'{0.25 * h01:.4f} bit (λ = 1/4, ε = 0.01)', '', 'number',
         (['0.230'], [0.25 * h01], 3)),
        ('Classes with a mutual image, d = 0 to 4', '82, 74, 53, 42, 46', ints(c01) + ' (F under u, > 0.01 bit in both directions, k ≤ 24)',
         f'; definition inferred. Qualifier: numbers for this ring and horizon (k ≤ 48: {ints(c48)}; through the gap alone: '
         f'{ints(c_gap(16, 0.01))})', 'number5', (['82', '74', '53', '42', '46'], list(c01), 0)),
        ('The same at ε = 0.1', '80, 42, 8, 7, 10', ints(c1), '; definition inferred, as in row 4', 'number5',
         (['80', '42', '8', '7', '10'], list(c1), 0)),
        ('Own memory and image of the other together', 'at most m(1 − h(ε))',
         f'theorem (3.2); largest excess {cap.largest_deviation:.0e} bit in {int(cap.cases):,} values', '', 'formula', None),
        ('With noise the image stays below the entropy of the other block', '–',
         f'largest share {bb.loc[("u", "F / H(B2)"), "largest"]:.3f} (one direction)', '', 'statement', None),
        ('Shifts in symmetric position, 6 cells, ε = 0.001', '0.971 of the block', f'{sh6.simF / 2:.4f} (m = 2, d = 1, k = 3; also m = 3, d = 0)',
         '', 'number', (['0.971'], [sh6.simF / 2], 3)),
        ('Shifts in symmetric position, 12 cells, ε = 0.01', '0.684', f'{sh12.simF / 2:.4f} (m = 2, d = 4, k = 6)', '', 'number',
         (['0.684'], [sh12.simF / 2], 3)),
        ('At this horizon neither block knows anything about itself', '–', 'Self_k = 0 (exact by the overlap formula)', '', 'statement', None),
        ('The shifts in symmetric position come closest', '–',
         f'under intervention, on even rings at ε = 0.001 and 0.01: true if the rest is averaged out, with and without the block\'s own '
         f'earlier state (F, U); false if it is held fixed (G): on 12 cells rule 90, adjacent, k = {int(g01.k_simG)} with {g01.shareG:.3f} of '
         f'the block against {s01.shareG:.3f} (m = 2, ε = 0.01). At ε = 0.1 on '
         f'12 cells: rules 90/105/150, adjacent, k = 1 with {t5.loc[(12, 0.1), "best_same_horizon"]:.3f} of the block if the own earlier '
         f'state is read too (F); classes {u1_12.classes}, adjacent, k = {int(u1_12.k)} with {u1_12.best_same_horizon:.3f} if it is not (U)',
         '; qualifier: small noise only, and F or U, not G [after the check of the note, Ü1]; which classes lead at ε = 0.1 depends on the '
         'measure; under π rule 7 is closer (3.2)',
         'statement', None),
        ('One-sided classes', 'seven', f'7: {ints(one)}', '', 'number', (['7'], [len(one)], 0)),
        ('Image against the flow until the ring closes', 'exactly zero', 'exactly zero for k ≤ d′, first positive at k = d′ + 1, in all cases (integer test, proof in 3.3)',
         '', 'statement', None),
        ('The downstream block always sees', '–',
         f'k = d + 1 is the first horizon with an exactly positive image, in all arrangements; at d = 0 at least '
         f'{min(q6[q6.d == 0].WF_with):.3f} bit. Not permanent: in 15, 60 and 170 the image is exactly zero again at later horizons; '
         f'F in class 12 stays below 0.01 bit from d = 1 on [measure named when this folder was prepared]',
         ' for the first horizon; qualifier: through the gap only the downstream block sees, first after d + 1 steps; the image is not '
         'permanent in the additive classes [corrected after verification, finding 1]', 'statement', None),
        ('Two-phase rules: correlation of the blocks', '0.643 bit', f'{tp.loc[1, "I_B1B2"]:.4f} bit at d = 1 ({tp.loc[0, "I_B1B2"]:.3f} at d = 0, {tp.loc[4, "I_B1B2"]:.3f} at d = 4)',
         '; d = 1 inferred', 'number', (['0.643'], [tp.loc[1, 'I_B1B2']], 3)),
        ('Two-phase rules: every image stays below', '0.11 bit', f'largest {two_images:.4f} bit at d = 1 (G under u); at d = 0: {tp.loc[0, "WF_u"]:.3f} bit under u',
         ' for d = 1 (inferred); qualifier: not for adjacent blocks, and for u and π⊗, not for every product reference [references named after the reading of the English page]', 'number', (['0.11'], [two_images], -1)),
        ('Two-phase rules: correlation given the rest', '0.0023 bit', f'{tp.loc[1, "I_B1B2_given_R"]:.5f} bit at d = 1', '; d = 1 inferred',
         'number', (['0.0023'], [tp.loc[1, 'I_B1B2_given_R']], 4)),
        ('Additive rules 60, 90, 105, 150: F under u exactly zero at all horizons in many arrangements', '–',
         f'{n_full} of 280 arrangements, at every horizon k ≥ 1 (integer test for k ≤ 24, criterion over the full period in 3.5); on 12 '
         f'cells with m = 2 every non-adjacent arrangement of 90, 105, 150', '', 'list', None),
        ('G reaches up to', '2.709 bit', f'{g_all.maxWG:.4f} bit (rules {g_all.classes}, 12 cells, m = 3, ε = 0.001, d = 2, k = {int(g_all.k)})',
         f'; parameters inferred. Qualifier: not the default m = 2, ε = 0.01 (there {g_def.maxWG:.3f} bit); maximum over '
         f'arrangements with F = 0 at all horizons (at a single horizon with F_k = 0: {gh_all.maxG:.3f} bit)', 'number',
         (['2.709'], [g_all.maxWG], 3)),
        ('The same at times in the permutive rules 30, 45, 106, 154; proved', '–',
         f'exactly these four non-additive classes, at up to {int(full8.loc[(30, 2), "most_encrypted_horizons"])} horizons; lemma proved in 3.5',
         '; the proof given here is new and was checked by the verifier', 'list', None),
        ('With noise a block is entirely private only in', '0, 51, 204',
         ints(sealed_exact) + ': no image at any single horizon k ≤ 24 (integer test, all arrangements); entire privacy follows because '
         'the block is sealed, and fails in all other classes (3.6)',
         '; qualifier: what was computed is the weaker property P3 of the theory, entire privacy (P2) follows by argument', 'list', None),
        ('Otherwise exact privacy in the light cone, upstream before the ring closes, as a one-time pad', '–',
         'confirmed; in addition exact zeros of G by additive cancellation in 15, 60, 90, 105, 150, 170', '; one source added', 'statement', None),
        ('Without noise, behind walls, private in most states', '23 of 24 wall classes',
         f'{int(p9.loc[3, "K2_private_in_most_states"])} of {nK2} (d = 3) and {int(p9.loc[4, "K2_private_in_most_states"])} of {nK2} (d = 4) almost equicontinuous classes; exception 73',
         f'; "24" = K2 and d inferred. Qualifier: {int(p9.loc[2, "K2_private_in_most_states"])}, {int(p9.loc[1, "K2_private_in_most_states"])}, '
         f'{int(p9.loc[0, "K2_private_in_most_states"])} of 24 at d = 2, 1, 0', 'number',
         (['23', '23', '24'], [p9.loc[3, 'K2_private_in_most_states'], p9.loc[4, 'K2_private_in_most_states'], nK2], 0)),
        ('Above e_u = 1 − 1/(2m) lie only', '51 and 204, without image', '51 and 204 (m = 2: bound 0.75, next 0.737; m = 3: 0.833, next 0.822)', '', 'list', None),
        ('Kink under the product of the marginals from d = 2 on', '0.704', f'{knp.loc[2, "kink"]:.4f} (rule 35; d = 2, 3, 4)',
         '; three marginals inferred', 'number', (['0.704', '0.704', '0.704'], [knp.loc[2, 'kink'], knp.loc[3, 'kink'], knp.loc[4, 'kink']], 3)),
        ('Kink under u', '0.737', f'{knu.loc[2, "kink"]:.4f} (rule 35; every d)', '', 'number', (['0.737'], [knu.loc[2, 'kink']], 3)),
        ('"From d = 2 on"', 'd = 2', f'd = 0: {knp.loc[0, "kink"]:.3f}, d = 1: {knp.loc[1, "kink"]:.3f}, d ≥ 2: {knp.loc[2, "kink"]:.3f}',
         '; qualifier: ε = 0.001 and 0.01', 'statement', None),
        ('Rule 7, self-share under π', 'e = 0.910', f'{e7:.4f} (m = 3)', '', 'number', (['0.910'], [e7], 3)),
        ('Rule 7, mutual image at m = 3', '0.661 bit', f'{r7.mutF:.4f} bit (d = 0, product of the marginals; {r7u.mutF:.3f} bit under u)',
         '; d and reference inferred', 'number', (['0.661'], [r7.mutF], 3)),
    ]
    rows, t12, all_ok = [], [], True
    for i, (st, dv, nv, suffix, kind, chk) in enumerate(DOCROWS):
        ok = True
        if chk is not None:
            docv, newv, nd = chk
            ok = all((float(v) < float(d_)) if nd == -1 else (f'{float(v):.{nd}f}' == d_) for d_, v in zip(docv, newv))
            for d_, v in zip(docv, newv):
                t12.append(dict(row=i + 1, statement=st, value_in_the_section=d_, recomputed=float(v),
                                rounded=('upper bound' if nd == -1 else f'{float(v):.{nd}f}'),
                                reproduced=int((float(v) < float(d_)) if nd == -1 else (f'{float(v):.{nd}f}' == d_))))
        all_ok = all_ok and ok
        rows.append([i + 1, st, dv, nv, ('reproduced' if ok else 'NOT REPRODUCED') + suffix])
    pd.DataFrame(t12).to_csv(os.path.join(TAB, 't12_dokumentzahlen.csv'), index=False, float_format='%.10g')
    table(['No.', 'Statement of the section', 'Value in the section', 'Recomputed', 'Verdict'], rows)
    verdicts = [r_[4] for r_ in rows]
    n_num = sum(5 if k == 'number5' else 1 for *_, k, _c in DOCROWS if k.startswith('number'))
    inf_rows = [i + 1 for i, v in enumerate(verdicts) if 'inferred' in v]
    n_inf = len(inf_rows)
    n_qual = sum(('ualifier' in v) or ('added' in v) for v in verdicts)
    num_rows = [i + 1 for i, (*_x, k, _c) in enumerate(DOCROWS) if k.startswith('number')]
    w(f'In numbers: the section contains {n_num} numerical values (rows {ints(num_rows)}), three '
      f'closed forms or bounds, four lists of classes and several statements about exactness. '
      f'{"All" if all_ok else "NOT all"} {len(t12)} comparisons of the script agree (the {n_num} values; "23 of 24" is compared at d = 3 '
      f'and at d = 4 and with the number of K2 classes, the kink 0.704 at d = 2, 3 and 4), and all {len(DOCROWS)} rows are reproduced, '
      f'row 14 for the first horizon only. {n_inf} rows needed a parameter that the section does not name (rows {ints(inf_rows)}) '
      f'*[after verification, finding 6: the first version counted 7 and did not mark rows 5 and 16]*; {n_qual} rows need a qualifier or '
      f'an addition in the wording of the section. The setting of the section (88 classes, rings of 6 to 12 cells, ε = 0.001, 0.01 '
      f'and 0.1, blocks of 2 or 3 cells, gaps 0 to 4) was computed in full. The independent verifier recomputed the {n_num} values with '
      f'its own code and gives the same values ({VER}, section 3).')
    w()

    # ------------------------------------------------------------------ 5 limitations
    w('## 5. Limitations and open points')
    w()
    w(f'- **Reconstruction.** The first study is lost. The definitions here are those of the two earlier studies and the wording of the '
      f'section; six parameters were inferred from the numbers (Section 1). Together the numbers fix the choices, but not each number '
      f'alone *[after verification, finding 4]*: horizon limits from {les("ten counts", "F under u, threshold").value} give the same ten '
      f'counts; 0.704 also results with G in place of F; "23 of 24" also results with one direction only, with the mean of both, and '
      f'at d = 3 on 10 and 11 cells; 0.0023 bit results at d = 1 on other rings as well. It cannot be excluded that the first study '
      f'used a different choice that gives the same values. The inferred parameters should be written into the note.')
    w(f'- **Definitions.** "Lossless", "mutual image", "entirely private" and the self-share are used here in a sense that differs from '
      f'the theory (table in Section 1). Numbers of this report can be set beside the theorems of the theory only with that table: '
      f'Table 5 and the 0.979 of 3.2 read the block\'s own earlier state together with its later one, Table 5a does not; "entirely '
      f'private" was computed as "no image at any single horizon up to 24" and extended to whole paths by an argument (3.6). The '
      f'theory was being corrected while this revision was written; the comparison refers to its version of 24 December 2026.')
    w('- **The unconditional image under π** (Table 5a, second half) is an observed dependence, not an image under intervention; it '
      'contains the correlation that the blocks have at the same time. That rule 7 is closer to a lossless mutual image than the '
      'shifts in this reading was found while checking finding 2 and has not been seen by the verifier.')
    w(f'- **Small rings.** n ≤ 12 for everything that needs π, n ≤ 16 under u. The counts of classes with a mutual image are numbers for '
      f'the ring of 12 cells: at d = 3 and 4 most of the counted classes get their second image only at horizons at which it can have '
      f'come round the ring, and d = 4 is the symmetric position only on 12 cells. Through the gap alone the counts are {ints(c_gap(16, 0.01))} (Table 3); these are limited to '
      f'horizons k ≤ d′, that is 12 to 8 steps on 16 cells, and a slowly growing image through the gap would be missed.')
    w('- **Horizon and threshold.** k ≤ 24 and 0.01 bit, as in the self-image study. Slowly growing images (two-phase rules, classes 13 '
      'and 78) cross the threshold later; with k ≤ 48 two of the ten counts change.')
    w('- **Blocks.** m = 2 and 3 only, as in the section.')
    w('- **Exactly zero.** Rigorous at ε = 1/4 (integer arithmetic). That the zeros hold for every ε is proved for the light cone, the '
      'one-sided classes, the additive criterion and the one-time-pad lemma, and otherwise supported by a randomised test of the '
      'polynomial identity. For the additive cancellation at later horizons the criterion A_2 = 0 is the proof. The integer tests '
      'cover k ≤ 24. "At all horizons" beyond 24 is shown only where it is said: for the additive classes by the criteria over the full '
      'period of the matrix powers (F in 3.5, U in 3.2), for the sealed classes by sealing. That the non-additive classes keep an '
      'image at every horizon from the entry into the cone on is a finding for k ≤ 24.')
    w(f'- **The one-time-pad lemma** for the permutive rules replaces the lost proof of the first verifier. It accounts for all '
      f'{int(lem2.cases)} encrypted cases of the classes 30, 45, 106 and 154 in the computed range. *[After verification:]* the '
      f'independent verifier checked the proof and found it correct, and found the 252 encrypted cases on 13 and 14 cells covered as '
      f'well ({VER}). Whether these classes have encrypted horizons on still larger rings that the lemma does not cover is open; '
      f'that the lemma is also necessary for them is a finding of the computation, not a theorem.')
    w('- **Correlation.** For the two-phase rules the correlation is measured under π; where it comes from is not decomposed, as in the '
      'section.')
    w('- **Privacy without noise** is computed for two blocks at fixed positions on rings of up to 12 cells. "Behind walls" is exact '
      'only in one direction: walled states are private; most private states are not walled at time 0.')
    w('- **Reference.** Under u and π⊗ the three parts are set independently. With π or π_B ⊗ π_E the quantity F is not an image (it is '
      'positive inside the light cone); these weightings are in the files for comparison only.')
    w('- **Windows.** Only simultaneous parts (blocks) are computed, no alternating parts.')
    w('- **Figures:** none; all numbers are in the CSV files.')
    w()

    # ------------------------------------------------------------------ 6 files
    w('## 6. Files')
    w()
    w('Code in `code/`:')
    w('- `pi_gth.c`: stationary distribution (GTH on the chain of the images); `run_pi.py`: all 1848 solutions')
    w('- `wechsel.c`: profiles of all quantities for two blocks; `sweep.py`: all runs for n = 6 to 12; `sweep_k48.py`: horizons up to 48 '
      'on 12 cells; `sweep_gross.py`: rings of 14 and 16 cells, reference u')
    w('- `unbedingt.c`: the unconditional image I(B1_(t+k); B2_t) under u, π and π⊗ (added after verification); `sweep_unbedingt.py`: '
      'all runs for n = 6 to 12')
    w('- `exakt.c`: exact zero tests in integer arithmetic; `run_exakt.py`: all runs')
    w('- `privat.c`: privacy without noise; `run_privat.py`: all runs; `waende.py`: second implementation and comparison with the wall words')
    w('- `other_reference.py`: F and G of the two-phase rules under another product reference (added after the reading of the English page, not part of `run_all.sh`)')
    w('- `dense_check.py`, `forward_check.py` (`run_forward.sh`): independent recomputation with the full transition matrix and with a '
      'forward batch on 12 cells')
    w('- `analysis.py`: summaries; `checks.py`: Table 1; `tables.py`: tables of this report; `make_report.py`: this report; '
      '`common.py`: classes and rule properties')
    w('- `build.sh`: compiles the five C programs (`gcc -O3 -march=native`); `run_all.sh`: the whole study in order, resumable; '
      '`recheck.py`: fresh build, recomputation and comparison with the stored files')
    w()
    w('Data in this folder. The files marked † and everything below `profile/`, `pi_cache/` and `logs/` are not in this repository '
      '(raw tables above 1 MB, caches, run logs); `code/run_all.sh` regenerates them.')
    w('- `zusammenfassung.csv` †: one row per class, n, ε, m, gap g to the right of the observer block and reference (92,400 rows)')
    w('- `anordnungen.csv` †: one row per class, n, ε, m, arrangement d ≤ d′ and reference, both directions (51,480 rows)')
    w('- `klassenzahlen.csv`: numbers of classes with a mutual image for all n, m, ε, references and several thresholds')
    w('- `unbedingt_anordnungen.csv` †: the unconditional image per class, n, ε, m, arrangement and reference (u, π, π⊗); '
      '`profile/unbedingt_n6.csv` to `unbedingt_n12.csv`: its profiles per horizon (columns `U`, `F` recomputed, `HS` = H(B2))')
    w('- `exakt_nullen.csv` †: exact zero tests, one row per class, n, m, gap and horizon (147,840 rows)')
    w('- `privat_ohne_rauschen.csv`, `privat_waende.csv`: privacy without noise')
    w('- `checks.csv`, `forward_check.csv`, `recheck.csv`, `pi_log.csv` (image size, residual and entropy of every π)')
    w('- `tabellen/`: the tables of this report as CSV; added after verification: `t05c`, `t05d` (unconditional image), `t06b`, `t06c` '
      '(image with the flow at later horizons), `t12` (comparison of the section\'s values by the script), `t13` (other readings of '
      'the inferred parameters)')
    w('- `profile/profile_n6.csv` to `profile_n12.csv`: all quantities per horizon k = 0 to 24, five references; `profile/stat_n*.csv`: '
      'stationary quantities; `profile/pi_residuals_n*.csv`; `profile/profile_k48_n12.csv`; `profile/profile_u_n14.csv`, '
      '`profile/profile_u_n16.csv`')
    w('- `profile/parts/`, `parts_k48/`, `parts_gross/`, `parts_exakt/`: the raw output of the single runs, from which the files above '
      'are put together; they are what makes the runs resumable and what `recheck.py` compares')
    w('- `pi_cache/`: the stationary distributions (binary, 2^n doubles each); `logs/`: run logs')
    w()
    w('Column names of the profiles: `g` gap to the right of the observer block (direction 2→1 of the arrangement d is g = d, direction '
      '1→2 is g = n − 2m − d), `ref` reference (`u`, `pi`, `pm3` = π_B1 ⊗ π_B2 ⊗ π_R, `pm2` = π_B ⊗ π_E, `pc` = single-cell marginals), '
      '`Rec`, `Self`, `F`, `G` as in Section 1, `FR` = I(B1_(t+k); R_t | B1_t), `DF`, `DG` the largest total variations.')
    w()
    w('## 7. References')
    w()
    w('- Note "Wechselseitige Bilder: Können Teile einander verlustfrei abbilden?" (draft of 16 December 2026, German, not in this '
      'repository), section "Automaten: zwei Blöcke im Ring".')
    w(f'- Verification report on this study (24 December 2026), {VER}, with the verifier\'s code and results in '
      '`../verification/automata_code/`.')
    w(f'- "Mutual images in the finite Markov setting: what two parts can hold of each other", {THEO} (version of '
      '24 December 2026): Definitions 1 to 5, Lemma 1.1, Theorems 4.1 to 4.3 and 5.2, 5.4 as cited in Section 1 and 3.6; its section '
      '1.5 lists the same differences of terms from its side.')
    w(f'- Report "Clause 4 in elementary cellular automata", {link(SI + "automata/report.md")}, with its verification '
      f'report and the proofs {link(SI + "proofs/proofs.md")}.')
    w(f'- Report "Walls, compartments and noise in elementary cellular automata", {link(BC + "automata/report.md")}.')
    w('- Schüle, M., Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. '
      'Chaos 22, 043143 (classes K1 to K4 as listed in `klassen_88.csv` of the boundary-criterion study; not reread here).')
    w()
    txt = '\n'.join(L) + '\n'
    txt = txt.replace('@@NROWS@@', str(len(DOCROWS))).replace('@@NNUM@@', str(n_num)).replace('@@NQUAL@@', str(n_qual))
    with open(os.path.join(OUT, 'report.md'), 'w') as fh:
        fh.write(txt)
    print('report.md', len(L), 'lines,', sum(len(x.split()) for x in L), 'words')
