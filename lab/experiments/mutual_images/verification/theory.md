# Verification report on [`../proofs/proofs.md`](../proofs/proofs.md) (mutual images)

As of 24 December 2026. Checked: the first version of [`../proofs/proofs.md`](../proofs/proofs.md) (23 December, 23:14) and its German summary (23 December, 23:08; not in this repository, "the summary" below). Read for comparison: the proof appendices G ([boundary criterion](../../boundary_criterion/proofs/proofs.md)) and C ([self-image](../../self_image/proofs/proofs.md)), with the verification report on C. I took no part in the writing and changed nothing. Verifier: Claude, independent.

---

## 0. Result

**The mathematics of the theorems holds.** In the proofs of the 21 theorems and three lemmas I found no error, not even at the suspicious places (2.3, 4.2, 4.3, 5.2, 6.1 to 6.3, 7.2, 8.1, 8.2). All examples, counterexamples and exhaustive counts come out the same with my own code; one count (6.3) is described wrongly in the text.

**The errors lie in the sentences in words** that the text draws from correct theorems, and once in the claim of a theorem itself (irreversibility in 5.2).

| Kind | Number | Items |
|---|---|---|
| Error | 8 | F1 to F8 |
| Gap | 1 | L1 |
| Imprecision | 14 | U1 to U14 |
| In order (checked specifically) | 6 | O1 to O6 |

The three most important:
- **F1.** "Correlation only through flow, a common source or common noise of the two parts" is false when there is a rest (counterexample with 8 states). Theorem 8.1 itself is correct.
- **F2, F3.** No single image measure obeys all the bounds that section 0, section 10 and the summary state together. And "under a product reference" does not rescue the bound k·A₂.
- **F7.** "News goes one way only" is false by the measure of news that the text uses in 2.1; the twisted swap is the counterexample.

**Beyond the text,** three open points (section 11) are settled:
- **Point 4:** The round trip of free parts is at least q with any rest as well. The text expects the opposite.
- **Point 5:** For q = 9, both p = 27 and p = 81 occur.
- **Point 6:** The bound of 7.3 is attained, for example for q = 3, N = 3.

---

## 1. Procedure

- Every definition read against G and C, every proof followed line by line.
- My own tools (`vt.py`), without the authors' code. Kernels as integer matrices with a common denominator, π as a fraction. Tests for zero, for functional dependence, for sealing and for support conditions are exact; entropies are floating point with tolerance 10⁻⁹ bit.
- Different routes where possible: last visits forward, by the decomposition after the last exit, instead of the augmented chain; statements on windows purely by graph theory; de Bruijn sequences greedily instead of by Lyndon words.
- Exhaustive: all 65 and 2325 irreducible kernels with entries 0, ½, 1 on 3 and 4 states, with all pairs of factors (offsets −3 to 3) and all pairs of windows; all cyclic orders of {0,1}², {0,1,2}², {0,1}×{0,1,2}, {0,1}×{0,1,2,3} and {0,1}³; cycles of length 3 to 7. In addition, my own random families with rational entries.
- Only after that did I run the scripts `m2` to `m6` again in a copy: the outputs are identical up to run times. I did not run `m1` again; its counts in parts A and B are confirmed by my own code.
- Everything ran in the cloud container, one process at a time, `nice -n 10`. Literature not checked.

---

## 2. Findings

### Errors

**F1. The version of 8.1 in words is false.**
- *Places:* 8.1 "In words"; section 0, last point; table row 8.1; correction 4; 10.6; summary, last of the theorems.
- *What is correct:* (c) says only "part 1 open or part 2 open or common noise". (b) assumes conditionally independent coordinates. For worlds with a rest in which the noise is shared between *part 2 and the rest*, the version in words follows from neither.
- *Counterexample* on {0,1}³ (`v5_korrelation.py`): in every step b is set to 0, set to 1 or left as it is, with ⅓ each. r′ takes over the value that was set, with error 1/10, and is a fair coin if b was left. a′ = r.
  - I(Y¹;Y²) = 0.022920 bit at the same time; largest value 0.216 bit at offset 1.
  - No flow: W = 0 exactly in both directions for k = 1 to 8, and the rest does not hear part 2.
  - No common source: part 2 is sealed, so it hears nothing.
  - No common noise of the two parts: their step is a product.

