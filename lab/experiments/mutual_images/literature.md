# Literature check: mutual images

As of 24 December 2026. Checked against [`proofs/proofs.md`](proofs/proofs.md) (at that time 21 theorems, 3 lemmas), [`automata/report.md`](automata/report.md) and the table "What is new and what is known" in the German document of 16 December (not in this repository). Form as in the checks on the boundary criterion and the self-image ([`../boundary_criterion/literature.md`](../boundary_criterion/literature.md), here **LC-G**, and [`../self_image/literature.md`](../self_image/literature.md), here **LC-S**). The checker had no part in the note. Statements that were added to the proofs after this check have no verdict here; section 0 of the proofs lists them.

**Verdicts:** *known* (stated as such in the literature, with the place) · *known in its core* (the step that carries the statement is there; wording or framework differ; "known in substance" in LC-G) · *not found in this form* (with a note of what was searched for, and where). "Not found" means only that; it says nothing about priority.

**Reading depth:** [FT] full text or large parts · [EX] excerpts read · [AB] abstract only · [NR] not read, data bibliographic only or according to the source named · [LC] taken from the two earlier checks.

"Own derivation" marks conclusions that I drew and that the source does not state. They have not been cross-checked.

---

## Result

Of 24 statements (21 theorems, 3 lemmas), **1 is known, 14 are known in their core, 9 were not found in this form**. One overall verdict is counted per theorem; where parts differ, this is said at the theorem.

1. **The closed worlds are generalized de Bruijn cycles (2.5, 7.2, 7.3).** Cooper and Graham (2004) study exactly the sequences in which every word occurs on the shifts of an index set I ("I-cycles"). A closed world of N parts that all hold each other is such a cycle with |I| = N. For |I| = 2 the question of existence is solved completely there. This source is missing in the note and has to go in. The bounds on the round trip are not there.
2. **Open point 6 of the note can be answered.** The bound p ≥ q^(N−1) of 7.3 is attained for N ≥ 3, for example for q = 3, N = 3 and for q = 2, N = 4 (own computation, below at 7.3, with examples). This is not a finding from the literature and needs an independent check.
3. **The core of 2.3 is standard ergodic theory.** A part that determines itself at an offset has entropy rate 0 and can be read off the remote past; in an irreducible aperiodic finite chain the remote past is trivial (Bradley 2005, Theorem 3.1 with consequence (a)). The impossibility in aperiodic chains then follows in two lines, and so does the binding to the phase. What was not found is the statement about two parts that hold each other.
4. **2.2 and 2.3(h) are the same known inequality:** the triangle inequality of conditional entropy, H(X|Z) ≤ H(X|Y) + H(Y|Z).
5. **8.1(b) is in the literature:** Niemiro and Rajkowski (2023), Theorem 3.4 with an empty conditioning set, also in the stationary case.
6. **Two sources of the table do not carry what they are meant to carry.** Derpich, Silva and Østergaard (2013) say nothing about lossless or deterministic mutual images. For the cut bound, Abbas El Gamal himself (Lim, Kim, El Gamal and Chung 2010) names not El Gamal and Cover 1980 but El Gamal 1981 and the textbook by Cover and Thomas.
7. **The window results 6.2 and 6.3 I did not find.** The same holds for 2.4, for the parity statement in 2.5, for the delay bound with the self-share (4.3) and for the chain 5.2 as a whole.
8. **The opening sentence of the section has to change.** "New are above all …" is not covered by a search. Covered is: "In this form we did not find …".

---

## Procedure

**Tools and searches**

- **alphaXiv** (full texts, targeted queries, nine thematic searches): zero-entropy factors of irreducible chains; time bounds across cuts; directed information and intervention; automata with noise, additive and permutive rules; triangle inequality of conditional entropy; aggregated chains and entry states; de Bruijn sequences with gaps; quantitative information flow.
- **Firecrawl** (web search, page retrieval, search in research articles): originals of Massey, de Bruijn, Shannon, Goguen and Meseguer, Breuer; two windows and last exit states; self-share against intake per step; mutual error-free prediction of two subsystems; state-based against path-based secrecy; linear secret sharing; common part after Gács and Körner.
- **Consensus** (nine searches): hierarchies of noninterference; ion channels and successive sojourns; time reversal and last visit; common source for processes; Pinsker algebra of periodic chains; mutually determined delayed systems; Breuer; noisy automata; functions of past and future.
- **Crossref API** for the bibliographic data, **dblp** for Goguen and Meseguer, **arXiv** for the numbers.

**What did not work**

- Scite requires a paid account; not used.
- `doi.org` is blocked in this environment. "DOI checked" therefore means: the record stands at Crossref under this DOI and agrees in authors, title, volume and pages. I did not make the click on the resolver.
- Parallel reported too many requests, Consensus a rate limit twice (both searches repeated).
- Project Euclid (Adler, Shields and Smorodinsky) returned only a protection page; the Stanford server (El Gamal and Cover) had a certificate error. I circumvented neither.

---

## Lemmas

### 1.1 Losslessness depends on the support only

**Verdict:** known in its core.

- Shannon 1956 [EX]: Two input letters are called adjacent if both can produce the same output letter; the zero-error capacity depends on this adjacency alone. This is the same support condition: the image is lossless if no two values of part 2 can lead to the same value of part 1 (the transfer is an own derivation).
- The consequence "the same under observation and under intervention" is not there; it follows from π > 0.

### 1.2 A function of the past and of the future is a function of the present

**Verdict:** not found in this form; elementary.

