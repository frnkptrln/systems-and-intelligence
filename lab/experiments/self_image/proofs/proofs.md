# Clause 4 in the finite Markov setting: self-image, world image and the thesis of the lossy part

As of 15 December 2026. Basis: the draft of 11 December ([`../../boundary_criterion/README.md#definition`](../../boundary_criterion/README.md#definition)), the note on the boundary criterion ([`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md)) and its proof appendix. G is that proof appendix, the boundary-criterion proofs ([`../../boundary_criterion/proofs/proofs.md`](../../boundary_criterion/proofs/proofs.md)): references of the form **G 3.1** mean theorems there, **G Def. 2** definitions and **G §1.3** sections *[after verification, B13]*. The check scripts and their outputs are in `checks/`; each script runs with `python3 <script>.py` in the folder `checks/` and needs `mpmath`. `checks/lib.py` is an unchanged copy of the shared tools from `../../boundary_criterion/proofs/checks/`, and `checks/lib4.py` extends them.

**Status labels** as in G:
- *proved*: own, complete proof in this text.
- *known*: with a source; at most briefly proved here.
- *rewriting*: follows in one line from an identity or definition. The substance lies in the reading, not in the proof.
- *recomputed*: checked exactly with fractions, entropies with mpmath to 50 digits, inequalities with tolerance 10⁻³⁰ bit.
- *refuted*: counterexample with numbers.
- *conjecture*: open.

A literature check on clause 4 ran in parallel ([`../literature.md`](../literature.md)). I read it after the theorems and the check runs `k1` to `k5` were in place, in order to set the labels "known" correctly. I have not checked its sources myself. Where I rely on it, *(Lit.)* appears. I only skimmed the automata part ([`../automata/report.md`](../automata/report.md)); `k6` checks a question that it suggested.

**Corrected after independent verification.** A verifier who did not take part in writing this text read every proof and recomputed the numbers with their own code ([`../verification/theory.md`](../verification/theory.md), code in `../verification/theory_code/`), also in larger search spaces. All Theorems 2.1 to 7.3 hold as mathematical statements. The verifier's findings B1 to B14 are incorporated and marked in the text with *[after verification, Bn]*. The most important:
- Two consequences drawn in words were wrong: under π, a good state image does not force a high self-share (B1), and for windows, perceiving does not exclude a lossless image (B2).
- For windows, every statement must name the target of the image (B3).
- What 4.4 means for clause 2 and the note was stated too briefly (B4).

I recomputed the numbers that are new in the text with my own code (`checks/k7_nachpruefung.py`).

---

## 0. Result

Clause 4 can be stated exactly in the setting. An **image** is a reading of the states of S as distributions over what is represented. **S occurs** if what is represented contains S's own state at some time. The thesis "A part cannot hold a lossless image of the whole to which it belongs" becomes a theorem with exceptions that can be stated precisely.

- **State images, simultaneous parts.** No state of a proper factor represents a state of the whole losslessly, at any time or with any offset: $H(X_r\mid Y_s)\ge H(X\mid Y)>0$ (2.1). This is counting and known in substance. The self costs nothing here; the loss lies entirely in the environment. For offset images, self-inclusion decides: an image of the environment alone can be lossless, one of the environment together with one's own state at that time never. What S retains of the world, it must have forgotten about itself (2.2).
- **Predictive images.** S's state says as much about the future of the whole as the whole world state exactly when K has constant rows on the fibers of σ (3.1). This is a null set, and it makes S deaf. In general, the loss of the predictive image is at least the inflow (3.3). A simultaneous part that perceives therefore never holds a lossless predictive image of the whole; for windows this does not hold, see the next point *[after verification, B2]*. The only exception for simultaneous parts is the **author case**: a deaf part whose environment is inert for the future, because it is only output of the part or fresh noise, not memory (3.5).
- **Alternating parts (windows)** have, at a visit, the whole present and a sufficient predictive image, even if they are open. In the reading "carry in a state", the thesis therefore always fails for windows at the present *[after verification, B2, B3]*. It holds only for look-backs that include one's own previous state, and then it depends on the target of the image (2.4) *[after verification, B3]*:
  - Target **path since the last visit**, read from the current trace state: loss exactly $h(K)/\pi(A)=h(T_A)+F_A$ per own step, with the self's share $h(T_A)$ (where was I) and the world share $F_A$ (what happened outside). The thesis holds exactly when h(K) > 0; in the deterministic cycle the image is lossless, also for open windows.
  - Target **last visit** alone: the thesis holds exactly when $h(T_A)>0$.
  - Image from the **sequence of visits**, target the world path between them: the thesis holds exactly when $F_A>0$. This is the sense of the literature check.
- **Law images.** A fixed law is a constant: lossless, but 0 bit, and no intervention changes it (6.1). If the law itself is uncertain, no state determines it, not even that of the whole; trajectories determine it (6.2). A permanent self-description in the state, as with quines and von Neumann's constructor, needs a conserved quantity, and an irreducible chain has only constant ones. This holds for time-independent readings; with period d, a clock-dependent reading permanently carries log₂ d bit, and for law images this changes nothing (6.3) *[after verification, B9]*. In this setting the opposite pole occurs as the author case and in worlds that split.
- **The perspective from clause 3 as an image.** For open parts, the law of one's own future generically distinguishes all world states (4.5). In this sense the image is lossless, but no state holds it. The thesis must read "hold" as "carry in a state".

**Together with clause 1.** S carries an image that changes along under intervention in the environment exactly when S is open (4.1). It is always an image of the past (4.2). For proper open factors, every image of the whole is lossy, in the state and in the prediction. For simultaneous parts, the thesis in the sense of clauses 1 and 4 therefore holds without exception. Not for windows: at a visit, an open window holds the present and a sufficient predictive image, in the deterministic cycle also the path since the last visit, losslessly (2.4, 5.4) *[after verification, B2]*. A deaf part can nonetheless be strongly correlated with the environment under π, but only if the environment listens to it or both have shared noise (4.3). For S, the correlation is then not an image. For the environment it can be one if the environment listens, but even then shared randomness can contribute *[after verification, B5]*.

**Trade-off.** "The more a part is a 'who', the less world it can represent" holds as a rate bound. Per step, the inflow is $(1-e)\,I(Y_1;X_0)\le(1-e)\log_2|\Sigma|$ (5.1, a rewriting of the definition of e). Over k steps, S collects at most k times that (5.3, a genuine, elementary inequality). Both bounds are attained. As a statement about the image held, the rule of thumb is false: a shift register with e = (m − 1)/m collects m bit of world in m steps, its whole capacity. Under π there is only a relative bound, $e\ge 1-H(X\mid Y)/I(Y_1;X_0)$ (3.4): if the loss of the state image is small compared with $I(Y_1;X_0)$, e is close to 1. A good state image alone does not force this; e = 0 is possible with an equally good image *[after verification, B1]*. For the image held, only the capacity conflict remains without exception: world image ≤ self-forgetting (2.2).

**A correction of the reading of clause 2 (4.4).** The draft justifies clause 2 with the thermometer. A thermometer in a slow world, however, has $e(S)=1-h(\varepsilon)\to1$. At the same time, its next state is a copy of the environment, and every sealed kernel deviates from it in one row by at least ½ in variation distance. The self-share under π measures predictability from oneself, not dependence on oneself. With the product reference, in which the environment is inserted independently of the part, the thermometer has $e_\perp=0$. The exact statement e = 1 ⇔ sealed, where e is defined, does not depend on the reference; the numerical values do *[after verification, B10]*.

*[after verification, B4]* No theorem of the note is refuted by this, and the boundary criterion stays as it is: lumpability, door, no-signaling and walls depend on no reference. The note must, however, restrict its reading of clause 2:
- "Clause 2 becomes a degree" means: a degree of predictability from oneself under π, not of dependence on oneself. This degree does not carry the justification with the thermometer.
- The remark in G Def. 2 that for the factor the observational and the interventional version coincide is correct as an identity. It hides, however, that the weighting of the interventions with π is a stipulation that determines the value; only the zero case is independent of the reference. For windows, G already uses an independent reference; for factors it does not.
- The numbers in Theorem 9 of the note depend on π.

Details and the two possible ways out are in 4.4.

**Graded measure (7.1–7.3).** $q(S)=I(X_1;Y_0)/I(X_1;X_0)$ is the share, of what the present of the whole says about its future, that S's state says. q = 1 holds exactly in the lossless case 3.1. q is monotone under refinement, continuous where defined, and direction-dependent at the boundary of the rank-1 kernels. Restricted to one's own future, clause 4 is just clause 2: the image of one's own future has the quality e, and its loss is the inflow. For windows, the experience share $\epsilon(A)=\pi(A)h(T_A)/h(K)$ is used.

**Information versus consciousness (section 8).** All theorems are statements about K, σ and A. None needs an axiom of consciousness, and none separates the two approaches. For simultaneous parts, clause 4 has content of its own beyond clauses 1 to 3: perceiving and losslessly predicting a whole that contains oneself exclude each other, bit for bit. For windows this does not hold, because their predictive image is always sufficient at a visit *[after verification, B2]*. A difference between the approaches would arise only through a bridge rule between image and experience. The theorems say which such rules would be satisfiable.

### When is a lossless image possible?

| Image | lossless exactly when | Theorem |
|---|---|---|
| State of the whole, factor, any offset | never (σ not injective) | 2.1 |
| Environment alone, offset ≥ 1 (product form) | possible, for instance with a copy; then self-forgetting ≥ H(X\|Y) | 2.2 |
| Prediction of the whole, determining | never | 2.1 |
| Prediction of the whole, sufficient (simultaneous parts) | K has constant rows on the fibers (null set); then S is deaf *[after verification, B2]* | 3.1, 3.2 |
| Prediction of the environment alone, sufficient | I(E₁;X₀\|Y₀) = 0, also for open S | 3.3 |
| Prediction of one's own future, sufficient | S sealed | 3.3, G 1.1 |
| Law of one's own future (perspective) | Π_S discrete, generic for open parts; no state holds it | 4.5 |
| Window, reading of Z_m, target present and future of the whole | always, also when open *[after verification, B2, B3]* | 2.4 |
| Window, reading of Z_{m+1}, target path since the last visit (Z_m, E_m) | h(K) = 0 (deterministic cycle) *[after verification, B3]* | 2.4 |
| Window, reading of Z_{m+1}, target last visit Z_m | h(T_A) = 0 *[after verification, B3]* | 2.4 |
| Window, reading of Z_{m+1}, target environment since the last visit E_m | H(E_m\|Z_{m+1}) = 0, possible also when h(K) > 0 *[after verification, B3]* | 2.4 |
| Window, reading of (Z_m, Z_{m+1}), target excursion E_m | F_A = 0 (path condition G 3.2) *[after verification, B3]* | 2.4 |
| Window, sequence of visits Z_{0:M}, target world path E_{0:M−1} | F_A = 0 (path condition) *[after verification, B3]* | 2.4 |
| Window, inserted environment under intervention | supports of the hitting distributions pairwise disjoint (for instance the 4-cycle) | 5.4 |
| Law, fixed | always, as a constant with 0 bit | 6.1 |
| Law, uncertain (irreducible alternatives) | never in a state; from trajectories in the limit | 6.2 |
| Description as a conserved quantity, read time-independently | only in reducible worlds, if σ separates the classes *[after verification, B9]* | 6.3 |

### The statements

| No. | Statement (short) | Status | Check script |
|---|---|---|---|
| 1.1 | Bayes image optimal; loss ≥ H(T\|Y); relative to the whole ≥ I(T;X\|Y) | known (Gibbs) | – |
| 2.1 | Pigeonhole: H(X_r\|Y_s) ≥ H(X\|Y) > 0 for all r, s; equality ⇔ Y_s function of X_r; self's share free; last step H(X\|Y) + h(K) | proved, known in substance (counting); recomputed | `checks/k1_zustand.py` |
| 2.2 | World image ≤ self-forgetting; environment alone can be lossless, then self-forgetting ≥ H(X\|Y) | proved (rewriting); recomputed | `checks/k1_zustand.py` |
| 2.3 | Infimum of the loss 0 for every fixed proper factor *[after verification, B12]*; noise floor 2δh(δ) | proved; recomputed | `checks/k1_zustand.py`, `checks/k7_nachpruefung.py` |
| 2.4 | Window: present and prediction lossless; look-back depending on the target: path since the last visit h(K)/π(A) = h(T_A) + F_A, last visit h(T_A), sequence of visits F_A *[after verification, B3]* | proved (from G 3.1); recomputed, partly by enumeration | `checks/k1_zustand.py`, `checks/k7_nachpruefung.py` |
| 3.1 | Predictive image of the whole sufficient ⇔ rows constant on fibers ⇔ q = 1; then sealed | proved, substance known; recomputed | `checks/k2_vorhersage.py` |
| 3.2 | generically impossible (n ≥ 3 *[after verification, B10]*); never in the deterministic cycle | proved; recomputed | `checks/k2_vorhersage.py` |
| 3.3 | Loss = inflow + remainder; self-image loss = inflow; self-inclusion forces deafness; without the self also possible when open; only for simultaneous parts *[after verification, B2]* | proved (rewriting); recomputed | `checks/k2_vorhersage.py`, `checks/k7_nachpruefung.py` |
| 3.4 | Inflow ≤ predictive loss ≤ H(X\|Y); e ≥ 1 − H(X\|Y)/I(Y₁;X₀) as a relative bound | proved (rewriting); recomputed; reading "good state image ⇒ high self-share" refuted *[after verification, B1]* | `checks/k2_vorhersage.py`, `checks/k7_nachpruefung.py` |
| 3.5 | Author case | example, recomputed | `checks/k2_vorhersage.py` |
| 4.1 | deaf ⇔ no image for S, at any offset, under any reference | proved (rewriting of G 1.1, G 6.1); recomputed | `checks/k3_eingriff.py` |
| 4.2 | Images for S are images of the past | proved (trivial) | – |
| 4.3 | Correlation of a deaf part: environment listens or shared noise; in the first case it is not necessarily an image for E *[after verification, B5]* | proved; recomputed | `checks/k3_eingriff.py`, `checks/k7_nachpruefung.py` |
| 4.4 | Thermometer: e → 1 at distance ≥ ½ from sealing, e⊥ = 0; e⊥ = 1 ⇔ sealed, where defined; consequences for clause 2 and the note *[after verification, B4, B10]* | proved; "e close to 1 ⇒ S depends mainly on itself" refuted; recomputed; known in substance *[after verification, B8]* | `checks/k3_eingriff.py`, `checks/k6_produktreferenz.py` |
| 4.5 | Perspective as an image: generically lossless in the law, not held | proved (from G 7.2); recomputed | `checks/k3_eingriff.py` |
| 5.1 | Inflow = (1 − e)·I(Y₁;X₀) ≤ (1 − e) log₂\|Σ\| | rewriting; sharp | `checks/k4_zielkonflikt.py` |
| 5.2 | Capacity: self-memory + world image ≤ H(Y) (= 2.2) | rewriting; sharp | `checks/k1_zustand.py`, `checks/k4_zielkonflikt.py` |
| 5.3 | W_k ≤ I(Y_{1:k};X₀\|Y₀) ≤ directed information ≤ k·inflow; W_k = kZ for k ≥ 2 shown only in the shift register *[after verification, B6]* | proved; sharp; recomputed | `checks/k4_zielkonflikt.py`, `checks/k7_nachpruefung.py` |
| 5.4 | Window: p_out·Δ(A) = (1 − e(A))·I^do ≤ (1 − e(A)) log₂\|A\|; everything in the re-entry; additive if the exit indicators count too *[after verification, B11]* | proved (from G 2.4); recomputed | `checks/k4_zielkonflikt.py` |
| 5.5 | Rule of thumb holds for rates, not for images held; under π in neither direction, only a relative bound *[after verification, B1]* | strong form refuted; recomputed | `checks/k4_zielkonflikt.py`, `checks/k6_produktreferenz.py` |
| 6.1 | fixed law: constant, 0 bit, no image for S | proved (trivial) | – |
| 6.2 | no state knows its law; trajectories do | proved; (b) known; recomputed | `checks/k5_gesetz.py` |
| 6.3 | permanent description needs a conserved quantity; irreducible only constant, read time-independently *[after verification, B9]* | proved; recomputed | `checks/k5_gesetz.py`, `checks/k7_nachpruefung.py` |
| 6.4 | Kleene, von Neumann, quines, diagonal arguments: translation | known | – |
| 7.1 | q: limiting cases, monotonicity, relation to e | proved; recomputed | `checks/k2_vorhersage.py` |
| 7.2 | q continuous, direction-dependent at the rank-1 boundary, {q = 1} null set, no threshold | proved; recomputed | `checks/k2_vorhersage.py`, `checks/k3_eingriff.py` |
| 7.3 | Experience share ε(A) of the window | proved (from G 3.1, 3.2); recomputed | `checks/k1_zustand.py` |

---

## 1. Setting and definitions

### 1.1 Carried over

- Ω is finite, K irreducible with stationary distribution π > 0. An **intervention** $do(X_t=\omega)$ sets the full world state; the future then has the law $P_\omega$ (G §1.1) *[after verification, B13]*.
- **Factor:** σ: Ω → Σ surjective, |Σ| ≥ 2, $Y_t=\sigma(X_t)$, fibers $F_s=\sigma^{-1}(s)$. *Proper* means: σ is not injective. Sealed, perspective $\Pi_S$ and self-share $e(S)=I(Y_1;Y_0)/I(Y_1;X_0)$ as in G Def. 1 and 2.
- **Window:** A with B = Ω∖A, trace $Z_m$, trace kernel $T_A$, hitting distributions $h_x$, excursion $E_m$, exit indicator $N_m$, the forgotten part $F_A=H(E_0\mid Z_0,Z_1)$, hitting information Δ(A), intervention measure $P^{do}$ and e(A) as in G §1.3 and G §1.4 (Def. 3 and 4 there) *[after verification, B13]*. In addition, $p_{\rm out}=\sum_a\pi_A(a)K(a,B)$.
- **Product form:** Ω = Σ × Σ_E, X = (Y, E). For general factors, X itself stands for the whole; "environment" then means what X fixes beyond Y.
- Under π, all times are identically distributed. I write $H(X):=H(\pi)$, $H(Y):=H(\sigma_*\pi)$ and $H(X\mid Y)=H(X)-H(Y)$; the equation holds because Y is a function of X.
- **Inflow:** $Z(S):=I(Y_1;X_0\mid Y_0)=(1-e(S))\,I(Y_1;X_0)$ under π.

### 1.2 Image

**Definition 1 (Image).** An image that S carries of a target quantity T is a reading β: Σ → Δ(𝒯), evaluated at S's state: at time s, $\beta(Y_s)$ is S's image of T. Its loss is the logarithmic one, $\ell(\beta)=E[-\log_2\beta(Y_s)(T)]$.
- The **Bayes image** is $\beta^*(y)=P(T\in\cdot\mid Y_s=y)$.
- **S occurs** if T contains S's own state $\sigma(X_r)$ at a time r as a component.
- **Partition as an image.** The supports of $\beta^*(y)$ form a partition. For the image of the present, it is the fiber partition $\mathcal P_\sigma$; for the law of one's own future, it is the perspective $\Pi_S$ (4.5). The proposal "mapping onto a partition" is thus the support of the Bayes image.

**Lemma 1.1** *(known: Gibbs inequality, chain rule).*
- $\ell(\beta)\ge H(T\mid Y_s)$, with equality exactly for $\beta=\beta^*$ almost surely.
- If T lies in the future of s, then $\ell(\beta)-H(T\mid X_s)\ge I(T;X_s\mid Y_s)$: this is how much S's best image loses compared with that of the whole world state.

*Proof.* $\ell(\beta)-H(T\mid Y_s)=E\big[D(\beta^*(Y_s)\,\|\,\beta(Y_s))\big]\ge0$. Second part: $\ell(\beta)-H(T\mid X_s)=\big(\ell(\beta)-H(T\mid Y_s)\big)+I(T;X_s\mid Y_s)$, because $Y_s$ is a function of $X_s$. ∎

Everything further therefore concerns the Bayes image and information quantities. An explicit model register in S is a subfactor of S; by the data-processing inequality, its images are at most as good.

**Definition 2 (Lossless).**
- *Determining:* $H(T\mid Y_s)=0$; T is almost surely a function of $Y_s$.
- *Sufficient* (for T in the future of s): $I(T;X_s\mid Y_s)=0$. S's state knows as much about T as the whole world state.
- For $T=X_s$ the two coincide.

**Definition 3 (Kinds of images).**
- **State image:** $T=X_r$, the whole at a time r. Simultaneous means r = s, look-back r < s, preview r > s. S occurs because $X_r$ contains the state $Y_r$.
- **Predictive image:** $T=X_{s+1:\infty}$, the future of the whole. By the Markov property, $I(X_{s+1:\infty};X_s\mid Y_s)=I(X_{s+1};X_s\mid Y_s)$ (3.1).
- **Law image:** T = K if the law is fixed, or T = θ if it is drawn from a family $K_\theta$ (section 6).
- **Self-image in the narrow sense:** $T=Y_{s+1:\infty}$.
- **Window:** the image is a reading of the trace state $Z_m$. At the visit time, $Z_m$ is the full world state.

**Definition 4 (Image for S, clause 1).** A reading β at offset k ≥ 0 is an **image for S** if it changes along under intervention in the environment: there are ω, ω′ with σ(ω) = σ(ω′) under which $\beta(Y_k)$ has different laws. For a reference ρ for $X_t$ with full support on the fibers, the degree is

$$
W_k^\rho:=I_\rho(Y_{t+k};X_t\mid Y_t).
$$

- **Reference π:** $X_t\sim\pi$. Then $W_k^\pi$ is a quantity of the stationary process, an average over interventions with ω ~ π (remark on G Def. 2) *[after verification, B13]*. $W_1^\pi$ is the inflow Z(S).
- **Product reference ⊥** (only in product form): $Y_t\sim\pi_Y$ and $E_t\sim\pi_E$ independent, then K. With it, $e_\perp(S):=I_\perp(Y_1;Y_0)/I_\perp(Y_1;X_0)$.
- The reference is a stipulation, as for the window (G §1.4) *[after verification, B13]*.

**Definition 5 (Graded measures).** Under π:
- **Predictive loss** $L(S):=I(X_1;X_0\mid Y_0)$.
- **Image quality of the whole** $q(S):=I(X_1;Y_0)/I(X_1;X_0)$, if $I(X_1;X_0)>0$, that is, if K is not of rank 1.
- **Experience share** of a window $\epsilon(A):=\pi(A)\,h(T_A)/h(K)$, if h(K) > 0.

---

## 2. State images: counting

### Theorem 2.1 (pigeonhole, for all time offsets)
*Status:* proved, elementary. Known in substance: counting argument; Breuer 1995 states it explicitly for finite state spaces *(Lit.)*. Recomputed.

Let S be a factor. Under π, for all times r, s,

$$
H(X_r\mid Y_s)\;\ge\;H(X\mid Y),
$$

with equality exactly when $Y_s$ is almost surely a function of $X_r$. $H(X\mid Y)>0$ holds exactly when σ is not injective. In particular:
- (a) No state of a proper part represents a state of the whole losslessly, at any time or with any offset. This also excludes the determining predictive image (r = s + 1).
- (b) The simultaneous image is the best; no offset surpasses it.
- (c) **The self's share is free.** $H(Y_s\mid Y_s)=0$; in the simultaneous image the whole loss lies in the environment, $H(X_s\mid Y_s)=H(X\mid Y)$.
- (d) **Loss over the last step:** $H(X_s,X_{s+1}\mid Y_{s+1})=H(X\mid Y)+h(K)$. It consists of the spatial loss (the fiber) and the temporal one (the entropy of the step).

*Proof.*
- Stationarity gives $X_r\sim\pi$ and $Y_s\sim\sigma_*\pi$. So $I(X_r;Y_s)\le H(Y_s)=H(Y)$ and $H(X_r\mid Y_s)=H(X)-I(X_r;Y_s)\ge H(X)-H(Y)=H(X\mid Y)$.
- Equality means $I(X_r;Y_s)=H(Y_s)$, that is, $H(Y_s\mid X_r)=0$.
- Positivity: a fiber with two states contributes $\pi(F_s)\,H(\pi(\cdot\mid F_s))>0$, because π > 0. For injective σ, X is a function of Y.
- (d): $Y_{s+1}$ is a function of $(X_s,X_{s+1})$, and $H(X_s,X_{s+1})=H(X)+h(K)$. ∎

*Recomputed* (`checks/k1_zustand.py` → `checks/out_k1_zustand.txt`):
- All 65 and 2325 irreducible kernels with entries in {0, ½, 1} on 3 and 4 states, respectively, all proper factors (195 and 30,225 pairs), offsets −3 to 3: 1365 and 211,575 checks, respectively.
- The inequality holds everywhere. Equality occurs exactly when $Y_s$ is a function of $X_r$ (checked exactly); with offset ≠ 0 in 90 and 4158 cases, respectively, for instance for all permutation kernels.
- Smallest gap without equality: 0.22222 and 0.095238 bit, respectively. (d) holds everywhere.

*Interpretation.* For the simultaneous image, the thesis is counting. Self-reference plays no role there; the environment is too large.

### Theorem 2.2 (self-inclusion; world image ≤ self-forgetting)
*Status:* proved (rewriting of I ≤ H with stationarity); recomputed.

For k ≥ 1, under π,

$$
W_k^\pi=I(Y_{t+k};X_t\mid Y_t)\;\le\;H(Y_t\mid Y_{t+k}),
$$

equivalently $I(Y_{t+k};Y_t)+I(Y_{t+k};X_t\mid Y_t)\le H(Y)$. Equality holds exactly when $Y_{t+k}$ is almost surely a function of $X_t$.

In words: what S knows at time t + k about the whole at time t, beyond its own state at that time, S must have forgotten about this own state. Self-memory and world image share the capacity $H(Y)\le\log_2|\Sigma|$.

**Environment alone (product form).** An image of the environment alone can be lossless, $H(E_t\mid Y_{t+k})=0$; for the thermometer (2.3), $Y_{t+1}=E_t$. Then, however,

$$
H(Y_t\mid Y_{t+k})\;\ge\;H(X\mid Y):
$$

whoever retains the environment completely has forgotten at least H(X|Y) about itself. The image of the whole together with one's own state at that time remains lossy by 2.1. For offset images, self-inclusion is the actual obstacle.

*Proof.*
- $Y_t$ is a function of $X_t$. So $I(Y_{t+k};X_t\mid Y_t)=H(Y_{t+k}\mid Y_t)-H(Y_{t+k}\mid X_t)\le H(Y_{t+k}\mid Y_t)$.
- Because $H(Y_t)=H(Y_{t+k})$, $H(Y_{t+k}\mid Y_t)=H(Y_t\mid Y_{t+k})$. Equality means $H(Y_{t+k}\mid X_t)=0$. The second form is the chain rule.
- Product form: $H(X_t\mid Y_{t+k})=H(E_t\mid Y_{t+k})+H(Y_t\mid E_t,Y_{t+k})\ge H(X\mid Y)$ by 2.1. If the first summand is zero, it follows that $H(Y_t\mid Y_{t+k})\ge H(Y_t\mid E_t,Y_{t+k})\ge H(X\mid Y)$. ∎

*Recomputed* (`checks/k1_zustand.py`): the same pairs, k = 1, 2, 3 (585 and 90,675 checks, respectively, of which 390 and 76,440 with $W_k>0$). No violation. Equality in 45 and 2079 cases, respectively, in each case exactly when $Y_{t+k}$ is a function of $X_t$. Thermometer: $H(Y_t\mid Y_{t+1})=h(\varepsilon)=H(X\mid Y)$, equality.

### Theorem 2.3 (quantitative)
*Status:* (a) proved by example; (b) proved; both recomputed.

- (a) For a fixed proper factor, H(X|Y) has the infimum 0 over the irreducible kernels, without attaining it. **Thermometer** on {0,1}²: $y'=e$, $e'=e\oplus{\rm Bern}(\varepsilon)$, 0 < ε < 1. Then $H(X\mid Y)=h(\varepsilon)$.

| ε | 1/2 | 1/4 | 1/10 | 1/100 | 1/1000 | 10⁻⁶ |
|---|---|---|---|---|---|---|
| H(X\|Y) in bit | 1 | 0.81128 | 0.46900 | 0.080793 | 0.011408 | 2.1374·10⁻⁵ |

- (b) **Noise floor.** If $\min K\ge\delta$, then $H(X\mid Y)\ge(n-|\Sigma|+m)\,\delta\,h(\delta)\ge2\delta\,h(\delta)$; m is the number of fibers with at least two states.

*Proof of (a).* $\pi(y,e)=\tfrac12(1-\varepsilon)$ for y = e and $\tfrac12\varepsilon$ otherwise, because $Y_t=E_{t-1}$ and E is the symmetric flip chain. $H(X\mid Y)=H(E_t\mid E_{t-1})=h(\varepsilon)$.

*[after verification, B12]* For every fixed proper factor σ on n states:
- Choose a representative in each fiber and an irreducible kernel Q on Σ. With probability 1 − ε, K jumps according to Q to the representative of the target fiber, and it mixes in ε of the uniform distribution.
- K is strictly positive, hence irreducible. Every non-representative has π(ω) = ε/n, because only the uniform distribution hits it.
- Y is a Markov chain with kernel $(1-\varepsilon)Q+\varepsilon\,|F_{s'}|/n$; so $\pi_Y$ stays away from 0 as ε → 0, the conditional mass of the non-representatives in each fiber goes to 0, and with it H(X|Y).
- The verifier's example, recomputed (`checks/k7_nachpruefung.py`): 5 states, fibers {0,1}|{2,3,4}, Q = ((1/3, 2/3), (1/2, 1/2)). H(X|Y) = 0.365786; 0.0567505; 0.00767056; 0.000116571 bit for ε = 1/10, 1/100, 1/1000, 10⁻⁵.

*Proof of (b).*
- $\pi(\omega)=\sum_x\pi(x)K(x,\omega)\ge\delta$.
- In a fiber with $k_s\ge2$ states, $\pi(\cdot\mid F_s)$ has all masses ≥ δ. By the grouping rule, $H(p_1,\dots,p_k)\ge h(p_1)$ with $p_1\in[\delta,1-\delta]$, hence ≥ h(δ), because δ ≤ 1/n ≤ ½.
- $H(X\mid Y)=\sum_s\pi(F_s)H(\pi(\cdot\mid F_s))\ge h(\delta)\sum_{k_s\ge2}\pi(F_s)\ge h(\delta)\,\delta\sum_{k_s\ge2}k_s=h(\delta)\,\delta\,(n-|\Sigma|+m)$. ∎

*Recomputed* (`checks/k1_zustand.py`): thermometer values exactly equal to h(ε). Noise floor on 480 random kernels (n = 3 to 6, δ ∈ {1/100, 1/20, 1/10}, random proper factors): no violation, smallest ratio to the bound 3.10. *[after verification, B14]* This number depends on the random number generator; with `random.Random(4)` in `checks/k1_zustand.py` it is reproducible. With their own seed, the verifier found 3.16 on 720 kernels.

*Interpretation.* Without a noise assumption, the thesis is only qualitative in the finite. A proper part can represent the whole arbitrarily well if π sits almost on the graph of a function of Y. The thermometer does so, although it hears.

### Theorem 2.4 (window: present versus past)
*Status:* proved (consequence of G 3.1); recomputed, partly independently by enumeration.

Let A be a window, under the stationary trace measure. *[after verification, B3]* Every image is a reading of a trace state, except in (g); in each case the target is named.
- (a) **Target present and future, reading of $Z_m$.** At the visit time, $Z_m=X_{\tau^{(m)}}$. The image of the momentary whole is the identity, hence lossless. The predictive image is also sufficient, because $Z_m$ is the full state. This holds for every window, also for open ones *[after verification, B2]*.
- (b) **Target path since the last visit, $(Z_m,E_m)$, reading of $Z_{m+1}$.**

  $$
  H(Z_m,E_m\mid Z_{m+1})=\frac{h(K)}{\pi(A)}=\underbrace{H(Z_m\mid Z_{m+1})}_{=\,h(T_A)\ \text{(where was I)}}+\underbrace{H(E_m\mid Z_m,Z_{m+1})}_{=\,F_A\ \text{(what happened outside)}}.
  $$

- (c) This image is lossless exactly when h(K) = 0, that is, when K is a cyclic permutation. Then it holds for every window, open or sealed.
- (d) **Target excursion $E_m$, reading of the pair $(Z_m,Z_{m+1})$.** If the window additionally knows its previous state $Z_m$, the loss is $F_A$. It is then lossless exactly under the path condition G 3.2.
- (e) *[after verification, B3]* **Target last visit, $Z_m$, reading of $Z_{m+1}$.** The loss is $h(T_A)$; lossless exactly when $h(T_A)=0$.
- (f) *[after verification, B3]* **Target environment since the last visit, $E_m$, reading of $Z_{m+1}$.** The loss is $H(E_m\mid Z_{m+1})=h(K)/\pi(A)-H(Z_m\mid X_{\tau^{(m)}+1})$. It can be zero when h(K) > 0: the environment alone is then represented losslessly, together with one's own previous state it is not. This is the counterpart of 2.2.
- (g) *[after verification, B3]* **Target world path $E_{0:M-1}$, image from the sequence of visits $Z_{0:M}$.** $H(E_{0:M-1}\mid Z_{0:M})=M\,F_A$ holds; lossless exactly when $F_A=0$. This is the image that the literature check means.

*Proof.*
- (b): $H(Z_m,E_m,Z_{m+1})=H(Z_m)+H(E_m,Z_{m+1}\mid Z_m)=H(\pi_A)+h(K)/\pi(A)$ by G 3.1. Because $\pi_A$ is stationary for $T_A$, $H(Z_{m+1})=H(\pi_A)$; the difference is h(K)/π(A).
- Chain rule: $H(Z_m\mid Z_{m+1})=H(Z_{m+1}\mid Z_m)=h(T_A)$ because of equal marginals; the remainder is $F_A$.
- (c): $h(K)=\sum_\omega\pi(\omega)H(K(\omega,\cdot))=0$ exactly when all rows are deterministic. An irreducible deterministic chain is a single cycle.
- (e): This is the self's share in (b).
- (f): The return word $(E_m,Z_{m+1})$ fixes the first subsequent state $X_{\tau^{(m)}+1}$, and given this, the rest of the word is independent of $Z_m$ (Markov property). So $H(Z_m\mid E_m,Z_{m+1})=H(Z_m\mid X_{\tau^{(m)}+1})$ with $(Z_m,X_{\tau^{(m)}+1})\sim\pi_A(a)K(a,y)$, and the chain rule with (b) gives the formula.
- (g): By the strong Markov property, $P(E_{0:M-1},Z_{1:M}\mid Z_0)=\prod_mP(E_m,Z_{m+1}\mid Z_m)$. Given the trace, the excursions are therefore independent, and $E_m$ depends only on $(Z_m,Z_{m+1})$. The conditional entropies add up to $M\,F_A$. ∎

*Recomputed* (`checks/k1_zustand.py`):
- All 390 and 32,550 pairs, respectively, of kernel ({0, ½, 1}, n = 3, 4) and window: $H(Z_0\mid Z_1)=h(T_A)$ everywhere.
- Lossless exactly for the permutation kernels: 12 and 84 pairs, respectively (2 and 6 cycles times all windows).
- Independently of G 3.1: where the graph induced by B is acyclic (168 and 13,002 pairs, respectively), all return words were enumerated literally. $H(Z_0,E_0\mid Z_1)=h(K)/\pi(A)$ without discrepancy.
- *[after verification, B3]* (e)–(g) on 4 states (`checks/k7_nachpruefung.py`), among the 32,466 windows with h(K) > 0: $F_A=0$ in 4692, $h(T_A)=0$ in 10,284, $H(E_m\mid Z_{m+1})=0$ in 1092. Formula (f) agrees with the literal enumeration on all 12,918 windows with acyclic B and h(K) > 0.
- Examples, with the columns named after the target *[after verification, B3]*:

| Kernel, window | h(K) | π(A) | path since last visit h(K)/π(A) | last visit h(T_A) | environment H(E_m\|Z_{m+1}) | excursion with known previous state F_A |
|---|---|---|---|---|---|---|
| 14 December: a → b → c, c → {a, c}; A = {c, a} | 0.5 | 3/4 | 2/3 | 2/3 | 2/3 | 0 |
| 14 December, A = {c} | 0.5 | 1/2 | 1 | 0 | 1 | 1 |
| two paths a → b₁ → a′, a → b₂ → a′; a′ → {a, a′}; A = {a, a′} | 0.75 | 3/4 | 1 (enumerated: 1) | 2/3 | 1 | 1/3 |
| a₁ → {a₁, a₂}, a₂ → b → a₃ → a₁; A = {a₁, a₂, a₃} | 0.4 | 4/5 | 0.5 | 0.5 | 0 | 0 |
| 4-cycle, A = {a₁, a₂} (open) | 0 | 1/2 | 0 | 0 | 0 | 0 |

The two new rows come from the verification report and are recomputed.

*Interpretation.* *[after verification, B3]* Simultaneous parts lose on the present, by the fiber. Alternating ones never lose on the present, only on the past, and how much depends on the target:
- For the path since the last visit, read from a state, the thesis holds exactly when the world generates randomness (h(K) > 0).
- For the last visit alone, it holds exactly when $h(T_A)>0$.
- For the world path, read from the sequence of visits, it holds exactly when $F_A>0$.

The parallel literature check found no source on windows. It considers the thesis false for windows in the case $F_A=0$ if one takes the sequence of visits as the image, and proposes to state it in terms of what the part carries in a state *(Lit.)*. Both statements are correct, for different images: (g) confirms that of the literature check; (b) and (c) hold for an image in a state. In its state, a window carries only $Z_{m+1}$, not the pair $(Z_m,Z_{m+1})$.

---

## 3. Predictive images

### Theorem 3.1 (sufficient predictive image of the whole)
*Status:* proved. Known in substance: a factor is sufficient exactly when it determines the causal states (Shalizi and Crutchfield 2001); for a Markov chain, these are the classes of equal rows. Recomputed.

For a factor S the following are equivalent:
- (i) $I(X_{t+1:\infty};X_t\mid Y_t)=0$ under π: S's state is sufficient for the whole future of the whole.
- (ii) $L(S)=I(X_1;X_0\mid Y_0)=0$.
- (iii) $K(\omega,\cdot)=K(\omega',\cdot)$ whenever σ(ω) = σ(ω′): the fiber partition is finer than the row partition $\mathcal C(K)$, the causal states of the whole.
- (iv) q(S) = 1. If q is not defined, K has rank 1, and (i)–(iii) hold for every σ.

Then S is sealed. Y is an autonomous Markov chain for every initial distribution, and the whole is driven by Y: $P(X_{t+1}\in\cdot\mid X_{0:t})=K(\omega_{Y_t},\cdot)$ for an arbitrary $\omega_{Y_t}\in F_{Y_t}$. The determining predictive image remains impossible by 2.1.

*Proof.*
- (i)⇔(ii): Markov property, $I(X_{t+2:\infty};X_t\mid X_{t+1},Y_t)=0$, and chain rule.
- (ii)⇔(iii): Because π > 0, (ii) means: $K(\omega,\cdot)=P(X_1\in\cdot\mid Y_0=\sigma(\omega))$ for all ω. The right-hand side is the π-weighted average of the rows of the fiber. All rows of a fiber are equal to their average exactly when they are equal to each other.
- (ii)⇔(iv): $I(X_1;X_0)=I(X_1;Y_0)+I(X_1;X_0\mid Y_0)$.
- Sealing: $K(\omega,F_{s'})$ is a function of the row $K(\omega,\cdot)$, hence constant on the fibers (G 1.1). The rest follows from (iii) and G 1.1, addendum. ∎

*Recomputed* (`checks/k2_vorhersage.py` → `checks/out_k2_vorhersage.txt`): 195 and 30,225 pairs, respectively.
- (ii) (exact independence test), (iii) and (iv) agree everywhere; (iii) holds in 21 and 861 pairs, respectively, and always implies sealing.
- $I(X_{1:2};X_0\mid Y_0)=I(X_1;X_0\mid Y_0)$ everywhere.

### Theorem 3.2 (generically impossible)
*Status:* proved; recomputed.

- (a) For a fixed proper σ, the set of kernels with 3.1(iii) is given by linear equations. It is closed in 𝒦, nowhere dense and a null set.
- (b) For n ≥ 3 *[after verification, B10]*: a proper part with a sufficient predictive image of the whole exists exactly when K has two equal rows. For n = 2 there is no proper factor. For kernels with pairwise distinct rows, an open dense set of full measure, no proper part holds such an image.
- (c) In particular never in deterministic irreducible dynamics, a single cycle.

*Proof.*
- (a) For a pair ω ≠ ω′ of the same fiber, $K(\omega,\cdot)=K(\omega',\cdot)$ are n − 1 independent linear equations. Their solution set in the product of the simplices is a closed null set with empty interior.
- (b) ⇒: A fiber of a proper σ contains two states, by (iii) with equal rows. ⇐: Combine exactly two states with equal rows into one fiber; because n ≥ 3, |Σ| ≥ 2 remains *[after verification, B10]*.
- (c) Permutation matrices have pairwise distinct rows. ∎

*Recomputed* (`checks/k2_vorhersage.py`): for none of the 2 and 6 permutation kernels, respectively, does a proper factor satisfy (iii). In the class {0, ½, 1}, 21 of 65 and 795 of 2325 kernels, respectively, have two equal rows; this class is not generic.

### Theorem 3.3 (decomposition of the predictive loss; self-inclusion forces deafness)
*Status:* proved (chain rule; rewriting); examples recomputed.

Under π,

$$
L(S)=I(X_1;X_0\mid Y_0)=\underbrace{I(Y_1;X_0\mid Y_0)}_{Z(S)=(1-e)\,I(Y_1;X_0)}+\underbrace{I(X_1;X_0\mid Y_0,Y_1)}_{R(S)}.
$$

- (a) **Self-image loss = inflow.** What S's present knows less about S's next state than the present of the whole does is exactly what S receives from the environment in this step.
- (b) **Self-inclusion forces deafness.** The predictive image of the whole is lossy by at least the inflow. L(S) = 0 implies Z(S) = 0, hence sealing (G 1.1).
- (c) **Without the self it is different.** In product form, $I(E_1;X_0\mid Y_0)=0$ can hold although S is open. Example **noisy swap**: $y'=e\oplus n_1$, $e'=y\oplus n_2$ with $n_i\sim{\rm Bern}(1/10)$. S predicts the environment as well as the whole does, but is open: e = 0, Z = 0.53100 bit = L, q = 1/2. Among all 2325 {0, ½, 1} kernels on {0,1}², $I(E_1;X_0\mid Y_0)=0$ holds for 250, 226 of them with open S.
- (d) **The self-image in the narrow sense is clause 2.** If one measures the quality of the image of $Y_{t+1}$ like q, one obtains $I(Y_1;Y_0)/I(Y_1;X_0)=e(S)$; over n steps $e_n(S)$. Clause 4, restricted to one's own future, is the self-share. This is a renaming.

*Proof.* $Y_1$ is a function of $X_1$; chain rule. (b): L ≥ Z ≥ 0, and Z = 0 means sealing (G 1.1(c)). ∎

*[after verification, B2]* **Only for simultaneous parts.** 3.1 and 3.3, in particular "loss ≥ inflow", hold for factors. For windows they have no counterpart: at a visit, the predictive image is always sufficient, also for open windows (2.4(a)). For their look-back, 2.4 holds, depending on the target. Among the 6972 open windows on 4 states, 60 have a loss of the image of the path since the last visit, h(K)/π(A), that is smaller than their inflow $p_{\rm out}\Delta(A)$, and 12 of them a lossless one (count by the verifier, recomputed in `checks/k7_nachpruefung.py`).

### Theorem 3.4 (perceiving presupposes not knowing)
*Status:* proved (rewritings); recomputed.

$$
Z(S)\;\le\;L(S)\;\le\;H(X\mid Y).
$$

- Equality on the left exactly when R(S) = 0, that is, when $X_1$ and $X_0$ are independent given $(Y_0,Y_1)$.
- Equality on the right exactly when $X_0$ is almost surely a function of $(X_1,Y_0)$.
- **Consequence:** If $I(Y_1;X_0)>0$, then $e(S)\ge1-H(X\mid Y)/I(Y_1;X_0)$. *[after verification, B1]* This is a relative bound: if the loss of the state image is small compared with what the world state says about S's next state, then e is close to 1 under π, whether or not S hears. The rule of thumb "a good state image forces a high self-share" does not follow from this and is false; under π it holds in neither direction.

*Proof.* $Z\le L$ by 3.3. $L=H(X_0\mid Y_0)-H(X_0\mid X_1,Y_0)\le H(X\mid Y)$, with equality exactly when $H(X_0\mid X_1,Y_0)=0$. Consequence: $(1-e)\,I(Y_1;X_0)=Z\le H(X\mid Y)$. ∎

*Recomputed* (`checks/k2_vorhersage.py`): 195 and 30,225 pairs, respectively.
- The chain is never violated. Equality on the left in 99 and 11,253 cases, respectively, on the right in 66 and 8268, in each case exactly under the stated condition (exact).
- The bound for e is never violated.
- Thermometer: $Z=L=H(X\mid Y)=h(\varepsilon)$ and $e=q=1-h(\varepsilon)$, equality everywhere (table in 4.4).
- *[after verification, B1]* **Counterexample to the rule of thumb** (by the verifier; recomputed in `checks/k7_nachpruefung.py`):
  - On {0,1}², let N = y ⊕ e and c ~ Bern(½ + δ(2N − 1)) with δ = 2/5. With fresh n ~ Bern(η), (y′, e′) = (c, c ⊕ n).
  - Then $N_t=n_{t-1}$ is fresh noise, independent of $Y_t$, so H(X|Y) = h(η). $Y_{t+1}$ depends only on $N_t$, so $I(Y_1;Y_0)=0$ exactly and e = 0.
  - At η = 1/1000, H(X|Y) = 0.011408 bit, as good a state image as for the thermometer with ε = 1/1000. Nonetheless e = q = 0, the inflow is 0.0025308 bit > 0, and the bound $1-H(X\mid Y)/I(Y_1;X_0)=-3.5075$ says nothing.

### Theorem 3.5 (author case: the opposite pole in the setting)
*Status:* example; recomputed.

Theorem 3.1 can be satisfied with a nontrivial environment: $y'=y\oplus{\rm Bern}(1/4)$, $e'=y$.
- q = e = 1, S sealed, $L=Z=0$.
- $H(X\mid Y)=h(1/4)=0.81128$ bit: S knows the future of the whole as well as the whole does, but not its present. The present of the environment is S's own past, and S has forgotten it.
- $H(Y_{t-1}\mid E_t)=0$: the environment holds a lossless state image of S's past, and it is open; it hears S.

In general (3.1): lossless predictive images of the whole exist exactly when everything about the whole that counts for the future lies in S. The environment is then output of the part or fresh noise, not memory. In this form, von Neumann's constructor and quines occur in this setting (6.4).

---

## 4. Image under intervention

### Theorem 4.1 (deaf means imageless under intervention)
*Status:* proved (rewriting of G 1.1 and G 6.1); recomputed.

For a factor S the following are equivalent:
- (a) S is sealed.
- (b) For all k ≥ 1, every reading β and all ω, ω′ of one fiber, $\beta(Y_k)$ has the same law under $P_\omega$ and $P_{\omega'}$. S carries no image for S in the sense of Definition 4, at any offset.
- (c) $W_k^\rho=0$ for all k and every reference ρ.
- (d) $W_1^\rho=0$ for one reference with full support, for instance Z(S) = 0.

Likewise for the past: under $do(X_{t-k}=\omega)$, the law of $Y_t$ depends only on σ(ω). For windows: A carries an image of the environment under intervention exactly when Δ(A) > 0 (G 2.4).

*Proof.* (a)⇒(b): By G 1.1, the law of $(Y_1,Y_2,\dots)$ under $P_\omega$ depends only on σ(ω); $\beta(Y_k)$ is a function of it. (b)⇒(c): The conditional distribution of $Y_{t+1:\infty}$ given $X_t$ depends only on $Y_t$, under every reference. (c)⇒(d) is clear. (d)⇒(a): With full support on the fibers, $W_1^\rho=0$ means that $K(\omega,F_{s'})$ is constant on each fiber. ∎

*Recomputed* (`checks/k3_eingriff.py` → `checks/out_k3_eingriff.txt`): 30,225 pairs. Sealed ⇔ equal laws of $(Y_1,Y_2,Y_3)$ on each fiber ⇔ Z = 0, without discrepancy; 2457 are sealed.

This answers the question whether a sealed part carries, under intervention, an image of something outside itself: no, and the converse holds as well. Theorem 4.1 is Theorem 8 of the note in the language of images.

### Theorem 4.2 (images for S are images of the past)
*Status:* proved (trivial).

No image of the present is one for S: under $do(X_t=\omega)$, $Y_t=\sigma(\omega)$ is fixed, and so is every reading $\beta(Y_t)$. An image of the present environment that follows its changes is therefore always composite: it consists of an image for S of an earlier environment (offset ≥ 1) and its propagation by the law. Perceiving takes time.

### Theorem 4.3 (origin of stationary correlation)
*Status:* proved; recomputed. The case of shared noise is known (no-signaling coupling, G 5.3). The dichotomy appears in the parallel literature check as its own classification, there without proof; as a building block it names the term of simultaneous dependence in Rosas et al. 2020 *(Lit.)* *[after verification, B8]*.

Let Ω = Σ × Σ_E be in product form and S sealed. If $I(Y_t;E_t)>0$ under π, then at least one of the following holds:
- (i) E is not sealed: the environment hears S.
- (ii) E is sealed, but K is not the product of its marginal kernels $K_S\otimes K_E$: part and environment have shared randomness in the same step.

In both cases the correlation is not an image for S (4.1). In case (i) it can be an image for E; shared randomness can contribute even then *[after verification, B5]*. The theorem states only the either-or, not where the correlation comes from. In case (ii) it is one for neither of the two (G 5.5).

Both cases occur, and the correlation can be large:
- (i) $y'=y\oplus{\rm Bern}(d)$, $e'=y$: $I(Y;E)=1-h(d)\to1=H(Y)$ for d → 0. Values 0.18872, 0.53100, 0.91921, 0.98859 at d = 1/4, 1/10, 1/100, 1/1000. The inflow to S is 0, that to E is h(d).
- (ii) The PR kernel from G 5.3 (16 states): both parts sealed, not a product, $I(S_1;S_2)=0.32040$ bit.
- *[after verification, B5]* Both at once (the verifier's example, recomputed in `checks/k7_nachpruefung.py`):
  - In the two-bit kernel of the literature check, with probability ¼ both bits are set to the same fresh coin, with ¼ to two independent ones; otherwise they stay.
  - In addition, with probability r = 1/10 there is a step Y′ = Y, E′ = 1 − Y. S stays sealed, E is open, hence case (i).
  - The correlation is positive, P(Y = E) = 5/8 and I(Y;E) = 0.045566 bit. But it comes from the shared randomness: the listening reduces it; without it, P(Y = E) = 3/4 and I(Y;E) = 0.18872 bit.

*Proof.* If E is sealed and $K=K_S\otimes K_E$, then $K_S$ and $K_E$, as images of an irreducible chain, are irreducible and have stationary distributions $\pi_S,\pi_E$. Then $\pi_S\otimes\pi_E$ is stationary for K. π is unique, so $\pi=\pi_S\otimes\pi_E$ and $I(Y;E)=0$. ∎

*Recomputed* (`checks/k3_eingriff.py`): all 2325 {0, ½, 1} kernels on {0,1}², both assignments of roles (4650 cases).
- S sealed in 530 cases, 276 of them correlated: case (i) 268, case (ii) 8, sealed with product kernel and correlated 0.
- In all cases (i), the inflow to E under π is positive.

*What role correlations from the past play.* Under π, correlation is symmetric; the image under intervention is directed. An aperiodic irreducible chain forgets its beginning (known); under π there is only continually generated correlation. Between a deaf part and its environment, it is produced anew in every step, by the environment listening or by shared noise. A correlation from a non-stationary beginning is likewise not an image for S for a deaf part. For aperiodic K it passes into the stationary one.

### Theorem 4.4 (thermometer: the self-share under π is not autonomy)
*Status:* proved; recomputed. Refutes the reading "e(S) close to 1 means: S's future depends mainly on S". Related in content to the difference between interventional information flow and transfer entropy (Ay and Polani 2008). *[after verification, B8]* Known in substance: under π, e is informational closure in the sense of Bertschinger et al. 2008, and, as Krakauer et al. 2020 point out, such closure does not require causal independence *(Lit.)*. New are only the bound from 3.4 and the computed thermometer with distance ≥ ½.

Thermometer $K_\varepsilon$ ($y'=e$, $e'=e\oplus{\rm Bern}(\varepsilon)$, 0 < ε < 1):
- (a) S is open for every ε. Every sealed kernel K′ deviates from $K_\varepsilon$ in at least one row by at least ½ in variation distance.
- (b) $e(S)=q(S)=1-h(\varepsilon)$ and $Z(S)=L(S)=H(X\mid Y)=h(\varepsilon)$. For ε → 0, e(S) → 1.
- (c) With the product reference: $e_\perp(S)=0$, inflow 1 bit.
- (d) In general, in product form, $e_\perp=1$ ⇔ S sealed ⇔ e = 1, where e and $e_\perp$ are defined *[after verification, B10]*. A sealed part with $I(Y_1;X_0)=0$ has neither e nor $e_\perp$ (G 1.1). The numerical values deviate from each other in both directions.

*Proof.*
- (a) Fibers $F_y=\lbrace(y,0),(y,1)\rbrace$. Because $y'=e$, $K_\varepsilon((y,0),F_1)=0$ and $K_\varepsilon((y,1),F_1)=1$. Sealed means $K'((y,0),F_1)=K'((y,1),F_1)=c$. From $|c|+|1-c|\ge1$ follows a deviation ≥ ½ in one of the two rows, and the variation distance of the rows is at least as large.
- (b) With π from 2.3: $Y_1=E_0$, so $I(Y_1;X_0)=H(E)=1$ and $I(Y_1;Y_0)=I(E_0;E_{-1})=1-h(\varepsilon)$. $Z=(1-e)\cdot1=h(\varepsilon)=H(X\mid Y)$, so by 3.4 also L = h(ε). $I(X_1;X_0)=H(X)-h(K)=(1+h(\varepsilon))-h(\varepsilon)=1$ and $I(X_1;Y_0)=I(E_0;E_{-1})=1-h(\varepsilon)$.
- (c) Under ⊥, $Y_0$ is independent of $E_0$ and $Y_1=E_0$: $I_\perp(Y_1;Y_0)=0$, $I_\perp(Y_1;X_0)=1$.
- (d) $e_\perp=1$ means $I_\perp(Y_1;E_0\mid Y_0)=0$. Because the product reference has full support, this means: $K((y,e),\lbrace Y_1=\cdot\rbrace)$ does not depend on e, hence sealing. ∎

*Recomputed* (`checks/k3_eingriff.py`, `checks/k6_produktreferenz.py`):

| ε | 1/2 | 1/4 | 1/10 | 1/100 | 1/1000 |
|---|---|---|---|---|---|
| e(S) under π | 0 | 0.18872 | 0.53100 | 0.91921 | 0.98859 |
| e⊥(S) | 0 | 0 | 0 | 0 | 0 |
| inflow under π | 1 | 0.81128 | 0.46900 | 0.080793 | 0.011408 |
| inflow with product reference | 1 | 1 | 1 | 1 | 1 |

(d) on all 2325 kernels on {0,1}², both roles: in 4390 cases both quantities are defined. $e_\perp=1$ ⇔ sealed ⇔ e = 1 without exception. $e_\perp>e$ in 1468, $e_\perp<e$ in 1928 and equality in 994 cases; largest deviation 0.34038.

*Consequences.*
- Under π, e(S) can identify as a "who" a part that is merely well informed. The draft of 11 December justifies clause 2 precisely by saying that otherwise every thermometer would be a subject. Whoever wants to exclude the thermometer with clause 2 needs a structural reference. $e_\perp$ achieves this here, but presupposes product form and a choice.
- G 7.1 remains correct: e is continuous on 𝒦. For ε → 0, the family $K_\varepsilon$ runs out of 𝒦, toward the reducible kernel with $e'=e$, on whose closed classes E = Y holds.
- For the boundary criterion nothing changes: G 7.2 distinguishes only e = 1, and that is independent of the reference.

*[after verification, B4]* **What this means for clause 2.** The degree e under π does not carry the justification of the draft: a thermometer in a slow world gets a degree arbitrarily close to 1. There are two ways out; both are decisions:
1. Measure clause 2 with an independent reference, for instance $e_\perp$ or the uniform distribution of the automata part. Then the thermometer gets 0.
2. Read clause 2 as "S's future is predictable mainly from S's own state" and drop the justification with the thermometer.

This does not make $e_\perp$ the right reference. It needs product form and a choice of marginals, and another product reference gives other values: rule 164 has e = 0.953 under π, $e_\perp=0.859$ and with the uniform distribution $e_u=0.597$ (n = 12, m = 4, ε = 0.01; verifier, not recomputed by me).

*[after verification, B4]* **What this means for the note**, which defines e under π:
1. Theorem 1 (sealed ⇔ e = 1, where defined), Theorem 8 and the structural part of Theorem 9 remain correct. The boundary criterion, that is, lumpability, door, no-signaling and walls, depends on no reference.
2. Theorem 9 becomes sharper: a self-share close to 1 does not mean that the kernel lies close to sealing. The coupling table of the note shows e → 1 while the kernel approaches a sealed one. The thermometer shows e → 1 at a distance of at least ½; according to a linear program of the verifier, ½ is attained. The phrases "Clause 2 becomes a degree" and "Their self-dependence is a degree" should say what e is a degree of: of predictability from oneself under π.
3. The remark in G Def. 2 that for the factor the observational and the interventional version coincide, "as long as one conditions on the full present world state", is correct as an identity: the inflow under π is an average over interventions with π-weights. It hides, however, that these weights are a stipulation and determine the value; only the zero case is independent of the reference. For the thermometer, the inflow with π-weights is h(ε) → 0, with the product reference 1 bit. For windows, the note already uses an independent reference, because in e(A), X ~ π_B is independent of $Z_0$. For factors it does not. The note should disclose or resolve this asymmetry; so far its section "Open" names the reference only for windows.
4. The numbers in Theorem 9 of the note depend on π. In the coupling table little changes: at c = 1, $e_\perp=0.7519$ against 0.7834 under π (verifier, `../verification/theory_code/out_p3_eingriff.txt`). The statistics on the maximum criterion (934 of 1000, 300 of 300) have not been recomputed with any other reference.

What it does not mean: no theorem of the note is refuted. The thermometer does not become a subject, because the note sets no threshold. For windows nothing changes.

*[after verification, B7]* **Comparison with the automata part** ([`../automata/report.md`](../automata/report.md); the numbers in this paragraph come from the verifier, not recomputed by me):
- Under π, e there is mostly higher than under uniform intervention u: for 67 of the 80 classes with defined e (n = 12, m = 4, ε = 0.01). For 7 classes it is the other way round (rules 18, 34, 38, 110, 126, 146, 154). The thermometer effect mainly concerns the freezing rules.
- u is not ⊥: u inserts the uniform distribution, ⊥ the marginals of π. Rule 76 has e = 0.992, $e_\perp=0.964$ and $e_u=0.859$.

### Theorem 4.5 (perspective as an image)
*Status:* proved (from G Def. 1 and G 7.2(b)); examples recomputed.

- (a) $\Pi_S$ is the partition of Ω by the law of $(Y_0,Y_1,\dots)$ under $P_\omega$. $\Pi_S$ is the partition into single points exactly when $\omega\mapsto P_\omega(Y_{0:\infty}\in\cdot)$ is injective. Then the law of one's own future is a lossless image of the present of the whole, in which S occurs.
- (b) For proper σ this holds outside the null set N from G 7.2(b), hence generically. For sealed parts it never holds, because then $\Pi_S=\mathcal P_\sigma$.
- (c) This image is not held: in no state (2.1), and in general not in the realized future either. $H(X_0\mid Y_{0:\infty})\ge H(X_0\mid Y_0,X_1)$ holds, and this can be positive.

*Proof.* (a), (b): definition and G 7.2(b). (c): $H(X_0\mid Y_{0:\infty})\ge H(X_0\mid Y_{0:\infty},X_1)=H(X_0\mid Y_0,X_1)$, because $Y_1$ is a function of $X_1$ and $Y_{2:\infty}$ is independent of $(X_0,Y_0)$ given $X_1$. ∎

*Examples* (`checks/k3_eingriff.py`): **noisy thermometer** $y'=e\oplus{\rm Bern}(\eta)$, $e'=e\oplus{\rm Bern}(\varepsilon)$, in all cases $\Pi_S$ discrete.

| η, ε | H(X₀\|Y₀) | H(X₀\|Y_{0:1}) | H(X₀\|Y_{0:2}) | H(X₀\|Y_{0:4}) | H(X₀\|Y_{0:10}) | bound H(X₀\|Y₀,X₁) |
|---|---|---|---|---|---|---|
| 0, 1/10 | 0.46900 | 0 | 0 | 0 | 0 | 0 |
| 1/10, 1/10 | 0.68008 | 0.34744 | 0.25283 | 0.23285 | 0.23206 | 0.18657 |
| 1/4, 1/100 | 0.81911 | 0.67413 | 0.56326 | 0.41517 | 0.25734 | 0.065591 |

In the first case the trajectory is a lossless image of $X_0$; no state holds it. In the other two, the trajectory too remains lossy.

*Interpretation.* In the sense of clause 3, a generic open part distinguishes the whole world, but only as the law of its future. The thesis must read "hold" as "carry in a state"; this is how it is checked here.

---

## 5. Trade-off: self-dependence versus world image

**Example world: shift register.** S = $(s_1,\dots,s_m)$ reads a circulating register E = $(e_1,\dots,e_{m'})$: per step, $s_1'=e_1$ and $s_i'=s_{i-1}$. E rotates by one cell; the bit $e_1$ just read moves to cell m′ and on the way is replaced, with probability ε, by a fresh uniform bit. For 0 < ε ≤ 1 the chain is irreducible and aperiodic.

*Values under π* (proved; recomputed for m = 1, 2):
- Under π, the register cells are independent and uniform. S's bits are the values, found on reading, of the cells that now stand at positions m′ − m + 1 to m′; each of these cells has flipped since then with probability ε/2.
- For m′ ≥ m + 1, the next cell to be read is independent of $Y_0$. So $I(Y_1;X_0)=m$, $I(Y_1;Y_0)=m-1$, $e=(m-1)/m$ and Z = 1 bit.
- For m′ ≥ 2m and k ≤ m, $Y_k$ contains cells 1 to k of $E_0$, all independent of $Y_0$. So $W_k=I(Y_k;X_0\mid Y_0)=I(Y_{1:k};X_0\mid Y_0)=k$.
- Check: for m = 2, m′ = 4, this description gives $H(X\mid Y)=2+2h(\varepsilon/2)$; computed are 3.62256 bit at ε = 1/2 and 2.57279 bit at ε = 1/10, both equal to the formula.
- Under the product reference, likewise $e_\perp=(m-1)/m$.

### Theorem 5.1 (per step)
*Status:* rewriting; sharp. The underlying budget identity (storage + transfer + noise) is known; the literature check did not find the form with e *(Lit.)*.

$$
Z(S)=(1-e)\,I(Y_1;X_0)\;\le\;(1-e)\,H(Y)\;\le\;(1-e)\log_2|\Sigma|,\qquad e\,I(Y_1;X_0)\le e\log_2|\Sigma|.
$$

Sharp: in the shift register, $Z=1=(1-e)\,m$. Recomputed (`checks/k4_zielkonflikt.py`): m = 1, m′ = 2 gives e = 0 and Z = 1; m = 2, m′ = 4 gives e = 1/2 and Z = 1, each for ε = 1/2 and 1/10.

### Theorem 5.2 (capacity)
*Status:* rewriting (= 2.2); sharp.

$I(Y_k;Y_0)+W_k\le H(Y)$, hence world image ≤ self-forgetting. In the shift register (m = 2, m′ = 4), equality holds: at k = 1 it is 1 bit of self-memory plus 1 bit of world, at k = 2 it is 0 plus 2, each time H(Y) = 2.

### Theorem 5.3 (over time)
*Status:* proved (Markov property, stationarity, conditioning reduces entropy); sharp; recomputed.

Under π, for k ≥ 1,

$$
W_k=I(Y_k;X_0\mid Y_0)\;\le\;I(Y_{1:k};X_0\mid Y_0)\;\le\;\sum_{j=1}^kI(Y_j;X_{j-1}\mid Y_{0:j-1})\;\le\;k\,Z(S)\;\le\;k\,(1-e)\log_2|\Sigma|.
$$

The sum in the middle is the directed information from X to Y given $Y_0$, in Markov form (Massey 1990). Together with 5.2 and 2.1:

$$
W_k\;\le\;\min\lbrace\,k\,Z(S),\;H(Y)-I(Y_k;Y_0),\;H(X\mid Y)\,\rbrace.
$$

Without stationarity, the same chain holds with the sum of the actual inflows $\sum_jI(Y_j;X_{j-1}\mid Y_{j-1})$ on the right.

*Proof.*
- First inequality: chain rule.
- Chain rule: $I(Y_{1:k};X_0\mid Y_0)=\sum_jI(Y_j;X_0\mid Y_{0:j-1})$, and each summand is $\le I(Y_j;X_{0:j-1}\mid Y_{0:j-1})$.
- Because $Y_{0:j-1}$ is a function of $X_{0:j-1}$ and $Y_j$ is independent of $X_{0:j-2}$ given $X_{j-1}$, $I(Y_j;X_{0:j-1}\mid Y_{0:j-1})=H(Y_j\mid Y_{0:j-1})-H(Y_j\mid X_{j-1})=I(Y_j;X_{j-1}\mid Y_{0:j-1})$.
- Conditioning reduces entropy: $H(Y_j\mid Y_{0:j-1})\le H(Y_j\mid Y_{j-1})$. So the summand is $\le I(Y_j;X_{j-1}\mid Y_{j-1})$, and under π this equals Z(S). ∎

*Recomputed* (`checks/k4_zielkonflikt.py` → `checks/out_k4_zielkonflikt.txt`):
- All 195 and 30,225 pairs, respectively, k = 1 to 4 (780 and 120,900 checks): no violation of any of the inequalities; likewise $I(Y_k;Y_0)+W_k\le H(Y)$ and $W_k\le H(Y_0\mid Y_k)$.
- *[after verification, B6]* For k ≥ 2, the intermediate term $I(Y_{1:k};X_0\mid Y_0)$ attains the value $k\,Z$ in 48 pairs (n = 4). $W_k=k\,Z$ for k ≥ 2 occurs in no pair in the class {0, ½, 1} on 3 and 4 states (`checks/k7_nachpruefung.py`, as with the verifier). The sharpness of $W_k\le k\,Z$ is shown by the shift register alone.
- Shift register m = 2, m′ = 4:

| k | W_k | I(Y_{1:k};X₀\|Y₀) | directed inf. | k·Z | I(Y_k;Y₀) | H(Y₀\|Y_k) |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 2 | 0 | 2 |
| 3 | 1 + h(ε/2) | 2 + h(ε/2) | 2 + h(ε/2) | 3 | 1 − h(ε/2) | 1 + h(ε/2) |

At k = 3 the bound kZ is no longer reached: the capacity limits it to $W_k\le H(Y)=2$, and S already knew the third cell read, up to a flip with probability ε/2. h(ε/2) = 0.81128 for ε = 1/2 and 0.28640 for ε = 1/10.

### Theorem 5.4 (window)
*Status:* proved (from G 2.4 and the strong Markov property); recomputed.

Per own step under $P^{do}$,

$$
I^{do}(Z_1;X\mid Z_0,N_0)=p_{\rm out}\,\Delta(A)=(1-e(A))\,I^{do}(Z_1;Z_0,N_0,X)\;\le\;(1-e(A))\log_2|A|,
$$

and $\Delta(A)\le C_h(A)\le C_{\rm door}(A)\le\log_2\min(|A|,|B|)$.
- (a) **Everything is in the re-entry.** $I^{do}(Z_{1:\infty};X\mid Z_0,N_0)=I^{do}(Z_1;X\mid Z_0,N_0)$.
- (b) **Fresh interventions add up.** If at every exit a new state is inserted independently, each $X^{(j)}\sim\pi_B$, then the first m own steps carry about the inserted states exactly Δ(A) times the expected number of exits. *[after verification, B11]* What is meant is $I(Z_{1:m},N_{0:m-1};X^{(0:m-1)}\mid Z_0)$: the exit indicators count as one's own, as in e(A), and the $X^{(j)}$ are drawn independently of the indicators, that is, not encoded as ⊥ when $N_j=0$; otherwise X would reveal the indicator. Without the indicators the value is smaller, on 4 states in 4848 windows, by up to 0.415 bit (verifier).
- (c) **Self-image loss = inflow**, as in 3.3(a): $p_{\rm out}\Delta(A)$ is exactly what one's own state together with the exit decision knows less about the next state.
- (d) The image of the inserted environment is lossless exactly when the supports of the $h_x$ (x ∈ B) are pairwise disjoint; then $\Delta(A)=H(\pi_B)$.

*Proof.*
- The first equation is G 2.4(b), the second the chain rule with the definition of e(A). The capacity bound is G 2.4(a) together with the bound by the alphabet sizes.
- (a) After the re-entry, the trace runs on with $T_A$ from $Z_1$, independently of $(X,Z_0,N_0)$ given $Z_1$.
- (b) Chain rule over the steps, with $(N_j,Z_{j+1})$ as the contribution of the j-th step. $N_j$ depends only on $Z_j$. $Z_{j+1}$ depends only on $(Z_j,N_j,X^{(j)})$, and $X^{(j)}$ is independent of everything earlier. So the j-th summand is $P(N_j=1)\,I(h_X;X)=P(N_j=1)\,\Delta(A)$.
- (d) With full support of $\pi_B$, X is a function of $Z_1$ exactly when the supports are disjoint. ∎

*Recomputed* (`checks/k4_zielkonflikt.py`):
- All 390 and 32,550 pairs, respectively: identities and bounds without exception. Δ > 0 in 6972 pairs (n = 4). e(A) is undefined in 204 and 9642 pairs, respectively, because there is no self-dependence.
- **4-cycle** a₁ → b₁ → a₂ → b₂ → a₁, A = {a₁, a₂}: Δ = 1, $p_{\rm out}=1$, inflow 1 bit, e(A) = 0. Under intervention, $H(X\mid Z_0,N_0,Z_1)=0$: the open window reads the inserted environment state losslessly. With h(K) = 0, by 2.4(b, c) it also holds a lossless image with the target path since the last visit *[after verification, B3]*.
- Under intervention it thereby loses its own previous state, because the intervention overwrites the external memory: the environment carried where A went out (G 2.3).

### Theorem 5.5 (where the rule of thumb holds and where it does not)
*Status:* bounds sharp (recomputed); the strong form refuted.

- (a) The bounds 5.1, 5.2 and 5.3 are attained in the shift register.
- (b) "The more a part is a 'who', the less world it can represent" holds as a **rate bound**: at most $(1-e)\log_2|\Sigma|$ per step, at most k times that over k steps. Per step this is only a rewriting of the definition of e (5.1). Over time it is a genuine, elementary inequality (5.3).
- (c) **As a statement about the image held, it is false.**
  - Shift register: $e=e_\perp=(m-1)/m$, and after m steps $W_m=m$ bit $=\log_2|\Sigma|$. The whole capacity is world. Recomputed for m = 2: e = e⊥ = 1/2 and $W_2=2$, under π as under the product reference (`checks/k6_produktreferenz.py`).
  - Thermometer: e → 1 with a loss of the state image of h(ε) → 0 (4.4).
- (d) *[after verification, B1]* **Under π it holds in neither direction.** There is only the relative bound $e\ge1-H(X\mid Y)/I(Y_1;X_0)$ (3.4). For the thermometer, the good image forces e close to 1; in the counterexample to 3.4 the image is just as good, and e = 0.
- (e) With the product reference, the two examples separate. The thermometer is a pure sensor: $e_\perp=0$, $W_1=1$, after that $W_k$ falls off (1; 0.53100; 0.31992 at ε = 1/10). The shift register collects: $W_1=1$, $W_2=2$ at m = 2.

*[after verification, B7]* For blocks of m = 4 cells, the automata part finds no world image under uniform intervention above $e_u\approx0.865$ ([`../automata/report.md`](../automata/report.md)). This does not contradict (c), and it is not a property of local blocks in general, because the kink moves with m, as the report itself says. Rule 170 is itself a local shift register. With m = 8 cells it has $e_u=7/8>0.865$ and after 8 steps 7.47 bit of world image at ε = 0.001 (verifier, from the closed formula of the report; not recomputed by me).

---

## 6. Law images: state versus description

### Theorem 6.1 (fixed law)
*Status:* proved (trivial).

If K is fixed, every law image is a constant $\beta\equiv\delta_K$. It has loss 0 for every part, also for one with a single state. It carries 0 bit, no intervention in the sense of the setting changes it, and by Definition 4 it is not an image for S. The counting bound 2.1 does not apply, because what is represented has only one value. "State versus description" means formally: the counting bound concerns random variables with full support on Ω, and the description of a fixed law is not one.

### Theorem 6.2 (no state knows its law)
*Status:* proved; recomputed. (b) is known: transition probabilities can be estimated consistently from trajectories (Billingsley 1961).

Let Θ be finite with |Θ| ≥ 2 and p(θ) > 0, each $K_\theta$ irreducible on the same Ω. θ is drawn and stays fixed; this is an intervention in the law. After that, $K_\theta$ runs stationarily.
- (a) $H(\theta\mid X_t)>0$ for every t: no state determines the law, not even that of the whole. All the more so for every part: $H(\theta\mid Y_t)\ge H(\theta\mid X_t)$ and $I(\theta;Y_t)\le\log_2|\Sigma|$.
- (b) Trajectories determine it: $I(\theta;X_{0:T})$ grows in T. If the $K_\theta$ are pairwise distinct, $I(\theta;X_{0:T})\to H(\theta)$.

*Proof.* (a) $P(\theta\mid X_t=x)\propto p(\theta)\,\pi_\theta(x)>0$ for all θ. (b) Monotonicity: more data. By the ergodic theorem, the empirical pair frequencies converge almost surely to $\pi_\theta(x)K_\theta(x,y)$, and these determine $K_\theta$. So θ is almost surely a function of the whole trajectory, and martingale convergence gives $H(\theta\mid X_{0:T})\to0$. ∎

*Recomputed* (`checks/k5_gesetz.py` → `checks/out_k5_gesetz.txt`), random kernels on 3 states, exact path enumeration:
- Two kernels: $H(\theta\mid X_t)=0.90611$ of 1 bit. $I(\theta;X_{0:T})$ for T = 0 to 7: 0.0939; 0.3784; 0.5815; 0.7142; 0.8101; 0.8739; 0.9174; 0.9461. A part with σ = {0,1}|{2}: 0.0731 to 0.6655.
- Three kernels: $H(\theta\mid X_t)=1.53639$ of 1.58496 bit; $I(\theta;X_{0:7})=1.18669$.

*Interpretation.* A law image that changes along under intervention in the law must be learned from the trajectory and remains lossy in every single state. The counting argument returns in weaker form, on the set of possible laws. What is lacking here is not states; the reason is that every state occurs under every law.

### Theorem 6.3 (description as a conserved quantity)
*Status:* proved (elementary); example recomputed.

- (a) In an irreducible chain, every conserved quantity, $c(X_{t+1})=c(X_t)$ almost surely, is constant. A description that is carried permanently in the state and read time-independently carries 0 bit there. For aperiodic K the chain moreover forgets every beginning, $I(X_t;X_0)\to0$ (known).
- *[after verification, B9]* The restriction "read time-independently" is necessary. In a periodic irreducible chain with period d, a clock-dependent reading, namely the cyclic class minus t mod d, permanently carries log₂ d bit. The verifier's example with d = 2, recomputed in `checks/k7_nachpruefung.py`: $I(X_t;X_0)=1.0337$; 1.0013; 1.0001 and for t = 4 to 20, to four digits, 1.0000 bit. For law images this changes nothing; for them 6.2 suffices.
- (b) In a reducible world with a conserved quantity d, with one closed class and one law $K_d$ for each value, a part holds the law losslessly exactly when σ separates the classes.

*Proof.* (a) c is constant along every transition of positive probability, and every state leads to every state. (b) Direct. ∎

*Example* (`checks/k5_gesetz.py`): Ω = {0,1} × {0,1,2}, d stays fixed, and one of two random chains runs on w. A part that carries d: $H(d\mid Y_t)=0$. A part that carries only w: $H(d\mid Y_t)=0.89048$ bit. *[after verification, B14]* The two kernels are now in `checks/out_k5_gesetz.txt`: $Q_0$ = ((4/9, 4/9, 1/9), (5/9, 0, 4/9), (1, 0, 0)) and $Q_1$ = ((0, 1/6, 5/6), (1, 0, 0), (0, 2/5, 3/5)). The verifier confirms the statement with an example of their own (0 versus 0.979 bit).

### 6.4 Placement: Kleene, von Neumann, quines, diagonal arguments
*Status:* known; only translated here.

- **The opposite pole.** Kleene's second recursion theorem (1938): for every computable transformation of programs there is a program that behaves like its transformation. Quines (name according to Hofstadter 1979) print their own text. Von Neumann's constructor (1966) uses a description twice: interpreted, in order to build, and copied uninterpreted. In all three cases the self-image is the description of a law, that is, of a program or blueprint. It is finite, and the regress "the image contains the image" is broken by a fixed point or by the double use.
- **Translation into the setting.**
  - For predictive images, the regress costs nothing: the image of $X_{t+1}$ already contains S's future images, because they are functions of $Y_{t+1}$. A lossless, self-including predictive image exists exactly when S carries the causal state of the whole (3.1). This is the author case 3.5: the environment is a print of the part, like the output of the quine and the offspring of the constructor.
  - The counting bound 2.1 applies to states, not to descriptions (6.1).
  - As a permanent self-description in the state, the opposite pole requires a conserved quantity (6.3). Irreducible chains have no nonconstant one, read time-independently *[after verification, B9]*; there it exists only as the author case or transiently. A periodic chain does carry its clock permanently, but no description of its law.
- **Diagonal arguments.** Popper 1950, Lawvere 1969, Wolpert 2008 and, according to the literature check, Aerts 2005 rule out that an image gives correct information about one's own answer if the dynamics reads the image and contradicts it. Here images are distributions, and the best image β* is always well defined. The limits of Theorems 2.1, 3.1 and 3.3 come from counting and inflow, not from a diagonal. That probabilistic fixed points escape the diagonal is known (reflective oracles, Fallenstein, Taylor and Christiano 2015 *(Lit.)*).

---

## 7. Graded measures

### Theorem 7.1 (the image quality q)
*Status:* proved; recomputed.

For a factor S, if $I(X_1;X_0)>0$:
- (a) 0 ≤ q ≤ 1; q = 1 for injective σ, q = 0 for constant σ.
- (b) q = 1 ⇔ lossless predictive image (3.1) ⇒ S sealed and e = 1, if e is defined.
- (c) q = 0 ⇔ $Y_0$ and $X_1$ are independent ⇒ $I(Y_1;Y_0)=0$: no genuine self-dependence.
- (d) **Monotonicity.** If σ is finer than σ′, then q(σ) ≥ q(σ′). A maximum criterion on q therefore always chooses the whole. q is good for measuring, not for cutting.
- (e) **Relation to e.** Apart from (b), q and e are logically independent:

| Kernel on {0,1}², S = y | e | q |
|---|---|---|
| noisy swap, p = 1/10 | 0 | 1/2 |
| two autonomous parts (y flips with 1/4, e with 1/100) | 1 | 0.17034 |
| thermometer | 1 − h(ε) | 1 − h(ε) |
| author world (3.5) | 1 | 1 |

- (f) $(1-q)\,I(X_1;X_0)=L(S)\ge Z(S)=(1-e)\,I(Y_1;X_0)$ and $L(S)\le H(X\mid Y)$ (3.4).

*Proof.* (a) Data processing, because $Y_0$ is a function of $X_0$. (b) 3.1. (c) $I(Y_1;Y_0)\le I(X_1;Y_0)=0$. (d) If σ′ = g∘σ, then $Y_0'$ is a function of $Y_0$, so $I(X_1;Y_0')\le I(X_1;Y_0)$. (e) The values are recomputed; for the two autonomous parts, $q=\frac{1-h(1/4)}{(1-h(1/4))+(1-h(1/100))}$. (f) Chain rule and 3.4. ∎

*Recomputed* (`checks/k2_vorhersage.py`):
- q = 0 exactly when $Y_0$ and $X_1$ are independent (0 and 102 cases, respectively), always with $I(Y_1;Y_0)=0$. q = 1 ⇒ e = 1 everywhere.
- Monotonicity on all nested pairs of partitions: 455 and 104,625 checks, respectively, no violation; q(single points) = 1, q(one class) = 0.

### Theorem 7.2 (continuity, exceptional set, no threshold)
*Status:* proved; recomputed.

- (a) q is continuous on $\mathcal K^+=\lbrace K\in\mathcal K:K\text{ not of rank 1}\rbrace$: π is rational in K (G 7.1(a)), and entropies are continuous.
- (b) At the boundary $\lbrace K=\mathbf 1\rho^\top\rbrace$, the worlds without memory, q cannot be extended continuously. On {0,1}² with σ = y and $K_t=(1-t)U+tM$, U with the uniform distribution in each row:

| Direction M | t = 1/10 | t = 1/100 | t = 1/1000 | t = 10⁻⁴ |
|---|---|---|---|---|
| M₁: next state (y, y) | 1 | 1 | 1 | 1 |
| M₂: next state (e, e) | 0.0099450 | 9.9993·10⁻⁵ | 1.0000·10⁻⁶ | 1.0000·10⁻⁸ |
| M₃ = (M₁ + M₂)/2 | 0.54786 | 0.50498 | 0.50050 | 0.50005 |

- (c) For proper σ, {q = 1} is a closed, nowhere dense null set (3.2).
- (d) **No distinguished threshold.** In the thermometer, $\Pi_S$ is the same partition into single points for all 0 < ε < 1, and S is always open, while q = 1 − h(ε) runs through the interval [0, 1) for ε ∈ (0, ½]. Every threshold θ ∈ (0,1) for q cuts through kernels with the same clause-1/3 structure, as G 7.2 does for e.

### Theorem 7.3 (window: experience share)
*Status:* proved (from G 3.1, 3.2, 7.1); recomputed.

For h(K) > 0 let $\epsilon(A)=\pi(A)\,h(T_A)/h(K)$. Then:
- (a) 0 ≤ ε(A) ≤ 1, and ε(A) = 1 ⇔ $F_A=0$ ⇔ path condition G 3.2.
- (b) $1-\epsilon(A)=\pi(A)F_A/h(K)$ is the share of what is forgotten in the world entropy between two visits.
- (c) ε(A) is the self's share of the loss of the image with the target path since the last visit, 2.4(b) *[after verification, B3]*: $\epsilon(A)=h(T_A)/(h(T_A)+F_A)$. What a window experiences per own step is exactly as large as what it does not know about its own previous state.
- (d) ε(A) is continuous where h(K) > 0.
- The predictive counterpart of q is trivially equal to 1 for the window (2.4(a)).

*Recomputed* (`checks/k1_zustand.py`): ε(A) lies in [0, 1] in all pairs; ε(A) = 1 exactly when $F_A=0$ (57 and 4692 pairs with h(K) > 0, respectively).

---

## 8. What clause 4 means for information versus consciousness

Only as far as the theorems reach.

1. **Clause 4 can be stated purely dynamically.** Image, self-inclusion, loss and "for S" are quantities of K, σ and A. None of the theorems needs an axiom of consciousness. Each holds equally whether one takes "information for S" as a basic notion or as a description of experience.
2. **Clause 4 has content beyond clauses 1 to 3, narrowly delimited.** Restricted to one's own future, the self-image is the self-share. What is new is self-inclusion, for simultaneous parts *[after verification, B2]*: a lossless predictive image of a whole that contains oneself requires deafness, and for every hearing simultaneous part the loss is at least the inflow (3.3). For simultaneous parts, perceiving and completely predicting the whole including oneself exclude each other bit for bit. Not for windows: at a visit their predictive image is always sufficient, even if they hear. For the state image, the thesis is counting, and self-reference plays no role.
3. **The thesis depends on the kind of part and on the target of the image** *[after verification, B3]*. Simultaneous parts lose on the present. Alternating ones never lose on the present, only on the past. For the strong thesis, perspectives as windows of one process, this means:
   - Every perspective has, at the moment of its visit, the whole present and a sufficient image of the future.
   - From its state, it reads the path since its last visit not losslessly exactly when the dynamics generates randomness, h(K) > 0. In a deterministic irreducible world, that is, a single cycle, every perspective would hold this image losslessly, also an open one (2.4, 5.4).
   - If one takes the sequence of visits as the image, $F_A=0$ suffices: in 4692 of the 32,466 windows with h(K) > 0 on 4 states, the trace fixes the world history between the visits (2.4(g), 7.3).

   These are statements about the dynamics, not about consciousness.
4. **The whole.** Its image of itself is the identity: trivially lossless, without environment, and according to the draft of 11 December without a perspective. Every state image that a simultaneous part holds from within is lossy (2.1); its predictive image is too, except in the author case (3.5) *[after verification, B3]*. A window reads the present losslessly, and it reads the path since its last visit not losslessly exactly when h(K) > 0 *[after verification, B3]*. Whether one calls the whole conscious, these theorems do not decide.
5. **Self-model theories.** Whoever ties consciousness to a self-model (according to the literature check, for instance Metzinger and Graziano) gets boundary conditions here, not a decision. A self-model of a perceiving simultaneous part is necessarily lossy, in the predictive image by at least its inflow; a lossless one requires deafness *[after verification, B2]*. This does not hold for windows: present and prediction are lossless at a visit, also for perceiving ones. The look-back on the path since the last visit is lossless exactly in a deterministic world, the image of the world path from the sequence of visits exactly when $F_A=0$ *[after verification, B2, B3]*.
6. **Clause 2 under π.** *[after verification, B1]* Under π, a part that is merely well informed can appear as a "who" (4.4). A good state image alone does not force this: there is only the relative bound 3.4, and with an equally good image e = 0 is possible. If either of the two sides wants to exclude the thermometer with clause 2, it needs a structural reference or another reading of clause 2 (4.4) *[after verification, B4]*. This affects both sides equally.
7. **For the question.** As long as both approaches use the same definitions, clause 4 contains no formal difference between them. Such a difference would arise only through a stipulation that ties experience to a particular property of a self-image. The theorems say which properties can be satisfied; which one is the right one, they do not say.

---

## 9. What is known, what may be new

**Known** (sources below):
- the counting argument against complete self-representation of finite proper parts (Breuer 1995, according to the literature check stated there explicitly for finite state spaces);
- diagonal arguments against complete self-prediction (Popper 1950; Lawvere 1969; Wolpert 2008);
- Gibbs inequality, chain rule, data processing (Cover and Thomas 2006);
- sufficiency and causal states (Shalizi and Crutchfield 2001);
- directed information (Massey 1990);
- the budget identity storage + transfer + noise, and world information despite closure *(Lit.: Lizier et al.; Krakauer et al. 2020; Bertschinger et al. 2008)*; 5.1 is a rewriting of it;
- *[after verification, B8]* the budget bound "transfer ≤ log|Σ| − storage" *(Lit.)*; 2.2 is the same for offset k under stationarity. A long-term variant is in Dambre et al. 2012 *(Lit.)*;
- *[after verification, B8]* informational closure without causal independence (Krakauer et al. 2020: "closure does not require causal independence"; Bertschinger et al. 2008) *(Lit.)*, the substance of 4.4;
- *[after verification, B8]* "The trade-off holds for learning per step, not for the image": this is already in the parallel literature check, section (e), and is the message of 5.5;
- *[after verification, B8]* close relatives, all *(Lit.)*: Fankhauser, Gonda and De les Coves 2025, the closest formal relative of the setting (embedded subjects in deterministic, reversible classical dynamics do not recognize the full state); Rosas et al. 2020 (Markov blanket; the term of simultaneous dependence is a building block of 4.3); Kolchinsky and Wolpert 2018 (stored versus observed information under intervention, exactly the distinction between correlation and $W_k$); Wolpert 2008, Prop. 5 and Cor. 4, which name finiteness itself as the reason;
- no-signaling coupling and PR box (G 5.3);
- Kleene 1938, von Neumann 1966, quines (Hofstadter 1979);
- estimability of transition probabilities from trajectories (Billingsley 1961);
- interventional information flow versus transfer entropy (Ay and Polani 2008);
- good regulators as images of the system (Conant and Ashby 1970).

**To my knowledge new in this form.** Not researched myself. *[after verification, B8]* The literature check treats the substance of 2.2, 4.4 and 5.5 explicitly; on 2.4, on 4.3 as a theorem and on the form of 5.1 it found nothing *(Lit.)*. The entries are downgraded accordingly:
- 2.2: The core is the known budget bound. New are only the reading "world image ≤ self-forgetting" for offset k and the addendum in product form, "whoever retains the environment losslessly forgets at least H(X|Y) about itself" *[after verification, B8]*.
- 2.4: (b) is G 3.1, rewritten. What is new is the distinction of the image targets at the window, (a) to (g), with the result that the thesis for windows depends on the target *[after verification, B3, B8]*.
- 3.1 and 3.3 in the reading "self-inclusion forces deafness; loss ≥ inflow", for simultaneous parts. The building blocks are standard.
- 3.4 and 4.4: The substance is known (see above). New are only the relative bound 3.4 and the computed thermometer with distance ≥ ½ *[after verification, B1, B8]*.
- 4.3 as a theorem with proof and exhaustive check; the literature check has the same dichotomy as its own classification, without proof.
- 5.3 and 5.5: The message of 5.5 is already in the literature check. What is new is the version for images under intervention ($W_k$, product reference) with the shift register as evidence of the sharpness *[after verification, B8]*.
- 6.2: "No state knows its law". Elementary; presumably folklore.
- q with 7.1 and 7.2.

---

## 10. Gaps and open points

1. **Reference.** All numerical degrees depend on the reference, π or ⊥; only the exact cases do not. Which reference clause 2 should carry is a decision, not a consequence. For general factors not given as a product, ⊥ is not even canonical.
2. **Semantics.** Images here are Bayes images, the meaning of a state given a known law. Explicit model registers are subfactors and can only be worse. Who reads an image is not modeled.
3. **Description in the algorithmic sense.** Description length is not treated. In the Shannon version, law images are trivial (6.1) or unattainable in the state (6.2); Kleene's opposite pole lives in the algorithmic setting.
4. **Infinite systems.** In the infinite, a part can have the same cardinality as the whole, for instance the even cells of an automaton on ℤ, and the counting argument 2.1 falls away. Whether the thesis holds there is open. According to the literature check, Breuer's self-reference argument targets this case.
5. **Windows under intervention.** 2.4 is formulated under the actual dynamics. Under intervention, for the image with the target path since the last visit, the self's share is lost, because the intervention overwrites the external memory (5.4) *[after verification, B3]*. A joint formulation is missing.
6. **Several parts.** Mutual images ("I would have to listen to you"), for instance whether two open parts can represent each other losslessly, are not treated. According to the literature check, Wolpert has a theorem about two devices.
7. **Non-stationary runs.** Before the beginning is forgotten, images can be better, through correlation from the preparation. This is treated only in passing (4.3, 6.3).
8. **Noise floor.** The bound 2.3(b) is coarse; on average the loss lies far above it.
9. **Search spaces.** Only n ≤ 4 with entries in {0, ½, 1} and {0,1}² in both roles are checked exhaustively. In addition there are examples up to 64 states and samples up to n = 6.
10. **Shift register.** For general m it is proved, computed only for m = 1 and 2.
11. **Literature.** I have not checked any source bibliographically in this session. What is marked with *(Lit.)* comes from the parallel literature check; everything else is cited from memory.

---

## 11. Check scripts (`checks/`)

| Script | Output | checks | Run time |
|---|---|---|---|
| `checks/lib.py` | – | unchanged copy of the tools from `../../boundary_criterion/proofs/checks/` | – |
| `checks/lib4.py` | – | state images with offset, predictive quantities, directed information, product reference, window quantities, return words | – |
| `checks/k1_zustand.py` | `checks/out_k1_zustand.txt` | 2.1–2.4, 7.3 | 34 s |
| `checks/k2_vorhersage.py` | `checks/out_k2_vorhersage.txt` | 3.1–3.5, 7.1, 7.2 | 25 s |
| `checks/k3_eingriff.py` | `checks/out_k3_eingriff.txt` | 4.1, 4.3–4.5 | 4 s |
| `checks/k4_zielkonflikt.py` | `checks/out_k4_zielkonflikt.txt` | 5.1–5.4, shift register | 114 s |
| `checks/k5_gesetz.py` | `checks/out_k5_gesetz.txt` | 6.2, 6.3; since the verification also prints the kernels for 6.3(b) *[after verification, B14]* | 0.3 s |
| `checks/k6_produktreferenz.py` | `checks/out_k6_produktreferenz.txt` | 4.4(d), 5.5 | 4 s |
| `checks/k7_nachpruefung.py` | `checks/out_k7_nachpruefung.txt` | numbers after the verification: B1, B2, B3, B5, B6, B9, B12 | 46 s |

The computations were run with the claude-science code tool in the container, each script as its own process in a fresh kernel. Every output file is newer than its script.

---

## Sources

Cited from memory, not checked in this session:
- Ay, N., Polani, D. (2008). Information flows in causal networks. *Adv. Complex Syst.* 11, 17–41. (Checked bibliographically in G.)
- Billingsley, P. (1961). *Statistical Inference for Markov Processes.* University of Chicago Press.
- Breuer, T. (1995). The impossibility of accurate state self-measurements. *Philosophy of Science* 62(2), 197–214.
- Conant, R. C., Ashby, W. R. (1970). Every good regulator of a system must be a model of that system. *Int. J. Systems Science* 1(2), 89–97.
- Cover, T. M., Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley.
- Hofstadter, D. R. (1979). *Gödel, Escher, Bach.* Basic Books.
- Kleene, S. C. (1938). On notation for ordinal numbers. *J. Symbolic Logic* 3(4), 150–155.
- Lawvere, F. W. (1969). Diagonal arguments and cartesian closed categories. *Lecture Notes in Mathematics* 92, 134–145.
- Massey, J. L. (1990). Causality, feedback and directed information. *Proc. Int. Symp. Information Theory and its Applications (ISITA)*.
- von Neumann, J. (1966). *Theory of Self-Reproducing Automata*, ed. by A. W. Burks. University of Illinois Press.
- Popper, K. R. (1950). Indeterminism in quantum physics and in classical physics. *Brit. J. Phil. Sci.* 1, 117–133 and 173–195.
- Shalizi, C. R., Crutchfield, J. P. (2001). Computational mechanics: pattern and prediction, structure and simplicity. *J. Stat. Phys.* 104, 817–879.
- Wolpert, D. H. (2008). Physical limits of inference. *Physica D* 237, 1257–1281.

According to the parallel literature check ([`../literature.md`](../literature.md)), with reading depth given there: Aerts 2005; Bertschinger et al. 2008; Fallenstein, Taylor, Christiano 2015; Krakauer et al. 2020; Lizier et al. (information dynamics); Metzinger 2003; Graziano and Webb 2015. *[after verification, B8]* In addition: Dambre et al. 2012; Fankhauser, Gonda, De les Coves 2025; Kolchinsky and Wolpert 2018; Rosas et al. 2020.

Taken from G: Kemeny and Snell 1960 (lumpability), Meyer 1989 (trace chain), Abramov 1959, Ekroot and Cover 1993, Kac 1947.
