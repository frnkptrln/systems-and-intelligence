# Independent verification of the theorems and the note

As of 15 December 2026 · independent verification; not involved in writing the texts checked

The verifier read the German originals of the note, the proofs and the literature check. Line references such as "N l. 72" or "S l. 444" point at lines of the German note and proofs, which are not in this repository; there the finding labels and the theorem numbers identify the places in the English texts. References to the literature check ("B l. …") also hold for [`../literature.md`](../literature.md), which keeps the line numbering of its original. The findings were worked into the proofs and the note after this report was written.

## 0. Subject, method, limits

- **Checked:**
  - [`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md) without the section "Automata";
  - [`../proofs/proofs.md`](../proofs/proofs.md);
  - [`../literature.md`](../literature.md);
  - as background, the section "Definition" of [`../README.md`](../README.md#definition) and the literature review of 14 December 2026 (not in this repository).
- **Scripts not my own:** I read the author's check scripts only to determine the sampling class of 7.3. Everything was recomputed with my own code.
- **My own code:** [`theory_code/plib.py`](theory_code/plib.py) and `c1_…` to `c9_…`, outputs in `theory_code/out_c*.txt`.
  - Nothing is imported from [`../proofs/checks/lib.py`](../proofs/checks/lib.py).
  - I compute kernels, π, hitting and trace kernels, and all independence tests with exact fractions.
  - I compute entropies with mpmath to 50 digits, and in the bulk runs with float64.
- **Routes other than the author's:**
  - I computed F_A directly as H(E_0 | Z_0, Z_1), via the conditioned (Doob-transformed) excursion chain. This needs neither the Kac formula nor the identity. As a control, I enumerated the return words explicitly.
  - I checked (O) in two ways: via the support of L_0 from the Green matrix, and via an exact test of the conditional independence of Z_1 and L_0.
  - I computed joint trace laws of several windows via an absorbing system of equations on (state, progress of the prefixes). The door formula and the trace kernel are not used for this.
- **Literature:** not researched anew. I looked up only one source, via alphaXiv: Pawłowski et al. 2009, arXiv:0905.2292 (finding S8).
- **Verdicts:** *holds*, *gap* (fixable), *error* (with counterexample). For the note, *imprecision*, *overreach* and *confirmed* are added.
- **Line references:** "N l. 72" means line 72 of the note, "S l. 444" line 444 of proofs.md, "B l. 154" line 154 of literature.md.

---

## 1. The most serious findings

1. **Theorem 6 is used outside its condition (N1).**
   - Theorem 6 holds only for a fixed start.
   - Under the stationary measure, the traces of windows that are each sealed are dependent, in 48 of 48 of my own random kernels.
   - Hence "Alternating perspectives are thus correlated only if at least one of them hears" and "share nothing" are wrong in their present form.
   - "Mutually sealed" (N l. 88) is not sufficient as a condition; counterexample with a remainder R that copies.
2. **Theorem 7 of the note and Theorem 5.1 are wrong for k ≥ 3 (N2).**
   - That every single part is sealed is weaker than no-signaling in the usual multi-party sense.
   - Counterexample: three bits, built like the counterexample for the union in proofs.md 5.6.
   - There, part 3 is information for the pair {1,2}, although every single part is deaf.
3. **Two wrong paraphrases in Theorem 4 of the note (N3, N4).**
   - The equality case is stated too weakly in the note; counterexample with F_A = 0.5 bit.
   - "The sum does not" is wrong per step in the perspective's own time: the sum depends on the window through π(A).
4. **Several statements in Theorem 9 are wrong or too general (N5–N9).**
   - "Ambiguous precisely where sealing is exact" is wrong in both directions.
   - "All graded measures are continuous, with one exception" contradicts proofs.md 7.1(c) and literature.md (verification note 2).
   - "Null set" holds only for nontrivial parts.
   - The global maximum of the self-share almost always lies at a largest possible proper subset.
5. **The novelty of Theorem 6 is not covered by literature.md (L1).** literature.md did not search for it. For two windows, the core is in the ion-channel literature, which literature.md itself cites.
6. **The closing section goes beyond the theorems (S1–S9).**
   - Not covered are "the only formal place", "in the finite case the dynamics singles out no cut" and "Neither 'information for S' nor consciousness explains the Tsirelson bound".
   - An information principle over several parties, information causality, yields the Tsirelson bound in the CHSH case.
7. **What holds:**
   - All computed values in the note are correct. Only the size statement "six states" is outdated (N11).
   - The proofs in proofs.md hold, except 5.1 for k ≥ 3, the Consequence drawn from 7.3, and a side claim in 7.1(b).
   - New: Π_S ≠ 𝓑 already occurs with 5 states, and 5 is the minimum (P10/N11).

---

## 2. Proofs in proofs.md, statement by statement

| No. | Verdict | Reasoning |
|---|---|---|
| 1.1 | holds | (a)⇒(b) via the law of Y_1. (b)⇒(a) by induction. (b)⇔(c) needs π > 0, which is given. The case I(Y_1;X_0) = 0 is handled correctly. |
| 1.2 | holds | The supremum of lumpable refinements is lumpable; the chain argument is correct. 𝓑 ⊑ Π_S follows from (b)⇒(a) for β. The lumpability statement follows from the nesting. |
| 1.3 | holds | Example recomputed (`c6`). The open question about the minimum size is answered: 5 (P10). |
| 1.4 | holds, imprecision | Numbers recomputed. The statement about transfer entropy holds only from memory length 2 on (P8). |
| 2.1 | holds | |
| 2.2 | holds, gap in (iv) | (i)⇔(ii)⇔rank, (iii) and the trace formula are correct. For (iv), A must remain reachable from everywhere after the change (P6). |
| 2.3 | holds | The formula P(Z_1 = a′ \| a, e) = q_{x_m}(a′) is correct, as are the decomposition over N_0 and the support L(a). Counterexamples recomputed. |
| 2.4 | holds, imprecisions | The inequalities via Λ·Q (data processing) are correct. In (b), X is undefined at N_0 = 0; (d) lacks the condition of a positive denominator (P7). |
| 3.1 | holds | See "Key steps of 3.1" below the table. Independently confirmed (Section 3). |
| 3.2 | holds | F_A = 0 means: E_0 is a function of the endpoints. Paths with m ≥ 0 are counted; the direct step counts too. Acyclicity is derived correctly (path from the last A-state to the cycle, laps around it, infinitely many words). |
| 3.3 | holds; interpretation wrong | The chain rule is correct. "The sum itself does not" is wrong (P11 = N4). |
| 4.1 | holds | |
| 4.2 | holds | See "Key steps of 4.2". |
| 4.4 | holds | See "Key steps of 4.4". The statement holds conditional on the start; the "Limits" in proofs.md state this correctly. |
| 5.1 | error for k ≥ 3 | Correct for k = 2. For k ≥ 3 the proof yields only the single-party condition (P1). |
| 5.2 | holds | The numbers of (c) recomputed. |
| 5.3 | holds for PR; gap | The sealing proof is correct. "Every no-signaling box" does not always yield an irreducible kernel (P2). |
| 5.4 | known, not rechecked | |
| 5.5 | holds (k = 2) | |
| 5.6 | holds | The counterexample for the union is at the same time a counterexample to 5.1 for k = 3. |
| 6.1 | holds | |
| 6.2 | holds; addendum imprecise | P9. |
| 6.3 | holds | See "Key steps of 6.3(b)". Recomputed for n = 3 to 9. |
| 7.1 | holds except for (b), last sentence | Continuity correct. "Real-analytic on every stratum" is wrong for C_h (P3). |
| 7.2 | holds; small gap in (b) | P4. |
| 7.3 | examples hold; Consequence wrong | "Generically unique" is unproved; "ambiguous exactly where the sealing is exact" is wrong (P5 = N5). |

**Key steps of 3.1.**
- Path entropy: with Tonelli and {τ > t} ∈ σ(X_0..X_t), −log K(X_t,X_{t+1}) is replaced by H(K(X_t,·)). This is finite because E_a τ < ∞.
- Kac step:
  - μ = π_A on A, because t = 0 is the only time before τ in A.
  - μK − μ = law of X_τ minus π_A; this is zero because π_A T_A = π_A.
  - By uniqueness of the stationary measure, μ = π/π(A) follows.

**Key steps of 4.2.** The entry state is ρ_j-distributed, given the whole past up to the step before. With the strong Markov property, (J_m) is Markov from m = 1 on.

**Key steps of 4.4.**
- Law:
  - An entry into A_j from any z ∉ A_j has probability K(z,A_j)ρ_j(a″) = K(z,a″).
  - Each source is consumed exactly once. Hence the cylinder probabilities are products of kernel entries, and the construction yields the law of the chain.
- Independence: Z^(i) = f(U^i) almost surely, because every window is visited infinitely often. The families U^i are independent, hence so are the traces.
- The remainder R and starts in R are covered.
- Recomputed: no violation in 288 starts (Section 3).

**Key steps of 6.3(b).**
- f permutes the fibers.
- H = Stab(F) has index d. The translates F + j (j < d) cover ℤ_n, because x ∈ F + x; so these are all the fibers, each with |F| = n/d = |H| elements.
- F is H-invariant, hence a union of H-cosets; since |F| = |H| and 0 ∈ F, it follows that F = H = dℤ_n.

### Findings on gaps and errors in proofs.md

**P1 · S ll. 469–474 (5.1), also S l. 22, N l. 5, N l. 74, N l. 138 · error (k ≥ 3).**
- *Quote:* "All parts are sealed if and only if K is no-signaling as a box."
- *Reasoning:*
  - The proof applies 1.1(b) to each σ_i. So it shows only this: the marginal distribution of the next state of each single part depends only on that part's state.
  - No-signaling of a box with k parties requires this for every subset of parties. For k = 2 the two coincide; for k ≥ 3 they do not.
  - Counterexample (`c4`), three bits:
    - b_i′ = b_i ⊕ c_i for i = 1, 2, with c_1, c_2 each Bern(1/4); if b_3 = 0, then c_1 = c_2; if b_3 = 1, they are independent;
    - in addition b_3′ = b_3 ⊕ Bern(1/4).
  - The kernel is irreducible. {1}, {2} and {3} are sealed, {1,2} is not:
    - P(b_1′,b_2′ | 0,0,b_3=0) = (3/4, 0, 0, 1/4);
    - P(b_1′,b_2′ | 0,0,b_3=1) = (9/16, 3/16, 3/16, 1/16).
  - So the box signals from part 3 to the pair {1,2}. This is built the same way as the counterexample in 5.6, which already shows the error.
- *Correction (wording):* "Theorem 5.1. Part i is sealed if and only if the marginal distribution of the next state of part i depends only on ω_i. For k = 2, both parts are sealed if and only if K is no-signaling as a box. For k ≥ 3, K is no-signaling if and only if every union of parts is sealed; that every single part is sealed is weaker (Remark 5.6)."

**P2 · S ll. 489–500 (5.3) · gap.**
- *Quote:* "Let p(a,b|x,y) be a no-signaling box …" (table: "Every no-signaling box as a kernel").
- *Reasoning:*
  - The framework requires irreducible kernels; the construction does not always provide them.
  - Example: the deterministic local box a′ = b′ = 0 makes all states with a = 1 transient.
  - P_1 ⊗ P_2 is not always irreducible, for example with two flip chains of period 2.
  - The author themselves notes the same for the box "a = b" (S l. 543).
- *Correction (wording):* "If P_1 ⊗ P_2 is irreducible and p(·,·|x,y) has full support for every (x,y), then K is irreducible; otherwise the statements hold on the recurrent class."

**P3 · S l. 634 (7.1 b) · error, minor, not in the note.**
- *Quote:* "On every stratum with a fixed zero pattern, these quantities are real-analytic where the denominators are positive." The quantities listed include C_h.
- *Reasoning:*
  - A capacity is a maximum. It is not analytic where an input becomes useless or becomes useful.
  - Counterexample (`c9`): a_1, a_2 → x_1, x_2, x_3 each 1/3; x_1 → (9/10, 1/10), x_2 → (1/10, 9/10), x_3 → (t, 1−t).
  - For all t ∈ (0,1) the zero pattern is the same, and the kernel is irreducible.
  - C_h(t) = 0.531004406 for t = 1/2, 4/5 and 9/10; 0.564172970 at t = 23/25; 0.620927947 at 19/20.
  - So C_h is constant on an interval and not constant beyond it. That is incompatible with analyticity.
- *Correction (wording):* "On every stratum with a fixed zero pattern, h(K), h(T_A), Δ, D and F_A are real-analytic where the denominators are positive; C_h is continuous there, but not necessarily analytic."

**P4 · S l. 668 (7.2 b) · gap.**
- *Quote:* "e(S) is continuous there and takes a continuum of values."
- *Reasoning:*
  - Connectedness of 𝒦∖N is not shown, and there is no family that sweeps over (0,1).
  - For the "cut", two kernels in 𝒦∖N on either side of θ suffice. A value near 1 comes from the c-family (same σ). A value near 0 needs a kernel with I(Y_1;Y_0) = 0 < I(Y_1;X_0) outside N.
- *Correction (wording):* "e(S) is continuous there, comes arbitrarily close to 1 (example below) and takes the value 0 (Y_{t+1} depends only on the environment); so for every θ ∈ (0,1) there are kernels on both sides of the threshold in 𝒦∖N."

**P5 · S l. 703 (Consequence drawn from 7.3), N l. 104 · error and gap.** See N5.

**P6 · S l. 241 (2.2 iv), N l. 48 · gap.**
- *Quote:* "No change in the outside dynamics changes T_A, as long as it preserves K_AA, the exit masses K(a,B) and the door ρ."
- *Reasoning:*
  - The proof needs H′𝟙 = 𝟙, that is, that A is hit almost surely from every state in B.
  - Counterexample (`c8`): in the kernel with a shared door (A = {0,1}), state 3 is made absorbing; the door rows with K(x,A) > 0 remain the same.
  - Then I − K_BB is singular and T_A is not defined. From a = 1 the chain now returns to A only with probability 1/2, previously with probability 1.
- *Correction (wording):* "… as long as it preserves K_AA, the exit masses and the door, and A remains reachable from every state outside."

**P7 · S ll. 130–134 and l. 293 (Definition 4, 2.4 d) · imprecision.**
- *Reasoning:*
  - Under P^do, X is not defined at N_0 = 0. The chain rule in (b) needs a constant X there.
  - (d) "e(A) = ê(A) = 1" holds only with a positive denominator.
- *Correction (wording):*
  - Definition 4: "At N_0 = 0, let X = ⊥ (constant)."
  - (d): "… and e(A) = ê(A) = 1 if the denominator is positive."

**P8 · S l. 213 (1.4) · imprecision.**
- *Quote:* "Transfer-entropy-like quantities (Schreiber 2000) that condition on S's own past are zero here."
- *Reasoning (`c4`):*
  - With memory length 1, the transfer entropy from e to s is I(s_{t+1}; e_t | s_t) = 0.16499629 bit.
  - Only I(Y_{t+1}; X_t | Y_{t−1}, Y_t) is zero.
- *Correction (wording):* "… that condition on at least two steps of S's own past are zero here; with memory length 1 the transfer entropy is 0.16500 bit."

**P9 · S l. 593 (6.2, addendum) · imprecision.**
- *Quote:* "The trace is a function of its own i.i.d. sojourns and independent of everything that is not A's sojourn."
- *Reasoning:*
  - The first state of each excursion depends on the exit state, and that belongs to the sojourn.
  - Trace and excursion contents are therefore not unconditionally independent, only in the sense of the conditional statement of 6.2.
- *Correction (wording):* "The trace is a function of its own i.i.d. sojourns; given these, it is independent of the excursion contents."

**P10 · S l. 200 and l. 752 (1.3, Gaps 11.3), N l. 40 · outdated.**
- *Quote:* "How small an example with Π_S ≠ 𝓑 can be is open."
- *Reasoning:* The minimum is 5 states.
- *Example (`c6`):*
  - u, v ↦ a; x_1, x_2, y ↦ b;
  - u → x_1, x_2 each 1/2; v → y; x_1 → x_1, v each 1/2; x_2 → u; y → x_1 1/4, v 1/4, u 1/2.
  - K(y,·) = ½K(x_1,·) + ½K(x_2,·) holds, and u ∼ v follows from this.
  - Recomputed: irreducible; Π_S = {{u,v},{x_1},{x_2},{y}}; not lumpable, because K(u,{y}) = 0 ≠ 1 = K(v,{y}); 𝓑 consists of single points; the laws of (Y_1..Y_L) from u and from v are equal for L = 1..10.
- *Lower bound (proof):*
  - If Π_S is not lumpable, there are u ∼ v and a class C with K(u,C) ≠ K(v,C).
  - Let ℓ be the label of C, and let C_1..C_r be the Π_S-classes with label ℓ, with label-sequence laws L_j.
  - Equality of the laws from u and v on {Y_1 = ℓ} gives Σ_j (K(u,C_j) − K(v,C_j)) L_j = 0, and the coefficients sum to zero.
  - For r ≤ 2, L_1 = L_2 or K(u,C_1) = K(v,C_1) would follow, a contradiction. So r ≥ 3.
  - With u ≠ v of the same label, one arrives at n ≥ 5. If the label of u and v equals ℓ, a second label is needed in addition.
- *Correction (wording):* proofs.md 11.3: "The smallest example with Π_S ≠ 𝓑 has five states; there is none with fewer (proof: …)." Note l. 40: see N11.

**P11 · S l. 385 (Interpretation of 3.3) · error.** See N4.

---

## 3. Recomputed numbers

All numbers with my own code; location of the output in the last column (`out_c*.txt` in [`theory_code/`](theory_code/)).

| Number | Location | My result | Verdict | Output |
|---|---|---|---|---|
| observed self-share 1, under intervention 0 (4-cycle) | N l. 50 | ê(A) = 1, e(A) = 0 | correct | c7 |
| 1056 of 32,550 | N l. 52 | 1056 (both (O) criteria agree); 2325 irreducible {0,½,1} kernels × 14 windows = 32,550 | correct | c1 |
| h(K) = 0.5 bit | N l. 64 | 0.5 | correct | c1 |
| h(T_A) = 2/3 bit | N l. 64 | 0.666666666666667; T_A = [[0,1],[½,½]] | correct | c1 |
| π(A) = 3/4 | N l. 64 | 3/4, π = (1/4, 1/4, 1/2) | correct | c1 |
| F_A = 0 | N l. 64 | 0.0, directly via the Doob route; for {a}: F_A = 2.0 = h(K)/π(a) | correct | c1 |
| 32,940 pairs up to four states | N l. 66 | 65·6 + 2325·14 = 390 + 32,550 = 32,940 (only {0,½,1} kernels) | correct | c1 |
| residual bound < 10⁻¹² bit | N l. 66 | Not my own bound, not recomputed. The identity is independently confirmed: max. deviation 4.4·10⁻¹⁶ (float, 32,940 pairs) and 1.2·10⁻⁴⁹ (mpmath, 2750 windows on 65 random kernels with 5 and 6 states); the enumeration (5 kernels, up to 60 intermediate states) agrees to ≥ 11 digits | identity confirmed | c1, c2 |
| CHSH 4 / 2.8 / 2 | N ll. 80–82 | 4, 14/5, 2, under intervention and under π; correlators (1,1,1,−1)·v | correct | c4 |
| e = 1 | N ll. 80–82 | 1.0 for both parts in all three kernels; all parts lumpable | correct | c4 |
| I(Y_{t+1};Y_t) = 0.18872 bit | N l. 80 | 0.188721875541 = 1 − h(1/4) | correct | c4 |
| "the same" clause data | N ll. 81–82 | marginal kernels, marginal distributions and I equal; future laws of both parts over 3 steps equal under all 16 interventions | correct | c4 |
| v = 7/10 realizable in quantum mechanics | N l. 81 | a Werner state with weight 0.989949 (≤ 1) and Tsirelson measurements gives the box, max. deviation 1.1·10⁻¹⁶ | correct | c4 |
| v = 1/2 local | N l. 82 | uniform mixture of the 8 deterministic strategies with 3 of 4 hits, exact | correct | c4 |
| e(S) against c: 1 / 0.99997 / 0.99683 / 0.98066 / 0.92875 / 0.78336 | N l. 102 | 1.0 / 0.9999681492 / 0.9968296798 / 0.9806608835 / 0.9287510037 / 0.7833553761; in addition c = 1/1000: 0.9999996815 | correct | c5 |
| "the same single-point partition for every c > 0" | N l. 98 | Π_S and 𝓑 consist of single points for all six c > 0; at c = 0, Π_S = 𝒫_σ. For every c ≠ 0 this follows because the law of Y_1 from (s,0) differs from that from (s,1) | correct | c5 |
| 298 and 281 of 300, respectively | N l. 104 | same class as the author, 10 runs of 300: 297–300 (mean 298.5) and 268–288 (mean 279.3), respectively | same order of magnitude | c5 |
| "smallest example found: six states" | N l. 40 | 6-state example confirmed; the minimum is 5 | differs (5) | c6 |
| sealed factors of deterministic cycles = residue classes; windows = arcs | N l. 94 | n = 3..9: no deviation, not for the windows either (arcs: n(n−1) of them) | correct | c6 |
| 69 of 195 (h(T_A) > h(K), n = 3, \|A\| = 2) | S l. 364 | 69 | correct | c1 |
| equality 69 (n = 3) and 4776 (n = 4) | S l. 362 | 69 and 4776; F_A = 0 exactly under the path condition | correct | c1 |
| 6978 of 13,950 sealed | S l. 252 | 6978 of 13,950 | correct | c1 |
| 25,578 sealed, 26,634 with (O) | S [`out_s2`](../proofs/checks/out_s2_fenster.txt) | 25,578 and 26,634 | correct | c1 |
| 1.4: π = (3/8,1/8,1/8,3/8); 0.16500 bit; e(S) = 0.53354 | S l. 211 | the same; 0.16499629 and 0.53353741 | correct | c4 |
| 5.2(c): 23 / 4 / 17; I(S¹;S²) = 0.3204 bit (PR) | S ll. 483–485 | 23 / 4 / 17; 0.320397 | correct | c4 |
| 2.3, Ex. 2: ê = 1, e = 0.5 | S l. 282 | 1.0 and 0.5 | correct | c7 |
| "whether" = 0.3113 (shared door) | S l. 383 | 0.31127812 | correct | c7 |
| 7.1(c): 0.5 / 0.2 / 0.79999999 at t = 10⁻⁴ | S l. 660 | 0.5 / 0.2 / 0.79999999 | correct | c8 |
| 7.3: 0.55633; 0.51761 / 0.32394; 0.34511 and 0.29028 | S ll. 696–701 | the same | correct | c5 |
| trace formula with (I − K_AA)𝟙 | N l. 45 | on 187 of 187 random sealed windows exactly equal to the stochastic complement | correct | c8 |

**On the count 298/281: this is how the kernels must have been drawn.**
- Three bits, conditionally independent given the state x.
- For each bit i and state x, P(b_i′ = 1 | x) is drawn uniformly from {1/8, …, 7/8}, independently.
- Candidates are the six nonempty proper coordinate sets.
- Neighbors arise by adding or removing one coordinate. The empty set and the whole do not count as neighbors.
- "Strict" means greater than all neighbors. "Incompatible" means: two strict local maxima overlap without one lying inside the other.

**Robustness of the count.** It hardly depends on the class (`c5`, 10 runs of 300 each, ranges):

| Class | ≥ 2 strict maxima | incompatible |
|---|---|---|
| P(b_i′ = 1 \| x) ~ U(0,1) | 296–300 | 270–286 |
| general kernels, rows ~ Dirichlet(1) | 293–299 | 259–275 |
| general kernels, rows ~ Dirichlet(0.3) | 292–298 | 261–275 |

- The global maximum was unique in all 12,000 kernels.
- In about three quarters of the kernels, all three pairs are strict local maxima (mean 212–230 of 300).
- The "incompatibility" thus comes mainly from the fact that e grows with the size of the part and the whole is excluded.
- This fits: with 3 bits, the global maximum lies at a pair in 934 of 1000 kernels, and with 4 bits at a set of three in 300 of 300 kernels (`c6`).

**Theorem 6, my own search for counterexamples (`c3`).**
- *Setup:*
  - 48 random kernels with disjoint windows, each of them sealed: r = 2 or 3 windows, a remainder R with 0 to 3 states; in 18 kernels R itself is open.
  - Each of the 288 starts was checked, including all starts in R.
  - Trace prefixes of length 3 or 2, respectively; joint law exact.
- *Under intervention:* No violation of the factorization, and each marginal is the Markov chain with T_{A_i} from the start or the door. There is no counterexample within the hypotheses.
- *Outside the hypotheses:*
  - under start ~ π: dependent in 48 of 48 kernels;
  - with windows that are sealed only "mutually": dependent under every start;
  - with one open window: dependent under every start (see N1).

---

## 4. Note against proofs

**N1 · N ll. 72, 88, 136 · error (missing condition) and overreach.**
- *Quotes:*
  - "Alternating perspectives are thus correlated only if at least one of them hears."
  - "Disjoint traces that are mutually sealed are independent."
  - "sealed windows of a process share nothing (Theorem 6)".
- *Reasoning:*
  - Theorem 6/4.4 holds under do(X_0 = ω), that is, for a fixed start.
  - Under π the traces are dependent. Example (`c3`):
    - K = [[0,½,½,0],[½,0,½,0],[½,0,0,½],[½,0,½,0]], A_1 = {0,1}, A_2 = {2,3};
    - both windows sealed (doors δ_0 and δ_2), π = (1/3, 1/6, 1/3, 1/6);
    - P(Z¹_0 = 1, Z²_0 = 3) = 0, but P(Z¹_0 = 1) = P(Z²_0 = 3) = 1/6.
  - In 48 of 48 of my own random kernels with windows that are each sealed, the trace prefixes are dependent under π.
  - Second, the theorem needs each window to be sealed against its entire complement, not just against each other. Counterexample:
    - eight states, K_{A_1A_2} = K_{A_2A_1} = 0;
    - the remainder R copies the exit state (0 → 4 → 2, 1 → 5 → 3, 2 → 6 → 0, 3 → 7 → 1, plus moves within the windows with 1/2);
    - the traces are dependent under all 8 starts.
  - "Follows from Theorems 6 and 7" (N l. 88): Theorem 7 is not about traces.
  - "Share nothing" also passes over the shared time order, the handover chain.
- *Correction (wording):*
  - l. 72: "For a fixed initial state, alternating perspectives are thus correlated only if at least one of them hears. Under the stationary measure, sealed windows can also be correlated, but only through the shared initial state: their joint law is a mixture of independent laws."
  - l. 88: "For Hoffman's Conjecture 8, Theorem 6 implies: disjoint windows that are each sealed against their entire complement have independent traces for a fixed start; under π their joint law is a mixture of independent ones. Anyone who wants to obtain more than classical correlation from them needs open windows, or simultaneous instead of alternating parts (Theorem 7)."
  - l. 136: "… and sealed windows of a process are independent for a fixed start (Theorem 6)."

**N2 · N ll. 5, 74, 138 · error for k ≥ 3.** See P1.
- *Correction (wording):*
  - l. 74: "A decomposition of the world into two simultaneous parts is fully sealed if and only if K is no-signaling as a box. With more parts, no-signaling is equivalent to every union of parts being sealed; that every single part is sealed is weaker."
  - l. 5 accordingly: "… is no-signaling (simultaneous parts; with more than two parts, also for every union) …".

**N3 · N l. 64 · error (wrong paraphrase of 3.2).**
- *Quote:* "Equality holds if and only if, between any two states of A, at most one path leads through the environment."
- *Reasoning:*
  - 3.2 counts the direct step (m = 0); the note does not.
  - Counterexample (`c1`): a → a′ (1/2), a → x (1/2), x → a′, a′ → a; A = {a, a′}.
  - For each pair, at most one path leads through the environment, but h(K) = 0.4 bit, π(A)h(T_A) = 0 and F_A = 0.5 bit.
- *Correction (wording):* "Equality holds if and only if, between any two states a, a′ of A, there is at most one path a → x₁ → … → x_m → a′ with all x_i outside A, the direct step (m = 0) included: the excursion is fixed by its endpoints."

**N4 · N l. 62 (likewise S l. 385) · error.**
- *Quote:* "How the sum is divided depends on the window; the sum does not."
- *Reasoning:*
  - h(T_A) + F_A = h(K)/π(A) depends on the window through π(A). In the example of 14 December, it is 2/3 bit for {c,a} and 2 bit for {a}.
  - Only π(A)[h(T_A) + F_A] = h(K) is independent of the window.
- *Correction (wording):* "Per step of its own, each perspective carries the world entropy that accrues between two of its visits, h(K)/π(A), as what it experiences, h(T_A), plus what it forgets, F_A. Converted to world steps, the sum is h(K) for every window; how it is divided depends on the window."

**N5 · N l. 104 (S l. 703) · error and gap.**
- *Quote:* "The global maximum is generically unique, but ambiguous precisely where sealing is exact."
- *Reasoning:*
  - (i) "Generically unique" has only been observed on samples: 300 kernels in proofs.md, 12,000 here. A proof is missing. It would require that, on every stratum, e(S) − e(S′) is not an analytic function that vanishes identically.
  - (ii) "Precisely there" is wrong in both directions:
    - In the symmetric example 7.3(b), the global maximum is a tie at e = 0.55633, without exact sealing.
    - Exact sealing does not force a tie (`c5`): b_2 autonomous with noise 1/8, P(b_1′ = 1) = (1 + b_1 + 2b_2 + 4b_3)/9, P(b_3′ = 1) = (1 + 4b_1 + 2b_2 + b_3)/9. Then {2} is exactly sealed, and {1,2}, {2,3} and {1,3} are not. e({2}) = 1 is the unique global maximum; the other values are 0.83746 ({1,3}), 0.78288, 0.22512.
  - (iii) The global maximum almost always lies at a largest possible proper subset (Section 3). The criterion is biased by the size of the part.
- *Correction (wording):* "The global maximum was unique in all samples, but almost always lies at a largest possible proper subset: the self-share grows with the size of the part. Ties arise when several candidates are exactly sealed, or through symmetry."

**N6 · N l. 104 · imprecision.**
- *Quote:* "Among 300 random kernels on three bits, 298 have …"
- *Reasoning:* Class and neighborhood are missing, above all the exclusion of the whole. Without it, no pair could be a maximum, because the whole has e = 1.
- *Correction (wording):* "Among 300 random kernels on three bits (bits conditionally independent, P(b_i′ = 1 | x) uniform on {1/8, …, 7/8}; candidates all nonempty proper coordinate sets, neighbors by adding or removing one coordinate, the whole excluded), 298 have at least two strict local maxima of the self-share; in 281, two of them overlap without one lying inside the other."

**N7 · N l. 96 · error.**
- *Quote:* "All graded measures are continuous, with one exception: the door capacity jumps."
- *Reasoning:*
  - By 7.1(c), and by literature.md, verification note 2 (B ll. 88, 342), e(S) cannot be extended continuously at the iid set. Recomputed: the limits are 1/2, 1/5 and 4/5, depending on the direction.
  - The same holds for e(A) where the denominator vanishes.
- *Correction (wording):* "All graded measures are continuous where they are defined. Exceptions: the door capacity jumps, and the self-shares e(S), e(A) cannot be extended continuously to the kernels without self-dependence (denominator zero)."

**N8 · N l. 96 · imprecision (missing condition).**
- *Quote:* "Sealing is an algebraic exceptional set, a null set in the space of kernels."
- *Reasoning:* Windows with |A| = 1 or |B| = 1 are sealed for every kernel. 7.2(a) presupposes nontriviality.
- *Correction (wording):* "For factors with a fiber of at least two states and for windows with at least two states inside and outside, sealing is an algebraic exceptional set, a null set in the space of kernels."

**N9 · N l. 96 and l. 5 · overreach.**
- *Quotes:* "Only the exact case e = 1 is distinguished." / "in the finite case the dynamics singles out no cut except exact sealing".
- *Reasoning:*
  - 7.2 shows, for a fixed S, that the clause-1/3 structure is constant on 𝒦∖N.
  - But all strata of N are structurally distinguished, hence also kernels in which some, but not all, states of a fiber coincide.
  - Across the candidates S, the global maximum selects one part uniquely in all samples.
- *Correction (wording):* "Only null sets on which the perspective changes are distinguished; among them, only the case Π_S = 𝒫_σ, equivalently e = 1, means sealing. The structure of clauses 1 and 3 does not fix a threshold for the self-share."

**N10 · N ll. 52, 66 · imprecision.**
- *Quotes:* "1056 of 32,550 pairs" / "on all 32,940 pairs of kernel and window up to four states".
- *Reasoning:* The kernel class is missing. On four states there are infinitely many kernels.
- *Correction (wording):* "… in 1056 of 32,550 pairs of kernel and window, among all irreducible kernels on four states with entries in {0, ½, 1}" and "… on all 32,940 pairs of window and irreducible kernel with entries in {0, ½, 1} on three and four states …".

**N11 · N l. 40 · outdated.**
- *Quote:* "the smallest example found has six states".
- *Reasoning:* see P10.
- *Correction (wording):* "In general it is not itself lumpable; the smallest example has five states, and there is none with fewer."

**N12 · N l. 92 · imprecision (for windows).**
- *Quote:* "every transfer entropy to it is zero".
- *Reasoning:*
  - For the window, 6.2 holds only if one also conditions on its own exit indicators N.
  - Conditioned on its own trace alone, the transfer entropy in its own time, I(Z_1; E_0 | Z_0), is 0.31128 bit for the sealed window with a shared door (`c7`). The excursion reveals that A went out.
- *Correction (wording):* "… every transfer entropy to it is zero; for the window, when its own exit decisions count as part of its own history."

**N13 · N l. 94 · imprecision.**
- *Quote:* "exactly the partitions into residue classes modulo a divisor are sealed; for prime n none".
- *Reasoning:* Residue classes modulo n are the single points, and these are sealed.
- *Correction (wording):* "… exactly the partitions into residue classes modulo a divisor d with 1 < d < n are sealed; for prime n no nontrivial one."

**N14 · N ll. 26–32 · imprecision.**
- *Reasoning:*
  - e(S) is defined only under π and with a positive denominator.
  - e(A) is a self-share, not a "degree of openness".
  - The quotient is A\*/(A\* + nC) in the quantities of Krakauer et al. 2020 (B l. 82); this is not cited.
- *Correction (wording):*
  - "Clause 2 becomes a degree, the self-share, under the stationary measure and if I(Y_{t+1}; X_t) > 0: … In the quantities of Krakauer et al. (2020), e = A\*/(A\* + nC)."
  - l. 32: "For windows, the self-share under intervention e(A) serves as the degree of self-dependence and the hitting information Δ(A) as the degree of openness."

**N15 · N l. 48 · gap.** See P6.
- *Correction (wording):* "No change in the outside dynamics changes it, as long as the door remains and A remains reachable from everywhere."

**N16 · N l. 17 · imprecision.**
- *Quote:* "This covers Hoffman's networks of conscious agents and cellular automata with noise."
- *Reasoning:* Hoffman and Prakash define kernels on measurable spaces and do not require irreducibility. Cellular automata are mostly defined on ℤ.
- *Correction (wording):* "This covers Hoffman's networks of conscious agents with finitely many states and cellular automata on finite lattices with noise of full support."

**N17 · N l. 70 · imprecision.** "rank 1" → "rank at most 1 (a block may be zero)".

**N18 · N l. 84 · interpretation presented as a result.**
- *Quote:* "The correlation is information only for a third part that reads both."
- *Reasoning:*
  - 5.5(f2) compares two kernels, that is, two mechanisms, not two world states. In the sense of clause 1, this is not "information for R".
  - proofs.md itself calls it an interpretation; literature.md classifies it as a variant, interpretive (B l. 251).
- *Correction (wording):* "The correlation changes only the future of a third part that reads both (5.5); for the two parts themselves it makes no difference."

**N19 · N l. 136 · imprecision.** "Forgetting is exactly measurable" → "Forgetting can be computed exactly from the kernel".

**N20 · N l. 34 · imprecision.**
- *Reasoning:* The perspective additionally requires σ(ω) = σ(ω′). It coincides with the causal partition of Chalupka et al. only if the effect variable includes the present state of S.
- *Correction (wording):* "… known, as the 'causal partition' in Chalupka, Eberhardt and Perona (2016), with the future of S together with its present state as the effect variable."

**Confirmed** (note and proof agree):
- Theorem 1;
- Theorem 2 apart from N15, including the transformation K_AB 𝟙 = (I − K_AA) 𝟙. It follows from the row sums, with 𝟙 on B on the left and 𝟙 on A on the right; recomputed 187 of 187;
- Theorem 3;
- Theorem 5 with "from the first switch on";
- the tables of Theorem 7 and Theorem 9.

---

## 5. Classification against literature.md

**L1 · N ll. 7, 72, 120 · novelty overstated.**
- *Quotes:* "According to the literature check, three smaller pieces are new: … and the independence of sealed windows." / "The literature check did not find this theorem." / table: "not found | —".
- *Reasoning:*
  - literature.md was checked against the definition of 11 December and has no entry on the independence of traces. So no search was made; "not found" is not covered.
  - For two windows with Ω = A₁ ⊔ A₂, the core is in the ion-channel literature, and literature.md itself cites it:
    - Bruno et al. 2005: if open and closed dwell times are uncorrelated, then f_oc = f_o f_c, "which is true for all rank 1 models" (B l. 154);
    - B l. 203: "For two aggregates … the corresponding uncorrelatedness or renewal structure is known".
  - The proof idea, regeneration with a fixed entry distribution, is textbook material (Asmussen).
- *Correction (wording):*
  - Table: "Theorem 6, independence of sealed windows | known in substance for two windows (uncorrelated dwell times under rank-1 coupling); version for traces, several windows and remainder not searched for | Colquhoun and Hawkes 1987; Bruno et al. 2005".
  - l. 7: "According to the literature check, two smaller pieces are new: the forgetting identity in explicit form with its equality case, and the gap between observation and intervention for windows. The independence of sealed windows generalizes a finding from ion-channel kinetics; the general form was not specifically searched for."

**L2 · N l. 119 · inconsistent (novelty understated).**
- *Quote:* "Theorem 5, rank-1 blocks | known in substance | Marek and Mayer 2002".
- *Reasoning:* literature.md separates (a) the block structure, known in substance, from (b) the window sequence being Markov. For (b) it says: "Variant … For k windows the statement was not found as a theorem" (B l. 203).
- *Correction (wording):* "Theorem 5 | block structure known in substance; handover chain for k windows a variant, not found as a theorem | Marek and Mayer 2002; Colquhoun and Hawkes 1987".

**L3 · N ll. 26–30 · missing attribution.** literature.md: self-share "variant", e = A\*/(A\* + nC) following Krakauer et al. 2020 (B ll. 77–86). The note introduces e without a source; for the correction see N14.

**L4 · N l. 121 · fair, but abridged.**
- *Reasoning:* For the equivalence itself, literature.md gives Levin and Peres 2017 (Markovian coupling, B l. 218). literature.md classifies the consequence for the quantum set as "known in substance, with an opposing position" (B ll. 235–242), and the phrase "for no information" as a variant (B l. 251).
- *Correction (wording):* "Theorem 7 | known (equivalence, PR realization); interpretation 'information only for a reader' a variant | Levin and Peres 2017; Plávala and Ziman 2020; Jenčová and Plávala 2020; Barandes, Hasan and Kagan 2026".

**L5 · Theorems 1, 2, 3, 4, 8, 9 and first row · fair.**
- The status levels agree with literature.md.
- On Theorem 9, literature.md names boundary rules on the information side: Krakauer et al. 2020, "extend until autonomy no longer increases" (B l. 288), and Kolchinsky and Wolpert 2018, "objectively by maximization" (B l. 289). The closing section of the note does not take this into account; see S4.

**L6 · literature.md ll. 18–19, 56–75 · side finding in literature.md.**
- literature.md numbers "Cl. 2: perspective" and "Cl. 3: sealed".
- In the definition of 11 December, clause 2 is Self-dependence and clause 3 is Boundary, that is, the perspective. "Sealed" is not a clause.
- This has no consequences for the note, because its table names no clause numbers. Before literature.md is cited by clause, this should be corrected.

**Anything sold as known that literature.md lists as new?** No. Deviations occur only in the other direction (L2) and, for Theorem 6, in favor of novelty (L1).

---

## 6. Conclusions ("What this means for information versus consciousness")

**S1 · N l. 128 · overreach.**
- *Quote:* "The 'for whom' that Shannon lacks is supplied by the dynamics itself."
- *Reasoning:*
  - The definition presupposes the part S (σ or A) from outside. The dynamics supplies what counts for a given S.
  - By Theorem 9, which parts are a "who" is precisely what it does not supply. So the sentence asserts what the section later denies.
  - Moreover, the partition coincides with the causal partition only under the label condition (N20).
- *Correction (wording):* "For a given S, the dynamics itself supplies what counts for S. It does not supply which parts are a 'who'; that is the boundary criterion."

**S2 · N l. 132 · imprecision.**
- *Quote:* "and in deterministic worlds they run into a loop".
- *Reasoning:* This holds for every part of a finite deterministic system; that is how the correction in proofs.md 6.3 states it. The substance lies in the bound |Σ| and in the fact that the part's own initial state alone determines the loop.
- *Correction (wording):* "… and in deterministic worlds they run into a loop after at most |Σ| steps, a loop determined by their own initial state alone."

**S3 · N l. 132, l. 5 · overreach.**
- *Quote:* "and in the finite case the dynamics singles out no cut".
- *Reasoning:*
  - Two things are proved. (i) For fixed S, the structure of clauses 1 and 3 is constant outside a null set. (ii) The graded measures other than C_door are continuous where they are defined.
  - What is not proved is that no dynamically defined criterion singles out a cut. The global maximum of the self-share selects uniquely in all samples, and N contains further structurally distinguished strata (N9).
  - Accurate would be: a threshold is not fixed; a maximum criterion is a rule that has to be stipulated.
- *Correction (wording):* "In the finite case, the structure of clauses 1 and 3 fixes no threshold for the self-share: outside a null set the perspective is the same everywhere, and the graded measures are continuous. A maximum criterion does select uniquely in most cases, but by a stipulated rule."

**S4 · N l. 134, l. 5, l. 13 · overreach.**
- *Quotes:* "Here lies the only formal place for a difference." / "can therefore only lie in a stipulated boundary rule" / "Only there can a consciousness-based approach formally … differ."
- *Reasoning:*
  - No theorem classifies the possible formal differences. Under "Open", the note itself names further places: clause 4, infinite systems with genuine transitions, and coarse-graining without the Markov property.
  - Added to these are the choice of the class of dynamics, the choice of the graded measure, and the stipulated reference π_B.
  - With the postulate of experience, the paragraph itself names a second stipulation.
  - A boundary rule is not specifically consciousness-based. On the information side there are Krakauer et al. 2020 and Kolchinsky and Wolpert 2018 (L5). "The information side gets the definitions, but not the cut" presents as asymmetric what is symmetric.
  - "Therefore" in l. 5 is a non sequitur.
- *Correction (wording):*
  - l. 134: "Within this framework (finite, irreducible Markov chains, parts as factors or windows, clauses 1 to 3), the dynamics leaves the boundary rule open. A consciousness-based theory can fill it by a stipulation, as a threshold or as exclusion by the maximum, like IIT; an information-based one can do the same (for example Krakauer et al. 2020). Whether the two approaches also differ formally elsewhere, for instance in clause 4 or beyond Markov dynamics, is open."
  - l. 5: "In this framework, a formal difference between the information approach and the consciousness approach can lie in a stipulated boundary rule."
  - l. 13: "There a consciousness-based approach could differ formally from an information-based one."

**S5 · N l. 136 · error (missing condition).** "Sealed windows of a process share nothing" holds only for a fixed start (N1).

**S6 · N l. 138 · overreach.**
- *Quote:* "Sealing is no-signaling. The One can correlate its sealed perspectives more strongly than quantum mechanics allows."
- *Reasoning:*
  - This holds only for simultaneous parts, and only with two parts (N2).
  - For windows, sealing is the door condition. According to N l. 22, windows are the form of the strong thesis, and such perspectives are independent for a fixed start.
  - Under π their correlation is a mixture of independent laws, hence never stronger than classical.
  - In the PR kernel, the "settings" are the parts' own earlier states.
- *Correction (wording):* "For two simultaneous parts, sealing is no-signaling. The One can correlate simultaneous sealed parts more strongly than quantum mechanics allows; alternating ones, the form of the strong thesis, are independent for a fixed start."

**S7 · N l. 138 · overreach (speculation presented as a conclusion).**
- *Quote:* "That the world shows only quantum correlations would then be a restriction of the One itself, not of the perspectives."
- *Reasoning:*
  - This presupposes that observers in Bell experiments are sealed simultaneous parts.
  - But measuring observers receive information about the rest and are open by Theorem 8 and 6.4.
  - The theorems do not support the conclusion.
- *Correction (wording):* delete, or mark as a conjecture: "Conjecture: If observers in Bell experiments could be described as sealed simultaneous parts, the restriction to quantum correlations would be a restriction of the One. But measuring observers are open; whether the conjecture can be formulated in this way is open."

**S8 · N l. 138 · overreach.**
- *Quote:* "Neither 'information for S' nor consciousness explains the Tsirelson bound."
- *Reasoning:*
  - Only the first half of the sentence is proved, and only for the clauses of single parts (5.5). There is no theorem about consciousness.
  - An information principle over several parties yields the bound, at least in the CHSH case: information causality. Pawłowski et al. 2009 (arXiv:0905.2292, read via alphaXiv) show that isotropic boxes with E > 1/√2 violate the principle.
  - Barandes, Hasan and Kagan 2026 obtain the bound from additional structure.
  - proofs.md 5.5 itself names information causality as a candidate; the note leaves this out.
- *Correction (wording):* "The clauses for single parts do not single out the Tsirelson bound (Theorem 7). An information principle over several parties can, at least for CHSH correlations (information causality, Pawłowski et al. 2009); so can additional structure, as in Barandes, Hasan and Kagan. These theorems do not say whether a consciousness-based stipulation achieves this."

**S9 · N l. 132 · interpretation.**
- *Quote:* "But exactly sealed perspectives perceive nothing."
- *Reasoning:* This holds only under the identification "perceiving = receiving information about the rest". The identification should be stated.
- *Correction (wording):* "But exactly sealed perspectives receive no information about the rest; if that is what perceiving means, they perceive nothing."

**Covered:**
- "The stronger concept of information needs no consciousness axiom". This is trivially true, because that is how it is defined.
- "The exact boundary is likewise purely dynamical" for a given S, with N2.
- "A perspective that perceives has a permeable boundary" (6.4).
- "'I would have to listen to you' requires doors …" and "A sealed perspective cannot listen".

---

## 7. Reproduction

Folder [`theory_code/`](theory_code/). Each script runs with `python3 <script>.py` and needs mpmath and numpy. Here, each run ran in its own kernel of the claude-science tool; run times were under 10 s each.

| Script | Checks |
|---|---|
| [`plib.py`](theory_code/plib.py) | my own tools: exact linear algebra, π, hitting and trace kernel, (O) in two ways, F_A via the Doob route, path condition, trace equivalence via word laws, bisimulation |
| [`c1_aufzaehlung.py`](theory_code/c1_aufzaehlung.py) | 65/2325 kernels, 390/32,550/32,940 pairs, 1056, 69 of 195, 4776, 6978, forgetting identity (float), example of 14 December, counterexample N3 |
| [`c2_vergessen.py`](theory_code/c2_vergessen.py) | identity on random kernels with 5 and 6 states (mpmath), enumeration of the return words |
| [`c3_unabhaengigkeit.py`](theory_code/c3_unabhaengigkeit.py) | Theorem 6: exact joint trace laws; counterexamples under π, for "mutually" and for one open window |
| [`c4_gleichzeitig.py`](theory_code/c4_gleichzeitig.py) | PR table, realizability, 5.2(c), k = 3, example of 1.4 |
| [`c5_schnitt.py`](theory_code/c5_schnitt.py) | table of e(S) against c, examples of 7.3, counterexample N5, samples in four classes |
| [`c6_sonstiges.py`](theory_code/c6_sonstiges.py) | Π_S with 5 states, Example 1.3, deterministic cycles, location of the global maximum |
| [`c7_fenstermasse.py`](theory_code/c7_fenstermasse.py) | ê, e(A), transfer entropy in the window's own time |
| [`c8_rest.py`](theory_code/c8_rest.py) | trace formula, P6, 7.1(c) |
| [`c9_kapazitaet.py`](theory_code/c9_kapazitaet.py) | P3 (C_h not analytic) |