- Related: the common part of two variables after Gács and Körner, the richest variable that is a function of both (Griffith et al. 2013 [EX], arXiv 1310.1538). The lemma says that the common part of X_s and X_u lies in X_t.
- Searched with Consensus and Firecrawl: "double Markov property", "splitting subspace", common information of past and future. The theory of splitting subspaces (stochastic realization) probably contains the statement; I read nothing there and do not claim it.

### 1.3 Clocks

**Verdict:** known in its core.

- Seabrook and Wiskott 2022 [EX], Proposition 3.5.2: An irreducible chain of period d has exactly d eigenvalues of modulus 1, the d-th roots of unity. A clock of length P supplies the eigenfunction exp(2πi·C/P), hence P | d (own derivation). The lemma is the elementary version of this.

---

## State images with an offset

### 2.1 One part holds the other

**Verdict:** known in its core. Was not in the table.

- (a) Shannon 1956, see 1.1.
- (b) Breuer 1995 [EX], pp. 206 f., Section 3.4: Exact measurability of all states requires a surjective map from the states of the apparatus onto those of the system; with finitely many states, counting decides. Breuer speaks of part and whole; the step is the same.
- (c), (d) "A deaf part learns nothing" is G 6.1 in the language of images (LC-G, S6: known in substance, Bertschinger et al. 2008). The thermometer as an example of lossless images of something new I did not find in this way; it is a channel with a delay of one step.

### 2.2 Cost in self-memory, replacement

**Verdict:** known in its core. Was not in the table.

- The inequality is the triangle inequality of conditional entropy for the three variables Y¹(t), Y¹(t+k), Y²(t): H(Y¹(t)|Y²(t)) ≤ H(Y¹(t)|Y¹(t+k)) + H(Y¹(t+k)|Y²(t)). Rearranged, this is 2.2 (own derivation).
- Place for the metric H(X|Y) + H(Y|X): Rajski 1961 [NR]; Miller et al. 2019 [EX], arXiv 1905.07520, Section II, ascribe it to Rokhlin and Rajski. Caution: the inequality is printed there with the wrong direction. Rajski should be cited.
- The reading "a full image is a replacement" (b) I did not find.

### 2.3 Mutually lossless state images

**Verdict:** known in its core; not found as a theorem about two parts. The three changed points one by one:

- **Entropy rate 0 of the parts.** Follows at once from (c): a process that determines itself at a fixed offset has entropy rate 0. The correction in the note (it holds for the parts, not for the world) is right.
- **Impossible in aperiodic chains (e).** Bradley 2005 [EX], Theorem 3.1: For stationary finite chains, "irreducible and aperiodic", "mixing" and the vanishing of the strong mixing coefficients are equivalent; Section 2, consequence (a): the σ-algebra of the remote past is then trivial. A part with Y(t+M) = φ(Y(t)) can be read off an arbitrarily remote past, hence is constant (own derivation, two lines).
- **Two readings of one clock (d).** The same consideration on each cyclic class, for the chain with step length d, gives: the part is a function of the phase (own derivation). In ergodic theory: Daon 2013 [EX], Theorem 1.1, represents equilibrium measures of transitive Markov shifts as the product of a Bernoulli scheme and a finite rotation; everything with entropy 0 then lies in the rotation. The source that Daon gives for irreducible Markov shifts is Adler, Shields and Smorodinsky 1972 [NR].
- (a), (b) Two injections in opposite directions between finite sets are bijections; no source needed.
- (h) Triangle inequality, see 2.2, with Y¹(t), Y²(t+l), Y¹(t+m).
- (f), (g), (i) not found.
- **On the sources of the table.** Breuer 1995 carries only the counting. Derpich, Silva and Østergaard 2013 [FT searched] prove identities and inequalities between mutual information and directed information in control loops (Theorems 1 to 6); lossless images, copies or periodicity do not occur. To be dropped as a reference for 2.3.
- Searched (alphaXiv, Firecrawl, Consensus): mutually determined subprocesses, delayed copies, mutual prediction, synchronization with entropy rate 0. Hits only on the synchronization of an observer and on estimated mutual prediction, no theorem of this kind.

### 2.4 Offset 1: two bits in the twisted swap

**Verdict:** not found in this form.

- Ay and Polani 2008 [EX, version SFI 06-05-014], Example 6: Two nodes copy each other at every step; the information flow under intervention is 1 bit, the transfer entropy 0. This is the plain swap (a,b) → (b,a) on one orbit, not the twisted one. "Related" in the table is right.
- The map (a,b) → (b,¬a) is the two-stage Johnson counter (twisted ring counter, 2N states; Wikipedia, "Ring counter" [EX]). This belongs in the note as a name.
- That free parts admit only these two maps I did not find (alphaXiv, Firecrawl, Consensus, the same searches as for 2.3).

### 2.5 Round trip in the closed world of two parts

**Verdict:** not found in this form; the worlds themselves are known. Was not in the table.

- Cooper and Graham 2004 [FT, arXiv math/0402324]: A q-ary I-cycle labels ℤ_(q^n) such that every word of length n occurs on a shift of I. By 2.3 and 2.5(a), a closed world with mutually lossless parts and offset k is, up to the renaming f, exactly an I-cycle for I = {0, k} (own derivation).
- Their Theorem 1 with Theorem 19 solves |I| = 2 completely: for a divisor d of q² there are {0, d}-cycles as soon as q²/d ≥ 3; q²/d = 2 does not work. For general k, by the reduction there, d = gcd(k, q²) counts. This agrees with the numbers of the note (q = 2: offsets 1 and 3, not 2).
- **Not there:** m ≥ q, equality exactly for even q and k ≡ l ≡ q/2. The sum argument over a bijection of ℤ_q is of the type of the known parity arguments for cyclic groups; I read no source for it.
- Searched: alphaXiv ("de Bruijn", "spaced", "universal cycles"), Crossref.