**F2. No image measure obeys all the bounds that are stated.**
- *Places:* section 0, "Cost"; 10.1; summary, "Costs" ("at most the directed information and at most k times the inflow of every cut").
- W (rest held fixed) is bounded by every cut, but *not* by the directed information. In the one-time pad X4, W₁ = 1 bit and the directed information over one step is 0. In my random worlds, 157 and 356 of 1600 checks each violate this bound.
- W̄ under π is bounded by the directed information, but *not* by the outflow (4.2(e) itself).

**F3. "Or under a product reference" does not rescue the bound k·A₂.**
- *Places:* table paragraph of 4.2; correction 2; summary, correction 2. Theorem 4.2(e) is correct: under a product reference it claims only W̄_k(ρ) ≤ W_k(ρ) ≤ I_ρ(E²_{t+k};X_t|E²_t).
- With A₂ under π, as in Definition 4: in the thermometer with ε = 1/10, W̄₁(u) = 1 bit and A₂ = 0.469 bit.
- With A₂ under the same reference it is false as well, from k = 2 on. Counterexample "lock" ("Schleuse"; 16 states, `v3_fluss_privat.py`): part 2 = (b, g) with g ∈ {open, w₁, w₂, w₃}. Open: a′ = b, b is drawn afresh, g goes to a random w. Waiting: a′ is a coin, b stays, g becomes open. Under the uniform distribution 2·A₂(u) = 0.5 < W₂(u) = W̄₂(u) = 0.75 bit.

**F4. "Zero" is not always independent of the reference.**
- *Places:* Definition 3, last point ("Only the exact statements (zero, lossless) are independent of it"); section 10, "What does not follow", fourth point.
- For W and for losslessness it is correct, for W̄ it is not. The text contradicts itself: X4 has W̄ = 0 with a uniform key and 0.188722 bit with (¼, ¾), and 5.2 itself says "P4 depends on the reference".

**F5. A high self-share does not mean that the full image takes long.**
- *Places:* 4.3(a), sentence after the formula ("The more … the longer it needs"); 10.1 ("which is long for a part with a high self-share").
- *Counterexample:* thermometer with ε = 1/1000. e(S₁) = 0.988592, and the full image is there after *one* step. The bound holds with equality, because H(Y²|Y¹) is as small as the inflow: both 0.0114 bit.
- The statement holds only at a fixed H(Y²|Y¹)/I(Y¹_{t+1};X_t). It is the same trap as B1 in the verification report on C.

**F6. In 5.2 one of the five implications can be reversed as it stands.**
- *Place:* "P3 ⇒ P4(ρ) for every product reference ρ … none of the five implications can be reversed".
- If P4(ρ) holds for *every* product reference, then P3 holds. *Proof:* P4(ρ) says Σ_r ρ_R(r)·[P_{(a,b,r)}(Y¹_k=s) − P_{(a,b′,r)}(Y¹_k=s)] = 0 for all a, b, b′, s, k. This is linear in ρ_R; if it holds for all ρ_R with full support, every summand vanishes. ∎
- Only P3 ⇒ P4(ρ) for a *fixed* reference cannot be reversed; X4 shows that.

**F7. The notion of news is not uniform, and by one of the readings 10.4 is false.**
- 2.1 counts as "lossless images of news" cases in which the part that is held is not determined by its *own previous state* (66 and 7404).
- By this measure the twisted swap carries news in *both* directions: Y²_{t+1} is independent of Y²_t, and the inflow is 1 bit per step. "News goes one way at a time" (10.4), "only if nothing new passes between them" (10.2) and "news between the two: none" (table in section 6) are then false.
- Of the 66 and 7404 cases counted, the part that is held reads only the phase in 30 and 1164, so it has entropy rate 0; 30 and 696 lie in deterministic worlds.
- Correct is: no news means *determined by its own past path*, that is, entropy rate 0. Measured against its own state everything can be new (e = 0), and under intervention the difference does cross (5.4(c), 6.2(d)). "Each could have computed it" holds only for someone with a memory beyond the present state.

