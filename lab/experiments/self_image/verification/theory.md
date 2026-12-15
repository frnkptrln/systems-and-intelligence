# Verification report on [`../proofs/proofs.md`](../proofs/proofs.md) (clause 4, Self-image)

As of 15 December 2026. Checked were [`../proofs/proofs.md`](../proofs/proofs.md) (as of 22:05), the check scripts `k1` to `k6` in `../proofs/checks/` with `lib4.py`, and, for comparison, [`../literature.md`](../literature.md) and [`../automata/report.md`](../automata/report.md). I took no part in writing the texts checked, and I did not change them. Code and outputs are in `theory_code/` (Section 9). I read `lib.py` and `lib4.py` but did not import them. All computations ran on a cloud machine with the claude-science code tool, each script in a fresh kernel, one process; the longest run took 129 s. I did no web research. Statements about the literature therefore come from the literature check, and I have not checked them against the sources.

**Method.** I wrote my own tools (`mk.py`). Kernels, stationary distributions, trace kernels and hitting distributions are computed exactly in fractions, as are all tests for zero, for functional dependence and for independence. Entropies are float64 with a tolerance of 10⁻⁹ bit; the smallest difference that had to be resolved is 0.093 bit. For 7.2(b), where q is formed from very small mutual informations, I used mpmath with 80 digits. I computed the look-back loss of the windows by a route other than the authors': as a path entropy via a system of equations, directly from H = E[−log P(W)], without Kac's cycle formula. For acyclic B, I also enumerated all return words explicitly.

**Search spaces.** As the authors did, all irreducible kernels with entries in {0, ½, 1} on 3 and 4 states. In addition, {0, ¼, …, 1} on 3 states (2072 kernels) and {0, ⅓, ⅔, 1} on {0,1}² (74,134 kernels). Each was checked with all proper factors or all windows respectively, with offsets from −3 to 3 and horizons up to 4.

The authors' outputs (`out_k1` to `out_k6`) are newer than their scripts. `lib.py` is byte-identical with `../../boundary_criterion/proofs/checks/lib.py` (SHA-256 02601f57…).

---

## 0. Result in brief

- **The mathematics holds.** All Theorems 2.1 to 7.3 are correct as mathematical statements. I found no error in a proof and no counterexample to a statement marked as proved, not even in the larger search spaces. I reproduced with my own code every number whose inputs are given in the text or in the outputs; two numbers cannot be reproduced because their inputs are not output anywhere (B14).
- **Two errors**, both in consequences that the text draws in words from correct theorems:
  - "A good state image forces a high self-share under π" is false (B1). Counterexample: H(X|Y) = 0.011 bit with e = 0.
  - "A perceiving part never holds a lossless (predictive) image; its self-model is lossy by at least the inflow" does not hold for windows (B2). This contradicts 2.4(a) of proofs.md itself.
- **Windows (task 4(a)).** The literature check and proofs.md do not contradict each other in the mathematics but in the notion of image. Both statements are correct, for different images. The summaries in proofs.md turn the result for one particular image into "the thesis for windows" (B3).
- **Theorem 4.4 is correct and important.** It refutes the causal reading of the self-share under π, but no theorem of [the note](../../../../theory/identity/the-boundary-criterion.md). The note must nevertheless restrict its reading of clause 2 and supplement its remark on observation and intervention for the factor (B4). In substance, 4.4 is known (B8).
- **Novelty.** The statements in Section 9 are pitched too high for 2.2, 3.4/4.4 and 5.5, measured against the parallel literature check (B8).

**Severity:** 2 errors (B1, B2), 2 gaps (B4, B12), 10 imprecisions (B3, B5 to B11, B13, B14), 4 findings in order (B15 to B18).

---

## 1. Findings

### B1 (error). A good state image does not force a high self-share under π

The reading appears in four places:
- 3.4, Consequence, second sentence: "A part with a good state image has a high self-share under π, whether or not it hears."
- 0. Result: "Under π it is even reversed."
- 5.5(d): "A good image forces a high self-share."
- 8.6: "A part that represents the world well appears under π as a 'who'."

**What is correct.** The inequality e ≥ 1 − H(X|Y)/I(Y₁;X₀) is correct and sharp; the thermometer attains equality. But it says something only if H(X|Y) is small compared with I(Y₁;X₀).

**Counterexample** on {0,1}² (`p2_vorhersage.py`, part 6):
- Kernel: N = y ⊕ e; c ~ Bern(½ + δ(2N − 1)) with δ = 2/5; n ~ Bern(η) fresh; (y′, e′) = (c, c ⊕ n).
- Then N_t = n_t is independent of Y_t, hence H(X|Y) = h(η).
- Y_{t+1} depends only on N_t, so I(Y₁;Y₀) = 0 exactly and e = 0.

The values at η = 1/1000:
- H(X|Y) = 0.0114 bit, that is, a state image as good as that of the thermometer with ε = 1/1000.
- e = 0 and q = 0.
- Inflow 0.00253 bit > 0: the part hears.
- The bound from 3.4 is vacuous: 1 − H(X|Y)/I(Y₁;X₀) = −3.51.

