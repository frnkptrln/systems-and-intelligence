# Independent verification of the cellular-automata study

As of 15 December 2026. Verifier: Claude, independent; took no part in the computations for the report.

Checked: [`../automata/report.md`](../automata/report.md) ("Walls, compartments and noise in elementary cellular automata") and the section "Automata" in [`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md).
- All computations ran on a cloud machine through the claude-science code tool, each run in a fresh kernel and a single process (OMP_NUM_THREADS=1). Frank's computer was not used.
- I read the author's code only to explain one finding (B3). The author's CSV files served only for comparison and, in B4, as the source of four compartment states.
- My scripts and results are in [`automata_code/`](automata_code/) (Section 7).

## 0. Summary, most serious findings first

1. **Error: rule 37 is not open.** No word up to length 20 is a wall.
   - All 20,971,520 pairs (word, column) of length 20 are exactly refuted, and hence, by (E2), all shorter ones as well. A single attack configuration suffices for all of them: a wave train of 252 cells to the left of the word.
   - The report's candidates already fall to short extensions: 1⁹/column 4 with 14 cells each on the left and on the right (deviation at t = 18), 0¹¹/columns 4, 5, 6 with 21 or 42 cells on the left (t = 17, 29, 37).
   - The homogeneous words 0ⁿ and 1ⁿ are not a wall for any n. This is proved with computer assistance, via a self-similar wave front (Section 2.5).
   - This makes the following false: "from length 9 on, words survive every attempt at refutation" (report 0.2, 3, Table 9, 7.6; note) and "The evidence speaks for a wall from length 9 to 13 on, and thus against the literature" (report 8).
   - Cause: the report's refutation search drew only 104 random extensions per word, plus periodic ones with period ≤ 4. For 1⁹/4 a random hit is to be expected in only about 0.2% of the extensions, for 0¹¹/5 in about 0.05%.
2. **Error/imprecision: compartments of rule 73.** The report and the note present sample values as properties of the rule: "up to 49 cells", "inner periods up to 396", "4 compartments with period above 1000".
   - My own runs with other seeds give compartments of up to 85 cells and exact periods of up to 582,980.
   - The report's four "above 1000" have exactly the periods 1180, 3352 and 5448, and 594. The last compartment has a short period and had merely not yet settled after 34,126 steps.
   - The reading "−1 means period above 1000" is therefore wrong.
3. **Imprecision: noise in the note.**
   - "Leak of a block between two walls … exactly zero": the walls must be the edge cells of the block itself, certified by wall words inside the block. The zero then follows from the definition and is not a finding of the computation.
   - "In wall classes the leak falls with ε; without walls it stays at about 0.7 bit" describes medians. Nine wall classes (1, 5, 28, 29, 33, 73, 94, 108, 156) keep a leak of 0.05 to 0.8 bit at ε = 0.001 (my own computation at n = 10).
4. **Gap: the basis in the literature.** For word lengths above 20, "walls exactly at K1 ∪ K2" rests solely on Proposition 3 of Schüle & Stoop. Its proof is only sketched for length > 4 ("analysed by means of an example").
   - For rule 37 the authors have no argument of their own, only the remark that it follows from Propositions 1 and 3 and Corollary 5.
   - The note says "exactly" without naming this limitation.
5. **Imprecision: Schüle & Stoop on rule 5.** Corollary 5 is explicitly meant as a list of the shortest invariant words; the shorter "11" (period 2) is simply missing there. The report's explanation ("not meant as the shortest word per rule") misreads the source. The classification as K1 stands.
6. **Confirmed** (selection; list in Section 4):
   - Part 1: all 39 shortest wall words proved, together with column and column period; minimality and completeness at m_min; all words up to length 12 refuted in all 48 wall-free classes; K1/K2/K3/K4 lists identical to Schüle & Stoop; all entries F^(q+p) = F^q.
   - Part 3: Table 3 identical for s = 1 to 20; classification 16/14/9 identical with my own seeds; deafness in 720 compartments without deviation.
   - Part 4: all noise quantities at n = 10 accurate to 10⁻¹⁴; L|A = 0; e varies smoothly with ε.

## 1. Findings in detail

**B1. Rule 37 has no wall up to length 20.**
- *Where:* report 0.1, 0.2, 0.6 ("87 decided"), Table 1 (row 37), Section 3 (deviation 3 and closing paragraph), Table 9, Table 4 and group table ("open"), 7.5, 7.6, 8; note, items "Walls" ("87 decided") and "Rule 37 is open".
- *Type:* error.
- *Justification:* Section 2.
- *Correction:*
  - List rule 37 as "no wall up to length 20 (exactly refuted)". Homogeneous words: refuted for every length.
  - Replace "87 decided classes" with "all 88 classes (up to word length 20)".
  - Replace Table 9: 0 unrefuted pairs at every length up to 20.
  - Merge the group "open (37)" in the group table with "without a wall".
  - Delete the sentence in 3 "and it would be a counterexample to Proposition 3".

**B2. "Small rings show no moving structures" (report 3, deviation 3, third point).**
- *Type:* error.
- *Justification:* my own complete enumeration of all ring states for N = 3 to 22 ([`r37_ringcycles.c`](automata_code/r37_ringcycles.c)). Genuine traveling cycles exist on the rings 7, 11, 17 and 21. On the 21-cell ring, for instance, the pattern `###.#.#.....#...####.` satisfies the equation F⁸ = shift by one cell to the right.
  - The "motion" on rings of even length, by contrast, is only blinking with half-ring symmetry.
  - The "apparent glider" of the 11-cell ring is a traveling wave. As a single copy in the background it freezes; as a wave train it penetrates homogeneous regions (exactly in the light cone: up to 44 cells deep in 600 steps with a wave train of 504 cells, [`r37_hintergruende.py`](automata_code/r37_hintergruende.py)).
- *Correction:* delete the sentence and replace it with the finding on traveling waves (Section 2.4).

**B3. Why the report's search failed (report 1.5, 3, Table 10).**
- *Type:* gap in the method, read as evidence for a wall.
- *Justification:*
  - [`walls.c`](../automata/code/walls.c), `refute_mode`, uses per word 8 + 32 + 64 random extensions (horizons (64−L)/2, 64, 400) and 900 periodic extensions with period ≤ 4.
  - My own measurement: at T = 22, 40, 64, 128, the fractions of random two-sided extensions in the light cone that refute 1⁹/column 4 are 0.17%, 0.24%, 0.26%, 0.23%. For 0¹¹/column 5 they are 0% (T = 22), 0.039%, 0.049% and 0.052%.
  - With about 100 draws, one therefore misses 1⁹ with a probability of about 80%.
  - Table 10 checks only one-sided extensions up to 22 cells in 60 steps. This is consistent with my computation: one wave period of 21 cells reaches depth 5. Two periods (42 cells), however, already reach depth 8 in 60 steps, and k periods about 3k + 2.
- *Correction:* do not present Table 10 as evidence for a wall. The note's sentence ("No left extension up to 22 cells …") should be dropped.

**B4. Rule 73: sizes and periods of the compartments (report 0.4, 4, 7, Table 2; note, "Rule 73 is the exception").**
- *Type:* error in the reading of −1; otherwise imprecision (sample taken for a property).
- *Justification:*
  - My own runs: n = 2000, 8 seeds (9001–9008), t0 = 1000, my own code [`abteile_pruefer.py`](automata_code/abteile_pruefer.py). They give 1406 compartments; median size 4, 99% quantile 29, maximum 85. The window periods go up to 320; for 4 compartments the window finds no period ≤ 1000.
  - Exactly, by isolating the compartment with boundary values 0 and using Brent's cycle detection:
    - a compartment of 41 cells has period 156, but a transient of 3078 steps;
    - a compartment of 57 cells has period 44,460;
    - a compartment of 65 cells has period 582,980;
    - for the compartment of 85 cells, no cycle has been reached after 10⁷ steps.
  - The states of the report's four "−1" compartments (from [`abteile_compartments.csv`](../automata/abteile_compartments.csv); rule 73 is mirror-symmetric, so the bit order does not matter) have exactly:
    - period 3352 (transient 5011),
    - period 5448 (transient 3023),
    - period 594 (transient 34,126),
    - period 1180 (transient 0).
  - Check of the encoding: all 1359 resolved window periods of the report agree with the exact isolation.
- *Correction:*
  - −1 means "no period ≤ 1000 in the window [t0+1000, t0+3000)", not "period above 1000".
  - Mark the maximum and the periods as sample values. Suggestion: "in eight runs up to 49 cells (in eight further runs up to 85); periods from 2 to far above 1000, measured exactly up to 582,980".

**B5. Conditional sealing under noise (note, item "Noise", first sentence).**
- *Type:* imprecision.
- *Justification:* the report (1.8) conditions on both edge cells of the block being wall columns, certified by a wall word lying entirely inside the block. "Block between two walls" reads as walls outside the block; then the leak is in general not zero. Moreover, the zero is provable, holds for every ring size and every ε, and is not a computational result "on rings up to 12 cells". Recomputed at n = 10, ε = 0.01: |L|A| ≤ 3.2·10⁻¹⁶ (rules 4 and 108, k = 1 to 4).
- *Correction:* "If the two edge cells of a block are walls, certified by wall words inside the block, the one-step leak conditional on this is exactly zero; this follows from the definition."

**B6. Leak with and without walls (note, item "Noise", third sentence).**
- *Type:* imprecision (median taken for a rule).
- *Justification:* my own computation for all 88 classes at n = 10, k = 4, ε ∈ {0.001, 0.01} (identical with [`noise_table_n10.csv`](../automata/noise_table_n10.csv)).
  - Wall classes: median L(0.001) = 0.006 bit; the ratio L(0.01)/L(0.001) has median 6.52.
  - The nine classes 1, 5, 28, 29, 33, 73, 94, 108, 156 have L(0.001) = 0.05 to 0.80 bit. These are the same nine as in the report at n = 12. For rule 108, going from ε = 0.01 to 0.001 lowers the leak only from 0.306 to 0.259 bit.
  - The remaining 30 wall classes: L(0.001) ≤ 0.016 bit.
  - Without a wall (49 classes including 37): median 0.735 bit, range 0.012 to 1.977 bit.
- *Correction:* "In 30 wall classes the leak falls roughly in proportion to ε; nine wall classes with blinking compartments keep up to 0.8 bit at ε = 0.001. Without walls its median is about 0.7 bit, with a wide spread."

**B7. Basis in the literature for "exactly" (note, item "Walls"; report 3).**
- *Type:* gap.
- *Justification:* Kůrka's theorem (Schüle & Stoop, Prop. 1) says: almost equicontinuous if and only if a blocking word exists. Which classes have none rests, beyond the computed length 20, only on Prop. 3.
  - For l ≤ 4, its proof lists only the productive cases, citing lack of space. For l > 4 it reduces to these cases and handles case (5) through an example. In addition, the authors refer to extensive sampling.
  - For permutive rules (such as 90, 105, 150), sensitivity is clear independently of this.
- *Correction:* "… agrees with the published classification up to word length 20; that longer words are not walls rests on Prop. 3 of Schüle and Stoop, whose proof is sketched for length > 4."

**B8. Rule 5 in Schüle & Stoop (report 3, "Explained deviations" 1).**
- *Type:* imprecision (misreading of the source).
- *Justification:* the authors state that a rule is almost equicontinuous if its list of shortest invariant words contains an associated blocking word. The list is thus meant to contain the shortest words.
  - "11" is invariant for rule 5, with period 2. My own proof: padding 1, return after 2 steps.
  - In Part A, l = 2, Schüle & Stoop produce no table for the class {5, 95}. They overlooked the word.
- *Correction:* "Schüle & Stoop list '010' in Corollary 5; their enumeration overlooks the shorter '11' (period 2). This does not change the class."

**B9. Self-evident facts presented as findings (note, items "Compartments" and "Noise").**
- *Type:* imprecision.
- *Justification:*
  - "In all wall classes, after 1000 steps every cell is a wall or part of a compartment" holds on every ring with at least one wall; the report says so itself.
  - The deafness of the compartments follows from the definition of a wall. The check on 6538 compartments tests the code; it is not evidence for a hypothesis. Moreover, what was re-randomized was not "everything outside" but everything outside the compartment and the certifying wall words.
  - On finite rings, e(ε) is necessarily smooth: π is rational in ε, and the information quantities are analytic. The only informative point is that the curves do not get steeper with n.
- *Correction:* replace the first sentence with the wall fractions (0.24–1.0 at t = 0, 0.45–1.0 at t0). State the deafness as a consequence, with a control computation. For the smooth behavior, give the reason.

**B10. "in 9 they blink, mostly with period 2" (note).**
- *Type:* imprecision.
- *Justification:* in rules 5 and 108 the majority of the compartments are frozen: my own runs 64% and 77% respectively with inner period 1; report, Table 2, for 108: 78%. Rule 73 does not blink; it has long periods.
- *Correction:* "in 9 there are periodic compartments, mostly blinking with period 2".

**B11. "a column is fixed for all time" (note, definition of a wall).**
- *Type:* imprecision.
- *Justification:* in 8 classes (1, 5, 19, 23, 33, 50, 51, 178) the wall column blinks with period 2. What is fixed is the trajectory, not the value.
- *Correction:* "… whose trajectory is fixed for all time, whatever stands outside".

**B12. "permanently carries about 10.5 bit of its initial state" (note and report 4/7).**
- *Type:* imprecision.
- *Justification:* 10.54 bit is the entropy of the choice of cycle of an isolated 20-cell compartment with uniformly distributed initial content. The number itself is confirmed. The phase on the cycle carries additional information. The compartments in the ring are neither uniformly distributed nor typically that large: median 4 to 5 cells.
- *Correction:* "with random initial content, the choice of cycle permanently fixes 10.5 bit of the initial state".

**B13. Table 2, columns "fraction P=1 / P≥2" (report).**
- *Type:* imprecision.
- *Justification:* the fractions apparently refer to the compartment together with its walls, "interior periods" to the interior. For rule 5, "fraction P=1 = 0.000" next to "interior periods 1,2" looks contradictory, because the walls blink there.
- *Correction:* make the column header more precise.

## 2. Rule 37

### 2.1 What Schüle & Stoop say (read in arXiv:1107.2080v8 via alphaXiv; full text in `schuele_stoop_fulltext.txt`, not included in this repository)
- Rule 37 appears in Prop. 6 (sensitive), Prop. 11 (sensitive, not positively expansive) and in Table I among the sensitive rules. There is no argument specific to rule 37. Prop. 6 is justified by the statement that it follows from Propositions 1 and 3 and Corollary 5. For Prop. 11, only rule 110 is worked through as an example.
- **Prop. 3** asserts that each almost equicontinuous ECA possesses a blocking word whose length l is at most 4.
  - Part A enumerates scenarios for l ≤ 4, showing, for lack of space, only the productive ones.
  - Part B reduces l > 4 to these cases; case (5) is handled through an example.
  - As to completeness, the authors refer to extensive sampling.
- In the source, the classification of 37 as K3 thus rests solely on a sketched proof. My computations support it up to word length 20 and for all homogeneous words, but do not prove it for all lengths.

### 2.2 Exact refutation up to length 20
- *Procedure* ([`refute_bs.c`](automata_code/refute_bs.c), my own implementation): word and extension lie on a ring of size N. Every ring configuration is an N-periodic configuration on ℤ, hence an admissible configuration for all times.
  - The reference is the zero extension; attacks are other extensions on the same ring with the word at the same position.
  - If the column trajectory deviates, the pair is exactly refuted, and the witness pair is stored (the witness files are not included in this repository; see Section 7).
  - 64 words run bit-parallel.
- *Results:*

| Length | Pairs | open after random/periodic | open after wave attack |
|---|---|---|---|
| 9 | 4,608 | 0 | 0 |
| 10 | 10,240 | 12 | 0 |
| 11 | 22,528 | 71 | 0 |
| 12 | 49,152 | 270 | 0 |
| 13 | 106,496 | 991 | 0 |
| 14 | 229,376 | 3,235 | 0 |
| 16 | 1,048,576 | 106,086 (24 random extensions) | 0 |
| 20 | 20,971,520 | 3,573,973 (24 random extensions) | 0 |

Source: [`r37/log_refute_L9_14.txt`](automata_code/r37/log_refute_L9_14.txt), [`r37/log_refute_L16_20.txt`](automata_code/r37/log_refute_L16_20.txt).
- For L = 9 to 14 the first stage consisted of 32 + 900 + 300 extensions: ring N = L + 192, T = 400, periodic extensions with period ≤ 4.
- The wave attack consists of `###.#.#.....#...####.`, 12 periods (252 cells) directly to the left of the word, zeros elsewhere, N = L + 536, T = 1200.
- **This one attack configuration alone refutes every pair of lengths 12, 16 and 20.** For L = 20 these are 20,971,520 pairs ([`r37/log_Wonly_L20.txt`](automata_code/r37/log_Wonly_L20.txt)). The first deviation comes at t = 174 at the latest (sample).
- *Independent check:* samples of 800 to 1500 witnesses per stage and length were re-simulated with separate numpy code, without deviation.

### 2.3 The report's candidates
The following witnesses were recomputed exactly in the finite light cone, without a ring and without any assumption about further cells ([`r37_zusatz.py`](automata_code/r37_zusatz.py), [`r37_zeugen_kompakt.json`](automata_code/r37_zeugen_kompakt.json)). In each case the reference is zeros on both sides.

| Word, column | Extension on the left | Extension on the right | first deviation |
|---|---|---|---|
| 1⁹, 4 | `00010110010110` | `01011110100000` | t = 18 (column 1010…100 instead of 1010…101) |
| 0¹¹, 4 | `110101000001000111101` (21 cells) | zeros | t = 17 |
| 0¹¹, 5 | `000001000111101110101` twice (42 cells) | zeros | t = 29 |
| 0¹¹, 6 | the same 42 cells | zeros | t = 37 |

The other examples from Table 9 (111110011, 111100111, 111001111, 1110011000, 0111001100, 1111001100, 10000000000, 11100000000, 0¹², 0¹⁴) are refuted as well ([`r37_candidates_wave_witnesses.json`](automata_code/r37_candidates_wave_witnesses.json)).

### 2.4 Mechanism: traveling waves
- On the 21-cell ring, `###.#.#.....#...####.` travels with F⁸ = shift by 1 to the right. A wave train of k periods next to a zero region penetrates to these depths (best rotation, [`r37_zusatz.py`](automata_code/r37_zusatz.py)):

| k (cells) | up to t = 60 | up to t = 200 | up to t = 1200 |
|---|---|---|---|
| 1 (21) | 5 | 5 | 5 |
| 2 (42) | 8 | 8 | 8 |
| 3 (63) | 9 | 11 | 11 |
| 4 (84) | 9 | 14 | 14 |
| 6 (126) | 9 | 20 | 20 |
| 8 (168) | 9 | 26 | 26 |
| 12 (252) | 9 | 27 | 38 |

- At its front the wave runs into the homogeneous region at 1/8 cell per step. At its back it is converted faster into frozen stripes (`##....`). The penetration depth therefore grows linearly with the length of the train.
- Exactly in the light cone, train of 504 cells, T = 600, all rotations and phases ([`r37_hintergruende.py`](automata_code/r37_hintergruende.py)):
  - The 21-cell wave penetrates up to 65 cells into zeros and up to 64 into ones.
  - The waves of rings 11 and 17 reach up to 44 and 30 cells respectively into homogeneous regions, the 7-cell waves only 2 to 4.
  - Stripes `##....` and the fixed point (001)^∞ transmit every perturbation: all tested waves, including the 7-cell ones, cross them over the whole measured stretch of 504 cells. Only the homogeneous background is hard to penetrate.

### 2.5 Proof: no homogeneous word is a wall
Consider z: on the left the semi-infinite wave, on the right 0^∞. Checked exactly in the light cone ([`r37_front_beweis.py`](automata_code/r37_front_beweis.py)):
1. The pure wave satisfies F⁸ = shift by 1 to the right. This is confirmed by numpy and, independently of it, by the C enumeration of the ring cycles.
2. F⁸(z^400) equals z^400 shifted one cell to the right, on the whole window [b0 − 450, front + 60). The window has 557 cells and contains the light cone of the boundary completely.
3. To the right of the window everything is homogeneously 0 (t and t + 8 are even); to the left of it lies the pure wave.

It follows that F^(400+8k)(z) = σᵏ(F^400(z)) for all k ≥ 0. The front, that is, the rightmost cell deviating from the homogeneous trajectory, advances by exactly one cell every 8 steps, forever. Every cell of the zero region therefore deviates at some point.
- Hence, for every n and every column p, (0ⁿ, p) is not a wall. Witness pair: z with the word in the zero region, against 0^∞.
- For 1ⁿ, F(z) against 1^∞ serves as witness pair.

The proof is computer-assisted; it depends on the correctness of this computation, which has been checked in two ways.

### 2.6 What remains open
- Sensitivity for all word lengths is not proved.
- That a single wave train penetrates every word up to length 20 suggests a conjecture. It reads: the front of the 21-cell wave passes every finite word. Sensitivity would follow from it at once.
- All computations support the classification by Schüle & Stoop.
- Rule 37 is not a counterexample to Prop. 3; the report no longer needs to consider this possibility.

## 3. The verifier's methods (own implementations)
- **Wall proof** ([`wallprove.c`](automata_code/wallprove.c)): set simulation of a padded segment (r cells on the left, word, r cells on the right) with arbitrary boundary input at every step.
  - *Correctness:* for every configuration with the word, the restriction of F^t(x) to the segment lies in S_t; an induction shows this, since the true boundary values are one of the choices.
  - *All times:* the step is monotone. From S_t ⊆ S_j with j < t it follows that S_(t+k) ⊆ S_(j+k), so every later S lies in some S_T′ with j ≤ T′ < t.
  - All 39 walls are proved with r ≤ 1: S_1 ⊆ S_0 or S_2 ⊆ S_0. Rules 1, 5 and 33 need r = 1.
- **Refutation** ([`refute_bs.c`](automata_code/refute_bs.c)): ring pairs as in 2.2. Cross-check of the witnesses with numpy; compact witnesses exactly in the light cone.
- **Rule-73 compartments:** complete functional graph by direct path following ([`r73_compartment.c`](automata_code/r73_compartment.c)), not by squaring as the author did.
- **Rings and compartments** ([`abteile_pruefer.py`](automata_code/abteile_pruefer.py)): own seeds. Wall cells are the columns of canonical proved pairs of length m_min (own list, [`canonical_walls.json`](automata_code/canonical_walls.json)). For deafness, everything outside the compartment and the two certifying word occurrences is re-randomized; 3000 steps.
- **Noise** ([`rauschen_pruefer.py`](automata_code/rauschen_pruefer.py)): dense transition matrix, own implementation of the GTH method, checked by a linear system of equations (deviation ≤ 6.5·10⁻¹⁵) and the residual. Block at position 0; the translation invariance of π is guaranteed by uniqueness. I, L and e over the window of k + 2 cells.

## 4. Recomputed numbers

**Part 1: walls**
- 39 wall classes, 48 without a wall, 88 classes with their members (Table 1): **correct**.
- Table 1: m_min, shortest wall word/column, period of the wall column, all 39: **correct** ([`walls_proof_39.csv`](automata_code/walls_proof_39.csv)).
- All canonical pairs of a class have the same column period: **correct**.
- Proved pairs at m_min ([`minimal_words_completeness.csv`](../automata/minimal_words_completeness.csv), column proven), all 39: **correct**. Every pair at m_min is proved or refuted ([`completeness_mmin.csv`](automata_code/completeness_mmin.csv)).
- Minimality, 0 unrefuted pairs of length m_min − 1 (84 pairs in 25 classes): **correct** ([`minimality_refutation.csv`](automata_code/minimality_refutation.csv)).
- Wall-free classes, all words of length 12 in every column, all 48 including 18, 30, 54, 62, 90, 106, 110, 184: **correct** (49,152 pairs each, 0 open; [`nowall_L12_refutation.csv`](automata_code/nowall_L12_refutation.csv)). I did not recompute length 20 for these 48.
- 92 rules with a three-valued wall, shortest lengths 34/54/2/2: **correct** as a count from Table 1. The three-valued search itself was not recomputed.
- 56,496 pairs (88 · 642): **correct**.
- Column F^(q+p) = F^q, all 39 (exactly, over all words of length 21): **correct**. For K2 there is no such equation up to q + p = 10 ([`k1k2_check.csv`](automata_code/k1k2_check.csv)).
- K1 (15), K2 (24), K3 (46), K4 (3) against Prop. 8, 9, 11, 12 and Table I: **correct**.
- Corollary 5 against Table 1: **correct** except for rule 5; there the report is right, "11" is shorter.

**Part 2: rule 37**
- "All words up to length 8 exactly refuted": **correct**.
- Table 9, unrefuted pairs L = 9…14 (6 / 50 / 211 / 683 / 2262 / 6644): **differs**; the correct value is 0 at every length up to 20.
- Table 10, depth ≤ 5 for extensions up to 22 cells in 60 steps: **consistent** (21 cells: 5), but 42 cells: 8.
- "Small rings show no moving structures": **differs** (rings 7, 11, 17, 21).

**Part 3: compartments**
- Table 3, s = 1…20, all six columns: **correct**, exactly ([`rule73_compartment_cycles_pruefer.csv`](automata_code/rule73_compartment_cycles_pruefer.csv)).
- 4894 cycles and 10.54 bit at s = 20; growth about 2^(0.6 s) (12.26/20 = 0.61): **correct**.
- 16 classes all wall, 14 only fixed points, 9 periodic, including the lists: **correct** (own seeds; [`abteile_pruefer_summary.csv`](automata_code/abteile_pruefer_summary.csv)).
- Wall fraction 0.24–1.0 at t = 0 and 0.45–1.0 at t0: **correct** (own values 0.240–1.0 and 0.464–1.0).
- Deafness, 0 deviations: **correct** (720 own compartments in rules 73, 108, 33).
- Rule 73:
  - Compartments: 1363 in the report, 1406 with own seeds.
  - Median 5 and 99% quantile 29: own values 4 and 29.
  - Maximum 49: **differs** as a property (own: 85).
  - Periods up to 396: window sample (own up to 320); exactly up to 582,980.
  - "4 with period above 1000": exactly 1180, 3352, 5448 and **594**.
- Rule 108, maximum size 15: own 11. Rule 33, maximum size 4: **correct**.

**Part 4: noise** (n = 10, compared with [`noise_table_n10.csv`](../automata/noise_table_n10.csv))
- ε = 0.01, k = 2, everything **correct** with |Δ| ≤ 2·10⁻¹⁵:

| Rule | I(Y′;X) | L | e | P(A) |
|---|---|---|---|---|
| 4 | 1.1583 | 0.03451 | 0.9702 | 0.6476 |
| 108 | 1.6180 | 0.3165 | 0.8044 | 0.4620 |
| 30 | 1.8383 | 1.3779 | 0.2504 | 0 |
| 110 | 1.7952 | 1.0221 | 0.4306 | 0 |

P(A) is taken with all proved wall words in the block, as in the report; with canonical words only, P(A) for rule 4 would be 0.6441.
- L|A = 0 (report max. 3.3·10⁻¹⁶): **correct** (own max. 3.2·10⁻¹⁶).
- All 88 classes, k = 4, ε ∈ {0.001, 0.01}, L and e: **correct** (|Δ| ≤ 5·10⁻¹⁵ and 4·10⁻¹⁴ respectively; [`rauschen_88_n10_k4.csv`](automata_code/rauschen_88_n10_k4.csv)).
- Residual ≤ 5.8·10⁻¹⁴: own values ≤ 3.6·10⁻¹⁵.
- Table 6, largest slope at n = 8/10 (rule 4: 0.257/0.257; rule 108: 0.139/0.140; rule 30: 0.051/0.085): **correct**.
- Table 5, rule 4: e(10⁻⁴) = 1.000 and e(0.25) = 0.823: **correct** (0.9997 and 0.8230). The curves of rule 4 for n = 8 and 10 differ by at most 2·10⁻⁶ ([`rauschen_eps_gitter_k4.csv`](automata_code/rauschen_eps_gitter_k4.csv)).
- Group medians at n = 12: not recomputed. The pattern at n = 10 agrees, with the same nine exceptions (B6).
- Not recomputed: Table 7 (multi-step leak), Table 8 (local measures), the values at n = 12, the transient lengths in [`eq_check.csv`](../automata/eq_check.csv).

## 5. Note against report, sentence by sentence
- "39 of the 88 classes have walls": agrees with the report and the verification.
- "Length 1 to 4; each is proved, and all shorter words are refuted": correct.
- "In 48 classes every word up to length 20 is refuted": agrees with the report; verified up to 12. Correct now: in 49 classes, rule 37 included.
- "For all 87 decided classes …": outdated, now all 88 up to length 20 (B1). "Walls exist exactly for …" needs the addition from B7.
- "In all wall classes, after 1000 steps every cell is a wall or part of a compartment": correct, but self-evident (B9).
- "6538 compartments … Everything outside was re-randomized, and no trajectory changed": the number agrees with the report. Re-randomization was done only outside the wall words, and the result follows from the definition (B9).
- "16 … 14 … 9 …, mostly with period 2": correct (B10 as an imprecision).
- "up to 49 cells, with inner periods up to 396 and a few above 1000": sample, partly misread (B4).
- "20 cells … 4894 distinct cycles … about 10.5 bit": correct (B12 as an imprecision).
- "deaf to the outside and, by Theorem 8, in a loop": correct.
- "On rings up to 12 cells … exactly zero": the value is correct, the wording is imprecise (B5).
- "Over several steps it grows only because the noise destroys walls": correct; without noise, L_s|A = 0 for all s.
- "In wall classes the leak falls with ε; without walls it stays at about 0.7 bit": correct only as a median (B6).
- "The self-share changes smoothly with ε … no sharp transition": correct on finite rings; it is necessarily so (B9).
- "Rule 37 is open … from length 9 on, words such as 1⁹ and 0¹¹ survive every attempt": false (B1).
- "No left extension up to 22 cells penetrates … deeper than 5 cells": correct, but misleading (B3).
- "The literature lists rule 37 as sensitive": correct (Prop. 6, 11, Table I). "The case is not decided here" is outdated.
- Closing paragraph ("almost all are frozen or blink … only for rule 73"): correct.

Does the note say more than the evidence supports? Yes, in three places:
- the "exactly" without the caveat about the literature (B7);
- the sample maxima of rule 73 as properties (B4);
- the medians of the leak as a rule (B6).

In one place it says less than is now established: rule 37 (B1).

## 6. Proposed text for the note's items (replacement text)
- **Walls.** 39 of the 88 classes have walls. The shortest wall words have length 1 to 4; each is proved, and all shorter words are refuted. In the remaining 49 classes every word up to length 20 is refuted. This agrees with the published classification: walls exist for the equicontinuous and almost equicontinuous rules (Kůrka 1997; Schüle and Stoop 2012). That longer words are not walls is stated there only with a sketched proof.
- **Compartments.** Between two walls lies a compartment. Its trajectory depends only on itself and the wall words; this follows from the definition and has been checked on 6538 compartments. In 16 classes everything is wall after 1000 steps, in 14 the compartments are frozen, in 9 there are periodic compartments, mostly blinking with period 2.
- **Rule 73 is the exception.** In runs on 2000 cells its compartments grow to several dozen cells, with periods from 2 to far above 1000 steps. An isolated compartment of 20 cells has 4894 distinct cycles. With a random start, the choice of cycle permanently fixes 10.5 bit of the initial state, without anything ever coming in from outside. These are perspectives with self-dependence, deaf to the outside and, by Theorem 8, in a loop.
- **Noise.** On rings of up to 12 cells, every cell flips independently with probability ε. If the edge cells of a block are themselves walls, its one-step leak conditional on this is exactly zero; this follows from the definition. Over several steps it grows, because the noise destroys walls. In most wall classes the leak falls roughly in proportion to ε; nine wall classes with blinking compartments keep up to 0.8 bit at ε = 0.001. Without walls the median leak is about 0.7 bit. The self-share changes smoothly with ε, as is to be expected on finite rings, and the curves do not get steeper with the ring size.
- **Rule 37 has no wall up to length 20.** The candidates 1⁹ and 0¹¹ already fall to extensions of 14 to 42 cells. The reason is a traveling wave with spatial period 21: every 8 steps its front pushes one cell further into every homogeneous region, so no homogeneous word is a wall, however long. That rule 37 is wall-free for all word lengths, as Schüle and Stoop write, is not proved by this, but all computations support it.

## 7. Files (all in [`automata_code/`](automata_code/))
- Code: [`wallprove.c`](automata_code/wallprove.c), [`refute_bs.c`](automata_code/refute_bs.c), [`r37_ringcycles.c`](automata_code/r37_ringcycles.c), [`r73_compartment.c`](automata_code/r73_compartment.c), [`abteile_pruefer.py`](automata_code/abteile_pruefer.py), [`rauschen_pruefer.py`](automata_code/rauschen_pruefer.py), [`r37_front_beweis.py`](automata_code/r37_front_beweis.py), [`r37_zusatz.py`](automata_code/r37_zusatz.py), [`r37_hintergruende.py`](automata_code/r37_hintergruende.py), [`pipeline_pruefer.py`](automata_code/pipeline_pruefer.py) (invocations).
- Part 1: [`walls_proof_39.csv`](automata_code/walls_proof_39.csv), [`minimality_refutation.csv`](automata_code/minimality_refutation.csv), [`completeness_mmin.csv`](automata_code/completeness_mmin.csv), [`canonical_walls.json`](automata_code/canonical_walls.json), [`nowall_L12_refutation.csv`](automata_code/nowall_L12_refutation.csv), [`k1k2_check.csv`](automata_code/k1k2_check.csv), folders [`minimal/`](automata_code/minimal/), [`nowall/`](automata_code/nowall/), [`canon/`](automata_code/canon/).
- Part 2: folder [`r37/`](automata_code/r37/) (logs, open pairs, templates, witnesses; large files gzipped; the witness files `*.witness*`, about 160 MB, are not included in this repository, and the scripts in `automata_code/` regenerate them), [`r37_zeugen_kompakt.json`](automata_code/r37_zeugen_kompakt.json), [`r37_candidates_wave_witnesses.json`](automata_code/r37_candidates_wave_witnesses.json), [`out_r37_ringcycles_3_22.txt`](automata_code/out_r37_ringcycles_3_22.txt), `schuele_stoop_fulltext.txt` (not included in this repository).
- Part 3: [`rule73_compartment_cycles_pruefer.csv`](automata_code/rule73_compartment_cycles_pruefer.csv), [`abteile_pruefer_summary.csv`](automata_code/abteile_pruefer_summary.csv), [`abteile_pruefer_73_108_33.json`](automata_code/abteile_pruefer_73_108_33.json).
- Part 4: [`rauschen_n10_eps001_vergleich.csv`](automata_code/rauschen_n10_eps001_vergleich.csv), [`rauschen_eps_gitter_k4.csv`](automata_code/rauschen_eps_gitter_k4.csv), [`rauschen_88_n10_k4.csv`](automata_code/rauschen_88_n10_k4.csv), `pi_rule*_n10_eps0.01.npy` (not included in this repository).