---

## At the same time

### 3.1 Simultaneous determination and partitions

**Verdict:** known.

- Wolpert 2008 [EX, arXiv 0708.1362v2], Theorem 5 in Section 7 (p. 25 of the arXiv version): If two devices mutually semi-control their setup functions, the partitions generated by these are equal. Wolpert himself explains the theorem as a statement about two partitions that refine each other. This is 3.1(b); the citation carries.
- (a) is the order of information elements as the refinement of equivalence relations: Hunt, Sands and Stucki 2023 [EX], after Shannon 1953 [NR] and Landauer and Redmond 1993 [NR].
- (c), (d) trivial from the definitions.
- **Wolpert, Theorems 1 and 3** (row without a number): Theorem 1 read (p. 13): two distinguishable devices cannot weakly infer each other; for devices that are not distinguishable it is possible. Theorem 3 (proof and the summary in the introduction read): no two devices can strongly infer each other, that is, emulate each other. "No contradiction" is right: there, a device has to answer every yes-or-no question about the other's answer correctly, the negated one included, and this by choice of the setup. I would replace "stronger notion" by "different notion"; a comparison of strength I found proved nowhere.

---

## Bounds

### 4.1 Capacity

**Verdict:** known in its core (chain rule). Was not in the table.

- Lizier, Prokopenko and Zomaya 2014 [EX, arXiv 0811.2690v2], Eq. 1.38 to 1.40: The entropy of the next state is storage plus a remainder, and the remainder is decomposed step by step into transfer terms. Likewise Krakauer et al. 2020 [LC].
- Difference: one step and observation there, horizon k and any reference here. The channel version with m(1 − h(ε)) is data processing and the capacity of m binary symmetric channels.

### 4.2 An image has to flow

**Verdict:** known in its core; (a) known, (e) not found.

- (a) Massey 1990 [FT, preprint in the Massey archive of ETH], Theorem 3: For a source U, I(U; Y^N) ≤ I(X^N → Y^N). With U = Y²(t) as part of the input sequence, his causality condition (8) is satisfied, and the conditional version is (a) (own derivation). Massey is thereby checked in the original.
- (b) Cut bound: Xu and Raginsky 2017 [EX, arXiv 1509.00514], Lemma 2: After T steps the conditional mutual information across a cut is at most T times the cut capacity. The note has the stationary inflow Z(U) in place of the capacity; version and step are the same, the quantity is sharper and tied to π.
- **El Gamal and Cover 1980 [NR]:** bibliographically correct; I could not open the text. Lim, Kim, El Gamal and Chung 2010 [EX, arXiv 1002.3188] ascribe the general cut-set bound to El Gamal 1981 and Cover and Thomas 2006. Recommendation: cite these two, or Xu and Raginsky.
- (c) Relay: Ay and Polani 2008 [EX], Examples 3 to 5 and Section 5: Fixing an intermediate node can lower and raise the flow. The relay with direct flow 0 and a full image is the simplest version; not found written out in this way, there in substance.
- (d) Light cone: Ay and Polani 2008, Definition 1 and Proposition 1: If all directed paths run through S, there is no causal dependence with S held fixed. Applied to the space-time graph, this is (d). The light cone as the set of possible causes of a cell: Lizier and Prokopenko 2010 [EX, arXiv 0812.4373].
- **(e) The outflow bound fails for the image averaged over the rest.** The phenomenon is known: under observation, a common cause produces conditional dependence without flow. Massey 1990 notes that statistical and causal dependence are different; Raginsky 2011 [EX, arXiv 1110.0718], Theorem 1, says when an observed quantity gives the one under intervention (back-door criterion in directed information). The inequality with the extra term I(R; Y² | Y¹) and the numerical example I did not find; the extra term is the chain rule. The row of the table has to name the hypothesis, as the note itself says.

### 4.3 Delay bound with the self-share

**Verdict:** not found in this form.

- Closest place: Xu and Raginsky 2017, Theorem 1: computation time ≥ information needed divided by cut capacity. 4.3 is of the same construction, with the inflow (1 − e)·I in place of the capacity. Theorem 3 there treats the loss along a sequence of cuts and the self-coupling of the nodes, but through contraction constants, not through a self-share.
- The form nC = (1 − e)·I was already not found by LC-S.
- (c) The shift register on the de Bruijn cycle as a case of equality not found.
- Searched: alphaXiv ("distributed function computation", "computation time lower bound"), Firecrawl (self-prediction against intake per step).
- **Wording:** As a bound "time ≥ information divided by inflow" the idea is known; only the version with the self-share may be claimed.

---

## Privacy

### 5.1 Never separated, noninterference

**Verdict:** known in its core.

- Goguen and Meseguer 1982 [EX], Definition 4: One group does not interfere with another if deleting its commands changes nothing in what the other sees. Deterministic automata and sequences of commands there; chains and initial states here.
- Kalman 1963 [EX], Theorem 5 (p. 165): decomposition of the state space into four parts, two of them unobservable. Linear, deterministic; the citation carries as a model.
- Grigoletto and Ticozzi 2023 [EX, arXiv 2208.05968v2], Eq. (6): the unobservable subspace of a hidden Markov model; for the multi-time distribution, the conditional version of it. This is the space behind 𝒪₁. The citation carries; the journal version is missing in the list of sources (see below).
- That words of length n − 1 suffice: equivalence of chain representations, LC-G S1(b) (Tzeng 1992, Doyen et al. 2008).