**F8. Summary: the bound on the self-share is stated without its hypothesis.**
- "If the whole image arrives after k steps, the self-share is at most 1 − (1 − I/H)/k" holds for mutual images (4.3(b)) or for parts of equal size (U6), not in general.
- *Counterexample* (8 states): part 1 = (y, z), y′ = b, z′ = z ⊕ Bern(1/10); part 2 = b, a fresh coin each time. Then k = 1, I = 0, H(Y²) = 1, and the formula demands e ≤ 0; in fact e = 0.346834.

### Gap

**L1. Closing remark of 8.2: "within conditionally independent networks it holds, by 8.1(b) and 8.2(b)".** 8.2(b) assumes that the *whole* rest is autonomous. In a general network the rest can hear the parts; then it does not screen off (8.2(c)). A step is missing.
- *Repair:* Let there be no directed path between 1 and 2. Put C = An(1) ∩ An(2). C contains all its parents, so it is autonomous, and 1, 2 ∉ C. The coordinates An(1)∖C hear only themselves and C, and likewise An(2)∖C. The factor An(1) ∪ An(2) is sealed and irreducible. 8.2(b) with the parts An(1)∖C and An(2)∖C and the source C gives the screening by the *path* of C. If C is empty, 8.1(b) applies. ∎

### Imprecisions

- **U1. "The smallest example has four states"** (section 0, 10.3, summary) needs the addition "with at least two values on each side". Otherwise two states suffice, A₁ = {a}, A₂ = {b}, with constant images and h(K) = 2/3 bit; on 3 and 4 states there are 630 and 73,980 such pairs with h(K) > 0. "The smallest randomness … 0.4 bit" also holds only for s = ½: in general h(K) = h(s)/(4 − 3s), which tends to 0 as s → 0 and is larger at s = 0.7 (0.4638).
- **U2. "What stays outside both images is how long the other stayed"** (10.3, table in section 6) holds only for what the exit state does not fix. Example: a₁ → {a₁, b₁}, b₁ → a₂ → c → b₂ → a₁ with windows {a₁, a₂} and {b₁, c, b₂}, h(K) = 1/3 bit. Both last visits are held without loss, and window 1 also reads off the duration (1 or 2 steps). In the deterministic 4-cycle nothing at all stays outside.
- **U3. The contrast in 10.3 is skewed.** "Mutual lossless images need a world without randomness" is not false only for windows but, by 2.3(i), already for simultaneous parts. The difference is the *periodicity*. The same goes for "only in a clockwork" and for the last paragraph of the summary.
- **U4. "Counted in handovers … the two cases coincide"** (10.3) goes too far. The pair of latest exit states is *a special case* of 2.3: a clock of length 2p on which one component changes per handover. It runs through 2p of the p² pairs, so it is free only for p = 2. The de Bruijn world with q = 3 does not arise in this way.
- **U5. 8.2(d): "mutually lossless parts are correlated in this way"** is not correct for free parts. They have no common part, and in the twisted swap I(Y¹_t;Y²_t) = 0. They are correlated at an offset, through flow.
- **U6. 2.2(b) and 4.3(b) are too narrow.** If |Σ₁| = |Σ₂| and the image is lossless, f is by 2.1(b) a surjection between sets of equal size, hence bijective; a uniform distribution is not needed (36,744 cases on 4 states, no exception). So the bound of 4.3(b) also holds *one way* for parts of equal size, because H(Y²) = H(Y¹) ≥ I(Y¹_{t+1};X_t).
- **U7. 6.3, recomputed numbers.** Among the 390 and 32,550 (ordered) covering pairs, exactly one window determines the whole sojourn in 258 and 15,072, not in 129 and 7536. The script counts only "window 1 yes, window 2 no".
- **U8. Definition 3 calls W̄(π) an image "under intervention" and an average over interventions.** But W̄(π) holds only Y¹ fixed. In the two thermometers nobody hears part 2, no intervention on part 2 changes part 1, and yet W̄₁ = 0.00685529 bit. An image under intervention is W, or W̄ with a product reference.
- **U9. Definition 1: "For a target in the past there is no weaker, 'sufficient' notion".** C Def. 2 defines it only for the future; it can be defined here as well: I(Y²_t;X_{t+k}|Y¹_{t+k}) = 0. Better: "is not considered here".
- **U10. Missing qualifications in 10.1, 10.6 and section 0.**
  - "Sealed perspectives hold nothing of each other" holds under intervention. Under π the sealed e of the thermometer knows 0.531 bit about y, and a sealed part always holds its own coarsenings.
  - "Correlation, which needs no listening": what is meant is listening *to each other*. A common source must be heard by both.
  - "A pure common source screens them off": by its path, not by its present state (0.367628 bit remain).
