# Verification report on [`../automata/report.md`](../automata/report.md) (mutual images, automata)

Checked: the first version of [`../automata/report.md`](../automata/report.md) and its German summary `ZUSAMMENFASSUNG.md` (both of 23 December 2026; the summary is not in this repository), the section "Automaten: zwei Blöcke im Ring" of the German note ("the document" below, not in this repository), and [`../proofs/proofs.md`](../proofs/proofs.md). Verifier: Claude, independent; took no part in the work. 24 December 2026. Nothing was changed in the material checked.

## 0. Result

- **All 24 numerical values are recomputed with my own code, and all 24 agree.** Largest deviation between my values and the author's profiles: 1.6·10⁻¹² bit on 6 to 12 cells (2,217,600 rows of four quantities each), 6.7·10⁻¹² bit on 14 and 16 cells.
- **The one-time-pad lemma is correct** and its proof complete. It predicts all 244 encrypted cases of the classes 30, 45, 106 and 154, and also all 252 further ones that I found on 13 and 14 cells.
- **The closed form for adjacent blocks is correct,** proof and computation.
- **One error:** the image with the flow is not "exactly positive from k = d + 1 on". In the classes 15, 60 and 170 it later becomes exactly zero again. The report contradicts itself here (3.3 against 3.6).
- **One gap that changes a statement:** "lossless" means something else in the report than in the theory. At ε = 0.1 the rules 90, 105 and 150 come "closest" only if B1's own earlier state is read as well. By Definition 1 of the theory their image is zero there.
- In addition there are a smaller gap and six imprecisions. No number of the document has to be changed.

## 1. Procedure

My own code, written from the definitions of the report. I looked at parts of the author's code (`common.py`, places in `tables.py` and `make_report.py`) only after my main runs and took nothing from it.

- **Stationary distribution:** a different route from the author's. The chain is reduced to the rotation orbits of the states (352 for 12 cells) and eliminated exactly there. Residual on the full space at most 6.0·10⁻¹⁴.
- **Profiles** (`pruef.c`): expectations of the Walsh characters of B1, backward; in Walsh space the noise acts as a factor (1 − 2ε)^|T|. All 88 classes, n = 6 to 12, m = 2 and 3, all gaps, three ε, five references, k = 1 to 24. In addition m = 2 under u up to k = 48 on 12 cells (three ε) and on 14 and 16 cells (ε = 0.01 and 0.1).
- **Second route for F** (`einfach.c`): forward from block contents that are set, 12 cells, m = 2; deviation from the first route at most 5.4·10⁻¹⁴ bit. The same run gives the unconditional image I(B1_(t+k); B2_t).
- **Exact zeros** (`nullen.c`): computation modulo 2⁶¹ − 1 with ε = 1/4 and two random values, all 147,840 cases. "Not zero" is thereby shown rigorously for ε = 1/4, "zero" with a vanishing probability of error. The three values of ε give the same answer everywhere.
- **Privacy without noise** (`privat.py`): comparison of whole trajectories by doubling the horizon, over more than 2ⁿ steps.

The full range could be computed; I did not have to fall back on a selection.

**Not checked:** the columns DF and DG (total variation), the rebuild in `recheck.csv`, the wall words (column "Walled"), 14 and 16 cells at ε = 0.001, and the class list K1/K2 itself, which I took over from `klassen_88.csv`.

## 2. Findings

**1. Error: "exactly positive from k = d + 1 on" (summary 5, section 3.3, row 14; also the German summary).** k = d + 1 is the *first* horizon with G > 0, not the beginning of a lasting image.
- In the shifts 15 and 170 the content has moved on. Rule 170, 12 cells, m = 2, d = 1: G is positive at k = 2, 3, 4 and from k = 5 on exactly zero again, until the ring closes.
- Class 60 at d = 0 has, for example, G = 0 at k = 4 and k = 8.
- The report itself counts these zeros in 3.6 (2,938 cases, confirmed).
- For F the sentence holds at no horizon in class 60 at d = 4: with the rest averaged out, the block downstream never sees anything there either.

**2. Gap: two notions of "lossless" (summary 4, section 3.2, Table 5, row 11).** The report measures F/H(B2) with F = I(B1′; B2 | B1). The theory calls an image lossless if H(B2_t | B1_(t+k)) = 0 (Def. 1 and 2), without the earlier state of B1.
- Under a product reference I(B1′; B2) ≤ F, and the inequality can be strict. Example a′ = a ⊕ b: F = 1 bit, so "lossless" in the measure of the report, but I(B1′; B2) = 0.
- This concerns the XOR rules. With adjacent blocks 90, 105 and 150 have F_1 = 0.531 bit (ε = 0.1), and the unconditional image is zero: provably at k = 1, numerically for k up to 24.
- Measured unconditionally, the classes 5, 10 and 160 are ahead at ε = 0.1 on 12 cells (m = 2), with 0.073 of the block at d = 0 and k = 1. The shifts have 0.050.
- The restriction "only for small noise" therefore remains correct in both readings; the rules named and the 0.266 hold in only one.
- For the shifts the two measures coincide. 0.971 and 0.684 are not affected.