**Correction.** "If the loss of the state image is small compared with what the world state says about S's next state, then e is close to 1 under π." Under π the rule of thumb holds in neither direction; there is only this relative bound. 8.6 is to be changed accordingly.

### B2 (error). For windows, perceiving does not rule out a lossless image

Affected are:
- 0. Result: "A part that perceives thus never holds a lossless predictive image of the whole."
- 8.2: "Perceiving and completely predicting the whole including oneself exclude each other, bit for bit."
- 8.5: "A self-model of a perceiving part is necessarily lossy, by at least its inflow. A lossless one requires deafness or, for windows, a deterministic world."

**Why this does not hold.** By 2.4(a) of proofs.md, every window has, at a visit, the whole present and a sufficient predictive image, an open one too. The look-back image can also be lossless for an open window; proofs.md itself shows this with the 4-cycle (5.4). So 8.5 contradicts itself: the open window in the 4-cycle perceives and holds a lossless image.

**Counted** (`p6_fenster_sinne.py`), among all 6972 open windows on 4 states:
- 60 have a look-back loss h(K)/π(A) that is smaller than their inflow p_out·Δ(A).
- Among them are 12 with a lossless look-back.
- All of them have a sufficient predictive image by 2.4(a).

**Correction.** Restrict "loss ≥ inflow", 3.1 and 3.3 to simultaneous parts. For windows, say separately: present and prediction are always lossless; for the look-back, B3 applies.

### B3 (imprecision). "For windows the thesis holds if and only if h(K) > 0" holds only for one particular image

The wording appears in the Result, in the Interpretation of 2.4, in 8.3, in 8.4 and in Section 9. It is correct for one image: the reading of a single trace state, with the path of the whole since the last visit as its target. For other images it does not hold:
- For the present and the prediction, the thesis holds for no window.
- For the state at the last visit, it holds exactly when h(T_A) > 0.
- For the sequence of visits, it holds exactly when F_A > 0. This is the sense of the literature check.

8.3 ("is due solely to the dynamics generating randomness") is false in the trace sense: in 4692 of the 32,466 windows with h(K) > 0 on 4 states, the trace determines the world history.

The table "When is a lossless image possible?" in proofs.md, by contrast, is correct. The prose should follow it. Details in Section 2(a).

### B4 (gap). What Theorem 4.4 means for clause 2 and the note is stated too briefly

"The boundary criterion is not affected by this" is correct for the exact criterion. What is not said:
- that the note reads clause 2 as a "degree", which e under π does not supply;
- that the remark in [G](../../boundary_criterion/proofs/proofs.md) Def. 2, that for the factor the observational and the interventional version coincide, is correct as an identity but hides the fact that weighting the interventions by π is a stipulation that determines the value; only the zero case is independent of the reference;
- that the numbers in Theorem 9 of the note depend on π.

Details in Section 2(c).

### B5 (imprecision). The Interpretation of 4.3, "In case (i) it is an image for E", is not proved and can be false

The theorem proves only an either-or. It does not say where the correlation comes from when E is open.

Example (`p3_eingriff.py`, part 7): to the two-bit kernel of the literature check with a = b = ¼, a step is added with probability r = 1/10 in which E copies the part inversely (E′ = 1 − Y).
- S remains sealed, E is open, so case (i).
- The correlation is nevertheless positive: P(Y = E) = 5/8, I(Y;E) = 0.0456 bit.
- It comes from the shared randomness; listening reduces it (without listening: 0.1887 bit).

**Correction.** "In case (i) the correlation can be an image for E; shared randomness can contribute even then."

### B6 (imprecision). "For k ≥ 2, kZ is attained in 48 pairs (n = 4)" (5.3) concerns the intermediate term, not W_k

`k4_zielkonflikt.py` counts equality for I(Y_{1:k};X₀|Y₀). My count (`p4_zielkonflikt.py`):
- I(Y_{1:k};X₀|Y₀) = kZ for k ≥ 2: 48 pairs (n = 4), as in the text.
- W_k = kZ for k ≥ 2: not a single pair of the {0, ½, 1} class, neither at n = 3 nor at n = 4.

The sharpness of W_k ≤ kZ is shown by the shift register alone. There it is shown correctly (B18). The sentence in the text should name the intermediate term.

### B7 (imprecision). The comparison with the automata report in 4.4 and 5.5 is imprecise

- **4.4: "the same effect (under π a markedly higher e than under uniform intervention)".**
  - This is true for 67 of the 80 classes with defined e (n = 12, m = 4, ε = 0.01). For 7 classes it is the other way round: 18, 34, 38, 110, 126, 146, 154 (from `../automata/zusammenfassung.csv`).
  - The report's uniform distribution u is not the product reference ⊥ of proofs.md. Recomputed (`p7_automaten_abgleich.py`): rule 76 has e = 0.992, e⊥ = 0.964 and e_u = 0.859; rule 164 has 0.953, 0.859 and 0.597.
