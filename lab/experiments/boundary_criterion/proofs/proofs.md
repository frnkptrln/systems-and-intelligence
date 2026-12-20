# Information for S in the finite Markov setting: the boundary criterion as theorems

As of 15 December 2026. Basis: the draft of 11 December ([`../README.md#definition`](../README.md#definition)) and the literature review of 14 December 2026 (not in this repository). The check scripts and their outputs are in [`checks/`](checks/). Shared tools are in [`checks/lib.py`](checks/lib.py). Each script runs with `python3 <script>.py` in the folder [`checks/`](checks/) and needs `mpmath`.

**Status labels.**
- *proved*: own, complete proof in this text.
- *known*: with a source; at most briefly proved here.
- *recomputed*: checked exactly with fractions, entropies with mpmath to 50 digits.
- *refuted*: counterexample with numbers.
- *corrected*: the statement of the program is proved in a modified form.
- *conjecture*: open.

Sources that I cite only from memory are marked as such in the list of sources.

**Corrected after independent verification.** A verifier who did not take part in writing this text read every proof and recomputed the numbers with their own code ([`../verification/theory.md`](../verification/theory.md)). The verifier's findings P1–P11 are incorporated and marked in the text with *[after verification]*. The most important: Theorem 5.1 holds in its original form only for k = 2; Theorem 4.4 holds for a fixed start, under π only as a mixture; the consequence drawn in 7.3 was wrong; the smallest example for 1.3 has five states.

---

## 0. Result

The clauses can be stated exactly in the finite Markov setting. The boundary criterion of 11 December thus has a precise answer.

When does a single dynamics split into mutually sealed perspectives?
- **Simultaneously:** for two parts, exactly when the kernel is *no-signaling* with respect to the decomposition; for more parts, no-signaling is equivalent to the sealing of every union of parts (5.1, *[after verification]*).
- **Alternately:** exactly when every transition between two windows is a rank-1 block with a common *door* of the target window (4.1).

The two kinds of splitting differ sharply:
- Alternating sealed perspectives are stochastically independent for a fixed start, and under π a mixture of independent laws (4.4; for two windows the core is known from ion-channel kinetics, *[after verification]*).
- Simultaneous ones can be correlated in any no-signaling way, up to the PR box with CHSH = 4 (5.3).
- Therefore clauses 1–3 cannot single out the quantum set (5.5).

**Intervention instead of observation.** Clause 1 must be formulated under intervention. Whoever conditions on the part's own history takes a part to be sealed whose memory lies in the environment. In the 4-cycle the observed self-share is 1, the self-share under intervention 0 (2.3, 1.4).

**Forgetting identity.** $h(K)=\pi(A)\,[h(T_A)+F_A]$ is proved by elementary means and recomputed independently by enumerating the excursions. Equality in the Abramov bound holds exactly when there is at most one excursion path between any two window states (3.2). The assessment of 14 December is thereby a theorem.

**No sharp transition in the finite.**
- Sealing is an algebraic exceptional set.
- All graded measures except the door capacity are continuous.
- A threshold θ ∈ (0,1) cuts through kernels with the same clause-1/3 structure (7.2).
- A maximum criterion over local maxima yields, in general, overlapping, incompatible perspectives; the global maximum lies almost always at a largest possible proper subset (7.3, *[after verification]*).

| No. | Statement (short) | Status | Check script |
|---|---|---|---|
| 1.1 | Factor sealed ⇔ strongly lumpable ⇔ conditional mutual information 0 ⇔ e(S) = 1 ⇔ e_n(S) = 1 | known in substance (Kemeny–Snell), chain proved, recomputed | [`checks/s1_faktor.py`](checks/s1_faktor.py), [`checks/s6_taubheit.py`](checks/s6_taubheit.py) |
| 1.2 | Bisimulation ⊑ Π_S ⊑ σ; Π_S lumpable ⇔ Π_S = bisimulation | proved, recomputed | [`checks/s1_faktor.py`](checks/s1_faktor.py) |
| 1.3 | "Π_S is lumpable" | refuted (6 states; minimum 5 after verification) | [`checks/s1_faktor.py`](checks/s1_faktor.py) |
| 1.4 | Conditioning on one's own past is weaker than intervention (external memory) | proved by example, recomputed | [`checks/s1_faktor.py`](checks/s1_faktor.py) |
| 2.1 | x, y ∈ B coincide ⇔ h_x = h_y | proved, recomputed | [`checks/s2_fenster.py`](checks/s2_fenster.py) |
| 2.2 | Window sealed ⇔ a single door ⇔ rank K_BA = 1 ⇔ redirection invariance; trace formula | proved, recomputed | [`checks/s2_fenster.py`](checks/s2_fenster.py) |
| 2.3 | Observed sealing (excursion content says nothing) is weaker | proved, counterexamples recomputed | [`checks/s2_fenster.py`](checks/s2_fenster.py) |
| 2.4 | Δ, D, C_h, C_door = 0 ⇔ sealed; e(A) = 1 ⇔ sealed; ê(A) = 1 ⇐ sealed | proved, recomputed | [`checks/s2_fenster.py`](checks/s2_fenster.py) |
| 3.1 | h(K) = π(A)[h(T_A) + F_A] | proved; substance known (Abramov; Ekroot–Cover for \|A\| = 1); independently recomputed | [`checks/s3_vergessen.py`](checks/s3_vergessen.py) |
| 3.2 | π(A) h(T_A) ≤ h(K), equality ⇔ at most one excursion path per pair of endpoints | proved, recomputed | [`checks/s3_vergessen.py`](checks/s3_vergessen.py) |
| 3.3 | h(T_A) = "whether" + "what" + door noise | proved (chain rule), recomputed | [`checks/s2_fenster.py`](checks/s2_fenster.py) |
| 4.1 | All windows sealed ⇔ rank-1 blocks with common ρ_i | proved, recomputed | [`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) |
| 4.2 | Trace formula; handover chain Markov with M — only from the first switch on | corrected, proved, recomputed | [`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) |
| 4.3 | "Handover chain Markov ⇒ sealed" | refuted (k = 2 and k = 3) | [`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) |
| 4.4 | Disjoint windows, each sealed against its complement, have independent traces for a fixed start | proved, recomputed; known in substance for two windows (after verification) | [`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) |
| 5.1 | k = 2: both parts sealed ⇔ K no-signaling; k ≥ 3: every union sealed ⇔ no-signaling | proved, corrected for k ≥ 3 after verification | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 5.2 | Autonomy, no information over many steps, correlation possible | proved, recomputed | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 5.3 | Every no-signaling box as a kernel; PR with CHSH = 4 and genuine self-dependence | proved, recomputed | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 5.4 | Locally generated kernel ⇒ CHSH ≤ 2 | known (Bell, CHSH, Fine); sample recomputed | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 5.5 | Clauses see only marginals; quantum set cannot be singled out; correlation is information only for a reader | proved (made precise), recomputed | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 5.6 | Sealing of coordinate sets: closed under intersection, not under union | proved, recomputed | [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) |
| 6.1 | Deafness of the factor, all horizons, every initial distribution | proved, recomputed | [`checks/s6_taubheit.py`](checks/s6_taubheit.py) |
| 6.2 | Deafness of the window | proved, recomputed | [`checks/s6_taubheit.py`](checks/s6_taubheit.py) |
| 6.3 | Deterministic: period ≤ \|Σ\|; in the cycle exactly residue classes mod d; windows exactly arcs | corrected, proved, recomputed | [`checks/s6_taubheit.py`](checks/s6_taubheit.py) |
| 7.1 | Continuity of π, h, h(T_A), F_A, Δ, D, C_h, e(A); C_door discontinuous; e(S) direction-dependent at the iid set | proved, corrected, recomputed | [`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py) |
| 7.2 | Sealing is an algebraic null set; θ separates only what is structurally equal | proved, recomputed by example | [`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py) |
| 7.3 | Maximum criterion well defined and unique | refuted | [`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py) |
| O.1–O.3 | Tower property; sealing is inherited by intermediate traces; not monotone | known or proved, respectively; recomputed | [`checks/opt_spurordnung.py`](checks/opt_spurordnung.py) |

---

## 1. Setting and definitions

### 1.1 Chain

- Ω is finite, n = |Ω| ≥ 2. K is an irreducible stochastic matrix with stationary distribution π, and π(ω) > 0 for all ω.
- $P_\mu$ is the law of $(X_t)_{t\ge 0}$ with $X_0\sim\mu$; $P_\omega:=P_{\delta_\omega}$.
- Entropies are in bits. $h(K):=\sum_\omega \pi(\omega)\,H(K(\omega,\cdot))$ is the entropy rate.
- **Intervention.** $do(X_t=\omega)$ sets the full state. By the Markov property, the future from t on then has the law $P_\omega$. Clause 1 compares only full world states; interventions on partial variables are not needed.

### 1.2 Factor (simultaneous part)

σ: Ω → Σ is surjective with |Σ| ≥ 2. The fibers are $F_s=\sigma^{-1}(s)$, their partition is $\mathcal P_\sigma$; further, $Y_t=\sigma(X_t)$. In the product case $\Omega=\Sigma_1\times\dots\times\Sigma_k$, with the projections.

**Definition 1 (Perspective, clauses 1 and 3).**
- $\omega\sim_S\omega'$ holds exactly when $\sigma(\omega)=\sigma(\omega')$ and $P_\omega((Y_1,Y_2,\dots)\in\cdot)=P_{\omega'}((Y_1,Y_2,\dots)\in\cdot)$.
- $\Pi_S:=\Omega/{\sim_S}$ is the perspective of S.
- S is called **sealed** if $\Pi_S=\mathcal P_\sigma$.

$\Pi_S$ is the probabilistic trace equivalence with the labels σ. It is exactly computable: ω ~ ω' exactly when $e_\omega-e_{\omega'}$ vanishes on the span of the vectors $KD_{s_1}KD_{s_2}\cdots KD_{s_m}\mathbf 1$, with $D_s=\mathrm{diag}(1[\sigma=s])$; words of length ≤ n−1 suffice (cf. Tzeng 1992). This is how `lib.perspective_factor` computes it.

**Definition 2 (Self-share, clause 2).** Under $P_\pi$ let

$$
e(S):=\frac{I(Y_1;Y_0)}{I(Y_1;X_0)},\qquad e_n(S):=\frac{I(Y_{1:n};Y_0)}{I(Y_{1:n};X_0)},
$$

each provided that the denominator is positive.
- Because $Y_0$ is a function of $X_0$, $I(Y_1;X_0)=I(Y_1;Y_0)+I(Y_1;X_0\mid Y_0)$, so $e(S)=1-I(Y_1;X_0\mid Y_0)/I(Y_1;X_0)$.
- **Genuine self-dependence** means $I(Y_1;Y_0)>0$.
- Because π has full support, $I(Y_1;X_0\mid Y_0)$ is an average over interventions $do(X_0=\omega)$ with ω ~ π. For the factor, the observational and the interventional version therefore coincide, *as long as one conditions on the full present world state*. For S's own past, see 1.4.

### 1.3 Window (alternating part, Hoffman's trace)

∅ ≠ A ⊊ Ω, B = Ω∖A.
- **Trace.** $\tau^{(0)}<\tau^{(1)}<\dots$ are the visit times in A from time 0 on. The trace is $Z_m:=X_{\tau^{(m)}}$.
- **Trace kernel** $T_A=K_{AA}+K_{AB}GK_{BA}$ with $G:=(I-K_{BB})^{-1}=\sum_k K_{BB}^k$.
- **Hitting matrix** $H:=GK_{BA}$ with rows $h_x(a)=P_x(X_{\tau_A}=a)$ for x ∈ B.
- Known (strong Markov property; Meyer 1989, "stochastic complement"; Hoffman et al., "trace chain"):
  - G exists.
  - Under every start, the trace is a Markov chain with kernel $T_A$.
  - $\pi_A:=\pi|_A/\pi(A)$ is stationary for $T_A$: πK = π implies $\pi_B=\pi_AK_{AB}G$, hence $\pi_AT_A=\pi_A$.
- **Excursion** $E_m:=(X_{\tau^{(m)}+1},\dots,X_{\tau^{(m+1)}-1})\in B^*$; it is empty for a direct step.
  - $N_m:=1[E_m\ne\emptyset]$ indicates whether an excursion takes place at all.
  - $L_m$ is the last state of $E_m$ if $N_m=1$.
- **Stationary trace measure**: $Z_0\sim\pi_A$.
- **Door row** $q_x:=K(x,\cdot)|_A/K(x,A)$ for x ∈ B with K(x,A) > 0.

**Definition 3 (Perspective of the window).**
- For x, y ∈ B, $x\sim_A y$ holds exactly when $P_x((Z_0,Z_1,\dots)\in\cdot)=P_y((Z_0,Z_1,\dots)\in\cdot)$. Here $Z_0$ is the first visit.
- States in A remain singleton classes; A distinguishes them.
- $\Pi_A$ is the perspective. A is called **sealed** if all states of B are equivalent.

### 1.4 Graded measures for windows

**Definition 4.**
- **Hitting information.** $\Delta(A):=I\big(X_t;X_{\tau_A(t)}\mid X_t\in B\big)$ under $P_\pi$, where $\tau_A(t)$ is the first time ≥ t in A. Equivalently, $I(X;Z)$ with $X\sim\pi_B$, $Z\sim h_X$. In words: how much the state of the environment, at a random time of absence, says about A's next experience.
- **Door information.** $D(A):=I(X_t;X_{t+1}\mid X_t\in B,\ X_{t+1}\in A)$ under $P_\pi$.
- **Capacities.** $C_h(A)$ and $C_{\rm door}(A)$ are the capacities of the channels $x\mapsto h_x$ (x ∈ B) and $x\mapsto q_x$.
- **Observed self-share** $\hat e(A):=I(Z_1;Z_0,N_0)\,/\,I(Z_1;Z_0,E_0)$ under the stationary trace measure.
  - $N_0$ counts as A's own: whether A goes out is decided by the row of A's own state.
  - Only the *content* of the excursion is foreign.
- **Self-share under intervention** $e(A):=I^{do}(Z_1;Z_0,N_0)\,/\,I^{do}(Z_1;Z_0,N_0,X)$. The measure $P^{do}$ is built as follows:
  - $Z_0\sim\pi_A$ and $N_0\mid Z_0\sim{\rm Bern}(K(Z_0,B))$.
  - If $N_0=0$, then $Z_1\sim K(Z_0,\cdot)|_A/K(Z_0,A)$.
  - If $N_0=1$, the world is put into $X\sim\pi_B$, independently of $Z_0$, and $Z_1\sim h_X$. If $N_0=0$, let X = ⊥ (constant) *[after verification, P7]*.
  - The reference $\pi_B$ is a stipulation. Every reference with full support on B gives the same equivalence in Theorem 2.4(b).

---

## 2. S1 Factor

### Theorem 1.1 (Sealing of a factor)
*Status:* known in substance (Kemeny & Snell 1960, ch. VI, strong lumpability); the chain of equivalences is proved; recomputed.

For a factor σ the following are equivalent:
- (a) S is sealed.
- (b) K is strongly lumpable with respect to $\mathcal P_\sigma$: for $\omega\in F_s$, $K(\omega,F_{s'})$ depends only on (s, s').
- (c) $I(Y_1;X_0\mid Y_0)=0$ under $P_\pi$.
- (d) $I(Y_{1:n};X_0\mid Y_0)=0$ for some n ≥ 1; equivalently, for all n.

If $I(Y_1;X_0)>0$, this is equivalent to e(S) = 1 and to $e_n(S)=1$. If $I(Y_1;X_0)=0$, (a)–(d) always hold: Y is then independent and identically distributed, sealed, but without self-dependence, and e(S) is undefined. Clause 2 must exclude this case separately, for instance by requiring $I(Y_1;Y_0)>0$.

*Addendum.* Under (b), Y is a Markov chain for every initial distribution, with $\bar K(s,s')=K(\omega,F_{s'})$, ω ∈ F_s.

*Proof.*
- **(a)⇒(b).** Equal future laws contain equal laws of $Y_1$, and $P_\omega(Y_1=s')=K(\omega,F_{s'})$.
- **(b)⇒(a) and addendum.** Induction on n shows $P_\omega(Y_1=s_1,\dots,Y_n=s_n)=\bar K(\sigma(\omega),s_1)\bar K(s_1,s_2)\cdots\bar K(s_{n-1},s_n)$. The step uses the Markov property

  $$
  P_\omega(Y_{1}=s_1,\dots,Y_{n+1}=s_{n+1})=\sum_{\omega_1\in F_{s_1}}K(\omega,\omega_1)\,P_{\omega_1}(Y_1=s_2,\dots,Y_n=s_{n+1})
  $$

  and the induction hypothesis: all $\omega_1\in F_{s_1}$ give the same value. Finite-dimensional distributions determine the law on $\Sigma^{\mathbb N}$. For an initial distribution μ, an extra factor $\mu(F_{s_0})$ appears.
- **(b)⇔(c).** Since π(ω) > 0 for all ω, (c) means exactly $P(Y_1=s'\mid X_0=\omega)=P(Y_1=s'\mid Y_0=\sigma(\omega))$ for all ω and s'. That is the constancy of $K(\omega,F_{s'})$ on each fiber.
- **(c)⇔(d).** Because of full support, (d) for some n means: $P_\omega(Y_{1:n}\in\cdot)$ depends only on σ(ω). For n ≥ 1, (b) follows from this by marginalization; conversely, (d) for all n follows from (a).
- **Self-share.** The statements about e and $e_n$ follow from the chain rule in Definition 2. If $I(Y_1;X_0)=0$, then $K(\omega,F_{s'})=P(Y_1=s')$ for all ω, hence (b). ∎

*Recomputed* ([`checks/s1_faktor.py`](checks/s1_faktor.py) → [`checks/out_s1_faktor.txt`](checks/out_s1_faktor.txt)):
- All 65 irreducible 3-state and all 2325 irreducible 4-state kernels with entries in {0, ½, 1} were checked. For each kernel, all factors with 2 to n−1 fibers were taken: 195 and 30,225 pairs, respectively.
  - (a), (b) and (c) are checked exactly, e(S) to high precision, (d) with n = 2.
  - No discrepancy.
- 39 and 2457 pairs, respectively, are sealed.
- $I(Y_1;X_0)=0$ holds in 12 and 462 cases, respectively; all are sealed.
- (d) up to n = 3 and the version with the whole past are in [`checks/s6_taubheit.py`](checks/s6_taubheit.py).

### Theorem 1.2 (Perspective and bisimulation)
*Status:* proved; the existence of the coarsest lumpable refinement is known (Larsen & Skou 1991; Buchholz 1994); recomputed.

Let 𝓑 be the coarsest lumpable refinement of $\mathcal P_\sigma$, the probabilistic bisimulation; ⊑ means "finer than or equal to". Then

$$
\mathcal B\ \sqsubseteq\ \Pi_S\ \sqsubseteq\ \mathcal P_\sigma .
$$

Further, $\Pi_S$ is lumpable exactly when $\Pi_S=\mathcal B$, and S is sealed exactly when $\mathcal B=\mathcal P_\sigma$.

*Proof.*
- **Existence of 𝓑.** Let $\mathcal P_1,\mathcal P_2$ be lumpable refinements of $\mathcal P_\sigma$, and $\mathcal J$ the finest partition that coarsens both. If ω and ω' lie in the same $\mathcal J$-block, a chain $\omega=\omega_0,\dots,\omega_k=\omega'$ connects them; consecutive members lie in the same $\mathcal P_1$- or $\mathcal P_2$-block. Every $\mathcal J$-block C is a union of $\mathcal P_1$-blocks and also of $\mathcal P_2$-blocks. Hence $K(\omega_i,C)=K(\omega_{i+1},C)$, and $\mathcal J$ is lumpable. 𝓑 is the supremum of all (finitely many) lumpable refinements. 𝓑 is computed by partition refinement (`lib.bisimulation`; Derisavi, Hermanns & Sanders 2003).
- **𝓑 ⊑ Π_S.** Apply the inference (b)⇒(a) from 1.1 to the factor β: Ω → 𝓑. The law of the β-process under $P_\omega$ depends only on β(ω). Because 𝓑 ⊑ 𝒫_σ, σ = g∘β; so the law of $(Y_1,Y_2,\dots)$ also depends only on β(ω).
- **Π_S ⊑ 𝒫_σ** holds by definition.
- **Lumpability.** If $\Pi_S$ is lumpable, it is a lumpable refinement of $\mathcal P_\sigma$, so $\Pi_S\sqsubseteq\mathcal B$, and equality follows. Conversely, 𝓑 is lumpable.
- **Sealing.** If S is sealed, then $\mathcal P_\sigma=\Pi_S$ is lumpable (1.1), so $\mathcal B=\mathcal P_\sigma$. Conversely, $\mathcal B=\mathcal P_\sigma$ gives the equality $\Pi_S=\mathcal P_\sigma$ by the nesting. ∎

*Recomputed* ([`checks/s1_faktor.py`](checks/s1_faktor.py)):
- The ordering and "Π_S lumpable ⇔ Π_S = 𝓑" hold on all 30,420 pairs.
- $\Pi_S$ was additionally determined independently via the directly computed laws of $(Y_1,\dots,Y_{n-1})$; no discrepancy.

### Example 1.3 (Π_S is in general not lumpable)
*Status:* refutes the obvious conjecture "Π_S is itself lumpable"; recomputed.

Six states with the labels u, v ↦ a; x₁, x₂, y ↦ b; c ↦ c. Transitions:
- u → x₁ and u → x₂ with ½ each; v → y (1);
- x₁ → c (1); x₂ → u (1);
- y → c and y → u with ½ each; c → v (1).

The kernel is irreducible. From u as from v, $Y_1=b$, and the pair $(Y_2,X_2)$ equals (c, c) or (a, u) with ½ each. Hence u ~ v. By contrast, x₁, x₂ and y are already separated by the law of $Y_1$.

So $\Pi_S=\lbrace\lbrace u,v\rbrace,\lbrace x_1\rbrace,\lbrace x_2\rbrace,\lbrace y\rbrace,\lbrace c\rbrace\rbrace$. Because $K(u,\lbrace y\rbrace)=0\neq1=K(v,\lbrace y\rbrace)$, $\Pi_S$ is not lumpable, and 𝓑 consists of single states.

In the classes {0, ½, 1} on 3 and 4 states, by contrast, $\Pi_S=\mathcal B$ always holds (0 of 30,420 pairs).

*[after verification, P10]* The smallest example has five states: u, v ↦ a; x₁, x₂, y ↦ b; u → x₁, x₂ with ½ each; v → y; x₁ → x₁, v with ½ each; x₂ → u; y → x₁ with ¼, v with ¼, u with ½. Because K(y,·) = ½K(x₁,·) + ½K(x₂,·), u ~ v; $\Pi_S=\lbrace\lbrace u,v\rbrace,\lbrace x_1\rbrace,\lbrace x_2\rbrace,\lbrace y\rbrace\rbrace$ is not lumpable, because K(u,{y}) = 0 ≠ 1 = K(v,{y}), and 𝓑 consists of single points. It cannot be done with fewer than five states: if $\Pi_S$ is not lumpable, there are u ~ v and a class C with K(u,C) ≠ K(v,C); the equality of the laws from u and v on {Y₁ = ℓ}, ℓ the label of C, forces at least three Π_S-classes with label ℓ, and with u ≠ v of the same label, n ≥ 5 follows (proof in the verification report, P10).

*Interpretation.* What a part can never distinguish on the basis of its own future is in general not a Markov state. Two world states coincide for S even though the world continues them through distinguishable intermediate states. The perspective is trace equivalence, not bisimulation.

### Theorem 1.4 (Conditioning on one's own past is weaker than intervention)
*Status:* proved by example; recomputed. The phenomenon is known (Ay & Polani 2008: interventional "information flow" versus transfer entropy).

If one conditions on S's own *history* instead of on the present *world state*, the difference vanishes for parts whose memory lies in the environment.

*Example.* Ω = {0,1}², state (s, e), $s'\sim{\rm Bern}(1/8+s/4+e/2)$ and $e'=s$: the environment copies S.
- For t ≥ 1, $X_t=(Y_t,Y_{t-1})$. Hence $I(Y_{t+1};X_t\mid Y_{t-1},Y_t)=0$ exactly.
- By contrast, $I(Y_{t+1};X_t\mid Y_t)=0.16500$ bit. S is not sealed, $e(S)=0.53354$, and π = (3/8, 1/8, 1/8, 3/8).

Observed, S seems to determine itself. An intervention on e changes its future. Transfer-entropy-like quantities (Schreiber 2000) that condition on at least two steps of S's own past are zero here; with memory length 1 the transfer entropy is 0.16500 bit *[after verification, P8]*.

Related is weak lumpability: Y is Markov under π without K being strongly lumpable (Kemeny–Snell; Rubino & Sericola 1989). This occurs in 6 of 195 and 600 of 30,225 pairs, respectively ([`checks/s1_faktor.py`](checks/s1_faktor.py)).

---

## 3. S2 Window

### Lemma 2.1
*Status:* proved; recomputed.

For x, y ∈ B, $x\sim_A y$ holds exactly when $h_x=h_y$.

*Proof.* Under $P_x$, by the strong Markov property, $(Z_m)_{m\ge0}$ is a Markov chain with kernel $T_A$ and initial distribution $h_x$. The law of the trace is thus determined by $h_x$. Conversely, $Z_0\sim h_x$. ∎

*Recomputed* ([`checks/s2_fenster.py`](checks/s2_fenster.py)): in 195 + 3330 cases, the trace prefix laws of length 2 were computed independently via a system of equations on (state, counter value) (`lib.joint_trace_prob`). Equality of the laws ⇔ $h_x=h_y$, without discrepancy.

### Theorem 2.2 (a single door)
*Status:* proved; recomputed.

The following are equivalent:
- (i) A is sealed.
- (ii) There is ρ ∈ Δ(A) with $K(x,\cdot)|_A=K(x,A)\,\rho$ for all x ∈ B (common door). Equivalently: rank $K_{BA}=1$.
- (iii) *Redirection invariance.* $T_A$ stays the same when a row a ∈ A redistributes its exit mass K(a,B) arbitrarily within B. It suffices to check one row with K(a,B) > 0.

Then $h_x=\rho$ for all x ∈ B and

$$
T_A=K_{AA}+(K_{AB}\mathbf 1)\,\rho^{\!\top}=K_{AA}+\big((I-K_{AA})\mathbf 1\big)\rho^{\!\top}.
$$

*(iv) Consequence.* No change of the outside dynamics changes $T_A$, as long as it preserves $K_{AA}$, the exit masses K(a,B) and the door ρ, and A remains reachable from every state outside *[after verification, P6]*. Allowed are changes of $K_{BB}$, of the rows of the environment and of the distribution of the exits in B. The trace sees the environment only through the door.

*Proof.*
- **(i)⇒(ii).** Let $h_x=\rho$ for all x ∈ B. The first-step decomposition gives $h_x(a)=K(x,a)+\sum_{y\in B}K(x,y)h_y(a)=K(x,a)+K(x,B)\rho(a)$. Hence $K(x,a)=(1-K(x,B))\rho(a)=K(x,A)\rho(a)$.
- **(ii)⇒(i).** $K_{BA}=k\rho^\top$ with $k=K_{BA}\mathbf 1$. Then $H=GK_{BA}=(Gk)\rho^\top$, and $Gk=GK_{BA}\mathbf 1=H\mathbf 1=\mathbf 1$, because A is hit almost surely.
- **Rank.** Irreducibility forces $K_{BA}\neq0$. A nonnegative rank-1 matrix is $k\rho^\top$ with k, ρ ≥ 0: normalize a nonzero row to ρ; every other row is a nonnegative multiple of it.
- **(i)⇔(iii).** Let K' equal K except for row a, in which only the mass within B is distributed differently. Then $K'_{BB}=K_{BB}$ and $K'_{BA}=K_{BA}$, so $H'=H$, and $T'_A(a,\cdot)=K(a,\cdot)|_A+\sum_{x\in B}K'(a,x)h_x$.
  - If all $h_x=\rho$, this does not depend on the distribution.
  - If $h_x\neq h_y$, the rows differ by $K(a,B)(h_x-h_y)\neq0$ when one puts all the mass on x or on y, respectively. An a with K(a,B) > 0 exists by irreducibility. K' need not be irreducible; $T'_A$ is defined nonetheless.
- **Trace formula and (iv).** $T_A=K_{AA}+K_{AB}H=K_{AA}+K_{AB}\mathbf 1\rho^\top$. Every kernel with the same door has $H'=\mathbf 1\rho^\top$, whatever $K'_{BB}$ looks like. ∎

*Remark.* If |A| = 1 or |B| = 1, a window is trivially sealed. This concerns all windows on 3 states, including the example of 14 December. On 4 states, of the nontrivial windows (|A| = 2), 6978 of 13,950 are sealed.

*Recomputed* ([`checks/s2_fenster.py`](checks/s2_fenster.py) → [`checks/out_s2_fenster.txt`](checks/out_s2_fenster.txt)): 390 + 32,550 pairs of kernel and window.
- (i), rank = 1, common door, redirection invariance (with a newly computed $T'_A$) and trace formula agree everywhere.

### Theorem 2.3 (Observation ≠ intervention)
*Status:* proved; counterexamples recomputed.

For a ∈ A, let L(a) be the set of x ∈ B with K(x,A) > 0 that are reachable from a via a path with all intermediate states in B. These are the possible last excursion states after an exit from a.

- (a) The *observational* sealing (O), $I(Z_1;E_0\mid Z_0,N_0)=0$ under the stationary trace measure, holds exactly when for every a the door rows $q_x$ agree on L(a).
- (b) Sealed ⇒ (O).
- (c) The converse is false. The examples show that the requirement "under intervention" in clause 1 makes a difference.

*Proof.*
- **(a).** Given $Z_0=a$ and a nonempty excursion $e=(x_1,\dots,x_m)$,

  $$
  P(Z_1=a'\mid a,e)=\frac{K(a,x_1)\cdots K(x_{m-1},x_m)K(x_m,a')}{K(a,x_1)\cdots K(x_{m-1},x_m)K(x_m,A)}=q_{x_m}(a').
  $$

  Given $N_0=0$, $E_0$ is constant. Hence $I(Z_1;E_0\mid Z_0,N_0)=\sum_a\pi_A(a)K(a,B)\,I(Z_1;E_0\mid Z_0=a,N_0=1)$. The summand vanishes exactly when $q_{x_m}$ is the same over all possible excursions. Their last states form exactly L(a).
- **(b)** follows from 2.2(ii).
- **(c)** by the examples below. ∎

*Counterexamples* (numbers from [`checks/out_s2_fenster.txt`](checks/out_s2_fenster.txt)):

1. **Deterministic 4-cycle** a₁ → b₁ → a₂ → b₂ → a₁ with A = {a₁, a₂}.
   - L(a₁) = {b₁} and L(a₂) = {b₂}; (O) holds trivially.
   - But $h_{b_1}=\delta_{a_2}\neq\delta_{a_1}=h_{b_2}$.
   - Observed, $\hat e(A)=1$; under intervention, $e(A)=0$. Also Δ = D = $C_h$ = $C_{\rm door}$ = 1 bit.
2. **Stochastic and aperiodic**, all transitions ½: a₁ → {a₁, b₁}, b₁ → {b₁, a₂}, a₂ → {a₂, b₂}, b₂ → {b₂, a₁}.
   - The excursions have random, geometric length; their content says nothing: $I(Z_1;E_0\mid Z_0,N_0)=0$.
   - Nonetheless $h_{b_1}=\delta_{a_2}$, $h_{b_2}=\delta_{a_1}$.
   - $h(T_A)=1$ bit, entirely from the "whether" term. $\hat e=1$, $e=0.5$, Δ = D = 1 bit.
3. **Frequency.** On 4 states, 1056 of the 32,550 pairs satisfy (O) without being sealed. The characterization (a) holds in all cases.

*Interpretation.* The environment carries the state of the part, namely where it went out, and gives it back on return. It is an **external memory**. Observed, A appears autonomous; if one puts the environment into the other state, A's future changes. For the factor it is the same (1.4). The difference between observing and intervening arises whenever one conditions on the part's own history instead of on the present world state.

### Theorem 2.4 (Graded measures)
*Status:* proved; recomputed.

- (a) $\Delta(A)=0\iff D(A)=0\iff C_h(A)=0\iff C_{\rm door}(A)=0\iff$ A sealed. Further, $\Delta\le C_h\le C_{\rm door}$ and $D\le C_{\rm door}$.
- (b) $I^{do}(Z_1;X\mid Z_0,N_0)=p_{\rm out}\,\Delta(A)$ with $p_{\rm out}:=\sum_a\pi_A(a)K(a,B)>0$. Hence $e(A)=1$ exactly when A is sealed. If the denominator of e(A) is zero, A is sealed as well; this is the case without self-dependence.
- (c) $\hat e(A)=1-I(Z_1;E_0\mid Z_0,N_0)/I(Z_1;Z_0,E_0)$. With a positive denominator, therefore, $\hat e=1$ exactly under (O): sealing implies $\hat e=1$, but not conversely (2.3).
- (d) If A is sealed, $(Z_0,N_0,Z_1)$ has the same law under $P^{do}$ as under the actual trace measure, and $e(A)=\hat e(A)=1$ if the denominator is positive *[after verification, P7]*.

*Proof.*
- **(a).** Mutual information under an input distribution with full support is zero exactly when all rows are equal.
  - For Δ the input is $\pi_B$, with full support on B. So Δ = 0 means: all $h_x$ equal (Lemma 2.1).
  - For D the input weights are $\propto\pi(x)K(x,A)$, positive exactly on $\lbrace x:K(x,A)>0\rbrace$. So D = 0 means 2.2(ii).
  - A capacity is zero exactly when all rows are equal.
  - **Inequalities.** $H=\Lambda Q$ with $\Lambda(x,y)=G(x,y)K(y,A)$, a stochastic matrix, because $\sum_yG(x,y)K(y,A)=(GK_{BA}\mathbf 1)(x)=1$. The hitting channel is thus the cascade "last state before entry" → door. Data processing gives $C_h\le C_{\rm door}$. Δ and D are mutual informations at one particular input each.
- **(b).** Under $P^{do}$, if $N_0=1$, the state X is independent of $Z_0$, and $Z_1$ depends only on X; then $I(Z_1;X\mid Z_0,N_0=1)=I(Z_1;X)=\Delta(A)$. If $N_0=0$, the contribution is zero. By the chain rule, $I^{do}(Z_1;Z_0,N_0,X)=I^{do}(Z_1;Z_0,N_0)+p_{\rm out}\Delta$.
- **(c).** $N_0$ is a function of $E_0$; chain rule.
- **(d).** Under sealing, $h_X=\rho$, independently of X. ∎

*Recomputed* ([`checks/s2_fenster.py`](checks/s2_fenster.py)): on the 32,940 pairs, no discrepancy.
- Δ, D, e(A) and ê(A) were checked exactly via independence tests and cross-checked to high precision via the numerical values.
- $C_h=0$ and $C_{\rm door}=0$ were checked via the equality of the hitting rows and of the door rows, respectively. That a capacity is zero exactly when the rows are equal is standard.
- Capacity values for the examples were computed with Blahut–Arimoto, with upper and lower bounds.

**Recommendation for clause 2 for the window.**
- Δ(A) serves as the degree of openness. It is the clause-1 criterion averaged over π, observable, faithful (Δ = 0 exactly under sealing) and continuous (7.1).
- e(A) serves as the self-share.
- $\hat e(A)$ measures what A "hears" under observation. As a criterion it is unsuitable.

---

## 4. S3 Forgetting

### Theorem 3.1 (Forgetting identity)
*Status:* proved, elementary. The substance follows from Abramov 1959 and the chain rule. The special case A = {a} is Ekroot & Cover 1993, Thm. 1: the entropy of the return trajectory is $h(K)/\pi(a)$ (source checked). Independently recomputed.

For every irreducible K and every ∅ ≠ A ⊊ Ω, under the stationary trace measure,

$$
H(Z_1,E_0\mid Z_0)=\frac{h(K)}{\pi(A)},\qquad\text{hence}\qquad h(K)=\pi(A)\,\big[h(T_A)+F_A\big],\quad F_A:=H(E_0\mid Z_0,Z_1).
$$

*Proof.* For a ∈ A, let $\tau:=\inf\lbrace t\ge1:X_t\in A\rbrace$ and let $W:=(X_1,\dots,X_\tau)$ be the return word. Given $Z_0=a$, W corresponds one-to-one to the pair $(E_0,Z_1)$.

**(i) Path entropy.** $H_a(W)=E_a\big[\sum_{t=0}^{\tau-1}H(K(X_t,\cdot))\big]$.
- For admissible words (interior states in B, last state in A), $P_a(W=(x_1,\dots,x_m))=\prod_{t<m}K(x_t,x_{t+1})$ with $x_0=a$. Hence $-\log_2P_a(W)=\sum_{t<\tau}-\log_2K(X_t,X_{t+1})$.
- Expectation, Tonelli and $\lbrace\tau>t\rbrace\in\sigma(X_0,\dots,X_t)$ give $E_a[1\lbrace\tau>t\rbrace(-\log_2K(X_t,X_{t+1}))]=E_a[1\lbrace\tau>t\rbrace H(K(X_t,\cdot))]$.
- Summation over t; the value is finite because $E_a\tau<\infty$ and $H\le\log_2n$.

**(ii) Cycle formula (Kac).** For f: Ω → ℝ, $E_{\pi_A}\big[\sum_{t=0}^{\tau-1}f(X_t)\big]=\pi(f)/\pi(A)$ (known, Kac 1947; here a brief proof).
- Let $\mu(y):=E_{\pi_A}[\#\lbrace t<\tau:X_t=y\rbrace]$. On A, $\mu=\pi_A$, and μ has finite mass $E_{\pi_A}\tau$.
- $\mu K(z)-\mu(z)=P_{\pi_A}(X_\tau=z)-\pi_A(z)$. This vanishes because $X_\tau\sim\pi_AT_A=\pi_A$.
- So μ is stationary. Because the stationary distribution is unique and $\mu|_A=\pi|_A/\pi(A)$, it follows that $\mu=\pi/\pi(A)$.

**Together.**

$$
H(Z_1,E_0\mid Z_0)=\sum_a\pi_A(a)H_a(W)=E_{\pi_A}\Big[\sum_{t<\tau}H(K(X_t,\cdot))\Big]=\frac{\sum_\omega\pi(\omega)H(K(\omega,\cdot))}{\pi(A)}=\frac{h(K)}{\pi(A)}.
$$

The chain rule gives $H(Z_1,E_0\mid Z_0)=H(Z_1\mid Z_0)+H(E_0\mid Z_0,Z_1)$. Because $Z_0\sim\pi_A$ and $P(Z_1\mid Z_0)=T_A$, $H(Z_1\mid Z_0)=h(T_A)$, the entropy rate of the stationary trace chain. ∎

*Abramov as the general version.* The sequence of return words generates the induced transformation on {X₀ ∈ A}. Its entropy is $h(K)/\pi(A)$ (Abramov 1959). The trace chain is a factor of it. Theorem 3.1 says in addition *how large* the loss in passing to the factor is: exactly $F_A$ per own step.

*Recomputed* ([`checks/s3_vergessen.py`](checks/s3_vergessen.py) → [`checks/out_s3_vergessen.txt`](checks/out_s3_vergessen.txt)).
- **(1) Via the formula** on all 390 + 32,550 pairs of kernel and window ({0, ½, 1}, n = 3, 4): the identity holds up to $4\cdot10^{-51}$. The cycle formula (ii) is satisfied exactly in fractions.
- **(2) Independently of the proof: literal enumeration of the excursion paths**, grouped by exact path probability, up to length M, with a provable bound for the remainder.
  - Remainder bound: $P_T[\log_2(1/P_T)+\log_2(e\,\mu)+E[\tau\mid T]\log_2 n]$. Here $P_T=P(\tau>M)$ is known exactly, and μ = E[τ − M | T] ≥ 1. The bound follows from $H(W\mid T)\le H(\tau\mid T)+E[\tau\mid T]\log_2n$ and the maximum entropy of a positive integer-valued random variable with given mean.
  - For {0, ½, 1} kernels, everything except the bound is exactly rational.
  - Result: all 390 pairs (n = 3) and all 32,550 pairs (n = 4, M up to 600) with remainder bound < $10^{-12}$ bit. In addition, 60 general rational random kernels (n = 4, 5) with bound < $10^{-12}$ bit.
  - Everywhere, $h(K)/\pi(A)$ lies in the interval [enumeration, enumeration + bound]. Also for each start, the path entropy agrees with (i) and the enumerated mass with $T_A$.
- **(3) Transfer-matrix sum of the path entropy** for 135 general rational random kernels (n = 4, 5, 6; M up to 2400): remainder bound < $5\cdot10^{-17}$ bit, no discrepancy.

### Corollary 3.2 (Inequality and equality case)
*Status:* proved; recomputed. This turns the assessment of 14 December into a theorem.

$\pi(A)\,h(T_A)\le h(K)$ holds. Equality holds exactly when $F_A=0$. That is the case exactly when for all a, a′ ∈ A there exists **at most one** path a → x₁ → … → x_m → a′ with m ≥ 0 and all $x_i\in B$ in the support graph of K. In particular, the subgraph induced by B is then acyclic.

*Proof.*
- $F_A\ge0$ gives the inequality.
- $F_A=0$ means: $E_0$ is almost surely a function of $(Z_0,Z_1)$. All $\pi_A(a)>0$, and the paths of positive probability are exactly the paths in the support graph. So for each pair (a, a′), at most one admissible word from a to a′ may have positive probability.
- **Acyclicity.** If B contains a cycle C through x, then by irreducibility there is a path from the last A-state before x to x with interior in B. Likewise there is a path from x to the first A-state after it. Going around C yields infinitely many different paths. ∎

*Recomputed* ([`checks/s3_vergessen.py`](checks/s3_vergessen.py)): equality occurs in 69 (n = 3) and 4776 (n = 4) cases, respectively. In all cases it holds exactly under the path condition, which was checked in integers via the path-counting matrix $A_{AA}+A_{AB}\sum_k A_{BB}^k A_{BA}$. The inequality is never violated.

**Numbers of 14 December confirmed.** In 69 of 195 pairs (3 states, |A| = 2), $h(T_A)>h(K)$ per step of the respective chain.

**Example of 14 December.** Kernel a → b → c, c → {a, c} with ½ each; window {c, a}.
- π = (¼, ¼, ½), h(K) = 0.5 bit, $h(T_A)=2/3$ bit, π(A) = ¾.
- So $\pi(A)h(T_A)=0.5=h(K)$ and $F_A=0$: the only excursion is the step via b.
- For the window {a}, $F_A=2$ bit $=h(K)/\pi(a)$, the Ekroot–Cover case.

### Theorem 3.3 (Finer decomposition)
*Status:* proved (chain rule); recomputed.

$$
h(T_A)=\underbrace{I(Z_1;N_0\mid Z_0)}_{\text{"whether" (own)}}+\underbrace{I(Z_1;E_0\mid Z_0,N_0)}_{\text{"what" (heard)}}+\underbrace{H(Z_1\mid Z_0,N_0,L_0)}_{\text{door noise}},
$$

and with 3.1, $h(K)/\pi(A)$ = "whether" + "what" + door noise + $F_A$ ("forgotten").

The proposed decomposition $h(T_A)=I(Z_1;E_0\mid Z_0)+H(Z_1\mid Z_0,E_0)$ is correct. Its first term, however, contains A's own "whether"; only the remainder "what" is what is heard.

*Proof.* Chain rule twice. $H(Z_1\mid Z_0,E_0)=H(Z_1\mid Z_0,N_0,L_0)$ holds because $Z_1$ is independent of $E_0$ given $(Z_0,N_0,L_0)$ (2.3a). Under sealing, "what" = 0. ∎

*Recomputed:*
- The decomposition holds on all 32,940 pairs ([`checks/s2_fenster.py`](checks/s2_fenster.py), viol_decomp = 0).
- Example with a common door: $h(T_A)=0.8113$ = 0.3113 ("whether") + 0 + 0.5 (door noise).

**Interpretation.** Per own step, every perspective carries the world entropy that accrues between two of its visits, $h(K)/\pi(A)$, as what is experienced ($h(T_A)$) plus what is forgotten ($F_A$). Converted to the world step, the sum is h(K) for every window; how it divides depends on the window *[after verification, P11]*.

For the open normalization question of 14 December this means: per own step, $h(T_A)$ can be larger than h(K). Per world step, $\pi(A)h(T_A)\le h(K)$ always holds.

---

## 5. S4 Splitting, alternating

Ω = A₁ ⊔ … ⊔ A_k with k ≥ 2. Abbreviations: $K_{ii}:=K_{A_iA_i}$, and $e_{ji}:=K_{A_jA_i}\mathbf 1$ is the vector of transition masses from $A_j$ to $A_i$.

### Theorem 4.1
*Status:* proved; recomputed.

All windows are sealed exactly when for all i ≠ j: $K_{A_jA_i}=e_{ji}\,\rho_i^\top$, with a common $\rho_i\in\Delta(A_i)$ for all origins j.

*Proof.* Theorem 2.2(ii) for each $A_i$ with $B_i=\bigsqcup_{j\ne i}A_j$: the stacked matrix $K_{B_iA_i}$ has the form $k\rho_i^\top$ exactly when every block has the form $e_{ji}\rho_i^\top$. ∎

### Theorem 4.2 (Traces and handover chain)
*Status:* corrected and proved; recomputed.

If all windows are sealed:
- (a) $T_{A_i}=K_{ii}+\big((I-K_{ii})\mathbf 1\big)\rho_i^\top$. The trace depends only on $K_{ii}$ and $\rho_i$.
- (b) Let $J_m$ be the window after the m-th window switch. **From m = 1 on**, $(J_m)$ is a Markov chain for every initial distribution, with

  $$
  M(i,j)=\rho_i^\top(I-K_{ii})^{-1}e_{ij}\qquad(i\neq j).
  $$

  With a start in the door, $X_0\sim\rho_{J_0}$, this also holds from m = 0 on.
- **Correction.** For an arbitrary start, $P_\omega(J_1=j)=[(I-K_{ii})^{-1}e_{ij}](\omega)$; this need not be constant on $A_i$. In 2916 sealed cases on 4 states it is not constant. The sequence is then Markov in the inhomogeneous sense: the first step has its own kernel, after that M holds.

*Proof.*
- (a) is 2.2.
- (b) On entry into $A_j$, the entry state is $\rho_j$-distributed, independently of everything earlier: it is the door. From $a\sim\rho_j$ the chain leaves $A_j$ for $A_l$ with probability $\sum_t(K_{jj}^te_{jl})(a)=[(I-K_{jj})^{-1}e_{jl}](a)$; averaged, this gives M(j, l). The strong Markov property at the entry time gives $P(J_{m+1}=l\mid J_1,\dots,J_m,\text{past})=M(J_m,l)$ for m ≥ 1. ∎

*Recomputed* ([`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) → [`checks/out_s4_abwechselnd.txt`](checks/out_s4_abwechselnd.txt)):
- 260 + 32,550 pairs of kernel and partition (all partitions with k ≥ 2 blocks); fully sealed are 260 and 20,634, respectively.
- Checked without discrepancy: rank condition ⇔ sealing, trace formula, and $P_\omega(J_1,J_2,J_3)=P_\omega(J_1)M(J_1,J_2)M(J_2,J_3)$ for all starts and sequences (exactly, via systems of equations). Likewise the door start.
- In addition, 24 randomly constructed, fully sealed decompositions on 5 and 6 states.

### Theorem 4.3 (The converse is false)
*Status:* refuted; recomputed.

"Handover chain Markov for every initial distribution" is equivalent to **exit lumpability**: $P_x(J_1=j)$ is constant on each $A_i$. (⇐ follows from the strong Markov property at each switch; ⇒ from the initial distributions $\delta_x$.) Exit lumpability and sealing are logically independent.

- **k = 2.** J necessarily alternates and is Markov for every start. In the deterministic 4-cycle with {a₁, a₂} | {b₁, b₂}, both windows are open.
- **k = 3.** States a, a′ (window 1), b (window 2), c (window 3); transitions a → {b, c}, a′ → {b, c}, b → {a, c}, c → {a′, b}, all with ½ each.
  - Exit-lumpable with $P_\omega(J_1,J_2,J_3)=P_\omega(J_1)\cdot\tfrac12\cdot\tfrac12$ for all starts.
  - But $h_b=(2/3,1/3)\neq(1/3,2/3)=h_c$: window 1 is open.
- **Frequency on 4 states.** 7860 exit-lumpable pairs are not sealed, 2916 of them with k = 3. Conversely, 2916 sealed pairs are not exit-lumpable.

### Theorem 4.4 (Independence of sealed windows)
*Status:* proved; recomputed; to my knowledge new in this form.

Let $A_1,\dots,A_r$ be pairwise disjoint windows, each sealed, with doors $\rho_i$. They need not cover Ω. Then under every intervention $do(X_0=\omega)$:
- The trace processes $Z^{(1)},\dots,Z^{(r)}$, each in its own time, are **stochastically independent**.
- $Z^{(i)}$ is the Markov chain with kernel $T_{A_i}$. It starts in ω if ω ∈ $A_i$, otherwise in $\rho_i$.
- The sojourns of $Z^{(i)}$ in $A_i$ are independent and identically distributed; the first one starts in ω where applicable.

*Proof* (construction from independent sources). Let $R:=\Omega\setminus\bigcup_iA_i$.
- **Sources.** For each i, take an i.i.d. sequence $(U^i_m)_{m\ge1}$ of *sojourns*: a sojourn starts in $\rho_i$ (for the window of ω and m = 1, in ω). It runs with the transitions $K(a,a')$, a, a′ ∈ $A_i$, until the exit. The exit carries a label: "window j" with probability $K(a,A_j)$ (j ≠ i), or "state y ∈ R" with probability K(a,y). In addition there is an independent i.i.d. sequence $V_1,V_2,\dots$ of uniformly distributed random variables. With them, a random-mapping representation is built in R: from y ∈ R one goes with probability $K(y,A_j)$ to the label "window j" and with K(y,y′) to y′ ∈ R. All families are independent.
- **Path.** Start in ω. On "window j", the next unused sojourn of j is appended; its first state is $\rho_j$-distributed. On "state y ∈ R", the path continues in R with the V.
- **Law.** Under this construction, a finite path $x_0,\dots,x_T$ has the probability $\prod_tK(x_t,x_{t+1})$. Within windows and in R this is clear. An entry into $A_j$ at a″, from any state z ∉ $A_j$, has the probability $K(z,A_j)\rho_j(a'')=K(z,a'')$, because $A_j$ is sealed. Different steps use up different, independent sources, so the probabilities multiply. The construction is thus a version of the chain under $P_\omega$.
- **Independence.** $Z^{(i)}$ is the concatenation of the state sequences of $U^i_1,U^i_2,\dots$ in this order. By recurrence, every window is visited infinitely often almost surely. So $Z^{(i)}$ is a measurable function of $(U^i_m)_m$ alone. The families are independent, hence so are the traces. ∎

*Corollary 4.5.* For k = 2 with A₁ ⊔ A₂ = Ω: if the two traces are dependent under some intervention, then at least one window is open. Alternating perspectives are correlated only if at least one of them hears.

The converse is false. In the deterministic 4-cycle both windows are open, but the traces are deterministic and therefore independent; on 4 states there are 336 such cases.

*Limits.*
- Under π, that is, with a random start across the windows, the traces can be dependent. The independence holds conditionally on $X_0$.
- The independence concerns the traces in their own time. The interleaving of the times, that is, which window has its turn when, does depend on the exit states: the windows *speak* through the handover chain, but none *hears*.

*Recomputed* ([`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py)):
- The trace prefix laws (length 2 per window) were computed independently of the theorem, recursively via "next visit in S", that is, via hitting distributions on sets, without the door formula.
- Factorization for all starts: in all 2031 nontrivial sealed cases on 4 states, in 24 random decompositions on 5 and 6 states, and in 24 cases with two sealed windows beside a remainder R (n = 5, 6, 7; R open where |R| ≥ 2).
- Of 4944 nontrivial open cases, 4608 are dependent.

**Contrast with S5.** Alternating sealed perspectives are independent for a fixed start, and under π a mixture of independent laws. Simultaneous ones can be correlated, even more strongly than quantum mechanics allows (5.3).

For Conjecture 8 of the white paper (disjoint traces as spacelike-separated observers with "hidden interactions") it follows: for a fixed start, the sealing of each window against its whole complement and correlation of the traces exclude each other; under π, only classical correlation via the beginning remains. More requires open windows *[after verification, N1]*.

*Mutual sealing is not enough* *[after verification]*: with $K_{A_1A_2}=K_{A_2A_1}=0$ and a remainder R that copies the exit state (eight states, [`../verification/theory_code/c3_unabhaengigkeit.py`](../verification/theory_code/c3_unabhaengigkeit.py)), the traces are dependent under all starts. What is needed is the sealing of each window against its whole complement.

*Literature* *[after verification, L1]*: for two windows with Ω = A₁ ⊔ A₂, the core is known from ion-channel kinetics (uncorrelated dwell times under rank-1 coupling; Bruno et al. 2005). The version for traces, several windows and a remainder was not specifically searched for.

---

## 6. S5 Splitting, simultaneous

Ω = Σ₁ × … × Σ_k with the projections $\sigma_i$. K is read as a *box*: the input is the state ω = (ω₁, …, ω_k), the output the next state ω′.

### Theorem 5.1
*Status:* proved.

Part i is sealed exactly when the marginal distribution of the next state of part i depends only on $\omega_i$. For k = 2, both parts are sealed exactly when K as a box is **no-signaling**. For k ≥ 3, K is no-signaling exactly when every union of parts is sealed; that every single part is sealed is weaker (Remark 5.6) *[after verification, P1]*.

*Proof.* 1.1(b) for $\sigma_i$, or for the projection onto each union of parts, respectively. No-signaling with k parties requires that the marginal distribution of every subset depends only on its inputs; that is the sealing of every union. ∎

*Counterexample for k = 3* (from the verification): three bits, $b_i'=b_i\oplus c_i$ (i = 1, 2) with $c_1,c_2$ each Bern(¼); if $b_3=0$, then $c_1=c_2$; if $b_3=1$, they are independent; $b_3'=b_3\oplus{\rm Bern}(1/4)$. {1}, {2}, {3} are sealed, {1,2} is not: $P(b_1',b_2'\mid 0,0,b_3=0)=(3/4,0,0,1/4)$, $P(b_1',b_2'\mid 0,0,b_3=1)=(9/16,3/16,3/16,1/16)$.

### Theorem 5.2 (Consequences)
*Status:* proved; recomputed.

If all parts are sealed:
- (a) Every part is, under every initial distribution, an autonomous Markov chain with the marginal kernel $K_i$ (1.1, addendum).
- (b) For ω, ω′ with $\omega_i=\omega'_i$, $P_\omega(S^i_{1:\infty}\in\cdot)=P_{\omega'}(S^i_{1:\infty}\in\cdot)$. No difference in the other parts is information for part i in the sense of clause 1, over any horizon. The same holds for interventions at later times.
- (c) The parts can nonetheless be correlated.
  - Of the 2325 irreducible {0, ½, 1} kernels on {0,1}², 23 are no-signaling.
  - Of these, 4 are correlated at equal times under π, 17 have correlated one-step transitions.
  - For the PR kernel below, $I(S^1_t;S^2_t)=0.3204$ bit.

*Recomputed* ([`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py)): 1.1-sealing ⇔ no-signaling without discrepancy; autonomy was checked via the laws of $(S^i_1,S^i_2,S^i_3)$ from every start.

### Theorem 5.3 (Every no-signaling box can be realized this way; PR)
*Status:* proved; recomputed.

Let p(a,b|x,y) be a no-signaling box with finite alphabets. Let $P_1$ and $P_2$ be irreducible "setting kernels" on the input alphabets X and Y. *[after verification, P2]* If $P_1\otimes P_2$ is irreducible and p(·,·|x,y) has full support for every (x, y), the kernel below is irreducible; otherwise the statements hold on the recurrent class. On Ω = (X × 𝒜) × (Y × ℬ) let

$$
K\big((x,a,y,b),(x',a',y',b')\big)=P_1(x,x')\,P_2(y,y')\,p(a',b'\mid x,y).
$$

Then:
- Both parts (x, a) and (y, b) are sealed.
- Under $do(X_t=(x,\cdot,y,\cdot))$ the outcomes at time t+1 have the law p(·,·|x,y). The settings can thus be chosen freely by intervention.
- Under π the two settings are independent, because they are two independent chains. The outcomes at time t+1 depend only on the settings at time t. Observing and intervening give the same correlators.

*Proof of sealing.* $K(\omega,\lbrace(x'_1,a'_1)=(u,\alpha)\rbrace)=P_1(x_1,u)\sum_{b'}p(\alpha,b'\mid x_1,x_2)=P_1(x_1,u)\,p_1(\alpha\mid x_1)$, by the no-signaling property of the box. Symmetric for part 2. ∎

**PR example with genuine self-dependence.**
- Each part is a setting bit that flips with probability ¼, plus an outcome bit. The box is PR: $a'\oplus b'=xy$, uniform marginals. 16 states.
- Checked exactly: irreducible and no-signaling. The kernel is aperiodic because of its self-loops.
- Correlators $E_{00}=E_{01}=E_{10}=1$, $E_{11}=-1$, hence **CHSH = 4** under intervention and likewise under observation.
- Both parts are sealed with e(S_i) = 1. The self-dependence is genuine: $I(Y_1;Y_0)=1-h(1/4)=0.18872$ bit, carried by the part's own setting bit.

### Theorem 5.4 (Bell)
*Status:* known; sample recomputed.

If K is locally generated, $K(\omega,\omega')=\sum_\lambda\mu(\lambda)\prod_iK_i^\lambda(\omega_i,\omega'_i)$, then for every choice of two inputs per part and ±1-valued evaluations of the next states, |CHSH| ≤ 2 (Bell 1964; Clauser et al. 1969; Fine 1982).
- Quantum boxes reach at most 2√2 (Cirel'son 1980).
- No-signaling boxes reach 4 (Popescu & Rohrlich 1994).
- The PR kernel is therefore not locally generated.

*Recomputed:* for 4 random locally generated kernels, the exact maximization over all input pairs and evaluation functions gave exactly 2. As a control, the same optimizer yields 4 (PR), 14/5 and 2 for the comparison kernels.

### Theorem 5.5 (Making (f) precise)
*Status:* proved; recomputed.

**(f1) The clauses see only the marginals.** Let K and K′ be no-signaling on Σ₁ × Σ₂, with the same marginal kernels $K_1,K_2$. Then for every part i:
- $\Pi_{S_i}(K)=\Pi_{S_i}(K')=\mathcal P_{\sigma_i}$;
- $P^K_\omega(S^i_{1:\infty}\in\cdot)=P^{K'}_\omega(S^i_{1:\infty}\in\cdot)$ for every ω;
- equal stationary marginals, equal values of $I(S^i_1;S^i_0)$, e(S_i) and $e_n(S_i)$, equal deafness.

Every quantity formed from clauses 1–3 for single parts has the same value on K and K′. The clauses therefore cannot separate local, quantum-realizable and super-quantum correlations. In particular, they cannot single out the quantum set, that is, the Tsirelson bound.

*Proof.*
- Laws of the parts: 5.2(a).
- The marginal of π on Σ_i is stationary for $K_i$. $K_i$ is irreducible because the image of an irreducible chain is irreducible; so the marginal is unique.
- Under sealing, $I(Y_1;X_0)=I(Y_1;Y_0)$, and this depends only on $(\pi_i,K_i)$. ∎

*Numbers* ([`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py)). Three kernels with the same setting kernels:

| Box | CHSH |
|---|---|
| PR | 4 |
| isotropic, v = 7/10 (quantum-realizable because v ≤ 1/√2; known: mixture of the Tsirelson box with the uniform distribution) | 14/5 |
| isotropic, v = 1/2 (local) | 2 |

- The box with v = 1/2 is demonstrably the uniform mixture of 8 deterministic local boxes.
- All clause data are equal: $\Pi_{S_i}$, marginal kernels, marginal distributions, e = 1, $I(Y_1;Y_0)=0.18872$ bit. Likewise the future laws of both parts under every intervention (3 steps, all 16 starts).
- The obvious local box "a = b" gives a kernel that is not irreducible; therefore v = 1/2 serves as the local comparison.

**(f2) The correlation is information only for a reader.** Add a reader R with $r'=a_1\oplus a_2$ (32 states).
- S₁ and S₂ remain sealed; R is not.
- Under intervention, R's future depends on the box beyond the marginals. From $x_1=x_2=1$, $a_1=a_2=0$, r = 0:
  - under PR, $R_2=1$ is certain, the law of $(R_1,R_2,R_3)$ is 7/16 : 9/16;
  - under the local box, $P(R_2=1)=3/4$.
- The future laws of S₁ and S₂ are equal under both boxes for all 32 starts.
- The correlation thus makes a difference for the future of a part that reads both, and for neither of the two parts themselves.

*Interpretation (not a theorem).* In a world of exactly two sealed parts, their correlation is information for no one. Not for the parts (f1). Not for the whole, because it has no environment and, according to the draft of 11 December, no perspective.

The correlation sits in the global kernel, that is, in a mechanism that no sealed perspective sees. If one wants to obtain the quantum set from informational notions, a principle across several perspectives is needed. A known candidate in exactly this language is "information causality" (Pawłowski et al. 2009).

### Remark 5.6 (Intersection and union)
*Status:* proved; recomputed.

Sealed coordinate sets are closed under intersection, not under union.

*Proof for the intersection.* The marginal distribution of the next $x_{S\cap S'}$ is a marginal of the laws of both parts. It thus depends only on $x_S$ and also only on $x_{S'}$. A function on a product space with this property depends only on $x_{S\cap S'}$: change the coordinates in S∖S′ and in S′∖S one after the other. ∎

*Counterexample for the union.* Three bits with $b_i'=b_i\oplus c_i$ (i = 1, 2), where $c_1$ and $c_2$ are each Bern(¼). Their coupling depends on $b_3$, the marginals do not. In addition, $b_3'=b_3\oplus{\rm Bern}(1/4)$.
- {1} and {2} are sealed, with e = 1 and $I(Y_1;Y_0)=0.18872$ bit.
- {1, 2} is not sealed.

With conditionally independent coordinates this never occurs. Then the joint next-step law of S is the product of the coordinate laws, and S is sealed exactly when every coordinate in S depends only on $x_S$; this property carries over to S ∪ S′. Recomputed on 400 random kernels: 423 pairs of sealed sets, no exception. A counterexample needs correlated transitions of the coordinates, that is, a no-signaling coupling as in 5.3.

---

## 7. S6 Deafness

### Theorem 6.1 (Deafness of the factor)
*Status:* proved; recomputed.

S is sealed exactly when for all n ≥ 1, t ≥ 0 and every initial distribution μ: $I_\mu(Y_{t+1:t+n};X_{0:t}\mid Y_t)=0$. Equivalently: $I(Y_{1:\infty};X_0\mid Y_0)=0$ under π. In particular, the transfer entropy from every environment variable to S vanishes on every horizon.

*Proof.*
- ⇒: By the Markov property, $P(Y_{t+1:t+n}\in\cdot\mid X_{0:t})=P_{X_t}(Y_{1:n}\in\cdot)$; by 1.1 this depends only on $Y_t$.
- ⇐: n = 1, t = 0, μ = π gives 1.1(c). ∎

*Remark.* Deaf does not mean uncorrelated. The environment may copy S; S "speaks" but does not hear.

*Recomputed* ([`checks/s6_taubheit.py`](checks/s6_taubheit.py)): on all 30,225 pairs, without discrepancy,

$$
\text{sealed}\iff I(Y_{1:3};X_0\mid Y_0)=0\iff I(Y_{2:3};X_{0:1}\mid Y_1)=0\quad\text{(exact)}.
$$

### Theorem 6.2 (Deafness of the window)
*Status:* proved; recomputed.

If A is sealed, then under every start, for all m:

$$
(Z_{m+1},Z_{m+2},\dots)\perp(E_0,\dots,E_m)\mid(Z_{0:m},N_{0:m}).
$$

Stronger (4.4): the trace is a function of its own i.i.d. sojourns; given these, it is independent of the excursion contents *[after verification, P9]*.

*Proof.* Given a nonempty excursion, $Z_{m+1}\sim\rho$, independently of content and past. Given $N_m=0$, $Z_{m+1}$ depends only on $Z_m$. Then the Markov property. ∎

*Recomputed:* $I(Z_1,Z_2;L_0\mid Z_0,N_0)=0$ exactly for all 25,578 sealed windows on 4 states.

### Theorem 6.3 (Deterministic dynamics)
*Status:* corrected/sharpened; proved; recomputed.

Let $K(\omega,\cdot)=\delta_{f(\omega)}$.

**Correction.** "Eventually periodic" holds for *every* part of a finite deterministic system. The content lies in the bound and in the fact that the future depends on the part's own initial state alone.

- (a) f arbitrary. A factor is sealed exactly when f maps fibers into fibers. Then $Y_t=\bar f^{\,t}(Y_0)$ is a function of $Y_0$ alone, eventually periodic, with preperiod + period ≤ |Σ|. Open factors can have longer periods, up to |Ω|.
- (b) K irreducible, hence a single cycle of length n. A nontrivial factor is sealed exactly when its fibers along the cycle are the residue classes mod d, for a divisor d of n with 1 < d < n. Then Y has the exact period d = |Σ|. **For prime n, no nontrivial factor is sealed.**
- (c) A window in a deterministic cycle is sealed exactly when it is a connected arc, that is, has exactly one entry point. Its trace then runs through the arc with period |A|.

*Proof.*
- (a) Lumpability means that $\bar f$ is well defined. Among $Y_0,\dots,Y_{|\Sigma|}$ some value repeats (pigeonhole principle); after that, the sequence is periodic.
- (b) Number the states along the cycle so that f(x) = x + 1 mod n. Lumpability means that the shift permutes the fibers. Let F be the fiber of 0 and $H\le\mathbb Z_n$ its stabilizer under shifts, with index d. The orbit F, F+1, …, F+d−1 covers $\mathbb Z_n$, since x lies in F + x. So these are all the fibers, each with n/d elements. F is a union of H-cosets with |F| = |H|, hence a single coset. Thus the fibers consist of the residue classes mod d. The converse is clear.
- (c) Deterministic rows give door rows $\delta_a$. A common door means: all entries happen at the same point; that means exactly one arc. ∎

*Recomputed* ([`checks/s6_taubheit.py`](checks/s6_taubheit.py)):
- (a) for all maps on 3, 4 and 5 states and all factors (81, 3328, 156,250 pairs): the bound is never violated. Open factors with period > |Σ|: 6, 264, 12,600.
- (b) Sealed factors of cycles: n = 3: 0, n = 4: 6 (the residue classes mod 2), n = 5: 0.
- (c) 238 windows in cycles of length 3 to 7; 110 sealed, all exactly the arcs.

### Consequence 6.4 (Perceiving requires a permeable boundary)
*Status:* proved.

If the state of the environment says anything about the future of S beyond what S's present already says, then S is not sealed. This is the contrapositive of 6.1, quantitatively: $I(Y_{1:\infty};X_0\mid Y_0)>0$. For the window, correspondingly, Δ(A) > 0.

---

## 8. S7 No sharp transition in the finite

### Theorem 7.1 (Continuity)
*Status:* proved; corrected; recomputed.

Let 𝒦 be the set of irreducible kernels on Ω.
- (a) On 𝒦, π is a rational function of the entries with nonvanishing denominator, hence real-analytic. This is the Markov chain tree theorem (known: Leighton & Rivest 1986; Anantharam & Tsoucas 1989). Likewise G, H, $T_A$ and $\pi_A$ are rational, since $\det(I-K_{BB})\neq0$ (Cramer's rule).
- (b) h(K), $h(T_A)$, Δ(A), D(A), $C_h(A)$ and $F_A$ are continuous on 𝒦; e(A) is continuous where its denominator is positive. $F_A$ is an infinite sum; it is continuous because of identity 3.1: $F_A=h(K)/\pi(A)-h(T_A)$ is a finite expression. On every stratum with fixed zero pattern, h(K), $h(T_A)$, Δ, D and $F_A$ are real-analytic where the denominators are positive; $C_h$ is continuous there, but not necessarily analytic *[after verification, P3]*.
- (c) e(S) is continuous on $\lbrace I(Y_1;X_0)>0\rbrace$. At the iid set $\lbrace I(Y_1;X_0)=0\rbrace$ it **cannot be extended continuously**: the limit depends on the direction.
- (d) **Correction:** the door capacity $C_{\rm door}$ is **not continuous**. Its input alphabet {x : K(x,A) > 0} jumps when an entry goes to 0.

*Proof.*
- Entropy and mutual information are continuous functions of finitely many probabilities; x log x is continuous on [0, 1]. Compositions with the rational maps from (a) are continuous.
- The capacity is continuous in the channel matrix, by Berge's maximum theorem: the maximum of a jointly continuous function over the compact simplex. $C_h$ is the capacity of the continuous matrix H.
- (c) and (d) by the examples. ∎

*Examples* ([`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py) → [`checks/out_s7_stetigkeit.txt`](checks/out_s7_stetigkeit.txt)).

1. **Family $K_\varepsilon$**, window A = {a₁, a₂}. Transitions:
   - a₁ → {a₂, x} with ½ each; a₂ → {a₁, x} with ½ each;
   - x → a₂ with ε, x → y with 1−ε; y → a₁.

| ε | $C_{\rm door}$ | $C_h$ | Δ | D | e(A) | $F_A$ |
|---|---|---|---|---|---|---|
| 1/2 | 1 | 0.32193 | 0.25163 | 1 | 0.80540 | 0.68872 |
| 1/10 | 1 | 0.054837 | 0.050633 | 0.46900 | 0.96852 | 0.50073 |
| 1/100 | 1 | 0.0053242 | 0.0050069 | 0.080793 | 0.99722 | 0.36182 |
| 1/1000 | 1 | 5.309·10⁻⁴ | 5.001·10⁻⁴ | 0.011408 | 0.99973 | 0.33730 |
| 10⁻⁶ | 1 | 5.0–7.2·10⁻⁷ (BA bounds) | 5.0·10⁻⁷ | 2.14·10⁻⁵ | → 1 | 0.33334 |
| 0 | **0** | 0 | 0 | 0 | 1 | 0.33333 |

   At ε = 0, A is sealed; for every ε > 0, A is open. $C_{\rm door}$ jumps from 1 to 0, all other quantities are continuous. As a graded measure, therefore, the door capacity is not suitable, but Δ, D or $C_h$ are.

2. **Direction dependence at the iid set.** State (s, e) with $P(s'=1\mid s,e)=1/2+\alpha(s-1/2)+\beta(e-1/2)$ and e′ ~ Bern(½). For (α, β) = t·(1,1), t·(1,2) and t·(2,1) with t → 0, e(S) tends to 1/2, 1/5 and 4/5; at t = 10⁻⁴ the values are 0.5, 0.2 and 0.79999999.

### Theorem 7.2 (Sealing as an exceptional set; the threshold is a stipulation)
*Status:* proved; recomputed by example.

- (a) For fixed σ or A, respectively, the set of kernels with sealed S is a real-algebraic subset of 𝒦. For the factor it is given by linear equations (lumpability), for the window by quadratic ones (2×2 minors of $K_{BA}$). It is closed in 𝒦. If S is not trivially sealed (factor with a fiber of at least 2 states; window with |A|, |B| ≥ 2), it is nowhere dense and a Lebesgue null set.
- (b) Let σ be non-injective. Let N be the set of kernels in which two different states of the same fiber coincide for S. N is a closed algebraic null set.
  - On 𝒦∖N, $\Pi_S$ is the partition into singletons, so is 𝓑, and S is open. All structural invariants of clauses 1 and 3 are constant there.
  - e(S) is continuous there, comes arbitrarily close to 1 (example below) and takes the value 0 (when Y_{t+1} depends only on the environment); so for every θ ∈ (0,1) there are kernels on both sides of the threshold in 𝒦∖N *[after verification, P4]*.
  - Every threshold θ ∈ (0,1) thus cuts through kernels with the same clause-1/3 structure. Only the exact case e = 1 is distinguished, equivalently $\Pi_S=\mathcal P_\sigma$. For the window the same holds with $\Pi_A$, Δ and e(A).

*Proof.*
- (a) A nonvanishing polynomial vanishes only on a null set with empty interior. The open set of strictly positive kernels is dense in 𝒦; kernels with zeros themselves form a null set. That the polynomial does not vanish is shown in each case by an open example kernel.
- (b) "ω ~ ω′" is a finite set of polynomial equations. Orthogonality on words of length ≤ n−1 suffices. It contains the nontrivial linear equation $K(\omega,F_{s'})=K(\omega',F_{s'})$. N is a finite union over pairs, hence closed and a null set. On 𝒦∖N, $\Pi_S$ is by definition the partition into singletons. 𝓑 ⊑ Π_S holds, and $\Pi_S\neq\mathcal P_\sigma$. ∎

*Example* ([`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py), part 3): $P(s'=1\mid s,e)=1/4+s/2+c(2e-1)/8$; e keeps its value with probability ¾.

| c | e(S) |
|---|---|
| 0 | 1 (sealed; $\Pi_S=\mathcal P_\sigma$) |
| 1/1000 | 0.99999968 |
| 1/100 | 0.99996815 |
| 1/10 | 0.99682968 |
| 1/4 | 0.98066088 |
| 1/2 | 0.92875100 |
| 1 | 0.78335538 |

For all c > 0, $\Pi_S$ and 𝓑 remain the same partition into singletons.

### Theorem 7.3 (Maximum criterion)
*Status:* "well defined and unique" refuted; recomputed.

Let the candidate boundaries be the coordinate sets of a product space, and let the criterion be e(S). "Local maximum" means: larger than all neighbors that arise by adding or removing one coordinate.

- (a) The whole always has e = 1, since I(X₁;X₀)/I(X₁;X₀). It must be excluded by stipulation.
- (b) Local maxima are in general not unique and can be **incompatible**: overlapping without one lying inside the other.
  - Three bits, everything mod 2: $b_1'=b_2+n_1$, $b_2'=b_1+b_3+n_2$, $b_3'=b_2+n_3$, noise 1/8 each. Then e({1,2}) = e({2,3}) = 0.55633, all neighbors have e = 0. Two strict local maxima overlap in {2}; the global maximum is a tie.
  - With broken symmetry ($n_3$ = ¼) both remain strict local maxima, with 0.51761 and 0.32394.
  - 300 random kernels on 3 bits: in 298 there are at least two strict local maxima, in 281 they are incompatible. The global maximum was unique in all 300.
- (c) Ties occur, for instance, when several candidates are exactly sealed, or through symmetry as in (b) *[after verification, P5]*. Example: $b_2$ autonomous, $b_1$ and $b_3$ driven by $b_2$.
  - Then e = 1 for {2}, {1,2} and {2,3}.
  - Only {1,3} is a strict local maximum, with e = 0.34511.

Consequence *[after verification, P5]*: "perspectives = local maxima" does not yield a decomposition in general. The global maximum was unique in all samples (here 300, in the verification 12,000 kernels), but lies almost always at a largest possible proper subset: for three bits in 934 of 1000, for four bits in 300 of 300 kernels. The self-share grows with the size of the part. Exact sealing does not force a tie: in the verifier's example ([`../verification/theory_code/c5_schnitt.py`](../verification/theory_code/c5_schnitt.py)), {2} is exactly sealed and e({2}) = 1 is the unique global maximum. Uniqueness of the global maximum is only observed, not proved.

This is not an objection to IIT itself. IIT maximizes φ (integration), not the self-share e.

---

## 9. Optional: trace order (A ⊆ A′)

*Status:* O.1 known; O.2 proved; O.3 refuted; all recomputed ([`checks/opt_spurordnung.py`](checks/opt_spurordnung.py)).

- **O.1 (Tower property).** $T_A(T_{A'}(K))=T_A(K)$ for A ⊆ A′. Known for stochastic complements (Meyer 1989) and induced chains. Recomputed for all 83,700 triples (kernel, A, A′) on 4 states.
- **O.2 (Inheritance).** If A is sealed in K, then A is sealed in every intermediate trace $T_{A'}$ with A ⊆ A′, with the same door.
  *Proof:* for x ∈ A′∖A, the first A-state of the trace chain on A′ is the same as in K, so $h^{T_{A'}}_x=h^K_x=\rho$. ∎
  Recomputed in 69,756 cases.
- **O.3 (No monotonicity, no converse).**
  - A can be sealed in $T_{A'}$ without being sealed in K. Example: 4-cycle, A = {0, 2}, A′ = {0, 1, 2}.
  - The sealing of A′ does not imply that of A, nor conversely.
  - On 4 states, 13,944 cases each. They have a structural cause: windows with |B| = 1 are trivially sealed there.

Interpretation. A perspective that is sealed in the full dynamics stays sealed in every coarser trace world that contains it. A trace world can, however, feign sealing, because it hides the states outside A′.

---

## 10. What is known, what may be new, where I suspect prior work

**Known** (sources below):
- strong and weak lumpability (Kemeny–Snell; Rubino–Sericola);
- probabilistic bisimulation and coarsest lumpability (Larsen–Skou; Buchholz; Derisavi et al.);
- equivalence of probabilistic automata (Tzeng);
- stochastic complement, trace chain and tower property (Meyer; Hoffman et al.);
- Kac's lemma and cycle formula;
- Abramov's formula; Ekroot–Cover (return trajectory, checked) and Kafsi et al. 2013 (trajectory entropy as a linear combination of local entropies, corresponds to step (i), checked);
- interventional information flows versus transfer entropy (Ay–Polani 2008, checked; Lizier–Prokopenko);
- Bell, CHSH, Fine, Tsirelson, Popescu–Rohrlich;
- Markov chain tree theorem; Blahut–Arimoto; regeneration times (Asmussen).

**To my knowledge new in this form.** Not researched; the parallel literature review should settle this.
- The reading of clauses 1+3 as trace equivalence, with sealing = strong lumpability for the factor and = rank 1 of $K_{BA}$ for the window. The building blocks are elementary. I suspect the rank-1 condition is in the aggregation literature ("exact aggregation", rank-1 coupling, single entry points), but have not found it.
- The equality case of the Abramov bound for trace chains as a path condition (3.2), and identity 3.1 in the form "experienced + forgotten". In substance it is Abramov plus the chain rule; I consider it folklore.
- 4.4: disjoint sealed windows have independent traces for a fixed start, and the contrast with 5.3. *[after verification]* For two windows the core is known from ion-channel kinetics (Bruno et al. 2005). The independence is a direct consequence of the regeneration structure. As a statement about perspectives I have not come across it.
- 5.5: That the clauses do not single out the quantum set is in substance the message of Popescu–Rohrlich 1994 (no-signaling does not give Tsirelson). Only the translation is new: sealing *is* no-signaling.
- 6.3(b): characterization of sealed factors of deterministic cycles. Elementary group theory.

---

## 11. Gaps and open points

1. **Clause 2 for the window.** e(A) needs a reference distribution of the environment; here it is $\pi_B$, a stipulation. The equivalence e(A) = 1 ⇔ sealed holds for every reference with full support; the numerical values do not. A justification for why $\pi_B$ in particular is missing.
2. **Whole future.** $e_\infty(S)=\lim I(Y_{1:n};Y_0)/I(Y_{1:n};X_0)$ is defined and computable as a limit. I have not examined monotonicity in n or a closed form. Only e₁ has been computed; e₂ only with respect to the equivalence.
3. **Search spaces.** The exhaustive checks cover only n ≤ 4 with entries in {0, ½, 1}, plus random samples up to n = 7 and special examples (6, 16, 32 states). How small an example with $\Pi_S\neq\mathcal B$ can be was open here: there is none up to 4 states in the half class, and there is one with 6 states. *[after verification, P10]* The smallest example has five states (Example 1.3).
4. **Remainder bound in S3.** It is proved, but evaluated in the random kernels with mpmath, not in interval arithmetic. For the {0, ½, 1} kernels, the comparison is exactly rational except for the bound.
5. **Bell control.** It is a sample of 4 kernels. The theorem itself is known.
6. **Literature.** I checked Ekroot–Cover, Kafsi et al. and Ay–Polani bibliographically. All other sources are cited from memory; chapter and page references are provisional.
7. **Not treated.**
   - Clause 4 (Self-image).
   - Infinite systems: in the thermodynamic limit, genuine transitions could occur. 7.1 and 7.2 hold only in the finite.
   - Non-Markov observation (coarse-graining after Barandes, point 2 of 14 December).
8. **Interpretations.** "External memory", "speaks, does not hear" and "correlation is information for no one" are interpretations. The theorems stand without them.

---

## 12. Check scripts (`checks/`)

| Script | Output | checks |
|---|---|---|
| [`checks/lib.py`](checks/lib.py) | – | exact linear algebra over ℚ, stationary distribution, trace and hitting kernel, trace equivalence, bisimulation, entropies (mpmath 50 digits), exact independence tests, Blahut–Arimoto, trace prefix laws |
| [`checks/s1_faktor.py`](checks/s1_faktor.py) | [`checks/out_s1_faktor.txt`](checks/out_s1_faktor.txt) | 1.1–1.4 |
| [`checks/s2_fenster.py`](checks/s2_fenster.py) | [`checks/out_s2_fenster.txt`](checks/out_s2_fenster.txt) | 2.1–2.4, 3.3, counterexamples 4-cycle |
| [`checks/s3_vergessen.py`](checks/s3_vergessen.py) | [`checks/out_s3_vergessen.txt`](checks/out_s3_vergessen.txt) | 3.1, 3.2, numbers of 14 December, enumeration with remainder bound |
| [`checks/s4_abwechselnd.py`](checks/s4_abwechselnd.py) | [`checks/out_s4_abwechselnd.txt`](checks/out_s4_abwechselnd.txt) | 4.1–4.4 |
| [`checks/s5_gleichzeitig.py`](checks/s5_gleichzeitig.py) | [`checks/out_s5_gleichzeitig.txt`](checks/out_s5_gleichzeitig.txt) | 5.1–5.6, PR kernel, reader, Bell sample |
| [`checks/s6_taubheit.py`](checks/s6_taubheit.py) | [`checks/out_s6_taubheit.txt`](checks/out_s6_taubheit.txt) | 6.1–6.3 |
| [`checks/s7_stetigkeit.py`](checks/s7_stetigkeit.py) | [`checks/out_s7_stetigkeit.txt`](checks/out_s7_stetigkeit.txt) | 7.1–7.3 |
| [`checks/opt_spurordnung.py`](checks/opt_spurordnung.py) | [`checks/out_opt_spurordnung.txt`](checks/out_opt_spurordnung.txt) | O.1–O.3 |

The computations were run with the claude-science code tool in the container, each run in its own kernel. Run times: between 5 s and 94 s per script. Every output file is newer than its script.

---

## Sources

Checked (bibliographically, in this session):
1. Ekroot, L., Cover, T. M. (1993). The entropy of Markov trajectories. *IEEE Trans. Inf. Theory* 39(4), 1418–1421. https://doi.org/10.1109/18.243461
2. Kafsi, M., Grossglauser, M., Thiran, P. (2013). The entropy of conditional Markov trajectories. *IEEE Trans. Inf. Theory* 59(9), 5577–5583. https://doi.org/10.1109/TIT.2013.2262497
3. Ay, N., Polani, D. (2008). Information flows in causal networks. *Advances in Complex Systems* 11(1), 17–41. https://doi.org/10.1142/S0219525908001465
4. Lizier, J. T., Prokopenko, M. (2008). Differentiating information transfer and causal effect. arXiv:0812.4373.

Taken from the literature review of 14 December: Meyer 1989 (stochastic complementation), Abramov 1959, Hoffman et al. (trace chain), Bertschinger et al. 2008, Albantakis et al. 2023 (IIT 4.0).

Cited from memory, not checked:
- Kemeny, J. G., Snell, J. L. (1960). *Finite Markov Chains*. Van Nostrand. (ch. VI: lumpability)
- Rubino, G., Sericola, B. (1989). On weak lumpability in Markov chains. *J. Appl. Probab.* 26.
- Larsen, K. G., Skou, A. (1991). Bisimulation through probabilistic testing. *Information and Computation* 94(1).
- Buchholz, P. (1994). Exact and ordinary lumpability in finite Markov chains. *J. Appl. Probab.* 31.
- Derisavi, S., Hermanns, H., Sanders, W. H. (2003). Optimal state-space lumping in Markov chains. *Inf. Process. Lett.* 87(6).
- Tzeng, W.-G. (1992). A polynomial-time algorithm for the equivalence of probabilistic automata. *SIAM J. Comput.* 21(2).
- Kac, M. (1947). On the notion of recurrence in discrete stochastic processes. *Bull. AMS* 53.
- Schreiber, T. (2000). Measuring information transfer. *Phys. Rev. Lett.* 85.
- Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. *Physics* 1.
- Clauser, J. F., Horne, M. A., Shimony, A., Holt, R. A. (1969). *Phys. Rev. Lett.* 23.
- Fine, A. (1982). Hidden variables, joint probability, and the Bell inequalities. *Phys. Rev. Lett.* 48.
- Cirel'son, B. S. (1980). Quantum generalizations of Bell's inequality. *Lett. Math. Phys.* 4.
- Popescu, S., Rohrlich, D. (1994). Quantum nonlocality as an axiom. *Found. Phys.* 24.
- Pawłowski, M., et al. (2009). Information causality as a physical principle. *Nature* 461.
- Leighton, F. T., Rivest, R. L. (1986). Estimating a probability using finite memory. *IEEE Trans. Inf. Theory* 32. Anantharam, V., Tsoucas, P. (1989). A proof of the Markov chain tree theorem. *Stat. Probab. Lett.* 8.
- Asmussen, S. (2003). *Applied Probability and Queues*, 2nd ed., Springer (regenerative processes).
- Blahut, R. (1972); Arimoto, S. (1972), channel capacity, *IEEE Trans. Inf. Theory* 18.