### 5.2 Chain of five notions

**Verdict:** the chain as a whole not found in this form. Single links have models:

- **P1 ⇒ P2, not conversely:** Bisimulation is strictly finer than path equivalence, LC-G S1(b) (Kiefer and Tang 2020). In security theory there is noninterference on the basis of bisimulation and on the basis of paths: Focardi and Gorrieri 1995 [NR], Aldini, Bravetti and Gorrieri 2004 [AB, probabilistic]. Focardi, Rossi and Sabelfeld 2005 [EX] expressly name leaks that path-based models miss. Hillston, Marin, Piazza and Rossi [AB] tie noninterference to the lumpability of the Markov chain.
- **P4 without P3:** one-time pad, Shannon 1949.
- **P2 ⇒ P3, not conversely** (no single state reveals anything, the course does): not found in this way. In the literature on opacity there are related distinctions by state and initial state [AB].
- Searched: Consensus and Firecrawl (hierarchies, opacity, one-time pad, lumpability).
- **Recommendation:** name Focardi and Gorrieri 1995 as the model of such a taxonomy.

### 5.3 Every image loses at least the private share

**Verdict:** known in its core.

- Data processing inequality: the image depends on b only through the class. The idea that an observer cannot see more finely than the classes of indistinguishable secrets is a foundation of quantitative information flow analysis: Köpf and Basin 2007 [NR in full text], Landauer and Redmond 1993 [NR]; the kernel of a function as its information: Hunt, Sands and Stucki 2023 [EX], Section 2.1.
- The name "private share" and the version under intervention in a chain not found.

### 5.4 Sealing, lossless images, windows

**Verdict:** known in its core.

- (a) to (c) follow from the definitions. (d) Equal hitting distribution: LC-G S2 (Hoffman et al., after Revuz; Meyer 1989). (e) Markov property under an event of the future; standard, no source of its own read.

---

## Windows

### 6.1 The other's last visit through time reversal

**Verdict:** known in its core.

- Mijatović and Vysotsky 2020 [EX, arXiv 1808.05010v3], Theorem 2.1: The exit chain from A^c to A is dual to the entrance chain of the dual (reversed) chain; Eq. (3) gives the invariant measures. There, a set and its complement; here, two disjoint windows with a rest; the formula for the image follows directly from time reversal (proof in the note, three lines).
- The criterion for losslessness (b) and (c), (d) not found. A search for the formula "last visit = hitting distribution of the reversed chain" (Consensus) produced no explicit place, only textbook material on time reversal.

### 6.2 Two windows hold each other's last visit

**Verdict:** not found in this form. Was not in the table.

- **Point checked:** That two windows can hold each other's last visit without loss, also in aperiodic worlds with randomness, I found nowhere, nor did I find the deterministic cycle of the exit states.
- Closest field: aggregated Markov chains of ion channels. There one asks what a sojourn in one class reveals about the next one in the other: Colquhoun and Hawkes 1987 [AB], Ball et al. 1993 [AB]. What is measured are durations, not states, and correlation, not lossless determination. Example (e) is the opposite pole: the exit states are fixed, the durations free.
- Searched: Consensus (ion channels; time reversal), alphaXiv ("aggregated Markov process", "gateway states", "censored Markov chain"), Firecrawl (two subsets, last exit state).
- **Limit of the search:** Fredkin, Montal and Rice 1985 and the work on Markov renewal processes I did not read. The degenerate case could occur there.

### 6.3 What two windows cannot hold

**Verdict:** not found in this form. Was not in the table.

- (b) "Both hold the whole last sojourn, hence h(K) = 0": the same searches as for 6.2, no hit. (c) is C 2.4(c), see LC-S.

---

## More than two parts

### 7.1 N parts, one clock, positions

**Verdict:** not found in this form; follows from 2.3, so that what is said there about the known core holds. Was not in the table. The reading as one periodic sequence at N positions is, for closed worlds, the subject of Cooper and Graham 2004.

### 7.2 de Bruijn worlds

**Verdict:** known in its core: construction known, reading not found.

- de Bruijn 1946 [EX, KNAW digital copy]: cycles of 2^n digits 0 and 1 in which every n-tuple occurs exactly once, and their number. **Only for two letters.** For q letters: Cooper and Graham 2004, introduction, who call the existence for I = {1, …, n} classical. The proof through Euler circuits is in the note itself.
- That π makes the parts independent and every self-share is 0 follows from the definition of the cycle.

### 7.3 Round trip in the closed world of N parts

**Verdict:** bound not found in this form; the worlds are the I-cycles with |I| = N. Was not in the table.

- Cooper and Graham 2004: For |I| > 2 the question of existence is solved only in part there, with tables for small cases; Proposition 3 gives, for every q and n, a cycle for I = {0, q, 2q, …, (n−1)q}.
- **Side finding on open point 6 (own computation, not a finding from the literature).** The bound p = q^(N−1) is attained:

| q | N | Sequence | Positions | p | smallest round trip | Bound |
|---|---|---|---|---|---|---|
| 3 | 3 | 000001020111112101222220212 | 0, 3, 6 | 9 | 9 | 9 |
| 2 | 4 | 0000010011111011 | 0, 2, 4, 6 | 8 | 8 | 8 |

  The world state at time c is the tuple of the terms of the sequence at c + position. Checked literally: all q^N tuples different, every part holds every other, p and the round trips from all offsets up to q^N.

  Why three bits fail (own derivation): In the case p = q^(N−1) the permutation φ is a q-cycle, hence, up to renaming, χ(c + p) = χ(c) + 1. Summing χ(c + θ) − χ(c) over one period p gives θ modulo q on the one hand and q^(N−1)(q−1)/2 on the other; for N ≥ 3 the second is divisible by q. So all positions are equal modulo q, and q^(N−2) ≥ N is needed. For q = 2, N = 3 this is violated. Whether the condition always suffices is open. Please check independently before it goes into the note.

---

## Correlation without an image

### 8.1 Where correlation can come from

**Verdict:** known in its core; (b) known.

- **(b)** Niemiro and Rajkowski 2023 [EX], Theorem 3.4: For a stationary chain with conditionally independent coordinates and a unique stationary distribution, the subprocesses A and B are independent given C if every path between them contains a collider without descendants in C. For C = ∅ this means: without a directed path and without a common ancestor the processes are independent. This is 8.1(b). "Ergodic" is assumed there; whether periodic chains are included I did not settle.
- Without time: Steudel and Ay 2015 [EX, arXiv 1010.5720], introduction: If two observations in a directed acyclic graph are dependent, they have a common ancestor, where every node counts as its own ancestor. **The additional hypothesis "no image in one direction" is thereby built in in the literature**: flow is there the case that one part is an ancestor of the other.
- (a), (c) are versions with hulls; not found in this way.
- **Freeness of the parts** as a hypothesis: in the graphical models it sits in the separate nodes. The fourth way (common part, 8.2(d)) corresponds there to conceptually overlapping events; Hitchcock and Rédei 2020 [EX] list such counterexamples (Example 6, two nested areas of a target).
- Reichenbach 1956 [NR in the original; excerpts from § 19 seen through a search hit]: § 19 carries the title of the principle, begins on p. 157 according to the table of contents and states it for simultaneous events with a conjunctive fork. Hitchcock and Rédei confirm the book, the year and that it is disputed as a general principle.

### 8.2 The sources one by one, screening off

**Verdict:** known in its core; the two-sided version of (b) not found.

- (b) **Exact identity for a given beginning:** Niemiro and Rajkowski 2023, Theorem 3.2 (independent beginning, d-separation for whole subprocesses); the authors regard it as known.
- (b) **Stationary:** It is said expressly there that fewer independences hold under the stationary distribution than with an independent beginning; c-separation (Definition 3.3) therefore admits only colliders as a block, not a fork on whose course from time 0 on one conditions. The note conditions on the whole two-sided course and obtains the screening as a limit. The two do not contradict each other. This version I did not find (Consensus: common source with its whole history). Penrose and Percival 1962 [NR] is related by its title and by the way it is cited, and should be read before anything is claimed.
- (c) Collider: standard; in Niemiro and Rajkowski in Definition 3.1.
- (d) Common part: the common random variable after Gács and Körner (Griffith et al. 2013 [EX]). Here, c mod 2 is the common part of the two clocks.
- **Leibniz:** The simile of the two clocks is in the letter to Basnage de Beauval of 3/13 January 1696, known as the "Second explanation of the new system" (title and date after Scott 1997, seen only in a search hit; text in another translation in Rentmeester 2014 [EX], after Ariew and Garber, pp. 147 f.). "Motif only" is right.
- **Encrypted images:** see the automata.

---

## Automata: main findings

Searched with alphaXiv and Consensus for mutual information between blocks, intervention, light cone, additive and permutive rules under noise. A computation of this kind (two blocks, all 88 classes, image under intervention) I did not find.

**Closest works:** Cassiano and Barbosa 2014 [EX, arXiv 1410.7584]: 88 rules, every cell violates the rule independently with a fixed probability, stationary distribution; what is measured is total correlation, no image. This is **the same setting** and should be named. Pizzi et al. 2024 [AB]: mutual information of two halves in elementary automata. Lizier and Prokopenko 2010 [EX]: information flow under intervention after Ay and Polani in elementary automata, cell by cell.

| Finding | Status | Place |
|---|---|---|
| Neighboring blocks: λ(1 − h(ε)) after one step | not found in this form; capacity of the binary symmetric channel | – |
| Numbers of classes with a mutual image (82, 74, 53, 42, 46 and so on) | not found in this form (computation) | setting: Cassiano and Barbosa 2014 |
| It never becomes lossless | known in its core | noise makes the chain aperiodic: Bradley 2005, Theorem 3.1, through 2.3(e); for a single image, data processing |
| One-way images, exactly zero until the ring closes | known in its core | Ay and Polani 2008, Proposition 1; light cone: Lizier and Prokopenko 2010 |
| Correlation without an image (two-phase rules, 0.643 bit) | phenomenon known; finding not found in this form | Massey 1990; Ay and Polani 2008, Example 3 |
| Encrypted images, principle | known | Shannon 1949, Theorem 6 and the Vernam system |
| Criterion im A₂ ⊆ im A_R for additive rules | not found in this form; linear algebra as linear secret sharing uses it | search without a literal place |
| One-time-pad lemma for 30, 45, 106, 154 | not found in this form | permutivity and secret sharing with automata: Mariot et al. 2026 (preprint) |
| Private only in 0, 51, 204; privacy behind walls | not found in this form (computation); walls known | Schüle and Stoop 2012, LC-G |
| Kink, self-share against mutual image | not found in this form (computation) | – |