- **5.5: "above e_u ≈ 0.865 no world image".**
  - The report says this for blocks of m = 4 cells. In proofs.md, m is left out.
  - The explanation "local automaton blocks are a special case" is not correct. Rule 170 is itself a local shift register. With m = 8 cells it has e_u = 7/8 > 0.865 and, after 8 steps, a world image of 7.47 bit (ε = 0.001). This follows from the report's closed formula for rule 170 (`p4_zielkonflikt.py`, part 4).
  - The kink moves with m; the report itself says so.

### B8 (imprecision). The novelty claims in Section 9 are too high compared with the literature check

Details in Section 4. In brief:
- In substance, 2.2 is the known budget bound.
- In substance, 4.4 is the known statement that informational closure does not require causal independence.
- The message of 5.5 is already in the literature check.
- The sentence "it did not specifically search for the other points" is not accurate.

### B9 (imprecision). "A permanent self-description in the state needs a conserved quantity" (Result, 6.3, 6.4) holds only for time-independent readings

6.3(a) is correct: a conserved quantity, c(X_{t+1}) = c(X_t), is constant in an irreducible chain. In a periodic irreducible chain, however, a clock-dependent reading, namely the cyclic class minus t mod d, permanently carries log₂ d bit. Example with period 2 (`p5_gesetz.py`, part 3): I(X_t;X₀) does not fall below 1 bit; for t = 1 and 2 it is 1.034 and 1.001 bit, for t = 3 to 20 it is 1.000 bit to four digits.

For law images this changes nothing; 6.2 suffices for them. But the general wording should add "read time-independently" or assume "aperiodic".

### B10 (imprecision). Two edge cases are missing

- **3.2(b), direction ⇐:** at n = 2 there is no proper factor, even if K has two equal rows (rank 1).
- **4.4(d) and the Result line "e = 1 ⇔ sealed":** both hold only where e is defined. A sealed part with I(Y₁;X₀) = 0 has neither e nor e⊥. G 1.1 names this case explicitly.

### B11 (imprecision). 5.4(b) holds only if the exit indicators count among the window's own steps

I recomputed (`p4_zielkonflikt.py`, part 3) two of the window's own steps, with freshly inserted X⁽⁰⁾ and X⁽¹⁾ drawn independently of the exit indicators:
- I(Z_{1:2}, N_{0:1}; X⁽⁰⁾, X⁽¹⁾ | Z₀) = Δ·(P(N₀ = 1) + P(N₁ = 1)). This holds on all 32,940 windows.
- Without the indicators N, the value is smaller in 4848 windows (n = 4), by up to 0.415 bit.

Moreover, X must not be encoded as "⊥ at N = 0"; otherwise X reveals the indicator. The text should say both.

### B12 (gap, minor). 2.3(a) is claimed for every fixed proper factor but shown for only one

The general case is easy. Construction (`p1_zustand.py`, part 3): with probability 1 − ε one jumps to a representative of the target fiber, and one mixes in ε of the uniform distribution. On 5 states with the fibers {0,1}|{2,3,4} this gives H(X|Y) = 0.366, 0.0568, 0.00767 and 0.000117 bit for ε = 1/10 to 10⁻⁵. One sentence in the proof suffices.

### B13 (imprecision). The references to G are ambiguous

The text explains: "G 3.1" means theorems. But "G 1.1" to "G 1.4" are also used for sections (intervention, window, graded measures for windows), and G contains Theorems 1.1, 1.2 and 1.4 and an Example 1.3 with the same numbers. "an average over interventions with ω ~ π (G 1.2)" in Def. 4 means G Def. 2, not Theorem 1.2.

### B14 (imprecision, documentation). Two numbers cannot be reproduced

- **6.3(b), H(d|Y_t) = 0.89048 bit:** the two random kernels are not output in `out_k5`. My own example confirms the statement (0 bit against 0.979 bit).
- **2.3(b), smallest ratio 3.10:** the number depends on the random number generator. With my own seed: 720 kernels, no violation, smallest ratio 3.16.

### B15 (in order). Theorems and numbers

I reproduced all counts and tables of Theorems 2.1 to 7.3 (evidence in Section 6):
- 2.1: equality cases at offset ≠ 0 in 90 and 4158 cases respectively; smallest difference without equality 0.22222 and 0.095238 bit respectively.
- 2.2: world image positive in 390 and 76,440 checks respectively, equality in 45 and 2079 respectively.
- 2.4: lossless exactly for the permutation kernels (12 and 84 pairs respectively).
- 3.1: rows constant on fibers in 21 and 861 pairs respectively.
- 3.3(c): 250 and 226 kernels respectively.
- 3.4: equality on the left 99 and 11,253, on the right 66 and 8268, respectively.
- 4.1: 2457 sealed pairs.
- 4.3: 530, 276, 268 and 8.
- 4.4(d): 4390 defined; e⊥ > e in 1468, e⊥ < e in 1928, equal in 994; largest deviation 0.34038.
- 5.4: Δ > 0 in 6972 pairs; e(A) undefined in 204 and 9642 respectively.
- 7.1: q = 0 in 0 and 102 cases respectively; 455 and 104,625 monotonicity checks respectively.
- 7.3: ε(A) = 1 in 57 and 4692 cases respectively.
- The tables for 2.3, 2.4, 3.3 to 3.5, 4.3 to 4.5, 5.2, 5.3, 5.5(e), 6.2, 7.1(e) and 7.2(b), the last with 80 digits.