- **U11. Sojourn and visit.** In 5.4(e), "the world leaves A₂ at the next step" makes t the last time of a sojourn only for covering windows; with a rest the world can return to A₂, and by Definition 6 the sojourn goes on. The theorem itself is correct. 10.3 says "the other's whole last visit"; "sojourn" is meant.
- **U12. 4.3 tacitly assumes Z₁ > 0.** For a sealed part 1 the expression is 0/0, and for I(Y¹_{t+1};X_t) = 0, e is undefined (G 1.1).
- **U13. Two shortened sentences in section 10.** "Exactly between readings of one clock" (10.2): what is needed are delayed, renamed copies; c mod 4 and c mod 6 read one clock and do not hold each other. "The statements on windows are under the actual dynamics, except 6.2(d)": 5.4(d) is a statement about interventions as well.
- **U14. The summary against `proofs.md`.**
  - "Every theorem is … recomputed exactly (all kernels …)": entropies are floating point, and sections 5, 7 and 8.2 rest on random families and examples.
  - Correction 6 (automata part) is missing in `proofs.md`. It is correct and can be sharpened: with independent flip noise on every cell, K is strictly positive; then by Lemma 1.1 every *one-way* image is lossy too at every offset k ≠ 0, and for free parts also at k = 0.

### In order (checked specifically)

- **O1. Definitions.** Well defined and compatible with G Def. 1 to 4 and C Def. 1 to 5, except for U8, U9, U12. A product reference has full support on all of Ω, as the verification report on C requires.
- **O2. 2.3.** Entropy rate 0 of the parts with h(K) = 1/3 bit of the world, "two readings of one clock", impossibility for d = 1: the proof has no gap, for negative offsets as well; no violation in 270 and 6246 triples and in 20,886 triples from 123 random periodic kernels of my own.
- **O3. 4.2(e).** The counterexample (A₂ = 0, W̄₁ = 0.00685529) and the bound with the extra term are correct. My random worlds violate the naive bound in 35 and 3 of 1600 checks each, the corrected one never.
- **O4. 6.2.** Lossless in both directions in spite of randomness and aperiodicity; 4-cycle with one lazy state: π = (2/5, 1/5, 1/5, 1/5), h(K) = 0.4 bit, losses 0 and 0. The deterministic circulation of the exit states is proved and confirmed in all 74,460 pairs on 4 states. The 192 pairs with two values on each side are exactly the lazy cycles.
- **O5. 7.2.** de Bruijn worlds recomputed for the seven pairs (q, N) of the text, and for (5, 2) in addition.
- **O6. 8.1, 8.2(b).** Hypotheses sufficient. Irreducibility is really needed in step 2 of 8.2(b) (uniqueness of π); without it the statement would be false, for instance for two autonomous flip bits that are started coupled.

### Open points that can be closed

**E1 (point 4). The round trip of free parts is at least q, with any rest.**
Let two free factors be mutually lossless with m ≠ 0, q = |Σ₁|. Then |m| ≥ q, with equality only for even q and k ≡ l ≡ q/2 (mod q).
*Proof.*
1. By 2.3(d), Yⁱ_t = u_i(C_t) with a clock of length P. Let p be as in 2.5(b): p | P, p | m, u₁(c+p) = φ(u₁(c)), u₂(c+p) = fφf⁻¹(u₂(c)).
2. The shift by p splits ℤ_P into p orbits. The pair map (u₁, u₂) maps each of them onto an orbit of φ × fφf⁻¹ and is onto because the parts are free. So φ × fφf⁻¹ has at most p orbits on Σ₁ × Σ₂.
3. To every φ-cycle of length ℓ belong the ℓ² pairs (a, f(a′)) with a, a′ from this cycle; they form ℓ orbits. Together these are at least Σℓ = q orbits. So p ≥ q.
4. If p = q, there are no further orbits; then φ is a single q-cycle, and (u₁, u₂) has the period q². The pair map on ℤ_{q²} is onto, hence bijective, and 2.5(c) applies. ∎