**On the row "Encrypted images in the additive automata: known, Shannon 1949".** Shannon proves the condition for perfect secrecy, not its occurrence in automata. Correct is: principle known, occurrence not found in this form.

---

## Table for the document

| Statement | Status | Place |
|---|---|---|
| Losslessness depends on the support only (1.1) | known in its core | Shannon 1956 |
| A function of the past and of the future is a function of the present (1.2) | not found in this form, elementary | related: Gács and Körner, after Griffith et al. 2013 |
| Clocks are functions of the phase (1.3) | known in its core | Seabrook and Wiskott 2022, Prop. 3.5.2 |
| One part holds the other: criterion, counting, a deaf part learns nothing (2.1) | known in its core | Shannon 1956; Breuer 1995, pp. 206 f. |
| Cost in self-memory, full image as a replacement (2.2) | known in its core, reading not found | triangle inequality: Rajski 1961 |
| Mutually lossless state images are two readings of one clock; impossible in aperiodic chains (2.3) | known in its core, not found as a theorem about two parts | Bradley 2005, Theorem 3.1; Daon 2013, Theorem 1.1; Rajski 1961 for (h) |
| At offset 1 the union is sealed, free parts are two bits (2.4) | not found in this form | related: Ay and Polani 2008, Example 6; Johnson counter |
| Closed world of two parts: round trip ≥ q, equality exactly for even q (2.5) | not found in this form, the worlds are known | Cooper and Graham 2004, Theorems 1 and 19 |
| Two parts that determine each other at the same time have the same partition (3.1) | known | Wolpert 2008, Theorem 5 |
| No two inference devices infer each other | no contradiction, a different notion | Wolpert 2008, Theorems 1 and 3 |
| Self-memory and image together at most the capacity (4.1) | known in its core | Lizier et al. 2014, Eq. 1.38–1.40 |
| Image at most directed information (4.2a) | known | Massey 1990, Theorem 3 |
| Bound through every cut; the direct flow does not bound, relay; light cone (4.2b–d) | known in its core | Xu and Raginsky 2017, Lemma 2; El Gamal 1981; Ay and Polani 2008 |
| The outflow bound holds with the rest held fixed, for the averaged image only with an extra term (4.2e) | not found in this form, phenomenon known | Raginsky 2011, Theorem 1 |
| Delay bound with the self-share (4.3) | not found in this form | same construction: Xu and Raginsky 2017, Theorem 1 |
| Privacy as the never-separated share, noninterference (5.1) | known in its core | Goguen and Meseguer 1982, Def. 4; Kalman 1963, Theorem 5; Grigoletto and Ticozzi 2023 |
| Chain of five notions of privacy (5.2) | not found as a whole | model: Focardi and Gorrieri 1995 |
| Every image loses at least the private share (5.3) | known in its core | data processing; Köpf and Basin 2007 |
| Sealing, lossless images, inside of a visit (5.4) | known in its core | LC-G, S2; Markov property |
| Windows: the other's last visit through time reversal (6.1) | known in its core | Mijatović and Vysotsky 2020, Theorem 2.1 |
| Two windows hold each other's last visit, also with randomness; cycle of the exit states (6.2) | not found in this form | related: Colquhoun and Hawkes 1987 |
| Both whole last sojourns only without randomness (6.3) | not found in this form | – |
| N parts, one clock, N positions (7.1) | not found in this form | follows from 2.3 |
| Each of N parts holds each with an offset of its own (7.2) | construction known, reading not found | de Bruijn 1946 (two letters); Cooper and Graham 2004 |
| Closed world of N parts: p ≥ q^(N−1) (7.3) | not found in this form, the worlds are known | Cooper and Graham 2004 |
| Free parts without flow, common source and common noise are uncorrelated (8.1) | known in its core, for networks known; disputed as a general principle | Niemiro and Rajkowski 2023, Theorem 3.4; Steudel and Ay 2015; Reichenbach 1956; Hitchcock and Rédei 2020 |
| A pure source screens off, with its whole course (8.2) | known in its core, two-sided version not found | Niemiro and Rajkowski 2023, Theorem 3.2 |
| Encrypted images in the additive automata | principle known, occurrence not found | Shannon 1949, Theorem 6 |
| Leibniz's clocks and windowless monads | motif only | Leibniz 1696 |

---

## What the note may claim

- Instead of "new": "not found in this form", with a reference to this check.
- Not present 2.3 as an own discovery of the periodicity. Its own is the application to two parts that hold each other, together with (f), (g) and (i).
- 2.5, 7.2 and 7.3 not without Cooper and Graham 2004.
- Mark 2.2 and 2.3(h) as the triangle inequality.
- Introduce 4.3 as a cut bound with the self-share, not as a bound as such.
- List 8.1(b) as known.
- 6.2 and 6.3 are the statements for which the search produced the least that is related. In the field of aggregated chains, however, it was only a search in abstracts.

---

## Sources

**Checked entries of the old list** (Crossref, 24 December 2026; no notes of retraction or correction in the records):