In the larger search spaces there was no violation: {0, ¼, …, 1} on n = 3 for 2.1, 2.2, 3.1, 3.3, 3.4, 4.1 and 7.1; {0, ⅓, ⅔, 1} on {0,1}² for 4.3 and 4.4(d).

### B16 (in order). The literature example from task 4(b) is correct and is case (ii) of 4.3

Details in Section 2(b).

### B17 (in order). 3.1 and 3.2 hold in both directions

Details in Section 2(e).

### B18 (in order). The bounds 5.1 to 5.3 are sharp, and the shift register shows this correctly

Details in Section 2(d).

---

## 2. Verification tasks 4(a) to 4(e)

### (a) Windows: literature check against Theorem 2.4

Both statements are correct. They concern different images.

- **Literature check.** The image is the sequence of visits. If F_A = 0, it determines the world history between the visits. This is 2.4(d), and over M visits H(E_{0:M−1} | Z_{0:M}) = M·F_A holds: given the trace, the excursions are independent and depend only on their endpoints. Recomputed on the examples below for M = 2 and 3 by enumeration.
- **proofs.md, 2.4(b, c).** The image is the reading of a single trace state Z_{m+1} in the sense of Definition 1. The target is the path of the whole since the last visit together with one's own previous state, (Z_m, E_m). The loss is h(K)/π(A); the image is lossless exactly when h(K) = 0. I confirmed this on all 32,940 pairs of kernel and window, by two routes that are independent of G 3.1: path entropy via a system of equations (largest deviation 5·10⁻¹⁵ bit) and enumeration for acyclic B (168 and 13,002 pairs respectively).

The different images of a window, each under the stationary trace measure:

| Image: reading of | Target | Loss per own step | lossless exactly when |
|---|---|---|---|
| Z_{m+1} | present X_{τ(m+1)} | 0 | always (2.4(a)) |
| Z_{m+1} | future of the whole | 0, sufficient | always (2.4(a)) |
| Z_{m+1} | whole at the last visit, Z_m | h(T_A) | h(T_A) = 0 |
| Z_{m+1} | environment since the last visit, E_m | H(E_m \| Z_{m+1}) | can be zero with h(K) > 0 |
| Z_{m+1} | path since the last visit, (Z_m, E_m) | h(K)/π(A) | h(K) = 0 (2.4(c)) |
| (Z_m, Z_{m+1}) | excursion E_m | F_A | path condition (2.4(d)) |
| whole trace Z_{0:M} | world path E_{0:M−1} | M·F_A in total | path condition (literature check) |

Examples (`p6_fenster_sinne.py`), in bit:

| Window | h(K) | h(T_A) | H(E_m\|Z_{m+1}) | h(K)/π(A) | F_A |
|---|---|---|---|---|---|
| 14 December: a → b → c, c → {a, c}; A = {c, a} | 0.5 | 2/3 | 2/3 | 2/3 | 0 |
| the same kernel, A = {c} | 0.5 | 0 | 1 | 1 | 1 |
| two paths; A = {a, a′} | 0.75 | 2/3 | 1 | 1 | 1/3 |
| a₁ → {a₁, a₂}, a₂ → b → a₃ → a₁; A = {a₁, a₂, a₃} | 0.4 | 0.5 | 0 | 0.5 | 0 |
| 4-cycle, A = {a₁, a₂}, open | 0 | 0 | 0 | 0 | 0 |

Count on 4 states ({0, ½, 1}, 32,550 windows, of which 32,466 with h(K) > 0):
- F_A = 0 in 4692 windows: the trace holds the world history losslessly, the single state does not.
- h(T_A) = 0 in 10,284 windows: the image of the last visit is lossless.
- H(E_m | Z_{m+1}) = 0 in 1092 windows: the environment alone is represented losslessly, but not together with one's own previous state. This is the counterpart of 2.2.

**What exactly is correct.**
- In the sense of Definition 1 (one state), the thesis always holds for simultaneous parts (2.1). For windows it holds only for look-backs that include one's own previous state: for the path since the last visit exactly when h(K) > 0, for the last visit exactly when h(T_A) > 0. For the present it never holds.
- In the sense of a trajectory, the thesis holds in general for neither kind. For windows it fails exactly when F_A = 0. For factors it fails, for example, for the noisy thermometer with η = 0, where H(X₀|Y_{0:1}) = 0 (Table 4.5).