This generalizes 2.5(b) and gives 2.4(b) (q ≤ 2) at once. Recomputed: all sequences over 2 letters with P ≤ 14 and over 3 letters with P ≤ 12. With a rest, round trips smaller than q² are possible for odd q: the sequence 000211102221 (q = 3, P = 12) has p = 4 and k = l = 2.

**E2 (point 6). The bound p ≥ q^{N−1} of 7.3 is attained.**
- q = 3, N = 3: world cycle of length 27 from the sequence 000001020111112101222220212, parts at the positions 0, 3, 6; p = 9, all round trips 9.
- q = 2, N = 4: sequence 0000010011111011, positions 0, 2, 4, 6; p = 8.
- Likewise N = 3 with q = 4, 5, 6 (`out_v2.txt`). For q = 2, N = 3 there is no solution, as in the text.

**E3 (point 5). For q = 9, p = 27 and p = 81 occur.** For p = 27 a sequence of length 81 with k = 3, l = 24 is in `out_v2b.txt`; a de Bruijn sequence has p = 81.

---

## 3. Verdict per theorem

| Theorem | Verdict | Finding |
|---|---|---|
| Lemma 1.1, 1.2, 1.3 | correct | O1 |
| 2.1 | correct; the count "news" is named wrongly | F7 |
| 2.2 | correct; (b) too narrow | U6 |
| 2.3 | correct, (a) to (i) | O2, F7 (interpretation) |
| 2.4 | correct | E1 |
| 2.5 | correct | E1, E3 |
| 3.1 | correct | – |
| 4.1 | correct | – |
| 4.2 | correct, (a) to (e); table paragraph false | O3, F2, F3 |
| 4.3 | inequalities correct and sharp; conclusion in words false; boundary case missing | F5, U6, U12 |
| 5.1 | correct | – |
| 5.2 | implications and X1 to X5 correct; irreversibility worded wrongly | F6 |
| 5.3 | correct | – |
| 5.4 | correct; one example in (e) only for covering windows | U11 |
| 6.1 | correct | – |
| 6.2 | correct | O4, U1 |
| 6.3 | correct; two numbers described wrongly | U7 |
| 7.1 | correct | – |
| 7.2 | correct | O5 |
| 7.3 | correct; attainment of the bound now settled | E2 |
| 8.1 | (a) to (c) correct; "In words" false | F1 |
| 8.2 | correct; (d) last sentence imprecise; closing remark with a gap | L1, U5 |

### Section 10 ("strong thesis")

| Point | Verdict |
|---|---|
| 1 "I would have to listen to you" | the core follows from 2.1(c) and 6.1(c). Too far: bounds for "every image" (F2), "long for a high self-share" (F5), "hold nothing" (U10) |
| 2 only without news | follows only with "new against the part's own past path" (F7); "exactly" too strong (U13) |
| 3 windows | core statement correct (6.2, 6.3). Skewed: contrast "without randomness" (U3), "coincide" (U4), duration (U2), "smallest" (U1) |
| 4 news one way only | false with the measure of 2.1; with "entropy rate > 0" and k ≥ 1, l ≥ 0 it follows from 2.3(d) (F7) |
| 5 what is private | follows from 5.1 to 5.4 |
| 6 correlation is not access | the separation is correct; the list of causes is incomplete (F1, U10) |
| What does not follow | suitably restrained; point 4 false for W̄ = 0 (F4) |

The section makes no statement about experience; that is as it should be.

---

## 4. My own computations

| Subject | Result |
|---|---|
| 2.1 to 2.4, 3.1, 4.3(b), 3 and 4 states | 7280 and 3,189,900 triples, no violation. All counts of the text confirmed: 647/122,361 lossless, 96/8814 with k ≥ 1, 632/42,990 mutual, 270/6246 with m ≠ 0, 24/720 different, 144 with h(K) > 0, 5/147 at (1,1), 12 free, 63/1479 with k, l ≥ 1 |
| Cycles of length 3 to 7 | 10, 42, 251, 1100, 6126 mutual pairs, as in the text |
| 2.5, 7.3 | 2 of 6, 1296 of 40,320, 288 of 5040 orders; solutions for p = q: 8, 0, 512, 0, 62,208; construction for q = 2 to 10 |
| 4.1 to 4.3 | 18,600 + 1600 + 1600 checks, 2400 cuts and 368 light-cone checks on {0,1}⁴, no violation |
| 5.1 to 5.4 | 1850 random worlds, 4080 checks of 5.3 (also with an arbitrary reference and with π), no violation; X1 to X5 confirmed |
| 6.1 to 6.3 | 780 and 116,250 pairs exactly, 126,016 random ones on 5 and 6 states (6.1(a) on 5 only), 150 constructed worlds, no violation; all examples of the table confirmed |
| 8.1, 8.2 | 1836 correlated, 1698/1698 open, 4 common noise only, 18 pairs of hulls; all values of the table and the sequence T = 0 to 10 confirmed |

