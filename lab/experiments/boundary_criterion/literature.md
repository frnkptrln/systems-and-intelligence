# Literature check: what is known and what was not found

As of 15 December 2026. Checked against the section "Definition" of [`README.md`](README.md#definition); the literature review of 14 December 2026 (not in this repository; hereafter "the earlier review") was used as well, and its sources were not searched for again.

**Verdicts:** *known* (stated as such in the literature) · *known in substance* (the core is stated there; the wording or the framework differs) · *variant* (a related quantity or statement, not the same one) · *not found* (with a note of what was searched for, and where).

**Reading depth** is given in square brackets with every reference: [FT] full text · [EX] excerpts (pages or sections named) · [AB] abstract only · [NR] not read, cited only as given in the named source · [ER] taken from the earlier review.

Sections headed "Verification note" are my own recomputations, not literature.

---

## Overview

| Statement | Verdict | Main references |
|---|---|---|
| Def. cl. 1: Effect as an interventional difference | known in substance | Ay & Polani 2008 (via Lizier & Prokopenko 2010); Janzing et al. 2013; IIT 4.0 |
| Def. cl. 2: Perspective as a partition by the law of the future | known in substance | Chalupka et al. 2016, Def. 2; Rosas et al. 2024 (υ-machine) |
| Def. cl. 3: sealed | known (Markov case) | Bertschinger et al. 2008; Geiger & Temmel 2014 |
| Self-share e(S) | variant | Krakauer et al. 2020 (A*, nC); Seth 2010 |
| S1 chain of equivalences | known | Geiger & Temmel 2014, Thm 9; Rosas et al. 2024, Lemma 4, Prop. 4 |
| S1 perspective = trace equivalence, coarser than bisimulation | known / known in substance | Kiefer & Tang 2020; Bian & Abate 2017; Doyen et al. 2008; Bernardo 2007 |
| S2 outside states ↔ hitting distribution | known in substance | Hoffman et al. (Traces), App. Thm 2.1 after Revuz; Meyer 1989 §3 |
| S2 "a single door" | known in substance | Colquhoun & Hawkes 1987; Bruno et al. 2005; Marek & Mayer 2002, Thm 7.3 |
| S2 observational version weaker | not found | closest: Chalupka et al. 2016; Rosas et al. 2024; Vimeney 2026 |
| S3 entropy decomposition | known in substance (consequence of Abramov); not found explicitly | Abramov 1959 [ER]; Ekroot & Cover 1993, Thm 1 |
| S4 block structure e_ij ρ_jᵀ | known in substance | Marek & Mayer 2002, Thm 7.3, Rem. 7.5, §8 |
| S4 window sequence is Markov | variant | ion-channel literature (two aggregates) |
| S5 all factors sealed ⇔ no-signaling | known | Levin & Peres 2017 (Markovian coupling); Barandes et al. 2026, Eqs. 22–24; Jenčová & Plávala 2020 |
| S5 PR box realizable | known | Plávala & Ziman 2020; Jenčová & Plávala 2020 |
| S5 quantum set not singled out | known in substance, with a counter-position | Barandes et al. 2026 (§2.2 in favor; main theorem, under additional assumptions, against); ben42-01, Ex. 13 |
| S5 correlation "information for none" | variant | Barrett et al. 2005 [AB] |
| S6 no information about the rest | known in substance | Bertschinger et al. 2006/2008; Barnett & Seth 2023 |
| S6 deterministic ⇒ eventually periodic | known (trivial) | Kůrka 2009, Thm 5; Schüle & Stoop 2012, Cor. 2 |
| S7 continuity, threshold, maximum | known in substance; exclusivity thesis not found | IIT 4.0; Krakauer et al. 2020; Kolchinsky & Wolpert 2018; Fekete et al. 2016 |
| Automata: blocking word ⇔ almost equicontinuous | known | Kůrka 1997 (via Kůrka 2009, Thm 4) |
| Automata: state-dependent walls | known | Kůrka 2009, Ex. 7, 17; Schüle & Stoop 2012 |
| Automata: compartments eventually periodic | known (finite compartments); nuance (semi-infinite) | Schüle & Stoop 2012, Cor. 2; Chemlal 2019, Prop. 4; Kůrka 2009, Ex. 22 |

---

## Definition (clauses 1–3, self-share)

### Clause 1 – Effect as an interventional difference

**Verdict:** known in substance.

**References:**
- Lizier & Prokopenko 2010, EPJ B 73:605–615 [FT, arXiv 0812.4373]: the Ay–Polani information flow, Eq. (9), defined through imposed values (interventions) and set apart from transfer entropy; in rule 54 the background domains are "highly causal" while the transfer entropy vanishes.
- Ay & Polani 2008, ACS 11:17–41 [NR, as cited in Lizier & Prokopenko].
- Janzing et al. 2013, Ann. Stat. 41:2324–2358 [AB]: causal strength as the relative entropy between the old and the new distribution after the "destruction" of edges by interventions; transfer entropy, directed information and information flow violate the postulates.
- Albantakis et al. 2023 (IIT 4.0), PLOS Comput. Biol. 19:e1011465 [EX, arXiv 2212.14787]: the transition matrix as p(ū|u) = p(ū|do(u)), Eqs. (1)–(2).

**Rationale:** Defining effect through interventions is standard in causal information theory. What is new, if anything, is the tie to the future of a part.

### Clause 2 – Perspective as a partition of the world states by the part's interventional law of the future

**Verdict:** known in substance.

**References:**
- Chalupka, Eberhardt & Perona 2016, "Multi-Level Cause-Effect Systems", AISTATS, PMLR 51:361–369 [EX from the full text, arXiv 1512.07942]: Def. 2, the Fundamental Causal Partition: i₁ ~ i₂ ⇔ P(j | man(i₁)) = P(j | man(i₂)) for all j; Thm 7/13 (Causal Coarsening); Thm 9/12 (the coarsest partition that reproduces P(j | man(i)) without loss). With i = world state and j = the part's future, this is the perspective.
- Chalupka, Eberhardt & Perona 2017, Behaviormetrika 44:137–164 [EX]: Def. 1 (observational), Def. 3 (causal partition), Thm 7 (CCT).
- Rosas et al. 2024, "Software in the natural world" [EX, arXiv 2402.09090v2, pp. 1, 6, 8, 22, 26–29]: The υ-machine is the model of the macro process built from the micro history (Table I, p. 22). For Markovian micro dynamics, its partition is the observational counterpart of the perspective. The formal definition of the υ causal states was not in the excerpt read.

**Rationale:** The partition "same law of the future of the target variable" is established as the causal partition (Chalupka) and as the causal-state partition (computational mechanics, Rosas). For a Markov chain with π > 0, the interventional and the observational one-step conditions coincide (verification note 1).

### Clause 3 – sealed: no distinction in the environment counts

**Verdict:** known in the Markov case (strong lumpability, informational closure; details under S1).

**References:**
- Bertschinger, Olbrich, Ay & Jost 2008, Biosystems 91:331–345 [EX, SFI working paper 06-10-035]: information flow IF(E→S) = MI(S_{n+1} : E_n | S_n); informational closure; "A simple possibility to achieve informational closure is to decouple".
- Bertschinger et al. 2006, "Information and closure in systems theory" (edited volume, pp. 9–21) [AB].
- IIT 4.0 [EX], Eq. (3): units outside are fixed in their current state as background. *Distinction:* IIT fixes the environment; clause 3 requires independence from every state of the environment.
- Markov blankets (Pearl; Friston 2013; Bruineberg et al. 2021; Biehl et al. 2021) [ER, not reread here]. *Distinction:* Conditional independence of inside and outside given the blanket is not the same as dynamical independence of the part's future from the rest.

### Self-share e(S) = I(Y_{t+1}; Y_t) / I(Y_{t+1}; X_t)

**Verdict:** variant. The quotient itself was not found.

**References:**
- Krakauer, Bertschinger, Olbrich, Flack & Ay 2020, Theory Biosci. 139:209–223 [FT, arXiv 1412.2447v1]: the decomposition I(S_n, E_n; S_{n+1}) = I(S_{n+1}; S_n) + I(S_{n+1}; E_n | S_n) with A* = I(S_{n+1}; S_n) (autonomy) and nC = I(S_{n+1}; E_n | S_n) (non-closure). If E is the rest of the world, then e = A*/(A* + nC). Individuality is explicitly not taken to be binary.
- Seth 2010, Artificial Life 16:179–196 [AB]: G-autonomy as the gain in prediction from the system's own past relative to the environment. The information-theoretic form ga(Y|Z) = I(Y_t : Y_t⁻ | Z_t⁻) is given in Barnett & Seth 2023, p. 25 [EX]. This is a difference measure, not a quotient measure.
- Barnett & Seth 2023, Phys. Rev. E 108:014304 [EX, arXiv 2106.06511v2]: dynamical dependence T(X→Y|E) as a continuous measure.

**Searched:** In the works named, and by web search (Parallel), alphaXiv and Consensus, for a normalized share of self-prediction in the total prediction. Not found.

**Verification note 2:** e is undefined (0/0) when I(Y_{t+1}; X_t) = 0 and is not continuous near such kernels. The "⇔ e = 1" in S1 presupposes I(Y_{t+1}; X_t) > 0.

---

## S1 – Factor

### (a) sealed ⇔ strongly lumpable ⇔ I(Y_{t+1}; X_t | Y_t) = 0 ⇔ e = 1

**Verdict:** known. The last equivalence follows trivially from the chain rule, provided I(Y_{t+1}; X_t) > 0.

**References:**
- Geiger & Temmel 2014, J. Appl. Probab. 51:1114–1132 [FT, arXiv 1212.4375v6]: Def. 7 (strong k-lumpability: Markov for every initial distribution); Thm 9: H(Y_k | Y_[k−1], X_0) = H(Y_k | Y_[0,k−1]) ⇔ strongly k-lumpable. For k = 1 this is I(Y_1; X_0 | Y_0) = 0 ⇔ strongly lumpable. Assumptions: irreducible, aperiodic, stationary, μ > 0. Ex. 29 (after Kemeny–Snell, p. 139): weakly but not strongly lumpable.
- Rosas et al. 2024 [EX, pp. 26–28]: Lemma 4 (citing Geiger–Temmel Thm 9 & Prop. 6); Prop. 4: strongly lumpable ⇒ informationally closed, and closed and Markov ⇒ strongly lumpable; **Counterexample 6:** informationally closed, macro process Markov of order 2, not strongly lumpable (at order 1).
- Kemeny & Snell, Finite Markov Chains, §6.3 [NR, as cited in Geiger–Temmel, Rosas, Atay et al.].
- Pfante et al. 2014, Adv. Complex Syst. 17:1450007 [AB]. According to Geiger 2026 (survey, Comput. Sci. Rev., Art. 100802) [EX, arXiv 2204.13896], footnote 4, strong lumpability, together with its information-theoretic characterization for k = 1, is called "information closure" there.
- Atay et al. 2016, Discontinuity Nonlinearity Complex. 5:313–339 [EX, arXiv 1606.05665]: "informational closure implies Markovianity of the macrolevel …, but not vice versa".
- Banisch 2016, Markov Chain Aggregation for Agent-Based Models [EX]: The information flow vanishes under strong lumpability, but not ("in most situations") under weak lumpability.
- Görnerup & Jacobi 2008, Adv. Complex Syst. 11:1–16 [AB + Figs. 3–4 from arXiv nlin/0703034]: "Markov projections". In the direct product, either of the two automata can be projected away; in the semidirect product, only the dependent (enslaved) one, i.e., only the projection onto the independent automaton is Markovian. This is the same distinction as that between a sealed and a non-sealed factor.
- Tsiokos 2026, "To Cast a Stone with Six Birds …" (preprint, no DOI) [AB]: The closure deficit CD_τ = I(X_t; Y_{t+τ} | Y_t) vanishes for lumpable coarse-grainings and, given a positive stationary distribution, only for them.

**Nuance:** Informational closure in the sense of Bertschinger and Rosas conditions on the part's whole past and is therefore weaker than "sealed" (Rosas, Counterexample 6). S1 uses the one-step condition given Y_t; that is exactly Geiger–Temmel, k = 1.

**Verification note 1:** For k = 1, π > 0 suffices, which finite irreducible chains satisfy automatically; aperiodicity is not needed. Because every world state has positive weight, the interventional and the observational one-step conditions coincide for factors.

### (b) Perspective partition = probabilistic trace equivalence, coarser than bisimulation, in general not lumpable

**Verdict:** known (bisimulation ⊆ trace equivalence; bisimulation = ordinary lumpability). "Perspective = trace equivalence" is known in substance as state equivalence of labeled Markov chains.

**References:**
- Kiefer & Tang 2020, "Comparing Labelled Markov Decision Processes" [EX, arXiv 2009.11643]: "Probabilistic bisimilarity … is finer than trace equivalence"; the counterpart for Markov chains, they say, is lumpability (Kemeny–Snell).
- Bian & Abate 2017, FoSSaCS, LNCS, pp. 321–337 [EX, arXiv 1701.04547]: Thm 6, ε-trace equivalence does not imply ε-bisimulation; Fig. 1 shows states at trace distance 0 that are not bisimilar for any ε.
- Buchholz 1994, J. Appl. Probab. 31:59–75 [AB, beginning]; Katoen, VTSA 2011 slides [EX]: "Probabilistic bisimulation coincides with … (ordinary) lumpability".
- Bernardo 2007, J. Log. Algebr. Program. 72:3–49 [EX]: Markovian testing and trace equivalence induce aggregations that are "strictly coarser than ordinary lumping" and nevertheless exact (T-lumpability, in the framework of action-labeled CTMCs).
- Larsen & Skou 1991, Inf. Comput. 94:1–28 [NR; as cited in Kiefer & Tang, Bernardo].
- Doyen, Henzinger & Raskin 2008, Int. J. Found. Comput. Sci. 19:549–563 [AB]: Equivalence of labeled Markov chains (equal probability for every finite observation sequence) is decidable in polynomial time, by reduction to probabilistic automata.
- Tzeng 1992, SIAM J. Comput. 21:216–227 [AB of the conference version, FOCS 1989]: equivalence of probabilistic automata in O((n₁+n₂)⁴).
- Jaeger 2000, Neural Comput. 12:1371–1398 [AB + introduction, author's version with an erratum to Thm 6]: HMM equivalence via linearly dependent processes and OOMs.
- Rogers & Pitman 1981, Ann. Probab. 9:573–582 [AB]: a sufficient condition for a function of a Markov process to be Markov. Touches on weak lumpability, not on the core of S1.

**Rationale:** If the trace-equivalence partition (compatible with the labels) were lumpable, it would be a bisimulation and would lie within bisimilarity. Where it is strictly coarser, it is therefore not lumpable (verification note, logical consequence). Doyen et al. and Tzeng imply that the perspective partition is computable in polynomial time (my inference).

**Homonymy:** "Trace" in S1 (trace equivalence: distributions over observation sequences) is not the same as "trace" in Hoffman et al. (trace chain: the chain induced on a window, S2).

---

## S2 – Window

### (a) Outside states coincide for A ⇔ same hitting distribution on A

**Verdict:** known in substance.

**References:**
- Hoffman, Prakash & Chattopadhyay, "Traces of Consciousness" (preprint, Preprints.org v1 2024; read: the version of 5 September 2025, submitted to *Entropy*) [EX, pp. 1, 3, 8–11, 13, 34, 37, 46]: App. Thm 2.1, which the authors present as a small extension of Exercise 1.3.13 in Revuz: The trace chain has kernel Π_A and initial measure ν_A = normalized νP^{S_A}, Eq. (A18); Def. 2.2 "trace chain, or the chain induced on A".
- Meyer 1989, SIAM Rev. 31:240–272 [FT, author's PDF]: Def. 2.1 (stochastic complement); Thm 2.1–2.3; §3 probabilistic interpretation (censored chain).
- Revuz 1984, Markov Chains, Exercise 1.3.13 [NR; as cited in Hoffman et al.].
- Zhao & Liu 1996, J. Appl. Probab. 33:623–629 [AB + introduction]: "censored (watched) Markov chain" as the best augmentation. Terminology only, nothing on (a).
- Grassmann & Heyman 1990, J. Appl. Probab. 27:557–576 [AB]: block-structured chains with repeating rows. Nothing on (a) in the abstract; full text not read.

**Rationale:** The initial measure of the trace chain is the hitting distribution. So the window's law of the future, started from an outside state, is determined by that state's hitting distribution; the equivalence follows in one line.

### (b) "A single door": A sealed ⇔ K(x,·)|_A = K(x,A)·ρ for all x ∉ A; then T_A = K_AA + (K_AB 𝟙)ρᵀ

**Verdict:** known in substance, as the rank-1 or gateway condition of channel kinetics and as the exactness condition of the IAD methods. The formula for T_A was not found explicitly; it follows directly (verification note 3). The condition was not found formulated as a criterion for the sealing of a window.

**References:**
- Colquhoun & Hawkes 1987, Proc. R. Soc. Lond. B 230:15–52 [EX, OCR]: Correlations require at least two indistinguishable closed and two open states; in the counterexample, "every opening must start with the same (3→2) transition", and whatever follows this transition must not depend on what preceded it.
- Bruno, Yang & Pearson 2005, PNAS 102:6326–6331 [EX, PMC1088360]: rank R = rank(Q_oc); if open and closed dwell times are uncorrelated, then f_oc = f_o f_c, which every rank-1 model satisfies; "single gateway state … an individual Markov state has no memory". Crossref lists a correction (10.1073/pnas.0504002102, June 2005); it was not opened. No numbers are taken over from the article.
- Fredkin & Rice 1985, J. Res. Natl. Bur. Stand. 90:517 ff. [EX]: Theorem A (rank bound). Fredkin & Rice 1986, J. Appl. Probab. 23:208–214 [AB].
- Fredkin, Montal & Rice 1985 (Berkeley conference volume, no DOI) [NR; Bruno et al. cite it as the source of the rank-1 statement].
- Labarca, Rice, Fredkin & Montal 1985, Biophys. J. 47:469–478 [AB, PubMed]: minimum number of entry and exit states.
- Marek & Mayer 2002, Appl. Math. 47:139–156 [FT, dml.cz]: Thm 7.3 (from Marek & Mayer 2001, Int. J. Differ. Equ. 3:301–313 [NR]): If all off-diagonal blocks of block row j lie in the image span{f_j}, the SPV algorithm yields the exact stationary distribution in its second step. Rem. 7.5: the special case of a single entry state. §8: the KMS and Vantilborgh methods are exact for rank-1 off-diagonal blocks with the same image in each row. B is column-stochastic there; for K = Bᵀ this means K_{A_i A_j} = w_ij f_jᵀ.

### (c) The observational version (excursion uninformative given the exit) is weaker than the interventional one

**Verdict:** not found.

**Searched:** Parallel web search (among others: censored/watched chain with observational/interventional; excursion informative exit state; trace chain intervention), alphaXiv (Rosas 2024, Chalupka 2016), Consensus (one query).

**Closest:**
- Chalupka et al. 2016, Causal Coarsening Theorem: The causal partition is generically a coarsening of the observational one.
- Rosas et al. 2024, p. 6: Causal closure gives counterfactual guarantees only when X describes a fully observed system; otherwise, only in the Granger sense.
- Vimeney 2026, Persistence 1:001 [AB]: Exact sufficiency requires a common response law on every fiber under the family of interventions; observational predictive accuracy alone is not enough. According to the publisher, reviewed by a panel of AI reviewers.

---

## S3 – Entropy decomposition h(K) = π(A)[h(T_A) + H(E | a, a′)]

**Verdict:** known in substance, as a direct consequence of the Abramov formula; the single-state case is in Ekroot & Cover. The explicit decomposition, the inequality π(A)h(T_A) ≤ h(K) and the equality condition (excursion determined by its endpoints) were not found as a theorem.

**References:**
- Abramov 1959, Dokl. Akad. Nauk SSSR 128:647–650 [NR; formula h(T_A) = h(T)/μ(A) for induced transformations according to the earlier review: Sarig, lecture notes 2023, §4.5 Theorem 4.6; Downarowicz, Kwietniak & Łącka 2021, IEEE TIT 67:7010–7018, Theorem 5.1].
- Kac 1947, Bull. AMS 53:1002–1010 [NR].
- Ekroot & Cover 1993, IEEE TIT 39:1418–1421 [EX, Stanford PDF]: Thm 1, H_ii = H(𝒳)/μ_i; the entropy of the return trajectory is the mean return time times the entropy rate. This is S3 for A = {i}, with h(T_A) = 0 and H(E | i, i) = H_ii.
- Kafsi, Grossglauser & Thiran 2013, IEEE TIT 59:5577–5583 [EX, arXiv 1212.2831]: entropy of conditional Markov trajectories. A tool for the term H(E | a, a′).
- Girardin & Limnios 2003, J. Appl. Probab. 40:1060–1068 [AB]: entropy rate of finite semi-Markov processes via an extension of Shannon–McMillan–Breiman. Girardin & Limnios 2004, Commun. Stat. Theory Methods 33:609–622 [title only].
- Marzen & Crutchfield 2017, J. Stat. Phys. 168:109–127 [EX, arXiv 1611.01099]: entropy rate of hidden semi-Markov processes in quotient form (Eq. 17). Structurally related.

**Searched:** Parallel ("entropy rate censored Markov chain excursion entropy", "Abramov formula induced Markov chain entropy excursions", "entropy watched Markov chain subset entropy rate relation"), alphaXiv, Consensus.

**Verification note 4:** Abramov's induced system lives on the path space and contains the excursions; its entropy per return is h(K)/π(A). The chain rule and the conditional independence of the excursions given their endpoints decompose this into h(T_A) + H(E | a, a′). The earlier review had already derived the inequality and the equality condition in this way and illustrated them with an example in which h(T_A) > h(K) holds (without the factor π(A)).

---

## S4 – Partition into windows

### (a) All windows sealed ⇔ K_{A_i A_j} = e_ij ρ_jᵀ

**Verdict:** known in substance.

**References:** Marek & Mayer 2002 [FT], Thm 7.3, Rem. 7.5 and §8, as under S2(b). After transposition, their condition is exactly this block structure. There it serves as a condition for the finite, exact termination of aggregation/disaggregation methods, not as a criterion for sealing. Meyer 1989 [FT], Thm 4.1: Exact aggregation via the coupling matrix holds for every partition; in S4 the stochastic complements depend only on local data. Simon & Ando 1961 and Courtois 1977 [NR; only via Meyer §7–10]: nearly completely decomposable systems, i.e., approximation instead of exact sealing.

**Rationale:** (a) follows from S2(b), applied to each window.

### (b) Then the sequence of visited windows is a Markov chain

**Verdict:** variant. For two aggregates (open/closed), the corresponding absence of correlation, or renewal structure, is known (Colquhoun & Hawkes 1987; Bruno et al. 2005). For k windows the statement was not found as a theorem.

**Searched:** Parallel (aggregated Markov process, gateway states, embedded chain, semi-Markov), ion-channel literature as above.

**Verification note 5:** If every entry into A_j occurs according to ρ_j, the next window after A_j is distributed with probability ρ_jᵀ(I − K_jj)⁻¹ e_jk, independently of the history. The window sequence is then an embedded Markov chain; the process in time is semi-Markov.

---

## S5 – Product space, no-signaling, PR box

### (a) All factors sealed ⇔ K no-signaling

**Verdict:** known.

**References:**
- Levin & Peres 2017, Markov Chains and Mixing Times, 2nd ed., §5.1 [EX: definition]: A Markovian coupling is a chain on the product space with P{X_{t+1} = x′ | X_t = x, Y_t = y} = P(x, x′), and likewise for Y. This is literally "both factors sealed"; it is defined there for two copies of the same chain, and the transfer to two different marginal kernels is immediate.
- Barandes, Hasan & Kagan 2026, Phys. Rev. A 114:022208 [FT, arXiv 2512.18105v1]: §3.3, Eqs. (22)–(24), causal independence p(q_t | q_0, r_0) = p(q_t | q_0), which the authors explicitly present as a weaker requirement than condition (16), the factorization that characterizes non-interaction.
- Jenčová & Plávala 2020, Phys. Rev. A 102:042208 [EX, arXiv 1907.08933v2, pp. 1–2, 6–7, 9, 12–14]: §IV, nonlocal boxes can be identified with classical bipartite channels; C_C ⊗̂ C_C is the set of no-signaling classical bipartite channels.

### (b) Every NS box, including the PR box (CHSH = 4), is realizable between mutually sealed parts of a classical Markov process

**Verdict:** known.

**References:**
- Plávala & Ziman 2020, Phys. Lett. A 384:126323 [FT, arXiv 1708.07425v2]: §4, a no-signaling measure-and-prepare channel with CHSH = 4. §6: Φ can be read as a purely classical channel on a pair of classical bits; "PR-type nonlocality emerges already in the mathematical formalism of classical structures".
- Jenčová & Plávala 2020: They note that it has been shown several times that "non-signaling classical and quantum channels provide realizations of the PR box" [12–15]. Among these are Beckman, Gottesman, Nielsen & Preskill 2001, PRA 64:052309 [NR] and Hoban & Sainz 2018, NJP 20:053048 [NR].
- Popescu & Rohrlich 1994, Found. Phys. 24:379–385 [NR]; Barrett et al. 2005, PRA 71:022101 [AB, via Consensus]: The NS polytope contains the quantum set as a proper subset.

**Nuance:** In S5 the "inputs" are current states of the parts, not freely chosen settings. The realization needs a joint, non-factorizing transition rule, i.e., a hidden interaction with no-signaling preserved.

### (c) Consequence: observers as parts do not single out the quantum set

**Verdict:** known in substance, with a counter-position.

**In favor:**
- Barandes et al. 2026, §2.2: The no-signaling principle puts no constraint on the score parameter E and "lacks the explanatory resources to single out the Tsirelson bound".
- ben42-01, *hoffman-agents* (GitHub, v3.0.0, software, not peer-reviewed) [FT of the README on Example 13]: For networks of conscious agents after Hoffman, the conscious-agent kernels can produce all no-signaling correlations up to the PR box, and "nothing in the kernels singles out the quantum set". With the headset rule, CHSH ≤ 2 + 2δ(Q^k) (Dobrushin coefficient), and CHSH = 4.000 at k = 0.
- Bong et al. 2020, Nat. Phys. 16:1199–1205 [EX, arXiv 1907.05607v4, pp. 1–4, 7–9]: The Local Friendliness polytope lies between the LHV and the NS polytopes ("only forms a subset of the no-signalling polytope"). This observer-based framework does not single out the quantum set either; it is a point of distinction more than supporting evidence.

**Counter-position:** Barandes et al. 2026 prove the Tsirelson bound for causally local unistochastic processes. Their locality is the factorization (Eq. 16), hence stronger than the sealing in S5; the unistochastic structure comes on top of it. They state explicitly that no non-signaling scenario with Tsirelson-violating correlations, PR boxes for instance, can be modeled with the indivisible stochastic systems of their reference [13]. S5 does not contradict the theorem (different premises). The consequence, however, holds only for general stochastic kernels.

**Relation to Hoffman et al.:**
- Trace Institute whitepaper (2026), Conjecture 8 [only this sentence read]: "Disjoint traces of an ergodic Markov chain create spacelike-separated observers with hidden interactions", and according to the conjecture this gives rise to quantum entanglement. By S5, hidden interaction under no-signaling yields the whole NS polytope; the conjecture therefore needs additional structure to arrive at the quantum set.
- McGwier 2026, "Bounded No-Go Theorems for Quantum Structure from Conscious-Agent Markov Dynamics" (Zenodo working paper, v4) [description only]: Papers I–III close the routes of passive readout, witness inequality and Born-rule inversion; Paper IV contains lattice Schrödinger no-go theorems; the substrate, it says, lies in the classical branch as a unique operational probabilistic theory (Hardy; Chiribella–D'Ariano–Perinotti). No statement on NS boxes or PR was found; Papers I–III could not be located (see Coverage).
- Barandes 2024, arXiv 2402.16935v1 [EX, pp. 1, 5–9, 12, 14]: It is open, he writes, whether the theorems make sense when one works at the level of "physically embodied observers, all as parts of some sort of global probabilistic process".

### (d) Correlation between sealed perspectives is information for none of them

**Verdict:** variant. The standard reading of no-signaling (local marginals do not depend on the distant input, so no information is transmitted) is known (Barrett et al. 2005 [AB]; Barandes et al. 2026, §2). The phrase "information for none" is interpretive and was not found in this form.

---

## S6 – No information, periodicity

### (a) A sealed part receives no information about the rest

**Verdict:** known in substance.

**References:**
- Bertschinger et al. 2008 [EX]: IF(E→S) = 0 as informational closure; trivially through decoupling, non-trivially through modeling or controlling the environment (NTIC, Eqs. 13–14: A* = A + NTIC).
- Bertschinger et al. 2006 [AB]: "A system that is independent from its environment trivially achieves informational closure".
- Krakauer et al. 2020 [FT]: "closure does not require causal independence".
- Chang et al. 2020, Front. Psychol. 11:1504 [EX]: the section "Informational Closure Does Not Imply Causality".
- Barnett & Seth 2023 [EX]: dynamical independence ⇔ T(X→Y|E) = 0; footnote 7 equates this with informational closure in Bertschinger's sense.

**Nuance:** Interventional sealing rules out only the inflow. Correlation with the rest remains possible if the rest follows the part; the rest then carries information about the part, not the other way round.

### (b) Deterministic ⇒ eventually periodic

**Verdict:** known and trivial (finite, deterministic, autonomous state space; pigeonhole principle). For cellular automata see Kůrka 2009, Thm 5, and Schüle & Stoop 2012, Cor. 2 (below).

---

## S7 – Continuity, threshold, maximum

### (a) All measures are continuous in the kernel

**Verdict:** standard. Conditional mutual informations over finite alphabets are continuous, and for irreducible K, π depends continuously on K (no separate reference searched for). For entropy rates, Downarowicz, Kwietniak & Łącka 2021 [ER] show uniform continuity with respect to f̄. **Exception:** e(S) (verification note 2).

### (b) The threshold for self-dependence is a stipulation; only exact sealing or a maximum criterion is singled out

**Verdict:** known in substance (thresholds as a convention; the maximum as a selection rule). The exclusivity thesis ("only these two") was not found as such.

**References:**
- IIT 4.0 [EX, p. 9]: Exclusion selects the maximal φ_s among overlapping candidates ("maximal substrate, or complex").
- Krakauer et al. 2020 [FT]: Individuality is graded; the boundary results from enlarging the system until autonomy no longer increases.
- Kolchinsky & Wolpert 2018, Interface Focus 8:20180041 [EX, arXiv 1806.08053, pp. 1–8]: Semantic information depends on the system/environment cut, the timescale and the initial distribution; Section VI chooses these "objectively" by maximization.
- Barnett & Seth 2023 [EX]: dynamical dependence as a degree; an emergence portrait by optimization over all macro variables; for flows, "no ready notion of near-dynamical independence".
- Rosas et al. 2024 [EX, p. 29]: points to algorithms for "quasi-lumpable coarse-grainings", that is, coarse-grainings that are approximately lumpable.
- Fekete, van Leeuwen & Edelman 2016, Front. Psychol. 7:1041 [AB]: Graded measures of consciousness single out subsystems, extended systems and aggregates; this gives rise to a boundary problem.
- Gómez-Emilsson & Percy 2023, Front. Hum. Neurosci. 17:1233119 [EX]: attributes the boundary problem to Rosenberg (2004) [NR]. Crossref lists a corrigendum (2024), not opened.
- Miller 2018, Ratio 31:137–154 [AB + EX]: the de-combination problem. Shani & Keppler 2018, J. Am. Philos. Assoc. [ER].
- Analogy "no sharp transition in finite systems": Tong, Statistical Physics, Ch. 5 (lecture notes, DAMTP) [EX]: "There are no phase transitions in finite systems". Lee & Yang 1952 (II), Phys. Rev. 87:410 [EX]: The free energy stays analytic as long as the zeros of the partition function do not approach the positive real axis. Yang & Lee 1952 (I), Phys. Rev. 87:404 [NR].

---

## Automata (ECA, walls)

### (a) Blocking word ⇔ almost equicontinuous (Kůrka 1997)

**Verdict:** known.

**References:**
- Kůrka 1997, Ergod. Theory Dyn. Syst. 17:417–433 [NR directly]. The statement is taken from Kůrka's own survey "Topological dynamics of one-dimensional cellular automata" (manuscript for Kůrka 2009, Encyclopedia of Complexity and Systems Science; read: manuscript pp. 1–4, 7, 13, 17, 20, 22, 24, 27, 29–31): Def. 3 (s-blocking word). Thm 4, credited there to reference [28], i.e., Kůrka 1997: not sensitive ⇔ r-blocking word ⇔ E_F residual ⇔ E_F ≠ ∅. Thm 5: equicontinuous ⇔ all words of a length k are r-blocking ⇔ F^{q+p} = F^q.
- Kari, CA lecture notes (Univ. Turku), Prop. 88 with proof [EX].
- Schüle & Stoop 2012, Chaos 22:043143 [EX, arXiv 1107.2080v8, pp. 1–9]: Prop. 1 (after Kůrka); Prop. 8 lists the equicontinuous ECA 0, 1, 4, 5, 8, 12, 19, 29, 36, 51, 72, 76, 108, 200, 204; Prop. 9 the almost equicontinuous, not equicontinuous ECA 13, 23, 28, 32, 33, 40, 44, 50, 73, 77, 78, 94, 104, 128, 132, 136, 140, 156, 160, 164, 168, 172, 178, 232.

### (b) In ECA, sealing arises state-dependently through walls

**Verdict:** known in content; the term "sealing" is new.

**References:** Kůrka 2009, manuscript:
- Glossary: "Blocking word interrupts information flow".
- p. 7: E_F = T_σ(B), the configurations with infinitely many r-blocking words on both sides.
- p. 3: Almost equicontinuous CA behave periodically on a large (residual) subset; outside it, however, they can behave in arbitrarily complex ways.
- Ex. 7: The majority rule ECA 232 has the 2-blocking words 00 and 11.
- Ex. 17: The particle 4 = 100 is a wall that stays in place and never changes, and the word 4 is 1-blocking.

### (c) Sealed compartments are deterministically eventually periodic

**Verdict:** known for finite compartments between two walls. For regions bounded on one side only, it does not hold as a whole.

**References:**
- Schüle & Stoop 2012, Cor. 2: Between two occurrences of a blocking word, the content eventually becomes periodic in time, independently of the initial state outside.
- Chemlal 2019, arXiv 1904.12302, Prop. 4 [EX]: for surjective CA.
- Kůrka 2009, Ex. 22: The letter 3 is 1-blocking; to the left of a single wall the CA behaves like an adding machine. Every cell is eventually periodic, with preperiod −i and period 2^{−i}, hence without a common period. This is the nuance.

### (d) Distinction from domain walls

- Hanson & Crutchfield 1992, J. Stat. Phys. 66:1415–1462, and 1997, Physica D 103:169–189 [AB]: domains and dislocations, or particles, in ECA 18 and 54; the dislocations move (random walk, annihilation) and are not blocking walls. According to Schüle & Stoop, ECA 18 and 54 are sensitive.
- Lizier & Prokopenko 2010 [FT]: The background domains of rule 54 are highly causal.
- Cattaneo, Finelli & Margara 2000, Theor. Comput. Sci. 244:219–241 [AB]: An ECA is Devaney chaotic if and only if it is leftmost or rightmost permutive. Chaotic ECA have no walls.
- Hurley 1990, Ergod. Theory Dyn. Syst. 10:131–140 [AB + main theorem from a PDF excerpt]: classification via attractors; no statement on walls.

---

## Verification notes (own calculation, not literature)

1. **S1:** For k = 1, π > 0 suffices. The interventional and the observational one-step conditions coincide for factors.
2. **e(S):** undefined at I(Y_{t+1}; X_t) = 0 and discontinuous there.
3. **S2(b):** For the hitting distribution, h_x = K(x,·)|_A + Σ_{y∈B} K(x,y) h_y. It follows that h_x = ρ for all x ∈ B ⇔ K(x,·)|_A = K(x,A)ρ for all x ∈ B. Then (I − K_BB)⁻¹ K_BA = 𝟙ρᵀ and T_A = K_AA + (K_AB 𝟙)ρᵀ.
4. **S3:** Abramov plus the chain rule plus conditional independence of the excursions given their endpoints.
5. **S4(b):** Transition to the next window with ρ_jᵀ(I − K_jj)⁻¹ e_jk; embedded Markov, semi-Markov in time.

---

## List of sources

DOIs were checked against the Crossref or DataCite record (title, first author, year); exceptions are noted. The records inspected showed no retraction notice. The excerpts do not always show all fields; the retraction status is therefore not fully established for every source (see Coverage).

- Albantakis, L. et al. (2023). Integrated information theory (IIT) 4.0. *PLOS Comput. Biol.* 19:e1011465. https://doi.org/10.1371/journal.pcbi.1011465 [EX]
- Atay, F. M. et al. (2016). Perspectives on Multi-Level Dynamics. *Discontinuity, Nonlinearity, and Complexity* 5:313–339. https://doi.org/10.5890/DNC.2016.09.009 [EX]
- Ay, N. & Polani, D. (2008). Information flows in causal networks. *Adv. Complex Syst.* 11:17–41. https://doi.org/10.1142/S0219525908001465 [NR]
- Banisch, S. (2016). *Markov Chain Aggregation for Agent-Based Models*. Springer. https://doi.org/10.1007/978-3-319-24877-6 [EX]
- Barandes, J. A. (2024). New Prospects for a Causally Local Formulation of Quantum Theory. arXiv:2402.16935 (no journal DOI) [EX]
- Barandes, J. A., Hasan, M. & Kagan, D. (2026). Clauser-Horne-Shimony-Holt game, Tsirelson's bound, and causal locality. *Phys. Rev. A* 114:022208. https://doi.org/10.1103/xfpf-734d [FT, arXiv 2512.18105]
- Barnett, L. & Seth, A. K. (2023). Dynamical independence. *Phys. Rev. E* 108:014304. https://doi.org/10.1103/PhysRevE.108.014304 [EX]
- Barrett, J. et al. (2005). Nonlocal correlations as an information-theoretic resource. *Phys. Rev. A* 71:022101. https://doi.org/10.1103/PhysRevA.71.022101 [AB]
- Beckman, D., Gottesman, D., Nielsen, M. A. & Preskill, J. (2001). *Phys. Rev. A* 64:052309. https://doi.org/10.1103/PhysRevA.64.052309 [NR]
- Bernardo, M. (2007). Non-bisimulation-based Markovian behavioral equivalences. *J. Log. Algebr. Program.* 72:3–49. https://doi.org/10.1016/j.jlap.2007.02.002 [EX]
- Bertschinger, N., Olbrich, E., Ay, N. & Jost, J. (2006). Information and closure in systems theory. Edited volume, pp. 9–21 (no DOI) [AB]
- Bertschinger, N., Olbrich, E., Ay, N. & Jost, J. (2008). Autonomy: An information theoretic perspective. *Biosystems* 91:331–345. https://doi.org/10.1016/j.biosystems.2007.05.018 [EX]
- Bian, G. & Abate, A. (2017). On the Relationship Between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context. FoSSaCS, LNCS, 321–337. https://doi.org/10.1007/978-3-662-54458-7_19 [EX]
- Biehl, M., Pollock, F. A. & Kanai, R. (2021). *Entropy* 23:293. https://doi.org/10.3390/e23030293 [ER]
- Bong, K.-W. et al. (2020). A strong no-go theorem on the Wigner's friend paradox. *Nat. Phys.* 16:1199–1205. https://doi.org/10.1038/s41567-020-0990-x [EX] (Crossref: a later code release is noted)
- Bruineberg, J. et al. (2021, online). The Emperor's New Markov Blankets. *Behav. Brain Sci.* https://doi.org/10.1017/S0140525X21002351 [ER]
- Bruno, W. J., Yang, J. & Pearson, J. E. (2005). Using independent open-to-closed transitions to simplify aggregated Markov models of ion channel gating kinetics. *PNAS* 102:6326–6331. https://doi.org/10.1073/pnas.0409110102 [EX] (correction 10.1073/pnas.0504002102, not opened)
- Buchholz, P. (1994). Exact and ordinary lumpability in finite Markov chains. *J. Appl. Probab.* 31:59–75. https://doi.org/10.2307/3215235 [AB]
- Cattaneo, G., Finelli, M. & Margara, L. (2000). Investigating topological chaos by elementary cellular automata dynamics. *Theor. Comput. Sci.* 244:219–241. https://doi.org/10.1016/S0304-3975(98)00345-4 [AB]
- Chalupka, K., Eberhardt, F. & Perona, P. (2016). Multi-Level Cause-Effect Systems. AISTATS, PMLR 51:361–369; arXiv:1512.07942 (no DOI) [EX]
- Chalupka, K., Eberhardt, F. & Perona, P. (2017). Causal feature learning: an overview. *Behaviormetrika* 44:137–164. https://doi.org/10.1007/s41237-016-0008-2 [EX]
- Chang, A. Y. C. et al. (2020). Information Closure Theory of Consciousness. *Front. Psychol.* 11:1504. https://doi.org/10.3389/fpsyg.2020.01504 [EX]
- Chemlal, R. (2019). Some topological properties of one dimensional cellular automata. arXiv:1904.12302 (no DOI) [EX]
- Colquhoun, D. & Hawkes, A. G. (1987). A note on correlations in single ion channel records. *Proc. R. Soc. Lond. B* 230:15–52. https://doi.org/10.1098/rspb.1987.0008 [EX]
- Doyen, L., Henzinger, T. A. & Raskin, J.-F. (2008). Equivalence of labeled Markov chains. *Int. J. Found. Comput. Sci.* 19:549–563. https://doi.org/10.1142/S0129054108005814 [AB]
- Downarowicz, T., Kwietniak, D. & Łącka, M. (2021). Uniform Continuity of Entropy Rate With Respect to the f̄-Pseudometric. *IEEE TIT* 67:7010–7018. https://doi.org/10.1109/TIT.2021.3111831 [ER]
- Ekroot, L. & Cover, T. M. (1993). The entropy of Markov trajectories. *IEEE TIT* 39:1418–1421. https://doi.org/10.1109/18.243461 [EX]
- Fekete, T., van Leeuwen, C. & Edelman, S. (2016). System, Subsystem, Hive: Boundary Problems in Computational Theories of Consciousness. *Front. Psychol.* 7:1041. https://doi.org/10.3389/fpsyg.2016.01041 [AB]
- Fredkin, D. R. & Rice, J. A. (1985). Aggregated Markov processes and channel gating kinetics. *J. Res. Natl. Bur. Stand.* 90:517 ff. https://doi.org/10.6028/jres.090.053 [EX]
- Fredkin, D. R. & Rice, J. A. (1986). On aggregated Markov processes. *J. Appl. Probab.* 23:208–214. https://doi.org/10.2307/3214130 [AB]
- Friston, K. (2013). Life as we know it. *J. R. Soc. Interface* 10:20130475. https://doi.org/10.1098/rsif.2013.0475 [ER]
- Geiger, B. C. (2026). Information-theoretic reduction of Markov chains. *Comput. Sci. Rev.*, Art. 100802. https://doi.org/10.1016/j.cosrev.2025.100802 [EX, arXiv 2204.13896]
- Geiger, B. C. & Temmel, C. (2014). Lumpings of Markov Chains, Entropy Rate Preservation, and Higher-Order Lumpability. *J. Appl. Probab.* 51:1114–1132. https://doi.org/10.1239/jap/1421763331 [FT, arXiv 1212.4375]
- Girardin, V. & Limnios, N. (2003). On the entropy for semi-Markov processes. *J. Appl. Probab.* 40:1060–1068. https://doi.org/10.1239/jap/1067436100 [AB]
- Girardin, V. & Limnios, N. (2004). Entropy Rate and Maximum Entropy Methods for Countable Semi-Markov Chains. *Commun. Stat. Theory Methods* 33:609–622. https://doi.org/10.1081/STA-120028687 [title only]
- Gómez-Emilsson, A. & Percy, C. (2023). Don't forget the boundary problem! *Front. Hum. Neurosci.* 17:1233119. https://doi.org/10.3389/fnhum.2023.1233119 [EX] (corrigendum 2024, not opened)
- Görnerup, O. & Jacobi, M. N. (2008). A method for inferring hierarchical dynamics in stochastic processes. *Adv. Complex Syst.* 11:1–16. https://doi.org/10.1142/S0219525908001507 [AB + figs.]
- Grassmann, W. K. & Heyman, D. P. (1990). Equilibrium distribution of block-structured Markov chains with repeating rows. *J. Appl. Probab.* 27:557–576. https://doi.org/10.2307/3214541 [AB]
- Hanson, J. E. & Crutchfield, J. P. (1992). The attractor-basin portrait of a cellular automaton. *J. Stat. Phys.* 66:1415–1462. https://doi.org/10.1007/BF01054429 [AB]
- Hanson, J. E. & Crutchfield, J. P. (1997). Computational mechanics of cellular automata: An example. *Physica D* 103:169–189. https://doi.org/10.1016/S0167-2789(96)00259-X [AB]
- Hoban, M. J. & Sainz, A. B. (2018). *New J. Phys.* 20:053048. https://doi.org/10.1088/1367-2630/aabea8 [NR]
- Hoffman, D. D. & Prakash, C. (2014). *Front. Psychol.* 5:577. https://doi.org/10.3389/fpsyg.2014.00577 [ER]
- Hoffman, D., Prakash, C. & Chattopadhyay, S. (2024/2025). Traces of Consciousness. Preprint. https://doi.org/10.20944/preprints202410.1305.v1 (v1); read: version of 5 September 2025 [EX]
- Hurley, M. (1990). Attractors in cellular automata. *Ergod. Theory Dyn. Syst.* 10:131–140. https://doi.org/10.1017/S0143385700005435 [AB]
- Jaeger, H. (2000). Observable Operator Models for Discrete Stochastic Time Series. *Neural Comput.* 12:1371–1398. https://doi.org/10.1162/089976600300015411 [AB + introduction]
- Janzing, D., Balduzzi, D., Grosse-Wentrup, M. & Schölkopf, B. (2013). Quantifying causal influences. *Ann. Stat.* 41:2324–2358. https://doi.org/10.1214/13-AOS1145 [AB]
- Jenčová, A. & Plávala, M. (2020). Structure of quantum and classical implementations of the Popescu-Rohrlich box. *Phys. Rev. A* 102:042208. https://doi.org/10.1103/PhysRevA.102.042208 [EX]
- Kac, M. (1947). On the notion of recurrence in discrete stochastic processes. *Bull. AMS* 53:1002–1010. https://doi.org/10.1090/S0002-9904-1947-08927-8 [NR]
- Kafsi, M., Grossglauser, M. & Thiran, P. (2013). The Entropy of Conditional Markov Trajectories. *IEEE TIT* 59:5577–5583. https://doi.org/10.1109/TIT.2013.2262497 [EX]
- Kemeny, J. G. & Snell, J. L. (1960/1976). *Finite Markov Chains*. No DOI found via Crossref [NR]
- Kiefer, S. & Tang, Q. (2020). Comparing Labelled Markov Decision Processes. arXiv:2009.11643 (no DOI found) [EX]
- Kolchinsky, A. & Wolpert, D. H. (2018). Semantic information, autonomous agency and non-equilibrium statistical physics. *Interface Focus* 8:20180041. https://doi.org/10.1098/rsfs.2018.0041 [EX]
- Krakauer, D. et al. (2020). The information theory of individuality. *Theory Biosci.* 139:209–223. https://doi.org/10.1007/s12064-020-00313-7 [FT, arXiv 1412.2447]
- Kůrka, P. (1997). Languages, equicontinuity and attractors in cellular automata. *Ergod. Theory Dyn. Syst.* 17:417–433. https://doi.org/10.1017/S014338579706985X [NR directly]
- Kůrka, P. (2009). Topological Dynamics of Cellular Automata. In: *Encyclopedia of Complexity and Systems Science*. Springer. https://doi.org/10.1007/978-0-387-30440-3_556. Read: the manuscript "Topological dynamics of one-dimensional cellular automata" (cts.cuni.cz/~kurka/cantor.pdf) [EX]. The match manuscript ↔ chapter is inferred; Schüle & Stoop cite the chapter under this title.
- Labarca, P., Rice, J. A., Fredkin, D. R. & Montal, M. (1985). Kinetic analysis of channel gating. *Biophys. J.* 47:469–478. https://doi.org/10.1016/S0006-3495(85)83939-4 [AB]
- Larsen, K. G. & Skou, A. (1991). Bisimulation through probabilistic testing. *Inf. Comput.* 94:1–28. https://doi.org/10.1016/0890-5401(91)90030-6 [NR]
- Lee, T. D. & Yang, C. N. (1952). Statistical Theory of Equations of State and Phase Transitions. II. *Phys. Rev.* 87:410. https://doi.org/10.1103/PhysRev.87.410 [EX]
- Levin, D. A. & Peres, Y. (with Wilmer, E. L.) (2017). *Markov Chains and Mixing Times*, 2nd ed. AMS. https://doi.org/10.1090/mbk/107 [EX: §5.1]
- Lizier, J. T. & Prokopenko, M. (2010). Differentiating information transfer and causal effect. *Eur. Phys. J. B* 73:605–615. https://doi.org/10.1140/epjb/e2010-00034-5 [FT]
- Marek, I. & Mayer, P. (2002). Aggregation/Disaggregation Iterative Methods Applied to Leontev Systems and Markov Chains. *Appl. Math.* 47:139–156. https://doi.org/10.1023/A:1021785102298 [FT]
- Marzen, S. & Crutchfield, J. P. (2017). Informational and Causal Architecture of Continuous-time Renewal and Hidden Semi-Markov Processes. *J. Stat. Phys.* 168:109–127. https://doi.org/10.1007/s10955-017-1793-z [EX]
- McGwier, R. (2026). Bounded No-Go Theorems for Quantum Structure from Conscious-Agent Markov Dynamics. Zenodo (working paper). https://doi.org/10.5281/zenodo.22801753 (concept), https://doi.org/10.5281/zenodo.22827293 (v4) [description only]
- Meyer, C. D. (1989). Stochastic Complementation, Uncoupling Markov Chains, and the Theory of Nearly Reducible Systems. *SIAM Rev.* 31:240–272. https://doi.org/10.1137/1031050 [FT]
- Miller, G. (2018). Can Subjects Be Proper Parts of Subjects? The De-Combination Problem. *Ratio* 31:137–154. https://doi.org/10.1111/rati.12166 [AB + EX]
- Pfante, O. et al. (2014). Comparison between different methods of level identification. *Adv. Complex Syst.* 17:1450007. https://doi.org/10.1142/S0219525914500076 [AB]
- Plávala, M. & Ziman, M. (2020). Popescu-Rohrlich box implementation in general probabilistic theory of processes. *Phys. Lett. A* 384:126323. https://doi.org/10.1016/j.physleta.2020.126323 [FT]
- Popescu, S. & Rohrlich, D. (1994). Quantum nonlocality as an axiom. *Found. Phys.* 24:379–385. https://doi.org/10.1007/BF02058098 [NR]
- Rogers, L. C. G. & Pitman, J. W. (1981). Markov Functions. *Ann. Probab.* 9:573–582. https://doi.org/10.1214/aop/1176994363 [AB]
- Rosas, F. E. et al. (2024). Software in the natural world: A computational approach to hierarchical emergence. arXiv:2402.09090v2 (no journal version found) [EX]
- Schüle, M. & Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. *Chaos* 22:043143. https://doi.org/10.1063/1.4771662 [EX]
- Seth, A. K. (2010). Measuring Autonomy and Emergence via Granger Causality. *Artif. Life* 16:179–196. https://doi.org/10.1162/artl.2010.16.2.16204 [AB]
- Shani, I. & Keppler, J. (2018). Beyond Combination: How Cosmic Consciousness Grounds Ordinary Experience. *J. Am. Philos. Assoc.* https://doi.org/10.1017/apa.2018.30 [ER]
- Simon, H. A. & Ando, A. (1961). Aggregation of Variables in Dynamic Systems. *Econometrica* 29:111–138. https://doi.org/10.2307/1909285 [NR]
- Toner, B. F. & Bacon, D. (2003). *Phys. Rev. Lett.* 91:187904. https://doi.org/10.1103/PhysRevLett.91.187904 [NR; cited in the README of ben42-01]
- Tsiokos, I. (2026). Six Birds Foundations VIII: A Typed Calculus of Coarse-Graining. Zenodo. https://doi.org/10.5281/zenodo.23097905 [AB via Consensus]. Also "To Cast a Stone with Six Birds …" (preprint, no DOI found) [AB]
- Tzeng, W.-G. (1992). A Polynomial-Time Algorithm for the Equivalence of Probabilistic Automata. *SIAM J. Comput.* 21:216–227. https://doi.org/10.1137/0221017 [AB of the FOCS version, https://doi.org/10.1109/SFCS.1989.63489, DOI not checked separately]
- Vimeney, G. (2026). When Reduction Becomes Lossy: An Intervention-Relative Test of Explanatory Boundaries. *Persistence* 1:001. https://doi.org/10.67697/icsac.2026.001 [AB]
- Yang, C. N. & Lee, T. D. (1952). Statistical Theory of Equations of State and Phase Transitions. I. *Phys. Rev.* 87:404. https://doi.org/10.1103/PhysRev.87.404 [NR]
- Zhao, Y. Q. & Liu, D. (1996). The censored Markov chain and the best augmentation. *J. Appl. Probab.* 33:623–629. https://doi.org/10.2307/3215344 [AB + introduction]

**Without DOI:**
- Abramov 1959 [NR]
- ben42-01, *hoffman-agents*, GitHub v3.0.0 [README on Ex. 13 in full]
- Courtois 1977 [NR]
- Fredkin, Montal & Rice 1985 [NR]
- Kari, CA lecture notes [EX]
- Katoen, VTSA 2011 slides [EX]
- Revuz 1984 [NR]
- Rosenberg 2004 [NR]
- Sarig 2023, lecture notes [ER]
- Tong, Statistical Physics, Ch. 5 [EX]
- Trace Institute, whitepaper 2026 [Conjecture 8 only]

---

## Coverage

**Tools:**
- Scite was not usable: `verify_papers` replied that the MCP tools required a paid plan or a trial period. So there was neither a claim check nor any full text via Scite.
- Consensus returned rate limits on parallel queries and was used only occasionally (abstracts only).
- As instructed, WebSearch, WebFetch and Firecrawl were not used. The arXiv API was queried only for the records of known IDs; it was not searched.

**DOI verification:**
- The Crossref helper (claude-science, run in the cloud environment) checked 8 DOIs. After that, Crossref reported "busy", and doi.org was blocked from the compute environment.
- All other DOIs were checked against Crossref or DataCite API records, retrieved with Parallel `web_fetch` in excerpt mode.
- One guessed DOI (Bernardo) turned out to be wrong and has been replaced.
- The excerpts do not always show all fields. The retraction status is therefore not fully established for the sources without a visible `updated-by`.
- The correction to Bruno et al. 2005 and the corrigendum to Gómez-Emilsson & Percy 2023 were not opened.

**Not reachable or not read:**
- McGwier, Papers I–III: could not be located (Parallel searches for title keywords, Zenodo search).
- Pfante et al. 2014: retrieving the full text of the MPI manuscript failed.
- Kůrka 1997: only via Kůrka's survey.
- "Trace Logic and Theory of Computation" (working paper): not read.
- Trace whitepaper: only the sentence on Conjecture 8.
- Not read myself: Kemeny–Snell, Revuz, Courtois, Simon–Ando, Abramov, Larsen–Skou, Beckman et al., Hoban–Sainz, Toner–Bacon, Ay–Polani, Fredkin–Montal–Rice.
- Abstracts only: Grassmann–Heyman, Zhao–Liu (with introduction), Janzing et al., Seth 2010, Cattaneo et al., Hurley, Hanson–Crutchfield, Doyen et al., Tzeng, Rogers–Pitman, Girardin–Limnios.
- Formulas from OCR or excerpt text (Colquhoun–Hawkes, Bruno et al., Ekroot–Cover) must be checked against the original before reuse.