So the literature check is right: "in this form" the thesis is false for windows. For its image, proofs.md is right. To be changed are the Result, the Interpretation of 2.4, 8.3, 8.4 and Section 9: each of them must name the target. The overview table should get the rows "window, last visit: h(T_A) = 0" and "window, environment since the last visit". Because proofs.md reads "hold" as "carry in a state" (Interpretation of 4.5), the Result should say that in this reading the thesis for windows always fails for the present.

### (b) Shared randomness at e = 1: the two-bit example of the literature check

Recomputed in `p3_eingriff.py`, part 3. With a = b = ¼:
- The chain is irreducible, both bits are sealed, and the kernel is not a product of its marginal kernels.
- P(Y = E) = 3/4, as the formula (a + b/2)/(a + b) says.
- I(Y;E) = 0.18872 bit and I(Y′;E) = 0.04557 bit > 0.
- nC = I(Y′;E|Y) = 0, hence e = 1.

Likewise for a = 1/3, b = 1/6 (P(Y = E) = 5/6; 0.34998 bit; 0.08170 bit) and for a = 1/10, b = 1/100.

The hand computation of the literature check is correct. The example is exactly case (ii) of Theorem 4.3: E is sealed, and K ≠ K_S ⊗ K_E. There is no contradiction. 4.3 proves the dichotomy that the literature check has as its own classification without proof, and I confirmed it exhaustively:
- in the grid {0, ½, 1}: 8 cases (ii);
- in the grid {0, ⅓, ⅔, 1}: 352 cases (ii) among 7716 correlated ones;
- correlated with a product kernel: in no case.

Two remarks:
- The condition of the literature check, I(Y′;E) > 0, is stronger than that of 4.3, I(Y;E) > 0. For sealed S, I(Y′;E) ≤ I(Y;E). At a + b = 1, I(Y;E) > 0 but I(Y′;E) = 0.
- "Theorem 8 of the note so far names only the first route" is correct for Theorem 8. Theorem 7 of the note, the PR box between sealed parts, is, however, the second route.

### (c) Theorem 4.4: the thermometer

**The example is correct** (`p3_eingriff.py`, part 4; `p2_vorhersage.py`, part 5):
- e = q = 1 − h(ε) and Z = L = H(X|Y) = h(ε), for all five ε of the table.
- With the product reference: e⊥ = 0 and inflow 1 bit.
- A linear program gives exactly ½ as the smallest maximal row-wise variation distance to a sealed kernel, for ε = 1/10 and for ε = 1/1000. "At least ½" is therefore sharp.
- 4.4(d) holds exhaustively in {0, ½, 1} (4390 defined cases, as in the text) and in {0, ⅓, ⅔, 1} on {0,1}² (144,852 cases). e⊥ = 1, sealing and e = 1 coincide without exception. The values deviate in both directions, by at most 0.574: e⊥ > e in 55,576 cases, e⊥ < e in 74,516, equal in 14,760.

**What is refuted.** Refuted is the causal reading "e(S) close to 1 means: S's future depends mainly on S". The thermometer copies the environment at every step, lies at least ½ away from any sealing, and nevertheless has e → 1. Under π, e measures how well S's state predicts its own future, not how strongly that future depends on it. Read precisely, e under π is informational closure in the sense of Bertschinger et al. A part also attains this by modeling its environment. Krakauer et al. write on this: "closure does not require causal independence"; both according to the literature check.