**3. Gap: "entirely private" is checked in a weaker sense than the theory defines it (3.6, row 21).** The report checks G_k = 0 for k = 1 to 24, single times (P3 in Theorem 5.2). In the theory, "entirely private" is P2: the whole trajectory of B1 does not depend on B2. P2 is strictly stronger (example X3 there). The result is correct for P2 nevertheless: in 0, 51 and 204, B1 is sealed, and in all other classes already P3 is violated. This argument is missing in the report.

**4. Imprecision: "each choice was the only one found".** This does not hold for each number by itself; details in the following table.

| Inferred choice | Marked as an inference? | Another natural reading with the same number? |
| --- | --- | --- |
| Threshold 0.01 bit, k ≤ 24, F under u | yes | Very narrowly fixed: only thresholds from about 0.0097 to 0.0100 bit hit all ten numbers. For the horizon every limit from 24 to 33 fits. G, the four other references and "same horizon" do not fit. |
| Three marginals (0.704) | yes | The image as G instead of F also gives 0.704 from d = 2 on. Single-cell marginals give 0.7035, rounded 0.703. Only 0.661 separates F (0.661) from G (0.706). |
| d = 1 for the two-phase rules | yes | 0.643 fixes n = 12, m = 2, d = 1. 0.0023 alone does not: at d = 1 it fits on every ring from 8 to 12 cells, and for 23 and 232 on 7 as well. |
| m = 3, ε = 0.001 (2.709) | yes | none found |
| K2 and d = 3 or 4 (23 of 24) | yes | Weakly fixed: "in one direction" and "in the mean of both directions" also give 23; likewise d = 3 on 10 and 11 cells. |
| Rule 7: e under π, image under π⊗, d = 0 | yes | none found (other gaps 0.698, 0.677 and 0.707; other references 0.588, 0.593, 0.936 and, under π, 0.203) |

All six inferences are labeled "inferred" in the report, and the consequences of other choices are mostly given beside them. I found no definition that had been adjusted silently. The threshold 0.01 bit, however, stands both under "taken over" and under "inferred".

**5. Imprecision: Table 11, column e(π⊗).** The values hold only for d ≥ 1. At d = 0 nine of the 19 classes differ in the third digit: 7 (0.692 instead of 0.697), 13 (0.680 instead of 0.688), 78 (0.679 instead of 0.687), 23/77/178/232 (0.929 instead of 0.933), 19 and 50. The text on rule 7 gives 0.697 right beside the image at d = 0.

**6. Imprecision: count of the inferred rows.** "7 rows needed a parameter": row 5 (the same definition as row 4) and row 16 (d = 1) are missing; there are 9.

**7. Imprecision: "87 of the 792 pairs" with the maximum at k = 24 (3.1).** One of them, class 12 at g = 2, is rounding noise (7.8·10⁻¹⁶ bit). There are 86.

**8. Imprecision: "at all horizons".** What is computed is k ≤ 24. For the 78 arrangements it really holds for all k: I checked the criterion over GF(2) over the full period of the matrix powers, without exception. This belongs in the text.

**9. Imprecision: verdicts in section 4.** The word "reproduced" is fixed text in `make_report.py`; no comparison with the document's value takes place there. The verdicts are correct except for row 14, but they are not a check by machine.

**10. In order.**
- Class counts for all gaps at ε = 0.001, 0.01 and 0.1, also m = 3, k ≤ 48, and 14 and 16 cells.
- "Through the gap alone": 78, 62, 33, 14, 5 on 14 and 16 cells, 78, 62, 32, 11, 0 on 12 cells. 4, 12, 20, 28, 41 classes are counted in addition, none of them on 12 cells already at k ≤ d′ in both directions. 7, 15, 29, 36, 32 are one-way, 3, 11, 26, 38, 51 without an image.
- Bound m(1 − h(ε)): largest excess 1.0·10⁻¹⁴ bit. Largest one-way share 0.9792.
- First horizon with an image equals the entry into the dependency cone in all 6,160 arrangements; entirely private only 0, 51, 204.
- 1.444 bit, 2.868 bit and 1.617 bit for the other maxima of G.
- Privacy without noise: all counts of the author exactly equal (4,048 comparisons), also 22, 17 and 2 of 24.
- Table 10 completely; Table 5 in the values for the same horizon on all rings, the column "own horizons" on odd rings; Table 6 for F and G.

**11. Comparison with the theory.**

