# Mutual images in the finite Markov setting: what two parts can hold of each other

As of 24 December 2026: first version of 23 December, revised after the independent verification of that version, the literature check and the verification of the automata study (all of 24 December). Theorems 2.8, 7.5 and 7.6 were added later on the same day. A changed passage usually names the finding it answers, for example *[after verification, F7]*, or stands in a line *Literature:*. Basis: the draft of 11 December ([`../../boundary_criterion/README.md#definition`](../../boundary_criterion/README.md#definition)), the notes on the boundary criterion and on the self-image ([`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md), [`../../../../theory/identity/the-self-image.md`](../../../../theory/identity/the-self-image.md)) with their proof appendices, and the half-filled German document "Wechselseitige Bilder" of 16 December 2026 ("the document" below; it is not in this repository), of which the question, a summary of the automata study, a table of statements with their literature status ("the table") and the list of sources survive. The proofs of that study were lost with the session that produced them; this text reconstructs the theory and proves it anew.

- **G** is the proof appendix of the boundary criterion ([`../../boundary_criterion/proofs/proofs.md`](../../boundary_criterion/proofs/proofs.md)); **G 1.1** is a theorem there, **G Def. 2** a definition, **G §1.3** a section.
- **C** is the proof appendix of clause 4, the self-image ([`../../self_image/proofs/proofs.md`](../../self_image/proofs/proofs.md)); **C 5.3** is a theorem there.
- The check scripts and their outputs are in `checks/`. Each script runs with `python3 <script>.py` in the folder `checks/` and needs only the standard library. `checks/mk.py` is an unchanged copy of `../../self_image/verification/theory_code/mk.py`; `checks/wb.py` extends it.
- **The verifier's report** is [`../verification/theory.md`](../verification/theory.md) (the verifier was not involved in the writing); its findings are cited as F1 to F8 (errors), L1 (gap), U1 to U14 (imprecisions) and E1 to E3 (open points that it settled). **The literature check** is [`../literature.md`](../literature.md). **The automata study** is [`../automata/report.md`](../automata/report.md), its verification [`../verification/automata.md`](../verification/automata.md).

**Status labels** as in G and C:
- *proved*: own, complete proof in this text.
- *known*: with a source; at most briefly proved here.
- *rewriting*: follows in one line from an identity or a definition.
- *recomputed*: zero tests, function tests and independence tests are exact (fractions); entropies are in floating point with `math.fsum`, and inequalities between them are tested with tolerance 10⁻⁹ bit.
- *refuted*: counterexample with numbers.
- *open*: not decided here; what was tried is stated.
- *added after verification*: not in the version that the verifier read first. Where the statement or its proof comes from the verifier or from the literature check, this is said. Everything with this label is proved and recomputed here and **has since been re-read by the verifier**, who found it correct ([`../verification/theory.md`](../verification/theory.md), section 7).
- *added later on 24 December*: Theorems 2.8, 7.5 and 7.6 and the sentences that refer to them, written after that re-check. They are proved and recomputed here and have **since been followed line by line, and tested with separate programs, by a reader who had no part in writing them**; no gap was found (section 11, point 13).

**The table is a memory, not an authority.** Each theorem carries a line *Table:* that says whether the table of the document lists the statement, with which status and which source. I have read none of these sources, with one exception made later, Cooper and Graham (2004) for 2.8 and 7.5. Whether a statement is known is for the literature check to decide; where it changes what may be cited or said, a line *Literature:* reports its verdict at the theorem, and section 0 gives its verdict for every statement. These verdicts and sources are the check's, not mine. **Nothing in this text claims novelty**; "not found in this form" says what a search did not find, nothing about priority. Where a statement of the table is false as worded, needs a further hypothesis or had to be made more precise, this is said at the theorem and collected in section 0.

---

## 0. Result

The question of 16 December had four parts: when can one part hold the state of another without loss, and when can two parts hold each other; what does it cost, in self-forgetting and in self-share; what of the other stays private, out of reach of every image; and what does this mean for the strong thesis. The answers, in the finite Markov setting. *[All six points were revised after the verification.]*

- **One part holds another.** A lossless image of another part at an offset is a property of the support of the kernel and therefore the same under observation and under intervention (1.1, 2.1). It is possible in worlds that generate randomness, and the part that is held may carry news, in the sense of a positive entropy rate (thermometer; Definition 7). The holder must be open, unless the other is one of its own coarsenings (2.1(c)). If every transition is noisy (strictly positive kernel), no image at an offset k ≠ 0 is lossless (2.1(e)). At the same time, no part determines a free other part, and no image follows an intervention (3.1).
- **Two simultaneous parts hold each other.** Mutually lossless state images with a nonzero round trip exist exactly between delayed, renamed copies that read one clock: both parts are functions of the phase of a periodic world, and their joint process is deterministic (2.3). In an aperiodic world there are none. The world itself may be random, but only inside the cyclic classes, where neither part sees it. If the two parts differ, both are open. At offsets (1, 1) the union is sealed, and free parts are two bits in a twisted swap (2.4). The round trip of two free parts takes at least as many steps as a part has states, whatever the rest of the world is, with equality only for even sizes (2.5, 2.6). Which round trips and offsets occur in a closed world of two parts is settled (2.8). N parts that all hold each other, with at least one nonzero round trip, are readings of one sequence at N positions; de Bruijn cycles realize this for every size (7.1, 7.2), with positive round trips of at least |Ω|/q in a closed world (7.3). For N ≥ 3 this bound is attained for every number of parts and states except three bits, where it cannot be (7.4, 7.5), and the smallest positive round trip is then always e·|Ω|/q with a divisor e of q; every divisor occurs, except e = 1 for three bits (7.6). *[Last sentence and the reference to 2.8 added later on 24 December.]*
- **Two windows hold each other.** The image of the other's last visit is the hitting distribution of the time-reversed chain (6.1). Two windows can hold each other's last visit without loss in aperiodic worlds that generate randomness; the smallest example in which each image takes at least two values has four states and one lazy state (6.2(e)). The periodicity that simultaneous parts need does not carry over. What does carry over: the exit states are then passed around one deterministic cycle, so that no news crosses (6.2(c)); and if both are to hold the other's whole last sojourn, a covering world is a deterministic cycle (6.3(b)).
- **Cost.** A part that holds a part of the same size completely holds of its own earlier state only what the other already shared (2.2(b), 2.3(b)). The two losses of a mutual image add up to at least what either part forgets about itself over the round trip (2.3(h)). Which flow bounds an image depends on the image measure (4.2). Under π, the image with the rest held fixed, W, is at most k times the inflow of every cut between the parts, in particular k times the inflow of the holder and k times the outflow of the part held; it is not bounded by the directed information given part 1 alone (one-time pad). The image averaged over the rest, $\bar W$, is at most the directed information and k times the inflow of the holder, but not k times the outflow. Neither is bounded by the direct flow (relay). If the holder holds a part of its own size completely after k steps, its self-share is at most $1-(1-I(Y^1;Y^2)/H)/k$ (4.3(b)); without equal sizes this fails.
- **Privacy.** What of part 2 never changes the future of part 1 is private for part 1. Five notions of privacy form a chain, from "mute" to "no averaged image under a given reference", in which no implication can be reversed (5.2), and every image under intervention loses at least the private share (5.3). A lossless image leaves nothing private; a deaf part finds everything private; for a window, the inside of another's sojourn is screened by its last state (5.4).
- **Correlation without an image.** Two parts are independent if their sealed hulls are free and move independently (8.1(a)). In a world without a rest this means: two parts are correlated only if one hears the other or their transitions share randomness in one step. In a network of conditionally independent coordinates: only if there is a directed path between them or a common ancestor, and without a path the common ancestors screen them off by their whole path (8.1(b), 8.2). With a rest and shared randomness the short list "flow, common source, common noise of the two parts" is incomplete: one part and the rest may share randomness in a step, and the other part hears the rest later (8.1(d)).

**The 21 theorems of the first version (sections 2 to 8) and its three lemmas are proved in this text; the independent verification found no error in these proofs.** It found eight errors, one gap and fourteen imprecisions, most of them in the sentences in words that the first version drew from correct theorems, one in the claim of a theorem (the irreversibility in 5.2), and it settled three open points. I checked every finding by own computation or own proof and could refute none; all are corrected here. *Added after verification:* Lemma 1.4 (news); Theorems 2.6, 2.7 and 7.4, which contain the three settled open points (2.6, 2.7(b) and 7.4(a) from the verifier, 7.4(b) from a side finding of the literature check, 2.7(a), (c), (d) written while checking them); the parts 2.1(e), 4.2(f), 8.1(d), the equivalence in 5.2 and the proof in the closing remark of 8.2. These are proved and recomputed here; the verifier has since re-read them and found them correct (report, section 7; point 13 of section 11). Nothing is stated as a conjecture; what is open is in section 11. Every theorem was checked on small chains (section 9): zero, function and independence tests exactly, entropies in floating point; the checks of sections 5, 7 and 8.2 rest partly on random families and constructed examples. *Added later on 24 December:* Theorems 2.8, 7.5 and 7.6, which settle the open points 5 and 6 of section 11 except for the sets of positions; since followed line by line, and tested with separate programs, by a reader who had no part in writing them; no gap was found.

### When can images between two parts be lossless?

| Image | lossless | Theorem |
|---|---|---|
| Part 2 in part 1, same time | exactly when part 2 is a coarsening of part 1; never for free parts | 3.1 |
| Part 2 in part 1, offset k ≥ 1 | exactly when the sets $D_b$ are pairwise disjoint (support condition); then part 1 is open or part 2 is its coarsening; possible with h(K) > 0, never if K is strictly positive | 1.1, 2.1 |
| Mutual, offsets (0, 0) | exactly when the partitions coincide | 3.1 |
| Mutual, round trip m ≠ 0 | exactly when both parts are readings of one clock, $u_2=f\circ u_1(\cdot+k)$ with a bijection f, and m is a lag at which $u_1$ determines itself; never if K is aperiodic | 2.3 |
| Mutual, offsets (1, 1), free parts | only for two bits, the pair in a twisted swap; the rest is arbitrary | 2.4 |
| Mutual, free parts, any rest, round trip m ≠ 0 | only with a round trip of at least q steps; of exactly q steps only for even q and k ≡ l ≡ q/2 (mod q) | 2.6 |
| Mutual, closed two-part world, round trip m ≠ 0 | only if K is a cyclic permutation; the smallest self-determining lag p is a multiple of q that divides q²; p = q only for even q and k ≡ l ≡ q/2; for q ≥ 3 every such multiple occurs, except p = q for odd q; the offset k is tied to p by a congruence, and for q ≥ 3 every offset that it allows occurs unless p divides k, or 2k if q²/p is odd | 2.5, 2.7, 2.8 |
| N parts, each holds each, at least one round trip ≠ 0 | only as readings of one clock at N positions; de Bruijn cycles for all q, N; in a closed world of N ≥ 3 parts p = $e\,q^{N-1}$ with a divisor e of q; every divisor occurs, also e = 1, the bound, except e = 1 for (q, N) = (2,3) | 7.1–7.6 |
| Window 1 of the last visit of window 2 | exactly when every reversed hitting distribution on $A_2$ from a state of $A_1$ is a point mass | 6.1 |
| Two windows, last visits, mutual | exactly when 6.1 holds in both directions; then each class has one exit state and the exit states are passed around one deterministic cycle; possible with h(K) > 0 and aperiodic K | 6.1, 6.2 |
| Two covering windows, whole last sojourns, mutual | exactly when h(K) = 0 | 6.3 |

*[After verification: the row on free parts beside a rest is new (E1); the rows on the offset k ≥ 1, on the closed two-part world and on N parts were extended (U14, E3, E2). The last two were brought up to date later on 24 December (2.8, 7.5, 7.6).]*

### The statements

| No. | Statement (short) | Status | Table of 16 December | Check script |
|---|---|---|---|---|
| 1.1 | Losslessness is a support property, independent of the reference | proved | – | `m1` |
| 1.2 | A function of the past and of the future is a function of the present | proved | – | – |
| 1.3 | Clocks have length dividing d and are functions of the phase | proved | – | `m1` |
| 1.4 | A part carries no news exactly when it is a function of the phase | proved; recomputed; added after verification (F7) | – | `m1` |
| 2.1 | One-way image: criterion, counting, a sealed holder gains nothing, possible with news; never lossless at k ≠ 0 if K is strictly positive | proved; recomputed; (e) added after verification (U14) | not listed | `m1`, `m7` |
| 2.2 | Self-memory ≤ I(Y¹;Y²) + H(Y¹) − H(Y²) + loss; a full image of a part of equal size is a replacement | rewriting (triangle inequality of conditional entropy); recomputed | not listed ("theorem about the swap" in the automata summary) | `m1` |
| 2.3 | Mutually lossless ⇒ renamed copies, shifted in time; with a nonzero round trip also readings of one clock, pair process deterministic, impossible if aperiodic, both open if the partitions differ; losses ≥ self-forgetting over the round trip | proved; recomputed | listed (2.3), "not found as a theorem"; made more precise | `m1` |
| 2.4 | Offsets (1,1): union sealed; free parts are two bits | proved; recomputed | listed (2.4), "not found" | `m1`, `m5` |
| 2.5 | Closed two-part world: m ≥ q, equality iff q even | proved; recomputed | not listed | `m5` |
| 2.6 | Free parts beside any rest: round trip ≥ q, equality only for even q; with a rest p need not divide q² | proved; recomputed; added after verification, from the verifier (E1) | not listed | `m7`, `m1` |
| 2.7 | Closed two-part world: q divides p; q = 9: p = 27 and p = 81 occur; q = 4, 6, 8: every multiple of q dividing q²; congruence between offset and lag | proved; recomputed; added after verification, (b) from the verifier (E3) | not listed | `m7` |
| 2.8 | Closed two-part world: exactly which offsets and round trips occur; the smallest positive one can be any multiple of q dividing q², except q for odd q and 4 for q = 2 | proved; recomputed; added later on 24 December, since followed line by line by another reader | not listed | `m8` |
| 3.1 | Simultaneous determination ⇔ refinement; mutual ⇔ same partition; never for free parts | proved (trivial); recomputed | listed (3.1), "known" | `m1` |
| 4.1 | Self-memory + image ≤ capacity | rewriting; recomputed | not listed | `m2` |
| 4.2 | $\bar W$ ≤ directed information; W ≤ k·inflow of every cut under π; neither ≤ k·direct flow; light cone; outflow bound for $\bar W$ only with an extra term; other references: sum of the one-step inflows | proved; recomputed; (f) added after verification (F3) | listed (4.2, two rows), "known" and "known in its core"; outflow bound corrected | `m2`, `m7` |
| 4.3 | Delay bound with the self-share; sharp; bound on the self-share for parts of equal size | proved; recomputed; (b) widened after verification (U6) | listed (4.3), "not found in this form" | `m2`, `m1`, `m7` |
| 5.1 | Privacy = never separated = noninterference; computable | rewriting; recomputed | listed (5.1–5.4), "known in its core" | `m3` |
| 5.2 | Chain P0 ⇒ P1 ⇒ P2 ⇒ P3 ⇒ P4(ρ), P3 ⇒ P5, none reversible; P4 for all product references ⇔ P3 | proved; recomputed; equivalence added after verification (F6) | listed, "the chain as a whole not found"; the chain is reconstructed | `m3`, `m7` |
| 5.3 | Every image under intervention loses at least the private share | proved; recomputed | listed (5.1–5.4) | `m3` |
| 5.4 | Sealing, asymmetry, lossless ⇒ nothing private; windows | proved; recomputed | listed (5.1–5.4) | `m3`, `m4` |
| 6.1 | Last visit of the other window by time reversal; criterion; holder open | proved; recomputed | listed (6.1), "known in its core" | `m4` |
| 6.2 | Two windows mutually lossless: deterministic handover cycle; possible with randomness in an aperiodic world | proved; recomputed | not listed (finding of the earlier verifier) | `m4`, `m7` |
| 6.3 | No news; whole sojourns mutually ⇒ h(K) = 0 for covering windows | proved; recomputed | not listed | `m4` |
| 7.1 | N parts: one clock, positions | proved; recomputed | not listed | `m5` |
| 7.2 | de Bruijn worlds: each of N parts holds each | construction known; proved; recomputed | listed (7.2), "construction known, reading not found" | `m5` |
| 7.3 | Closed N-part world: p ≥ $q^{N-1}$ | proved; recomputed | not listed | `m5` |
| 7.4 | The bound of 7.3 is attained for some (q, N) with N ≥ 3; where it is, all positions are congruent mod q and $q^{N-2}$ ≥ N, which excludes three bits | proved; recomputed; added after verification, (a) from the verifier (E2) and the literature check, (b) from the literature check | not listed | `m7` |
| 7.5 | The bound of 7.3 is attained for all (q, N) with N ≥ 3 except (2, 3) | proved; recomputed; added later on 24 December, since followed line by line by two other readers | not listed | `m8` |
| 7.6 | Closed world of N ≥ 3 parts: p = $e\,q^{N-1}$ with e dividing q, every e occurs except e = 1 for (2, 3) | proved; recomputed; added later on 24 December, since followed line by line by another reader | not listed | `m8` |
| 8.1 | Free hulls with product step ⇒ independent; networks: path or common ancestor; pair without a rest: one hears the other or common noise; with a rest a further way | proved; recomputed; (d) added after verification (F1) | listed (8.1, 8.2), "known in its core, disputed as a general principle"; hypotheses added, wording corrected | `m6`, `m7` |
| 8.2 | Each source alone; a pure source screens off by its path; collider; common part; networks without a path | proved; recomputed; closing proof added after verification (L1) | listed (8.1, 8.2) | `m6`, `m7` |

`m1` to `m8` stand for the scripts `checks/m1_state_images.py`, `checks/m2_bounds.py`, `checks/m3_privacy.py`, `checks/m4_windows.py`, `checks/m5_n_parts.py`, `checks/m6_correlation.py`, `checks/m7_after_verification.py` and `checks/m8_round_trips.py` (section 9).

### Literature status (check of 24 December)

Verdicts and sources as in the table at the end of [`../literature.md`](../literature.md); I have not read the sources. *Known*: stated so in the literature. *Known in its core*: the step that carries the statement is there; wording or setting differ. *Not found in this form*: the search described there did not find it; this says nothing about priority.

| No. | Verdict of the literature check | Named there |
|---|---|---|
| 1.1 | known in its core | Shannon 1956 (zero-error capacity depends on the support only) |
| 1.2 | not found in this form; elementary | related: common part of two variables (Gács and Körner, after Griffith et al. 2013) |
| 1.3 | known in its core | Seabrook and Wiskott 2022, Prop. 3.5.2 |
| 2.1 | known in its core | Shannon 1956; Breuer 1995, pp. 206 f. (counting) |
| 2.2 | known in its core (triangle inequality of conditional entropy); the reading as a replacement not found | Rajski 1961 |
| 2.3 | known in its core; not found as a theorem about two parts that hold each other; (f), (g), (i) not found | Bradley 2005, Theorem 3.1; Daon 2013, Theorem 1.1; Rajski 1961 for (h). Derpich, Silva and Østergaard 2013 does not bear on it. |
| 2.4 | not found in this form | related: Ay and Polani 2008, Example 6 (plain swap); the twisted swap is the two-stage Johnson counter |
| 2.5 | not found in this form; the worlds are known | Cooper and Graham 2004, Theorems 1 and 19 |
| 3.1 | known | Wolpert 2008, Theorem 5 |
| 4.1 | known in its core | Lizier, Prokopenko and Zomaya 2014, Eq. 1.38–1.40 |
| 4.2(a) | known | Massey 1990, Theorem 3 |
| 4.2(b)–(d) | known in its core | Xu and Raginsky 2017, Lemma 2; El Gamal 1981; Ay and Polani 2008 |
| 4.2(e) | not found in this form; the phenomenon is known | Raginsky 2011, Theorem 1 |
| 4.3 | not found in this form | same construction: Xu and Raginsky 2017, Theorem 1 |
| 5.1 | known in its core | Goguen and Meseguer 1982, Def. 4; Kalman 1963, Theorem 5; Grigoletto and Ticozzi 2023 |
| 5.2 | the chain as a whole not found | model of such a taxonomy: Focardi and Gorrieri 1995 |
| 5.3 | known in its core | data processing; Köpf and Basin 2007 |
| 5.4 | known in its core | hitting distributions as in the check for G; Markov property |
| 6.1 | known in its core | Mijatović and Vysotsky 2020, Theorem 2.1 |
| 6.2 | not found in this form | related: Colquhoun and Hawkes 1987 |
| 6.3 | not found in this form | – |
| 7.1 | not found in this form | follows from 2.3 |
| 7.2 | construction known, reading not found | de Bruijn 1946 (two letters only); Cooper and Graham 2004 |
| 7.3 | not found in this form; the worlds are known | Cooper and Graham 2004 |
| 8.1 | known in its core; (b) known; disputed as a general principle | Niemiro and Rajkowski 2023, Theorem 3.4; Steudel and Ay 2015; Reichenbach 1956; Hitchcock and Rédei 2020 |
| 8.2 | known in its core; the two-sided version of (b) not found | Niemiro and Rajkowski 2023, Theorem 3.2 |

Lemma 1.4, 2.1(e), 2.6, 2.7, 4.2(f), 7.4 and 8.1(d) were written after the check and have no verdict. Of these, the content of Lemma 1.4 is standard ergodic theory according to what the check says under 2.3, the worlds of 2.7 and 7.4 are generalized de Bruijn cycles (Cooper and Graham 2004), and 7.4(a) appears in the check itself as an own computation, not as a literature finding. Theorems 2.8, 7.5 and 7.6 came later still. *[Added later on 24 December: the [supplement to the check](../literature.md#supplement-24-december-2026) has a verdict for each of these statements.]* For 6.2 and 6.3 the check notes that the search in the neighbouring field (aggregated Markov chains of ion channels) was a search in abstracts only.

### Where the table of the document must be corrected

No numbered statement of the table is false in the form reconstructed here. Three rows need a correction or a further hypothesis (1, 2 and 4 below); one conclusion, which according to the finding of the earlier verifier the lost text drew from the result for simultaneous parts, is false (3); 5 to 7 are remarks. Items 2, 3 and 4 were themselves corrected after the verification (F3, U3, F1); 8 to 10 were added after the verification and the literature check.

1. **Row 2.3.** "Copies with entropy rate 0" is correct for the two parts and their joint process, not for the world: the four-state world of 2.3(i) has h(K) = 1/3 bit. The hypothesis is a nonzero round trip. The statement can be strengthened: the parts are readings of one clock, which is impossible in an aperiodic world (2.3(d), (e)). *Sources:* according to the literature check, Derpich, Silva and Østergaard (2013) does not bear on the statement and should be dropped as a source for it, and Breuer (1995) carries only the counting; the impossibility in aperiodic chains and the binding to the phase follow from standard mixing theory (Bradley 2005, Theorem 3.1), so the periodicity is not a finding of this text. See 2.3.
2. **Row 4.2, "bound by inflow and outflow".** Under π the outflow bound holds for the image with the rest held fixed: $W_k\le kA_2$. For the image averaged over the rest it is false under π: in the two-thermometer world part 2 has outflow 0 and $\bar W_1=0.00685529$ bit. Correct under π is $\bar W_k\le I(R_t;Y^2_t\mid Y^1_t)+kA_2$ (4.2(e)). A product reference does not rescue "k times the outflow": then $\bar W_k(\rho)\le W_k(\rho)\le I_\rho(E^2_{t+k};X_t\mid E^2_t)$, and this is at most the sum of the one-step outflows along the evolving law, $\sum_{j<k}A_2(\rho K^j)$, not k times the outflow under π or under ρ (4.2(f): thermometer, lock). And the row "image at most directed information" is true of $\bar W$, not of W (one-time pad). *Sources:* for the cut bound the literature check names El Gamal (1981) and Cover and Thomas (2006), or Xu and Raginsky (2017, Lemma 2), in place of El Gamal and Cover (1980).
3. **Row 6.1.** The formula is correct. The step from simultaneous parts to windows is not: simultaneous parts that hold each other without loss with a nonzero round trip need a periodic world (2.3(e)), two windows that hold each other's last visit do not *[N3]*. They can hold each other's last visit without loss in an aperiodic world that generates randomness (6.2(e)), as the earlier verifier found. A world without randomness is needed in neither form (2.3(i)). The statements that replace it are 6.2(c) and 6.3.
4. **Row 8.1, 8.2.** "Correlation only through a common source or common noise" is too short in three ways. It needs the hypothesis that neither part hears the other; otherwise flow is a further way. It needs free parts; otherwise a common part is one (8.2(d)). And with a rest it misses a way even then: randomness shared in one step between one part and the rest, which the other part hears later (8.1(d)); "common noise" has to be read as randomness shared between the sealed hulls of the two parts, not between the parts. Correct as worded are 8.1(c) for a world without a rest, 8.1(b) for networks of conditionally independent coordinates (known: Niemiro and Rajkowski 2023, Theorem 3.4, according to the literature check) and 8.1(a) in general.
5. **Row 2.4.** Correct; "product form" can be read as "free parts", and a rest is allowed. It also follows from 2.6. The literature check notes that the twisted swap is the two-stage Johnson counter.
6. **Rows 5.1 to 5.4.** The chain 5.2 is the one that the definitions give; whether the lost text had the same chain is unknown. In it, "no image in any state ⇒ no averaged image" holds for each fixed product reference and cannot be reversed for a fixed one; for all product references together the two are equivalent (5.2).
7. The rows without numbers (Wolpert's inference devices; encrypted images; Leibniz) are not statements of this text; the first is only recorded (7.2; the literature check confirms "no contradiction" and advises "a different notion" instead of "a stronger notion"), the other two appear as X4 in 5.2 and as 8.2(d).
8. **Row 7.2, and the statements 2.5, 2.7, 2.8 and 7.3 to 7.6 if they enter the table.** The closed worlds in which all parts hold each other are generalized de Bruijn cycles in the sense of Cooper and Graham (2004), who must be cited; de Bruijn (1946) covers two letters only (literature check).
9. **Automata summary.** "Lossless it never becomes" is a consequence of Lemma 1.1: independent flip noise on every cell makes K strictly positive, and then no image at an offset k ≠ 0 is lossless, one-way or mutual, and for free parts none at offset 0 either (2.1(e)); 2.3(h) and 4.1 give the quantitative side. The automata report uses "lossless", "entirely private" and "mutual image" in senses that differ from Definitions 1, 5 and 2 here (section 1.5); its numbers for these terms cannot be read as instances of the theorems of section 2.
10. **Statements that the table can add.** The round trip of free parts is at least q with any rest (2.6); in a closed two-part world p is a multiple of q that is tied to the offset by a congruence, and for q = 9 both p = 27 and p = 81 occur (2.7); the bound of 7.3 is attained for all (q, N) with N ≥ 3 except three bits, which a necessary condition excludes (7.4, 7.5). For closed worlds whose parts all hold each other it is settled which round trips occur (2.8, 7.5, 7.6).

---

## 1. Setting and definitions

### 1.1 Carried over

- Ω is finite, K irreducible with stationary distribution π > 0, $P_\mu$ the law of the chain $(X_t)$ with $X_0\sim\mu$, $P_\omega=P_{\delta_\omega}$. An **intervention** $do(X_t=\omega)$ sets the full world state; the future then has the law $P_\omega$ (G §1.1). Entropies are in bit; $h(K)=\sum_\omega\pi(\omega)H(K(\omega,\cdot))$ is the entropy rate of the world.
- Under $P_\pi$ the chain is stationary and extends to all times t ∈ ℤ. "Under π" always means this stationary process.
- **Factor (simultaneous part):** σ: Ω → Σ surjective, |Σ| ≥ 2, $Y_t=\sigma(X_t)$, fiber partition $\mathcal P_\sigma$. *Proper* means: σ is not injective. Sealed, perspective $\Pi_S$ and self-share $e(S)=I(Y_1;Y_0)/I(Y_1;X_0)$ as in G Def. 1 and 2; inflow $Z(S)=I(Y_1;X_0\mid Y_0)=(1-e(S))\,I(Y_1;X_0)$ under π as in C §1.1.
- **Window (alternating part):** ∅ ≠ A ⊊ Ω with trace $Z_m$, trace kernel $T_A$, hitting distributions $h_x$ (x ∉ A) as in G §1.3.
- **Period.** d is the period of K, the greatest common divisor of the lengths of all closed paths in the support graph. There is a map D: Ω → ℤ_d, the *phase*, with D(z) = D(x) + 1 whenever K(x,z) > 0; its fibers are the cyclic classes (known). K is aperiodic if d = 1.

### 1.2 Two parts

**Two simultaneous parts** are two factors $\sigma_1:\Omega\to\Sigma_1$ and $\sigma_2:\Omega\to\Sigma_2$ with states $Y^1_t=\sigma_1(X_t)$ and $Y^2_t=\sigma_2(X_t)$.
- They are called **free** if the pair map $(\sigma_1,\sigma_2):\Omega\to\Sigma_1\times\Sigma_2$ is surjective: every combination of part states occurs. Then, since π > 0, the pair $(Y^1_t,Y^2_t)$ has full support on $\Sigma_1\times\Sigma_2$.
- **Product form:** $\Omega=\Sigma_1\times\Sigma_2\times\Sigma_R$, ω = (a, b, r), with the projections as factors and the **rest** $R_t$. $\Sigma_R$ may have a single element; then the two parts are the whole world ("no rest", a *closed two-part world*). Parts in product form are free. The environment of part 2 is $E^2_t=(Y^1_t,R_t)$, that of part 1 is $E^1_t=(Y^2_t,R_t)$.
- Statements about images under π need only two factors. Statements about interventions *on one part alone* need product form: only there can two world states differ in part 2 and in nothing else.

**Two alternating parts** are two disjoint windows $A_1,A_2\subset\Omega$, both nonempty. $R=\Omega\setminus(A_1\cup A_2)$ may be empty; then the windows are called **covering**.

### 1.3 The image of one part in another

As in C Def. 1, an image is a reading of the states of the holder as distributions over a target; the best reading is the Bayes image, and everything below concerns it (C Lemma 1.1).

**Definition 1 (image with offset).** Let k ∈ ℤ. The image that part 1 carries **of part 2 at offset k** is the reading of $Y^1_{t+k}$ with target $Y^2_t$. Its loss under π is

$$
L^{1\leftarrow2}_k:=H(Y^2_t\mid Y^1_{t+k}).
$$

- k ≥ 1 is a look-back (a record), k = 0 a simultaneous image, k < 0 a preview of the other part.
- The image is **lossless** if $L^{1\leftarrow2}_k=0$: $Y^2_t$ is almost surely a function of $Y^1_{t+k}$ (determining, C Def. 2). The weaker notion "sufficient", which C Def. 2 defines for targets in the future, could be defined for a target in the past as well ($I(Y^2_t;X_{t+k}\mid Y^1_{t+k})=0$: part 1 holds of the earlier state of part 2 all that the world still holds); it is not considered here.
- **Self-memory** of part 1 at offset k is $I(Y^1_{t+k};Y^1_t)$, its **self-forgetting** $H(Y^1_t\mid Y^1_{t+k})=H(Y^1)-I(Y^1_{t+k};Y^1_t)$.
- $H(Y^i):=H(\sigma_{i*}\pi)$, and $I(Y^1;Y^2):=I(Y^1_t;Y^2_t)$ is the simultaneous mutual information under π.

**Definition 2 (mutual image).** The two parts hold **mutual images** at offsets (k, l) if part 1 carries an image of part 2 at offset k and part 2 one of part 1 at offset l. They are **mutually lossless** if $L^{1\leftarrow2}_k=0$ and $L^{2\leftarrow1}_l=0$. The **round trip** is m = k + l. The case of interest is k, l ≥ 0, each part holding the other's present or past; then m ≥ 1 unless k = l = 0. The theorems are stated for all k, l ∈ ℤ, because the proofs need only m ≠ 0.

**Definition 3 (under intervention, clause 1).** In product form, let ρ be a reference for $X_t$ (a distribution on Ω). The degrees of the image of part 2 for part 1 at offset k ≥ 1 are

$$
W^{1\leftarrow2}_k(\rho):=I_\rho(Y^1_{t+k};Y^2_t\mid Y^1_t,R_t),\qquad \bar W^{1\leftarrow2}_k(\rho):=I_\rho(Y^1_{t+k};Y^2_t\mid Y^1_t).
$$

- W holds the rest fixed, $\bar W$ averages over it. In the automata summary of the document these are G and F.
- $W^{1\leftarrow2}_k(\rho)>0$ for a reference with full support means: there are a, r and b ≠ b′ such that $Y^1_k$ has different laws under $P_{(a,b,r)}$ and $P_{(a,b',r)}$. This is clause 1 for a difference in part 2 alone, and it does not depend on which full-support reference is used.
- **Which of the two is an image under intervention.** For every reference, $W_k(\rho)$ is an average over interventions on part 2 with part 1 and the rest held fixed: given $(Y^1_t,R_t)=(a,r)$ it compares the laws of $Y^1_k$ under $P_{(a,b,r)}$ for the different b. $\bar W_k(\rho)$ is such an average only under a **product reference** $\rho=\rho_1\otimes\rho_2\otimes\rho_R$ with full support, for instance uniform (u) or the product of the marginals of π (⊥): there the rest is drawn independently of part 2. Under a product reference $\bar W\le W$, because $Y^2_t$ is independent of $R_t$ given $Y^1_t$: $\bar W=I(Y^1_{t+k};Y^2_t\mid Y^1_t)\le I(Y^1_{t+k},R_t;Y^2_t\mid Y^1_t)=W$.
- **Reference π:** the stationary process. $W(\pi)$ is an image under intervention with π-weights (remark on G Def. 2). $\bar W(\pi)$ is not *[after verification, U8]*: it fixes only $Y^1_t$, and part 2 may be correlated with the rest, so that $\bar W(\pi)>0$ is possible although no intervention on part 2 ever changes part 1 (two thermometers, 4.2(e)). $\bar W(\pi)$ is the observed conditional dependence; it is what the directed information bounds (4.2(a)). Without an argument, W and $\bar W$ mean reference π.
- The reference is a stipulation, as in G §1.4 and C Def. 4. Independent of it, among references with full support, are only $W_k=0$, losslessness (Lemma 1.1) and never-separation (Definition 5); $\bar W_k=0$ is not (X4 in 5.2) *[after verification, F4]*.

**Definition 4 (flows).** In product form, under π:
- **inflow of part 1:** $Z_1:=I(Y^1_{t+1};X_t\mid Y^1_t)=(1-e(S_1))\,I(Y^1_{t+1};X_t)$;
- **outflow of part 2:** $A_2:=I(E^2_{t+1};Y^2_t\mid E^2_t)$, the inflow of the environment of part 2 regarded as a part;
- **direct flow from 2 to 1:** $D^{1\leftarrow2}:=W^{1\leftarrow2}_1=I(Y^1_{t+1};Y^2_t\mid Y^1_t,R_t)$;
- **inflow of a cut:** for a set U of coordinates that contains part 1 and not part 2, $Z(U)=I(U_{t+1};X_t\mid U_t)$. U = part 1 gives $Z_1$, U = (part 1, rest) gives $A_2$.
- **under another law** *[added after verification, F3]*: for a law ν of $X_t$, $Z_\nu(U):=I_\nu(U_{t+1};X_t\mid U_t)$ and $A_2(\nu):=Z_\nu(E^2)$ are the one-step inflow of the cut and the one-step outflow of part 2 when the world state has the law ν (used in 4.2(f)).

**Definition 5 (privacy).** In product form, two states b, b′ of part 2 are **never separated by part 1** if for all a, r

$$
P_{(a,b,r)}\big((Y^1_1,Y^1_2,\dots)\in\cdot\big)=P_{(a,b',r)}\big((Y^1_1,Y^1_2,\dots)\in\cdot\big),
$$

that is, if (a,b,r) and (a,b′,r) lie in the same class of the perspective $\Pi_{S_1}$ for all a, r (G Def. 1). This is an equivalence relation $\approx_1$ on $\Sigma_2$ with class map c. What lies inside a class is **private for part 1**. For a reference $\rho_2$ on $\Sigma_2$ the **private share** is $H_{\rho_2}(Y^2\mid c(Y^2))$. Part 2 is **entirely private for part 1** if $\approx_1$ has a single class (this is P2 in 5.2; "no image at any single offset", P3, is weaker; *sentence added after the verification of the automata study*). The local version, for fixed (a, r), is $b\approx_{a,r}b'$ with class map $c_{a,r}$.

**Definition 6 (windows).** Let $A_1,A_2$ be disjoint windows and $(X_t)_{t\in\mathbb Z}$ the stationary chain.
- At a time t with $X_t\in A_1$, the **last visit of window 2** is $\Lambda^2_t:=X_\lambda$ with $\lambda=\max\lbrace s<t:X_s\in A_2\rbrace$; λ is finite almost surely by recurrence. $\Lambda^2_t$ is the latest trace state of window 2, its "present" in its own time.
- The image that window 1 carries of the last visit of window 2 is the reading of its current trace state $X_t\in A_1$ with target $\Lambda^2_t$; its loss is $H(\Lambda^2\mid Z^1)$ under the stationary trace measure of window 1 ($X_t$ conditioned on $A_1$, law $\pi_{A_1}$).
- $\hat K(x,y):=\pi(y)K(y,x)/\pi(x)$ is the time reversal, an irreducible kernel with the same π. $\hat h^{(2)}_x$ is the law of the first state in $A_2$ of the $\hat K$-chain started in x, at a time ≥ 1.
- T is the trace kernel on $A_1\cup A_2$. A **sojourn** of window i is a maximal run of consecutive trace states in $A_i$; its last state is its **exit state**. $E_i:=\lbrace x\in A_i:T(x,A_j)>0\rbrace$ (j ≠ i) is the set of possible exit states. For covering windows T = K, and a sojourn is a maximal time interval that the world spends in $A_i$.

### 1.4 Four lemmas

**Lemma 1.1 (losslessness is a property of the support).** Let k ≥ 0. Under π, $Y^2_t$ is almost surely a function of $Y^1_{t+k}$ if and only if there is f: Σ₁ → Σ₂ with

$$
\sigma_2(x)=f(\sigma_1(z))\qquad\text{for all }x,z\text{ with }K^k(x,z)>0 .
$$

Equivalently, the sets $D_b:=\lbrace\sigma_1(z):K^k(x,z)>0,\ \sigma_2(x)=b\rbrace$, b ∈ Σ₂, are pairwise disjoint. For k < 0 the same holds with $\sigma_2(z)=f(\sigma_1(x))$ for all x, z with $K^{|k|}(x,z)>0$. Consequently the condition is the same for every law of $X_t$ with full support: in product form, an image is lossless under π if and only if it is lossless under every product reference, that is, under intervention.

*Proof.* For k ≥ 0, $(X_t,X_{t+k})$ has the law $\pi(x)K^k(x,z)$, whose support is $\lbrace K^k(x,z)>0\rbrace$ because π > 0. A variable is almost surely a function of another exactly when it is constant on the support fibers. Every z occurs as a later state, since $\pi(z)=\sum_x\pi(x)K^k(x,z)>0$; so f is determined on all of Σ₁. The sets $D_b$ are the fibers of f. Any other law with full support for $X_t$ has the same support for the pair. For k < 0 exchange the roles of the two times. ∎

**Lemma 1.2 (a function of the past and of the future is a function of the present).** Let s < t < u. If, under π, a random variable V is almost surely equal to a function of $X_s$ and also to a function of $X_u$, then V is almost surely a function of $X_t$.

*Proof.* By the Markov property, $I(X_s;X_u\mid X_t)=0$. With V = g($X_s$) = g′($X_u$) almost surely, $H(V\mid X_t)=I(V;V\mid X_t)=I(g(X_s);g'(X_u)\mid X_t)\le I(X_s;X_u\mid X_t)=0$. ∎

**Lemma 1.3 (clocks).** A **clock** of length P ≥ 1 is a surjective map C: Ω → ℤ_P with C(z) = C(x) + 1 whenever K(x,z) > 0. The phase D is a clock of length d.
- (a) Every clock has P | d, and C = D + c₀ (mod P) for a constant c₀. A clock is therefore a function of the phase.
- (b) If a factor τ: Ω → Θ moves deterministically, τ(z) = S(τ(x)) whenever K(x,z) > 0 for a map S: Θ → Θ, then S is a cyclic permutation of Θ, and τ = u∘C for a clock C of length P = |Θ| and a bijection u: ℤ_P → Θ.

*Proof.*
- (a) Along a closed path of length ℓ through x, C returns to C(x), so P | ℓ; d is the greatest common divisor of these lengths, so P | d. Both C and D mod P increase by 1 along every transition, so their difference is constant along transitions, hence constant on Ω by irreducibility.
- (b) τ is sealed with the lumped kernel $\delta_{S(\cdot)}$ on Θ (G 1.1). The lumped chain of an irreducible chain is irreducible on Θ = τ(Ω): any two values are joined by the image of a path. A deterministic irreducible chain is a single cycle. Fix θ₀, put $u(j):=S^j(\theta_0)$ and $C:=u^{-1}\circ\tau$. ∎

**Definition 7 (news)** *[added after verification, F7]*. A factor σ **carries news** if its process $(Y_t)$ has positive entropy rate under π,

$$
h(Y):=\lim_{j\to\infty}H(Y_t\mid Y_{t-j:t-1})>0,
$$

that is, if $Y_t$ is not almost surely determined by the part's own past path. News is measured against the whole own past, not against the present state: a part whose next state is independent of its present state may carry no news (twisted swap, 2.4). For two windows, news is counted in handovers: the sequence of exit states carries news if it is not a deterministic sequence. The first version used the word without a definition and counted under it, in 2.1, images of parts that are not determined by their own *previous state*; by that measure several sentences of sections 6 and 10 were false (F7).

**Lemma 1.4 (news)** *[added after verification]*. For a factor σ the following are equivalent:
- (i) σ carries no news: h(Y) = 0;
- (ii) for every j ≥ 1, $Y_t$ is almost surely a function of $X_{t-j}$;
- (iii) σ is a function of the phase D.

Moreover $h(Y)\ge H(Y_t\mid X_{t-j})/j$ for every j ≥ 1. In an aperiodic world every part carries news; in a deterministic world none does.

*Proof.*
- (i) ⇒ (ii), with the inequality. Let j, i ≥ 1. By the Markov property, and because every $Y_s$ is a function of $X_s$,

  $$
  H(Y_t\mid X_{t-j})=H(Y_t\mid X_{t-j-i:t-j})\le H(Y_t\mid Y_{t-j-i:t-j})\le H(Y_{t-j+1:t}\mid Y_{t-j-i:t-j})=\sum_{s=1}^{j}H(Y_{t-j+s}\mid Y_{t-j-i:t-j+s-1}).
  $$

  In the s-th term the condition contains the i + 1 values just before time t − j + s, so the term is at most $H(Y_t\mid Y_{t-i-1:t-1})$ by stationarity. Hence $H(Y_t\mid X_{t-j})\le j\,H(Y_t\mid Y_{t-i-1:t-1})$, and i → ∞ gives $H(Y_t\mid X_{t-j})\le j\,h(Y)$.
- (ii) ⇒ (iii). (ii) says: there is $g_j$ with $\sigma(z)=g_j(x)$ whenever $K^j(x,z)>0$. $K^d$ maps every cyclic class into itself and is irreducible and aperiodic there (known), so there is a multiple N of d with $K^N(x,z)>0$ for all x, z in a common cyclic class. With j = N, σ(z) = $g_N(x)$ for all z in the class of x: σ is constant on every cyclic class.
- (iii) ⇒ (i). $Y_t=u(D(X_t))$ and $D(X_t)=D(X_0)+t$, so $H(Y_{1:n})\le\log_2d$ for every n.
- If d = 1, (iii) makes σ constant, which |Σ| ≥ 2 excludes. If K is deterministic, it is a cyclic permutation, d = |Ω|, and the phase is the state. ∎

*Recomputed* (`checks/m1_state_images.py`, part A): for all 65 and 2325 kernels with entries in {0, ½, 1} on 3 and 4 states and all 260 and 32,550 factors with at least two blocks, "σ is a function of the phase" (11 and 231 factors) holds exactly when $Y_t$ is a function of $X_{t-j}$ for j = 1, …, 12, and exactly when it is one for j = 12 (on four states $K^{12}$ is strictly positive inside the cyclic classes). No discrepancy.

*Literature.* Not covered by the literature check, which was made before this lemma was written. In the language of ergodic theory the lemma says that the factors of entropy 0 of an irreducible Markov shift are the factors of its rotation on ℤ_d; under 2.3 the check names Bradley (2005, Theorem 3.1 with the corollary on the trivial remote past) for the aperiodic case and Daon (2013, Theorem 1.1), after Adler, Shields and Smorodinsky (1972), for the general one. The lemma is standard; it is written out here because the text uses it.

### 1.5 The terms of the automata study

*[Added after verification.]* The automata study ([`../automata/report.md`](../automata/report.md)) uses some terms in a sense that differs from the definitions above; its verifier lists the differences ([`../verification/automata.md`](../verification/automata.md), findings 2, 3 and 11). They matter when numbers of that study are set beside the theorems of this text.

| Term | In the automata report | Here | Relation |
|---|---|---|---|
| G, F | $I(B_1';B_2\mid B_1,R)$ and $I(B_1';B_2\mid B_1)$ | W and $\bar W$ (Definition 3) | the same |
| lossless | $F/H(B_2)$ close to 1; the limiting case is $H(B_2\mid B_1',B_1)=0$: the block's earlier state is read together with its later one | $H(Y^2_t\mid Y^1_{t+k})=0$: the later state alone (Definition 1) | Definition 1 is stronger. In a′ = a ⊕ b with b′ a fresh coin, F = 1 bit = H(B₂), while $I(Y^1_{t+1};Y^2_t)=0$: the loss in the sense of Definition 1 is the whole bit. Both notions are properties of the support. For the shift rules they agree; for the rules 90, 105 and 150 they do not (automata verifier, finding 2). |
| mutual image | the smaller of the two maxima over the horizons, if above 0.01 bit | images at a pair of offsets (k, l), without a threshold (Definition 2) | different |
| entirely private | $G_k=0$ at every horizon that was computed (k ≤ 24) | never separated (Definition 5), P2 in 5.2 | the report's notion is P3, which is weaker (X3 in 5.2). For the classes 0, 51 and 204 the automata verifier confirms P2 as well, since the block is sealed there (5.4(a)); in all other classes P3 already fails. |
| F under π | not counted as an image | $\bar W(\pi)$ is the observed conditional dependence, not an image under intervention (Definition 3) | the same reading since this revision (U8) |
| self-share | e under π, under u and under the product of the marginals | e under π | the delay bound 4.3 is proved for e under π only (open point 9) |

The theorems on lossless images (2.1 to 2.8) are about Definition 1 and do not apply to the conditional notion of the report. What does apply to F and G are the bounds of section 4, in particular $\bar W_k\le H(Y^1_{t+k}\mid Y^1_t)$ and the capacity bound 4.1. With flip noise on every cell no image is lossless in either sense. For Definition 1 this is 2.1(e). For the conditional notion the same support argument applies: with a strictly positive kernel, $Y^2_t$ would have to be a function of $(Y^1_t,Y^1_{t+k})$ on all pairs of world states, hence of $Y^1_t$ alone, which free parts exclude (3.1(c)).

---

## 2. State images with an offset

### Theorem 2.1 (one part holds the other)
*Status:* proved (elementary); recomputed; (e) added after verification. *Table:* not listed as a statement of its own; (b) is the counting argument of C 2.1 (there: Breuer 1995), (c) is G 6.1 in the language of images. *Literature:* known in its core (Shannon 1956 for the support condition, Breuer 1995 for the counting).

Let $\sigma_1,\sigma_2$ be two factors and k ∈ ℤ.
- (a) **Criterion.** The image of part 2 in part 1 at offset k is lossless exactly under the support condition of Lemma 1.1. In product form it is then lossless under every reference with full support, that is, also under intervention on part 2.
- (b) **Counting.** $L^{1\leftarrow2}_k\ge H(Y^2)-H(Y^1)$. If the image is lossless, the function f with $Y^2_t=f(Y^1_{t+k})$ is onto, so $|\Sigma_2|\le|\Sigma_1|$ and $H(Y^2)\le H(Y^1)$.
- (c) **A deaf part learns nothing about the other.** If part 1 is sealed and k ≥ 1, then $L^{1\leftarrow2}_k\ge L^{1\leftarrow2}_0=H(Y^2_t\mid Y^1_t)$. A sealed part holds a lossless image of part 2 at an offset k ≥ 1 only if it already determines part 2 at the same time, that is, only if part 2 is a coarsening of part 1 (3.1). A part that holds, at an offset k ≥ 1, a lossless image of a part that is not its own coarsening is open.
- (d) **Possible with randomness, and with news.** One-way lossless images exist in worlds with h(K) > 0, and the part that is held may itself be sealed and carry news (Definition 7): in the thermometer world (C 2.3), y′ = e and e′ = e ⊕ Bern(ε), part 1 = y holds part 2 = e losslessly at offset 1 for every ε, and part 2 has the entropy rate $H(Y^2_{t+1}\mid Y^2_t)=h(\varepsilon)$ bit per step *[wording after verification, F7]*.
- (e) **Noise on every transition** *[added after verification, U14]*. If K is strictly positive, no part holds a lossless image of any part at any offset k ≠ 0, not even of itself; at offset 0 it holds exactly its own coarsenings (3.1(a)), so free parts hold nothing of each other without loss. In the automata of the document, independent flip noise on every cell makes K strictly positive: "lossless it never becomes" holds there for every one-way image, not only for mutual ones.

*Proof.*
- (a) Lemma 1.1.
- (b) $L^{1\leftarrow2}_k=H(Y^2)-I(Y^2_t;Y^1_{t+k})\ge H(Y^2)-H(Y^1_{t+k})$, and $H(Y^1_{t+k})=H(Y^1)$ by stationarity. If the image is lossless, $Y^2_t=f(Y^1_{t+k})$ almost surely; $Y^2_t$ takes every value of Σ₂ with positive probability, so f is onto.
- (c) Part 1 sealed means $I(Y^1_{t+k};X_t\mid Y^1_t)=0$ for all k ≥ 1 (G 1.1, G 6.1). $Y^2_t$ is a function of $X_t$, so $I(Y^1_{t+k};Y^2_t\mid Y^1_t)=0$, hence $H(Y^2_t\mid Y^1_t,Y^1_{t+k})=H(Y^2_t\mid Y^1_t)$ and $L^{1\leftarrow2}_k\ge H(Y^2_t\mid Y^1_{t+k},Y^1_t)=H(Y^2_t\mid Y^1_t)$. If the left side is zero, so is the right, and 3.1(a) applies.
- (d) In the thermometer world $Y^1_{t+1}=Y^2_t$ surely. Part 2 is an autonomous Markov chain that flips with probability ε, so it is sealed, and its entropy rate is $H(Y^2_{t+1}\mid Y^2_t)=h(\varepsilon)$, which is also h(K).
- (e) For k ≠ 0 the matrix $K^{|k|}$ is strictly positive, so the support condition of Lemma 1.1 reads σ₂(x) = f(σ₁(z)) for all x, z (for k < 0: σ₂(z) = f(σ₁(x)) for all x, z). Then σ₂ is constant, but |Σ₂| ≥ 2. ∎

*Recomputed* (`checks/m1_state_images.py` → `checks/out_m1_state_images.txt`, part A): all 65 and 2325 irreducible kernels with entries in {0, ½, 1} on 3 and 4 states, all ordered pairs of factors with at least two blocks (also improper ones), offsets −3 to 3: 7280 and 3,189,900 triples.
- (a) The support test of Lemma 1.1 agrees with $L_k<10^{-9}$ in every triple. Lossless one-way images: 647 and 122,361, of which 96 and 8814 with k ≥ 1.
- (b), (c): no violation.
- (d) *[corrected after verification, F7]* Among the lossless images with k ≥ 1, in 66 and 7404 the two partitions differ and the part that is held is not determined by its own previous state. The first version called these "lossless images of news"; that is too many. In 30 and 1164 of them the part that is held is a function of the phase and carries no news (Lemma 1.4); 30 and 696 lie in deterministic worlds. Lossless images at an offset k ≥ 1 of a part that carries news: 36 and 6240. In all of these the two partitions differ and the part held is not determined by its own previous state.
- Thermometer (part D): ε = 1/10 gives $L^{1\leftarrow2}_1=0$, h(K) = 0.468996 bit, e(S₁) = 0.531004, part 2 sealed with e = 1.
- (e) (`checks/m7_after_verification.py`, part 11): 200 random strictly positive kernels on 4 states, all ordered pairs of factors, offsets −3 to 3 (274,400 triples): no lossless image at an offset k ≠ 0; at offset 0 exactly the 9000 refinements.

### Theorem 2.2 (cost in self-memory; a full image is a replacement)
*Status:* proved (rewriting: chain rule and I ≤ H); recomputed. *Table:* not listed. It is the two-part form of C 2.2, "world image ≤ self-forgetting". The document's automata summary calls its content "the theorem about the swap". *Literature:* known in its core. The inequality is the triangle inequality of conditional entropy, $H(X\mid Z)\le H(X\mid Y)+H(Y\mid Z)$, for the three variables $Y^1_t,Y^1_{t+k},Y^2_t$ (Rajski 1961, cited after the literature check); the reading of (b) as a replacement was not found there.

For two factors and every k ∈ ℤ, under π,

$$
I(Y^1_{t+k};Y^1_t)\;\le\;I(Y^1_t;Y^2_t)+H(Y^1_{t+k}\mid Y^2_t),\qquad H(Y^1_{t+k}\mid Y^2_t)=H(Y^1)-H(Y^2)+L^{1\leftarrow2}_k .
$$

In words: what part 1 still knows about its own state k steps ago is at most what part 2 shared with it at that time, plus whatever part 1 carries beyond its image of part 2. In particular, if the image is lossless:
- (a) self-memory $\le I(Y^1;Y^2)+H(Y^1)-H(Y^2)$, equivalently self-forgetting $H(Y^1_t\mid Y^1_{t+k})\ge H(Y^2_t\mid Y^1_t)$: part 1 has forgotten about itself at least as much as part 2 held beyond what part 1 shared with it at that time.
- (b) **Replacement.** If moreover the two parts have the same number of states, $|\Sigma_1|=|\Sigma_2|$, or more generally if $H(Y^1)=H(Y^2)$, then f is a bijection, $Y^1_{t+k}=f^{-1}(Y^2_t)$ is a renamed copy of the other part and nothing else, $H(Y^1)=H(Y^2)$, and self-memory $=I(Y^1;Y^2)$ exactly. If the two parts are independent under π, part 1 at offset k knows nothing about its own state at time t: the content has been exchanged, not added. *[After verification, U6: the first version asked in addition for uniformly distributed parts, which is not needed.]*

*Proof.* $I(Y^1_{t+k};Y^1_t)\le I(Y^1_{t+k},Y^2_t;Y^1_t)=I(Y^2_t;Y^1_t)+I(Y^1_{t+k};Y^1_t\mid Y^2_t)\le I(Y^1_t;Y^2_t)+H(Y^1_{t+k}\mid Y^2_t)$. The second formula is $H(Y^1_{t+k})-I(Y^1_{t+k};Y^2_t)$ with $I(Y^1_{t+k};Y^2_t)=H(Y^2)-L^{1\leftarrow2}_k$. (a) Insert $L=0$; $H(Y^1)-[I(Y^1;Y^2)+H(Y^1)-H(Y^2)]=H(Y^2\mid Y^1)$. (b) f is onto by 2.1(b). If $|\Sigma_1|=|\Sigma_2|$, a surjection between finite sets of equal size is a bijection. If $H(Y^1)=H(Y^2)$, then $H(f(Y^1_{t+k}))=H(Y^1_{t+k})$ forces f to be injective on the support Σ₁ of $Y^1_{t+k}$. In both cases $H(Y^2)=H(f(Y^1_{t+k}))=H(Y^1)$ and $I(Y^1_{t+k};Y^1_t)=I(f^{-1}(Y^2_t);Y^1_t)=I(Y^2_t;Y^1_t)$. ∎

*Recomputed* (`checks/m1_state_images.py`, part A): the inequality holds in all 7280 and 3,189,900 triples. (b): in all 362 and 36,744 lossless images between parts with equally many states (offsets −3 to 3), f is a bijection, $H(Y^1)=H(Y^2)$ and the self-memory equals $I(Y^1;Y^2)$.

### Theorem 2.3 (mutually lossless state images)
*Status:* proved; recomputed. *Table:* "Mutually lossless state images are delayed, renamed copies with entropy rate 0 (2.3)", status "not found as a theorem, building blocks known", sources Breuer 1995; Derpich, Silva and Østergaard 2013. The statement holds; it is made more precise here in three places: the entropy rate 0 is that of the two parts, not of the world (i); the hypothesis is a nonzero round trip; and (d), (e), (f) and (h) go beyond the table. *Literature:* known in its core; not found as a theorem about two parts that hold each other. According to the literature check, the core is standard ergodic theory: a part that determines itself at a fixed lag, as in (c), has entropy rate 0 and can be read off the arbitrarily remote past, and in an irreducible aperiodic finite chain the remote past is trivial (Bradley 2005, Theorem 3.1 with its corollary); so (e) follows in two lines, and the binding to the phase in (d) likewise (Daon 2013, Theorem 1.1, after Adler, Shields and Smorodinsky 1972). See the remark "shorter route" below. (h) is the triangle inequality of conditional entropy for $Y^1_t,Y^2_{t+l},Y^1_{t+m}$ (Rajski 1961). (a), (b) need no source. (f), (g) and (i) were not found. Of the two sources of the table, Breuer (1995) carries only the counting, and Derpich, Silva and Østergaard (2013) proves identities between mutual and directed information in feedback loops and says nothing about lossless images, copies or periodicity; it should not be cited for this statement. The periodicity is therefore not a finding of this text; what the text adds is its application to two parts that hold each other.

Let $\sigma_1,\sigma_2$ be two factors and k, l ∈ ℤ with $L^{1\leftarrow2}_k=0$ and $L^{2\leftarrow1}_l=0$; let f, g be the functions with $Y^2_t=f(Y^1_{t+k})$ and $Y^1_t=g(Y^2_{t+l})$, and m = k + l. Then:

- (a) **Renamed copies.** f: Σ₁ → Σ₂ and g: Σ₂ → Σ₁ are bijections. In particular $|\Sigma_1|=|\Sigma_2|$, $H(Y^1)=H(Y^2)$, and $Y^1_{t+k}=f^{-1}(Y^2_t)$: each part is a renamed copy of the other, shifted in time *[corrected after the reading of the English page]*.
- (b) **Self-memory.** $I(Y^1_{t+k};Y^1_t)=I(Y^2_{t+l};Y^2_t)=I(Y^1;Y^2)$.

If moreover m ≠ 0:

- (c) **Determinism at lag |m|.** $Y^1_{t+|m|}=\varphi_1(Y^1_t)$ and $Y^2_{t+|m|}=\varphi_2(Y^2_t)$ for permutations $\varphi_1$ of Σ₁ and $\varphi_2=f\varphi_1f^{-1}$ of Σ₂; for m > 0, $\varphi_1=(g\circ f)^{-1}$.
- (d) **One clock.** There are a clock C of length P (Lemma 1.3), with P | d, and maps $u_i:\mathbb Z_P\to\Sigma_i$ with

  $$
  Y^1_t=u_1(C(X_t)),\qquad Y^2_t=u_2(C(X_t)),\qquad u_2(c)=f(u_1(c+k)).
  $$

  Both parts are functions of the phase D of the world. The pair process $(Y^1_t,Y^2_t)_{t\ge0}$ is a function of $C(X_0)$ alone: it is periodic, its entropy rate is 0, and $H(Y^i)\le\log_2P\le\log_2d$.
- (e) **Not in an aperiodic world.** If K is aperiodic (for instance if K(ω,ω) > 0 for a single ω, or if K is strictly positive), no two parts are mutually lossless with m ≠ 0.
- (f) **Both hear.** If the partitions $\mathcal P_{\sigma_1}$ and $\mathcal P_{\sigma_2}$ differ, both parts are open.
- (g) **Converse.** If C is a clock of length P, $u_1:\mathbb Z_P\to\Sigma_1$ is onto, f is a bijection and $u_2(c)=f(u_1(c+k))$, then $\sigma_i=u_i\circ C$ are mutually lossless at offsets (k, l) for every l for which $u_1(c+k+l)$ is a function of $u_1(c)$, in particular for every l ≡ −k (mod P). Together with (a), (c) and (d) this characterizes the mutually lossless pairs with m ≠ 0.

For arbitrary factors and arbitrary k, l ∈ ℤ, lossless or not:

- (h) **Quantitative form.** With m = k + l,

  $$
  L^{1\leftarrow2}_k+L^{2\leftarrow1}_l\;\ge\;H(Y^1_t\mid Y^1_{t+m})\qquad\text{and}\qquad L^{1\leftarrow2}_k+L^{2\leftarrow1}_l\;\ge\;H(Y^2_t\mid Y^2_{t+m}).
  $$

  The two images together lose at least what either part has forgotten about itself over the round trip; by stationarity $H(Y^i_t\mid Y^i_{t+m})=H(Y^i_{t+m}\mid Y^i_t)$, the uncertainty of the part about its own state m steps ahead.
- (i) **The world may be random.** (c) to (e) constrain the two parts, not the world: h(K) > 0 is possible. The randomness then lies inside the cyclic classes, and neither part sees it.

*Proof.*
- (a) $Y^2_t=f(Y^1_{t+k})$ gives $H(Y^2)\le H(Y^1)$, and $Y^1_t=g(Y^2_{t+l})$ gives $H(Y^1)\le H(Y^2)$. So $H(f(Y^1_{t+k}))=H(Y^1_{t+k})$, which forces f to be injective on the support of $Y^1_{t+k}$; this support is Σ₁, because π > 0 and σ₁ is onto. Likewise g is injective on Σ₂. Two injections between finite sets in opposite directions are bijections.
- (b) $I(Y^1_{t+k};Y^1_t)=I(f^{-1}(Y^2_t);Y^1_t)=I(Y^2_t;Y^1_t)$; symmetrically for part 2.
- (c) $Y^1_t=g(Y^2_{t+l})=g(f(Y^1_{t+l+k}))$ almost surely, for every t. For m > 0 this is $Y^1_{t+m}=(g\circ f)^{-1}(Y^1_t)$; for m < 0, replacing t by t + |m|, it is $Y^1_{t+|m|}=(g\circ f)(Y^1_t)$. Call the permutation $\varphi_1$ and put M = |m|. Then $Y^2_{t+M}=f(Y^1_{t+M+k})=f(\varphi_1(Y^1_{t+k}))=f\varphi_1f^{-1}(Y^2_t)$.
- (d) For 0 < j < M, $V:=Y^1_{t+j}$ is a function of $X_{t+j}$ and, by (c), almost surely equal to $\varphi_1(Y^1_{t+j-M})$, a function of $X_{t+j-M}$ with t + j − M < t < t + j. By Lemma 1.2, V is almost surely a function $w_j(X_t)$. Put $w_0:=\sigma_1$ and $\tau(x):=(w_0(x),w_1(x),\dots,w_{M-1}(x))\in\Sigma_1^M$, with Θ := τ(Ω). For K(x,z) > 0 and j ≤ M − 2, $w_j(z)$ is the almost sure value of $Y^1_{t+1+j}$ given $X_{t+1}=z$; given $X_t=x$ the event $X_{t+1}=z$ has positive probability, and on it $Y^1_{t+1+j}=w_{j+1}(x)$; so $w_j(z)=w_{j+1}(x)$. For j = M − 1, $w_{M-1}(z)$ is the value of $Y^1_{t+M}=\varphi_1(Y^1_t)=\varphi_1(\sigma_1(x))$. Hence τ(z) = S(τ(x)) with $S(y_0,\dots,y_{M-1})=(y_1,\dots,y_{M-1},\varphi_1(y_0))$. By Lemma 1.3(b), τ = u∘C for a clock C of length P = |Θ|, and by 1.3(a) P | d and C is a function of D. Let $u_1$ be the first coordinate of u and $u_2(c):=f(u_1(c+k))$; then $Y^1_t=u_1(C(X_t))$, and $Y^2_t=f(Y^1_{t+k})=f(u_1(C(X_t)+k))$, because the clock advances by one per step (for k < 0 apply this to the earlier time). Since $C(X_t)=C(X_0)+t$, the pair process is a function of $C(X_0)$: $H(Y^1_{0:n},Y^2_{0:n})\le\log_2P$ for every n, and $H(Y^i)\le H(C(X_t))\le\log_2P$.
- (e) d = 1 forces P = 1, so both parts would be constant; but $|\Sigma_i|\ge2$ and every value has positive probability.
- (f) Suppose part 2 is sealed. $K(x,\lbrace\sigma_2=s'\rbrace)=1[u_2(C(x)+1)=s']$ must depend only on $u_2(C(x))$, and C is onto; so $u_2(c+1)$ is a function of $u_2(c)$: the shift permutes the classes of $u_2$ in ℤ_P. A shift-invariant partition of ℤ_P consists of the cosets of a subgroup: if V is the class of 0 and H its stabilizer under shifts, then for x ∈ V the class V − x contains 0, so V − x = V and x ∈ H; conversely h ∈ H gives h ∈ V + h = V; so V = H. By $u_2(c)=f(u_1(c+k))$, the classes of $u_1$ are the classes of $u_2$ shifted by k, again the cosets of H. So $u_1$ and $u_2$ have the same partition, and so have $\sigma_1=u_1\circ C$ and $\sigma_2=u_2\circ C$. Hence, if the partitions differ, part 2 is open; by symmetry so is part 1.
- (g) $Y^2_t=u_2(C_t)=f(u_1(C_t+k))=f(Y^1_{t+k})$. If $u_1(c+k+l)=\varphi(u_1(c))$ for all c, then φ maps Σ₁ onto itself and is a permutation, and $Y^1_t=u_1(C_t)=\varphi^{-1}(u_1(C_t+k+l))=\varphi^{-1}f^{-1}(Y^2_{t+l})$. For l ≡ −k (mod P), φ is the identity.
- (h) $H(Y^1_t\mid Y^1_{t+m})\le H(Y^1_t,Y^2_{t+l}\mid Y^1_{t+m})=H(Y^2_{t+l}\mid Y^1_{t+l+k})+H(Y^1_t\mid Y^2_{t+l},Y^1_{t+m})\le L^{1\leftarrow2}_k+L^{2\leftarrow1}_l$, by stationarity and because conditioning reduces entropy. Exchange the roles for the second inequality.
- (i) Example: four states, 0 → 3, 1 → 3, 3 → 2, 2 → 0 or 1 with ½ each. The period is 3, with the cyclic classes {0,1}, {3}, {2}, and h(K) = 1/3 bit. Let part 1 indicate state 3 and part 2 state 2. Then $Y^1_{t+2}=Y^2_t$ and $Y^2_{t+1}=Y^1_t$: mutually lossless at offsets (2, 1), both parts proper and open. The coin decides between the states 0 and 1, which neither part distinguishes. ∎

*Remarks.*
- With (d), the clock-dependent reading of C 6.3 returns: in a world of period d, a part can permanently carry up to log₂ d bit about the phase, and mutually lossless images consist of nothing else.
- If m = 0 with k = −l ≠ 0, only (a) and (b) hold, and nothing forces determinism: in the thermometer world, part 1 holds the past of part 2 (k = 1) and part 2 determines the next state of part 1 (l = −1). Mutual in the sense that each holds the other's past or present needs k, l ≥ 0, hence m ≥ 1 or k = l = 0 (3.1).
- By Lemma 1.1, in product form a mutually lossless pair with k, l ≥ 1 is also mutually lossless under intervention: from every (a, b, r), $Y^1_k=f^{-1}(b)$ surely.
- *Shorter route to (d) and (e)* *[added after verification; pointed out by the literature check, standard]*. By (c), $Y^1_t=\varphi_1^n(Y^1_{t-nM})$ is a function of $X_{t-nM}$ for every n ≥ 1. The step (ii) ⇒ (iii) of Lemma 1.4 needs this for a single lag only, a common multiple of M and d that is large enough; so part 1 is a function of the phase, and so is part 2. If d = 1 both would be constant. The longer proof above is kept because it also gives the clock C of length P and the form $u_2=f\circ u_1(\cdot+k)$, which 2.5 to 2.7 and section 7 use.
- In the words of Definition 7: mutually lossless parts with a nonzero round trip carry no news (Lemma 1.4) *[added after verification, F7]*.

*Recomputed* (`checks/m1_state_images.py`).
- Part A, all kernels with entries in {0, ½, 1} on 3 and 4 states: mutually lossless triples (ordered pair, k, l) with k, l from −3 to 3: 632 and 42,990, of which 270 and 6246 with m ≠ 0. (a), (b), (c) hold in all of them. All of those with m ≠ 0 lie in periodic chains (5 of the 65 and 117 of the 2325 kernels are periodic), both parts are functions of the phase, and $H(Y^i)\le\log_2d$: (d), (e) without exception. In 24 and 720 of them the two partitions differ; then both parts are proper and neither is sealed (f); 144 of the 720 lie in worlds with h(K) > 0 (i). (h) was checked for all pairs and all k, l from −3 to 3, without violation.
- Part B, deterministic cycles of length 3 to 7 with all ordered pairs of factors (16, 196, 2601, 40,804 and 767,376 pairs): 10, 42, 251, 1100 and 6126 pairs are mutually lossless at some offsets, 6, 28, 200, 898 and 5250 of them with different partitions; never is one of two different parts sealed.
- Part C, 154 random kernels with period 2, 3 or 4 on up to 7 states and with randomness inside the cyclic classes: 2812 mutually lossless triples with m ≠ 0, 442 with different partitions; every part involved is a function of the phase. Converse (g): 2051 random pairs of phase readings of the form $u_2=f\circ u_1(\cdot+k)$, all mutually lossless at offsets (k, l) with l ≡ −k (mod d).
- Part D: the example of (i) has $H(Y^i)=0.918296$, $I(Y^1;Y^2)=0.251629$, e(S₁) = e(S₂) = 0.274018, losses 0 at the offsets (2, 1) and 2/3 bit at the other offsets up to 3.
- **Noisy twisted swap** (part D; the twisted swap is the world of 2.4): (a,b) → (b ⊕ n₁, ¬a ⊕ n₂) with independent $n_i\sim{\rm Bern}(\varepsilon)$. The world is aperiodic for 0 < ε < 1, both losses are h(ε), and (h) reads 2h(ε) ≥ h(2ε(1−ε)):

| ε | 1/2 | 1/4 | 1/10 | 1/100 | 1/1000 |
|---|---|---|---|---|---|
| $L^{1\leftarrow2}_1=L^{2\leftarrow1}_1=h(\varepsilon)$ | 1 | 0.811278 | 0.468996 | 0.0807931 | 0.0114078 |
| $H(Y^1_t\mid Y^1_{t+2})=h(2\varepsilon(1-\varepsilon))$ | 1 | 0.954434 | 0.680077 | 0.140316 | 0.0207961 |
| self-memory $I(Y^1_{t+1};Y^1_t)$ | 0 | 0 | 0 | 0 | 0 |

*Interpretation* *[corrected after verification, F7, N3]*. With a nonzero round trip, two parts can hold each other's state without loss only if neither carries news: what each receives from the other is already fixed by its own past path, and both read the same clock, at different phases. This is a statement about the whole past, not about the present state. In the twisted swap of 2.4 the next state of each part is independent of its present state (self-share 0, inflow 1 bit per step); a part that remembers nothing but its present state could not compute what arrives, and under intervention the difference does cross (5.4(c)). Whatever randomness the world generates then stays outside both parts. Any laziness of the world, a single state that may stay where it is, already rules such a mutual image out. With round trip zero none of this follows (second remark above).

### Theorem 2.4 (offset 1: the union is sealed; free parts are two bits)
*Status:* proved; recomputed. *Table:* "At offset 1 the union is sealed, in product form only two bits (2.4)", status "not found", related: Ay and Polani 2008, Example 6. The statement holds; "product form" can be weakened to "free", and a rest is allowed. *Literature:* not found in this form. Ay and Polani (2008), Example 6, is the plain swap (a,b) → (b,a) on one orbit, so "related" is right; the map (a,b) → (b,¬a) is known as the two-stage Johnson counter (twisted ring counter). Part (b) also follows from Theorem 2.6: offsets (1, 1) mean a round trip of 2 ≥ q.

Let the two parts be mutually lossless at offsets (k, l) with k, l ∈ {0, 1} and k + l ≥ 1.
- (a) **The union is sealed.** The joint factor $U=(\sigma_1,\sigma_2)$ moves deterministically; for (k, l) = (1, 1), $U_{t+1}=T(U_t)$ with $T(a,b)=(f^{-1}(b),g^{-1}(a))$. U is a sealed factor (G 1.1) and a reading of a clock; whatever lies outside the two parts is never heard by either of them.
- (b) **Free parts are two bits.** If the parts are free and (k, l) = (1, 1), then $|\Sigma_1|=|\Sigma_2|=2$. With both alphabets written as {0, 1}, T is one of the two maps (a,b) ↦ (b, ¬a) and (a,b) ↦ (¬b, a), the **twisted swap** and its mirror image. Under π the two parts are independent fair bits, e(S₁) = e(S₂) = 0, $I(Y^i_{t+1};Y^i_t)=0$, $Y^i_{t+2}=\neg Y^i_t$, and 4 divides the period d.
- (c) Free parts are never mutually lossless at the offsets (1, 0) or (0, 1) (3.1(c)).

*Proof.*
- (a) For (1, 1): $Y^1_{t+1}=f^{-1}(Y^2_t)$ and $Y^2_{t+1}=g^{-1}(Y^1_t)$ almost surely, and π > 0, so U(z) = T(U(x)) whenever K(x,z) > 0. For (1, 0): l = 0 gives $Y^1_t=g(Y^2_t)$ with g bijective, so both parts have the same partition, and $Y^1_{t+1}=f^{-1}(g^{-1}(Y^1_t))$; (0, 1) is the same with the roles exchanged. In all cases Lemma 1.3(b) applies to U.
- (b) Freeness means U(Ω) = Σ₁ × Σ₂, with $|\Sigma_1|=|\Sigma_2|=:q$ by 2.3(a). By Lemma 1.3(b), T is a cyclic permutation of the q² pairs. $T^2=\varphi_1\times\varphi_2$ with $\varphi_1=f^{-1}g^{-1}$ and $\varphi_2=g^{-1}f^{-1}=g^{-1}\varphi_1g$. The square of a cycle of length q² has orbits of length q²/gcd(2, q²) ≥ q²/2. The orbit of the pair $(a,g^{-1}(a))$ under $\varphi_1\times\varphi_2$ is $\lbrace(\varphi_1^i(a),g^{-1}\varphi_1^i(a))\rbrace$; it has as many elements as the $\varphi_1$-cycle of a, at most q. So q²/2 ≤ q, that is, q = 2. For q = 2, $f^{-1}$ and $g^{-1}$ are each the identity or the negation; T(a,b) = (F(b), G(a)) is a 4-cycle exactly when one of F, G is the negation and the other the identity: (b, a) fixes 00, and (¬b, ¬a) fixes 01. The lumped chain of U is this 4-cycle, so the pair is uniform on {0,1}² under π. Then $I(Y^1_{t+1};Y^1_t)=I(F(Y^2_t);Y^1_t)=0$ and $I(Y^1_{t+1};X_t)=H(Y^1)=1$, so e(S₁) = 0, and $Y^1_{t+2}=F(G(Y^1_t))=\neg Y^1_t$. U is a reading of a clock of length 4, so 4 | d by Lemma 1.3(a).
- (c) At offset 0 a free part determines no other part with at least two states (3.1(c)). ∎

*Recomputed.*
- `checks/m1_state_images.py`, part A: mutually lossless at (1, 1) in 5 and 147 triples; the union is sealed in all of them; the parts are free in 0 and 12, and these 12 are pairs of bits. Part B: in the cycles of length 3 to 7, free parts with offsets (1, 1) occur only for length 4 (2 ordered pairs), as pairs of bits.
- `checks/m5_n_parts.py`, part A: of the 6 cyclic orders of {0,1}², exactly 2 are mutually lossless, at the offsets {1, 3} in both directions; of the 40,320 cyclic orders of {0,1,2}², none is mutually lossless at (1, 1).
- With a rest (`checks/m5_n_parts.py`, part C): (a, b, r) → (b, ¬a, coin) is irreducible with period 4 and h(K) = 1 bit; the parts are mutually lossless at (1, 1), the union is sealed, neither part is.
- Twisted swap (`checks/m1_state_images.py`, part D): losses 0 at the odd offsets and 1 bit at the even ones; self-memory 0 at the odd offsets and 1 bit at the even ones.

### Theorem 2.5 (round trip in a closed two-part world)
*Status:* proved; recomputed. *Table:* not listed. *Literature:* the worlds are known; the bound and the parity statement were not found. By 2.3 and (a), a closed world with mutually lossless parts and offset k is, up to the renaming f, a cyclic sequence of length q² over q letters in which the pairs at the positions {0, k} run through all q² words: a generalized de Bruijn cycle (an I-cycle with I = {0, k}) in the sense of Cooper and Graham (2004), who must be cited for these worlds. According to the literature check, their Theorems 1 and 19 settle existence for two positions completely: for a divisor d of q² there is a {0, d}-cycle exactly when q²/d ≥ 3, and for general k the number d = gcd(k, q²) decides. This agrees with the counts below (q = 2: offsets 1 and 3, not 2; recomputed for q = 2 and q = 3 in `checks/m7_after_verification.py`, part 9). m ≥ q and the equality case (c) are not in that paper according to the check.

Let Ω = Σ₁ × Σ₂ (product form without a rest) and let the two parts be mutually lossless with round trip m = k + l ≥ 1; put q := |Σ₁| = |Σ₂|. Then:
- (a) K is a cyclic permutation of the q² world states; in particular h(K) = 0.
- (b) Let p be the smallest j ≥ 1 for which $Y^1_{t+j}$ is a function of $Y^1_t$. Then p | q², p | m and p ≥ q. Hence **m ≥ q**: the round trip takes at least as many steps as a part has states.
- (c) p = q is possible if and only if q is even. Then k ≡ l ≡ q/2 (mod q); for every even q there is such a world with (k, l) = (q/2, q/2).
- (d) For odd q, therefore, m ≥ p > q with p | q²; if q is an odd prime, p = q², and every round trip is a multiple of the number of world states. A world with m = q² exists for every q (7.2). For q = 9 the value p = 27, strictly between q and q², occurs (2.7(b)); for other odd composite q this is open *[sentence added after verification, E3; narrowed after the re-check, N1; settled later by 2.8: for every odd composite q, p = eq occurs for every divisor e of q with 1 < e < q]*.

The bound in (b) and the equality case in (c) hold for free parts beside an arbitrary rest as well (2.6) *[added after verification, E1]*.

*Proof.*
- (a) By 2.3(d), $X_t=(u_1(C_t),u_2(C_t))=:Q(C_t)$ for a clock C of length P. C is a function of X and X a function of C, so Q: ℤ_P → Ω is a bijection, P = q², and $X_{t+1}=Q(Q^{-1}(X_t)+1)$.
- (b) The set of all j ∈ ℤ for which $u_1(c+j)$ is a function $\varphi^{(j)}$ of $u_1(c)$ is a subgroup of ℤ: each $\varphi^{(j)}$ maps Σ₁ onto Σ₁, hence is a permutation, so the set is closed under negation, and it is closed under addition by composition. It contains q² and, by 2.3(c), m. So it equals pℤ with p | q² and p | m. Let $\varphi:=\varphi^{(p)}$ and $\psi:=f\varphi f^{-1}$; from $u_2(c)=f(u_1(c+k))$, $u_2(c+p)=\psi(u_2(c))$, so Q(c + p) = (φ × ψ)(Q(c)). For a ∈ Σ₁ let $c_a:=Q^{-1}(a,f(a))$. The orbit of $c_a$ under the shift by p has q²/p elements, and Q maps it bijectively onto the orbit of (a, f(a)) under φ × ψ, which is $\lbrace(\varphi^i(a),f\varphi^i(a))\rbrace$ and has as many elements as the φ-cycle of a, at most q. So q²/p ≤ q.
- (c), necessity. Let p = q. By the count in (b), every φ-cycle has length q, so φ is a q-cycle. Each class $U_a:=u_1^{-1}(a)$ has q elements (Q is a bijection), and $U_{\varphi(a)}=U_a+q$. Number Σ₁ by ℤ_q along φ and put U := U₀; the classes are U + iq, i ∈ ℤ_q, pairwise disjoint. If two elements of U differed by a nonzero multiple jq, U and U + jq would meet; so U has exactly one element in each residue class mod q: $U=\lbrace x_j=j+q\alpha_j:j=0,\dots,q-1\rbrace$ with $\alpha_j\in\mathbb Z_q$. The classes of $u_2$ are $U_{f^{-1}(b)}-k$. Q is a bijection exactly when every class of $u_1$ meets every class of $u_2$ in one point, that is, when for every r ∈ ℤ_q the equation x − y = rq − k in ℤ_{q²} has exactly one solution (x, y) ∈ U × U. Let c* ∈ {0, …, q−1} with c* ≡ −k (mod q). A solution needs $x=x_{i(j)}$, $y=x_j$ with i(j) = j + c* − q$w_j$, where $w_j=1$ if j + c* ≥ q and 0 otherwise; then $x-y=c^*+q\beta_j$ with $\beta_j:=\alpha_{i(j)}-\alpha_j-w_j$ (mod q). The condition is that j ↦ $\beta_j$ is a bijection of ℤ_q. Summing, $\sum_j\beta_j\equiv-\sum_jw_j=-c^*$ (mod q), since j ↦ i(j) is a bijection; a bijection has $\sum_j\beta_j\equiv q(q-1)/2$. For odd q this gives c* = 0, hence i(j) = j, $w_j=0$ and $\beta_j=0$ for all j, not a bijection. For even q, q(q−1)/2 ≡ q/2 (mod q), so c* = q/2, that is, k ≡ q/2 (mod q); and l = m − k ≡ −k ≡ q/2, because q = p divides m.
- (c), existence. Let q be even, $\alpha_j:=0$ and $\alpha_{j+q/2}:=j$ for 0 ≤ j < q/2, and c* = q/2. For j < q/2, $\beta_j=\alpha_{j+q/2}-\alpha_j=j$; for j = j′ + q/2, $\beta_j=\alpha_{j'}-\alpha_{j'+q/2}-1\equiv q-1-j'$. So β is a bijection. Put $u_1(c):=i$ for c ∈ U + iq, $u_2(c):=u_1(c+q/2)$ and let K be the shift of ℤ_{q²} transported by $Q=(u_1,u_2)$. Then $Y^2_t=Y^1_{t+q/2}$ and $Y^1_t=Y^2_{t+q/2}-1$: mutually lossless at (q/2, q/2). For q = 2 this is the twisted swap.
- (d) p | q², p ≥ q and p ≠ q. ∎

*Recomputed* (`checks/m5_n_parts.py`, part A → `checks/out_m5_n_parts.txt`).
- All 6 and 40,320 cyclic orders of {0,1}² and {0,1,2}²: mutually lossless are 2 and 1296; p = 2 and smallest positive round trip 2 in the first case, p = 9 and smallest positive round trip 9 in all 1296 of the second. For parts of unequal size ({0,1} × {0,1,2}, 120 orders; {0,1} × {0,1,2,3}, 5040 orders) there is none, as 2.3(a) requires.
- The case p = q by complete search over all $\alpha\in\mathbb Z_q^q$ and all k: no solution for q = 3 and q = 5; 8, 512 and 62,208 solutions for q = 2, 4 and 6, all with k ≡ q/2 (mod q).
- The construction of (c) for q = 2, 4, 6, 8: the pair map is a bijection, the world irreducible, and each part holds the other exactly at offset q/2 among the offsets up to q.

### Theorem 2.6 (round trip of free parts beside any rest)
*Status:* added after verification. Statement and proof are the verifier's (E1); the proof is written out and checked here step by step and recomputed; the verifier has since re-read it and found it correct (report, section 7). It settles open point 4 of the first version, which expected the opposite of (a). *Table:* not listed.

Let $\sigma_1,\sigma_2$ be two free factors that are mutually lossless at offsets (k, l) with m = k + l ≠ 0. Let q := |Σ₁| = |Σ₂| and let p be the smallest j ≥ 1 for which $Y^1_{t+j}$ is a function of $Y^1_t$. Then:
- (a) p divides m, and **p ≥ q**. Hence |m| ≥ q: the round trip takes at least as many steps as a part has states, whatever the rest of the world is and whether or not it generates randomness.
- (b) If p = q, in particular if |m| = q, then q is even and k ≡ l ≡ q/2 (mod q); the pair $(Y^1_t,Y^2_t)$ then runs through a cycle of length q², as in 2.5(c).
- (c) With a rest, p need not divide q². There is a world in product form on {0,1,2}² × {0,1}, with h(K) = ½ bit, in which the two parts with three states each are mutually lossless at the offsets (2, 2): round trip 4, where a closed world needs 9 (2.5(d)).

2.5(b) is the case without a rest, and 2.4(b) follows at once, since offsets (1, 1) give m = 2.

*Proof.*
- (a) By 2.3(d), $Y^i_t=u_i(C_t)$ for a clock C of length P, with $u_2(c)=f(u_1(c+k))$. As in the proof of 2.5(b), which uses no more than this, the set of all j ∈ ℤ for which $u_1(c+j)$ is a function of $u_1(c)$ is a subgroup of ℤ that contains P and, by 2.3(c), m; p is its generator, so p | P and p | m. Let φ be the permutation of Σ₁ with $u_1(c+p)=\varphi(u_1(c))$ and ψ := fφf⁻¹; then $u_2(c+p)=\psi(u_2(c))$, and the pair map $Q:=(u_1,u_2):\mathbb Z_P\to\Sigma_1\times\Sigma_2$ satisfies Q(c + p) = (φ × ψ)(Q(c)). The shift by p has exactly p orbits on ℤ_P, and Q maps each of them onto an orbit of φ × ψ. Q is onto, because the parts are free and C is onto. So every orbit of φ × ψ is the image of a shift orbit, and φ × ψ has at most p orbits on Σ₁ × Σ₂. On the other hand, let Z be a cycle of φ, of length ℓ. Then f(Z) is a cycle of ψ of the same length, the set Z × f(Z) is invariant under φ × ψ and has ℓ² elements, and each of its orbits has ℓ elements; so it consists of ℓ orbits. Summing over the cycles of φ, the permutation φ × ψ has at least $\sum\ell=q$ orbits. Hence p ≥ q, and |m| ≥ p because p divides m ≠ 0.
- (b) Let p = q. Then φ × ψ has exactly q orbits. If φ had two different cycles Z and Z′, the set Z × f(Z′) would consist of further orbits; so φ is a single cycle of length q, $\varphi^q$ and $\psi^q$ are the identity, and $u_i(c+q^2)=u_i(c)$ for i = 1, 2. So q² is a period of Q. The smallest period of Q divides every period, in particular q² and P, and it is at least q², because Q takes q² values. Hence q² divides P, and Q induces a map from $\mathbb Z_{q^2}$ onto Σ₁ × Σ₂, which is a bijection because both sets have q² elements. With the clock C mod q² this is the situation of 2.5: the necessity part of the proof of 2.5(c) uses only this bijection, p = q and $u_2(c)=f(u_1(c+k))$, for any k ∈ ℤ. It gives that q is even and k ≡ q/2 (mod q); and l = m − k ≡ −k ≡ q/2 (mod q), because q = p divides m.
- (c) Let u be the sequence 0 0 0 2 1 1 1 0 2 2 2 1 on ℤ₁₂. Then u(c + 4) = φ(u(c)) with φ = (0 1 2), and no smaller lag is self-determining: p = 4. The pairs (u(c), u(c + 2)) take all nine values, six of them at one clock position and three, (0,2), (2,1) and (1,0), at two. Let Ω = {0,1,2}² × {0,1}. Give the state (a, b, r) the clock position c with (u(c), u(c + 2)) = (a, b); if there are two such positions, r decides between them, otherwise r is ignored. Let K move from a state with clock position c to a uniformly chosen state with clock position c + 1. Then K is irreducible with period 12, the clock position is a clock, $Y^1_t=u(C_t)$, $Y^2_t=u(C_t+2)=Y^1_{t+2}$ and $Y^1_t=\varphi^{-1}(u(C_t+4))=\varphi^{-1}(Y^2_{t+2})$. Six of the twelve clock positions carry two states, so h(K) = ½ bit. ∎

*Recomputed* (`checks/m7_after_verification.py`, part 8; `checks/m1_state_images.py`).
- By 2.3(d), every mutually lossless pair with m ≠ 0 consists, up to the renaming f, of a sequence u on a clock ℤ_P and its shift u(· + k). All such pairs for two letters with 4 ≤ P ≤ 14 and for three letters with 9 ≤ P ≤ 10, every k: 339,400 and 11,064 free pairs, p ≥ q in all of them. p takes the values 2 to 14 for q = 2 and the values 5, 9, 10 for q = 3; p = q occurs in 48 pairs (q = 2), all with odd k.
- Complete for every clock length: a sequence with self-determining lag p is fixed by its first p letters and the permutation φ, and has the period p·ord(φ). All sequences with p ≤ q for q = 2, 3, 4 (all φ) and q = 5 (one φ per cycle type, which suffices up to renaming): 6, 138, 5064 and 13,938 sequences. Free pairs occur only for q = 2 and q = 4, only with p = q and only at k ≡ q/2 (mod q) (8 and 3072 pairs); for q = 3 and q = 5 there is none.
- The world of (c): 18 states, irreducible, period 12, h(K) = 0.5 bit; part 1 determines itself exactly at the lags 4, 8, 12; each part holds the other exactly at the offsets 2, 6, 10 (support criterion on the chain); smallest positive round trip 4.
- On Markov chains: among the mutually lossless triples of `m1` with m ≠ 0, the parts are free in 0 and 144 (part A, 3 and 4 states), in 2, 20, 60 and 210 pairs on the cycles of length 4 to 7 (part B) and in 32 triples of the random periodic kernels (part C); (a) and (b) hold in all of them.

### Theorem 2.7 (closed two-part worlds: which lags occur)
*Status:* added after verification. (b) is the verifier's (E3) and answers open point 5 of the first version for q = 9. (a), (c) and (d) were added while checking it; (d) is the argument that the literature check gives beside 7.3, applied to two parts and to cycles of any length. Proved and recomputed here; since re-read by the verifier and found correct (report, section 7). The complete answer is 2.8. *Table:* not listed. *Literature:* not covered by the check; the worlds are I-cycles with two positions (Cooper and Graham 2004, see 2.5).

In the setting of 2.5 (closed two-part world, mutually lossless parts with q states, part 1 holding part 2 at offset k, p the smallest self-determining lag, φ the permutation with $Y^1_{t+p}=\varphi(Y^1_t)$):
- (a) All cycles of φ have the same length L := q²/p. Hence q divides p: p = q·e for a divisor e of q, and L = q/e. (e = 1 is the case p = q of 2.5(c), where φ is one q-cycle; e = q is p = q², where φ is the identity.)
- (b) For q = 9 the two values that 2.5 leaves both occur: p = 27 and p = 81.
- (c) For q = 4, 6 and 8 every multiple of q that divides q² occurs: p = 4, 8, 16; p = 6, 12, 18, 36; p = 8, 16, 32, 64.
- (d) **The offset is tied to the lag.** k ≡ 0 (mod L) if L is odd or e is even, and k ≡ L/2 (mod L) if L is even and e is odd. For e = 1 this is the necessity part of 2.5(c). For k = 1 it says: a de Bruijn world of order 2 has p = q² unless q ≡ 2 (mod 4), and then only p = q²/2 is possible besides; this value occurs for q = 2 (the twisted swap), q = 6 and q = 10.

*Proof.*
- (a) In the proof of 2.5(b), for every a ∈ Σ₁ the orbit of $c_a$ under the shift by p has q²/p elements, and the bijection Q maps it onto the orbit of (a, f(a)) under φ × ψ, which has as many elements as the φ-cycle of a. So every cycle of φ has the length q²/p. The cycles partition Σ₁, so q²/p divides q.
- (d) Choose g: Σ₁ → ℤ_L with g(φ(a)) = g(a) + 1, by numbering each cycle of φ along φ; g takes every value e times. Put χ := g∘u₁: $\mathbb Z_{q^2}\to\mathbb Z_L$; then χ(c + p) = χ(c) + 1. For an integer θ let $S(\theta):=\sum_{c=0}^{p-1}[\chi(c+\theta)-\chi(c)]\in\mathbb Z_L$. S(0) = 0 and $S(\theta+1)-S(\theta)=\chi(\theta+p)-\chi(\theta)=1$, so S(θ) ≡ θ (mod L). On the other hand $\chi(c+k)-\chi(c)=D(Q(c))$ with $D(a,b):=g(f^{-1}(b))-g(a)$, since $u_1(c+k)=f^{-1}(u_2(c))$. D is invariant under φ × ψ, and the points Q(c), 0 ≤ c < p, are one from each orbit of φ × ψ, because Q is a bijection that carries the shift by p to φ × ψ. For each δ ∈ ℤ_L there are q·e pairs (a, b) with D(a, b) = δ, and all orbits of φ × ψ have L elements; so D = δ on e² orbits. Hence $k\equiv S(k)=e^2\sum_{\delta\in\mathbb Z_L}\delta=e^2\,L(L-1)/2$ (mod L). For odd L this is 0. For even L, L(L − 1)/2 ≡ L/2 (mod L), so it is L/2 for odd e and 0 for even e. For e = 1, L = q: odd q gives k ≡ 0 modulo q = p, which free parts exclude (7.1(c)), and even q gives k ≡ q/2. For k = 1: 1 ≡ 0 (mod L) forces L = 1, and 1 ≡ L/2 (mod L) forces L = 2 with e = q/2 odd.
- (b) p = 81: the de Bruijn world of 7.2 with q = 9, N = 2. p = 27: let u be the sequence on ℤ₈₁ with the 81 letters

  060564506 337720487 273150641 171375317 448801568 084231752 282483428 556612376 165042830

  (read from left to right), and put $u_1:=u$, $u_2:=u(\cdot+3)$. The 81 pairs (u(c), u(c + 3)) are pairwise different, so $Q=(u_1,u_2)$ is a bijection from ℤ₈₁ onto {0, …, 8}², and the shift of ℤ₈₁, transported by Q, is a closed two-part world. u(c + 27) = φ(u(c)) for φ = (0 1 2)(3 4 5)(6 7 8), and no smaller lag is self-determining. Part 1 holds part 2 at the offsets k ≡ 3 (mod 27), part 2 holds part 1 at the offsets l ≡ 24 (mod 27); the smallest positive round trip is 27. All of this is a finite check on the sequence (`checks/m7_after_verification.py`, part 9).
- (c) p = q: 2.5(c). p = q²: the de Bruijn sequences of order 2 that the Lyndon-word construction gives for q = 4, 6, 8. The other values, each with a sequence u on $\mathbb Z_{q^2}$ and $u_2=u(\cdot+k)$ for which the q² pairs (u(c), u(c + k)) are pairwise different and p is the smallest self-determining lag:
  - q = 4, p = 8, k = 2: 0001223211103323, whose second half is the first under φ = (0 1)(2 3);
  - q = 6, p = 12, k = 3: 445531032202 553342140010 334450251121, with φ = (0 1 2)(3 4 5);
  - q = 6, p = 18, k = 1: 445031022140042352 554120133051153243, with φ = (0 1)(2 3)(4 5);
  - q = 8, p = 16, k = 8: 4153012341717777 5260123052424444 6371230163535555 7042301270606666, with φ = (0 1 2 3)(4 5 6 7);
  - q = 8, p = 32, k = 2: 00012201440166232245226744456667 11103310551077323354337655547776, with φ = (0 1)(2 3)(4 5)(6 7).

  These are finite checks (`checks/m7_after_verification.py`, part 9). ∎

*Recomputed* (`checks/m7_after_verification.py`, part 9).
- The sequence of (b): letters 0 to 8, all 81 pairs different, smallest self-determining lag 27, offsets 3, 30, 57 in one direction and 24, 51, 78 in the other, φ with the three 3-cycles above. The de Bruijn sequence of order 2 over 9 letters (Lyndon-word construction): all 81 pairs (u(c), u(c + 1)) different, smallest self-determining lag 81.
- (a) for q = 2 and q = 3 on all sequences that give a closed two-part world for some k: p = 2 with φ a 2-cycle; p = 9 with φ the identity (216 sequences with u(0) = 0).
- (c) The witnesses, found by a seeded backtracking search (`checks/m7b_search_witnesses.py`) and checked independently of it in `m7`: pairs all different, p as stated, all cycles of φ of length q²/p. At three offsets that (d) excludes (q = 6, p = 18, k = 2; q = 8, p = 32, k = 1; q = 6, p = 12, k = 1) the same search finds nothing within 3 million nodes, which is consistent with (d) and proves nothing by itself. For q = 4, p = 8 also a complete search over the sequences with u(c + 8) = φ(u(c)), φ = (0 1)(2 3) (the other two fixed-point-free involutions are renamings): 6912 sequences, 17,408 pairs (u, k), at the offsets k ≡ 2 (mod 4) (1280 for each of 2, 6, 10, 14) and k ∈ {4, 12} (6144 each).
- (a) and (d) hold in all 20,384 pairs (u, k) of the complete families (all closed two-part worlds with q = 2 and q = 3; all those with q = 4 and u(c + 8) = φ(u(c))) and in all 14 witnesses, among them de Bruijn sequences over 6 and 10 letters with p = 18 and p = 50 beside the Lyndon-word sequences with p = 36 and p = 100. The complete searches of `m5` for p = q (q = 2, 4, 6: all solutions at k ≡ q/2) are the case e = 1 of (d).

### Theorem 2.8 (closed two-part worlds: which round trips occur)
*Status:* added later on 24 December, after the verifier's re-check; proved and recomputed here; since followed line by line, and tested with separate programs, by a reader who had no part in writing it; no gap was found. It settles open point 5. *Table:* not listed. *Literature:* for e = q the lag q² is no condition on the sequence, and (a) is then Theorem 1 of Cooper and Graham (2004) with their reduction of general offsets to divisors of q²; step 2 of the proof is their Theorem 19. I read the arXiv version of that paper for this addition. For the other e the supplement to the literature check did not find it in this form; its search there was thin.

A lag j ≥ 1 is *self-determining* for part 1 if $Y^1_{t+j}$ is a function of $Y^1_t$; these are the positive multiples of the smallest one (2.5(b)). In the setting of 2.5, let e be a divisor of q, L := q/e, p := eq, and k ∈ ℤ.
- (a) A closed two-part world with q states per part in which part 1 holds part 2 at offset k and p is a self-determining lag of part 1 exists if and only if
  - (i) k ≡ 0 (mod L) if L is odd or e is even, k ≡ L/2 (mod L) if L is even and e is odd, and
  - (ii) p does not divide k, and if L is odd, p does not divide 2k either.
- (b) Under (i) and (ii) the world can be chosen such that p is its smallest self-determining lag, except for q = e = 2.
- (c) So there is a closed world whose two parts with q states each hold each other at the offsets (k, l), k + l ≠ 0, exactly if (i) and (ii) hold for a divisor e of q with eq | k + l. The smallest positive round trips that occur are the multiples of q that divide q², except q itself for odd q and except 4 for q = 2. In particular, for q ≡ 2 (mod 4) there is always a de Bruijn sequence of order 2 (k = 1) with p = q²/2, the second value that 2.7(d) allows.

*Proof.*
- *Step 1 (arrows).* Let p = eq be a self-determining lag and φ the permutation with $u_1(c+p)=\varphi(u_1(c))$. The proof of 2.7(a) uses nothing else about p: all cycles of φ have the length q²/p = L. So the states of part 1 can be written as pairs (κ, χ) ∈ ℤ_e × ℤ_L with φ(κ, χ) = (κ, χ + 1), and the sequence $u_1=(\kappa,\chi)$ satisfies κ(c + p) = κ(c) and χ(c + p) = χ(c) + 1. An *arrow* is a triple (a, b, δ) with a, b ∈ ℤ_e and a label δ ∈ ℤ_L; it leads from a to b and is a *loop* if a = b. There are e²L = p arrows. Position c carries the arrow (κ(c), κ(c + k), χ(c + k) − χ(c)), which depends on c modulo p only. Up to a renaming, part 2 is $u_1(\cdot+k)$, so u₁ gives a closed world exactly if the q² pairs $(u_1(c),u_1(c+k))$ are pairwise different, that is, if the p positions modulo p carry each arrow once (a pair is its arrow together with χ(c), and along c, c + p, …, c + (L − 1)p the arrow stays while χ takes every value once).

  Let g := gcd(k, p), ℓ := p/g and s := k/g; then gcd(s, ℓ) = 1. The shift by k divides the positions modulo p into g cycles of length ℓ, the classes modulo g. The arrows along such a cycle form a closed trail (a closed walk that uses no arrow twice), and its labels add up to s, because ℓk = sp and χ(c + sp) = χ(c) + s. Conversely, let the arrows be divided into closed trails $T_0,\dots,T_{g-1}$ of length ℓ with label sum s (mod L). Every integer has the form c = r + jk + ip with 0 ≤ r < g and j ≥ 0; r is unique, and (j, i) is unique up to multiples of (ℓ, −s). Let κ(c) be the j-th vertex of $T_r$ (j modulo ℓ) and χ(c) the sum of its first j labels plus i. Both are well defined, κ(c + p) = κ(c), χ(c + p) = χ(c) + 1, and c carries the j-th arrow of $T_r$. So (a) asks for which k the arrows can be divided in this way.
- *Necessity in (a).* All labels together add up to $e^2L(L-1)/2$, and also to gs = k; modulo L this is (i). If ℓ = 1, all arrows are loops with the label s, so e = L = 1, against q ≥ 2. If ℓ = 2, a loop at a shares its trail with a second loop at a, so their number L is even. Since ℓ = 1 means p | k, and ℓ ≤ 2 means p | 2k, this is (ii).
- *Step 2 (division without labels).* Let ℓ ≥ 3 divide e². Then the e² ordered pairs over e letters, pairs (a, a) included, can be divided into closed trails of length ℓ (Cooper and Graham 2004, Theorem 19). Steps 3 and 4 use this construction:
  - (α) *ℓ = e²/m with m | e, where e is odd or w := e/m is even.* Take the digraph with the vertices ℤ_w and, for every x ∈ ℤ_w and every z ∈ ℤ_e, an arrow from x to x + z. It is connected and balanced, so it has an Euler circuit. Follow it from 0 ∈ ℤ_e with the steps z. This walk of we = ℓ steps closes, because the sum of all z is $w\cdot e(e-1)/2\equiv0$ (mod e). It and its translates by w, 2w, …, (m − 1)w use every pair (a, b) once: (a mod w, b − a) names the place in the circuit, and a the translate.
  - (β) *From e letters and an odd length n ≥ 3 to 2e letters and the length 2n.* Write the letters as (a, x) with x ∈ {0, 1}. Replace each trail $(a_0,\dots,a_{n-1})$ by two trails r = 0, 1 that run through it twice; in round j ∈ {0, 1} the second component at $a_i$ is j for even i < n − 1, r for odd i, and j + r for i = n − 1. At every place of the old trail the second components of its two ends take all four values: they are (j, r), (r, j), (r, j + r), and (j + r, j + 1) where a round ends.
  - (γ) *From e to ew letters with the same length n ≥ 3.* Write the letters as (a, x) with x ∈ ℤ_w. Replace each trail by w² trails, one for every (y, y′) ∈ ℤ_w²; the second component at $a_i$ is y for even i and y′ for odd i, but y + y′ for i = n − 1 if n is odd.
  - *All cases.* Let e₁ be the smallest divisor of e with ℓ | e₁². Then m := e₁²/ℓ is squarefree and divides e₁. If e₁ is odd or e₁/m is even, use (α) for e₁, then (γ). Otherwise e₁ = 2e₂ and m = 2m₂ with e₂ odd, and ℓ = 2e₂²/m₂. Here e₂ ≥ 3, because e₂ = 1 gives ℓ = 2, and e₂²/m₂ is odd and at least 3: use (α) for e₂ and m₂, then (β), then (γ).
- *Step 3 (labels).* Let (i) and (ii) hold.
  - *ℓ = 2.* Then L is even and s is odd. Combine (a, b, δ) with (b, a, s − δ); this works for a = b too, because δ ≠ s − δ.
  - *ℓ ≥ 3, and L odd or e even.* By (i), L | k = gs. A prime factor of L that divides ℓ does not divide s, so its power in L divides g; the power in p = gℓ of one that does not divide ℓ divides g entirely. Hence L | g, and ℓ = e²L/g divides e².
    - *ℓ even, or L odd.* Take every trail of step 2 once for each r ∈ ℤ_L, with the labels s + r, −r, r, −r, …, −r if ℓ is even, and s + r, r, −2r, r, −r, …, r, −r if ℓ and L are odd. At every place each label occurs once, and the sum is s.
    - *ℓ odd, L and e even.* Then ℓ | (e/2)². Write the letters as (a, x) with a ∈ ℤ_{e/2} and x ∈ {0, 1}. Replace each trail of step 2 for e/2 letters by 4L trails, one for every choice of $x_0,x_1,x_2\in\lbrace0,1\rbrace$ and 0 ≤ j < L/2. Their second components are $x_0,x_1,x_2,x_1,x_2,\dots,x_1,x_2$. Their labels are s − b − c, then b, −b, b, …, b on the next ℓ − 2 arrows, then c, with $b:=x_0L/2+j$ and $c:=x_1L/2+j+x_2$. At every place each combination of the two second components and a label occurs once: for given x₁, x₂ the label b takes every value once, for given x₂, x₀ the label c does, and for given x₀, x₁ so does $b+c=(x_0+x_1)L/2+2j+x_2$.
  - *ℓ ≥ 3, L even and e odd.* By (i), k ≡ L/2 (mod L). As before, the odd part of L divides g, and k contains the prime 2 exactly as often as L/2, once less than p. So L/2 divides g, s is odd, and ℓ = 2n with n odd, n | e² and n ≥ 3. Take every trail of step 2 of length n once for each r with 0 ≤ r < L/2 and run through it twice. Its i-th arrow gets the label $b_i+r$ in the first round and $b_i-1-r$ in the second, where $2b_i-1=c_i$ with c₀ = s, $c_i=1$ for odd i and $c_i=-1$ for even i ≥ 2. For given i these L labels are all different, and the sum is $\sum c_i=s$.
- *Step 4 (the smallest lag).* For e = 1, p = q is the smallest lag possible (2.5(b)). For q = e = 2, k is odd, the only closed trail is 0, 0, 1, 1, and the lag 2 is self-determining. Let e > 1 and q ≥ 3. If p is not the smallest self-determining lag, then by 2.7(a) p/π is one for some prime factor π of e. The permutation φ₀ that belongs to it has $\varphi_0^\pi=\varphi$, so it permutes the cycles of φ; hence the set of positions that carry loops, κ(c) = κ(c + k), is invariant under the shift by p/π. We divide the arrows and number the trails such that this fails for every prime factor π of e.
  - *π does not divide ℓ.* The shift by p/π moves the classes modulo g by a multiple of g/π that is not 0 modulo g. The trails contain eL/g = ℓ/e loops on average. This is not an integer, so the trails do not all have the same number of loops. Number them by increasing number of loops; then this number, as a function of the class, is not invariant under any shift modulo g other than 0.
  - *π divides ℓ.* The shift by p/π maps every class modulo g to itself and moves its trail by a multiple of ℓ/π steps that is not a multiple of ℓ; it generates the same subgroup of ℤ_ℓ as ℓ/π. So it is enough to have one trail whose loops are not invariant under the shift by ℓ/π steps.
    - *ℓ = 2.* Then π = 2 and p/2 ≡ k (mod p). No offset at which part 1 holds part 2 is a self-determining lag, because the parts are free.
    - *ℓ ≥ 3 and ℓ ≠ 4.* Then e₁ ≥ 3 in step 2 (the length there, ℓ or n, does not divide 4), and (α) is used for a number e′ ≥ 3 of letters (e₁ or e₂). Let its Euler circuit begin with the steps z = 0, 1, 0, 1, …, 0, which lead through the letters 0, 0, 1, 1, …, w − 1, w − 1; the remaining arrows contain those with z = −1 and are therefore connected, so they form an Euler trail from w − 1 back to 0. The walk that starts at 0 then has its loops at the steps 0, 2, …, 2w − 2, and after the last of them the next one comes e′w − 2w + 2 steps later. This is more than e′w/π, for e′ ≥ 4 because π ≥ 2, for e′ = 3 because π = 3. So its loops are not invariant. The trail that (β) makes of it for r = 0 has its loops in the first round only, so they are not invariant either. (γ) and step 3 keep such a trail, with all second components 0. Where step 3 runs through it twice, π is odd, and invariance under 2n/π steps would give invariance of its loops under n/π steps.
    - *ℓ = 4 and e > 2.* Step 2 makes of 0, 0, 1, 1 the trails (0, y), (0, y′), (1, y), (1, y′). In those with (y, y′) = (0, 0) and (0, 1) exchange the parts between (0, 0) and (1, 0). The two new trails, (0, 0), (0, 1), (1, 0), (1, 0) and (0, 0), (0, 0), (1, 0), (1, 1), have one loop each.
    - *ℓ = 4 and e = 2.* Then L ≥ 2 and g = L, and since only k modulo p = 4L matters, we may take k = ±L, s = ±1. In step 3 the trail 0, 0, 1, 1 has the labels s + r, −r, r, −r. Two steps after a letter (0, χ) comes (1, χ + s) at the first place and (1, χ) at the second. So 2k is not a self-determining lag, and p/2 ≡ 2k (mod p) is not one either.
- *(c)* Part 2 holds part 1 at offset l exactly if k + l is a self-determining lag of part 1 (2.3(c), (g)), that is, a multiple of the smallest one, which has the form eq (2.7(a)). With (a) this is the first sentence. (i) and (ii) can be satisfied for every e > 1, by k = L or k = L/2, and for e = 1 only if q is even, by k = q/2; the second sentence follows with (b). For q ≡ 2 (mod 4), e = q/2 and k = 1 satisfy (i) and (ii). ∎

*Recomputed* (`checks/m8_round_trips.py`, parts 1 to 3).
- Step 2 for 2 ≤ e ≤ 36 and every ℓ ≥ 3 that divides e² (252 pairs): every ordered pair is used once. A trail as step 4 needs it is there in all cases except e = 2, ℓ = 4.
- For q ≤ 16, every e and every k modulo p that satisfies (i) and (ii) (1772 triples): the pairs $(u_1(c),u_1(c+k))$ are all different, and the smallest self-determining lag, found by trying all lags, is eq, except for q = e = 2.
- All closed two-part worlds with q = 2, 3 and 4, enumerated without the theory: for every offset k the smallest lags that occur are exactly those of (a) and (b). For q = 4 these are 4, 8, 16 for k ≡ 2 (mod 4), 8 and 16 for k ≡ 4 (mod 8), 16 for odd k, and none for k = 8.

---

## 3. At the same time

### Theorem 3.1 (simultaneous determination and partitions)
*Status:* proved (trivial); recomputed. *Table:* "Two parts that determine each other at the same time have the same partition (3.1)", status "known", source Wolpert 2008, Theorem 5. *Literature:* known; the literature check read the theorem (section 7 of the arXiv version) and confirms that the citation carries (b); (a) is the order of information elements as refinement of equivalence relations, (c) and (d) are immediate from the definitions.

Let $\sigma_1,\sigma_2$ be two factors.
- (a) $L^{1\leftarrow2}_0=0$ if and only if $\mathcal P_{\sigma_1}$ refines $\mathcal P_{\sigma_2}$, that is, $\sigma_2=f\circ\sigma_1$: part 2 is a coarsening of part 1, a part of it.
- (b) The two parts are mutually lossless at the offsets (0, 0) if and only if $\mathcal P_{\sigma_1}=\mathcal P_{\sigma_2}$: they are the same part under two names.
- (c) If the parts are free, in particular in product form, then $L^{1\leftarrow2}_0>0$ and $L^{2\leftarrow1}_0>0$: neither determines the other at the same time.
- (d) No image at offset 0 is an image for part 1 in the sense of clause 1: under $do(X_t=\omega)$ the state $Y^1_t=\sigma_1(\omega)$ is fixed (C 4.2). An image of the other part that follows interventions on it has an offset k ≥ 1. Listening takes time.

*Proof.* (a) Lemma 1.1 with k = 0: $K^0$ is the identity, so the condition reads σ₂(x) = f(σ₁(x)) for all x. (b) Apply (a) in both directions. (c) The pair $(Y^1_t,Y^2_t)$ has full support on Σ₁ × Σ₂, and $|\Sigma_2|\ge2$; so $Y^2_t$ is not a function of $Y^1_t$. (d) C 4.2. ∎

*Recomputed* (`checks/m1_state_images.py`, part A): lossless at offset 0 in 455 and 104,625 ordered pairs, exactly those in which σ₁ refines σ₂; of the 13,950 free ordered pairs on 4 states (none exist on 3 states), none is lossless at offset 0.

---

## 4. Bounds: what an image costs in time and in flow

In this section the world is in product form, Ω = Σ₁ × Σ₂ × Σ_R, and W, $\bar W$, $Z_1$, $A_2$, D are as in Definitions 3 and 4, under π unless a reference is named.

### Theorem 4.1 (capacity)
*Status:* rewriting (chain rule and I ≤ H); recomputed. *Table:* not listed. The automata summary of the document states its special case for blocks of m cells with flip noise ε: "own memory and image of the other together are at most m(1 − h(ε)) at every horizon". *Literature:* known in its core (chain rule; Lizier, Prokopenko and Zomaya 2014 decompose the entropy of the next state into storage and transfer for one step under observation; the channel version is data processing).

For every law of $X_t$ and every k ≥ 1,

$$
I(Y^1_{t+k};Y^1_t)+I(Y^1_{t+k};R_t\mid Y^1_t)+W^{1\leftarrow2}_k=I(Y^1_{t+k};X_t)\;\le\;H(Y^1_{t+k})\;\le\;\log_2|\Sigma_1|,
$$

and likewise $I(Y^1_{t+k};Y^1_t)+\bar W^{1\leftarrow2}_k=I(Y^1_{t+k};Y^1_t,Y^2_t)\le H(Y^1_{t+k})$. Under π, therefore, $\bar W^{1\leftarrow2}_k\le H(Y^1_t\mid Y^1_{t+k})$: the image of the other is at most the self-forgetting. If every transition passes the state of part 1 through a noisy channel of capacity $C_{\rm ch}$ after the rest of the step (in the automata: m cells, each flipped independently with probability ε, $C_{\rm ch}=m(1-h(\varepsilon))$), the right-hand side can be replaced by $C_{\rm ch}$.

*Proof.* Chain rule for $I(Y^1_{t+k};Y^1_t,R_t,Y^2_t)$, and $I\le H$. Under π, $H(Y^1_{t+k})=H(Y^1_t)$. With the channel: $X_t\to\tilde Y\to Y^1_{t+k}$ is a Markov chain, where $\tilde Y$ is the state of part 1 before the last noise, so $I(Y^1_{t+k};X_t)\le I(Y^1_{t+k};\tilde Y)\le C_{\rm ch}$. ∎

### Theorem 4.2 (an image must flow)
*Status:* proved; recomputed; (f) and the overview added after verification (F2, F3). *Table:* two rows point here. "Image at most directed information (4.2)", status "known", source Massey 1990: this is (a), and it is a statement about the averaged image $\bar W$, not about W. "Bound by inflow and outflow; the direct flow does not bound, relay (4.2)", status "known in its core", sources El Gamal and Cover 1980; Ay and Polani 2008: this is (b), (c). The outflow bound needs a hypothesis that the row does not name: under π it holds for the image with the rest held fixed; for the averaged image it holds under π only with an extra term (e). A product reference does not rescue it *[corrected after verification, F3; the first version said it did]*: there the bound is the sum of the one-step outflows along the evolving law, not k times one of them (f). *Literature:* (a) known, Massey (1990), Theorem 3, read in the original by the literature check. (b) to (d) known in their core: for the cut bound the check names Xu and Raginsky (2017, Lemma 2), El Gamal (1981) and Cover and Thomas (2006) in place of El Gamal and Cover (1980), which it could not open; relay and light cone are in Ay and Polani (2008). (e) not found in this form; that a common cause produces conditional dependence without flow is known (Massey 1990; Raginsky 2011, Theorem 1).

**Which measure obeys which bound** *[added after verification, F2]*. No single image measure obeys all the bounds of this theorem:

| Bound | W (rest held fixed) | $\bar W$ (rest averaged) |
|---|---|---|
| directed information from part 2 to part 1, given $Y^1_t$ (a) | no: one-time pad X4 of 5.2, $W_1=1$ bit, directed information 0 | yes, for every law of $X_t$ |
| k · inflow of the holder, $kZ_1$, under π (b) | yes | yes |
| k · outflow of the part held, $kA_2$, under π (b), (e) | yes | no (two thermometers); yes with the extra term $I(R_t;Y^2_t\mid Y^1_t)$ |
| k · inflow Z(U) of any cut, under π (b) | yes | for U = part 1 |
| k · direct flow (c) | no (relay) | no (relay) |
| under a law ν ≠ π of $X_t$ (f) | sum of the one-step inflows $Z_{\nu K^j}(U)$, j < k, for any cut | the same, if ν is a product reference |

- (a) **Directed information.** For every law of $X_t$ and every k ≥ 1,

  $$
  \bar W^{1\leftarrow2}_k\;\le\;I(Y^1_{t+1:t+k};Y^2_t\mid Y^1_t)\;\le\;\sum_{j=1}^kI\big(Y^1_{t+j};\,Y^2_{t:t+j-1}\,\big|\,Y^1_{t:t+j-1}\big).
  $$

  The sum is Massey's directed information from part 2 to part 1 over k steps, given $Y^1_t$.
- (b) **Cuts: inflow and outflow.** Let the rest consist of coordinates, and let U be a set of coordinates that contains part 1 and not part 2. For every law of $X_t$, $W^{1\leftarrow2}_k\le I(U_{t+k};X_t\mid U_t)$. Under π,

  $$
  W^{1\leftarrow2}_k\;\le\;k\cdot Z(U),\qquad\text{in particular}\qquad W^{1\leftarrow2}_k\;\le\;k\cdot\min\lbrace Z_1,A_2\rbrace .
  $$

  The image of part 2 in part 1 is bounded by what flows into part 1, by what flows out of part 2, and by the inflow of every cut between them. Also $\bar W^{1\leftarrow2}_k\le k\,Z_1$.
- (c) **The direct flow does not bound.** $W^{1\leftarrow2}_k\le k\,D^{1\leftarrow2}$ is false. Relay: three bits, a′ = r, r′ = b, b′ a fresh fair coin. Then $D^{1\leftarrow2}=0$, while the image at offset 2 is lossless, $W^{1\leftarrow2}_2=1$ bit.
- (d) **Light cone.** If the coordinates of Ω move conditionally independently, $K(\omega,\omega')=\prod_vK_v(\omega_{{\rm pa}(v)};\omega'_v)$, and δ is the length of the shortest directed path from part 2 to part 1 in the dependency graph (an edge from u to v if u ∈ pa(v), u ≠ v), then $W^{1\leftarrow2}_k(\rho)=0$ for all k < δ and every reference; if there is no such path, for all k.
- (e) **The averaged image under π is not bounded by the outflow alone.** $\bar W^{1\leftarrow2}_k\le k\,A_2$ is false under π. What holds is

  $$
  \bar W^{1\leftarrow2}_k\;\le\;I(R_t;Y^2_t\mid Y^1_t)+k\,A_2 .
  $$

  The extra term is the correlation that part 2 already has with the rest. Under a product reference it vanishes, and then $\bar W^{1\leftarrow2}_k(\rho)\le W^{1\leftarrow2}_k(\rho)\le I_\rho(E^2_{t+k};X_t\mid E^2_t)$; for what bounds the right-hand side see (f).
- (f) **Other references: the sum of the one-step inflows** *[added after verification, F3]*. For every law ν of $X_t$, every cut U as in (b) and every k ≥ 1,

  $$
  W^{1\leftarrow2}_k(\nu)\;\le\;I_\nu(U_{t+k};X_t\mid U_t)\;\le\;\sum_{j=0}^{k-1}Z_{\nu K^j}(U),
  $$

  the sum of the one-step inflows of the cut along the evolving law of the world. Under π all terms are equal, and this is (b). Under a product reference ρ, therefore, $\bar W_k(\rho)\le W_k(\rho)\le\sum_{j<k}A_2(\rho K^j)$. It is false that $\bar W_k(\rho)\le k\,A_2$ with the outflow under π, and false that $W_k(\rho)\le k\,A_2(\rho)$ with the outflow under ρ itself:
  - Thermometer with ε = 1/10 (no rest), uniform reference: $\bar W_1(u)=1$ bit, while $A_2=0.468996$ bit under π.
  - Lock (the verifier's "Schleuse"; 16 states, no rest): part 1 is a bit a, part 2 is (b, g) with a bit b and a gate g ∈ {open, w₁, w₂, w₃}. If the gate is open: a′ = b, b′ is a fresh coin, g′ a uniformly chosen $w_i$. If it is waiting: a′ is a fresh coin, b′ = b, g′ = open. Under the uniform reference $A_2(u)=1/4$ and $W_2(u)=\bar W_2(u)=3/4>2A_2(u)$; the sum is $A_2(u)+A_2(uK)=1/4+3/4$.

*Proof.*
- (a) $I(Y^1_{t+k};Y^2_t\mid Y^1_t)\le I(Y^1_{t+1:t+k};Y^2_t\mid Y^1_t)=\sum_jI(Y^1_{t+j};Y^2_t\mid Y^1_{t:t+j-1})\le\sum_jI(Y^1_{t+j};Y^2_{t:t+j-1}\mid Y^1_{t:t+j-1})$: monotonicity, chain rule, monotonicity.
- (b) Write the rest as R = (R′, R″) with U = (part 1, R′). $Y^1_{t+k}$ is a function of $U_{t+k}$, so $W^{1\leftarrow2}_k=I(Y^1_{t+k};Y^2_t\mid U_t,R''_t)\le I(U_{t+k};Y^2_t\mid U_t,R''_t)\le I(U_{t+k};Y^2_t,R''_t\mid U_t)=I(U_{t+k};X_t\mid U_t)$. Under π the last term is the world image $W^\pi_k$ of the factor U, at most k·Z(U) by C 5.3. U = part 1 gives $Z_1$, U = (part 1, rest) gives $Z(E^2)=A_2$. Finally $\bar W^{1\leftarrow2}_k\le I(Y^1_{t+k};X_t\mid Y^1_t)\le k\,Z_1$.
- (c) The relay world is irreducible: every state leads to (r, ·, b), and three steps reach every state. π is uniform on the 8 states. a′ = r does not depend on b, so D = 0. $Y^1_{t+2}=R_{t+1}=Y^2_t$, and $Y^2_t$ is a fair coin independent of $(Y^1_t,R_t)$, so $W_2=H(Y^2_t)=1$.
- (d) For a set V of coordinates let ${\rm pa}(V):=\bigcup_{v\in V}{\rm pa}(v)$, ${\rm pa}^0(V):=V$ and ${\rm pa}^{j+1}(V):={\rm pa}({\rm pa}^j(V))$. Claim: for every set V and every j, the law of $(X_j)_V$ under $P_\omega$ depends only on $\omega_{{\rm pa}^j(V)}$. For j = 0 this is clear. From j to j + 1: $P_\omega((X_{j+1})_V\in\cdot)=\sum_{\omega'}K(\omega,\omega')P_{\omega'}((X_j)_V\in\cdot)$; the inner law depends only on $\omega'_{{\rm pa}^j(V)}$, and the law of these coordinates under K(ω,·) is $\prod_{v\in{\rm pa}^j(V)}K_v(\omega_{{\rm pa}(v)};\cdot)$, which depends only on $\omega_{{\rm pa}^{j+1}(V)}$. Part 2 lies in ${\rm pa}^k(\lbrace1\rbrace)$ only if there is a walk of exactly k steps from part 2 to part 1 along parent relations, loops v ∈ pa(v) included; such a walk contains a directed path of the dependency graph of length at most k. So for k < δ part 2 is not in ${\rm pa}^k(\lbrace1\rbrace)$, and the law of $Y^1_k$ under $P_{(a,b,r)}$ does not depend on b.
- (e) $\bar W^{1\leftarrow2}_k\le I(E^2_{t+k},R_t;Y^2_t\mid Y^1_t)=I(R_t;Y^2_t\mid Y^1_t)+I(E^2_{t+k};Y^2_t\mid E^2_t)$, and the last term is at most $k\,A_2$ by C 5.3 for the factor $E^2$. Counterexample to the naive bound, in product form: three bits with r′ = r ⊕ Bern(¼), a′ = r ⊕ Bern(¼), b′ = r ⊕ Bern(¼), all noise independent; two noisy thermometers of one source. Nobody hears part 2, so $A_2=0$; but $\bar W_1=0.00685529>0$, because $Y^2_t$ is a second reading of $R_{t-1}$. Under a product reference, $\bar W\le W$ (Definition 3), and the bound for W is the first inequality of (b) with U = $E^2$.
- (f) The first inequality is the first one of (b). For the second, $I(U_{t+k};X_t\mid U_t)\le I(U_{t+1:t+k};X_t\mid U_t)=\sum_{j=0}^{k-1}I(U_{t+j+1};X_t\mid U_{t:t+j})$. For each j, $I(U_{t+j+1};X_t\mid U_{t:t+j})\le I(U_{t+j+1};X_t,X_{t+j}\mid U_{t:t+j})=I(U_{t+j+1};X_{t+j}\mid U_{t:t+j})$, because given $X_{t+j}$ the next state is independent of everything earlier (Markov property). This equals $H(U_{t+j+1}\mid U_{t:t+j})-H(U_{t+j+1}\mid X_{t+j})\le H(U_{t+j+1}\mid U_{t+j})-H(U_{t+j+1}\mid X_{t+j})=I(U_{t+j+1};X_{t+j}\mid U_{t+j})$, and $X_{t+j}$ has the law $\nu K^j$. (This is the proof of C 5.3 without stationarity.) The examples: in the thermometer under u, $Y^1_{t+1}=Y^2_t$ is a fair coin independent of $Y^1_t$. In the lock under u the gate is open with probability 1/4; then $Y^1_{t+1}=b$, otherwise $Y^1_{t+1}$ is a fresh coin, so $A_2(u)=I_u(Y^1_{t+1};Y^2_t\mid Y^1_t)=1/4$. Two steps later $Y^1_{t+2}=b$ if the gate was waiting (probability 3/4) and a fresh coin if it was open, so $W_2(u)=3/4$; there is no rest, so $\bar W=W$. Under uK the gate is open with probability 3/4. ∎

*Recomputed* (`checks/m2_bounds.py` → `checks/out_m2_bounds.txt`).
- W1: all 2325 kernels with entries in {0, ½, 1} on {0,1}² with both assignments of roles (no rest), k = 1 to 4: 18,600 checks. W2a: 400 random kernels on {0,1}³ with conditionally independent coordinates; W2b: 400 random sparse kernels on {0,1}³ with common noise allowed; rest = third bit, 1600 checks each. No violation of 4.1, (a), (b) or the corrected bound of (e). The directed information was computed from the exact path law.
- The naive bound $\bar W_k\le kA_2$ fails in 7 checks of W2a and 10 of W2b. In the two-thermometer world: $A_2=0$, $W_k=0$ for k = 1, 2, 3, $\bar W_k$ = 0.00685529, 0.00169637, 0.00042302, $I(R;Y^2\mid Y^1)=0.0286272$, $I(Y^1;Y^2)=0.045566$ bit.
- (c) $W_k>k\,D$ in 9 and 5 checks of W2a and W2b. Relay: D = 0, $Z_1=A_2=1$, $W_k$ = 0, 1, 0, 0 for k = 1 to 4, loss of the state image 1, 0, 1, 1 bit.
- W3: 150 random networks on {0,1}⁴ with conditionally independent coordinates, part 1 = bit 0, part 2 = bit 1, k = 1 to 4. (b) holds for all four cuts in all 600 checks. (d): in all 312 checks with k below the graph distance, or without a path, $W_k$ is exactly zero (exact independence test).
- After verification (`checks/m7_after_verification.py`, parts 2 and 3 → `checks/out_m7_after_verification.txt`). One-time pad under π: $W_k$ = 1, 0, 0 and $\bar W_k$ = 0, 0, 0 for k = 1, 2, 3, directed information 0 at every k. In 300 random kernels on {0,1}³ (150 with conditionally independent coordinates, 150 sparse), k = 1, 2, 3, under π: $W_k$ exceeds the directed information in 198 of 900 checks, $\bar W_k$ in none, and $W_k\le k\min\lbrace Z_1,A_2\rbrace$ in all.
- (f): thermometer, $\bar W_1(u)=W_1(u)=1$, $A_2=0.468996$ under π. Lock (irreducible, period 2): under u, $W_k=\bar W_k$ = 0.25, 0.75, 0, 0 for k = 1 to 4, against $kA_2(u)$ = 0.25, 0.5, 0.75, 1 and $\sum_{j<k}A_2(uK^j)$ = 0.25, 1, 1.25, 2; under π, $W_k$ = 0.5, 0.5, 0, 0 against $kA_2$ = 0.5, 1, 1.5, 2. In 300 random kernels on {0,1}³ with two product references each (uniform and a random one), k = 1 to 4, both cuts: the bound of (f) holds in all 2400 checks; $\bar W_k(\rho)>kA_2$ with the outflow under π in 45 of them. $W_k(\rho)>kA_2(\rho)$ does not occur in these random families; the lock is the witness.

### Theorem 4.3 (delay bound with the self-share)
*Status:* proved (from C 5.3 and 4.2); sharp; recomputed; (a) reworded and (b) widened after verification (F5, U6, U12). *Table:* "Delay bound with the self-share (4.3)", status "not found in this form", no source. *Literature:* not found in this form. As a bound of the kind "time ≥ information to be gathered / inflow per step" the idea is known: Xu and Raginsky (2017), Theorem 1, bound computation time by the information needed divided by a cut capacity. What is specific here is the inflow written with the self-share, $Z_1=(1-e)\,I(Y^1_{t+1};X_t)$.

Under π, for every k ≥ 1,

$$
\bar W^{1\leftarrow2}_k\;\le\;k\,Z_1\;=\;k\,(1-e(S_1))\,I(Y^1_{t+1};X_t)\;\le\;k\,(1-e(S_1))\,\log_2|\Sigma_1| .
$$

The self-share e(S₁) is defined if $I(Y^1_{t+1};X_t)>0$ (G 1.1); otherwise $Z_1=0$, and the terms that contain e are to be read as 0 *[after verification, U12]*.

- (a) **Delay.** If part 1 holds a lossless image of part 2 at offset k ≥ 1, then $H(Y^2\mid Y^1)\le k\,Z_1$, and if $Z_1>0$,

  $$
  k\;\ge\;\frac{H(Y^2\mid Y^1)}{(1-e(S_1))\,I(Y^1_{t+1};X_t)}\;\ge\;\frac{H(Y^2\mid Y^1)}{(1-e(S_1))\,\log_2|\Sigma_1|} .
  $$

  If part 1 is sealed, $Z_1=0$, and the image is lossless only if $H(Y^2\mid Y^1)=0$ (2.1(c)). At a given ratio $H(Y^2\mid Y^1)/I(Y^1_{t+1};X_t)$ of what is to be learned to what the next state takes up, a higher self-share means a longer delay. The self-share alone says nothing about the delay *[corrected after verification, F5; the first version said "the more a part's next state is fixed by its own present state, the longer it needs"]*: the thermometer with ε = 1/1000 has e(S₁) = 0.988592 and a complete image after one step, because $H(Y^2\mid Y^1)$ is as small as the inflow there, both 0.0114078 bit.
- (b) **Parts of equal size; mutual images.** Let part 1 hold a lossless image, at an offset k ≥ 1, of a part with the same number of states, $|\Sigma_2|=|\Sigma_1|$, and let e(S₁) be defined. Then, with $H:=H(Y^1)=H(Y^2)$,

  $$
  e(S_1)\;\le\;1-\frac{1-I(Y^1;Y^2)/H}{k} .
  $$

  For a mutually lossless pair with k, l ≥ 1 the sizes are equal (2.3(a)), the next state of each part is a function of the world state, so $I(Y^i_{t+1};X_t)=H$, and the bound holds for both parts, with l in place of k for part 2. For parts that are independent under π: e(S₁) ≤ 1 − 1/k. An image after one step leaves no self-share, an image after two steps at most one half. Without equal sizes the bound fails *[after verification, F8, U6]*: let part 1 = (y, z) with y′ = b and z′ = z ⊕ Bern(1/10), and part 2 = b a fresh fair coin at every step. Then k = 1 and $I(Y^1;Y^2)=0$, so the formula would give e(S₁) ≤ 0, but e(S₁) = 0.346834.
- (c) **Sharp.** For every j ≥ 1 there is a world in which part 1 has e(S₁) = (j − 1)/j and holds part 2 losslessly at offset k = j = 1/(1 − e(S₁)).

*Proof.* The chain is 4.2(b) and the definition of the inflow (C 5.1). (a) For a lossless image, $\bar W^{1\leftarrow2}_k=H(Y^2_t\mid Y^1_t)-H(Y^2_t\mid Y^1_t,Y^1_{t+k})=H(Y^2\mid Y^1)$; insert into the chain. (b) By 2.2(b), $H(Y^2)=H(Y^1)=H$, so $H(Y^2\mid Y^1)=H-I(Y^1;Y^2)$. By (a) and the chain, $H-I(Y^1;Y^2)\le k\,(1-e(S_1))\,I(Y^1_{t+1};X_t)\le k\,(1-e(S_1))\,H$; divide by kH. In the mutual case, by 2.3(d), $Y^1_{t+1}$ is a function of $X_t$, so $I(Y^1_{t+1};X_t)=H(Y^1)$. For the example: $Y^1_{t+1}=(b_t,z_{t+1})$, so $I(Y^1_{t+1};Y^1_t)=I(z_{t+1};z_t)=1-h(1/10)=0.531004$ and $I(Y^1_{t+1};X_t)=1+0.531004$; the quotient is 0.346834. (c) Take a binary de Bruijn cycle of order N = 2j (7.2): Ω = {0,1}^N, the world state moves to the next window of a cyclic sequence that contains every word of length N once; π is uniform, so the cells are independent fair bits. Let part 1 be the cells 1 to j and part 2 the cells j + 1 to 2j. Each step shifts the window by one cell, so $Y^1_{t+1}$ consists of the cells 2 to j + 1 at time t: $I(Y^1_{t+1};Y^1_t)=j-1$, $I(Y^1_{t+1};X_t)=j$, e(S₁) = (j − 1)/j, $Z_1=1$, and $Y^1_{t+j}=Y^2_t$. ∎

*Remark.* e is the self-share under π of the boundary-criterion note. By C 4.4 it measures how well a part is predicted from itself; the bound holds in this reading. It concerns the receiving part only: for the part that is held, 4.2(b) involves its outflow, not its self-share, since a sealed part can speak.

*Recomputed* (`checks/m2_bounds.py`).
- The chain holds in all 18,600 + 1600 + 1600 checks. In W1 there are 76 lossless images with k ≥ 1; in all of them $kZ_1\ge H(Y^2\mid Y^1)$ and $\bar W_k=H(Y^2\mid Y^1)$.
- (b) (`checks/m1_state_images.py`, part A): in all 63 and 1479 mutually lossless triples with k, l ≥ 1 on 3 and 4 states, $I(Y^1_{t+1};X_t)=H(Y^1)$ and the bound on e(S₁) holds. One-way: in all 51 and 2097 lossless images at an offset k ≥ 1 of a part with equally many states and with e(S₁) defined, the bound holds.
- (a), (b) after verification (`checks/m7_after_verification.py`, part 5): thermometer with ε = 1/1000: e(S₁) = 0.988592, $Z_1=H(Y^2\mid Y^1)=0.0114078$, lossless at offset 1. The example of (b): lossless at offset 1, $I(Y^1;Y^2)=0$, $H(Y^1)=2$, $H(Y^2)=1$, e(S₁) = 0.346834, $Z_1=1=H(Y^2\mid Y^1)$, so (a) holds with equality.
- (c) for j = 1, 2, 3 (worlds with 4, 16 and 64 states): e(S₁) = 0, 0.5, 0.666667; $Z_1=1$; $\bar W_k=k$ for k ≤ j; the smallest lossless offset is k = j. The smallest offsets at which part 2 holds part 1 are l = 1, 14, 61, for j ≥ 2 the long way around the cycle; the round trips are 2, 16 and 64, against the lower bounds 2, 4 and 8 of 2.5.

---

## 5. Privacy: what of the other never arrives

In this section the world is in product form, Ω = Σ₁ × Σ₂ × Σ_R with n = |Ω| states, and $\approx_1$, $\approx_{a,r}$, c, $c_{a,r}$ are as in Definition 5.

### Theorem 5.1 (privacy as the never-separated share; noninterference)
*Status:* rewriting of G Def. 1 and G §1.2; recomputed. *Table:* "Privacy as the never-separated share, noninterference (5.1 to 5.4)", status "known in its core, the chain 5.2 as a whole not found", sources Kalman 1963; Goguen and Meseguer 1982; Grigoletto and Ticozzi 2023. *Literature:* known in its core. According to the check the three citations carry: Goguen and Meseguer (1982), Definition 4, for deterministic automata and command sequences; Kalman (1963), Theorem 5, as the linear model; Grigoletto and Ticozzi (2023), Eq. (6), the unobservable subspace of a hidden Markov model, which is the space behind $\mathcal O_1$.

- (a) $\approx_{a,r}$ and $\approx_1$ are equivalence relations, and $\approx_1$ is the intersection of the $\approx_{a,r}$; every class of c lies in a class of $c_{a,r}$. They are computable: let $D_s:={\rm diag}(1[\sigma_1=s])$ and

  $$
  \mathcal O_1:={\rm span}\lbrace KD_{s_1}KD_{s_2}\cdots KD_{s_m}\mathbf 1:\ m\ge0,\ s_i\in\Sigma_1\rbrace .
  $$

  Then $b\approx_{a,r}b'$ if and only if v(a,b,r) = v(a,b′,r) for every v ∈ $\mathcal O_1$, and words of length m ≤ n − 1 span $\mathcal O_1$.
- (b) **Noninterference.** The following are equivalent:
  - (i) part 2 is entirely private for part 1;
  - (ii) no intervention that changes part 2 and nothing else changes the law of part 1's future: for all a, r, the law of $(Y^1_1,Y^1_2,\dots)$ under $P_{(a,b,r)}$ does not depend on b;
  - (iii) $I_\rho(Y^1_{t+1:t+n-1};Y^2_t\mid Y^1_t,R_t)=0$ for one, equivalently every, reference ρ with full support.
- (c) If part 2 is entirely private for part 1, part 1 carries no image of part 2 under intervention, at any offset, in any state and in its whole trajectory. The converse needs the trajectory: no image in any single state is weaker (5.2).

*Proof.*
- (a) Equality of laws is an equivalence relation. By induction on m, $(KD_{s_1}\cdots KD_{s_m}\mathbf 1)(\omega)=P_\omega(Y^1_1=s_1,\dots,Y^1_m=s_m)$; two laws on $\Sigma_1^{\mathbb N}$ agree exactly when all these numbers agree. Let $\mathcal O^{(m)}$ be the span of the words of length at most m; then $\mathcal O^{(m+1)}=\mathcal O^{(0)}+\sum_sKD_s\mathcal O^{(m)}$. If $\mathcal O^{(m+1)}=\mathcal O^{(m)}$, the sequence is constant from m on; before that the dimension grows by at least 1 per step, starting from 1; so it is constant from some m ≤ n − 1 on.
- (b) (i) ⇔ (ii) is the definition. (ii) ⇔ (iii): given $(Y^1_t,R_t,Y^2_t)=(a,r,b)$, the block $Y^1_{t+1:t+n-1}$ has the law $P_{(a,b,r)}(Y^1_{1:n-1}\in\cdot)$; the conditional mutual information vanishes exactly when this law is the same for all b with ρ(a,b,r) > 0, that is, for all b; and by (a) words of length n − 1 decide.
- (c) Every reading of states or of the trajectory of part 1 is a function of $(Y^1_1,Y^1_2,\dots)$. ∎

*Recomputed* (`checks/m3_privacy.py` → `checks/out_m3_privacy.txt`): the classes were computed from a basis of $\mathcal O_1$ in exact arithmetic. In 250 + 80 + 20 worlds of the families below (n = 8, 8 and 12 states) this was compared, for all pairs of states, with the literal laws of $(Y^1_1,\dots,Y^1_{n-1})$: two states agree on $\mathcal O_1$ exactly when these laws agree; no discrepancy.

### Theorem 5.2 (five notions of privacy in a chain)
*Status:* proved; all implications recomputed; every non-implication by an explicit example; the claim on reversibility corrected and the equivalence added after verification (F6). *Table:* the row of 5.1; "the chain 5.2 as a whole not found". What chain the lost text had is not on record; this is the chain that the definitions give. *Literature:* the chain as a whole was not found. Single links have models: bisimulation is strictly finer than trace equivalence, also in noninterference (the check names Focardi and Gorrieri 1995 as the model of such a taxonomy); P4 without P3 is the one-time pad (Shannon 1949).

For part 2 with respect to part 1, consider:
- **P0, mute.** The environment of part 2 is sealed: $K(\omega,\lbrace(a',r')\rbrace)$ does not depend on b. Equivalently $A_2=0$.
- **P1, screened by a sealed hull.** There is a sealed factor U of the world with $\sigma_1=g\circ U$ and U(a,b,r) = U(a,b′,r) for all a, b, b′, r. Equivalently: the bisimulation of σ₁, the coarsest lumpable refinement of $\mathcal P_{\sigma_1}$ (G 1.2), does not distinguish (a,b,r) from (a,b′,r).
- **P2, never separated.** Part 2 is entirely private for part 1 (5.1).
- **P3, no image in any state.** $W^{1\leftarrow2}_k(\rho)=0$ for all k ≥ 1 and one, equivalently every, reference with full support: for all a, r and every k, the law of $Y^1_k$ under $P_{(a,b,r)}$ does not depend on b. It suffices to check k ≤ n.
- **P4(ρ), no averaged image.** $\bar W^{1\leftarrow2}_k(\rho)=0$ for all k ≥ 1, for a given product reference ρ with full support. It suffices to check k ≤ n.
- **P5, no direct flow.** $D^{1\leftarrow2}=W^{1\leftarrow2}_1=0$.

Then

$$
\text{P0}\ \Rightarrow\ \text{P1}\ \Rightarrow\ \text{P2}\ \Rightarrow\ \text{P3}\ \Rightarrow\ \text{P4}(\rho)\ \text{for each fixed product reference }\rho,\qquad \text{P3}\ \Rightarrow\ \text{P5}.
$$

None of the five implications can be reversed, the fourth one for a fixed reference. For all references together it can *[corrected after verification, F6; the first version wrote "P4(ρ) for every product reference" and claimed that this implication cannot be reversed either]*:

$$
\text{P4}(\rho)\ \text{for all product references }\rho\quad\Longleftrightarrow\quad\text{P3},
$$

and P4 for $|\Sigma_R|$ references whose marginals $\rho_R$ are linearly independent suffices. P4(ρ) for one reference and P5 imply neither each other nor P3.

*Proof of the implications.*
- P0 ⇒ P1: take U = (σ₁, σ_R).
- Equivalence in P1: the partition of such a U is a lumpable refinement of $\mathcal P_{\sigma_1}$, hence finer than the bisimulation 𝓑 (G 1.2); states in one class of U lie in one class of 𝓑. Conversely the class map of 𝓑 is such a U.
- P1 ⇒ P2: the law of the U-process under $P_\omega$ depends only on U(ω) (G 1.1), and $Y^1=g(U)$.
- P2 ⇒ P3: the law of $Y^1_k$ is a marginal of the law of the future. The condition in P3 is $W_k(\rho)=0$ for every reference with full support, as in 5.1(b).
- k ≤ n in P3 and P4: for fixed states ω, ω′ and s ∈ Σ₁ let $w_k:=(K^k1_{\lbrace\sigma_1=s\rbrace})(\omega)-(K^k1_{\lbrace\sigma_1=s\rbrace})(\omega')$. By Cayley–Hamilton $K^n=\sum_{j<n}c_jK^j$, so $w_{k+n}=\sum_{j<n}c_jw_{k+j}$ for all k ≥ 0; if $w_1=\dots=w_n=0$, then all $w_k$ with k ≥ 1 vanish. For P4 the same holds for the differences of the $\rho_R$-averages, which are linear in $K^k1_{\lbrace\sigma_1=s\rbrace}$.
- P3 ⇒ P4(ρ): under a product reference $\bar W\le W$ (Definition 3).
- P4 for all product references ⇒ P3 (the verifier's argument). Under a product reference the rest is independent of the two parts, so P4(ρ) says: for all a, b, b′, s and all k ≥ 1,

  $$
  \sum_{r}\rho_R(r)\,\big[P_{(a,b,r)}(Y^1_k=s)-P_{(a,b',r)}(Y^1_k=s)\big]=0 .
  $$

  The marginals ρ₁ and ρ₂ do not enter, since they have full support. The left side is linear in $\rho_R$. If it vanishes for $|\Sigma_R|$ linearly independent vectors $\rho_R$, in particular if it vanishes for all probability vectors with full support, which span $\mathbb R^{\Sigma_R}$, then every bracket vanishes, and this is P3.
- P3 ⇒ P5: k = 1. ∎

*The examples* (all in product form and irreducible, π a product measure; coins are fair and independent; b′ is a fresh coin in all of them).
- **X1, P1 without P0** (16 states, rest r = (r₁, r₂)): r₁′ = b, r₂′ = coin, a′ = r₂. The rest hears part 2, so part 2 is not mute; U = (a, r₂) is sealed and ignores b.
- **X2, P2 without P1** (12 states, rest in {u, s₀, s₁}: undecided, stored 0, stored 1). If r = s_c: a′ = c and r′ = u. If r = u: a′ = coin; r′ = s_c with a fresh coin c if b = 0, and r′ = u if b = 1. Part 2 decides whether the coin that part 1 shows two steps later is drawn now or later. Each stored coin is independent of everything part 1 has shown before and is used once; so from every state the future of part 1 is a sequence of independent fair coins, preceded by c if r = s_c. Its law does not depend on b: P2. But a lumpable refinement of $\mathcal P_{\sigma_1}$ must separate the three values of r, because they give different laws of a′; and then it must separate (a,0,u) from (a,1,u), which move to different values of r. So P1 fails.
- **X3, P3 without P2** (12 states, rest in {idle, m₀, m₁}). If r = idle: a′ = coin and r′ = m_b. If r = m_x: a′ = a ⊕ x and r′ = idle. From (a,b,idle), $Y^1_1$ is a coin and $Y^1_2=Y^1_1\oplus b$; every single $Y^1_k$ is uniform whatever b is, so P3 holds, but the pair $(Y^1_1,Y^1_2)$ reveals b: under the uniform reference, $I(Y^1_{1:2};Y^2_0\mid Y^1_0,R_0)=1/3$ bit. No state of part 1 ever holds an image of part 2; its trajectory does.
- **X4, P4 without P3** (8 states, one-time pad): a′ = b ⊕ r, r′ = coin. $W_1=1$ bit, $\bar W_k(\rho)=0$ for all k when $\rho_R$ is uniform. With the biased key $\rho_R=(1/4,3/4)$, $\bar W_1=1-h(1/4)=0.188722$ bit: P4 depends on the reference, P0 to P3 do not.
- **X5, P5 without P3 and without P4** (8 states, the relay of 4.2(c)): D = 0, $W_2=\bar W_2=1$ bit.
- X4 has P4 without P5; so P4 and P5 are incomparable.

*Recomputed* (`checks/m3_privacy.py`).
- F1: 2500 random kernels on {0,1}³ with conditionally independent coordinates and transition probabilities in {0, ½, 1}; F2: 800 random sparse kernels on {0,1}³ with common noise allowed; F3: 500 random kernels on {0,1} × {0,1} × {0,1,2} with conditionally independent coordinates. All five implications hold in all 3800 worlds, P4 for the uniform reference and for the product of the marginals of π.
- Counts in F1: P0 539, P1 896, P2 896, P3 897, P4(u) 916, P4(⊥) 915, P5 1209. Seen there: P1 without P0 in 357 worlds, P3 without P2 in 1, P4(u) without P3 in 19, P5 without P3 in 312. P2 without P1 does not occur in the random families; X2 is the witness.
- X1 to X5: the six predicates are as stated; for X3, $W_k=\bar W_k=0$ for k = 1, 2, 3 and the trajectory information is 0, 1/3, 1/3 bit for n = 1, 2, 3; for X4, $W_k$ = 1, 0, 0 and $\bar W_k=0$.
- The equivalence (`checks/m7_after_verification.py`, part 4): 1500 random kernels on {0,1}³ with conditionally independent coordinates and transition probabilities in {0, ½, 1}, all tests exact, k ≤ 8. P3 holds in 531, P4 for the uniform reference in 541, and P4 for both skew keys $\rho_R$ = (¼, ¾) and (¾, ¼), which are linearly independent, in exactly the 531 worlds with P3. The 10 worlds with P4(u) and without P3 all carry an averaged image under one of the skew keys.

### Theorem 5.3 (every image loses at least the private share)
*Status:* proved; recomputed. *Table:* the row of 5.1.

Let ρ be any law of $X_t$ and n ≥ 1. Then

$$
I_\rho\big(Y^1_{t+1:t+n};Y^2_t\mid Y^1_t,R_t\big)\;\le\;H_\rho\big(c_{Y^1_t,R_t}(Y^2_t)\mid Y^1_t,R_t\big)\;\le\;H_\rho\big(c(Y^2_t)\big),
$$

$$
H_\rho\big(Y^2_t\mid Y^1_{t:t+n},R_t\big)\;\ge\;H_\rho\big(Y^2_t\mid c_{Y^1_t,R_t}(Y^2_t),Y^1_t,R_t\big)\;\ge\;H_\rho\big(Y^2_t\mid c(Y^2_t),Y^1_t,R_t\big).
$$

Under a product reference the last term is the private share $H_{\rho_2}(Y^2\mid c(Y^2))$, and for every k ≤ n

$$
H_\rho(Y^2_t\mid Y^1_{t+k})\;\ge\;H_\rho(Y^2_t\mid Y^1_{t+k},Y^1_t,R_t)\;\ge\;H_\rho(Y^2_t\mid Y^1_{t:t+n},R_t)\;\ge\;H_{\rho_2}(Y^2\mid c(Y^2)).
$$

Whatever part 1 reads off one of its states or off its whole trajectory, with or without knowledge of where it and the rest started: under intervention it loses at least the private share of part 2.

Under π this does not hold for the observed image: if part 2 copies part 1 and is otherwise unheard, it is entirely private for part 1, and yet part 1 knows it, as its own past. This is correlation without an image for S (C 4.3), not a counterexample to the bound under intervention.

*Proof.* Given $(Y^1_t,R_t,Y^2_t)=(a,r,b)$, the block $Y^1_{t+1:t+n}$ has the law $P_{(a,b,r)}(Y^1_{1:n}\in\cdot)$, which depends on b only through $c_{a,r}(b)$. So, conditionally on $(Y^1_t,R_t)$, the block is independent of $Y^2_t$ given $c_{Y^1_t,R_t}(Y^2_t)$, and $I(Y^1_{t+1:t+n};Y^2_t\mid Y^1_t,R_t)=I(Y^1_{t+1:t+n};c_{Y^1_t,R_t}(Y^2_t)\mid Y^1_t,R_t)\le H(c_{Y^1_t,R_t}(Y^2_t)\mid Y^1_t,R_t)$. $c_{a,r}$ is a function of c (5.1(a)), which gives the second inequality. The second line is the first subtracted from $H(Y^2_t\mid Y^1_t,R_t)$, with $H(B\mid C)-H(c(B)\mid C)=H(B\mid c(B),C)$. Under a product reference $Y^2_t$ is independent of $(Y^1_t,R_t)$. The third line: conditioning reduces entropy. For the remark: thermometer with the roles exchanged, part 1 = e, part 2 = y with y′ = e; part 2 is mute, its private share under the uniform reference is 1 bit, and under π $H(Y^2_t\mid Y^1_t)=H(E_{t-1}\mid E_t)=h(\varepsilon)<1$. ∎

*Recomputed* (`checks/m3_privacy.py`): in every fourth world of F1 and F2 and every fifth of F3, for the uniform reference and the product of the marginals of π and n = 1, 2, 3 (3750 + 1200 + 600 checks), all inequalities hold, with local and global classes computed as in 5.1.

### Theorem 5.4 (privacy, sealing, lossless images; windows)
*Status:* proved; recomputed. *Table:* the row of 5.1.

- (a) **A deaf part finds everything private.** If part 1 is sealed, every other part is entirely private for it. The converse is false: in X1 part 2 is entirely private for the open part 1.
- (b) **Privacy is not symmetric.** In the thermometer world, part 2 = e is not private at all for part 1 = y (lossless image at offset 1), and part 1 is entirely private for part 2.
- (c) **A lossless image leaves nothing private.** If part 1 holds a lossless image of part 2 at an offset k ≥ 1, then $\approx_1$ is the identity. For mutually lossless parts with k, l ≥ 1 nothing is private on either side.
- (d) **Windows.** For disjoint windows $A_1,A_2$, two states b, b′ ∈ $A_2$ are never separated by window 1, in the sense that the trace of window 1 has the same law under $P_b$ and $P_{b'}$, if and only if $h_b=h_{b'}$ for the hitting distributions on $A_1$. Window 2 is entirely private for window 1 exactly when h is constant on $A_2$; for covering windows, exactly when window 1 is sealed.
- (e) **The inside of a sojourn is screened by its last state.** Let b ∈ $A_2$ and let F be an event that is determined by the future $(X_s)_{s>t}$ and has positive probability given $X_t=b$. The event "the world reaches $A_1$ before it returns to $A_2$" makes t the last time of a sojourn of window 2 with exit state b; for covering windows it is the event "the world leaves $A_2$ at the next step" *[after verification, U11: with a rest, leaving $A_2$ does not end the sojourn, because the world may return to $A_2$ before it visits $A_1$ (Definition 6); the first version named both events as if either ended a sojourn]*. Given $X_t=b$ and F, the past $(X_s)_{s<t}$ and the future $(X_s)_{s>t}$ are independent. What a window went through during a sojourn, and how long it stayed, reaches the other window, and everything after the sojourn, only through the state in which it left *[corrected after the reading of the English page: with a rest, the world can visit the rest during the sojourn]*.

*Proof.*
- (a) G 6.1: the law of the future of a sealed part depends only on its own state. X1 is computed in 5.2.
- (b) y′ = e is the image; part 2 is an autonomous chain, so (a) applies to it.
- (c) By Lemma 1.1, under $P_{(a,b,r)}$ the state $Y^1_k$ lies in $D_b$ surely, and the sets $D_b$ are pairwise disjoint; so the laws of $Y^1_k$ under $P_{(a,b,r)}$ and $P_{(a,b',r)}$ differ for b ≠ b′.
- (d) G Lemma 2.1 for the window $A_1$; b, b′ lie outside $A_1$. For covering windows, "h constant outside $A_1$" is sealing (G Def. 3).
- (e) By the Markov property, past and future are independent given $X_t=b$, and conditioning on a future event preserves this: for a past event G and a future event F′, $P(G\cap F'\mid X_t=b,F)=P(G\cap F'\cap F\mid X_t=b)/P(F\mid X_t=b)=P(G\mid X_t=b)\,P(F'\mid X_t=b,F)$, and with F′ the sure event, $P(G\mid X_t=b,F)=P(G\mid X_t=b)$. ∎

*Recomputed* (`checks/m3_privacy.py`): (a) no sealed part 1 without P2 in the 3800 worlds; (c) 60 + 0 + 6 lossless images at offsets 1 to 3, in all of them $\approx_1$ is the identity; (b) for the thermometer with ε = 1/10 the classes are {0}, {1} in one assignment of roles and {0, 1} in the other, with $W_k$ = 1, 0.531004, 0.319923 and 0, 0, 0. (d) is G Lemma 2.1, recomputed there. (e) (`checks/m4_windows.py`, part D): for all kernels with entries in {0, ½, 1} on 4 states, all windows $A_2$ and all states b from which the world can leave $A_2$, the pairs $(X_{t-2},X_{t-1})$ and $(X_{t+1},X_{t+2})$ are exactly independent given $X_t=b$ and $X_{t+1}\notin A_2$ (the end of a sojourn if the other window is the complement of $A_2$): 46,008 checks.

---

## 6. Windows: what two alternating parts hold of each other

$A_1,A_2$ are disjoint windows, $\Lambda^2_t$, $\hat K$, $\hat h^{(2)}$, T, sojourns and exit states are as in Definition 6. Everything in this section is under the actual, stationary dynamics unless interventions are named. While one window is being visited, the other has no present state; what a window can hold of the other is therefore the other's last visit (6.1, 6.2), its whole last sojourn (6.3) or its next visit. For the next visit nothing new is to be said: at a visit a window has the full present, so its image of everything to come is sufficient (C 2.4(a)); its image of the other's next visit is determining exactly when the hitting distribution $h_a$ on the other window is a point mass.

### Theorem 6.1 (the last visit of the other, by time reversal)
*Status:* proved; recomputed with an independent method. *Table:* "Windows: the last visit of the other via time reversal (6.1)", status "known in its core", source Mijatović and Vysotsky 2020. *Literature:* known in its core: Theorem 2.1 there says that the exit chain from the complement of a set into the set is dual to the entrance chain of the reversed chain; there a set and its complement, here two disjoint windows with a rest. The criterion (b) and (c), (d) were not found.

- (a) **Bayes image.** For a ∈ $A_1$ and b ∈ $A_2$, $P(\Lambda^2_t=b\mid X_t=a)=\hat h^{(2)}_a(b)$: the image that window 1 carries of the last visit of window 2 is the hitting distribution of $A_2$ for the time-reversed chain. Its loss is

  $$
  H(\Lambda^2\mid Z^1)=\sum_{a\in A_1}\pi_{A_1}(a)\,H\big(\hat h^{(2)}_a\big).
  $$

- (b) **Criterion.** The image is lossless if and only if every $\hat h^{(2)}_a$, a ∈ $A_1$, is a point mass, and this holds if and only if for every a ∈ $A_1$ there is exactly one state $\beta_1(a)\in A_2$ from which a can be reached by a path $b\to x_1\to\dots\to x_j\to a$ (j ≥ 0) in the support graph of K with no $x_i$ in $A_2$. All ways into a, traced back to the last state of $A_2$, start at the same state.
- (c) **The holder hears.** If the image is lossless and takes at least two values, window 1 is open.
- (d) **One way, news is possible.** Four states with $a_i\to b_1$ or $b_2$ with ½ each and $b_i\to a_i$: window 1 = {a₁, a₂} holds the last visit of window 2 = {b₁, b₂} losslessly, and that visit is a fresh fair coin at every round: the sequence of exit states carries news (Definition 7) *[wording after verification, F7]*. The image in the other direction loses 1 bit.

*Proof.*
- (a) Under π the reversed process $\hat X_s:=X_{t-s}$ is the stationary Markov chain with kernel $\hat K$ (known). Given $X_t=a$, the sequence $X_{t-1},X_{t-2},\dots$ is the $\hat K$-chain started in a, and $\Lambda^2_t$ is its first state in $A_2$. The formula for the loss averages over $X_t\sim\pi_{A_1}$.
- (b) $\hat K(x,y)>0$ exactly when K(y,x) > 0. So $\hat h^{(2)}_a(b)>0$ exactly when there is a $\hat K$-path from a to b whose intermediate states avoid $A_2$, that is, a K-path from b to a of the stated kind.
- (c) Suppose window 1 is sealed, with door ρ: $K(x,\cdot)|_{A_1}=K(x,A_1)\rho$ for all x ∉ $A_1$ (G 2.2), and let a₀ be a state with ρ(a₀) > 0. For any value b = β₁(a), take a path from b to a as in (b) and let $x_i$ be its first state in $A_1$; its predecessor on the path is outside $A_1$ and has $K(\cdot,A_1)>0$, hence also K(·, a₀) > 0. The path up to that predecessor, followed by the step to a₀, shows β₁(a₀) = b. So β₁ takes one value only.
- (d) β₁(a_i) = b_i, since $a_i$ is entered only from $b_i$. $b_i$ is entered from a₁ and a₂ with equal probability, and π is uniform, so $\hat h^{(1)}_{b_i}$ is uniform on {a₁, a₂}. ∎

*Recomputed* (`checks/m4_windows.py` → `checks/out_m4_windows.txt`).
- (a) was checked without time reversal: the chain $(X_t,L_t)$, with $L_t$ the last state of $A_2$ visited up to time t, is a Markov chain on at most n·|A₂| states; its stationary distribution on the recurrent class gives $P(X_t=a,\Lambda^2_t=b)$ directly. This equals $\pi(a)\hat h^{(2)}_a(b)$ exactly, for all a, b, in all 780 and 116,250 pairs of a kernel with entries in {0, ½, 1} on 3 and 4 states and an ordered pair of disjoint windows (12 and 50 window pairs per kernel), in 54,000 pairs on 5 states and in 54 constructed worlds with up to 9 states.
- (b) The supports of the $\hat h^{(2)}_a$ agree with the sets of sources found by a backward search in the support graph, in all pairs of parts A and B.
- On 4 states, window 1 holds the last visit of window 2 losslessly in 93,528 pairs, with at least two values in 1452, of which 1440 with h(K) > 0. (c): in none of these is window 1 sealed. (d): in 1260 pairs the image is lossless one way, with two values, and the exit states of the window that is held are not a deterministic sequence.
- Example (d) (part C): h(K) = 0.5 bit, loss 0 of 1 bit in one direction and 1 of 1 bit in the other.

### Theorem 6.2 (two windows that hold each other's last visit)
*Status:* proved; recomputed; (e) made more precise after verification (U1). *Table:* not listed. This is the finding of the earlier verifier, "two windows can hold each other's last visit losslessly even with randomness", made precise: (e) is that finding, (c) is its limit. *Literature:* not found in this form. The check searched the neighbouring field, aggregated Markov chains of ion channels (Colquhoun and Hawkes 1987), where durations and correlations of successive sojourns are measured, not lossless determination; it notes that this search read abstracts only and that the degenerate case might occur in work on Markov renewal processes that it did not read.

Suppose both images are lossless, with $\beta_1:A_1\to A_2$ and $\beta_2:A_2\to A_1$ as in 6.1(b). Then:

- (a) **Classes.** $\beta_1(A_1)=E_2$ and $\beta_2(A_2)=E_1$. The classes $A_1^b:=\beta_1^{-1}(b)$, b ∈ $E_2$, partition $A_1$; a trace step inside $A_1$ never leaves its class, and a trace step from b ∈ $A_2$ into $A_1$ lands in $A_1^b$. Likewise for $A_2$.
- (b) **One exit per class.** Every class contains exactly one exit state, and $|E_1|=|E_2|=:p$.
- (c) **The handover is a deterministic cycle.** There are bijections $\varepsilon_1:E_2\to E_1$ and $\varepsilon_2:E_1\to E_2$ such that a sojourn of window 1 that follows the exit state b of window 2 ends in $\varepsilon_1(b)$, and one of window 2 that follows a ends in $\varepsilon_2(a)$, surely. $\varepsilon_2\circ\varepsilon_1$ is a cyclic permutation of $E_2$: the exit states are passed around one cycle of length 2p. Consequently, at every visit of window 1, the last visit of window 2 is a function of window 1's own previous exit state ξ: $\Lambda^2_t=\varepsilon_2(\xi)$. Each image takes exactly p values, at most log₂ p bit.
- (d) **Under intervention.** The hitting distributions $h_b$ on $A_1$, b ∈ $A_2$, are constant on each class of $A_2$ and have disjoint supports for different classes. After $do(X=b)$, the first visit of window 1 determines the class of b; differences inside a class are never separated by window 1 (5.4(d)).
- (e) **This is possible with randomness, in aperiodic worlds, with random traces.** Let $a_1\to b_1\to a_2\to b_2\to a_1$ be a cycle on four states in which each state x stays where it is with probability $s_x\in[0,1)$ and moves on with $1-s_x$. With $A_1=\lbrace a_1,a_2\rbrace$ and $A_2=\lbrace b_1,b_2\rbrace$, both images are lossless with two values each, for all $s_x$: β₁(a₂) = b₁, β₁(a₁) = b₂, β₂(b₁) = a₁, β₂(b₂) = a₂. If some $s_x>0$, the world is aperiodic and $h(K)=\sum_x\pi(x)h(s_x)>0$. These are all examples on four states in which each image takes at least two values, and there is none on three states. One lazy state suffices: if $a_1$ stays with probability s and the other $s_x$ are 0, then $\pi(a_1)=1/(4-3s)$ and $h(K)=h(s)/(4-3s)$; for s = ½ this is π = (2/5, 1/5, 1/5, 1/5) and h(K) = 0.4 bit, and it tends to 0 with s. *[After verification, U1: the first version called this "the smallest randomness" and did not say "at least two values". Without that requirement the statement is empty: for the two states a → a or b (½ each), b → a and the windows {a}, {b}, both images are constant, hence lossless, and h(K) = 2/3 bit.]*

*Proof.* A path in the sense of 6.1(b), with the states of the rest deleted, is a path of the trace kernel T of the form $b\to a_1\to\dots\to a_i=a$ with all $a_j\in A_1$, and conversely. T is irreducible on $A_1\cup A_2$.
- (a) *Claim 1:* if T(a′,a) > 0 with a, a′ ∈ $A_1$, then β₁(a) = β₁(a′): extend a path from β₁(a′) to a′ by the step to a and use uniqueness. *Claim 2:* if T(b,a) > 0 with b ∈ $A_2$, a ∈ $A_1$, then β₁(a) = b. By Claim 2, every b ∈ $E_2$ is a value of β₁. Conversely a path from β₁(a) to a starts with a step from β₁(a) into $A_1$, so β₁(a) ∈ $E_2$.
- (b) Let b ∈ $E_2$. The class $A_1^b$ is nonempty and closed under trace steps inside $A_1$ (Claim 1). By irreducibility the trace chain started in the class reaches $A_2$; the last state before that lies in the class and is an exit state. So every class contains at least one exit state, and $|E_1|\ge|E_2|$. By symmetry $|E_2|\ge|E_1|$. Since the $|E_2|$ classes partition $A_1\supseteq E_1$ and each contains at least one of the $|E_1|=|E_2|$ exit states, each contains exactly one.
- (c) Let $\varepsilon_1(b)$ be the exit state in $A_1^b$. A sojourn of window 1 after the exit state b begins in $A_1^b$ (Claim 2), stays there (Claim 1) and ends in an exit state, hence in $\varepsilon_1(b)$. $\varepsilon_1$ is injective because the classes are disjoint, hence bijective by (b); likewise $\varepsilon_2$. From an exit at b, the sequence of exit states is $b,\varepsilon_1(b),\varepsilon_2\varepsilon_1(b),\dots$ surely. Every b′ ∈ $E_2$ occurs in it: the trace chain reaches b′ and then steps into $A_1$ with positive probability, which makes b′ an exit state of that run. So $\varepsilon_2\circ\varepsilon_1$ has a single orbit. At a visit of window 1 in the class $A_1^b$, b is the exit state of the sojourn of window 2 just before, which followed the exit state ξ of window 1; so $b=\varepsilon_2(\xi)$.
- (d) The hitting distributions on $A_1$ are the same for K and for T. The trace chain started at b′ in the class $A_2^a$ stays in the class until it leaves from $b^*=\varepsilon_2(a)$, and then enters $A_1$ with the law $T(b^*,\cdot)|_{A_1}/T(b^*,A_1)$, which is carried by $A_1^{b^*}$. So $h_{b'}$ is this law for every b′ of the class, and different classes have supports in different, disjoint classes of $A_1$.
- (e) $a_2$ is entered only from $b_1$ or from itself, so every path into $a_2$ from $A_2$ without an intermediate state of $A_2$ starts at $b_1$; likewise for the other three states. A self-loop makes K aperiodic; $h(K)=\sum_x\pi(x)H(K(x,\cdot))$. Conversely, if both images take at least two values, then p ≥ 2, so $|A_1|,|A_2|\ge2$: there is no example on three states, and on four states the windows are covering, all four states are exit states, and all classes are single points. By Claim 1 a state can then move inside its window only to itself, and by (c) it leaves to one fixed state; this is the lazy cycle. For the one lazy state, the stationary weights are proportional to the mean holding times 1/(1 − s), 1, 1, 1, so $\pi(a_1)=1/(4-3s)$, and $h(K)=\pi(a_1)\,h(s)$. ∎

*Recomputed* (`checks/m4_windows.py`).
- Part A, all kernels with entries in {0, ½, 1}: both images lossless in 654 of 780 pairs on 3 states (none with two values on a side) and in 74,460 of 116,250 on 4 states; 630 and 74,160 of these have h(K) > 0, and in all of them except the 180 pairs named next at least one of the two images is constant. With at least two values on each side: 192 pairs on 4 states, that is, 96 kernels with both orderings of the windows; they are the lazy cycles with $s_x\in\lbrace0,\tfrac12\rbrace$ (6 cyclic orders times 16 patterns). 180 of the 192 have h(K) > 0, and all 180 are aperiodic; the other 12 are the deterministic 4-cycles.
- (e) (`checks/m7_after_verification.py`, part 7): one lazy state with s = 1/10, 1/2, 7/10, 9/10 gives π(a₁) = 10/37, 2/5, 10/19, 10/13 and h(K) = 0.126756, 0.4, 0.463837, 0.360766 bit, equal to h(s)/(4 − 3s), with both images lossless; the two-state example has h(K) = 0.666667 bit.
- (a) to (d) hold in all mutually lossless pairs: 654 + 74,460 in part A; 107,600 on 5 states (1500 random sparse kernels, all 180 window pairs each) and 3850 on 6 states (600 kernels, covering pairs); 54 constructed worlds with handover cycles of 4 or 6 exit states, classes of 1 to 3 states, random moves inside the classes and random entry states. In every case the image values are the exit states, $|E_1|=|E_2|$, each class has one exit state and is closed, the exact handover kernel of exit states is deterministic and a single cycle, and the hitting laws are as in (d).
- With two values on each side and h(K) > 0: 198 pairs on 5 states (194 aperiodic), 72 on 6 states (70 aperiodic), all 54 constructed worlds.
- Examples (part C):

| World, windows {a₁, a₂, …}, {b₁, b₂} | π | h(K) | h(T_{A₁}), h(T_{A₂}) | loss of the two images | whole last sojourn of the other determined |
|---|---|---|---|---|---|
| deterministic 4-cycle | (¼, ¼, ¼, ¼) | 0 | 0, 0 | 0, 0 | both |
| one lazy state, $s_{a_1}=\tfrac12$ | (2/5, 1/5, 1/5, 1/5) | 0.4 | 0.666667, 0 | 0, 0 | window 1 only |
| every state lazy, $s_x=\tfrac12$ (the kernel of G 2.3, example 2) | (¼, ¼, ¼, ¼) | 1 | 1, 1 | 0, 0 | neither |
| five states: b₂ → a₁ or c, c → a₁ or c, a₁ → b₁ or c (½ each), b₁ → a₂ → b₂; window 1 = {a₁, c, a₂} | (¼, ⅜, ⅛, ⅛, ⅛) for (a₁, c, a₂, b₁, b₂) | 0.75 | 1, 0 | 0, 0 | window 1 only |
| five states: a₁ → a₁ or b₁ (½ each), b₁ → a₂ → c → b₂ → a₁; window 2 = {b₁, c, b₂} *[after verification, U2]* | (⅓, ⅙, ⅙, ⅙, ⅙) for (a₁, b₁, a₂, c, b₂) | 0.333333 | 0.666667, 0 | 0, 0 | window 1 only |

  In the first five-state world window 1 wanders at random between a₁ and c before it leaves from a₁; window 2 holds its last visit a₁ without loss and nothing of the wandering. Under intervention, $h_{b_2}=(\tfrac12,\tfrac12)$ on {a₁, c} and $h_{b_1}=\delta_{a_2}$: disjoint supports, as in (d). In the second five-state world (the verifier's example) the sojourns of window 2 have the lengths 1 (before a₂) and 2 (before a₁), so window 1 reads off how long window 2 stayed, while window 2 learns nothing of how long a₁ lasted: how much of a duration stays outside an image depends on what the exit state fixes.

### Theorem 6.3 (what two windows cannot hold of each other)
*Status:* proved; recomputed. *Table:* not listed. *Literature:* not found in this form ((b); (c) is C 2.4(c)).

- (a) **News.** If the exit state of some sojourn is not determined by the exit state of the other window before it, in particular if the sequence of exit states carries news (Definition 7), at least one of the two images of the last visit is lossy. Two windows hold each other's last visit without loss only if what they hand over is fixed in advance: each exit state is a function of the one before it *[wording after verification, F7]*.
- (b) **The whole last sojourn.** Let the windows be covering. If at every visit of window 1 its state determines the whole last sojourn of window 2, as a word of states including its length, and at every visit of window 2 its state determines the whole last sojourn of window 1, then K is a cyclic permutation: h(K) = 0. Conversely in a deterministic cycle both hold. In a covering world that generates randomness, at least one of the two windows loses something of the other's last sojourn, and by 6.2 that can be its duration alone.
- (c) **The own path.** A window reads the path since its own last visit off its state without loss if and only if h(K) = 0 (C 2.4(c)).
- (d) With a rest, (b) is false: in $a_1\to b_1\to a_2\to b_2\to r\to a_1$ with r staying with probability ½, both windows determine each other's whole last sojourn, and h(K) = 1/3 bit. The randomness is a waiting time in the rest, which belongs to no sojourn.

*Proof.*
- (a) Contrapositive of 6.2(c).
- (b) Call a time u an entry time if $X_u$ and $X_{u-1}$ lie in different windows. Let u be an entry time into $A_2$. By hypothesis $X_u$ determines the last sojourn of window 1, the states $X_{s'},\dots,X_{u-1}$ with the entry time s′ into $A_1$. $X_{s'}$ in turn determines the last sojourn of window 2 before s′, which ends at s′ − 1, and so on; since the windows are covering, every earlier time lies in one of these sojourns. So given $X_u=x$ and $X_{u-1}\in A_1$, the whole past is one fixed sequence $y_1,y_2,\dots$ almost surely. Under this conditioning the past is the $\hat K$-chain from x conditioned on a first step into $A_1$, and its law gives the path $y_1,\dots,y_n$ the probability $\frac{\hat K(x,y_1)}{\hat K(x,A_1)}\prod_{i=1}^{n-1}\hat K(y_i,y_{i+1})$. This is 1 for every n only if $\hat K(y_i,y_{i+1})=1$ for all i ≥ 1. The set $\lbrace y_i:i\ge1\rbrace$ is then closed under $\hat K$, hence all of Ω by irreducibility, and every state has a single successor under $\hat K$. So $\hat K$ is deterministic and irreducible, a cyclic permutation, and K is its inverse. Conversely, in a cycle every state determines the whole past.
- (c) C 2.4(c).
- (d) Every state of a window has a single predecessor, and r is not in a window. $\pi(r)=1/3$ and $H(K(r,\cdot))=1$ bit. ∎

*Recomputed* (`checks/m4_windows.py`): on all 390 and 32,550 ordered covering pairs on 3 and 4 states, both windows determine the other's whole last sojourn in 12 and 84 pairs, exactly the pairs whose kernel is a permutation; in 258 and 15,072 pairs exactly one of the two windows does, all with h(K) > 0, and in 120 and 17,394 neither *[corrected after verification, U7: the first version gave 129 and 7536, which counts only the pairs in which it is window 1]*. Among the 45,000 and 37,200 covering pairs of the random kernels on 5 and 6 states, none has it both ways (none of these kernels is a permutation). (d) is in part C: losses 0 and 0, h(K) = 0.333333 bit.

**Simultaneous and alternating parts side by side.**

| | two simultaneous parts (2.3) | two windows (6.2, 6.3) |
|---|---|---|
| what is held | the state of the other at an offset, with a nonzero round trip | the last visit of the other |
| mutually lossless forces | both are readings of one clock; the pair process is deterministic and periodic | the exit states are passed around one deterministic cycle |
| news in what is held (Definition 7) | none: both parts are functions of the phase | none: the exit states follow one deterministic cycle |
| new relative to the holder's own last state before it arrives | possible: in the twisted swap the next state of a part is independent of its present state | no: it is a function of the window's own previous exit state (6.2(c)) |
| the world | must be periodic; may be random only inside the cyclic classes | may be aperiodic and random: durations, paths inside a sojourn, entry states |
| what stays outside both images | the randomness inside the cyclic classes | whatever the exit state does not fix of the duration and of the inside of the other's sojourn |
| lossless image of everything the other did | — | forces h(K) = 0 for covering windows |
| both must hear | yes, if the partitions differ | yes, if the images take two values |

*[The rows on news and on what stays outside, and the following paragraph, were corrected after verification: F7, U2, U4.]* In handover time, counted in exchanges instead of world steps, two mutually lossless windows are a special case of what two mutually lossless simultaneous parts are in world time (2.3): the pair of latest exit states reads a clock of length 2p, on which one component changes per handover, by a fixed rule. For p ≥ 2 it runs through 2p of the p² pairs of exit states, so the two components are free only for p = 2. In the lazy 4-cycle it runs through (a₁,b₂) → (a₁,b₁) → (a₂,b₁) → (a₂,b₂), the twisted swap played in turns; the de Bruijn worlds with q ≥ 3 do not arise in this way. What the windows gain over simultaneous parts is that handover time is not world time: the world may take a random number of steps between two handovers.

---

## 7. More than two parts

### Theorem 7.1 (N parts that all hold each other)
*Status:* proved (from 2.3); recomputed. *Table:* not listed. *Literature:* not found in this form; it follows from 2.3, so what is said there about the known core applies. For closed worlds, the reading as one periodic sequence at N positions is the subject of Cooper and Graham (2004).

Let $\sigma_1,\dots,\sigma_N$ be factors, N ≥ 2, such that for every ordered pair i ≠ j there is an offset $k_{ij}\in\mathbb Z$ with $L^{i\leftarrow j}_{k_{ij}}=0$, and let $k_{ij}+k_{ji}\ne0$ for at least one pair. Then:
- (a) **One clock for all.** All $\Sigma_i$ have the same size, and there are a clock C of length P | d and maps $u_i$ with $Y^i_t=u_i(C(X_t))$ for every i, where $u_j(c)=f_{ij}(u_i(c+k_{ij}))$ with bijections $f_{ij}$. The joint process of all N parts is a function of $C(X_0)$; its entropy rate is 0.
- (b) **Positions.** Let p be the smallest j ≥ 1 for which $Y^1_{t+j}$ is a function of $Y^1_t$; p | P, and the same p belongs to every part. For each ordered pair, the offsets at which part i holds part j form one residue class modulo p. With $\theta_1:=0$ and $\theta_j:=k_{1j}$ for j ≥ 2,

  $$
  k_{ij}\equiv\theta_j-\theta_i\pmod p,\qquad\text{hence}\qquad k_{ij}+k_{ji}\equiv0,\quad k_{ij}+k_{jl}\equiv k_{il}\pmod p .
  $$

  The parts are readings of one periodic sequence at the positions $\theta_1,\dots,\theta_N$, which count modulo p.
- (c) Parts i and j have the same partition if and only if $\theta_i\equiv\theta_j$ (mod p). Pairwise free parts have pairwise different positions, so N of them need p ≥ N.

*Proof.*
- (a) Apply 2.3(d) to a pair (i₀, j₀) with nonzero round trip: $Y^{i_0}=u(C)$. For any other part l, the pair (i₀, l) is mutually lossless, so by 2.3(a) $Y^l_t=f(Y^{i_0}_{t+k})=f(u(C(X_t)+k))$ with a bijection f and $k=k_{i_0l}$.
- (b) As in 2.5(b), the set of all j ∈ ℤ for which $u_1(c+j)$ is a function of $u_1(c)$ is a subgroup pℤ that contains P. Since $u_j=f_{1j}\circ u_1(\cdot+k_{1j})$ with $f_{1j}$ bijective, the same holds for $u_j$. Part i holds part j at offset k exactly when $u_j(c)=f_{1j}(u_1(c+\theta_j))$ is a function of $u_i(c+k)=f_{1i}(u_1(c+k+\theta_i))$, that is, when $u_1(c')$ is a function of $u_1(c'+k+\theta_i-\theta_j)$, that is, since pℤ is closed under negation, when $k+\theta_i-\theta_j\in p\mathbb Z$.
- (c) By (a) and 3.1, equal partitions mean that part i holds part j at offset 0, that is, $\theta_j-\theta_i\equiv0$. Free parts do not determine each other at offset 0 (3.1(c)). ∎

### Theorem 7.2 (de Bruijn worlds: every part holds every other, each at its own offset)
*Status:* construction known (de Bruijn sequences; the existence proof by Euler circuits is repeated briefly); the statement about images proved; recomputed. *Table:* "Each of N parts holds each with its own offset (7.2)", status "construction known, reading not found", source de Bruijn 1946. A second row, without a number, compares with Wolpert 2008, Theorems 1 and 3 ("no two inference devices infer each other") and records "no contradiction, a different and stronger notion"; I have not checked that comparison. *Literature:* the construction is known, the reading as images was not found. de Bruijn (1946) treats two letters only; for q letters, and for index sets other than {1, …, N}, the source is Cooper and Graham (2004), who call the existence for consecutive positions classical and who must be cited here. On Wolpert, the literature check read Theorems 1 and 3 and confirms "no contradiction": there a device must answer every yes-no question about the other's answer correctly by its choice of setup. It advises "a different notion" in place of "a stronger notion", since it found no proved comparison of strength.

For every q ≥ 2 and N ≥ 2 there is an irreducible world on Ω = Σ^N, |Σ| = q, in product form without a rest, in which

$$
Y^i_{t+(j-i)}=Y^j_t\qquad\text{for all }i,j\in\lbrace1,\dots,N\rbrace\text{ and all }t .
$$

Every part holds every other part without loss: part j at the offset $k_{ij}=j-i$ if i < j, and at $k_{ij}=q^N-(i-j)$ if i > j. Under π the N parts are independent and uniformly distributed, every self-share is 0, and by Lemma 1.1 all these images are lossless under intervention as well.

*Proof.* A de Bruijn sequence of order N over Σ is a cyclic sequence $(s_t)_{t\in\mathbb Z_{q^N}}$ in which every word of length N occurs exactly once as $(s_t,\dots,s_{t+N-1})$. It exists: take the directed graph with the words of length N − 1 as vertices and, for every word w of length N, an edge from its first N − 1 letters to its last N − 1 letters. Every vertex has q incoming and q outgoing edges, and the graph is strongly connected (shift in the letters of the target one by one), so it has an Euler circuit (known); the circuit lists every word of length N once, consecutive words overlapping in N − 1 letters. Let K move the world state $(s_t,\dots,s_{t+N-1})$ to $(s_{t+1},\dots,s_{t+N})$. This is a cyclic permutation of Σ^N, so K is irreducible and π uniform. Part i shows $Y^i_t=s_{t+i-1}$, hence $Y^i_{t+(j-i)}=s_{t+j-1}=Y^j_t$, and adding the period $q^N$ to a negative offset changes nothing. Under the uniform distribution on Σ^N the coordinates are independent and uniform. $(Y^i_t,Y^i_{t+1})=(s_{t+i-1},s_{t+i})$ takes every pair of letters equally often, so $I(Y^i_{t+1};Y^i_t)=0$. ∎

*Recomputed* (`checks/m5_n_parts.py`, part B): for (q, N) = (2,2), (2,3), (2,4), (2,5), (3,2), (3,3), (4,2), with sequences generated by the standard Lyndon-word algorithm (for example 00010111 and 001021122): the world is irreducible with uniform π, part i holds part j at the offset (j − i) mod $q^N$ for all pairs, the self-shares are 0, and the smallest lag at which a part determines itself is $q^N$, except for (2,2), where the sequence 0011 is the twisted swap and the lag is 2.

### Theorem 7.3 (round trip in a closed N-part world)
*Status:* bound proved; recomputed. Whether it is attained for N ≥ 3 was open in the first version; it is, for all (q, N) except three bits (7.4, 7.5). *Table:* not listed. *Literature:* the bound was not found; the worlds are the I-cycles with |I| = N of Cooper and Graham (2004), for which, according to the check, existence is settled there only in part when |I| > 2.

Let Ω = Σ₁ × … × Σ_N in product form without a rest, and let the hypotheses of 7.1 hold. Then all $|\Sigma_i|$ are equal to some q, K is a cyclic permutation of the $q^N$ world states, and

$$
p\;\ge\;q^{N-1}=|\Omega|/q .
$$

Every positive round trip $k_{ij}+k_{ji}$ is a multiple of p, hence at least $q^{N-1}$. By 7.1(b) the round trips of each pair i ≠ j are exactly the multiples of p. So the smallest positive one is p for every pair, also if only offsets $k_{ij},k_{ji}\ge0$ are admitted. That the bound is attained means $p=q^{N-1}$.

*Proof.* By 7.1(a), $X_t=(u_1(C_t),\dots,u_N(C_t))=:Q(C_t)$; as in 2.5(a), Q is a bijection from $\mathbb Z_P$ onto Ω, $P=q^N$, and K is cyclic. Let φ be the permutation with $u_1(c+p)=\varphi(u_1(c))$; then $u_j(c+p)=f_{1j}\varphi f_{1j}^{-1}(u_j(c))$, and Q carries the shift by p to the product of these permutations. For a ∈ Σ₁, the orbit of $(a,f_{12}(a),\dots,f_{1N}(a))$ under this product is $\lbrace(\varphi^i(a),f_{12}\varphi^i(a),\dots)\rbrace$, with at most q elements; the orbit of its preimage under the shift by p has $q^N/p$ elements. So $q^N/p\le q$. The round trips lie in pℤ by 7.1(b). ∎

*Recomputed* (`checks/m5_n_parts.py`, part C): of the 5040 cyclic orders of {0,1}³, 288 have all three pairs mutually lossless; in all of them p = 8 and the smallest positive round trip is 8, so the bound $q^{N-1}=4$ is not attained there; the relations of 7.1(b) hold in all 288. In 2256 further orders exactly one pair of bits is mutually lossless, with the third bit as a rest: with smallest positive round trip 2 in 48 (the twisted swap, the third bit telling the two laps of the 8-cycle apart), 4 in 192 and 8 in 2016. With a rest, round trips other than those of 2.5 occur; they are at least q by 2.6 *[after verification, E1]*.

### Theorem 7.4 (the bound of 7.3 is attained; a necessary condition)
*Status:* added after verification. (a) is from the verifier (E2) and, independently, from the literature check, where it appears as an own computation beside 7.3 and not as a literature finding; the witnesses are recomputed here, and the case (2, 5) is added. (b) is the argument that the literature check gives for the failure of three bits, written out and checked here; the check asks for exactly this independent check. Since re-read by the verifier and found correct (report, section 7). It settles open point 6 of the first version; the general answer is 7.5. *Table:* not listed.

In the setting of 7.3 (closed world of N parts with q states each, all pairs mutually lossless, positions $\theta_1=0,\theta_2,\dots,\theta_N$ as in 7.1(b), p the smallest self-determining lag):
- (a) **Attained.** $p=q^{N-1}$ occurs for (q, N) = (3, 3), (4, 3), (5, 3), (6, 3), (2, 4) and (2, 5). For instance, the sequence 000001020 111112101 222220212 on ℤ₂₇, read at the positions 0, 3, 6, is a closed world of three parts with three states each in which every part holds every other and every smallest positive round trip is 9; the sequence 0000010011111011 on ℤ₁₆ at the positions 0, 2, 4, 6 gives four bits, where it is 8; the sequence 00000001001110001111111011000111 on ℤ₃₂ at the positions 0, 2, 4, 6, 8 gives five bits, where it is 16.
- (b) **Necessary.** If $p=q^{N-1}$ and N ≥ 3, then all positions are congruent modulo q, and therefore $q^{N-2}\ge N$. For N = 2 the same argument gives $\theta_2\equiv q(q-1)/2$ (mod q), which is the necessity part of 2.5(c) again.
- (c) Three bits do not attain the bound (q = 2, N = 3: $q^{N-2}=2<3$), in accordance with the count in 7.3. This is the only pair (q, N) with N ≥ 3 that (b) excludes.

*Proof.*
- (b) Let $p=q^{N-1}$. In the proof of 7.3, the orbit of $(a,f_{12}(a),\dots,f_{1N}(a))$ then has exactly q elements for every a, so the permutation φ with $u_1(c+p)=\varphi(u_1(c))$ is a single q-cycle. Name the states of part 1 by ℤ_q along φ, and the states of part j by $f_{1j}$. Then all parts read one sequence $\chi:\mathbb Z_{q^N}\to\mathbb Z_q$ with χ(c + p) = χ(c) + 1, namely $u_j(c)=\chi(c+\theta_j)$, and $Q(c)=(\chi(c+\theta_j))_{j=1,\dots,N}$ is a bijection from $\mathbb Z_{q^N}$ onto $\mathbb Z_q^N$ with Q(c + p) = Q(c) + (1, …, 1). For an integer θ put

  $$
  S(\theta):=\sum_{c=0}^{p-1}\big[\chi(c+\theta)-\chi(c)\big]\in\mathbb Z_q .
  $$

  S(0) = 0, and $S(\theta+1)-S(\theta)=\sum_{c=0}^{p-1}[\chi(c+\theta+1)-\chi(c+\theta)]=\chi(\theta+p)-\chi(\theta)=1$; so S(θ) ≡ θ (mod q). On the other hand, Q carries the shift by p to the diagonal shift x ↦ x + (1, …, 1) of $\mathbb Z_q^N$, so the points Q(c), 0 ≤ c < p, are one from each orbit of the diagonal shift. The difference $x_j-x_1$ is constant on these orbits, and each value δ ∈ ℤ_q is taken on $q^{N-1}$ points, that is, on $q^{N-2}$ orbits. Hence

  $$
  S(\theta_j)=q^{N-2}\sum_{\delta\in\mathbb Z_q}\delta=q^{N-2}\cdot\frac{q(q-1)}2\pmod q .
  $$

  For N ≥ 3 this is 0 modulo q: for odd q because (q − 1)/2 is an integer, for even q because $q^{N-2}\cdot(q/2)\cdot(q-1)$ contains the factor q. So $\theta_j\equiv0$ (mod q) for every j. The positions count modulo p and are pairwise different modulo p, because the parts of a product are pairwise free (7.1(c)); there are $p/q=q^{N-2}$ residues modulo p that are divisible by q; so $N\le q^{N-2}$. For N = 2, $S(\theta_2)=q(q-1)/2$ modulo q, which is 0 for odd q, impossible because $\theta_2\not\equiv0$ modulo p = q, and q/2 for even q.
- (a) Each witness is a finite check on a sequence χ with χ(c + p) = χ(c) + 1, $p=q^{N-1}$: the map $c\mapsto(\chi(c+\theta_j))_j$ is a bijection onto $\mathbb Z_q^N$. Then the shift, transported by this map, is a closed N-part world; each part holds each other at the offsets $\theta_j-\theta_i$ modulo p (7.1(b)); and the smallest self-determining lag divides p and is at least $q^{N-1}$ by 7.3, so it is p. The witnesses are listed in `checks/m7_after_verification.py`, part 10.
- (c) $q^{N-2}<N$ with q ≥ 2 and N ≥ 3 holds only for q = 2, N = 3: $2^{N-2}\ge N$ for N ≥ 4 and $3^{N-2}\ge N$ for N ≥ 3. ∎

*Recomputed* (`checks/m7_after_verification.py`, part 10).
- The verifier's witnesses for (3, 3), (2, 4), (4, 3), (5, 3), each built as a Markov chain and tested with the support criterion: the world map is a bijection, the chain irreducible, $p=q^{N-1}$ (9, 8, 16, 25), every part holds every other exactly at the offsets given by the position differences modulo p, and all smallest positive round trips equal p. For (6, 3) (216 states, positions 0, 6, 12): bijection and p = 36.
- Complete searches over all sequences χ in the normal form of (b) and all position sets: (2, 3): no solution. (2, 4): 64 sequences with χ(0) = 0 (128 in all), all at the positions (0, 2, 4, 6). (3, 3): 1458 with χ(0) = 0 (4374 in all), all at the positions (0, 3, 6). In both cases every position set that is not congruent modulo q has no solution, as (b) requires.
- (2, 5), positions restricted to even numbers as (b) allows: 10,240 pairs of a sequence with χ(0) = 0 and a position set (20,480 without the normalization), with 15 of the 35 position sets; the first one found is the witness in (a), checked as a Markov chain (bijection, irreducible, p = 16, every part holds every other, smallest positive round trips 16).

### Theorem 7.5 (for N ≥ 3 the bound of 7.3 is attained, except by three bits)
*Status:* added later on 24 December, after the verifier's re-check; proved and recomputed here; since followed line by line, and tested with separate programs, by two readers who had no part in writing it; no gap was found. One of them, the author of the literature supplement, had reached the theorem independently. It settles the first question of open point 6. *Table:* not listed. *Literature:* the supplement to the literature check did not find it for every (q, N) with N ≥ 3; for two letters and N ≥ 4 it is known in its core, under the name of self-dual sequences, and most steps of the proof are known. I read Cooper and Graham (2004) in the arXiv version for this addition: their Proposition 3 gives, for all q and N ≥ 3 (it is printed for N = 2 too, where two bits are an exception by their Theorem 1), a cycle at the positions 0, q, …, (N − 1)q by lifting a de Bruijn sequence once through the difference map, and they note that the lift cannot be repeated, because the lifted cycles do not have the sum 0. Step 2 below starts one order lower and does repeat it: if this sum is a unit modulo q, the second lift closes only after q rounds, and that gives the lag $q^{N-1}$. The lag is not considered there.

Let N ≥ 3 and q ≥ 2, but not (q, N) = (2, 3). Then there is a closed world of N parts with q states each in which every part holds every other and $p=q^{N-1}$, with the parts at the positions 0, q, 2q, …, (N − 1)q. So the necessary condition $q^{N-2}\ge N$ of 7.4(b) is also sufficient.

*Proof.* Put $R:=q^{N-2}$, so that $q^{N-1}=qR$ and q | R. Sums of letters are taken in ℤ_q.
- *Step 1 (closed walks).* It is enough to find q closed walks $w_0,\dots,w_{q-1}$ in ℤ_q, $w_r=(w_r(s))_{s\in\mathbb Z_R}$, such that
  - (i) the $q^{N-1}$ words $(w_r(s),w_r(s+1),\dots,w_r(s+N-2))$ are pairwise different, and
  - (ii) $\sum_{s\in\mathbb Z_R}w_r(s)=1$ for every r.

  For 0 ≤ r < q and s ≥ 0 put $\chi(qs+r):=\sum_{0\le i<s}w_r(i)$. By (ii), $\chi(c+q^{N-1})=\chi(c)+1$, and with this rule χ is defined on ℤ and has the period $q^N$. Let c = qs + r. The tuple $(\chi(c),\chi(c+q),\dots,\chi(c+(N-1)q))$ determines its differences, which are the word in (i), hence r and s modulo R, that is, c modulo $q^{N-1}$. Since $\chi(c+iq^{N-1})=\chi(c)+i$, it then determines c modulo $q^N$. So the tuples run through all of $\mathbb Z_q^N$, and as in the proof of 7.4(a) this is a closed world with $p=q^{N-1}$ in which every part holds every other.
- *Step 2 (N ≥ 4, or q odd).* Let n := N − 2 and let z be a de Bruijn sequence of order n over ℤ_q; for n = 1 this is an arrangement of the q letters. It has the length $q^n=R$. Its letters add up to $q^{n-1}\cdot q(q-1)/2\equiv0$ (mod q), because n ≥ 2 or q is odd. So $y(s):=\sum_{0\le i<s}z(i)$ has the period R. Put $w_r(s):=y(s)+r$. The word in (i) consists of y(s) + r and, as differences, the letters z(s), …, z(s + n − 1); these determine s, and then r. For (ii),

  $$
  \sum_sw_r(s)=\sum_sy(s)=\sum_{i=0}^{R-1}(R-1-i)\,z(i)=-M(z),\qquad M(z):=\sum_{i=0}^{R-1}i\,z(i),
  $$

  because rR and the sum of the letters are 0 modulo q. If the *moment* M(z) is a unit modulo q, replace z by $-M(z)^{-1}z$; this is again a de Bruijn sequence, and (ii) holds. So we need a de Bruijn sequence whose moment is a unit.
  - *q = π prime.* Let $f=X^n-c_{n-1}X^{n-1}-\dots-c_0$ be a primitive polynomial over 𝔽_π, and let m(0) = … = m(n − 2) = 0, m(n − 1) = 1 and $m(s+n)=\sum_{i<n}c_i\,m(s+i)$. The sequence m has the period Q − 1 with $Q:=\pi^n$, and every word of length n except 0…0 occurs in it once per period (known). So z := (0, m(0), …, m(Q − 2)) is a de Bruijn sequence: the new 0 lengthens the run of n − 1 zeros. Put $W_i:=\sum_{s=0}^{Q-2}(s+1)\,m(s+i)$. Then M(z) = W₀. Shifting the summation index gives $W_{i+1}=W_i-m(i)$, because the letters of a period of m add up to 0 (n ≥ 2 or π odd) and Q ≡ 0 (mod π). So $W_0=\dots=W_{n-1}$ and $W_n=W_0-1$. The recurrence gives $W_n=\sum_ic_iW_i=(\sum_ic_i)W_0$. Together, f(1)·M(z) = 1, so M(z) is not 0.
  - *q = π^a.* Take such a sequence z of order an over ℤ_π, with letters 0, …, π − 1, and put $z'(s):=\sum_{j=0}^{a-1}\pi^j\,z(s+jn)$. The word z′(s), …, z′(s + n − 1) consists of the letters z(s), …, z(s + an − 1), so z′ is a de Bruijn sequence of order n over ℤ_q. And z′ ≡ z (mod π), so M(z′) ≡ M(z) ≢ 0 (mod π) is a unit modulo q.
  - *q = q₁q₂ with coprime factors.* Let z₁, z₂ be such sequences of order n for q₁, q₂, and let z(s) be the letter with z(s) ≡ z₁(s) (mod q₁) and z(s) ≡ z₂(s) (mod q₂). The word of length n at s determines s modulo $q_1^n$ and modulo $q_2^n$, so z is a de Bruijn sequence. Modulo q₁, M(z) is $q_2^nM(z_1)$, a unit; likewise modulo q₂.
- *Step 3 (N = 3, q = 2h).* Now R = q, and step 1 asks for q closed walks of length q in ℤ_q with letter sum 1 whose steps use every ordered pair (x, x′) once. Call (x mod 2, x′ − x) the *type* of a step; there are 2q types. It is enough to find two closed walks T, T′ of length q with letter sum 1 that together use every type once: the walks T + 2i and T′ + 2i, 0 ≤ i < h, have the letter sum 1 as well, because 2iq ≡ 0, and a pair (x, x′) determines the walk and the place by its type, and then i by x.
  - *h even.* Let T′ := (0, 3, 0, 5, …, 0, q − 3, 0, q − 1, 1, 1); for q = 4 this is (0, 3, 1, 1). From even letters it takes every odd step except 1 once; from odd letters every odd step except 1, and the steps 2 and 0, once. Its letter sum is (3 + 5 + … + (q − 1)) + 2 = h² + 1 ≡ 1. Let T start at 0, take the steps 2a, where a runs through 0, …, h − 1 in some order, and arrive at h(h − 1) ≡ h; take the step 1; take the steps 2b, where b runs through 2, …, h − 1 in some order, and arrive at h + 1 + h(h − 1) − 2 ≡ −1; and take the step 1 back to 0. It uses each of the remaining types once. Let A and B be the sums of all partial sums of the two orders, the empty one included. The letter sum of T is 2(A + B) + (h − 1)(h + 1) ≡ 2(A + B) − 1, so we need A + B ≡ 1 (mod h).
  - *h odd, h ≥ 3.* Let T′ go from 0 to every odd letter except 1 and back to 0 each time, and let it in addition stay for one step at 0 and for one step at h + 2, which is odd and lies between 3 and q − 1. From even letters it takes the step 0 and every odd step except 1 once; from odd letters the step 0 and every odd step except −1 once. Its letter sum is (h² − 1) + (h + 2) = h(h + 1) + 1 ≡ 1. Let T start at 0, take the steps 2a, where a runs through 1, …, h − 1 in some order, which lead back to 0, since h(h − 1) ≡ 0; take the step 1; take the steps 2b, where b runs through 1, …, h − 1 in some order, which lead back to 1; and take the step −1. It uses each of the remaining types once. With A and B as before, the letter sum of T is 2(A + B) + h, so we need A + B ≡ (1 − h)/2 (mod h).
  - *The orders.* If t and t + 1 are neighbours in an order, exchanging them raises one partial sum by 1 and changes no other. Start with the natural orders. The pairs (0, 1), (2, 3), …, (h − 2, h − 1) in the first and (2, 3), …, (h − 2, h − 1) in the second order for even h, and the pairs (1, 2), (3, 4), …, (h − 2, h − 1) in both orders for odd h, are h − 1 disjoint pairs. Exchanging 0, 1, …, h − 1 of them, A + B takes h consecutive values, hence every value modulo h. ∎

*Remark (the twisted rotation).* If every prime factor of N divides q, there are such worlds at the positions 0, g, …, (N − 1)g with $g=q^{N-1}/N$ that can be written down at once; they extend the twisted swap of 2.4 and the worlds of 2.5(c) to N parts. Let $\mathcal R(x_1,\dots,x_N):=(x_2,\dots,x_N,x_1+1)$ on $\mathbb Z_q^N$. All orbits of $\mathcal R$ have the length qN. For let $\mathcal R^m(x)=x$ with m ≥ 1, and put $X(j):=x_j$ for 1 ≤ j ≤ N and X(j + N) := X(j) + 1 for all j ∈ ℤ; then X(j + m) = X(j). The d ∈ ℤ for which X(j + d) − X(j) does not depend on j form a group; let d be its positive generator and v the difference that belongs to it. N lies in the group, so (N/d)v = 1 in ℤ_q, and N/d is a unit modulo q. Its prime factors divide q, so d = N, hence N | m, and m/N ≡ 0 (mod q). So $\mathcal R$ has g orbits of equal length, and there is a cyclic permutation K of $\mathbb Z_q^N$ with $K^g=\mathcal R$: choose one point $x^{(0)},\dots,x^{(g-1)}$ from each orbit, and let K lead from $\mathcal R^jx^{(i)}$ to $\mathcal R^jx^{(i+1)}$ for i < g − 1 and from $\mathcal R^jx^{(g-1)}$ to $\mathcal R^{j+1}x^{(0)}$. In the world K, part i holds after g steps the state that part i + 1 had, and part N the state of part 1 plus 1. So every part holds every other, at the positions 0, g, …, (N − 1)g, and after $Ng=q^{N-1}$ steps every state has grown by 1: $p=q^{N-1}$ by 7.3. For N = q = 2 this is the twisted swap.

*Recomputed* (`checks/m8_round_trips.py`, parts 4 to 7).
- Step 2, prime alphabets: for the 26 pairs (π, n) with π ≤ 13 and 3 ≤ $\pi^n$ ≤ 1100, all 412 recurrences of full period give a de Bruijn sequence with letter sum 0 and f(1)·M(z) = 1. Composite alphabets: the sequence of step 2 is a de Bruijn sequence with a unit as moment in all 69 cases with composite q ≤ 60 and $q^n$ ≤ 5000 (n = 1 only for odd q).
- Step 3 for every even q from 4 to 200: length, letter sums, types, and the effect of every exchange.
- The world of the theorem for all 98 pairs (q, N) ≠ (2, 3) with N ≥ 3 and $q^{N-1}$ ≤ 4096: the $q^N$ tuples are all different, and the smallest self-determining lag, found by trying all lags, is $q^{N-1}$. The output lists χ(0), …, χ(p − 1) for 15 of them, for instance 000012021 for (3, 3) and 0000020200332002 for (4, 3). Six of the worlds were also built as Markov chains and tested with the support criterion of Lemma 1.1.
- Remark: for the 43 pairs with q ≤ 12, 2 ≤ N ≤ 12 and $q^N$ ≤ 5000, all orbits of $\mathcal R$ have the length qN exactly when every prime factor of N divides q; in these 16 cases K is a closed world with $p=q^{N-1}$.

### Theorem 7.6 (closed worlds of N ≥ 3 parts: which lags occur)
*Status:* added later on 24 December, after the verifier's re-check; proved and recomputed here; since followed line by line, and tested with separate programs, by a reader who had no part in writing it; no gap was found. It settles the second question of open point 6. *Table:* not listed. *Literature:* the supplement to the literature check did not find it in this form; its search there was thin.

In the setting of 7.3 with N ≥ 3, let p be the smallest self-determining lag and φ the permutation with $u_1(c+p)=\varphi(u_1(c))$.
- (a) All cycles of φ have the same length $L=q^N/p$. So $p=e\,q^{N-1}$ with a divisor e of q and L = q/e, and all positions are congruent modulo L.
- (b) For every divisor e of q there is such a world with $p=e\,q^{N-1}$, except for e = 1 if (q, N) = (2, 3).

*Proof.*
- (a) In the proof of 7.3, the orbit of $(a,f_{12}(a),\dots,f_{1N}(a))$ has $q^N/p$ elements for every a, and it has as many as the φ-cycle of a. So all cycles have the length $L=q^N/p$, and L divides q. For the positions, number every cycle of φ along φ; this gives g₀: Σ₁ → ℤ_L with g₀(φ(a)) = g₀(a) + 1. Put χ := g₀∘u₁. As in 7.4(b), $S(\theta):=\sum_{c=0}^{p-1}[\chi(c+\theta)-\chi(c)]\equiv\theta$ (mod L). The difference $\chi(c+\theta_j)-\chi(c)$ is a function of the states of the parts 1 and j and does not change under the shift by p. Each value δ ∈ ℤ_L belongs to qe pairs of states of the two parts, hence to $qe\,q^{N-2}$ world states, that is, to $e^2q^{N-2}$ orbits of the shift by p. So $\theta_j\equiv e^2q^{N-2}\cdot L(L-1)/2$ (mod L). This is 0: for odd L because (L − 1)/2 is an integer, for even L because $q^{N-2}$ is even.
- (b) For e = 1 this is 7.5 and 7.4(c). For e = q it is 7.2: the parts 1 and 2 have there the positions 0 and 1, so L = 1 by (a). Let 1 < e < q and L := q/e. Write the states as pairs (κ, χ) ∈ ℤ_e × ℤ_L. We look for a sequence u = (κ, χ) with κ(c + p) = κ(c) and χ(c + p) = χ(c) + 1 for $p:=e\,q^{N-1}$ whose tuples at the positions 0, L, …, (N − 1)L are all different. Then p is the smallest self-determining lag: if this is $e_0q^{N-1}$, it divides p, so e₀ | e, and by (a) q/e₀ divides the position L = q/e; so e₀ = e. Put $R:=p/L=e^NL^{N-2}$; then L | R.
  - *N ≥ 4, or L odd, or e even.* There are κ: ℤ_R → ℤ_e and ε: ℤ_R → ℤ_L such that the words κ(s), …, κ(s + N − 1) and ε(s), …, ε(s + N − 3) together determine s, and $M(\varepsilon)=\sum_ss\,\varepsilon(s)$ is a unit modulo L. For a prime power q, let $e=\pi^a$, $L=\pi^b$, n := N − 2, and let z be the sequence of 7.5, step 2, of order bn + aN over ℤ_π (with several prime factors a or b may be 0; for π = 2 the order is at least 2, as 7.5 needs, because e is even or N ≥ 4); put $\varepsilon(s):=\sum_{j<b}\pi^jz(s+jn)$ and $\kappa(s):=\sum_{j<a}\pi^jz(s+bn+jN)$. The two words then consist of the letters z(s), …, z(s + bn + aN − 1), and if b ≥ 1, ε ≡ z (mod π). Coprime factors are combined as in 7.5. Every letter of ℤ_L occurs $e^NL^{N-3}$ times in ε, so the letters of ε add up to $e^NL^{N-3}\cdot L(L-1)/2\equiv0$ (mod L): L is odd, or e is even, or N ≥ 4. So $y(s):=\sum_{0\le i<s}\varepsilon(i)$ has the period R, and we may assume, as in 7.5, that its sum over a period is 1. For 0 ≤ r < L and s ≥ 0 put $u(Ls+r):=(\kappa(s),\sum_{0\le i<s}(y(i)+r))$. Then χ(c + p) = χ(c) + 1. The tuple at c = Ls + r determines the word of κ, the number y(s) + r and the word of ε, hence s modulo R and r, that is, c modulo p, and then by χ(c) also c modulo $q^N$.
  - *N = 3, L even, e odd.* Then e ≥ 3; E := e³ is odd and at least 27, and R = EL. Let κ₀ be a de Bruijn sequence of order 3 over ℤ_e and κ(Ls + r) := κ₀(s) for 0 ≤ r < L. Write s = s₀ + iE with 0 ≤ s₀ < E and i ∈ ℤ_L, and let the step χ(L(s + 1) + r) − χ(Ls + r) be $A_{s_0}(r,i)$, where $A_{s_0}(r,i)=i$ for even s₀ < E − 1, $A_{E-1}(r,i)=i+r$, $A_{s_0}(r,i)=r$ for odd s₀ ≥ 3, and $A_1(r,i)$ is r for even i, t − r for i = 1 and −r for odd i ≥ 3, with a t ∈ ℤ_L still to be chosen and any start values χ(r), 0 ≤ r < L. Two consecutive steps determine r and i: they are i and $A_{s_0}(r,i)$ in one order or the other, where $r\mapsto A_{s_0}(r,i)$ is a permutation for every i; or r and i + r; or, at the end of a round, i + r and i + 1. So the three states at c = Ls + r determine κ₀(s), κ₀(s + 1), κ₀(s + 2), hence s₀, then r and i, that is, c modulo p = LR, and with χ(c + p) = χ(c) + 1 also c modulo q³. This last equation holds if for every r the steps add up to 1 over a period: $A_1$ contributes t, the other odd s₀ contribute Lr = 0, and each of the (E + 1)/2 even s₀ contributes L(L − 1)/2. So t := 1 − (E + 1)/2 · L(L − 1)/2 does it. ∎

*Recomputed* (`checks/m8_round_trips.py`, part 8).
- (b) for all 81 triples (q, N, e) with N ≥ 3, 1 < e < q and $q^N$ ≤ 40,000, 15 of them with N = 3, L even and e odd: the tuples are all different, and the smallest self-determining lag is $e\,q^{N-1}$.
- (a) on all closed worlds of three and of four bits, enumerated without the theory: with three bits only p = 8 occurs, with four bits p = 8 and p = 16, and for p = 8 all positions are even.

---

## 8. Correlation without an image

### Theorem 8.1 (where the correlation of two parts can come from)
*Status:* proved; (c) is C 4.3 for two parts; recomputed; (d) added and the sentence in words corrected after verification (F1). *Table:* "Correlation only through a common source or common noise (8.1, 8.2)", status "known in its core, disputed as a general principle", sources Reichenbach 1956; Hitchcock and Rédei 2020. As worded, the row is too short in three ways: it needs the hypothesis that neither part hears the other (otherwise flow is a further way), it needs free parts (otherwise a common part is one, 8.2(d)), and with a rest it misses the way of (d). *Literature:* known in its core. **(b) is known:** Niemiro and Rajkowski (2023), Theorem 3.4, with an empty conditioning set, for a stationary chain with conditionally independent coordinates and a unique stationary distribution; their hypothesis is "ergodic", and the check did not settle whether periodic chains are included there. Without time: Steudel and Ay (2015): dependent observations in a directed acyclic graph have a common ancestor, where every node counts as its own ancestor, so that flow is included. (a) and (c), the versions with hulls and for a pair, were not found.

- (a) **Hulls.** Let $U_1,U_2$ be sealed factors with $\sigma_i=g_i\circ U_i$ ("hulls" of the two parts), free, and with product transition: $K(\omega,\lbrace U_1=u_1',U_2=u_2'\rbrace)=K(\omega,\lbrace U_1=u_1'\rbrace)\,K(\omega,\lbrace U_2=u_2'\rbrace)$ for all ω. Then under π the processes $(U_1(X_t))_t$ and $(U_2(X_t))_t$ are independent; in particular $I(Y^1_s;Y^2_t)=0$ for all s, t.
- (b) **Networks.** Let $\Omega=\prod_{v\in V}\Sigma_v$ with conditionally independent coordinates, $K(\omega,\omega')=\prod_vK_v(\omega_{{\rm pa}(v)};\omega'_v)$, and let An(v) be the set of v and all coordinates from which a directed path leads to v. If An(1) ∩ An(2) = ∅, the processes of the coordinates 1 and 2 are independent under π. So if two coordinates are correlated at any two times, there is a directed path from one to the other, or a third coordinate with directed paths to both.
- (c) **Pair.** In product form: if $I(Y^1_t;Y^2_t)>0$ under π, then part 1 is open, or part 2 is open, or there is common noise in the step: $K(\omega,\lbrace(a',b')\rbrace)\ne K(\omega,\lbrace a'\rbrace)K(\omega,\lbrace b'\rbrace)$ for some ω.
- (d) **With a rest: randomness shared between a part and the rest** *[added after verification, F1; the example is the verifier's]*. In product form with a rest, $I(Y^1_t;Y^2_t)>0$ is possible although no difference ever passes from either part to the other (P1 of 5.2 holds in both directions), part 2 hears nothing at all, and the step of the two parts is a product. Example on {0,1}³: in every step, b is set to 0, set to 1 or kept, with probability 1/3 each; r′ takes the value that was set, with error probability 1/10, and is a fair coin if b was kept; a′ = r. Then $I(Y^1_t;Y^2_t)=0.0229198$ bit and $I(Y^1_{t+1};Y^2_t)=0.216223$ bit. The randomness of one step is shared between part 2 and the rest, and part 1 hears the rest one step later.

**In words** *[corrected after verification, F1]*. Two parts are independent if their sealed hulls are free and move independently (a). The hull of a part is the smallest sealed factor that contains it (G 1.2): the part together with as much of what it hears, directly or through others, as its future depends on. So two parts are correlated only if their hulls are not free of each other or share randomness in one step. Hulls can fail to be free in several ways: one part hears the other and its hull then contains the other (thermometer), both hear a common source that both hulls contain, or the parts have a common part (8.2(d)). A flow alone does not make the parts correlated: in the one-time pad X4 of 5.2 the hulls (a, b ⊕ r) and b are free and move independently, and the parts are independent although part 1 hears part 2. The short list "flow, common source or common noise" is complete in two cases. In a world without a rest (c) it reads: one part hears the other, or their transitions share randomness in the same step. In a network of conditionally independent coordinates (b) it reads: there is a directed path between them, or a common ancestor. With a rest and shared randomness the list is not complete if "common noise" means noise shared by the two parts (d): the randomness may be shared between one part and something that the other hears. The first version stated the short list for all free parts; that was false.

*Proof.*
- (a) The factor $U=(U_1,U_2)$ is sealed with the lumped kernel $\bar K_1\otimes\bar K_2$ on $U_1(\Omega)\times U_2(\Omega)$, where $\bar K_i$ is the lumped kernel of $U_i$. Its lumped chain is irreducible on U(Ω), which is the full product because the hulls are free; so its stationary distribution, the image of π, is unique. The images $\pi_{U_i}$ of π are stationary for $\bar K_i$ (G 1.1, addendum), so $\pi_{U_1}\otimes\pi_{U_2}$ is stationary for $\bar K_1\otimes\bar K_2$ and therefore is the image of π. Under $P_\pi$ the process $U(X_t)$ is a Markov chain with product kernel and product initial law, that is, two independent chains.
- (b) $U_i:=\omega_{{\rm An}(i)}$ is sealed, because An(i) contains the parents of all its members and the coordinates move conditionally independently. The two are free, as disjoint sets of coordinates of a product, and have product transition. Apply (a).
- (c) If both parts are sealed and the step has no common noise, (a) applies with $U_i=\sigma_i$.
- (d) In the example the law of r′ is a fair coin whatever the state, by the symmetry of the two values that can be set, and the law of b′ depends on b alone. So the rest and part 2 are sealed, part 1 hears only the rest, and $K(\omega,\lbrace(a',b')\rbrace)=1[a'=r]\,K(\omega,\lbrace b'\rbrace)$ is a product. The sealed factor (a, r) contains part 1 and ignores b; the sealed factor b ignores a and r: this is P1 in both directions, hence P2 and P3 (5.2). The pair (b′, r′) is not independent given the state: from a state with b = 0, $P(b'=1,r'=1)=\tfrac13\cdot\tfrac9{10}=\tfrac3{10}$, while $P(b'=1)\,P(r'=1)=\tfrac13\cdot\tfrac12$. The hulls (a, r) and b are free, so by (a) the correlation can only come from their step, which is not a product. Since $b_t$ keeps its value with probability 1/3 and $a_{t+1}=r_t$, the correlation of $(b_t,r_t)$ becomes one of the two parts. The values are computed exactly in `checks/m7_after_verification.py`, part 1. ∎

*Recomputed* (`checks/m6_correlation.py` → `checks/out_m6_correlation.txt`).
- (c) All 2325 kernels with entries in {0, ½, 1} on {0,1}²: 1836 are correlated at equal times; in every one of them a part is open (part 1 in 1698, part 2 in 1698) or both are sealed with common noise (4). 2230 are correlated at some lag from 0 to 3; none of these has two sealed parts with product transition.
- (a) On the same 2325 kernels, regarded as kernels on 4 states: among all pairs of partitions, 18 pairs are sealed, free and have product transition; all are exactly independent at the lags 0 to 3.
- (b) 600 random networks on {0,1}⁴ with strictly positive transition probabilities: the ancestor sets of bits 1 and 2 are disjoint in 234, and none of these is correlated at a lag from 0 to 3 (exact test). They overlap in 366, of which 342 are correlated; 348 have a directed path between the two bits, 18 only a common ancestor (15 correlated).
- (d) (`checks/m7_after_verification.py`, part 1): the world is irreducible and aperiodic, h(K) = 1.66215 bit. $I(Y^1_{t+k};Y^2_t)$ for k = −3, …, 3: 3.13·10⁻⁵, 0.000281477, 0.00253461, 0.0229198, 0.216223, 0, 0 bit. Exact tests: no image in any state at the offsets 1 to 8, of part 2 in part 1, of part 1 in part 2 and of part 2 in the rest; part 2 and the rest are sealed, part 1 is not; the hull of part 1 is (a, r), the hull of part 2 is part 2, and each ignores the other part (P1 in both directions); the step of the two parts is a product, the step of (part 2, rest) is not; the hulls are free, and their step is not a product.
- The remark on X4 in the paragraph "in words" (`checks/m7_after_verification.py`, part 2): the hull of part 1 is (a, b ⊕ r), the hull of part 2 is part 2, the hulls are free and their step is a product, and $I(Y^1_{t+k};Y^2_t)=0$ for k = −3, …, 3, while $W_1=1$ bit.

### Theorem 8.2 (the sources of correlation, one at a time; screening off)
*Status:* (a), (c), (d) examples, recomputed; (b) proved, recomputed. *Table:* the row of 8.1; further rows without numbers: "Encrypted images in the additive automata", status "known", Shannon 1949 (here: X4 in 5.2); "Leibniz's clocks and windowless monads", status "motif only", Leibniz 1696 (here: (d)). *Literature:* known in its core. (b) with a given, independent start is Niemiro and Rajkowski (2023), Theorem 3.2; the stationary version that conditions on the whole two-sided path of the source was not found (the authors note that fewer independences hold under the stationary distribution than for an independent start, which does not contradict (b)). (c) is standard. (d) is the common random variable of Gács and Körner. On the encrypted images the check remarks that Shannon (1949) proves the condition for perfect secrecy, not its occurrence in automata.

- (a) **Each source alone suffices**, and each can make the correlation large:

| World | $I(Y^1_t;Y^2_t)$ | parts sealed | common noise | direct flows |
|---|---|---|---|---|
| flow: thermometer y′ = e, e′ = e ⊕ Bern(1/10) | 0.531004 | no, yes | no | 0.468996 from 2 to 1 |
| common source: r′ = r ⊕ Bern(1/10), a′ = r ⊕ Bern(1/100), b′ = r ⊕ Bern(1/100) | 0.859684 | no, no | no | 0, 0 |
| common noise: with 9/10 both parts are set to one fresh coin, else to two | 0.713603 | yes, yes | yes | 0, 0 |

- (b) **A pure source screens off.** Let $K\big((a,b,r),(a',b',r')\big)=K_1((a,r);a')\,K_2((b,r);b')\,K_R(r;r')$: the rest is autonomous, each part hears only itself and the rest, and there is no common noise. Then under π the processes $(Y^1_t)_{t\in\mathbb Z}$ and $(Y^2_t)_{t\in\mathbb Z}$ are conditionally independent given the whole path $(R_t)_{t\in\mathbb Z}$ of the source. In particular

  $$
  I\big(Y^1_t;Y^2_t\mid R_{t-T:t-1}\big)\;\longrightarrow\;0\qquad(T\to\infty),
  $$

  and for every t ≥ 1, exactly, $I\big(Y^1_{1:t};Y^2_{1:t}\mid R_{0:t},Y^1_0,Y^2_0\big)=0$.
- (c) **A rest that hears does not screen off.** With a′ = coin, b′ = coin, r′ = (a ⊕ b) ⊕ Bern(1/10), the parts are independent, and $I(Y^1_t;Y^2_t\mid R_{t+1})=0.531004$ bit: conditioning on a common effect creates dependence.
- (d) **Parts that are not free can share a part.** On the deterministic 12-cycle, c mod 4 and c mod 6 are two sealed, deterministic factors without any noise, source or flow, and $I=1$ bit: both contain c mod 2, and given it they are independent. Two clocks that agree without influence are, in this setting, two readings of one clock. Mutually lossless parts with a nonzero round trip are readings of one clock too (2.3(d)) *[N3]*; but if they are free they have no common part and may be independent at equal times (twisted swap: $I(Y^1_t;Y^2_t)=0$). Their correlation is then one at an offset, and it comes from flow: in product form they hear each other (5.4(c)) *[corrected after verification, U5; the first version said that mutually lossless parts are correlated through a common part]*.

*Proof of (b).*
- *Step 1.* For s ≤ t, the path $x_{s:t}$ has probability $\pi(x_s)\prod_{u=s}^{t-1}K_1((a_u,r_u);a_{u+1})K_2((b_u,r_u);b_{u+1})K_R(r_u;r_{u+1})$. Summing out part 2 from the end shows that (part 1, source) is a stationary Markov chain with kernel $K_1((a,r);a')K_R(r;r')$, and the source alone one with kernel $K_R$. Hence, given the path of the source, $Y^1$ is a Markov chain with the kernels $K_1((\cdot,R_u);\cdot)$, and the conditional law $\mu^1_s$ of $Y^1_s$ given the whole path depends only on $(R_u)_{u<s}$: the factor of the path probability that contains $a_s$ and the earlier states involves only $r_u$ with u < s, and the later factors $K_R$ do not involve part 1. The same holds for part 2 with $\mu^2_s$.
- *Step 2.* Let $\tilde Y^2$ be a copy of the process $Y^2$ that is conditionally independent of $Y^1$ given the path of the source. By Step 1, for s ≤ t,

  $$
  P\big(Y^1_{s:t}=a_{s:t},\ \tilde Y^2_{s:t}=b_{s:t},\ R_{s:t}=r_{s:t}\big)=E\big[\mu^1_s(a_s)\mu^2_s(b_s);\ R_{s:t}=r_{s:t}\big]\prod_{u=s}^{t-1}K_1((a_u,r_u);a_{u+1})K_2((b_u,r_u);b_{u+1}).
  $$

  $\mu^1_s\mu^2_s$ is a function of $(R_u)_{u<s}$, and the source is a Markov chain, so the expectation equals $\pi'(a_s,b_s,r_s)\prod_uK_R(r_u;r_{u+1})$ with $\pi'(a,b,r):=E[\mu^1_s(a)\mu^2_s(b);R_s=r]$, which does not depend on s by stationarity. So $(Y^1,\tilde Y^2,R)$ is a Markov chain with kernel K and one-time law π′ at every time; hence π′K = π′, and π′ = π because the stationary distribution of K is unique.
- *Step 3.* Therefore $(Y^1,\tilde Y^2,R)$ has the same law as $(Y^1,Y^2,R)$. In the first, the two part processes are conditionally independent given the source by construction; so they are in the second. The limit follows by martingale convergence of the conditional laws as T → ∞, since $(Y^1_t,Y^2_t)$ is independent of $(R_u)_{u\ge t}$ given $(R_u)_{u<t}$ (Step 1). The exact identity is the product form of the path probability in Step 1: given $(a_0,b_0)$ and $r_{0:t}$, the factors $K_R$ cancel and the rest is a product of a function of $a_{1:t}$ and a function of $b_{1:t}$. ∎

*Recomputed* (`checks/m6_correlation.py`, parts C and D).
- Two noisy thermometers of one source (r′ = r ⊕ Bern(¼), a′ = r ⊕ Bern(¼), b′ = r ⊕ Bern(¼)): $I(Y^1_t;Y^2_t)=0.045566$ bit; given $R_{t-1}$ it is exactly zero, as it must be for parts without memory.
- Lazy copiers (r′ = r ⊕ Bern(¼); a′ = r with probability ½, else a; b′ = r with probability ¼, else b): $I(Y^1_t;Y^2_t\mid R_{t-T:t-1})$ for T = 0 to 10 is 0.110712, 0.0208811, 0.00502261, 0.00125658, 0.000324616, 8.59·10⁻⁵, 2.31·10⁻⁵, 6.31·10⁻⁶, 1.74·10⁻⁶, 4.81·10⁻⁷, 1.34·10⁻⁷ bit, computed exactly from the joint law with the history of the source.
- In four worlds of the form of (b), the exact identity holds for t = 3 (exact independence test).
- (c) and (d) as stated; in the common-source world of the table, $I(Y^1_t;Y^2_t\mid R_t)=0.367628$: the present state of the source alone does not screen off, its history does.

*Remark.* Common noise is not always a hidden common source. The PR kernel of G 5.3 correlates two sealed parts through shared randomness in the step, and by G 5.4 it is not a mixture of product kernels: the shared randomness cannot be replaced by a hidden variable that is drawn independently of the state and then used by each part on its own. This is known (G 5.4 and the sources there).

*Remark: the principle of the common cause in networks* *[after verification, L1; the first version claimed this "by 8.1(b) and 8.2(b)" without the step that is needed; statement and proof are the verifier's]*. The table records that the principle is disputed as a general principle. Within networks of conditionally independent coordinates it holds in this form: **if there is no directed path between the coordinates 1 and 2, then C := An(1) ∩ An(2) is autonomous, and the processes of the two coordinates are conditionally independent given the whole path of C; they are independent if C is empty.**

*Proof.* A parent of a common ancestor is a common ancestor, so C contains the parents of all its members and moves by itself; 1, 2 ∉ C because there is no directed path between them. The coordinates of $V_1:={\rm An}(1)\setminus C$ have their parents in An(1) = V₁ ∪ C, those of $V_2:={\rm An}(2)\setminus C$ in V₂ ∪ C, and V₁ and V₂ are disjoint. The factor An(1) ∪ An(2) is sealed; its lumped chain is irreducible on the full product of its coordinates and has the kernel $K_1((v_1,c);v_1')\,K_2((v_2,c);v_2')\,K_C(c;c')$. Apply 8.2(b) to this chain, with the parts V₁ and V₂ and the source C; the coordinates 1 and 2 are functions of V₁ and V₂. If C is empty, this is 8.1(b). ∎

The screening is by the path of the common ancestors, not by their present state. And it is the common ancestors that screen off, not the rest as a whole: a rest that hears the two parts does not (c). *Recomputed* (`checks/m7_after_verification.py`, part 6): 40 random networks on {0,1}⁴ with strictly positive transition probabilities, no directed path between the coordinates 1 and 2 and a nonempty C. In all of them C is closed under parents and $I(V_{1,1:2};V_{2,1:2}\mid C_{0:2},V_{1,0},V_{2,0})=0$ exactly. V₁ and V₂ are correlated at equal times in 23 of them, and in all 23 they remain correlated given the present state of C.

---

## 9. Check scripts (`checks/`)

| Script | Output | checks | Run time |
|---|---|---|---|
| `checks/mk.py` | – | unchanged copy of the verifier's tools of the self-image study: exact linear algebra, stationary distribution, entropies, exact independence and function tests, enumeration of kernels and partitions, windows | – |
| `checks/wb.py` | – | period and phase, time reversal, support criterion of Lemma 1.1, joint laws with lags and along paths, bisimulation, product worlds, hitting distributions, the augmented chain for last visits | – |
| `checks/m1_state_images.py` | `checks/out_m1_state_images.txt` | 2.1 to 2.4, 3.1, 4.3(b); examples of section 2. After verification: Lemma 1.4, the count of images of news in 2.1(d), 2.2(b) and 4.3(b) for parts of equal size, 2.6 on Markov chains | 4 to 8 min |
| `checks/m2_bounds.py` | `checks/out_m2_bounds.txt` | 4.1 to 4.3; relay, two thermometers, block shift registers | about 1 min |
| `checks/m3_privacy.py` | `checks/out_m3_privacy.txt` | 5.1 to 5.4; X1 to X5 | about 2 min |
| `checks/m4_windows.py` | `checks/out_m4_windows.txt` | 6.1 to 6.3; examples of section 6; 5.4(e). After verification: the count in 6.3 corrected (U7), mutually lossless pairs with h(K) > 0, the example of U2 | about 1.5 min |
| `checks/m5_n_parts.py` | `checks/out_m5_n_parts.txt` | 2.5, 2.4 with a rest, 7.1 to 7.3 | about 10 s |
| `checks/m6_correlation.py` | `checks/out_m6_correlation.txt` | 8.1, 8.2 | about 30 s |
| `checks/m7_after_verification.py` | `checks/out_m7_after_verification.txt` | written after verification: every counterexample and witness of the verifier's report recomputed (F1 to F8, L1, U1, U2, E1 to E3), and the additions 2.1(e), 2.6, 2.7, 4.2(f), 5.2 (equivalence), 7.4, 8.1(d), 8.2 (networks) | about 20 s |
| `checks/m8_round_trips.py` | `checks/out_m8_round_trips.txt` | written later on 24 December: 2.8, 7.5, 7.6; every construction of the proofs step by step, and all closed worlds of a few small sizes | about 20 s |

The computations were run in the cloud container with `nice -n 10`, one process at a time, Python 3.13. Random families use fixed seeds (`random.Random(…)` in each script), so the counts are reproducible with the same Python version. The outputs in `checks/` are those of the study. After the verification, `m1` and `m4` were changed and run again and `m7` was written; `m2`, `m3`, `m5` and `m6` and their outputs are unchanged (the verifier re-ran `m2` to `m6` and obtained identical outputs). `m8` was written later on 24 December for 2.8, 7.5 and 7.6; it needs none of the other scripts except the tools in `wb.py`. The witness sequences of the verifier are embedded in `m7` as data; nothing is read from the verifier's folder. `checks/m7b_search_witnesses.py` (→ `checks/out_m7b_search_witnesses.txt`, about 5 s) is the seeded backtracking search that found the further witnesses of 2.7(c), (d); `m7` checks these sequences without it.

---

## 10. What this means for the strong thesis

Only as far as the theorems reach. The strong thesis says that there is one consciousness and that individual minds are its perspectives. The notes do not assume it; they ask what a dynamics alone says about perspectives. In this setting a perspective is a part of one process: a window in the form in which the thesis is stated (Hoffman's trace), a factor in the simultaneous form.

*This section was revised after the verification. The verifier found that its core follows from the theorems and that several sentences went further than they do: F1, F2, F5, F7, U1 to U4, U10, U11, U13. The points below say only what the theorems give; the changes are marked.*

1. **"I would have to listen to you" is a theorem, in both forms.** A simultaneous part that holds a lossless image of another part, other than of one of its own coarsenings, is open (2.1(c)); a window whose lossless image of the other's last visit takes two values is open (6.1(c)). How much must flow depends on the image measure *[F2]*: under π, the image with the rest held fixed is at most k times the inflow of the holder, k times the outflow of the part that is held and k times the inflow of every cut between them (4.2(b)); the image averaged over the rest is at most the directed information and k times the inflow of the holder, but not k times the outflow (4.2(a), (e)). Neither is bounded by the direct flow, because a third part can relay (4.2(c)). It takes time: no image at offset 0 follows an intervention (3.1(d)), and a complete image takes at least $H(Y^2\mid Y^1)$ divided by the inflow per step (4.3(a)). At a given ratio of what is to be learned to what the next state takes up, a higher self-share means a longer delay; a high self-share alone does not, as the thermometer with little noise shows *[F5]*. Under intervention a sealed perspective holds nothing of another that is free of it (5.4(a)) *[condition added after the reading of the English page]*; under observation it still holds its own coarsenings and can be correlated with what copies it, as the sealed source of the thermometer is with the thermometer *[U10]*. Sealed windows are independent for a fixed start (G 4.4).

2. **Two open parts can hold each other without loss, but with a nonzero round trip only if neither carries news** *[N3]*. For simultaneous parts, mutually lossless images with a nonzero round trip exist exactly between delayed, renamed copies that read one clock (2.3(d), (g)): two bits in a twisted swap (2.4), N parts on a de Bruijn cycle (7.2). Reading one clock is not enough: c mod 4 and c mod 6 on a 12-cycle read one clock and do not hold each other *[U13]*. What passes between such parts is fixed by each part's own past path (Lemma 1.4). Relative to a part's present state all of it can be new: in the twisted swap the self-share is 0 and the inflow 1 bit per step *[F7]*. The price is stated in the theorems: at the moment at which a part holds all of an equally large other, it holds of its own earlier state only what the other already shared (2.2(b), 2.3(b)); its self-share is at most $1-(1-I(Y^1;Y^2)/H)/k$ if the image arrives after k steps (4.3(b)); the round trip takes at least as many steps as a part has states, whatever else the world contains (2.6), and at least |Ω|/q steps if the world consists of the parts alone (7.3), a bound that can be attained for every N ≥ 3 and every q, except by three bits (7.5) *[last clause changed later on 24 December]*.

3. **Where the windows result changes the picture.** For simultaneous parts the mutually lossless case with a nonzero round trip requires a periodic world: a single state that may stay where it is rules it out (2.3(d), (e)) *[N3]*. It does not require a world without randomness; the randomness is confined to the cyclic classes (2.3(i)) *[U3]*. If the periodicity carried over to windows, the strong thesis would face the statement: perspectives of one process hold each other without loss only as readings of the clock of a periodic world. It does not carry over. Two windows can hold each other's last visit without loss in an aperiodic world that generates randomness; the smallest example in which each image takes at least two values is a cycle of four states with one lazy state (6.2(e)) *[U1]*. So the sentence "mutual lossless images need a periodic world" is false for the form in which the thesis is stated, and "they need a world without randomness" is false in both forms. What remains true is narrower, and it is about what passes between the perspectives, not about the world:
   - What they hand over is a deterministic cycle of exit states. At each visit, the other's last visit is a function of the perspective's own previous exit state (6.2(c)): each could have computed it when it left. No news crosses (Definition 7).
   - What stays outside both images is whatever the exit state does not fix of the duration and of the inside of the other's sojourn (5.4(e), 6.2(d)). This is where the randomness of the world can sit. It need not be the whole duration: in the last example of 6.2 one window reads off how long the other stayed *[U2]*.
   - If each is to hold the other's whole last sojourn, the covering world is a deterministic cycle again (6.3(b)) *[U11]*.
   - Both hear (6.1(c)).

   Counted in handovers instead of world steps, the windows case is a special case of 2.3: the pair of latest exit states reads a clock of length 2p (section 6, after the table) *[U4]*. The difference is that for windows the time between handovers is not fixed by the clock.

4. **News goes one way at a time** *[F7]*. A lossless image of a part that carries news exists in one direction, for simultaneous parts (thermometer, 2.1(d)) and for windows (6.1(d)). It cannot be returned: if part 1 holds part 2 without loss at an offset k ≥ 0 and part 2 holds part 1 at an offset l ≥ 0 with k + l ≥ 1, then both are functions of the phase and neither carries news (2.3(d), Lemma 1.4). Quantitatively, the two losses together are at least what either part has forgotten about itself over the round trip (2.3(h)). For windows this is 6.3(a), without a quantitative form so far. The sentence depends on what "news" is measured against. With news as in Definition 7, new against the part's whole own past, it is a theorem. With "not determined by the part's own previous state", the measure that the first version used in its count for 2.1, it is false: by that measure the twisted swap carries something new in both directions at every step.

5. **What of the other is private.** What never makes a difference for a perspective is private for it, and every image under intervention loses at least that (5.1, 5.3). No state of a perspective may hold an image of something that its trajectory still reveals (X3 in 5.2). For two windows that make up the whole world, the other is entirely private exactly when the perspective is sealed (5.4(d)): the privacy of the one is the deafness of the other. And whatever a window goes through during a sojourn reaches the other window only through the state in which it leaves (5.4(e)) *[corrected after the reading of the English page]*.

6. **Correlation is not access** *[F1, U10]*. Perspectives can be correlated without holding images of each other under intervention: through a common source, through randomness that their hulls share in a step, be it between the two or between one of them and something the other hears (8.1(d)), or as readings of one clock (8.1, 8.2). A pure common source screens them off from each other by its whole path, not by its present state (8.2(b)). For the thesis this separates two things that "being perspectives of one process" might be taken to give: correlation, which does not need that the two listen to each other, though a common source must be heard by both; and an image of the other, which does.

**What does not follow.**
- None of the theorems mentions experience; they neither support nor refute the strong thesis. They say which mutual relations between perspectives a finite Markov dynamics allows.
- Whether a deterministic exchange of exit states deserves to be called "knowing each other" is not decided here. The theorems say that it is all that mutual losslessness leaves two windows *[corrected after the reading of the English page]*.
- The whole has no environment and, in the draft of 11 December, no perspective; nothing here concerns its image of itself (C section 8).
- The numerical values of sections 4 and 5 depend on the reference. Independent of it, among references with full support, are $W_k=0$, losslessness and never-separation; $\bar W_k=0$ is not (X4) *[F4]*. The statements on windows are under the actual dynamics, except 5.4(d) and 6.2(d), which are about interventions *[U13]*.
- The points above were checked against the theorems by the verifier, for the first version and again for this one; the additions after verification (Lemma 1.4, 2.6, 2.7, 7.4 and the parts named in section 0) have since been re-read and found correct (report, section 7). Points 2 and 4 rest on Lemma 1.4.
- Everything is for finite irreducible chains. In infinite systems the counting and the periodicity arguments do not apply as they stand.

---

## 11. Open

1. **Windows, graded.** A counterpart of 2.3(h) for windows is missing: a lower bound on the sum of the two last-visit losses by the uncertainty of the handover. Tried: the proof of 2.3(h) does not transfer, because the two losses are averaged with the visit weights $\pi_{A_1}$ and $\pi_{A_2}$ while the handover of exit states has its own stationary weights; no inequality was found that survives this change of weights, and none was searched for by computation.
2. **Windows under intervention.** Only 6.2(d) is under intervention. A degree of "image of the other's last visit for S" under intervention is missing; an intervention overwrites the record that the environment carries (C 5.4), so the definition is not obvious. This continues the open point "windows under intervention" of the self-image note.
3. **More than two windows.** Handover among three or more windows is not treated.
4. **Round trip with a rest.** *Settled by the verifier (E1), now Theorem 2.6:* m ≥ q holds for free parts with any rest, with equality only for even q. The first version expected the opposite; that expectation was wrong. What remains open: which values of p occur for free parts beside a rest. For q = 3, p = 4 occurs, and by 2.6 p = 3 does not; on clocks of length up to 12 the values 4, 5, 6, 9, 10, 11, 12 occur (the verifier's count; 5, 9, 10 recomputed here up to length 10).
5. **Closed two-part worlds: which p.** *Answered for q = 9 by the verifier (E3), now Theorem 2.7:* both p = 27 and p = 81 occur. By 2.7(a), p = q·e with e a divisor of q, and by 2.7(d) the offset k is tied to e. e = 1 occurs exactly for even q (2.5(c)). For q = 4, 6, 8 and 9 every value that this leaves occurs (2.7(b), (c)); for q = 2 only p = 2 does. *Settled later on 24 December, now Theorem 2.8:* for every q ≥ 3 every divisor e > 1 of q occurs, and 2.8 names for each e exactly the offsets k at which it does.
6. **N ≥ 3 parts.** *Settled by the verifier (E2) and the literature check, now Theorem 7.4:* the bound $p\ge q^{N-1}$ of 7.3 is attained, for (3, 3), (4, 3), (5, 3), (6, 3), (2, 4), (2, 5); for three bits it is not, and 7.4(b) says why. *Settled later on 24 December, now Theorems 7.5 and 7.6:* it is attained for every (q, N) with N ≥ 3 other than (2, 3), so the necessary condition $q^{N-2}\ge N$ is sufficient; and the values of p that occur are $e\,q^{N-1}$ for all divisors e of q, with the same exception. Open: which sets of positions occur. If the bound is attained, all positions are congruent modulo q (7.4(b)), but not every such set occurs: for five bits 15 of the 35 do (7.4). For which positions there is any closed world of N ≥ 3 parts, whatever its lag, Cooper and Graham (2004) leave open too, except for computed lists for (2, 3), (2, 4), (2, 5) and (3, 3).
7. **Graded privacy.** The private share is defined by exact never-separation. A graded measure of "almost private", with its dependence on the reference, is missing; so is a statement on how the private share behaves under small changes of the kernel (never-separation is an algebraic exceptional set, as sealing is in G 7.2; not worked out).
8. **P2 without P1.** In the random families trace-private worlds without a sealed hull do not occur; X2 shows that they exist. How special they are is open.
9. **Reference** *[changed after verification, F3]*. e in 4.3 is the self-share under π; by C 4.4 it measures predictability from oneself. The non-stationary form of C 5.3 is now 4.2(f): under another reference the image is bounded by the sum of the one-step inflows along the evolving law. A delay bound with a self-share under a product reference was not derived from it. The automata report uses the self-share under u and under the product of the marginals as well; for these no delay bound is proved (section 1.5).
10. **Infinite systems, worlds without the Markov property, description length:** as in G and C, not treated *[corrected after the reading of the English page: parts need not be Markov chains, for instance the two bits of the twisted swap]*.
11. **Literature** *[rewritten after the literature check]*. I read no source, except, later on 24 December, Cooper and Graham (2004) in the arXiv version. The literature check of 24 December gives a verdict for every statement of the first version (section 0); it also states what it could not open and where its search was thin (aggregated chains and Markov renewal processes for 6.2 and 6.3, stochastic realization for 1.2, shift registers for 2.4, orthomorphisms and parity arguments for 2.5). Lemma 1.4, 2.1(e), 2.6, 2.7, 2.8, 4.2(f), 7.4, 7.5, 7.6 and 8.1(d) were written after it and have no verdict there. In particular the congruence 2.7(d) and the statements 2.6 and 7.4(b) are of the type of known parity arguments for cyclic groups and generalized de Bruijn cycles. They are not in Cooper and Graham (2004), who do not consider the lags of their cycles; whether they are elsewhere, and whether 2.8, 7.5 and 7.6 are, has not been checked here. *[Added later on 24 December: the supplement to the check has a verdict for each of them. The parity step of 2.6(b) is known; for two letters and N ≥ 4 the bound of 7.5 is known in its core; the congruences, 2.8 and 7.6 were not found.]*
12. **Search spaces** *[extended after verification]*. Exhaustive: kernels with entries in {0, ½, 1} on 3 and 4 states with all pairs of factors and all pairs of windows; deterministic cycles up to length 7; all cyclic worlds on {0,1}², {0,1,2}² and {0,1}³; the case p = q of 2.5 for q ≤ 6; for 2.6 all sequences with two letters on clocks up to length 14 and three letters up to length 10, and all sequences with self-determining lag p ≤ q for q ≤ 5 on clocks of any length; for 2.7 all closed two-part worlds with q = 2, 3 and those with q = 4, p = 8; for 7.4 all solutions for (2, 3), (2, 4), (3, 3) and, with even positions, (2, 5); for 2.8 all closed two-part worlds with q = 2, 3, 4; for 7.6 all closed worlds of three and of four bits. Everything else is random families and constructed examples, as stated at each theorem.
13. **Re-reading.** *Settled by the verifier's re-check (report, section 7):* everything labelled "added after verification", at first proved and recomputed by the author alone, has been re-read and found correct: Lemma 1.4 and Definition 7; 2.1(e); 2.6 and 2.7; 4.2(f) and the overview in 4.2; the one-way form of 4.3(b); the equivalence in 5.2; 7.4; 8.1(d) and the sentence in words of 8.1; the proof in the closing remark of 8.2; section 1.5. The proofs of 2.6, of the equivalence in 5.2 and of the remark in 8.2 are the verifier's, 7.4(b) is the literature check's; 2.7(a), (c), (d), 4.2(f), the paragraph in words of 8.1 and Lemma 1.4 were first written in this revision. Theorems 2.8, 7.5 and 7.6 and the sentences that refer to them, added later on 24 December, have since been followed line by line, and tested with separate programs, by a reader who had no part in writing them. No gap was found; missing hypotheses in sentences beside the theorems and half-steps left unsaid in the proofs have been added. The author of the literature supplement, who had reached 7.5 independently, has read its proof as well and tested it with a program of their own. No human has read these three theorems. None of this is a claim of novelty.

---

## Sources

I have read none of the sources below, except Cooper and Graham (2004), which I read later in the arXiv version for 2.8 and 7.5. Bibliographic data, and what each source is cited for, are taken from the literature check of 24 December ([`../literature.md`](../literature.md)), which states for every source how much of it was read, what could not be opened and which page numbers remain unconfirmed.

**Named by the table and the source list of the document of 16 December:**

- Ay, N., Polani, D. (2008). Information flows in causal networks. *Adv. Complex Syst.* 11(1), 17–41. doi:10.1142/S0219525908001465
- Breuer, T. (1995). The impossibility of accurate state self-measurements. *Philosophy of Science* 62(2), 197–214. doi:10.1086/289852
- de Bruijn, N. G. (1946). A combinatorial problem. *Nederl. Akad. Wetensch. Proc.* 49, 758–764. (Two letters only; volume and pages after the list of his publications at TU Eindhoven.)
- Derpich, M. S., Silva, E. I., Østergaard, J. (2013). Fundamental inequalities and identities involving mutual and directed informations in closed-loop systems. arXiv:1301.6427. (According to the check it does not bear on 2.3.)
- El Gamal, A., Cover, T. M. (1980). Multiple user information theory. *Proc. IEEE* 68(12), 1466–1483. doi:10.1109/PROC.1980.11897. (Not opened by the check; for the cut bound see El Gamal 1981, Xu and Raginsky 2017.)
- Goguen, J. A., Meseguer, J. (1982). Security policies and security models. *1982 IEEE Symposium on Security and Privacy*, 11–20. doi:10.1109/SP.1982.10014
- Grigoletto, T., Ticozzi, F. (2023). Algebraic reduction of hidden Markov models. *IEEE Trans. Autom. Control* 68(12), 7374–7389. doi:10.1109/TAC.2023.3279209; arXiv:2208.05968
- Hitchcock, C., Rédei, M. (2020). Reichenbach's common cause principle. *Stanford Encyclopedia of Philosophy*.
- Kalman, R. E. (1963). Mathematical description of linear dynamical systems. *J. SIAM Control Ser. A* 1(2), 152–192. doi:10.1137/0301010
- Leibniz, G. W. (1696). Second explanation of the new system. In: L. E. Loemker (ed.), *Philosophical Papers and Letters*, 2nd ed., Reidel, from p. 459 (end page unconfirmed).
- Massey, J. L. (1990). Causality, feedback and directed information. *Proc. ISITA-90*, 303–305 (pages unconfirmed).
- Mijatović, A., Vysotsky, V. (2020). Stationary entrance Markov chains, inducing, and level-crossings of random walks. arXiv:1808.05010
- Reichenbach, H. (1956). *The Direction of Time.* University of California Press. § 19.
- Shannon, C. E. (1949). Communication theory of secrecy systems. *Bell Syst. Tech. J.* 28(4), 656–715. doi:10.1002/j.1538-7305.1949.tb00928.x
- Wolpert, D. H. (2008). Physical limits of inference. *Physica D* 237(9), 1257–1281. doi:10.1016/j.physd.2008.03.040; arXiv:0708.1362

**Added by the literature check and cited in this text:**

- Adler, R. L., Shields, P., Smorodinsky, M. (1972). Irreducible Markov shifts. *Ann. Math. Stat.* 43(3), 1027–1029. doi:10.1214/aoms/1177692569
- Bradley, R. C. (2005). Basic properties of strong mixing conditions. A survey and some open questions. *Probab. Surv.* 2, 107–144. doi:10.1214/154957805100000104
- Colquhoun, D., Hawkes, A. G. (1987). A note on correlations in single ion channel records. *Proc. R. Soc. Lond. B* 230(1258), 15–52. doi:10.1098/rspb.1987.0008
- Cooper, J. N., Graham, R. L. (2004). Generalized de Bruijn cycles. *Ann. Comb.* 8(1), 13–25. doi:10.1007/s00026-004-0201-y; arXiv:math/0402324
- Daon, Y. (2013). Bernoullicity of equilibrium measures on countable Markov shifts. *Discrete Contin. Dyn. Syst.* 33(9), 4003–4015. doi:10.3934/dcds.2013.33.4003; arXiv:1206.4160
- El Gamal, A. (1981). On information flow in relay networks. *Proc. IEEE National Telecom Conf.*, vol. 2, D4.1.1–D4.1.4.
- Focardi, R., Gorrieri, R. (1995). A classification of security properties for process algebras. *J. Comput. Secur.* 3(1), 5–33. doi:10.3233/JCS-1994/1995-3103
- Griffith, V., Chong, E. K. P., James, R. G., Ellison, C. J., Crutchfield, J. P. (2013). Intersection information based on common randomness. arXiv:1310.1538 (for the common part of Gács and Körner)
- Köpf, B., Basin, D. (2007). An information-theoretic model for adaptive side-channel attacks. *Proc. CCS 2007*, 286–296. doi:10.1145/1315245.1315282
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2014). A framework for the local information dynamics of distributed computation in complex systems. doi:10.1007/978-3-642-53734-9_5; arXiv:0811.2690
- Niemiro, W., Rajkowski, Ł. (2023). Local dependence graphs for discrete time processes. *PMLR* 213, 772–790 (CLeaR 2023).
- Raginsky, M. (2011). Directed information and Pearl's causal calculus. *Allerton 2011*, 958–965. doi:10.1109/Allerton.2011.6120270; arXiv:1110.0718
- Rajski, C. (1961). A metric space of discrete probability distributions. *Inf. Control* 4(4), 371–377. doi:10.1016/S0019-9958(61)80055-7
- Seabrook, E., Wiskott, L. (2022). A tutorial on the spectral theory of Markov chains. arXiv:2207.02296; doi:10.1162/neco_a_01611
- Shannon, C. E. (1956). The zero error capacity of a noisy channel. *IRE Trans. Inf. Theory* 2(3), 8–19. doi:10.1109/TIT.1956.1056798
- Steudel, B., Ay, N. (2015). Information-theoretic inference of common ancestors. *Entropy* 17(4), 2304–2327. doi:10.3390/e17042304; arXiv:1010.5720
- Xu, A., Raginsky, M. (2017). Information-theoretic lower bounds for distributed function computation. *IEEE Trans. Inf. Theory* 63(4), 2314–2337. doi:10.1109/TIT.2017.2664813; arXiv:1509.00514

Taken from G and C, cited there: Kemeny and Snell 1960 (lumpability), Meyer 1989 (trace chain), Cover and Thomas 2006 (chain rule, data processing; named by the check also for the cut bound), Massey 1990 as used in C 5.3. The existence of Euler circuits in strongly connected balanced directed graphs, used in 7.2 and 2.8, and the facts on primitive polynomials and their recurrences, used in 7.5 and 7.6, are cited from memory as standard, and so is the fact, used in Lemma 1.4, that $K^d$ is irreducible and aperiodic on every cyclic class.