**What it means for clause 2.** [The draft](../../boundary_criterion/README.md#definition) justifies clause 2 by saying that otherwise every thermometer would be a subject. The degree e under π does not deliver this justification: a thermometer in a slow world gets a degree arbitrarily close to 1. There are two ways out, and both are decisions:
1. Measure clause 2 with an independent reference, for example e⊥ or e_u. Then the thermometer gets 0.
2. Read clause 2 as "S's future is predictable mainly from S's own state" and drop the justification by the thermometer.

**What it means for the note**, which defines e under π:
1. Theorem 1 (sealed ⇔ e = 1, where defined), Theorem 8 and the structural part of Theorem 9 remain correct. The boundary criterion, that is, lumpability, door, no-signaling and walls, depends on no reference.
2. Theorem 9 even becomes sharper: a self-share close to 1 does not mean that the kernel lies close to a sealing. The note's coupling table shows e → 1 while the kernel approaches a sealed one. The thermometer shows e → 1 at a distance of at least ½. The phrases "clause 2 becomes a degree" and "its self-dependence is a matter of degree" should say of what e is a degree: of predictability from itself under π.
3. The remark in G Def. 2 that for the factor the observational and the interventional version coincide "as long as one conditions on the full present world state" is correct as an identity: the inflow under π is an average over interventions with π weights. But it hides the fact that these weights are a stipulation and determine the value. Only the zero case is independent of the reference. For the thermometer the inflow is h(ε) → 0 with π weights and 1 bit with the product reference. For windows the note already uses an independent reference: in e(A), X ~ π_B is independent of Z₀. For factors it does not. The note should disclose or resolve this asymmetry. Its section "Open" so far names the reference only for windows.
4. The numbers in Theorem 9 depend on π. For the coupling table little changes: at c = 1, e⊥ = 0.7519 against 0.7834 under π (`p3_eingriff.py`, part 5). The statistics on the maximum criterion (934 of 1000, 300 of 300) have not been recomputed with any other reference.

**What it does not mean:**
- No theorem of the note is refuted, and the boundary criterion remains as it is.
- The thermometer does not become a subject, because the note sets no threshold.
- This does not make e⊥ the right reference. It needs product form and a choice of marginals. The uniform distribution of the automata report is another product reference, and the values lie far apart: rule 164 has e = 0.953 under π, e⊥ = 0.859 with π marginals and e_u = 0.597 with the uniform distribution (n = 12, m = 4, ε = 0.01; `p7_automaten_abgleich.py`).
- In substance the finding is not new (B8).
- For windows nothing changes.

### (d) Section 5: trade-off

**The bounds.** 5.1 to 5.3 are correct, and the proofs are complete. I confirmed them exhaustively in 780 and 120,900 checks (n = 3 and 4 respectively, k = 1 to 4), without violation. In addition there is the version without stationarity: with a uniform start and the sum of the actual inflows on the right-hand side, I computed 585 and 90,675 checks respectively, without violation.

**The sharpness is shown correctly.** I recomputed the shift register not only for m = 1 and 2 but for m = 1 to 4 (m′ = 2m; ε = ½ and 1/10; under π and with the product reference; `p4_zielkonflikt.py`, part 2):
- e = e⊥ = (m − 1)/m;
- Z = 1 bit;
- I(Y₁;X₀) = m = log₂|Σ|;
- W_k = k for k ≤ m;
- π agrees with the closed formula of the text (deviation ≤ 7·10⁻¹⁸).

Thus 5.1 is attained in both inequalities, 5.2 for k ≤ m, and 5.3 with W_k = kZ for k ≤ m. The claim for general m is consistent with this. On the count stated in 5.3, see B6.

**"More who, less world" is false for the image held.** This is correct, and also with the product reference. For the shift register, e⊥ = (m − 1)/m tends to 1, and after m steps W_m = m bit, that is, the whole capacity is world. The capacity conflict world image ≤ self-forgetting (2.2) holds without exception.

**"Under π even reversed" is correct only as a relative bound** (B1). As a rule of thumb in the reverse direction it is false.

### (e) Theorems 3.1 and 3.2: sufficient predictive image ⇔ constant rows on the fibers

The equivalence holds in both directions.
- **⇐:** if the rows are constant on the fibers, P(X₁ | X₀) is a function of Y₀, hence I(X₁;X₀|Y₀) = 0. With the Markov property, sufficiency for the whole future follows.
- **⇒:** because π > 0, I = 0 means that every row equals the π-average of its fiber. Then the rows of a fiber are equal.
- **Rank 1:** if q is undefined, K has rank 1, and everything holds for every σ.

Recomputed without deviation: 21 and 861 pairs with constant rows respectively, always sealed; two equal rows in 21 and 795 kernels respectively; never for permutation kernels. In the grid ¼ (n = 3) there are 324 pairs; among them are 9 pairs (3 kernels) of rank 1, for which q is undefined.

Implicitly, the direction ⇒ needs full support, that is, irreducibility. Under an initial distribution without full support, only the rows on the support count. In addition there is the edge case n = 2 in 3.2(b) (B10).

---

## 3. Theorems and automata report (task 5)

**Where both say the same thing, they agree:**
- Z = (1 − e)·I(Y′;X) is an identity.
- Sealed means: no image under intervention, at any horizon. This is 4.1; in the report, F_k = 0 exactly for rules 0, 51 and 204.
- The simultaneous image is the best (2.1(b)). In Table 4 of the report, H(B)/H(π) ≥ σ₁ holds in all rows.
- An almost lossless image exists only if the entropy of the whole lies barely above the capacity of the part. This is 2.1 with 2.3; in the report, Table 5.
- Sample from my own computation: e and e_u for rules 76, 164, 34, 170 and 204 agree with Table 2 to three digits.

**Where proofs.md renders the report imprecisely:** see B7. This concerns the direction of the effect in 7 classes, the confusion of u and ⊥, and the kink at 0.865, which holds only for m = 4.

**Compartments.** Compartments correlated under π (report, Part 5) do not contradict 4.3. 4.3 assumes exact sealing and irreducibility. With noise the compartments are not exactly sealed; without noise the chain is not irreducible. The report's "common origin", a mixture over beginnings, lies outside the hypotheses of 4.3. The sentence in 4.3 "under π there is only continually generated correlation" holds only within these hypotheses.

---

## 4. Novelty claims against the literature check (task 6)

| Claim in Section 9 | What the literature check has on it | Verdict |
|---|---|---|
| 2.2 "world image ≤ self-forgetting" | budget H(Y′) = A\* + nC + H(Y′\|X); "nC ≤ log\|Σ_Y\| − A\* always holds" ((e) 1). 2.2 is the same for offset k under stationarity. Dambre et al. 2012 as a long-term variant ((e) 7) | core known; new are the reading and the product-form addition |
| 2.4 look-back loss; "thesis for windows exactly when h(K) > 0" | thesis for windows not found; false in the equality case (own classification) | 2.4(b) is G 3.1, rewritten. The wording contradicts the literature check without naming the notion of image (B3) |
| 3.1/3.3 in the reading "self-inclusion forces deafness" | – | in order |
| 3.4 and 4.4, "in substance Ay and Polani" | Krakauer et al.: closure is possible without causal independence; Bertschinger et al.: NTIC, nontrivial closure by modeling the environment | substance known, and not only via Ay and Polani. New are the bound from 3.4 and the computed thermometer with distance ≥ ½ |
| 4.3 as a theorem | own classification without proof; building blocks Theorem 8 of the note and Rosas et al. 2020 (term E{ξ}) | in order; Rosas et al. should be cited |
| 5.1, form with e | not found | in order |
| 5.3 as a sharp rate bound; 5.5 refutation of the strong form | (e) 3: "The trade-off therefore holds for learning per step, not for the image" | The message of 5.5 is already in the literature check. New is the version for images under intervention (W_k, product reference) with the shift register as evidence |
| 6.2 "presumably folklore" | – | in order |
| q with 7.1 and 7.2 | not searched for | open |

The sentence "it did not specifically search for the other points" is not accurate. The literature check treats the substance of 2.2, 4.4 and 5.5 explicitly.

Missing are close relatives that it names:
- Fankhauser, Gonda and De les Coves 2025, the closest formal relative of the setting;
- Rosas et al. 2020;
- Kolchinsky and Wolpert 2018, stored versus observed information under intervention. This is exactly the distinction between correlation and W_k.
- Wolpert 2008, Prop. 5 and Cor. 4, which name finiteness itself as the reason.

---

## 5. Section 8: does the interpretation go beyond what is proved? (task 7)

| Item | Verdict |
|---|---|
| 8.1 purely dynamical | in order |
| 8.2 content beyond 1 to 3 | correct for simultaneous parts. False for windows, because at a visit the predictive image is sufficient (B2) |
| 8.3 thesis depends on the kind of part | "That it does not hold the whole losslessly is due solely to the dynamics generating randomness" goes too far: this holds only for the look-back from one state. In the trace sense, F_A = 0 suffices (B3). "In a deterministic world every perspective would hold a lossless image" is correct, but deterministic and irreducible here means: a single cycle |
| 8.4 The whole | "A reading through windows is lossy if and only if h(K) > 0" holds only for the look-back (B3). "Every reading from inside by a simultaneous part is lossy (2.1)" holds for state images. The predictive image is lossless in the author case (3.5) |
| 8.5 self-model theories | false for windows, and the paragraph contradicts itself (B2) |
| 8.6 clause 2 under π | The first sentence is false (B1). The statement about the structural reference is in order |
| 8.7 For the question | in order |

In principle, the interpretation stays with the dynamics and claims nothing about consciousness. It goes beyond what is proved in two places: it transfers theorems about factors to all parts, and it formulates inequalities as rules of thumb.

---

## 6. Verdict per theorem

| Theorem | Status in the text | Verdict | Finding |
|---|---|---|---|
| 1.1 Lemma | known | in order. The restriction "T in the future of s" is unnecessary | – |
| 2.1 | proved, known in substance | in order, numbers reproduced, also in the grid ¼ | B15 |
| 2.2 | proved (rewriting) | in order, including the product-form addition (76 cases, equality is attained) | B8 |
| 2.3 | proved | in order; (a) only sketched in general | B12, B14 |
| 2.4 | proved (from G 3.1) | proof in order, confirmed by two independent routes; the wording is too broad | B3 |
| 3.1 | proved, substance known | in order, both directions | B17 |
| 3.2 | proved | in order except for the edge case n = 2 | B10 |
| 3.3 | proved (rewriting) | in order | – |
| 3.4 | proved (rewritings) | inequalities in order and sharp; consequence in words false | B1 |
| 3.5 | example | in order | – |
| 4.1 | proved | in order (2457 sealed pairs; grid ¼: 1020) | – |
| 4.2 | proved (trivial) | in order | – |
| 4.3 | proved | theorem in order, also in the grid ⅓; interpretation of case (i) too strong | B5, B16 |
| 4.4 | proved; refutes the reading | in order; consequences for the note too brief; "if defined" is missing | B4, B8, B10 |
| 4.5 | proved | in order, table reproduced | – |
| 5.1 | rewriting, sharp | in order | B18 |
| 5.2 | rewriting, sharp | in order | B18 |
| 5.3 | proved, sharp | in order, also without stationarity; the stated count is misleading | B6 |
| 5.4 | proved | in order; make (b) more precise | B11 |
| 5.5 | strong form refuted | (a) to (c) and (e) in order; (d) reading false; remark on the automata imprecise | B1, B7 |
| 6.1 | proved (trivial) | in order | – |
| 6.2 | proved; (b) known | in order, all numbers reproduced | – |
| 6.3 | proved | in order as a statement about conserved quantities; restrict the reading; number not reproducible | B9, B14 |
| 6.4 | known | in order (placement) | – |
| 7.1 | proved | in order. "Logically independent except (b)" is correct: q → 1 at e = 0 is possible (q = 0.9997, `p2_vorhersage.py`, part 7) | – |
| 7.2 | proved | in order, table reproduced with 80 digits | – |
| 7.3 | proved | in order | – |

---

## 7. Unstated assumptions

1. All statements about loss hold under π or under the stationary trace measure respectively. With a non-stationary start, for example with a known initial state, there are trivially lossless images. Gap 7 in the text hints at this; it should be stated in the Result.
2. "Image" means the reading of a single state (Definition 1). For trajectory images, the thesis fails for both kinds of parts (Section 2(a)).
3. Irreducibility, that is, π > 0, is needed for the equivalences 3.1, 4.1 and 4.4(d).
4. References must have full support on Ω, not only "on the fibers" (Definition 4). Otherwise 4.1(d) ⇒ (a) does not follow.
5. The product reference ⊥ presupposes product form and a choice of marginals (4.4, 5.5).
6. For windows, the exit indicators N count as the window's own (5.4(b), e(A)).
7. "e = 1 ⇔ sealed" presupposes I(Y₁;X₀) > 0.

---

## 8. What must be corrected in proofs.md

1. **3.4, Result, 5.5(d), 8.6:** replace the reading "good state image ⇒ high self-share" by the relative version. Name the counterexample from B1.
2. **Result, 8.2, 8.5:** restrict "perceiving rules out a lossless image" and "loss ≥ inflow" to simultaneous parts. For windows: present and prediction are always lossless (B2).
3. **Result, Interpretation of 2.4, 8.3, 8.4, Section 9:** with the thesis for windows, name the target each time. Add two rows to the table: last visit, h(T_A) = 0; environment since the last visit (B3).
4. **4.4, consequences:**
   - the restriction of the reading of clause 2 and of the remark in G Def. 2;
   - the asymmetry between the reference for factors (π) and for windows (independent);
   - the dependence of the numbers in Theorem 9 of the note on π (B4).
5. **4.3:** weaken the interpretation of case (i) (B5).
6. **5.3:** refer the count 48 to I(Y_{1:k};X₀|Y₀). W_k = kZ for k ≥ 2 occurs only in the shift register (B6).
7. **4.4 and 5.5:**
   - restrict "the same effect" to freezing rules;
   - distinguish u and ⊥;
   - add "m = 4";
   - delete "local automaton blocks are a special case" (B7).
8. **Section 9:** downgrade the novelty of 2.2, 3.4/4.4 and 5.5. Correct the remark about the search of the literature check. Name the missing relatives (B8).
9. **Minor corrections:**
   - 6.3: assume a time-independent reading or aperiodicity (B9);
   - 3.2(b): assume n ≥ 3 (B10);
   - 4.4(d): add "if defined" (B10);
   - 5.4(b): count N as well, and do not encode X as ⊥ (B11);
   - 2.3(a): one sentence on the general factor (B12);
   - make the references to G unambiguous (B13);
   - output the kernels for 6.3(b) (B14).

---

## 9. Code and outputs (`theory_code/`)

| File | Checks | Output | Run time |
|---|---|---|---|
| `mk.py` | own tools: exact fractions, tests for independence and functional dependence, trace kernels, interventional measure | – | – |
| `p1_zustand.py` | 2.1 to 2.4, 7.3, product-form addition to 2.2, 2.3(a) in general | `out_p1_zustand.txt` | 20 s |
| `p2_vorhersage.py` | 3.1 to 3.5, 7.1, 7.2, counterexample for B1, q → 1 at e = 0 | `out_p2_vorhersage.txt` | 29 s |
| `p2b_rand.py` | 7.2(b) with 80 digits | `out_p2b_rand.txt` | < 1 s |
| `p3_eingriff.py` | 4.1, 4.3, 4.4 (including the linear program), 4.5, literature example, the note's coupling example, example for B5 | `out_p3_eingriff.txt` | 45 s |
| `p4_zielkonflikt.py` | 5.1 to 5.4, shift register m = 1 to 4, rule 170 with m = 8 | `out_p4_zielkonflikt.txt` | 129 s |
| `p5_gesetz.py` | 6.2 with the printed kernels, 6.3, periodic chain | `out_p5_gesetz.txt` | < 1 s |
| `p6_fenster_sinne.py` | task 4(a): notions of image for the window, counts, 8.5 | `out_p6_fenster_sinne.txt` | 3 s |
| `p7_automaten_abgleich.py` | task 5: e, e_u and e⊥ for five rules; sign of e − e_u in the report | `out_p7_automaten_abgleich.txt` | < 1 s |
| `p8_rest.py` | numbers for 4.3 (both cases) and 5.5(e) | `out_p8_rest.txt` | < 1 s |

Each script runs on its own, with absolute paths (in this repository, paths relative to the script's folder), and needs only Python 3, numpy, scipy and mpmath.