| Term | Report | Theory | Verdict |
| --- | --- | --- | --- |
| G, F | I(B1′; B2 \| B1, R), I(B1′; B2 \| B1) | W, W̄ (Def. 3), expressly named so | the same |
| Product of the marginals | π_B1 ⊗ π_B2 ⊗ π_R | ρ₁ ⊗ ρ₂ ⊗ ρ_R | the same; supports the inference of the report |
| F ≤ G, bound, light cone | 3.2, 3.3 | Def. 3, Theorem 4.1, 4.2(d) | the same |
| Lossless | F/H(B2) → 1 | H(B2 \| B1′) = 0 (Def. 1) | **different** (finding 2) |
| Mutual image | minimum of the two maxima, above 0.01 bit | images at offsets (k, l), without a threshold (Def. 2) | different, not said in the report |
| Reference π | F is "not an image" there | W̄ under π is called "degree of the image" with π-weights (Def. 3) | a different reading; Theorem 4.2(e) supports the report |
| Entirely private | G_k = 0, k ≤ 24 (P3) | trajectories equal (P2) | different (finding 3) |
| Private in a state, ε = 0 | trajectory of B1 the same, (b1, r) fixed | local relation ≈_(a,r) (Def. 5) | the same |
| Encrypted at all horizons | F = 0, G > 0 | P4 without P3 | the same |
| Self-share | e under π, u and π⊗; undefined below 0.01 bit | under π only | the report extends it; the delay bound 4.3 holds only for e under π |

## 3. The 24 numbers

12 cells, m = 2, ε = 0.01 unless stated otherwise.

| No. | Quantity | Document | Report | Verifier |
| --- | --- | --- | --- | --- |
| 1 | classes with both neighbors | 78 | 78 | 78 |
| 2 | smallest image per direction, d = 0 | 0.230 | 0.2298 | 0.22980 |
| 3–7 | classes with an image, d = 0 to 4 | 82, 74, 53, 42, 46 | the same | 82, 74, 53, 42, 46 |
| 8–12 | the same, ε = 0.1 | 80, 42, 8, 7, 10 | the same | 80, 42, 8, 7, 10 |
| 13 | shift, 6 cells, ε = 0.001 | 0.971 | 0.9706 | 0.97059 |
| 14 | shift, 12 cells | 0.684 | 0.6843 | 0.68426 |
| 15 | one-sided classes | 7 | 7 | 7 |
| 16 | two-phase rules, correlation (d = 1) | 0.643 | 0.6426 | 0.64264 |
| 17 | every image below (d = 1) | 0.11 | 0.1044 | 0.1044 |
| 18 | correlation given the rest (d = 1) | 0.0023 | 0.00227 | 0.00227 |
| 19 | largest G with F = 0 (m = 3, ε = 0.001) | 2.709 | 2.7094 | 2.70937 |
| 20 | wall classes, mostly private (d = 3, 4) | 23 of 24 | 23 | 23 |
| 21 | kink under π⊗, d ≥ 2 | 0.704 | 0.7036 | 0.70355 |
| 22 | kink under u | 0.737 | 0.7371 | 0.73706 |
| 23 | rule 7, e under π (m = 3) | 0.910 | 0.9105 | 0.91048 |
| 24 | rule 7, image (m = 3, d = 0) | 0.661 | 0.6614 | 0.66144 |

**Corrected wordings.** Recomputed and confirmed:
- Row 4 (ring and horizon), row 16 (0.460 bit at d = 0), row 19 (1.444 and 2.868 bit), row 22 (additive cancellation), row 23 (22, 17, 2).
- Row 27: at ε = 0.1 and d = 2 the kink under π⊗, 0.545, is above the one under u (0.500); at d = 3 and 4 it is the other way round (0.581 against 0.667).

Row 11 holds only in the reading of the report (finding 2), row 14 is false (finding 1).

## 4. Proofs

**One-time-pad lemma: correct.** Checked step by step:
- *Induction.* Cell i at time t + k is cell i − 1 at time t + k − 1 plus φ of the cells i and i + 1. The first part gives x_(i−k) and cells up to i + k − 2, the second gives cells from i − k + 1 to i + k. So x_(i−k) occurs exactly once.
- *Distinctness.* m + 2k ≤ n makes the cells −k to m − 1 + k distinct; 2k + 1 ≤ n follows from it.
- *Triangular form.* Ψ_i contains only keys p_j with j > i. With the other cells and the noise fixed, the map from the keys to B1_(t+k) is bijective.
- *Position.* k ≥ m keeps the keys out of B1. B2 lies on the cells −(d′ + m) to −(d′ + 1), so k ≤ d′ and k ≥ d′ + 2m are exactly the conditions under which no key lies in B2. For right-permutive rules k ≤ d and k ≥ d + 2m follow by reflection.