Not recomputed: the counts in the authors' random families with my own code (they depend on the random generator).

---

## 5. What has to be corrected in the text

1. **8.1 "In words", section 0, table row 8.1, correction 4, 10.6 (F1).** New: *"In words, for a world without a rest: two free parts are correlated only if one hears the other or their transitions share randomness in the same step. In a network with conditionally independent coordinates: only if there is a directed path between them or a common ancestor. With a rest and common noise there is a further way: part 2 and the rest share randomness in one step, and part 1 later hears the rest; then nothing flows from part to part, and there is no common source."*
2. **Section 0 "Cost", 10.1 (F2).** New: *"Under π, the image with the rest held fixed, W, is bounded by k times the inflow of every cut between the parts, in particular by the inflow of the holder and the outflow of the part held, but not by the directed information given part 1 alone (one-time pad). The averaged image is bounded by the directed information and by the inflow of the holder, not by the outflow."*
3. **4.2 table paragraph, correction 2 (F3).** New: *"Correct is $\bar W_k\le I(R_t;Y^2_t\mid Y^1_t)+kA_2$ under π. Under a product reference, $\bar W_k(\rho)\le I_\rho(E^2_{t+k};X_t\mid E^2_t)$; this is not bounded by k times the one-step outflow."*
4. **Definition 3, last point, and section 10, fourth point of the list (F4).** New: *"Only $W_k=0$, losslessness and never-separation are independent of the reference (full support assumed); $\bar W_k=0$ is not (X4)."*
5. **4.3(a) and 10.1 (F5).** New: *"At a given ratio $H(Y^2\mid Y^1)/I(Y^1_{t+1};X_t)$, a higher self-share means a longer delay. The self-share alone says nothing: the thermometer with ε = 1/1000 has e = 0.9886 and a complete image after one step."*
6. **5.2 (F6).** New: *"P3 ⇒ P4(ρ) for each fixed product reference ρ. None of the five implications can be reversed; P4(ρ) for all product references together is equivalent to P3."* Take over the proof from F6.
7. **2.1 recomputation, 2.3 interpretation, table in section 6, 10.2, 10.4 (F7).** Define "news" once: *"A part carries news if its process has positive entropy rate, that is, if it is not determined by its own past."* In 2.1, rename the numbers 66 and 7404 as *"the part that is held is not determined by its own previous state"*. In 10.2: *"… only if nothing passes between them that is not determined by each part's own past path. Relative to a part's present state all of it can be new (twisted swap: e = 0, inflow 1 bit)."*
8. **Summary, "Costs" (F2, F8).** New (in German there): with the rest held fixed, an image under π is at most k times the inflow of every cut between the parts; the image averaged over the rest is at most the directed information. If two parts hold each other without loss or are of equal size, and the whole image arrives after k steps, the self-share of the holder is at most 1 − (1 − I/H)/k.
9. **Summary, corrections 2 and 4, last point of the theorems (F1, F3).** Change according to 1 and 3.
10. **8.2, closing remark (L1).** Insert the proof from L1, or restrict the sentence to 8.1(b).
11. **Section 0, 6.2(e), 10.3, summary (U1).** "The smallest example *in which each image takes at least two values*"; in addition *"h(K) = h(s)/(4 − 3s) for one lazy state with staying probability s."*
12. **10.3 and table in section 6 (U2, U3, U4, U11).**
    - *"What stays outside both images is what the exit state does not fix of the duration and the inside of the sojourn."*
    - *"Mutual lossless images need a periodic world" is false for windows. Neither form needs a world without randomness (2.3(i)).*
    - *"Counted in handovers, the windows case is a special case of 2.3."*
    - Change "last visit" to "sojourn" where the whole sojourn is meant.
