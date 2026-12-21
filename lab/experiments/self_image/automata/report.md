# Clause 4 in elementary cellular automata: self-image, world image and self-share

Sub-report "Automata" on the fourth clause of the draft "information for S" (S carries an image of a whole in which S occurs), following the note on the boundary criterion ([`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md)) and the automata report ([`../../boundary_criterion/automata/report.md`](../../boundary_criterion/automata/report.md), with its corrections box). As of 15 December 2026. Computed on a cloud machine, one process per run.

Every number comes from a file in this folder; below each table are the CSV file and the script that produced it. The scripts are in `code/`; `markov`, `selfimage`, `abteil` and `apflow` are the programs built from the `.c` sources there, and the compiled binaries are not in this repository. Prose and tables use decimal points; the tables match the CSV files. All information quantities are in bit.

**Revised after independent verification** ([`../verification/automata.md`](../verification/automata.md), code in `../verification/automata_code/`). The verifier recomputed all tables, profiles and numbers in the prose with their own code (largest deviation 5·10⁻¹¹ bit) and proved the four theorems. They found one error, three gaps and nine imprecisions. Every change is marked *[after verification, Nr.]*; the numbers follow Section 6 of the verification report (1 to 8 required; 9a and 9b recommended: justification of the self-image with the record variant, "stationary" instead of "observed"). Newly computed for this were the weighting π_B ⊗ π_E (`apflow.c`), the kink for blocks of up to 14 cells (`knick_m.py`) and the compartments at ε = 10⁻⁴ and 10⁻⁵ (`abteile_eps.py`).

## 0. Summary

1. **Checks.** All 50 checks pass. Rules 204, 0 and 170 are checked against closed formulas, the inflow under intervention against a closed formula, three cases against a computation with the full transition matrix, and all overlaps with the report (one-step and multistep quantities at n = 10 and 12); the largest deviation from the report is 8.1·10⁻¹² bit. The residuals of the stationary distributions are at most 5.81·10⁻¹⁴ *[after verification, 8]*.
2. **Self-share and inflow.** Z = I(B′;E|B) = (1 − e)·I(B′;X) holds identically and agrees with the report. Under intervention (uniform initial states), the inflow is a property of the rule alone: Z_u = (λ_l + λ_r)(1 − h(ε)), λ = share of neighborhoods in which f depends on the left or on the right neighbor, respectively. Apart from 51 and 204 (e_u = 1), e_u at m = 4 lies between 0.500 and 0.865 (rules 35/140); under π, e is much higher for freezing rules (rule 76: 0.992 versus 0.858). Because λ_l + λ_r is at least ½ for every class that is not sealed, e_u ≤ 1 − 1/(2m) holds *[after verification, 2]*.
3. **World image.** Under π, the correlation I(B;E) at n = 12, m = 4, ε = 0.01 ranges from 0 (uniform π) to 2.980 bit (rules 105/150). Under intervention, the world image F_k = I(B_(t+k);E_t|B_t) is zero for all k exactly for 0, 51, 204, under every weighting with full support *[after verification, 3]*; with uniform intervention it otherwise reaches up to 3.288 bit (rule 90). Conveyor rules collect it slowly: at ε = 0.001, rule 35 has an inflow of 0.494 bit per step and a world image of 2.815 bit after k = 10 steps. That is the value for n = 12; for n = 8 to 12 it lies between 2.582 and 2.899 bit, and at n = 12 the maximum already lies in the wrap-around range of the ring (k ≥ n − m) *[after verification, 4]*.
4. **Self-image.** Under π, σ_k = I(B_t;X_(t+k))/H(X_(t+k)) is always largest at k = 1 (data processing; in the data no σ_k exceeds the value σ₁ by more than 2.6·10⁻¹²). At n = 12, m = 4, ε = 0.01, σ₁ lies between 0 and 0.452 (rule 14); uniform π gives 0.306. For blocks of 4 cells the image is predominantly about B itself (about the rest at k = 1 at most 42% at n = 12, ε = 0.01, rule 90; over all n and ε at most 49.6%); for 2 cells it is not: there, in 383 of 1637 cases more than half is about the rest (in 42 more exactly half), for rule 90 all of it *[after verification, 1]*. For conveyors the image moves into the rest as k grows. It becomes almost lossless only when the whole has hardly any entropy; this already follows from σ ≤ H(B)/H(π) *[after verification, 9a]*: σ₁ = 0.969 for rule 90, n = 6, ε = 0.001, m = 4; the bound 1 − n·h(ε)/H(π) lies at 0.983 there.
5. **Trade-off.** Under π there is high self-share with much world: e = 0.959 with I(B;E) = 1.033 bit (rules 23/77/178/232), e = 0.939 with 3.886 bit (105/150 at ε = 0.001). For 23/77/178/232 this is common phase, not reception: the π-weighted flow is only 0.067 bit. For 105/150, "no reception" is an interpretation (flow 0.364 bit at ε = 0.001, 1.726 bit at ε = 0.01) *[after verification, 6]*. Whether the trade-off exists under intervention depends on three choices *[after verification, 2]*. (a) With uniform intervention, the self-share under the same weighting and m = 4, only 51 and 204 lie above e_u = 0.865, without a world image; the front is a staircase with a gap from e = 1 to 0.865 and a steep rise at rule 35. The gap follows from e_u ≤ 1 − 1/(2m) and shrinks with m: the kink lies at 0.737, 0.865, 0.931 and 0.960 for m = 2, 4, 8 and 14. (b) With the weighting π_B ⊗ π_E, which the definition of Ay and Polani yields in the stationary process, there is no gap: 15 classes lie above 0.865, 12 of them with 0.112 to 0.245 bit of world image (n = 12, m = 4, ε = 0.01); the front falls off steeply. (c) With the self-share of the note (under π), rule 164 has e = 0.953 with 1.782 bit of world image under uniform intervention. From n = 2m on, the intervention fronts hardly depend on the ring size (the area varies by at most 0.021, under π_B ⊗ π_E by 0.016); the front under π varies by up to 0.371, with the divisibility of n.
6. **Compartments.** In 344 configurations (39 wall classes, n = 10 to 12, compartments of 2 to 4 cells), without noise no change beyond the wall words changes the trajectory of the compartment: 0 deviations across 105,528 initial states and 2^n steps each. A stationary distribution exists only with noise, however, and then the image is positive as well. "Correlated, but no image" therefore holds as the limit ε → 0 *[after verification, 5]*: of the 95 configurations (n = 10, 12) with I(B;O|A) > 0.001 bit at ε = 0.001, 88 keep more than 0.001 bit at ε = 10⁻⁵, while the largest F_k there is at most 2.8% of it and falls with ε. Exceptions: in 7 configurations (rules 1, 5, 94) the correlation itself vanishes with ε, and for rule 13 (m = 3) the image is 27 to 42 times larger than the correlation at every ε.

## 1. Framework and quantities

The ring has n cells, bit i of the state is cell i, rules after Wolfram. The chain is X_(t+1) = F(X_t) ⊕ η_t; after the step, each cell flips independently with probability ε. For ε > 0 all transitions are possible, π is unique and shift-invariant; the position of the block plays no role. The block B consists of m adjacent cells, E is the rest of the ring, X = (B, E). The computation covers the 88 class representatives, m = 2, 3, 4, n = 6 to 12, ε ∈ {0.001, 0.01, 0.1} and horizons k = 0 to 24. Reflection and complement leave all quantities unchanged (the noise is symmetric, π and u map to themselves), so the representatives suffice.

**Intervention.** An intervention sets the full state X_t = x (start in x). Because X_t is the full state of a Markov chain, the law of X_(t+k) after setting is the same as after conditioning: P^k(x, ·). Differences between "stationary weighted" and "uniformly set" arise only from the weighting of the set states. Three weightings are computed: π (as often as the dynamics itself visits the states), u, the uniform distribution on all 2^n states (every alternative that the dynamics admits, once; B_t and E_t independent), and π_B ⊗ π_E, the marginals of block and rest under π, combined independently *[after verification, 3]*. Before the verification, the pairing under π was called "observed". In the note (Theorem 3), however, "observed" means: conditioned on the part's own history instead of on the world state. Here the conditioning is always on the full world state, and the pairing is now called "stationary" *[after verification, 9b]*.

**Quantities.** All exact from the transition matrix, without sampling.

| Quantity | Definition | Role |
| --- | --- | --- |
| e | I(B′;B)/I(B′;X) under π; undefined if I(B′;X) < 0.01 bit | self-share (clause 2), as in the report |
| Z | I(B′;E\|B) = I(B′;X) − I(B′;B) = (1 − e)·I(B′;X) | inflow per step (leak L of the report) |
| e_u, Z_u | the same under u | self-share and inflow under intervention |
| I(B;E) | I(B_t;E_t) under π | world image as correlation |
| F_k | I(B_(t+k);E_t\|B_t) under u | world image under intervention, horizon k (clause 1) |
| W_u | max F_k over k = 1..24 | world image under intervention, one value per block |
| L_k, W_π | I(B_(t+k);E_t\|B_t) under π, max over k | multistep leak of the report = intervention with π weights |
| e_ap, W_ap | e and max_k I(B_(t+k);E_t\|B_t) under π_B ⊗ π_E *[after verification, 2]* | intervention with the weighting after Ay and Polani |
| σ_k | I(B_t;X_(t+k))/H(X_(t+k)) under π | self-image (clause 4) |
| Self_k | I(B_t;B_(t+k)) | part of the image about B itself |
| World_k | I(B_t;E_(t+k)\|B_(t+k)) = I(B_t;X_(t+k)) − Self_k | part about the rest |
| Red_k | Self_k + I(B_t;E_(t+k)) − I(B_t;X_(t+k)) | co-information: what B knows twice over, about itself and about the rest |

**Why F_k as the measure under intervention.** (i) F_k has the form of the information flow of Ay and Polani (2008) from E_t to B_(t+k) with B_t held fixed, evaluated with a stipulated uniform reference. Their definition fixes the reference itself: the quantity held fixed according to its observed distribution, the source according to its distribution under intervention in the quantity held fixed. In the stationary process, read as a causal network over time, E_t is not a descendant of B_t; this gives π_B ⊗ π_E (the verifier's reading, finding 6; the source has not been reread here). The uniform distribution is therefore a stipulation, like the maximum-entropy reference in effective information. The zeros of F_k do not depend on it (0, 51, 204 under every weighting with full support); what depends on it are all numerical values, the gap, the kink and the hard trade-off (Section 4). That is why π_B ⊗ π_E now stands alongside it *[after verification, 3]*. F_k is the mean Kullback-Leibler divergence of the law of B_(t+k) with E_t set from its mean over all E_t, that is, exactly "how strongly the distribution of B_(t+k) changes when one changes E_t". (ii) Because u has full support, F_k = 0 if and only if the law of B_(t+k) depends on E_t for no b; that is the criterion of clause 1 at horizon k. (iii) The unit bit makes F_k comparable with I(B;E) and Z, and F_1 = Z_u. (iv) Under u, B_t and E_t are independent; the correlation that π builds up between them cannot appear as an effect. With π as the weighting one obtains L_k, the multistep leak of the report; it is shown alongside in all tables. For the compartments (Part 5), where the point is an exact zero, the worst case is added: D_k = max over b and pairs e, e′ of the total variation between the laws of B_(t+k); it needs no weighting.

**Self-image and bounds.** B_t is a function of X_t, and X_t → X_(t+k) → X_(t+k+1) is a Markov chain. Hence I(B_t;X_(t+k)) falls with k, for every initial distribution; under π, H(X_(t+k)) = H(π) is fixed, so σ_k is largest at k = 1. In addition, σ_k ≤ H(B)/H(π) and σ_1 ≤ I(X_t;X_(t+1))/H(π) = 1 − n·h(ε)/H(π) hold, because given X_t, X_(t+1) has exactly n·h(ε) bit of entropy.

**Why σ_k, and what is stipulated in it** *[after verification, 9a]*. σ_k measures what share of the uncertainty of the future whole is contained in the present block: an image of the whole in which the block occurs, as a prediction. Three choices are built into it. Direction: "S carries an image" can just as well mean record, I(B_(t+k);X_t), the earlier whole in the present block; under uniform intervention this quantity splits exactly into the self term and the world image F_k and connects clause 4 to clause 1 (Section 3.4). Reference: σ is a correlation under π; its world share can be common origin, and Red shows only the co-information, not the origin. Normalization: through H(X_(t+k)), σ is above all a size ratio; for uniform π, σ₁ = m(1 − h(ε))/n exactly, and σ_k ≤ H(B)/H(π) always holds. The statements on the self-image hold for this choice.

## 2. Method and checks

- **Stationary distribution:** `markov.c`, taken over unchanged from the report (GTH method on the chain of the image of F). Recomputed for n = 6 to 11; for n = 12 the report's files were read (not included in this repository); `selfimage` recomputes the residual ‖πP − π‖₁ itself on every run.
- **Profiles:** `selfimage.c`. Backward g_k(x, ·) = P(B_(t+k) = · | X_t = x) via g_k(x, ·) = (N g_(k−1))(F(x), ·), with the noise matrix N as a Kronecker product, never dense. Forward V_k(y, b) = P(B_t = b, X_(t+k) = y) via V_k = N·(V_(k−1) pushed through F). Both for both weightings π and u, k = 0 to 24, m = 2, 3, 4. A run for n = 12 and one ε takes about 0.2 s; all 88 classes and seven ring sizes about two minutes.
- **Compartments:** `abteil.c` (Part 5).
- **Evaluation:** `analysis.py` (summary, Pareto fronts), `figure.py` (Figure 1), the German original of this report: `make_report.py`.
- **After the verification** *[after verification, 2, 3, 5]*: `apflow.c` with `sweep_ap.py` (weighting π_B ⊗ π_E, all 88 classes, n = 6 to 12), `knick_m.py` (e_u for blocks of up to 14 cells via the stretch of m + 2 cells, checked against the ring computation at m = 2 to 4) and `abteile_eps.py` (π at ε = 10⁻⁴ and 10⁻⁵ with `markov.c`, compartments for n = 10 and 12).

**Table 1.** Checks. "Largest deviation" is the absolute value in bit (dimensionless for σ and e); the output has twelve significant digits, hence deviations around 10⁻¹¹.

| Check | Quantities | Cases | Largest deviation | Tolerance | Passed |
| --- | --- | --- | --- | --- | --- |
| Rule 204: I = m(1 − h(ε_k)), world 0 | Rec, Self, World, Pred, HX, PredSelf, PredWorld, PredE | 25200 | 6.4e-12 | 1.0e-09 | yes |
| Rule 0: everything 0 for k ≥ 1 | Rec, Self, World, Pred, PredSelf, PredWorld, PredE | 21168 | 1.5e-12 | 1.0e-09 | yes |
| Rule 0: I(B;E) = 0 under π (product measure) | PredE k=0 | 63 | 2.9e-14 | 1.0e-09 | yes |
| Rule 0: H(π) = n·h(ε) | H_pi | 21 | 2.7e-13 | 1.0e-09 | yes |
| Rule 170: overlap formula | Rec, Self, World, Pred, HX, PredSelf, PredWorld, PredE | 25200 | 6.4e-12 | 1.0e-09 | yes |
| Report n = 10: I(B′;X) | Rec k=1 | 792 | 5.0e-12 | 1.0e-10 | yes |
| Report n = 10: I(B′;B) | Self k=1 | 792 | 5.0e-12 | 1.0e-10 | yes |
| Report n = 10: leak L | World k=1 | 792 | 5.1e-12 | 1.0e-10 | yes |
| Report n = 10: e (where I ≥ 0.01 bit) | Self/Rec | 736 | 8.1e-12 | 1.0e-09 | yes |
| Report n = 12: I(B′;X) | Rec k=1 | 792 | 5.1e-12 | 1.0e-10 | yes |
| Report n = 12: I(B′;B) | Self k=1 | 792 | 5.1e-12 | 1.0e-10 | yes |
| Report n = 12: leak L | World k=1 | 792 | 5.1e-12 | 1.0e-10 | yes |
| Report n = 12: e (where I ≥ 0.01 bit) | Self/Rec | 736 | 7.2e-12 | 1.0e-09 | yes |
| Report, multistep: I(B_s;X) | Rec | 1200 | 5.0e-12 | 1.0e-10 | yes |
| Report, multistep: I(B_s;B_0) | Self | 1200 | 5.0e-12 | 1.0e-10 | yes |
| Report, multistep: L_s | World | 1200 | 5.0e-12 | 1.0e-10 | yes |
| Identity I(B_t;B_(t+k)) forward = backward | PredSelf-Self | 277200 | 1.0e-11 | 1.0e-10 | yes |
| Chain rule Rec = Self + World | Rec-Self-World | 277200 | 1.0e-11 | 1.0e-10 | yes |
| Chain rule Pred = PredSelf + PredWorld | Pred-PredSelf-PredWorld | 277200 | 1.0e-11 | 1.0e-10 | yes |
| Stationarity H(X_(t+k)) = H(π) | HX | 138600 | 5.0e-11 | 1.0e-09 | yes |
| Residual ‖πP − π‖₁ | all π | 1848 | 5.8e-14 | 1.0e-12 | yes |
| Data processing: I(B_t;X_(t+k)) falls with k (π) | largest increase | 138600 | 7.6e-14 | 1.0e-10 | yes |
| Data processing: I(B_(t+k);X_t) falls with k (π) | largest increase | 138600 | 5.1e-14 | 1.0e-10 | yes |
| π for n = 10: own computation against the report (repetition with the same `markov.c`, not an independent check; independently confirmed in the verification report, finding 1) *[after verification, 8]* | largest difference | 264 | 0.0e+00 | 1.0e-12 | yes |
| Uniform distribution: the report's stretch method | Rec k=1, Self k=1 | 1584 | 5.9e-12 | 1.0e-10 | yes |
| Dense computation: rule 110, n = 7, ε = 0.1, m = 3 | all 8 quantities, both weightings | 144 | 4.6e-12 | 1.0e-09 | yes |
| Dense computation: rule 73, n = 8, ε = 0.01, m = 2 | all 8 quantities, both weightings | 144 | 4.8e-12 | 1.0e-09 | yes |
| Dense computation: rule 184, n = 8, ε = 0.001, m = 4 | all 8 quantities, both weightings | 112 | 4.9e-12 | 1.0e-09 | yes |
| Inflow under the uniform distribution: (λ_l + λ_r)(1 − h(ε)) | World u k=1 | 5544 | 5.1e-12 | 1.0e-09 | yes |

Source: `checks.csv`, produced by `code/checks.py` (from `profile/profile_n*.csv` of `code/sweep.py`, not included in this repository, and from the report's files).

The column names of the profiles (`profile/profile_n*.csv`, not included in this repository; column `ref` = `pi` or `u`): `Rec` = I(B_(t+k);X_t), `Self` = I(B_(t+k);B_t), `World` = I(B_(t+k);E_t|B_t) (under u: F_k, under π: L_k), `Pred` = I(B_t;X_(t+k)), `HX` = H(X_(t+k)), `PredSelf` = Self_k, `PredWorld` = World_k, `PredE` = I(B_t;E_(t+k)).

The closed formulas: for rule 204, I(B_(t+k);X_t) = I(B_t;X_(t+k)) = m·(1 − h(ε_k)) with ε_k = (1 − (1 − 2ε)^k)/2, all about B itself, nothing about the rest. For rule 0, everything is zero for k ≥ 1, and H(π) = n·h(ε). For rule 170 (shift, x′_i = x_(i+1)), B_(t+k) contains the cells k to k + m − 1 of X_t; the portion of these that lay in B_t gives Self_k, the remainder World_k, each times (1 − h(ε_k)), also after the circuit around the ring.

## 3. Parts 1 to 3: all 88 classes at n = 12

Table 2 shows all quantities for a block of m = 4 cells on the ring of 12 cells at ε = 0.01. The same quantities for m = 2, 3, n = 6 to 12 and all three ε are in `zusammenfassung.csv`. e is not defined for 8 classes (0, 8, 32, 40, 128, 136, 160, 168): there π has 0.884 to 0.886 of its mass on the zero state ((1 − ε)^12 = 0.886), the rest are noise neighbors, and the block has nothing to predict.

**Table 2.** n = 12, m = 4, ε = 0.01. k_u, k_π: horizon of the maximum. e_ap, W_ap: under π_B ⊗ π_E *[after verification, 2]*. World share = World₁/I(B_t;X_(t+1)), only where this image has at least 0.01 bit.

| Class | e | Z | e_u | Z_u | I(B;E) | W_u | k_u | W_π | k_π | e_ap | W_ap | σ₁ | World share | Red₁ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | – | 0.000 | – | 0.000 | 0.000 | 0.000 | – | 0.000 | – | – | 0.000 | 0.000 | – | 0.000 |
| 1 | 0.784 | 0.595 | 0.726 | 0.460 | 0.726 | 0.559 | 2 | 0.595 | 1 | 0.674 | 0.887 | 0.334 | 0.21 | 0.410 |
| 2 | 0.764 | 0.504 | 0.750 | 0.460 | 0.280 | 1.186 | 5 | 1.476 | 4 | 0.752 | 1.426 | 0.305 | 0.23 | 0.165 |
| 3 | 0.880 | 0.373 | 0.830 | 0.460 | 0.457 | 1.769 | 8 | 1.865 | 9 | 0.832 | 1.918 | 0.322 | 0.12 | 0.279 |
| 4 | 0.985 | 0.035 | 0.753 | 0.460 | 0.084 | 0.460 | 1 | 0.035 | 1 | 0.900 | 0.216 | 0.294 | 0.01 | 0.084 |
| 5 | 0.775 | 0.748 | 0.674 | 0.919 | 0.914 | 0.919 | 1 | 0.748 | 1 | 0.677 | 1.029 | 0.344 | 0.22 | 0.553 |
| 6 | 0.742 | 0.741 | 0.681 | 0.919 | 0.867 | 1.491 | 5 | 1.598 | 4 | 0.708 | 1.622 | 0.339 | 0.24 | 0.539 |
| 7 | 0.921 | 0.110 | 0.724 | 0.919 | 1.016 | 1.542 | 10 | 0.342 | 11 | 0.722 | 1.144 | 0.426 | 0.08 | 0.960 |
| 8 | – | 0.001 | 0.750 | 0.460 | 0.000 | 0.460 | 1 | 0.001 | 1 | – | 0.001 | 0.002 | – | 0.000 |
| 9 | 0.741 | 0.829 | 0.681 | 0.919 | 1.511 | 1.642 | 4 | 1.389 | 4 | 0.668 | 1.657 | 0.380 | 0.24 | 0.919 |
| 10 | 0.763 | 0.653 | 0.667 | 0.919 | 0.420 | 1.943 | 6 | 1.978 | 4 | 0.714 | 1.925 | 0.319 | 0.23 | 0.299 |
| 11 | 0.840 | 0.430 | 0.715 | 0.919 | 1.582 | 1.932 | 5 | 0.988 | 5 | 0.704 | 1.549 | 0.424 | 0.16 | 1.313 |
| 12 | 0.990 | 0.027 | 0.826 | 0.460 | 0.210 | 0.460 | 1 | 0.027 | 1 | 0.926 | 0.190 | 0.307 | 0.01 | 0.193 |
| 13 | 0.936 | 0.090 | 0.711 | 0.919 | 1.062 | 0.994 | 2 | 0.090 | 1 | 0.712 | 0.511 | 0.430 | 0.06 | 1.010 |
| 14 | 0.863 | 0.348 | 0.724 | 0.919 | 1.688 | 1.800 | 5 | 0.683 | 4 | 0.695 | 1.440 | 0.452 | 0.13 | 1.447 |
| 15 | 0.750 | 0.919 | 0.750 | 0.919 | 0.000 | 3.053 | 4 | 3.053 | 4 | 0.750 | 3.053 | 0.306 | 0.25 | 0.000 |
| 18 | 0.596 | 1.183 | 0.682 | 0.919 | 1.314 | 1.778 | 3 | 1.884 | 2 | 0.628 | 1.846 | 0.316 | 0.33 | 0.396 |
| 19 | 0.971 | 0.055 | 0.843 | 0.460 | 0.970 | 0.601 | 2 | 0.088 | 24 | 0.958 | 0.208 | 0.375 | 0.03 | 0.918 |
| 22 | 0.613 | 1.188 | 0.597 | 1.379 | 1.422 | 2.372 | 3 | 1.905 | 3 | 0.577 | 2.252 | 0.320 | 0.30 | 0.511 |
| 23 | 0.959 | 0.061 | 0.707 | 0.919 | 1.033 | 0.919 | 1 | 0.067 | 24 | 0.940 | 0.245 | 0.413 | 0.04 | 0.982 |
| 24 | 0.753 | 0.533 | 0.652 | 0.919 | 0.235 | 1.452 | 5 | 1.438 | 4 | 0.713 | 1.373 | 0.301 | 0.24 | 0.106 |
| 25 | 0.792 | 0.707 | 0.734 | 0.919 | 1.430 | 1.909 | 4 | 1.315 | 5 | 0.742 | 1.763 | 0.369 | 0.19 | 0.894 |
| 26 | 0.604 | 1.331 | 0.602 | 1.379 | 0.604 | 2.256 | 3 | 2.151 | 3 | 0.585 | 2.291 | 0.306 | 0.35 | -0.126 |
| 27 | 0.817 | 0.629 | 0.737 | 0.919 | 0.705 | 1.893 | 8 | 1.866 | 8 | 0.759 | 1.926 | 0.333 | 0.18 | 0.305 |
| 28 | 0.812 | 0.377 | 0.717 | 0.919 | 0.938 | 1.075 | 2 | 0.377 | 1 | 0.652 | 0.841 | 0.356 | 0.16 | 0.619 |
| 29 | 0.776 | 0.766 | 0.734 | 0.919 | 0.476 | 0.919 | 1 | 0.766 | 1 | 0.731 | 0.919 | 0.322 | 0.22 | 0.167 |
| 30 | 0.625 | 1.378 | 0.625 | 1.379 | 0.299 | 2.750 | 3 | 2.725 | 3 | 0.623 | 2.747 | 0.295 | 0.33 | -0.347 |
| 32 | – | 0.001 | 0.753 | 0.460 | 0.000 | 0.460 | 1 | 0.001 | 1 | – | 0.001 | 0.002 | – | 0.000 |
| 33 | 0.761 | 0.694 | 0.683 | 0.919 | 0.681 | 1.507 | 2 | 0.694 | 1 | 0.640 | 1.083 | 0.326 | 0.22 | 0.307 |
| 34 | 0.764 | 0.626 | 0.826 | 0.460 | 0.210 | 1.977 | 5 | 2.004 | 4 | 0.785 | 1.976 | 0.307 | 0.23 | 0.107 |
| 35 | 0.881 | 0.371 | 0.865 | 0.460 | 0.815 | 1.535 | 8 | 1.405 | 8 | 0.835 | 1.466 | 0.343 | 0.11 | 0.580 |
| 36 | 0.962 | 0.065 | 0.660 | 0.919 | 0.087 | 0.919 | 1 | 0.065 | 1 | 0.883 | 0.216 | 0.280 | 0.02 | 0.069 |
| 37 | 0.696 | 1.015 | 0.597 | 1.379 | 1.414 | 2.065 | 2 | 1.403 | 3 | 0.601 | 1.896 | 0.352 | 0.26 | 0.773 |
| 38 | 0.719 | 0.844 | 0.727 | 0.919 | 0.424 | 1.938 | 5 | 2.049 | 4 | 0.719 | 1.955 | 0.315 | 0.27 | 0.145 |
| 40 | – | 0.002 | 0.681 | 0.919 | 0.000 | 0.919 | 1 | 0.002 | 1 | – | 0.002 | 0.004 | – | 0.000 |
| 41 | 0.632 | 1.198 | 0.603 | 1.379 | 1.125 | 2.209 | 3 | 1.907 | 3 | 0.589 | 2.125 | 0.322 | 0.31 | 0.295 |
| 42 | 0.757 | 0.804 | 0.724 | 0.919 | 0.246 | 2.494 | 5 | 2.568 | 4 | 0.736 | 2.553 | 0.314 | 0.24 | 0.140 |
| 43 | 0.866 | 0.336 | 0.742 | 0.919 | 1.664 | 2.016 | 4 | 0.647 | 4 | 0.699 | 1.609 | 0.451 | 0.13 | 1.449 |
| 44 | 0.964 | 0.080 | 0.727 | 0.919 | 0.291 | 1.018 | 2 | 0.080 | 1 | 0.864 | 0.320 | 0.305 | 0.02 | 0.231 |
| 45 | 0.625 | 1.378 | 0.625 | 1.379 | 0.096 | 2.614 | 3 | 2.614 | 3 | 0.625 | 2.615 | 0.295 | 0.35 | -0.389 |
| 46 | 0.807 | 0.556 | 0.716 | 0.919 | 1.471 | 1.792 | 6 | 1.815 | 6 | 0.700 | 1.832 | 0.386 | 0.19 | 0.968 |
| 50 | 0.968 | 0.059 | 0.858 | 0.460 | 0.988 | 0.871 | 2 | 0.090 | 24 | 0.956 | 0.238 | 0.382 | 0.03 | 0.943 |
| 51 | 1.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | – | 0.000 | – | 1.000 | 0.000 | 0.306 | 0.00 | 0.000 |
| 54 | 0.763 | 0.822 | 0.733 | 0.919 | 1.478 | 1.922 | 3 | 1.459 | 3 | 0.713 | 1.887 | 0.358 | 0.19 | 0.832 |
| 56 | 0.770 | 0.626 | 0.717 | 0.919 | 0.552 | 1.798 | 4 | 1.661 | 4 | 0.699 | 1.668 | 0.323 | 0.22 | 0.316 |
| 57 | 0.797 | 0.453 | 0.739 | 0.919 | 0.910 | 1.268 | 2 | 0.795 | 3 | 0.651 | 1.103 | 0.345 | 0.17 | 0.497 |
| 58 | 0.843 | 0.383 | 0.733 | 0.919 | 1.243 | 1.543 | 5 | 1.063 | 5 | 0.782 | 1.304 | 0.385 | 0.15 | 0.915 |
| 60 | 0.750 | 0.919 | 0.750 | 0.919 | 1.723 | 2.590 | 4 | 2.590 | 4 | 0.750 | 2.590 | 0.313 | 0.14 | 1.049 |
| 62 | 0.801 | 0.667 | 0.729 | 0.919 | 0.908 | 1.494 | 4 | 0.929 | 5 | 0.755 | 1.251 | 0.337 | 0.18 | 0.415 |
| 72 | 0.839 | 0.017 | 0.682 | 0.919 | 0.015 | 0.919 | 1 | 0.017 | 1 | 0.966 | 0.003 | 0.083 | 0.15 | 0.000 |
| 73 | 0.691 | 1.080 | 0.601 | 1.379 | 1.416 | 1.757 | 2 | 1.206 | 2 | 0.609 | 1.654 | 0.350 | 0.27 | 0.593 |
| 74 | 0.717 | 0.894 | 0.602 | 1.379 | 1.024 | 1.926 | 4 | 1.880 | 5 | 0.658 | 1.940 | 0.349 | 0.27 | 0.467 |
| 76 | 0.992 | 0.026 | 0.858 | 0.460 | 0.187 | 0.460 | 1 | 0.036 | 18 | 0.964 | 0.112 | 0.311 | 0.01 | 0.170 |
| 77 | 0.959 | 0.061 | 0.707 | 0.919 | 1.033 | 0.919 | 1 | 0.067 | 24 | 0.940 | 0.245 | 0.413 | 0.04 | 0.982 |
| 78 | 0.925 | 0.130 | 0.733 | 0.919 | 1.076 | 1.100 | 2 | 0.130 | 1 | 0.725 | 0.542 | 0.396 | 0.07 | 0.986 |
| 90 | 0.500 | 1.838 | 0.500 | 1.838 | 2.653 | 3.288 | 2 | 3.288 | 2 | 0.500 | 3.288 | 0.337 | 0.42 | 1.111 |
| 94 | 0.811 | 0.526 | 0.600 | 1.379 | 1.296 | 1.995 | 3 | 0.526 | 1 | 0.609 | 1.146 | 0.370 | 0.16 | 1.018 |
| 104 | 0.805 | 0.016 | 0.597 | 1.379 | 0.009 | 1.781 | 2 | 0.016 | 1 | 0.934 | 0.004 | 0.066 | 0.16 | -0.002 |
| 105 | 0.696 | 1.117 | 0.500 | 1.838 | 2.980 | 3.250 | 2 | 1.726 | 2 | 0.500 | 3.250 | 0.427 | 0.17 | 2.018 |
| 106 | 0.635 | 1.329 | 0.625 | 1.379 | 0.359 | 2.651 | 3 | 2.574 | 4 | 0.634 | 2.629 | 0.298 | 0.32 | -0.244 |
| 108 | 0.900 | 0.309 | 0.733 | 0.919 | 0.363 | 0.971 | 3 | 0.309 | 1 | 0.841 | 0.505 | 0.313 | 0.08 | 0.101 |
| 110 | 0.712 | 1.021 | 0.729 | 0.919 | 1.152 | 2.102 | 4 | 2.038 | 3 | 0.702 | 2.118 | 0.326 | 0.24 | 0.361 |
| 122 | 0.639 | 1.224 | 0.600 | 1.379 | 1.567 | 2.331 | 3 | 2.123 | 3 | 0.572 | 2.395 | 0.342 | 0.30 | 0.576 |
| 126 | 0.625 | 1.182 | 0.660 | 0.919 | 1.443 | 1.954 | 3 | 2.080 | 3 | 0.595 | 2.213 | 0.324 | 0.30 | 0.467 |
| 128 | – | 0.000 | 0.726 | 0.460 | 0.000 | 0.460 | 1 | 0.000 | 1 | – | 0.000 | 0.000 | – | 0.000 |
| 130 | 0.764 | 0.505 | 0.681 | 0.919 | 0.279 | 1.418 | 5 | 1.476 | 4 | 0.750 | 1.426 | 0.305 | 0.23 | 0.165 |
| 132 | 0.983 | 0.040 | 0.683 | 0.919 | 0.091 | 0.919 | 1 | 0.040 | 1 | 0.894 | 0.235 | 0.294 | 0.01 | 0.088 |
| 134 | 0.744 | 0.772 | 0.603 | 1.379 | 1.032 | 1.872 | 3 | 1.548 | 4 | 0.662 | 1.647 | 0.348 | 0.23 | 0.663 |
| 136 | – | 0.001 | 0.830 | 0.460 | 0.000 | 0.495 | 2 | 0.001 | 1 | – | 0.001 | 0.002 | – | 0.000 |
| 138 | 0.761 | 0.722 | 0.715 | 0.919 | 0.362 | 2.432 | 5 | 2.256 | 4 | 0.724 | 2.218 | 0.317 | 0.24 | 0.216 |
| 140 | 0.988 | 0.031 | 0.865 | 0.460 | 0.204 | 0.566 | 2 | 0.031 | 1 | 0.926 | 0.191 | 0.307 | 0.01 | 0.182 |
| 142 | 0.866 | 0.336 | 0.742 | 0.919 | 1.664 | 2.016 | 4 | 0.647 | 4 | 0.699 | 1.609 | 0.451 | 0.13 | 1.449 |
| 146 | 0.589 | 1.193 | 0.601 | 1.379 | 1.233 | 1.899 | 2 | 1.869 | 2 | 0.613 | 1.858 | 0.308 | 0.33 | 0.341 |
| 150 | 0.696 | 1.117 | 0.500 | 1.838 | 2.980 | 3.250 | 2 | 1.726 | 2 | 0.500 | 3.250 | 0.427 | 0.17 | 2.018 |
| 152 | 0.753 | 0.533 | 0.734 | 0.919 | 0.233 | 1.360 | 5 | 1.438 | 4 | 0.713 | 1.372 | 0.301 | 0.24 | 0.103 |
| 154 | 0.625 | 1.379 | 0.625 | 1.379 | 0.036 | 2.732 | 4 | 2.725 | 4 | 0.625 | 2.732 | 0.294 | 0.35 | -0.419 |
| 156 | 0.825 | 0.325 | 0.739 | 0.919 | 0.985 | 1.112 | 3 | 0.325 | 1 | 0.651 | 0.808 | 0.364 | 0.14 | 0.697 |
| 160 | – | 0.001 | 0.674 | 0.919 | 0.000 | 0.919 | 1 | 0.001 | 1 | – | 0.001 | 0.002 | – | 0.000 |
| 162 | 0.765 | 0.640 | 0.711 | 0.919 | 0.268 | 2.107 | 5 | 2.090 | 5 | 0.784 | 2.090 | 0.311 | 0.23 | 0.144 |
| 164 | 0.953 | 0.090 | 0.597 | 1.379 | 0.129 | 1.782 | 2 | 0.102 | 2 | 0.859 | 0.321 | 0.285 | 0.02 | 0.093 |
| 168 | – | 0.002 | 0.724 | 0.919 | 0.000 | 1.308 | 3 | 0.002 | 1 | – | 0.002 | 0.004 | – | 0.000 |
| 170 | 0.750 | 0.919 | 0.750 | 0.919 | 0.000 | 3.053 | 4 | 3.053 | 4 | 0.750 | 3.053 | 0.306 | 0.25 | 0.000 |
| 172 | 0.956 | 0.101 | 0.737 | 0.919 | 0.268 | 1.252 | 4 | 0.111 | 2 | 0.864 | 0.357 | 0.306 | 0.04 | 0.197 |
| 178 | 0.959 | 0.061 | 0.707 | 0.919 | 1.033 | 0.919 | 1 | 0.067 | 24 | 0.940 | 0.245 | 0.413 | 0.04 | 0.982 |
| 184 | 0.795 | 0.587 | 0.734 | 0.919 | 0.881 | 1.964 | 4 | 1.547 | 4 | 0.717 | 1.694 | 0.352 | 0.20 | 0.714 |
| 200 | 0.904 | 0.030 | 0.843 | 0.460 | 0.077 | 0.460 | 1 | 0.030 | 1 | 0.978 | 0.010 | 0.175 | 0.09 | 0.048 |
| 204 | 1.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | – | 0.000 | – | 1.000 | 0.000 | 0.306 | 0.00 | 0.000 |
| 232 | 0.959 | 0.061 | 0.707 | 0.919 | 1.033 | 0.919 | 1 | 0.067 | 24 | 0.940 | 0.245 | 0.413 | 0.04 | 0.982 |

Source: `zusammenfassung.csv`, produced by `code/analysis.py` (from `profile/profile_n12.csv`, which is not included in this repository; `code/sweep.py` with `code/selfimage.c`).

### 3.1 Self-share and inflow

- **Agreement with the report.** e, I(B′;X) and Z for m = 2 to 4 at n = 10 and 12 are the same numbers as in Table 4 of the report (Table 1 here). Z = (1 − e)·I(B′;X) holds identically, largest deviation 1.0·10⁻¹¹.
- **Under intervention the inflow is local.** Under u, the edge cell B′_0 depends on the rest only through x_(−1), and x_(−1) is uniform. If, for given (c, r), f depends on the left argument, B′_0 carries exactly 1 − h(ε) bit about x_(−1), otherwise nothing. Hence Z_u = (λ_l + λ_r)(1 − h(ε)) for m ≥ 2, independent of n and m; checked on all 5544 cases. At ε = 0.01 the smallest inflow of a class that is not sealed is 0.460 bit.
- **Bound on e_u** *[after verification, 2]*. The contributions of the two edges add up because the edge cells x_(−1) and x_m are distinct and independent under u (n ≥ m + 2). If λ_r = 0, f does not depend on r, and the pairs (c, r) in which l switches occur twice, for r = 0 and r = 1; so λ_l ∈ {0, ½, 1}, and likewise the other way round. If both are positive, each is at least ¼. For every class that is not sealed, therefore, λ_l + λ_r ≥ ½ and Z_u ≥ (1 − h(ε))/2, and with I_u(B′;X) ≤ m(1 − h(ε)) it follows that e_u ≤ 1 − 1/(2m) (verification report, 3.2). Because e_u depends only on the stretch of m + 2 cells, it does not depend on n.
- **e under π and under intervention.** For freezing rules, e is much larger than e_u: rule 76 0.992 versus 0.858, rule 164 0.953 versus 0.597. π sits on states in which the neighbors of the block play no role; under intervention all states occur. For the seven dying classes (8, 32, 40, 128, 136, 160, 168), e is undefined, but e_u is 0.674 to 0.830: from an arbitrary start, information flows before everything dies out. Apart from 51 and 204, no class reaches more than e_u = 0.865 under intervention; rules 35 and 140 share this value.

### 3.2 World image under π and under intervention

**Under π (correlation).** I(B;E) is zero for 15, 51, 170, 204 (F bijective on 12 cells, π uniform) and for rule 0 (product measure), below 0.001 bit for the dying classes, and largest for rules 105/150 (2.980 bit). Rules 23/77/178/232 have 1.033 bit. For the majority rule 232, π lies predominantly on the two homogeneous states and their noise neighbors, and the block knows which side the ring is on.

**Under intervention.** F_k (Table 3) is zero for all k for 0, 51, 204; these are exactly the classes that, according to the report (Section 7), are sealed for every environment. Otherwise there are three patterns:

- **Immediate and decaying:** chaotic and linear rules (30, 90, 110) reach their maximum after 2 to 6 steps (rule 90: 3.288 bit at k = 2), then the noise eats it up.
- **Conveyor:** For the shift (15/170), F_k = k·(1 − h(ε_k)) grows up to k = m (3.850 bit at ε = 0.001). Rules 3 and 35 get half as much inflow per step (0.494 versus 0.989 bit) and collect for longer: maximum 2.815 bit for rule 35 (k = 10) and 2.872 bit for rule 3 (k = 10), each at ε = 0.001 and n = 12. The maximum thus lies in the wrap-around range of the ring (k ≥ n − m = 8). Over n = 8 to 12, the world image of rule 35 lies between 2.582 and 2.899 bit (ε = 0.001) and between 1.509 and 1.577 bit (ε = 0.01); with their own code, the verifier found the values 2.889, 2.867 and 2.844 bit for n = 14, 16 and 18 (ε = 0.001) *[after verification, 4]*.
- **Freezing:** Rule 164 has its maximum at k = 2, after which F_k falls slowly (ε = 0.001: from 2.100 to 1.016 bit at k = 24). For the majority rule 232, F_k at ε = 0.001 stays between 0.888 and 1.053 bit over all k: what the intervention fixes about the phase stays put.

The example 232 separates the three notions (ε = 0.01): under π, I(B;E) = 1.033 bit and e = 0.959, but the π-weighted flow is only W_π = 0.067 bit. In stationary operation the environment hardly changes the block; the correlation is the common phase. From arbitrary starts, by contrast, it does change it: W_u = 0.919 bit, already at k = 1.

**Table 3.** World image under intervention F_k (bit), n = 12, m = 4.

| Class | ε | k=1 | k=2 | k=3 | k=4 | k=6 | k=8 | k=12 | k=16 | k=24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 204 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 232 | 0.001 | 0.989 | 1.053 | 1.021 | 0.986 | 0.965 | 0.955 | 0.935 | 0.918 | 0.888 |
| 164 | 0.001 | 1.483 | 2.100 | 1.851 | 1.580 | 1.299 | 1.259 | 1.188 | 1.125 | 1.016 |
| 3 | 0.001 | 0.494 | 0.887 | 1.121 | 1.540 | 2.174 | 2.782 | 2.828 | 2.617 | 0.420 |
| 35 | 0.001 | 0.494 | 1.053 | 1.348 | 1.737 | 2.283 | 2.651 | 2.797 | 2.762 | 0.952 |
| 15 | 0.001 | 0.989 | 1.958 | 2.912 | 3.850 | 3.789 | 3.733 | 0.000 | 3.532 | 0.000 |
| 30 | 0.001 | 1.483 | 2.554 | 3.577 | 3.767 | 3.598 | 3.409 | 3.093 | 2.815 | 2.378 |
| 110 | 0.001 | 0.989 | 1.949 | 2.667 | 3.064 | 3.258 | 3.181 | 2.943 | 2.708 | 2.294 |
| 90 | 0.001 | 1.977 | 3.894 | 3.827 | 3.745 | 3.616 | 3.498 | 3.287 | 3.099 | 2.772 |
| 73 | 0.001 | 1.483 | 2.064 | 2.201 | 2.510 | 2.467 | 2.470 | 2.219 | 2.116 | 1.906 |
| 204 | 0.01 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 232 | 0.01 | 0.919 | 0.912 | 0.847 | 0.791 | 0.735 | 0.695 | 0.635 | 0.591 | 0.528 |
| 164 | 0.01 | 1.379 | 1.782 | 1.418 | 1.076 | 0.720 | 0.577 | 0.382 | 0.258 | 0.121 |
| 3 | 0.01 | 0.460 | 0.778 | 0.930 | 1.206 | 1.536 | 1.769 | 1.491 | 1.160 | 0.148 |
| 35 | 0.01 | 0.460 | 0.912 | 1.091 | 1.304 | 1.499 | 1.535 | 1.270 | 0.975 | 0.223 |
| 15 | 0.01 | 0.919 | 1.719 | 2.426 | 3.053 | 2.737 | 2.468 | 0.000 | 1.683 | 0.000 |
| 30 | 0.01 | 1.379 | 2.188 | 2.750 | 2.565 | 1.838 | 1.252 | 0.570 | 0.255 | 0.048 |
| 110 | 0.01 | 0.919 | 1.671 | 2.072 | 2.102 | 1.715 | 1.226 | 0.594 | 0.280 | 0.061 |
| 90 | 0.01 | 1.838 | 3.288 | 2.916 | 2.485 | 1.925 | 1.507 | 0.938 | 0.589 | 0.233 |
| 73 | 0.01 | 1.379 | 1.757 | 1.668 | 1.696 | 1.316 | 1.065 | 0.643 | 0.448 | 0.241 |

Source: `profile/profile_n12.csv` (column `World`, `ref = u`; not included in this repository), produced by `code/sweep.py` with `code/selfimage.c`.

For the shift, F_12 = 0: after one circuit around the ring of 12 cells, the old block content is back in the block, and given B_t, E_t is of no consequence. This is a ring effect.

### 3.3 Self-image

**The maximum over k always lies at k = 1.** Under π this is a theorem (Section 1). In the data no σ_k exceeds the value σ₁ by more than 2.6·10⁻¹²; the argmax deviates only for rule 0, where σ is zero everywhere (30 cases). Even with a uniform start, where H(X_(t+k)) decreases with k, the maximum of the quotient lies at k = 1 in 5537 of 5544 cases; the 7 exceptions (rules 72, 104, 162, m = 2, ε = 0.001) gain up to 0.031. The suggested maximization over k therefore yields σ₁; what is informative is the profile over k and the division.

**How large.** At n = 12, m = 4, ε = 0.01, σ₁ lies between 0 (rule 0) and 0.452 (rule 14). For uniform π (15, 51, 170, 204), σ₁ = m·(1 − h(ε))/n = 0.306: the block holds 4 of 12 cells, with noise. σ₁ becomes larger when π has little entropy and the block knows much of it.

**About B itself or about the rest.** For blocks of 4 cells (n = 12, ε = 0.01), the image at k = 1 is predominantly about B: the world share World₁/I(B_t;X_(t+1)) is zero for 51 and 204 and at most 0.42 (rule 90); over all n and ε it stays below half for m = 4 (at most 0.496). For smaller blocks this does not hold (Table 4a) *[after verification, 1]*: at m = 2, in 383 of 1637 cases with Image₁ ≥ 0.1 bit more than half is about the rest (in 42 more, all for the shift, exactly half; the verifier counts 397; the difference lies in these ties, which fall just above or just below ½ depending on rounding), and for rule 90 (n = 12, ε = 0.01) the whole image is about the rest (1.214 bit, of which 0.000 bit about B itself). As k grows, the image moves entirely into the rest for conveyors: for 15/170 from k = m on, with World_k = 3.053 bit at k = 4. For the two-phase rules the block knows the same about itself and about the rest: Red₁ = 0.982 bit for rule 232, two thirds of the image (67% of 1.475 bit) *[after verification, 8]*. The common bit is the phase. Red₁ is clearly negative (below −0.001 bit) for 6 classes (154, 45, 30, 106, 26, 104; most strongly rule 154 with −0.419 bit), and 8 more lie only just below zero *[after verification, 8]*. There the block knows something about the pair of its own future and the rest's future that lies in neither part alone.

**Table 4a.** World share of the self-image at k = 1 by block size, over all n = 6 to 12 and all ε, cases with Image₁ ≥ 0.1 bit *[after verification, 1]*.

| m | Cases | World share > 0.5 | Exactly 0.5 | Median | Maximum | At |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 1637 | 383 | 42 | 0.40 | 1.000 | rule 90, n = 10, ε = 0.001 |
| 3 | 1659 | 43 | 0 | 0.25 | 0.662 | rule 105, n = 7, ε = 0.001 |
| 4 | 1674 | 0 | 0 | 0.18 | 0.496 | rule 105, n = 7, ε = 0.001 |

Source: `zusammenfassung.csv` (columns `Welt1`, `Pred1`), produced by `code/analysis.py`.

**Table 4.** Self-image under π, n = 12, m = 4, ε = 0.01. Image₁ = I(B_t;X_(t+1)); bound = 1 − n·h(ε)/H(π); E₁ = I(B_t;E_(t+1)).

| Class | H(π) | Image₁ | σ₁ | Bound | H(B)/H(π) | Self₁ | World₁ | E₁ | Red₁ | max World_k | k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 204 | 12.000 | 3.677 | 0.306 | 0.919 | 0.333 | 3.677 | 0.000 | 0.000 | 0.000 | 0.000 | – |
| 170 | 12.000 | 3.677 | 0.306 | 0.919 | 0.333 | 2.758 | 0.919 | 0.919 | 0.000 | 3.053 | 4 |
| 90 | 9.347 | 3.154 | 0.337 | 0.896 | 0.428 | 1.838 | 1.315 | 2.426 | 1.111 | 2.427 | 2 |
| 30 | 11.667 | 3.445 | 0.295 | 0.917 | 0.343 | 2.297 | 1.148 | 0.801 | -0.347 | 2.109 | 3 |
| 110 | 10.224 | 3.331 | 0.326 | 0.905 | 0.378 | 2.522 | 0.808 | 1.169 | 0.361 | 1.391 | 3 |
| 14 | 5.598 | 2.532 | 0.452 | 0.827 | 0.512 | 2.196 | 0.336 | 1.783 | 1.447 | 0.610 | 4 |
| 232 | 3.569 | 1.475 | 0.413 | 0.728 | 0.505 | 1.419 | 0.056 | 1.038 | 0.982 | 0.065 | 24 |
| 19 | 5.089 | 1.909 | 0.375 | 0.809 | 0.439 | 1.857 | 0.053 | 0.970 | 0.918 | 0.085 | 24 |
| 73 | 9.471 | 3.317 | 0.350 | 0.898 | 0.403 | 2.412 | 0.905 | 1.499 | 0.593 | 0.937 | 2 |
| 108 | 9.691 | 3.032 | 0.313 | 0.900 | 0.352 | 2.779 | 0.253 | 0.354 | 0.101 | 0.253 | 1 |
| 4 | 7.667 | 2.254 | 0.294 | 0.874 | 0.339 | 2.240 | 0.014 | 0.097 | 0.084 | 0.020 | 12 |
| 35 | 9.068 | 3.108 | 0.343 | 0.893 | 0.380 | 2.755 | 0.353 | 0.933 | 0.580 | 1.390 | 8 |
| 3 | 9.596 | 3.090 | 0.322 | 0.899 | 0.357 | 2.730 | 0.360 | 0.638 | 0.279 | 1.858 | 9 |

Source: `zusammenfassung.csv`, produced by `code/analysis.py`.

**The image becomes lossless only when the whole is almost empty.** Table 5 shows the largest σ₁ per ring size and ε. At ε = 0.1 it lies between 0.177 and 0.354, at ε = 0.01 between 0.452 and 0.804, and it falls with every step in n. At ε = 0.001 it reaches 0.969 on small rings, namely where π sits on a few macrostates (linear rules with a large kernel, two-phase rules). The bound 1 − n·h(ε)/H(π) is then almost reached. A part holds an almost lossless image only of a whole that has hardly more entropy than the part can hold; as n grows, σ₁ falls there too (rule 232 at ε = 0.001: from 0.929 at n = 6 to 0.782 at n = 12). This already follows from the bound σ_k ≤ H(B)/H(π) and is not a separate finding *[after verification, 9a]*.

**Table 5.** Largest σ₁ over all 88 classes (m = 4) and the class that attains it; in addition σ₁ of the two-phase rule 232.

| ε | n | max σ₁ | Class | H(π) | Bound | σ₁ (232) | H(π) (232) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.001 | 6 | 0.969 | 90 | 4.059 | 0.983 | 0.929 | 1.107 |
| 0.001 | 7 | 0.910 | 23/232 | 1.143 | 0.930 | 0.910 | 1.143 |
| 0.001 | 8 | 0.917 | 43/142 | 2.250 | 0.959 | 0.888 | 1.183 |
| 0.001 | 9 | 0.872 | 7 | 1.195 | 0.914 | 0.863 | 1.228 |
| 0.001 | 10 | 0.852 | 7 | 1.229 | 0.907 | 0.837 | 1.278 |
| 0.001 | 11 | 0.831 | 7 | 1.265 | 0.901 | 0.810 | 1.333 |
| 0.001 | 12 | 0.857 | 105/150 | 4.508 | 0.970 | 0.782 | 1.393 |
| 0.01 | 6 | 0.804 | 90 | 4.383 | 0.889 | 0.673 | 1.763 |
| 0.01 | 7 | 0.655 | 46 | 4.366 | 0.870 | 0.622 | 2.005 |
| 0.01 | 8 | 0.637 | 43/142 | 3.633 | 0.822 | 0.573 | 2.275 |
| 0.01 | 9 | 0.531 | 7 | 2.446 | 0.703 | 0.526 | 2.570 |
| 0.01 | 10 | 0.497 | 13 | 2.723 | 0.703 | 0.484 | 2.885 |
| 0.01 | 11 | 0.457 | 7 | 2.965 | 0.700 | 0.447 | 3.219 |
| 0.01 | 12 | 0.452 | 14 | 5.598 | 0.827 | 0.413 | 3.569 |
| 0.1 | 6 | 0.354 | 15/51/170/204 | 6.000 | 0.531 | 0.295 | 4.799 |
| 0.1 | 7 | 0.303 | 15/51/170/204 | 7.000 | 0.531 | 0.259 | 5.674 |
| 0.1 | 8 | 0.266 | 15/51/170/204 | 8.000 | 0.531 | 0.229 | 6.552 |
| 0.1 | 9 | 0.236 | 15/51/170/204 | 9.000 | 0.531 | 0.205 | 7.419 |
| 0.1 | 10 | 0.212 | 15/51/170/204 | 10.000 | 0.531 | 0.185 | 8.278 |
| 0.1 | 11 | 0.193 | 15/51/170/204 | 11.000 | 0.531 | 0.169 | 9.130 |
| 0.1 | 12 | 0.177 | 15/51/170/204 | 12.000 | 0.531 | 0.155 | 9.976 |

Source: `zusammenfassung.csv`, produced by `code/analysis.py`.

### 3.4 Record under intervention *[after verification, 9a]*

The record variant asks how much of the present whole X_t, in which B_t occurs, is contained in the future of the block. Under uniform intervention it splits exactly into self-dependence and world image: I_u(B_(t+k);X_t) = I_u(B_(t+k);B_t) + F_k. A self-image in this sense is therefore self-dependence (clause 2) plus world image under intervention (clause 1). At n = 12 and k = 1, more than half is about the rest in 0 of 261 cases (m = 4) and in 212 of 261 cases (m = 2) with at least 0.1 bit. Under intervention, the image of small blocks is thus often mainly world image, that of large blocks mainly self; for 204 it is entirely self, for the shift from k = m on entirely world.

**Table 4b.** Record under uniform intervention, n = 12, ε = 0.01: I_u(B_(t+1);X_t) = Self + F_1, world share = F_1 divided by the image, and the maximum of the image over k = 1 to 24.

| Class | m | Image I_u(B_(t+1);X_t) | Self | F_1 | World share | max image | k |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 204 | 4 | 3.677 | 3.677 | 0.000 | 0.00 | 3.677 | 1 |
| 170 | 4 | 3.677 | 2.758 | 0.919 | 0.25 | 3.677 | 1 |
| 90 | 4 | 3.677 | 1.838 | 1.838 | 0.50 | 3.677 | 1 |
| 30 | 4 | 3.677 | 2.298 | 1.379 | 0.38 | 3.677 | 1 |
| 110 | 4 | 3.391 | 2.472 | 0.919 | 0.27 | 3.391 | 1 |
| 232 | 4 | 3.135 | 2.216 | 0.919 | 0.29 | 3.135 | 1 |
| 164 | 4 | 3.420 | 2.042 | 1.379 | 0.40 | 3.420 | 1 |
| 35 | 4 | 3.392 | 2.932 | 0.460 | 0.14 | 3.392 | 1 |
| 73 | 4 | 3.452 | 2.073 | 1.379 | 0.40 | 3.452 | 1 |
| 204 | 2 | 1.838 | 1.838 | 0.000 | 0.00 | 1.838 | 1 |
| 170 | 2 | 1.838 | 0.919 | 0.919 | 0.50 | 1.838 | 1 |
| 90 | 2 | 1.838 | 0.000 | 1.838 | 1.00 | 1.838 | 1 |
| 30 | 2 | 1.838 | 0.460 | 1.379 | 0.75 | 1.838 | 1 |
| 110 | 2 | 1.725 | 0.805 | 0.919 | 0.53 | 1.725 | 1 |
| 232 | 2 | 1.665 | 0.746 | 0.919 | 0.55 | 1.665 | 1 |
| 164 | 2 | 1.725 | 0.346 | 1.379 | 0.80 | 1.725 | 1 |
| 35 | 2 | 1.748 | 1.288 | 0.460 | 0.26 | 1.748 | 1 |
| 73 | 2 | 1.748 | 0.369 | 1.379 | 0.79 | 1.748 | 1 |

Source: `profile/profile_n12.csv` (columns `Rec`, `Self`, `World`, `ref = u`; not included in this repository), produced by `code/sweep.py` with `code/selfimage.c`.

## 4. Part 4: Trade-off between self-share and world image

A class lies on the Pareto front if no other class has at the same time at least as much self-share and at least as much world image, and more in one of them. Equal values are merged (for example 23/77/178/232). Five pairings:

- **stationary** (before the verification "observed") *[after verification, 9b]*: (e, I(B;E)), both under π;
- **intervention:** (e_u, W_u), both under uniform intervention;
- **intervention (π_B ⊗ π_E):** (e_ap, W_ap), both under the weighting after Ay and Polani *[after verification, 2]*;
- **intervention with π weights:** (e, W_π);
- **mixed:** (e, W_u), the self-share of the note against the world image under uniform intervention.

![World image against self-share](pareto_fronten.png)

Figure 1. World image against self-share for a block of m = 4 cells at ε = 0.01. Gray points: classes on the ring of 12 cells (a: 80 classes with defined e; b: 87 classes). Lines: Pareto front for n = 12 (solid, with points) and n = 8 (dashed). (a) Correlation under π against the self-share under π. (b) World image under uniform intervention (maximum of F_k over k = 1 to 24) against the self-share under the same intervention; dotted, the front under π_B ⊗ π_E (n = 12), which has no gap *[after verification, 2]*. Produced by `code/figure.py` from `zusammenfassung.csv` and `pareto_punkte.csv`.

**Table 6.** Shape of the fronts at n = 12. "Best world image from e" = largest world image among all classes with self-share ≥ the threshold (at e = 1 these are 51/204 with 0). Area = area under the front in the range e ∈ [0, 1], divided by m. Under uniform intervention, the largest e with world image > 0.01 bit is the kink of the front. The rows "intervention (π_B ⊗ π_E)" were added after the verification *[after verification, 2]*.

| Pairing | m | ε | Front points | Area | Best world image from e = 0.95 | From 0.9 | From 0.75 | Largest e with world image > 0.01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| stationary | 2 | 0.001 | 8 | 0.943 | 1.928 (43/142) | 1.928 (43/142) | 1.928 (43/142) | 0.998 |
| stationary | 2 | 0.01 | 10 | 0.675 | 0.886 (50) | 0.976 (13) | 1.497 (14) | 0.984 |
| stationary | 2 | 0.1 | 6 | 0.145 | 0.000 (51/204) | 0.059 (76) | 0.228 (19) | 0.908 |
| stationary | 3 | 0.001 | 11 | 0.894 | 1.968 (14) | 1.968 (14) | 2.593 (54) | 0.998 |
| stationary | 3 | 0.01 | 11 | 0.600 | 0.997 (23/77/178/232) | 1.032 (78) | 1.607 (14) | 0.989 |
| stationary | 3 | 0.1 | 6 | 0.108 | 0.000 (51/204) | 0.064 (12) | 0.347 (23/77/178/232) | 0.938 |
| stationary | 4 | 0.001 | 11 | 0.935 | 2.000 (11) | 3.886 (105/150) | 3.886 (105/150) | 0.999 |
| stationary | 4 | 0.01 | 12 | 0.620 | 1.033 (23/77/178/232) | 1.076 (78) | 1.723 (60) | 0.992 |
| stationary | 4 | 0.1 | 6 | 0.085 | 0.060 (76) | 0.233 (19) | 0.386 (46) | 0.953 |
| intervention | 2 | 0.001 | 4 | 0.697 | 0.000 (51/204) | 0.000 (51/204) | 0.000 (51/204) | 0.738 |
| intervention | 2 | 0.01 | 5 | 0.570 | 0.000 (51/204) | 0.000 (51/204) | 0.000 (51/204) | 0.737 |
| intervention | 2 | 0.1 | 6 | 0.217 | 0.000 (51/204) | 0.000 (51/204) | 0.000 (51/204) | 0.735 |
| intervention | 3 | 0.001 | 4 | 0.768 | 0.000 (51/204) | 0.000 (51/204) | 2.320 (35) | 0.822 |
| intervention | 3 | 0.01 | 6 | 0.622 | 0.000 (51/204) | 0.000 (51/204) | 1.608 (34) | 0.822 |
| intervention | 3 | 0.1 | 6 | 0.214 | 0.000 (51/204) | 0.000 (51/204) | 0.331 (34) | 0.822 |
| intervention | 4 | 0.001 | 5 | 0.809 | 0.000 (51/204) | 0.000 (51/204) | 3.850 (15/170) | 0.864 |
| intervention | 4 | 0.01 | 6 | 0.654 | 0.000 (51/204) | 0.000 (51/204) | 3.053 (15/170) | 0.865 |
| intervention | 4 | 0.1 | 6 | 0.187 | 0.000 (51/204) | 0.000 (51/204) | 0.640 (15/170) | 0.866 |
| intervention (π_B ⊗ π_E) | 2 | 0.001 | 16 | 0.691 | 0.035 (19) | 0.112 (76) | 0.357 (172) | 0.994 |
| intervention (π_B ⊗ π_E) | 2 | 0.01 | 10 | 0.590 | 0.000 (51/204) | 0.235 (50) | 0.235 (50) | 0.944 |
| intervention (π_B ⊗ π_E) | 2 | 0.1 | 27 | 0.237 | 0.000 (51/204) | 0.000 (51/204) | 0.209 (50) | 0.884 |
| intervention (π_B ⊗ π_E) | 3 | 0.001 | 14 | 0.759 | 0.112 (76) | 0.201 (140) | 2.418 (3) | 0.991 |
| intervention (π_B ⊗ π_E) | 3 | 0.01 | 14 | 0.624 | 0.112 (76) | 0.235 (50) | 1.640 (3) | 0.952 |
| intervention (π_B ⊗ π_E) | 3 | 0.1 | 25 | 0.223 | 0.000 (51/204) | 0.109 (76) | 0.312 (35) | 0.922 |
| intervention (π_B ⊗ π_E) | 4 | 0.001 | 14 | 0.799 | 0.112 (76) | 0.229 (4) | 3.850 (15/170) | 0.991 |
| intervention (π_B ⊗ π_E) | 4 | 0.01 | 14 | 0.652 | 0.238 (50) | 0.245 (23/77/178/232) | 3.053 (15/170) | 0.964 |
| intervention (π_B ⊗ π_E) | 4 | 0.1 | 24 | 0.191 | 0.000 (51/204) | 0.162 (19) | 0.640 (15/170) | 0.942 |
| intervention (π) | 2 | 0.001 | 15 | 0.795 | 0.190 (14) | 0.448 (58) | 1.699 (3) | 0.998 |
| intervention (π) | 2 | 0.01 | 17 | 0.636 | 0.092 (50) | 0.108 (172) | 1.234 (3) | 0.984 |
| intervention (π) | 2 | 0.1 | 28 | 0.239 | 0.000 (51/204) | 0.089 (76) | 0.207 (50) | 0.908 |
| intervention (π) | 3 | 0.001 | 16 | 0.825 | 0.273 (11) | 0.451 (58) | 2.565 (27) | 0.998 |
| intervention (π) | 3 | 0.01 | 16 | 0.650 | 0.091 (50) | 0.335 (7) | 1.611 (46) | 0.989 |
| intervention (π) | 3 | 0.1 | 30 | 0.223 | 0.000 (51/204) | 0.111 (140) | 0.291 (35) | 0.938 |
| intervention (π) | 4 | 0.001 | 17 | 0.849 | 0.266 (11) | 0.444 (58) | 3.850 (15/170) | 0.999 |
| intervention (π) | 4 | 0.01 | 16 | 0.670 | 0.111 (172) | 0.342 (7) | 3.053 (15/170) | 0.992 |
| intervention (π) | 4 | 0.1 | 28 | 0.192 | 0.089 (76) | 0.151 (19) | 0.640 (15/170) | 0.953 |
| mixed | 2 | 0.001 | 10 | 0.939 | 1.845 (43/142) | 1.845 (43/142) | 1.845 (43/142) | 0.998 |
| mixed | 2 | 0.01 | 10 | 0.755 | 0.919 (132) | 1.379 (164) | 1.459 (43/142) | 0.984 |
| mixed | 2 | 0.1 | 6 | 0.288 | 0.000 (51/204) | 0.266 (76) | 0.531 (132) | 0.908 |
| mixed | 3 | 0.001 | 16 | 0.915 | 2.434 (43/142) | 2.434 (43/142) | 2.614 (27) | 0.998 |
| mixed | 3 | 0.01 | 14 | 0.711 | 1.014 (44) | 1.501 (164) | 1.812 (94) | 0.989 |
| mixed | 3 | 0.1 | 6 | 0.246 | 0.000 (51/204) | 0.266 (12/76/140) | 0.531 (23/44/77/132/178/232) | 0.938 |
| mixed | 4 | 0.001 | 11 | 0.951 | 2.863 (43/142) | 3.890 (105/150) | 3.890 (105/150) | 0.999 |
| mixed | 4 | 0.01 | 14 | 0.719 | 1.782 (164) | 1.782 (164) | 3.053 (15/170) | 0.992 |
| mixed | 4 | 0.1 | 7 | 0.205 | 0.266 (76) | 0.266 (4/12/19/76/140) | 0.640 (15/170) | 0.953 |

Source: `pareto_form.csv`, produced by `code/analysis.py`.

**Table 7.** The fronts themselves, n = 12, m = 4: class (self-share; world image), in descending order of self-share.

| Pairing | ε | Front |
| --- | --- | --- |
| stationary | 0.001 | 51/204(1.000; 0.000) 76(0.999; 0.221) 12(0.999; 0.247) 44(0.995; 0.346) 50(0.994; 1.047) 19(0.994; 1.054) 78(0.986; 1.056) 43/142(0.970; 1.990) 14(0.968; 1.995) 11(0.957; 2.000) 105/150(0.939; 3.886) |
| stationary | 0.01 | 51/204(1.000; 0.000) 76(0.992; 0.187) 12(0.990; 0.210) 19(0.971; 0.970) 50(0.968; 0.988) 23/77/178/232(0.959; 1.033) 13(0.936; 1.062) 78(0.925; 1.076) 43/142(0.866; 1.664) 14(0.863; 1.688) 60(0.750; 1.723) 105/150(0.696; 2.980) |
| stationary | 0.1 | 51/204(1.000; 0.000) 76(0.953; 0.060) 12(0.940; 0.065) 19(0.915; 0.233) 23/77/178/232(0.836; 0.353) 46(0.755; 0.386) |
| intervention | 0.001 | 51/204(1.000; 0.000) 35(0.864; 2.815) 3(0.830; 2.872) 15/170(0.750; 3.850) 90(0.500; 3.894) |
| intervention | 0.01 | 51/204(1.000; -0.000) 35(0.865; 1.535) 3(0.830; 1.769) 34(0.826; 1.977) 15/170(0.750; 3.053) 90(0.500; 3.288) |
| intervention | 0.1 | 51/204(1.000; 0.000) 35(0.866; 0.300) 34(0.830; 0.331) 15/170(0.750; 0.640) 30/45/106/154(0.625; 0.797) 90/105/150(0.500; 1.062) |
| intervention (π_B ⊗ π_E) | 0.001 | 51/204(1.000; 0.000) 200(0.997; 0.000) 50(0.991; 0.051) 76(0.967; 0.112) 140(0.927; 0.201) 4(0.903; 0.229) 132(0.898; 0.244) 36(0.892; 0.247) 172(0.870; 0.366) 108(0.846; 0.517) 3(0.831; 3.090) 27(0.759; 3.306) 15/170(0.750; 3.850) 90(0.500; 3.894) |
| intervention (π_B ⊗ π_E) | 0.01 | 51/204(1.000; -0.000) 200(0.978; 0.010) 76(0.964; 0.112) 19(0.958; 0.208) 50(0.956; 0.238) 23/77/178/232(0.940; 0.245) 172(0.864; 0.357) 108(0.841; 0.505) 35(0.835; 1.466) 3(0.832; 1.918) 34(0.785; 1.976) 162(0.784; 2.090) 15/170(0.750; 3.053) 90(0.500; 3.288) |
| intervention (π_B ⊗ π_E) | 0.1 | 51/204(1.000; 0.000) 76(0.942; 0.109) 140(0.910; 0.145) 19(0.907; 0.162) 50(0.882; 0.210) 35(0.852; 0.313) 172(0.797; 0.383) 108(0.795; 0.407) 58(0.775; 0.437) 27(0.758; 0.493) 15/170(0.750; 0.640) 126(0.646; 0.658) 134(0.646; 0.667) 74(0.639; 0.679) 45(0.625; 0.797) 106(0.625; 0.797) 154(0.625; 0.797) 30(0.625; 0.797) 37(0.600; 0.807) 122(0.598; 0.808) 41(0.596; 0.820) 26(0.592; 0.820) 22(0.588; 0.827) 90/105/150(0.500; 1.062) |
| intervention (π) | 0.001 | 51/204(1.000; 0.000) 76(0.999; 0.012) 44(0.995; 0.016) 172(0.993; 0.018) 164(0.993; 0.021) 7(0.987; 0.054) 43/142(0.970; 0.151) 14(0.968; 0.173) 11(0.957; 0.266) 105/150(0.939; 0.364) 58(0.937; 0.444) 35(0.897; 2.486) 3(0.885; 3.053) 27(0.831; 3.241) 42(0.760; 3.391) 15/170(0.750; 3.850) 90(0.500; 3.894) |
| intervention (π) | 0.01 | 51/204(1.000; -0.000) 76(0.992; 0.036) 132(0.983; 0.040) 19(0.971; 0.088) 50(0.968; 0.090) 172(0.956; 0.111) 78(0.925; 0.130) 7(0.921; 0.342) 35(0.881; 1.405) 3(0.880; 1.865) 27(0.817; 1.866) 162(0.765; 2.090) 138(0.761; 2.256) 42(0.757; 2.568) 15/170(0.750; 3.053) 90(0.500; 3.288) |
| intervention (π) | 0.1 | 51/204(1.000; 0.000) 76(0.953; 0.089) 12(0.940; 0.094) 140(0.932; 0.111) 19(0.915; 0.151) 50(0.885; 0.207) 3(0.860; 0.272) 35(0.857; 0.292) 108(0.809; 0.374) 78(0.784; 0.400) 58(0.781; 0.416) 7(0.772; 0.418) 27(0.772; 0.467) 43/142(0.756; 0.487) 29(0.754; 0.498) 15/170(0.750; 0.640) 134(0.652; 0.646) 94(0.649; 0.698) 73(0.626; 0.770) 45(0.625; 0.797) 106(0.625; 0.797) 154(0.625; 0.797) 30(0.625; 0.797) 22(0.596; 0.805) 41(0.595; 0.815) 26(0.593; 0.817) 105/150(0.500; 1.062) 90(0.500; 1.062) |

Source: `pareto_form.csv` (column `front`; the individual points in `pareto_punkte.csv`), produced by `code/analysis.py`.

**Are there rules that represent much world at a high self-share?** It depends on what "representing world" means.

- **As correlation: yes.** At e ≥ 0.95 the two-phase rules have I(B;E) ≈ 1 bit (1.033 bit at ε = 0.01); at ε = 0.001 the front reaches e = 0.939 with 3.886 bit (105/150). The front under π is almost flat at the top: high self-share and much correlation do not exclude each other. For 23/77/178/232, the π-weighted flow supports the interpretation "common phase, no reception" (W_π = 0.067 versus I(B;E) = 1.033 bit). For 105/150 it is only an interpretation: W_π = 0.364 versus 3.886 bit (ε = 0.001) and 1.726 versus 2.980 bit (ε = 0.01). A simultaneous correlation is never itself reception, but it can have arisen from reception; this is not decomposed here *[after verification, 6]*.
- **Under uniform intervention, with the self-share under the same weighting: no, for small blocks** *[after verification, 2]*. Above the kink lie only 51 and 204, without a world image. The kink lies at e_u = 0.737, 0.822 and 0.865 for m = 2, 3, 4 (rules 35/140; 35 is on the front because it has more world image) and hardly depends on ε (0.864 to 0.866 at m = 4). The gap is a consequence of e_u ≤ 1 − 1/(2m) (Section 3.1) and shrinks with m (Table 6a): it is a property of small blocks. At the kink the world image is already large: 2.815 bit at ε = 0.001 for m = 4 and n = 12, collected over 10 steps *[after verification, 4]*. The front is a staircase: a single point at e = 1, a gap, a steep rise at the kink. At ε = 0.001 and 0.01 there follows a flat rise near m·(1 − h(ε_m)) from the shift (e = (m − 1)/m) to the XOR rules (e = (m − 2)/m); at ε = 0.01 and m = 4 it rises from 3.053 to 3.288 bit *[after verification, 8]*. At ε = 0.1 the front rises considerably further up to the XOR rules (Table 7).
- **Under intervention with the weighting π_B ⊗ π_E: no gap, but a steep drop** *[after verification, 2]*. At n = 12, m = 4 and ε = 0.01, 15 classes lie above 0.865; 12 of them have 0.112 to 0.245 bit of world image (largest e with world image above 0.01 bit: 0.964), the other 3 below 0.01 bit. At ε = 0.001 there are 17 classes, 15 of them with up to 0.366 bit. From e = 0.9 on, the world image stays at most 0.245 bit (ε = 0.01); below that, the front jumps, as under the uniform distribution, to 1.5 to 3.3 bit, carried by the conveyors 35 and 3, then 34, 162, 15/170 and 90 (Table 7). Rule 164 lies here at e = 0.859 and W = 0.321 bit.
- **Under intervention with π weights: hardly.** From e = 0.95 on at most 0.266 bit (rule 11, ε = 0.001), from e = 0.9 on at most 0.444 bit (rule 58). Below that, the front jumps to 2.486 bit at e = 0.897 (rule 35) and to 3.053 bit at e = 0.885 (rule 3). The staircase has more steps here; the steep rise is carried by the same conveyor rules.
- **Mixed** (self-share of the note against world image under uniform intervention): here there is high self-share with much world *[after verification, 2]*. Rule 164 has e = 0.953 and W_u = 1.782 bit, rules 43/142 at ε = 0.001 have e = 0.970 and 2.863 bit. In stationary operation they are almost deaf, from arbitrary starts they are not. The self-share under π measures the state reached, not what the dynamics can do.

**Table 6a.** Kink of the front under uniform intervention (largest e_u apart from 51/204) for blocks of m cells, computed via the stretch of m + 2 cells, and the bound 1 − 1/(2m) *[after verification, 2]*.

|  | m=2 | m=3 | m=4 | m=5 | m=6 | m=8 | m=10 | m=12 | m=14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kink, ε = 0.001 | 0.738 | 0.822 | 0.864 | 0.890 | 0.908 | 0.930 | 0.944 | 0.953 | 0.960 |
| Kink, ε = 0.01 | 0.737 | 0.822 | 0.865 | 0.891 | 0.908 | 0.931 | 0.944 | 0.953 | 0.960 |
| Kink, ε = 0.1 | 0.735 | 0.822 | 0.866 | 0.892 | 0.910 | 0.932 | 0.946 | 0.955 | 0.961 |
| Rules | 35/140 | 35/140 | 35/140 | 35/140 | 35/140 | 35/140 | 35/140 | 35/140 | 35/140 |
| Bound 1 − 1/(2m) | 0.750 | 0.833 | 0.875 | 0.900 | 0.917 | 0.938 | 0.950 | 0.958 | 0.964 |

Source: `knick_m_front.csv` (all classes: `knick_m.csv`), produced by `code/knick_m.py`; for m = 2 to 4 it agrees with the ring computation (largest deviation 5·10⁻¹²).

With a larger block the kink moves toward 1, and the gap becomes narrow: it is about 0.55/m wide *[after verification, 2]*. High self-share with much world is therefore, under uniform intervention, a question of block size and horizon: e is a surface-to-volume ratio (as in the report), and a conveyor collects over many steps what is little per step. The world image at the kink is computed only for m ≤ 4; whether it holds up for large m at fixed ε, where the noise destroys more on the longer path, is open.

**Does the front depend on the ring size?** Table 8.

**Table 8.** Area under the front (divided by m) for n = 6 to 12, m = 4.

| Pairing | ε | n=6 | n=7 | n=8 | n=9 | n=10 | n=11 | n=12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| stationary | 0.001 | 0.488 | 0.579 | 0.585 | 0.596 | 0.606 | 0.564 | 0.935 |
| stationary | 0.01 | 0.409 | 0.342 | 0.429 | 0.399 | 0.380 | 0.378 | 0.620 |
| stationary | 0.1 | 0.088 | 0.085 | 0.086 | 0.086 | 0.085 | 0.085 | 0.085 |
| intervention | 0.001 | 0.412 | 0.613 | 0.803 | 0.806 | 0.810 | 0.810 | 0.809 |
| intervention | 0.01 | 0.372 | 0.525 | 0.652 | 0.654 | 0.655 | 0.655 | 0.654 |
| intervention | 0.1 | 0.187 | 0.187 | 0.187 | 0.187 | 0.187 | 0.187 | 0.187 |
| intervention (π_B ⊗ π_E) | 0.001 | 0.409 | 0.608 | 0.796 | 0.800 | 0.801 | 0.801 | 0.799 |
| intervention (π_B ⊗ π_E) | 0.01 | 0.372 | 0.525 | 0.647 | 0.653 | 0.653 | 0.654 | 0.652 |
| intervention (π_B ⊗ π_E) | 0.1 | 0.192 | 0.191 | 0.192 | 0.191 | 0.191 | 0.191 | 0.191 |
| intervention (π) | 0.001 | 0.419 | 0.621 | 0.820 | 0.842 | 0.837 | 0.837 | 0.849 |
| intervention (π) | 0.01 | 0.365 | 0.532 | 0.658 | 0.669 | 0.669 | 0.669 | 0.670 |
| intervention (π) | 0.1 | 0.164 | 0.192 | 0.193 | 0.192 | 0.192 | 0.192 | 0.192 |
| mixed | 0.001 | 0.494 | 0.695 | 0.914 | 0.896 | 0.896 | 0.897 | 0.951 |
| mixed | 0.01 | 0.443 | 0.575 | 0.723 | 0.708 | 0.706 | 0.706 | 0.719 |
| mixed | 0.1 | 0.213 | 0.205 | 0.206 | 0.205 | 0.205 | 0.205 | 0.205 |

Source: `pareto_form.csv`, produced by `code/analysis.py`.

- **Under intervention hardly, as soon as the ring has at least 2m cells.** From n = 2m on, the area changes by at most 0.021 over all m and ε; for m = 4 and ε = 0.01 it lies between 0.652 and 0.655 at n = 8 to 12, and below that at n = 6 and 7 (0.372, 0.525): smaller rings are too short to fill the block with world. The kink does not depend on n at all (range over n 3.9·10⁻¹²), because e_u is a property of the local rule. Under uniform intervention the trade-off is local. Under π_B ⊗ π_E the area varies by at most 0.016 from n = 2m on *[after verification, 2]*. The verifier found the area of the uniform front stable also at n = 14 and 16 (0.810 and 0.809 at ε = 0.001), with a different composition: at n = 14, rule 3 drops out.
- **Under π strongly and irregularly.** From n = 2m on, the area varies by up to 0.371; at m = 4, ε = 0.01 and n ≥ 8 between 0.378 and 0.620 *[after verification, 8]*, without a trend. The arithmetic of n is decisive. Rule 150 has I(B;E) = 0 at n = 7, 8, 10, 11 (there F is bijective and π uniform; this is the case when 3 does not divide n) and 1.718 bit (n = 6), 1.443 bit (n = 9), 2.980 bit (n = 12). On these rings the stationary front measures above all global constraints.

## 5. Part 5: Compartments carry no image of the environment under intervention

Without noise, the image of the environment is exactly zero. A stationary distribution exists only with noise, however, and then the image is positive as well. The statement "correlated, but no image" is therefore meant as the limit ε → 0, and it holds with exceptions *[after verification, 5]*.

**Setup.** Block B = cells 0 to m − 1. The left wall column is cell n − 1, the right one cell m; both are secured by proved wall words from the report (`../../boundary_criterion/automata/prove_m6_T8_reps.csv`): on the left the shortest word whose wall column is its last character, on the right the shortest whose wall column is its first. For rule 33 there are no such words up to length 6; there "000" (wall column in the middle) reaches one cell into the block. A is the set of states that carry both words; in A, B is a compartment. O is the rest outside B and the words.

- **Without noise (intervention, worst case).** For every state in A the trajectory was followed for 2^n steps. For equal content of B, the trajectory of B was the same in all 344 configurations and 105,528 initial states, and the two wall columns always carried the same sequence in A: 0 deviations. So D_k = F_k = 0 for all k ≤ 2^n: no difference in O changes the future of the compartment. This follows from the definition of the wall; the computation checks wall tables and code. 7 configurations drop out because no room for O is left on the ring or the words contradict each other (rule 73 at small n, rule 94 at n = 10, m = 4).
- **Under π the compartments are correlated.** Without a condition up to I(B;E) = 1.995 bit; this includes the walls themselves. Conditioned on the walls, that is, on A, up to I(B;O|A) = 0.322 bit (rule 94, n = 10, m = 2, ε = 0.001). As an interpretation: compartment and rest carry traces from the time before the walls stood (again); deaf does not mean uncorrelated (Theorem 8 of the note).
- **With noise.** Noise can flip wall cells, and then world comes in: F_k and D_k are positive for ε > 0. Up to k = 24 the largest F_k is 1.1·10⁻², 4.2·10⁻² and 8.3·10⁻³ bit at ε = 0.001, 0.01 and 0.1, the worst case D_k up to 0.061, 0.255 and 0.136. At ε = 0.001, 136 configurations have a correlation I(B;O|A) above 0.001 bit; in 98% of these it is larger than the largest F_k, in the median 2037 times as large. Only rules 33 and 164 have a ratio below 3 (Table 9). With smaller correlation the noise image can dominate: over all 344 configurations at ε = 0.001, the largest F_k is larger than I(B;O|A) in 134 cases (counted with a threshold of 10⁻¹²; without it, cases would be added in which both values are rounding noise), for example for rule 13 (Table 9).
- **Limit ε → 0** *[after verification, 5]*. Computed for n = 10 and 12, all m, with π at ε = 10⁻⁴ and 10⁻⁵ (`abteile_grenzfall.csv`). The starting point is the 95 configurations with I(B;O|A) > 0.001 bit at ε = 0.001.
  - The statement holds in 88 of them: at ε = 10⁻⁵ they still have more than 0.001 bit of correlation; the largest F_k there is at most 2.8% of it and falls with ε in all 88. Example rule 94 (n = 10, m = 2): 0.324 bit of correlation at F = 3.0·10⁻⁵ bit.
  - In 7 configurations the correlation itself is a noise effect and vanishes with ε: rule 1 (n = 10, m = 2); rule 1 (n = 12, m = 2); rule 5 (n = 10, m = 2); rule 5 (n = 10, m = 3); rule 5 (n = 10, m = 4); rule 5 (n = 12, m = 2); rule 94 (n = 10, m = 3).
  - In 12 configurations (rules 28, 50, 77, 94, 156, 178) the condition itself becomes rare: P(A) falls with ε.
  - Rule 13 (m = 3) contradicts the statement at every ε: correlation and image both fall like ε, and the image is 27 to 42 times larger.

**Table 9.** Compartments of m = 3 cells on the ring of 12 cells, per wall class. |O| = cells outside compartment and words; Starts = states in A; Dev. = deviations without noise (trajectory and wall columns, k ≤ 4096); P(A), I(B;E), I(B;O|A) under π; max F, max D = largest F_k and D_k, respectively, up to k = 24.

| Class | Words (word/wall column) | \|O\| | Starts | Dev. | P(A) ε=.001 | I(B;E) ε=.001 | I(B;O\|A) ε=.001 | max F ε=.001 | max D ε=.001 | I(B;O\|A) ε=.01 | max F ε=.01 | max D ε=.01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.998 | 0.000 | 0 | 0 | 0.000 | 0 | 0 | 0.000 |
| 1 | 1/0 · 1/0 | 7 | 1024 | 0 | 0.171 | 0.843 | 5.4e-03 | 9.7e-07 | 0.000 | 1.9e-02 | 1.2e-04 | 0.013 |
| 4 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.682 | 0.105 | 2.3e-03 | 4.0e-07 | 0.000 | 2.2e-03 | 1.2e-04 | 0.015 |
| 5 | 11/1 · 11/0 | 5 | 256 | 0 | 0.043 | 1.020 | 4.1e-03 | 2.0e-06 | 0.000 | 1.3e-02 | 1.8e-04 | 0.008 |
| 8 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.998 | 0.000 | 0 | 1.3e-10 | 0.000 | 1.4e-12 | 1.1e-07 | 0.000 |
| 12 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.562 | 0.247 | 5.9e-03 | 3.4e-07 | 0.000 | 5.5e-03 | 1.5e-04 | 0.014 |
| 13 | 01/1 · 01/0 | 5 | 256 | 0 | 0.003 | 1.017 | 1.4e-04 | 5.7e-03 | 0.040 | 1.3e-03 | 4.2e-02 | 0.255 |
| 19 | 00/1 · 00/0 | 5 | 256 | 0 | 0.479 | 1.035 | 1.4e-11 | 1.0e-05 | 0.001 | 1.1e-07 | 1.6e-03 | 0.033 |
| 23 | 00/1 · 00/0 | 5 | 256 | 0 | 0.490 | 1.019 | 1.1e-07 | 6.6e-06 | 0.001 | 9.8e-06 | 1.1e-03 | 0.040 |
| 28 | 01/1 · 01/0 | 5 | 256 | 0 | 0.011 | 1.035 | 2.9e-03 | 3.0e-04 | 0.019 | 2.7e-03 | 3.1e-03 | 0.093 |
| 29 | 01/1 · 01/0 | 5 | 256 | 0 | 0.100 | 0.556 | 9.7e-03 | 4.1e-08 | 0.000 | 9.2e-03 | 1.9e-05 | 0.006 |
| 32 | 00/1 · 00/0 | 5 | 256 | 0 | 0.996 | 0.000 | 0 | 0 | 0.000 | 2.7e-12 | 0 | 0.000 |
| 33 | 000/1 · 000/1 | 5 | 64 | 0 | 0.151 | 0.840 | 6.1e-03 | 1.1e-02 | 0.035 | 5.6e-03 | 1.2e-02 | 0.082 |
| 36 | 00/1 · 00/0 | 5 | 256 | 0 | 0.623 | 0.113 | 1.8e-03 | 1.2e-06 | 0.001 | 1.6e-03 | 1.1e-04 | 0.024 |
| 40 | 00/1 · 00/0 | 5 | 256 | 0 | 0.996 | 0.000 | 0 | 1.9e-09 | 0.000 | 2.4e-11 | 1.5e-06 | 0.001 |
| 44 | 00/1 · 00/0 | 5 | 256 | 0 | 0.442 | 0.345 | 9.7e-03 | 2.6e-06 | 0.001 | 8.8e-03 | 3.0e-04 | 0.028 |
| 50 | 01/1 · 01/0 | 5 | 256 | 0 | 0.009 | 1.030 | 2.8e-03 | 2.0e-05 | 0.002 | 2.2e-03 | 9.1e-04 | 0.044 |
| 51 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.250 | 0.000 | 0 | 0 | 0.000 | 0 | 0 | 0.000 |
| 72 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.997 | 0.003 | 3.1e-07 | 2.1e-05 | 0.002 | 2.8e-05 | 1.8e-04 | 0.018 |
| 73 | 0110/3 · 0110/0 | 1 | 16 | 0 | 0.029 | 1.995 | 6.6e-05 | 6.9e-04 | 0.021 | 4.5e-03 | 9.1e-04 | 0.044 |
| 76 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.407 | 0.221 | 6.3e-03 | 3.0e-06 | 0.000 | 5.6e-03 | 2.4e-04 | 0.019 |
| 77 | 01/1 · 01/0 | 5 | 256 | 0 | 0.005 | 1.019 | 2.8e-03 | 1.2e-05 | 0.001 | 2.4e-03 | 1.1e-03 | 0.044 |
| 78 | 10/1 · 10/0 | 5 | 256 | 0 | 0.007 | 1.039 | 6.2e-04 | 1.1e-03 | 0.019 | 2.4e-03 | 9.7e-03 | 0.123 |
| 94 | 101/2 · 101/0 | 3 | 64 | 0 | 0.299 | 1.643 | 6.0e-02 | 2.8e-04 | 0.006 | 1.6e-01 | 5.3e-03 | 0.091 |
| 104 | 00/1 · 00/0 | 5 | 256 | 0 | 0.995 | 0.002 | 2.1e-09 | 5.1e-04 | 0.017 | 2.3e-07 | 8.8e-04 | 0.038 |
| 108 | 00/1 · 00/0 | 5 | 256 | 0 | 0.215 | 0.464 | 1.2e-02 | 1.6e-04 | 0.019 | 9.8e-03 | 7.7e-04 | 0.059 |
| 128 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.998 | 0.000 | 0 | 0 | 0.000 | 0 | 0 | 0.000 |
| 132 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.670 | 0.113 | 1.1e-03 | 4.4e-06 | 0.000 | 1.0e-03 | 1.2e-04 | 0.012 |
| 136 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.998 | 0.000 | 0 | 7.2e-08 | 0.000 | 1.4e-12 | 6.1e-06 | 0.002 |
| 140 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.562 | 0.246 | 6.0e-03 | 2.9e-07 | 0.000 | 5.7e-03 | 1.3e-04 | 0.013 |
| 156 | 01/1 · 01/0 | 5 | 256 | 0 | 0.009 | 1.033 | 1.3e-03 | 1.4e-04 | 0.009 | 9.6e-04 | 2.1e-03 | 0.063 |
| 160 | 00/1 · 00/0 | 5 | 256 | 0 | 0.996 | 0.000 | 0 | 0 | 0.000 | 2.8e-12 | 0 | 0.000 |
| 164 | 00/1 · 00/0 | 5 | 256 | 0 | 0.563 | 0.167 | 2.0e-03 | 1.6e-03 | 0.035 | 1.8e-03 | 1.6e-03 | 0.082 |
| 168 | 00/1 · 00/0 | 5 | 256 | 0 | 0.996 | 0.000 | 0 | 1.2e-05 | 0.001 | 3.6e-11 | 1.1e-04 | 0.009 |
| 172 | 00/1 · 00/0 | 5 | 256 | 0 | 0.442 | 0.340 | 1.0e-02 | 1.9e-04 | 0.005 | 1.2e-02 | 1.4e-03 | 0.040 |
| 178 | 01/1 · 01/0 | 5 | 256 | 0 | 0.005 | 1.019 | 2.8e-03 | 1.2e-05 | 0.001 | 2.4e-03 | 1.1e-03 | 0.044 |
| 200 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.994 | 0.016 | 7.3e-05 | 8.5e-06 | 0.000 | 2.3e-04 | 1.7e-03 | 0.026 |
| 204 | 0/0 · 0/0 | 7 | 1024 | 0 | 0.250 | 0.000 | 0 | 0 | 0.000 | 0 | 0 | 0.000 |
| 232 | 00/1 · 00/0 | 5 | 256 | 0 | 0.490 | 1.019 | 1.1e-07 | 6.6e-06 | 0.001 | 9.8e-06 | 1.1e-03 | 0.040 |

Source: `abteile_k4.csv` (per horizon: `profile/abteile_k4_k.csv`, not included in this repository), produced by `code/abteile_k4.py` with `code/abteil.c`. Values below 10⁻¹² are shown as 0; they are rounding noise around zero.

**Rule 73.** On the ring of 12 cells there is room for two walls "0110" and a compartment of at most three cells with one free cell O. Without noise the compartment is deaf (0 deviations). Under π it is strongly correlated with the rest, I(B;E) = 1.995 bit at ε = 0.001, but hardly with O when the walls are held fixed: I(B;O|A) = 6.6·10⁻⁵ bit. The two numbers measure different things: O is one cell, E is nine, and A has probability 0.029 under π; where the correlation sits does not follow from them *[after verification, 7]*. With fixed walls the correlation with O is itself a noise effect here: it falls from 6.6·10⁻⁵ bit at ε = 10⁻³ to 6.8·10⁻⁹ bit at ε = 10⁻⁵, the largest F_k from 6.9·10⁻⁴ to 1.0·10⁻⁵ bit *[after verification, 5]*. The rich inner worlds of the report (compartments of up to 85 cells) lie far beyond n = 12; for them, deafness without noise follows from the definition just the same; their correlation under π is not computed here.

## 6. Answers

1. **Self-share and inflow** agree with the report; Z = (1 − e)·I(B′;X) is an identity. Under intervention the inflow is local and computable in closed form, Z_u = (λ_l + λ_r)(1 − h(ε)), and from this follows e_u ≤ 1 − 1/(2m) *[after verification, 2]*. For freezing rules, e under π lies far above e_u, because π avoids the states in which the neighbors count.
2. **World image.** Correlation and image under intervention are different things. Under π the two-phase rules have 1.033 bit of correlation and 0.067 bit of π-weighted flow; from arbitrary starts 0.919 bit. Under intervention the world image is zero for all horizons exactly for 0, 51, 204, under every weighting with full support *[after verification, 3]*. Conveyors collect a large world image from small inflow.
3. **Self-image.** Every block with memory carries an image of the whole in which it occurs, a sealed one as well (rule 204: σ₁ = 0.306, entirely about itself). The dying classes carry almost none: σ₁ ≤ 0.004 at n = 12, m = 4, ε = 0.01, over all parameters up to 0.094 (rule 168, n = 6, m = 4, ε = 0.1) *[after verification, 1]*. At n = 12, m = 4, ε = 0.01 it is up to 0.452 of the entropy of the next world state. The maximum over k always lies at k = 1. For blocks of 4 cells the image is mainly self-image: at k = 1 at least 58% is about B itself (n = 12, ε = 0.01), over all n and ε at least 50.4% *[after verification, 1]*. For 2 cells this does not hold: in 383 of 1637 cases more than half is about the rest, for rule 90 all of it *[after verification, 1]*. Under intervention, read as a record, the image splits exactly into self-dependence and world image F_k *[after verification, 9a]*. It becomes almost lossless only when the whole has hardly any entropy; then it consists to a large extent of what block and rest have in common (at the maximum, rule 90 on 6 cells: Red₁ = 1.895 of 3.932 bit; for the two-phase rules Red₁ ≈ 1 bit).
4. **Trade-off.** Under π there is none: high self-share and much correlation go together. Under intervention it depends on three choices *[after verification, 2]*. It is hard only with uniform weighting, the self-share under the same weighting and small blocks: then for m = 4 there is no world image above e_u = 0.865, the front is a staircase with a gap and a kink, and the gap shrinks with m (kink 0.960 at m = 14). With π_B ⊗ π_E there is no gap, but a steep drop: above 0.865, 12 classes with 0.112 to 0.245 bit. With the self-share of the note, rule 164 has e = 0.953 with 1.782 bit. From n = 2m on, the intervention fronts hardly depend on the ring size; the front under π depends strongly and irregularly on n.
5. **Compartments** carry no image of the environment under intervention without noise (0 deviations in 344 configurations). Under π they are correlated with it (up to 0.322 bit with fixed walls), but π exists only with noise, which destroys walls and produces a small image. As the limit ε → 0, "correlated, but no image" holds for 88 of the 95 correlated configurations on rings with 10 and 12 cells; in 7 the correlation vanishes with ε, and for rule 13 (m = 3) the image is larger at every ε *[after verification, 5]*.

**What this means for clause 4.** Every part with memory has a self-image in the weak sense, information about the whole including itself. For blocks of 4 cells it is mainly an image of its own state, for 2 cells often mainly an image of the rest *[after verification, 1]*. A world image in the sense of clause 1, brought about by the rest, exists only with a share from outside: at every horizon k, I(B_(t+k);X_t) = Self + World, so the self-share of this horizon is smaller than 1 as soon as there is world, and at e = 1 the part is sealed and has a world image at no horizon (Theorems 1 and 8 of the note). How much world is possible at a given one-step self-share depends on the horizon: conveyors collect, over many steps, a large image at a high self-share per step. Whether there is a hard trade-off in this depends on the weighting, on the block size and on the weighting under which the self-share is measured *[after verification, 2]*. What under π looks like much world at high self-share is common phase for the majority rule; for the linear rules "no reception" is only an interpretation, because their π-weighted flow is not small *[after verification, 6]*.

## 7. Limitations

- **Small rings.** n ≤ 12. Under π the distributions sit on a few attractors; I(B;E) and σ then measure global constraints that jump with n. The statements under uniform intervention are stable from n = 2m on, those under π are not.
- **Small blocks.** The ring computation has m ≤ 4. The position of the kink is computed for m up to 14 (Table 6a) and bounded by e_u ≤ 1 − 1/(2m); the world image at the kink is computed only for m ≤ 4 *[after verification, 2]*.
- **Weighting of the intervention.** Uniform is stipulated. The zero of F_k does not depend on it (full support), the numerical values do. Alongside stand π weights (W_π) and π_B ⊗ π_E (W_ap), the weighting according to the definition of Ay and Polani *[after verification, 3]*. Under π, effects on states that π rarely visits remain hidden.
- **Horizon.** k ≤ 24. At ε = 0.001 and for conveyors the maximum lies at k ≈ 8 to 10 and thus, at n = 12, already in the wrap-around range of the ring (k ≥ n − m = 8). The world image at the kink is therefore a value for n = 12; its span over n is given in Section 3.2 *[after verification, 4]*.
- **Choice of the self-image.** Direction, reference and normalization of σ are stipulated (Section 1); the record variant is in Section 3.4 *[after verification, 9a]*.
- **Division of the self-image.** Counting "about B itself" first assigns what is known jointly (the phase) to the self; Red₁ shows how much that is. The other order would be found in the columns `E1` and `Pred1` of `zusammenfassung.csv`.
- **Compartments.** Only the shortest wall words, fixed position, n = 10 to 12; hence for rule 73 only compartments of up to three cells. With noise the sealing is only approximate; the limit ε → 0 is computed down to ε = 10⁻⁵, not proved *[after verification, 5]*.
- **Only simultaneous parts (blocks).** Windows, that is, alternating parts, are not computed here.
- **Self-image under intervention.** σ is a quantity under π. The version with uniform start is in `zusammenfassung.csv` (`sig1_u`, `sig_u_max`, `k_sig_u`) and is used here only for the position of the maximum.
- **Figures:** only one (Figure 1); all numbers are in the CSV files.

## 8. References

- Ay, N., Polani, D. (2008). Information flows in causal networks. Adv. Complex Syst. 11, 17–41. https://doi.org/10.1142/S0219525908001465 (concept taken from the note, not reread; the reading of the weighting π_B ⊗ π_E comes from the verification report, finding 6)
- Verification report on this report, [`../verification/automata.md`](../verification/automata.md).
- Report "Walls, compartments and noise in elementary cellular automata", [`../../boundary_criterion/automata/report.md`](../../boundary_criterion/automata/report.md), with its corrections box.
- Note "The Boundary Criterion", [`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md).

## 9. Files

Code in `code/`:
- `selfimage.c`: profiles of all quantities (Parts 1 to 4)
- `abteil.c`: compartments between walls (Part 5)
- `markov.c`: stationary distribution (taken over from the report)
- `pi_compute.py`: π for n = 6 to 11; `sweep.py`: all runs of `selfimage`; `abteile_k4.py`: all runs of `abteil`
- `checks.py`: checks; `analysis.py`: summary and Pareto fronts; `figure.py`: Figure 1; `make_report.py`: the German original of this report
- after the verification: `apflow.c` with `sweep_ap.py` (weighting π_B ⊗ π_E), `knick_m.py` (kink up to m = 14), `abteile_eps.py` (compartments at small ε) *[after verification, 2, 3, 5]*

Data in this folder:
- `zusammenfassung.csv`: one row per class, n, ε, m (5544 rows)
- `pareto_punkte.csv`, `pareto_form.csv`: fronts and their shape
- `abteile_k4.csv`: compartments; `checks.csv`: checks
- `profile/profile_n6.csv` to `profile/profile_n12.csv`: all quantities per horizon k = 0 to 24, both weightings (not included in this repository)
- `profile/profile_ap_n6.csv` to `profile/profile_ap_n12.csv`: Rec, Self, World under π_B ⊗ π_E (not included in this repository); `knick_m.csv`, `knick_m_front.csv`: kink up to m = 14; `abteile_grenzfall.csv`: compartments at ε = 10⁻² to 10⁻⁵
- `profile/pi_residuals_n*.csv`: residuals, H(π), min π; `profile/abteile_k4_k.csv`: compartments per horizon (not included in this repository)
- `pi_cache/`: stationary distributions for n = 6 to 11, after the verification also for n = 10 and 12 at ε = 10⁻⁴ and 10⁻⁵ (otherwise n = 12 from `../../boundary_criterion/automata/pi_cache/`); neither cache is included in this repository
- `pareto_fronten.png`: Figure 1