*Computation.* 993 predicted zeros of F, none wrong. In 30, 45, 106 and 154 all 244 encrypted cases are predicted (61 per class), and none lies outside the hypotheses. On 13 and 14 cells there are 252 more cases, all of them predicted as well. The lemma is a sufficient condition; that it is also necessary for these four classes remains a finding of the computation.

**Closed form for adjacent blocks: correct.** m ≥ 2 is needed (the edge cells of B1 are different) and is stated. Largest deviation over all cases, also without a rest and with a gap: 1.7·10⁻¹³ bit.

**Criterion over GF(2): correct.** The Fourier coefficients of the noise are not zero for 0 < ε < 1/2, and both equivalences follow from this. In all cases equal to the zero tests.

**Bound 3.2 and dependency cone 3.3: correct.** The proof in 3.3 shows the zeros before the entry. It does not show positivity afterwards, and that does not hold (finding 1).

## 5. What has to be corrected in the report

1. **Summary 5, 3.3 and row 14.** New wording: "With the flow, k = d + 1 is the first horizon at which G is exactly positive. In the non-additive classes 3, 12, 34 and 136 it stays positive from there on; in the additive classes 15, 60 and 170 it returns to exactly zero at later horizons (3.6). With the rest averaged out, class 60 at d = 4 carries no image with the flow either." In the German summary, instead of "holds exactly": "holds for the first horizon: downstream the image appears after d + 1 steps, upstream after d′ + 1. In 15, 60 and 170 it does not last."
2. **Summary 4, 3.2, Table 5 and row 11.** Add: "Closeness is measured by F/H(B2), that is, given the block's own earlier state. The theory (Definition 1) calls an image lossless if B2_t is a function of B1_(t+k) alone. Under that reading rules 90, 105 and 150 hold nothing at k = 1, and at ε = 0.1 on 12 cells (m = 2) the classes 5, 10 and 160 with adjacent blocks come closest (0.073 of the block, against 0.050 for the shifts). For the shifts both measures agree."
3. **3.6 and row 21.** Add: "G_k = 0 at every single horizon is P3 of Theorem 5.2, weaker than entire privacy (P2). For 0, 51 and 204 P2 holds because the block is sealed; in all other classes P3 already fails."
4. **Section 1, section 5 and the German summary.** Replace "Each was the only choice found" by: "Together the numbers fix the choices, but not each number alone: horizon limits from 24 to 33 give the same ten counts; 0.704 also results with G in place of F; 23 of 24 also results with one direction only, with the mean of both, and at d = 3 on 10 and 11 cells." List the threshold in one place only.
5. **Table 11.** Label the column e(π⊗) with "d ≥ 1" or add d = 0. In the text on rule 7: "0.638 (u) and 0.692 (π⊗ at d = 0; 0.697 from d = 1 on)".
6. **End of section 4.** "9 rows needed a parameter that the section does not name" (rows 4, 5, 15, 16, 17, 19, 23, 25, 29); mark rows 5 and 16 accordingly.
7. **3.1.** Replace "87" by "86".
8. **3.5.** Add: "By the GF(2) criterion, checked over the full period of the matrix powers, F is zero in these 78 arrangements at all horizons, not only up to 24."
9. **3.5, row 20 and section 5.** Delete "has not been checked by anyone else"; add that lemma and proof are checked and that on 13 and 14 cells all 252 encrypted cases are covered by the lemma.
10. **Section 1.** One sentence on the relation to the theory: there the mutual image is defined without a threshold through offsets (k, l), and W̄ under π counts there as a degree of the image.

**For the document itself:** The six inferred choices belong in the text, as the report proposes. "It is always the block downstream that sees" should read: "Through the gap only the block downstream sees, first after d + 1 steps; the other sees only once the ring has closed."

## 6. Files

Everything is in [`automata_code/`](automata_code/):
- `pruef.c`, `einfach.c`, `nullen.c`, `nullen14.c`, `rep.h`: computations; `lauf.sh`: main runs, resumable
- `lade.py`, `zahlen.py`, `zahlen2.py`: the 24 numbers and other readings; `lemma.py`: lemma, criterion over GF(2), cone; `privat.py`; `rest.py`, `rest2.py`: unconditional image, gap alone, single checks; `vergleich.py`: comparison row by row with the author's profiles
- `out/`: results, readable in `zahlen.txt`, `zahlen2.txt`, `lemma.txt`, `rest.txt`, `rest2.txt`, `vergleich.txt`, `lauf.log`, `nullen14.csv`, `privat.csv`; `nullen.csv` (2.4 MB) and the binary profiles `*.bin` are not in this repository and are regenerated by the programs. In `zahlen.txt` the self-share under π⊗ is always the one for d = 0; for the kink `zahlen2.txt` is authoritative.