- Ay, N., Polani, D. (2008). Information flows in causal networks. *Adv. Complex Syst.* 11(1), 17–41. https://doi.org/10.1142/S0219525908001465 [EX, version SFI 06-05-014; the journal version and its example numbers not compared]
- Breuer, T. (1995). The impossibility of accurate state self-measurements. *Philos. Sci.* 62(2), 197–214. https://doi.org/10.1086/289852 [EX]
- de Bruijn, N. G. (1946). A combinatorial problem. *Nederl. Akad. Wetensch. Proc.* 49, 758–764. No DOI. [EX; text, author and session of 29 June 1946 checked, volume and pages after the list of his publications at TU Eindhoven]
- Derpich, M. S., Silva, E. I., Østergaard, J. (2013). Fundamental inequalities and identities involving mutual and directed informations in closed-loop systems. arXiv:1301.6427 [FT searched]. **Does not carry 2.3.**
- El Gamal, A., Cover, T. M. (1980). Multiple user information theory. *Proc. IEEE* 68(12), 1466–1483. https://doi.org/10.1109/PROC.1980.11897 [NR]. DOI and last page now checked, content not.
- Goguen, J. A., Meseguer, J. (1982). Security policies and security models. *1982 IEEE Symp. Security and Privacy*, 11–20. https://doi.org/10.1109/SP.1982.10014 [EX]. Last page according to dblp; Crossref lists only p. 11.
- Grigoletto, T., Ticozzi, F. (2023). Algebraic reduction of hidden Markov models. *IEEE Trans. Autom. Control* 68(12), 7374–7389. https://doi.org/10.1109/TAC.2023.3279209; arXiv:2208.05968 [EX]. Journal data added.
- Hitchcock, C., Rédei, M. (2020). Reichenbach's common cause principle. *Stanford Encyclopedia of Philosophy*, 13 January 2020. https://plato.stanford.edu/entries/physics-Rpcc/ [EX]
- Kalman, R. E. (1963). Mathematical description of linear dynamical systems. *J. SIAM Control Ser. A* 1(2), 152–192. https://doi.org/10.1137/0301010 [EX]. DOI and last page now checked.
- Leibniz, G. W. (1696). "Second explanation of the new system". In: L. E. Loemker (ed.), *Philosophical Papers and Letters*, 2nd ed., Reidel, from p. 459. [NR in this edition]. First page according to the table of contents in the bibliography of bibliographia.co; the next piece begins on p. 462, the last page 460 is not confirmed.
- Massey, J. L. (1990). Causality, feedback and directed information. *Proc. 1990 Int. Symp. Inf. Theory and its Applications (ISITA-90)*, 303–305. No DOI. [FT, preprint: https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI532.pdf]. Conference, place and time (27–30 November 1990) are on the preprint; the pages 303–305 are not.
- Mijatović, A., Vysotsky, V. (2020). Stationary entrance Markov chains, inducing, and level-crossings of random walks. arXiv:1808.05010v3 [EX]. The same authors: Stationary entrance chains and applications to random walks. *Stoch. Process. Appl.* 188 (2025), 104668, https://doi.org/10.1016/j.spa.2025.104668, arXiv:2403.00619; an arXiv number of its own, the relation to the first paper not settled.
- Reichenbach, H. (1956). *The Direction of Time.* University of California Press. § 19, from p. 157. No DOI. [NR in the original]
- Shannon, C. E. (1949). Communication theory of secrecy systems. *Bell Syst. Tech. J.* 28(4), 656–715. https://doi.org/10.1002/j.1538-7305.1949.tb00928.x [EX, § 10, Theorem 6]. DOI and last page now checked.
- Wolpert, D. H. (2008). Physical limits of inference. *Physica D* 237(9), 1257–1281. https://doi.org/10.1016/j.physd.2008.03.040; arXiv:0708.1362 [EX]

**Added** (DOI checked at Crossref where given):