13. **8.2(d) (U5).** Replace the last sentence: *"Mutually lossless parts are readings of one clock too; if they are free, they have no common part and may be independent at equal times (twisted swap)."*
14. **2.2(b), 4.3(b) (U6).** "for instance if $|\Sigma_1|=|\Sigma_2|$" without the uniform distribution; extend 4.3(b) by the one-way case.
15. **6.3 (U7).** "in 258 and 15,072 of the ordered pairs exactly one of them does".
16. **Smaller points (U8 to U14).** Do not call W̄(π) "under intervention"; "sufficient" in Definition 1; additions in 10.1, 10.2 and 10.6; refer 5.4(e) to covering windows or delete the first example; assume Z₁ > 0 in 4.3; summary on the precision of the computations; take the automata point into `proofs.md`.
17. **Section 11.** Delete points 4 and 6, answer point 5 for q = 9, take over E1 to E3 as theorems. In 7.3 change "whether it is attained for N ≥ 3 is open". It remains open for which (q, N) the bound is attained and which p occur in general.

---

## 6. Files ([`theory_code/`](theory_code/))

| File | Content | Output |
|---|---|---|
| `vt.py` | my own tools | – |
| `v1_zustand.py` | sections 2, 3 and 4.3(b), exhaustive | `out_v1.txt` |
| `v2_uhren.py` | 2.5, 4.3(c), 7.1 to 7.3, E1, E2 | `out_v2.txt` |
| `v2b_rest.py` | E3, random periodic kernels, examples for 2.3 and 2.4 | `out_v2b.txt` |
| `v3_fluss_privat.py` | sections 4 and 5, counterexamples F2, F3, F8 | `out_v3.txt` |
| `v4_fenster.py` | section 6, 5.4(e), U1, U2, U7 | `out_v4.txt` |
| `v5_korrelation.py` | section 8, counterexample F1 | `out_v5.txt` |
| `v6_kreise.py` | cycles of length 3 to 7 | `out_v6.txt` |
| `vergleich/` | copy of the authors' scripts `m2` to `m6` with their new outputs; not in this repository | – |
| `v7_nachpruefung.py`, `v7b_zaehlungen.py` | re-check (section 7) | `out_v7.txt`, `out_v7b.txt` |
| `vergleich/nachpruefung/` | copy of `m1`, `m4`, `m7`, `m7b` with their new outputs; not in this repository | – |

Each script of mine runs in the folder `theory_code/` with `python3 <script>.py` and needs numpy.

---

## 7. Re-check

24 December 2026, same verifier. Read: the German list of changes (02:42; not in this repository), the passages in `proofs.md` (02:40) that it names, and the whole summary (02:42). Sections 0 to 6 above refer to the first version.

**Result.** All 8 errors, the gap and the 14 imprecisions are answered correctly. All new theorems and their proofs are correct. The corrections introduced no new mathematical errors, but three imprecisions in the wording (N1 to N3); in addition there are outdated remarks (N4).

**Computation.** New: `v7_nachpruefung.py` and `v7b_zaehlungen.py`, my own code. After that I ran the authors' scripts `m1`, `m4`, `m7`, `m7b` in a copy: the outputs are identical up to run times.

**Two limits.** That the proofs of the first version are otherwise unchanged I compared while reading, not by machine. I read the literature verdicts against [`../literature.md`](../literature.md), not against the sources.

### 7.1 Answers to the findings

| Finding | Verdict | Remark |
|---|---|---|
| F1 | answered correctly | The version with hulls follows from 8.1(a) and is better than my proposal. |
| F2 | answered correctly | Every row of the overview in 4.2 is correct. |
| F3 | answered correctly | replaced by 4.2(f), see 7.2 |
| F4 | answered correctly | – |
| F5 | answered correctly | – |
| F6 | answered correctly | As many linearly independent references as the rest has states suffice; correct. |
| F7 | answered correctly | 36 and 6240 confirmed; with Definition 7, 10.4 is a theorem |
| F8 | answered correctly | – |
| L1 | answered correctly | proof complete |
| U1 to U14 | answered correctly | U7: 258 and 15,072 confirmed, "neither" 120 and 17,394 is correct. U14 with a remainder, N2 |
| E1 to E3 | taken over correctly | The additions in 2.6(b) (q² divides P) are correct and were needed. |