- Adler, R. L., Shields, P., Smorodinsky, M. (1972). Irreducible Markov shifts. *Ann. Math. Stat.* 43(3), 1027–1029. https://doi.org/10.1214/aoms/1177692569 [NR]
- Bradley, R. C. (2005). Basic properties of strong mixing conditions. A survey and some open questions. *Probab. Surv.* 2, 107–144. https://doi.org/10.1214/154957805100000104 [EX]
- Cassiano, K. K., Barbosa, V. C. (2014). Information integration in elementary cellular automata. arXiv:1410.7584 [EX]
- Colquhoun, D., Hawkes, A. G. (1987). A note on correlations in single ion channel records. *Proc. R. Soc. Lond. B* 230(1258), 15–52. https://doi.org/10.1098/rspb.1987.0008 [AB]
- Cooper, J. N., Graham, R. L. (2004). Generalized de Bruijn cycles. *Ann. Comb.* 8(1), 13–25. https://doi.org/10.1007/s00026-004-0201-y; arXiv:math/0402324 [FT]
- Daon, Y. (2013). Bernoullicity of equilibrium measures on countable Markov shifts. *Discrete Contin. Dyn. Syst.* 33(9), 4003–4015. https://doi.org/10.3934/dcds.2013.33.4003; arXiv:1206.4160 [EX]
- El Gamal, A. (1981). On information flow in relay networks. *Proc. IEEE National Telecom Conf.*, vol. 2, D4.1.1–D4.1.4 [NR, according to Lim et al. 2010]
- Focardi, R., Gorrieri, R. (1995). A classification of security properties for process algebras. *J. Comput. Secur.* 3(1), 5–33. https://doi.org/10.3233/JCS-1994/1995-3103 [NR]
- Focardi, R., Rossi, S., Sabelfeld, A. (2005). Bridging language-based and process calculi security. FoSSaCS 2005 [EX; pages not checked]
- Griffith, V., Chong, E. K. P., James, R. G., Ellison, C. J., Crutchfield, J. P. (2013). Intersection information based on common randomness. arXiv:1310.1538 [EX]
- Hunt, S., Sands, D., Stucki, S. (2023). Reconciling Shannon and Scott with a lattice of computable information. *Proc. ACM Program. Lang.* 7 (POPL), 1987–2016. https://doi.org/10.1145/3571740; arXiv:2211.10099 [EX]
- Köpf, B., Basin, D. (2007). An information-theoretic model for adaptive side-channel attacks. *Proc. CCS 2007*, 286–296. https://doi.org/10.1145/1315245.1315282 [NR]
- Landauer, J., Redmond, T. (1993). A lattice of information. *Proc. CSFW VI*, 65–70. https://doi.org/10.1109/CSFW.1993.246638 [NR]
- Lim, S. H., Kim, Y.-H., El Gamal, A., Chung, S.-Y. (2011). Noisy network coding. *IEEE Trans. Inf. Theory* 57(5), 3132–3152. https://doi.org/10.1109/TIT.2011.2119930; arXiv:1002.3188 (2010) [EX]
- Lizier, J. T., Prokopenko, M. (2010). Differentiating information transfer and causal effect. *Eur. Phys. J. B* 73, 605–615; arXiv:0812.4373 [EX; data from LC-G]
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2014). A framework for the local information dynamics of distributed computation in complex systems. https://doi.org/10.1007/978-3-642-53734-9_5; arXiv:0811.2690 [EX; data from LC-S]
- Mariot, L., Mazzone, F., Manzoni, L., Leporati, A. (2026). How to reconstruct (anonymously) a secret cellular automaton. arXiv:2604.11362, preprint [EX]
- Miller, W. A., et al. (2019). Geometric measures of information for quantum state characterization. arXiv:1905.07520 [EX]
- Niemiro, W., Rajkowski, Ł. (2023). Local dependence graphs for discrete time processes. *PMLR* 213, 772–790 (CLeaR 2023). https://proceedings.mlr.press/v213/niemiro23a.html [EX; pages corrected after the publisher's page]
- Penrose, O., Percival, I. C. (1962). The direction of time. *Proc. Phys. Soc.* 79(3), 605–616. https://doi.org/10.1088/0370-1328/79/3/318 [NR]
- Pizzi, A., et al. (2024). Bipartite mutual information in classical many-body dynamics. *Phys. Rev. B* [AB; volume and DOI not checked]
- Raginsky, M. (2011). Directed information and Pearl's causal calculus. *Allerton 2011*, 958–965. https://doi.org/10.1109/Allerton.2011.6120270; arXiv:1110.0718 [EX]
- Rajski, C. (1961). A metric space of discrete probability distributions. *Inf. Control* 4(4), 371–377. https://doi.org/10.1016/S0019-9958(61)80055-7 [NR]
- Rentmeester, C. (2014). Leibniz and Huayan Buddhism. PhilArchive RENLAH [EX, only the passage on the clocks]
- Schüle, M., Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. *Chaos* 22(4), 043143. https://doi.org/10.1063/1.4771662 [LC; the article number is not in the Crossref record]
- Scott, D. (1997). Leibniz and the two clocks. *J. Hist. Ideas* 58(3), 445–463. https://doi.org/10.1353/jhi.1997.0030 [NR, search hit]
- Seabrook, E., Wiskott, L. (2022). A tutorial on the spectral theory of Markov chains. arXiv:2207.02296; https://doi.org/10.1162/neco_a_01611 [EX]
- Shannon, C. E. (1953). The lattice theory of information. *Trans. IRE Prof. Group Inf. Theory* 1(1), 105–107. https://doi.org/10.1109/TIT.1953.1188572 [NR]
- Shannon, C. E. (1956). The zero error capacity of a noisy channel. *IRE Trans. Inf. Theory* 2(3), 8–19. https://doi.org/10.1109/TIT.1956.1056798 [EX]
- Steudel, B., Ay, N. (2015). Information-theoretic inference of common ancestors. *Entropy* 17(4), 2304–2327. https://doi.org/10.3390/e17042304; arXiv:1010.5720 [EX]
- Xu, A., Raginsky, M. (2017). Information-theoretic lower bounds for distributed function computation. *IEEE Trans. Inf. Theory* 63(4), 2314–2337. https://doi.org/10.1109/TIT.2017.2664813; arXiv:1509.00514 [EX]

Seen only in abstracts and marked so above: Aldini, Bravetti and Gorrieri 2004; Hillston, Marin, Piazza and Rossi 2021 (list of authors not checked); Ball et al. 1993. Taken from LC-G and LC-S: Bertschinger et al. 2008, Krakauer et al. 2020, Kiefer and Tang 2020, Tzeng 1992, Doyen et al. 2008, Meyer 1989, Hoffman et al.

---

## What remains unchecked

- **Content not seen:** El Gamal and Cover 1980; El Gamal 1981; Reichenbach 1956 (only excerpts through a search hit); Adler, Shields and Smorodinsky 1972; Rajski 1961; Focardi and Gorrieri 1995; Köpf and Basin 2007; Landauer and Redmond 1993; Penrose and Percival 1962.
- **Bibliographically open:** the pages 303–305 of Massey; the last page 460 of Leibniz in Loemker.
- **DOI resolution** through doi.org itself.
- **Example 6 of Ay and Polani** according to the working-paper version; whether it carries the same number in the journal is not checked.
- **Fields with a thin search:** aggregated chains and Markov renewal processes (6.2, 6.3), stochastic realization (1.2), shift registers and counters (2.4), orthomorphisms and parity arguments (2.5), linear secret sharing (automata).
- **Own derivations** (assignment of 2.5, 7.2, 7.3 to I-cycles; short proof of 2.3(d), (e); side finding on 7.3) have been cross-checked by no one.