### 7.2 New statements

| Statement | Proof | My own computation |
|---|---|---|
| Definition 7, Lemma 1.4 | correct. (i) ⇒ (ii): each of the j summands has at least i + 1 predecessors in the condition; (ii) ⇒ (iii): K^N is strictly positive in every cyclic class | all 260 and 32,550 factors on 3 and 4 states, 11 and 231 without news. Entropy rate 0 determined exactly by a subset automaton, hence independently of the phase. Inequality: 10,800 checks. No violation |
| 2.1(e) | correct | 60 strictly positive kernels, all pairs of factors, k = 1 to 3 |
| 2.2(b), 4.3(b) widened | correct | 36,744 and 2097 cases on 4 states |
| 2.6(a), (b) | correct | see E1; on 4 states 144 free triples, no violation |
| 2.6(c) | correct | 18 states, irreducible, period 12, h(K) = 0.5 bit, p = 4, offsets 2, 6, 10 |
| 2.7(a) | correct | complete for q = 2, 3; random worlds for q = 4 to 9 |
| 2.7(b), (c) | correct | all witnesses and the sequence for q = 10 confirmed |
| 2.7(d) | correct, the conclusion for k = 1 as well | as (a), and all witnesses with p < q² |
| 4.2(f) | correct; holds for every distribution | 3200 checks with arbitrary ν, both cuts; lock: 0.25 and 0.75 |
| 5.2, equivalence | correct | – |
| 7.4(a) | correct | (3,3), (2,4), (2,5) computed anew; (4,3), (5,3), (6,3) from E2 |
| 7.4(b), (c) | correct; the argument of the literature check is correct | (2,3), (2,4), (3,3) over all positions. (2,5) over *all* 1365 sets of positions, odd ones included: solutions only for 15 even ones, 10,240 together |
| 8.1(d), "In words" | correct | hulls (a, r) and b free, their step not a product; h(K) = 1.66215 bit. X4: hulls (a, b ⊕ r) and b, step a product |
| 8.2, remark on networks | correct | 6 networks on {0,1}⁵ with a listener to both parts: I(Y¹;Y² \| path of C) falls to zero with growing length |
| 1.5, terms | correct | agrees with findings 2, 3 and 11 of the verification report on the automata |
| "Literature status" | agrees with the table in `literature.md` | Cooper and Graham, Bradley, Niemiro and Rajkowski are reported as the literature check judges them |

### 7.3 What arose or remained during the correction

- **N1 (imprecision). 2.5(d), added sentence:** "For odd composite q, values of p strictly between q and q² occur (2.7)". 2.7 shows this only for q = 9; section 11, point 5, itself lists the general case as open. *New:* "For q = 9 the value p = 27, strictly between q and q², occurs (2.7(b)); for other odd composite q this is open."
- **N2 (imprecision). Summary, first point:** "If every transition is noisy, no image at an offset is lossless." Read in this way it is false: in the thermometer, named two sentences earlier, every transition is random, and the image is lossless. What is needed is a strictly positive kernel. *New:* "If every state can be reached from every state in one step (strictly positive kernel), no image at an offset is lossless."
- **N3 (imprecision). "Nonzero round trip" is missing in three places.** The summary (second point, "In aperiodic worlds this never happens", and the closing paragraph) and the first sentences of 10.2 ("only if neither carries news") and of 10.3 say it without this hypothesis. With round trip zero it is not correct: in the aperiodic thermometer the offsets (1, −1) are mutually lossless, and both parts carry news (2.3, second remark). *New:* add "with a nonzero round trip".
- **N4 (remarks).** "Not yet re-read by a second reader" (header, section 0, 2.6, 2.7, 7.4, section 10, point 13 in section 11, summary) is outdated with this re-check. The sentence in section 10 that the verifier checked the points against the theorems was true of the first version; it is now true of this one as well, with N3.

Apart from that, no correction damaged anything beside it. Section 10 now follows from the theorems, with the addition from N3. The summary agrees with `proofs.md` except for N2 and N3.

**Closing verdict:** The text can be relied on: all 24 theorems and four lemmas with their proofs are correct; before it is passed on, only the wordings N1 to N3 need to be changed.
