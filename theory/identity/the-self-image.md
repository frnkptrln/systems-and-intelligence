# The Self-Image: What a Part Can Hold of the Whole It Belongs To

**Status:** Working note of 16 December 2026, with proofs and exact computations, independently verified. Not a repository claim.

**Scope:** The note asks whether the thesis "A part cannot hold a lossless image of the whole to which it belongs" holds, what exactly it forbids, and whether clause 4 makes a formal difference between an information-based and a consciousness-based approach, for finite irreducible Markov chains whose parts are factors (simultaneous parts) or windows (alternating parts), and for elementary cellular automata.

**Epistemic status:** Almost all of it is known in substance, above all through Breuer (1995) and Wolpert (2008). The thesis itself is known; what is new is mainly the distinctions by kind of part and by target of the image. Clause 4 separates information and consciousness as little as clauses 1 to 3 do.

**Evidence:** [proofs](../../lab/experiments/self_image/proofs/proofs.md) · [cellular automata](../../lab/experiments/self_image/automata/report.md) · [verification of the theorems](../../lab/experiments/self_image/verification/theory.md) · [verification of the automata study](../../lab/experiments/self_image/verification/automata.md) · [literature check](../../lab/experiments/self_image/literature.md) · [overview and reproduction](../../lab/experiments/self_image/README.md)

The thesis "A part cannot hold a lossless image of the whole to which it belongs" holds in the finite Markov framework for simultaneous parts without exception, and for alternating parts only depending on the target of the image. A simultaneous part never holds a lossless image of the present of the whole. It holds a lossless image of the future of the whole only if it is deaf. At a visit, a window has the entire present; it loses only the path since the last visit, and that, too, only if the world generates randomness.

Clause 4 separates information and consciousness as little as clauses 1 to 3 do. Almost everything is known in substance, above all through Breuer (1995) and Wolpert (2008). Along the way, a finding emerged that concerns clause 2 retroactively: under the stationary distribution, the self-share measures how well a part can be predicted from itself, not how strongly it depends on itself. A thermometer gets a self-share close to 1 there. Elementary automata show the same, and there a hard trade-off between self-share and world image exists only under the uniform reference and for small blocks.

## At a glance

When a part can hold a lossless image depends on the kind of part and on the target of the image. The theorem numbers refer to the [proof appendix](../../lab/experiments/self_image/proofs/proofs.md).

| Image | lossless if and only if | Theorem |
| --- | --- | --- |
| Present of the whole, simultaneous part | never | 2.1 |
| Environment alone, with an offset | possible; the part then forgets at least H(X\|Y) about itself | 2.2 |
| Future of the whole, simultaneous part | K has constant rows on the fibers (a null set); the part is then deaf | 3.1, 3.2 |
| Own future | the part is sealed | 3.3 |
| Window: present and future at a visit | always, even for an open window | 2.4 |
| Window: path since the last visit | h(K) = 0, the world generates no randomness | 2.4 |
| Window: world path from the sequence of visits | F\_A = 0, the visits fix the excursions | 2.4 |
| Law, fixed | always, as a constant with 0 bit | 6.1 |
| Law, uncertain | never in a state, only from trajectories | 6.2 |

## The question

A fourth clause was added to the definition "information for S" of 11 December: S carries an image of a whole in which S occurs. With it came the thesis: a part cannot hold a lossless image of the whole to which it belongs. Clauses 1 to 3 are worked out in [The Boundary Criterion](the-boundary-criterion.md).

This note captures clause 4 in the same framework: a finite irreducible Markov chain, parts as factors (simultaneous) or windows (alternating), an intervention as a start in a chosen state. The question was whether the thesis holds, what exactly it forbids, and whether clause 4 makes a formal difference between an information-based and a consciousness-based approach.

## What an image is

An image that S carries of a target quantity T is a reading of S's states as distributions over T. The best image is the conditional distribution, the Bayes image; every other reading loses more (Gibbs). S occurs if T contains S's own state at some time.

Lossless means one of two things:

- **determining:** T is a function of S's state, H(T | Y) = 0;
- **sufficient,** for a T in the future: S's state knows as much about T as the entire world state, I(T; X | Y) = 0.

A distinction is made between state images (the whole at one time), predictive images (the future of the whole) and law images (the kernel K itself). As in clause 1, an image counts as an image for S only if it changes under intervention into the environment. Its degree is W\_k = I(Yₜ₊ₖ; Xₜ | Yₜ) under a stipulated reference for the world state.

## Simultaneous parts: counting and self-inclusion

**Theorem 2.1 (pigeonhole).** No state of a proper factor represents a state of the whole losslessly, at any time or with any offset:

$$
H(X_r \mid Y_s) \;\ge\; H(X \mid Y) \;>\; 0
$$

This is counting and is known (Breuer 1995). The self costs nothing here; the loss lies entirely in the environment.

**Theorem 2.2 (self-inclusion).** An image of the environment alone can be lossless with an offset, for example if S copies the environment. An image of the environment together with S's own state at that time never is. What S retains of the world, it must have forgotten about itself: world image ≤ self-forgetting.

**Theorems 3.1 and 3.2 (prediction).** S's state says as much about the future of the whole as the entire world state does if and only if K has constant rows on the fibers of σ. This is a null set, and it makes S deaf. It is exactly the author case (3.5): the environment is inert for the future, because it is only output of the part or fresh noise, not memory.

**Theorem 3.3.** For every simultaneous part, the loss of the predictive image is at least its inflow. A simultaneous part that perceives therefore never holds a lossless predictive image of the whole. Perceiving and completely predicting a whole that contains oneself exclude each other, bit for bit.

## Windows: the thesis depends on the target of the image

For a window A, an alternating part with Hoffman's trace, the thesis depends on what the image is meant to represent (Theorem 2.4).

- **Present and future.** At a visit, the trace state is the full world state. The image of the present and the predictive image are lossless, even for open windows. In the reading "carry in a state", the thesis therefore always fails for windows.
- **Path since the last visit,** read from the current state. The loss is exactly h(K)/π(A) = h(T\_A) + F\_A per step of its own. Of this, h(T\_A) is the self's share (where was I) and F\_A the world's share (what happened outside). The thesis holds if and only if h(K) > 0. In a deterministic cycle, every window holds this image losslessly, even an open one.
- **World path from the sequence of visits.** The thesis holds exactly when F\_A > 0. F\_A = 0 is the equality case of the forgetting identity from the boundary criterion. In 4692 of the 32,466 windows with h(K) > 0 on four states, the trace fixes the world history between the visits.

For the strong thesis, perspectives as windows of one process, this means: every perspective has, at the moment of its visit, the entire present and a sufficient image of the future. What it loses is the path since its last visit, and it loses that exactly when the dynamics generates randomness.

## Image under intervention and correlation

**Theorem 4.1.** S carries an image that changes under intervention into the environment if and only if S is open. This is Theorem 8 of the boundary criterion in another form: deaf means imageless under intervention. Such an image is always an image of the past (4.2).

**Theorem 4.3.** A deaf part can nevertheless be strongly correlated with the environment under π, but only in two ways: the environment listens to it, or both have shared randomness in the same step. For S, this correlation is not an image. For the environment it can be one, if the environment listens; even then, shared randomness can contribute.

**Theorem 4.5.** The perspective from clause 3 is itself an image. For open parts, the law of their own future generically distinguishes all world states. In this sense the perspective is lossless, but no state holds it. The thesis must therefore read "hold" as "carry in a state".

## Trade-off: self-dependence versus world image

"The more a part is a 'who', the less world it can represent" holds as a bound on the rate, not on the image held.

- **Per step,** the inflow is (1 − e)·I(Y₁; X₀) ≤ (1 − e)·log₂|Σ| (Theorem 5.1). This is a rewriting of the definition of the self-share.
- **Over k steps,** S collects at most k times the inflow (Theorem 5.3), a genuine, elementary inequality.
- Both bounds are attained.

As a statement about the image held, the rule of thumb is false. A shift register with e = (m − 1)/m collects m bit of world in m steps, its entire capacity. For the image held, all that remains without exception is the capacity conflict from Theorem 2.2: world image ≤ self-forgetting.

Under π there is only a relative bound (3.4): if the loss of the state image is small compared with I(Y₁; X₀), then e is close to 1. A good state image alone does not force this; with an equally good image, e = 0 is possible.

## Law instead of state

A fixed law is a constant: every part holds it losslessly, but with 0 bit, and no intervention changes it (Theorem 6.1). If the law itself is uncertain, drawn from a family of kernels, then no state determines it, not even that of the whole; trajectories determine it in the limit (6.2).

A permanent self-description in the state, as in quines or in von Neumann's constructor, needs a conserved quantity, and an irreducible chain has only constant ones (6.3). This holds for time-independent readings; with period d, a clock-dependent reading permanently carries log₂ d bit. Kleene's recursion theorem and von Neumann's self-reproduction therefore occur in this framework only as the author case or in worlds that split into separate classes.

## The thermometer: what the self-share measures

**Theorem 4.4.** A thermometer in a slow world copies the environment at every step, and every sealed kernel differs from it by at least ½ in total variation in at least one row. Under π it nevertheless has the self-share e(S) = 1 − h(ε), which tends to 1 as ε → 0. With a product reference that sets the environment independently of the part, it has the self-share 0.

Under π, then, the self-share measures predictability from itself, not dependence on itself. Sealed means e = 1, under π as with the product reference; the numerical values in between depend on the reference. No theorem of the boundary criterion is overturned; [The Boundary Criterion](the-boundary-criterion.md#addendum-of-16-december-2026-what-the-self-share-measures) has an addendum on this.

If a side wants clause 2 to exclude the thermometer, as the draft of 11 December does, it needs a reference that sets the environment independently, or a different reading of clause 2. This is a decision, and it concerns both sides equally.

## Automata: the trade-off depends on the reference

Everything was computed exactly from the transition matrix, without sampling, for all 88 classes of elementary cellular automata on rings of 6 to 12 cells. After each step, each cell flips independently with probability ε. The part is a block of m = 2 to 4 adjacent cells, the environment the rest of the ring; windows are not computed. The quantities measured are the self-share e, the world image under intervention W, the largest W\_k up to k = 24, and, as the self-image, σ\_k: the share of the entropy of the world state k steps later that the block's present state carries information about. The intervention needs a reference for the states it sets. Two product references were computed, uniform and from the marginals of π. In the verifier's reading, the second is what the definition of information flow of Ay and Polani (2008) yields in the stationary process. Unless stated otherwise, the numbers are for 12 cells, blocks of 4 cells and ε = 0.01.

**Self-image.** Every block with memory carries one, even a sealed one. σ₁ lies between 0 and 0.452; rule 204 reaches 0.306, entirely about its own state. The image never becomes lossless, as Theorem 2.1 requires, and it comes close to 1 only if the whole has hardly any entropy, since σ ≤ H(B)/H(π). The highest value is reached by rule 90 on 6 cells at ε = 0.001, with σ₁ = 0.969. σ\_k is always largest at k = 1. For blocks of 4 cells, at k = 1 and across all ring sizes and ε, at least 50.4% of the image is about its own state, if what is known in common is attributed to the self. For 2 cells this does not hold: in 383 of 1637 cases more than half is about the rest, for rule 90 all of it. If the image is read as a record under intervention, I(Bₜ₊ₖ; Xₜ), it splits exactly into a self term and the world image W\_k.

**World image under intervention.** It is zero at every horizon exactly for rules 0, 51 and 204, under every reference with full support; this is Theorem 4.1 in the automaton. Otherwise it reaches up to 3.288 bit (rule 90, uniform reference). Rules that push states through the block like a conveyor collect it over many steps, as Theorem 5.3 permits. At ε = 0.001, rule 35 takes in 0.494 bit per step and holds 2.815 bit after 10 steps, with a self-share of 0.864 under the uniform reference. On 8 to 12 cells it is 2.582 to 2.899 bit.

**Trade-off.** Under π there is none. The two-phase rules 23/77/178/232 have e = 0.959 with 1.033 bit of correlation with the rest; the linear rules 105/150 reach e = 0.939 with 3.886 bit at ε = 0.001. For the former, the correlation is a common phase, not reception: their π-weighted flow is 0.067 bit. For 105/150, "no reception" is only an interpretation; their flow at ε = 0.001 is 0.364 bit. Under intervention, the answer depends on three choices: on the reference, on the block size, and on the reference under which the self-share is measured.

![World image under intervention against self-share, for the uniform reference and for the marginals of π](../../lab/experiments/self_image/automata/tradeoff_by_reference.png)

Figure. The gap above e = 0.875 exists only for the uniform reference. Points: the classes, gray circles for the uniform reference, blue triangles for the marginals of π; lines (gray dashed, blue solid): the largest world image among all classes with at least this self-share; dotted: the bound 1 − 1/(2m) for the uniform reference. Above e = 0.875, the uniform reference has no class with a world image; with the marginals of π there are 12 classes with 0.112 to 0.245 bit. Source: [`zusammenfassung.csv`](../../lab/experiments/self_image/automata/zusammenfassung.csv) of the automata report, 88 classes on 12 cells, block of 4 cells, ε = 0.01; without a defined self-share, 1 class is missing for the uniform reference and 8 for the marginals.

- **Uniform reference for both quantities.** Then the inflow is a property of the rule, Z\_u = (λ\_l + λ\_r)(1 − h(ε)); λ\_l and λ\_r are the fractions of neighborhoods in which the rule depends on the left or the right neighbor, respectively. For every open class, λ\_l + λ\_r ≥ ½, hence e\_u ≤ 1 − 1/(2m). Above this bound lie only the sealed rules 51 and 204, without a world image; just below it, at rule 35 with e\_u = 0.865, the front rises steeply. This is a property of small blocks: the kink moves toward 1 with the bound, from 0.737 at m = 2 through 0.865 at m = 4 to 0.960 at m = 14.
- **Marginals of π.** No gap, only a steep drop: what lies above the bound carries little world image, and below it the front rises about as steeply as with the uniform reference.
- **The self-share of the note, under π.** Rule 164 has e = 0.953 and, under uniform intervention, 1.782 bit of world image. In stationary operation it is almost deaf; from arbitrary starts it is not. This is the thermometer finding in the automaton: under π, the self-share measures what the dynamics reaches, not what it can do.

From 2m cells on, the fronts under intervention hardly depend on the ring size. The front under π depends on it strongly and irregularly, with the arithmetic of n.

**Compartments.** Without noise, compartments between wall words are sealed. In 344 configurations (39 classes with walls, rings of 10 to 12 cells, compartments of 2 to 4 cells), no difference beyond the walls changes the trajectory of the compartment; across 105,528 initial states there was no deviation. A unique stationary distribution with full support exists only with noise, however, and noise also flips wall cells. The case of Theorem 4.3, correlated but no image for S, therefore holds in the automaton as the limit ε → 0, computed down to ε = 10⁻⁵. Of the 95 configurations on 10 and 12 cells that have more than 0.001 bit of correlation at ε = 0.001, it holds in 88: the correlation remains, the world image is at most 2.8% of it and falls with ε. In 7 (rules 1, 5 and 94), the correlation itself vanishes with ε. Rule 13 with compartments of 3 cells contradicts it at every ε: correlation and image both fall like ε, and the image is 27 to 42 times larger.

**For clause 4.** Where the theorems are exact, the automata confirm them: the self-image remains lossy, and the world image under intervention vanishes exactly for sealed blocks. Where numbers depend on choices, they show how strongly. The hard trade-off is a property of the uniform reference and of small blocks, not a law of the dynamics, and whether the self-image is mainly an image of its own state depends on the block size. The computations go up to 12 cells and, on the ring, up to m = 4; the kink for larger blocks comes from a computation on a stretch of m + 2 cells.

## What is new and what is known

The thesis itself is known; what is new is, above all, the distinctions by kind of part and by target of the image.

| Statement | Status | Reference |
| --- | --- | --- |
| A finite part does not distinguish all states of the whole (2.1) | known | Breuer 1995 |
| No complete self-prediction (diagonal arguments) | known | Popper 1950; Wolpert 2008 |
| Embedded observers do not fully know the state | known, closest relative | Fankhauser, Gonda and De les Coves 2025 |
| Self-description as a blueprint instead of a state (6.1–6.3) | known | Kleene 1938; von Neumann 1966 |
| World image ≤ self-forgetting (2.2) | budget bound known, reading with offset not found | Lizier, Prokopenko and Zomaya 2012; Krakauer et al. 2020 |
| Inflow ≤ (1 − e)·log₂\|Σ\| (5.1) | rewriting, not found in this form | – |
| The trade-off concerns the rate, not the image (5.5) | message known | Bertschinger et al. 2008; Krakauer et al. 2020 |
| Self-inclusion forces deafness, loss ≥ inflow (3.1, 3.3) | building blocks known, reading not found | Shalizi and Crutchfield 2001 |
| Windows: the thesis depends on the target of the image (2.4) | not found | – |
| Correlation of a deaf part (4.3) | not found as a theorem | Rosas et al. 2020 (building block) |
| Thermometer: closure without causal independence (4.4) | substance known | Bertschinger et al. 2008; Krakauer et al. 2020 |

## What this means for information versus consciousness

**Clause 4 can be captured purely dynamically.** Image, self-inclusion, loss and "for S" are quantities of K, σ and A. None of the theorems needs a consciousness axiom.

**Its own content is narrowly circumscribed.** Restricted to one's own future, the self-image is the self-share, that is, clause 2. What is new compared with clauses 1 to 3 is self-inclusion for simultaneous parts: perceiving and losslessly predicting a whole that contains oneself exclude each other. For windows this does not hold.

**For the strong thesis,** this means: every perspective has the entire present at the moment of its visit. It loses the path since its last visit exactly when the dynamics generates randomness. The whole has the identity as its image of itself: lossless, without an environment and, according to the draft, without a perspective. These theorems do not decide whether to call it conscious.

**For self-model theories** such as those of Metzinger or Graziano, this yields constraints, not a decision. The self-model of a perceiving simultaneous part is necessarily lossy, in the predictive image by at least its inflow.

**No formal difference.** As long as both approaches use the same definitions, clause 4 contains no formal difference between them. Such a difference would arise only through a bridge rule that ties experience to a particular property of a self-image. The theorems say which properties can be satisfied, not which one is the right one.

## Open

- **Reference.** All values of the graded measures depend on the reference; only the exact cases do not. Which reference clause 2 should carry is a decision.
- **Infinite systems.** There a part can have the same cardinality as the whole, for example the even cells of an automaton on ℤ, and the counting argument no longer applies. Whether the thesis holds there is open.
- **Description length.** Kleene's opposite pole lives in the algorithmic framework, which is not treated here.
- **Windows under intervention.** Theorem 2.4 holds under the actual dynamics; a joint formulation with intervention is missing.
- **Mutual images.** Whether two open parts can represent each other losslessly ("I would have to listen to you") is not treated.
- **Who reads an image** is not modeled. Images here are Bayes images under a known law.
- **Search spaces.** Kernels with up to four states were checked exhaustively; in addition, examples with up to 64 states, and samples.

## Verification

The [theorems](../../lab/experiments/self_image/proofs/proofs.md) and the [automata report](../../lab/experiments/self_image/automata/report.md) were each recomputed by a separate verifier, with their own code and without importing the authors' code. All findings have been incorporated; this note reflects the verified state.

**Theorems.** All Theorems 2.1 to 7.3 hold as mathematical statements, also in larger search spaces than the authors': kernels with entries in quarters on three states and in thirds on four. The computation was exact, in fractions. [The verifier](../../lab/experiments/self_image/verification/theory.md) found two errors, both in conclusions that the text drew in words. A good state image does not force a high self-share under π; the counterexample loses 0.011 bit at e = 0. And for windows, perceiving does not rule out a lossless image. In addition, there were two gaps, among them the consequences of Theorem 4.4 for the boundary criterion, which became its addendum, and ten imprecisions. The most important: in the text, the thesis held for windows across the board, but it depends on the target of the image. The novelty claims went beyond what the literature check supports and have been downgraded in the table above.

**Automata.** [The verifier](../../lab/experiments/self_image/verification/automata.md) recomputed all 2351 table cells and 277,200 profile values, π with a different method; the largest deviation is 5·10⁻¹¹ bit. The verifier proved the four theorems of the report and in doing so found the bound e\_u ≤ 1 − 1/(2m). The numbers held; the interpretations did not hold everywhere. One error: the self-image is mainly an image of its own state only for blocks of 4 cells. Three gaps: two concerning the hard trade-off, which holds only for the uniform reference and small blocks, and the missing justification for the choice of σ\_k. In addition, nine imprecisions, for example that compartments carry no image only in the limit ε → 0. For the corrections, the reference from the marginals, the kink up to m = 14 and the compartments down to ε = 10⁻⁵ were computed anew. Nobody read the text of Ay and Polani in the process; that their definition yields the marginals is the verifier's reading.

## Sources

The literature check compared the entries with a DOI against Crossref or the publishers' pages; the entry of Ay and Polani was checked bibliographically for the proofs of the boundary criterion; Shalizi and Crutchfield as well as von Neumann are cited from memory.

- Ay, N., Polani, D. (2008). Information flows in causal networks. Adv. Complex Syst. 11(1), 17–41. [doi:10.1142/S0219525908001465](https://doi.org/10.1142/S0219525908001465)
- Bertschinger, N., Olbrich, E., Ay, N., Jost, J. (2008). Autonomy: An information theoretic perspective. Biosystems 91(2), 331–345. [doi:10.1016/j.biosystems.2007.05.018](https://doi.org/10.1016/j.biosystems.2007.05.018)
- Breuer, T. (1995). The impossibility of accurate state self-measurements. Philosophy of Science 62(2), 197–214. [doi:10.1086/289852](https://doi.org/10.1086/289852)
- Fankhauser, J., Gonda, T., De les Coves, G. (2025). Epistemic horizons from deterministic laws: lessons from a nomic toy theory. Synthese 205(4), Art. 136. [doi:10.1007/s11229-024-04852-0](https://doi.org/10.1007/s11229-024-04852-0)
- Graziano, M. S. A., Webb, T. W. (2015). The attention schema theory: a mechanistic account of subjective awareness. Front. Psychol. 6, 500. [doi:10.3389/fpsyg.2015.00500](https://doi.org/10.3389/fpsyg.2015.00500)
- Kleene, S. C. (1938). On notation for ordinal numbers. J. Symbolic Logic 3(4), 150–155. [doi:10.2307/2267778](https://doi.org/10.2307/2267778)
- Krakauer, D., Bertschinger, N., Olbrich, E., Flack, J. C., Ay, N. (2020). The information theory of individuality. Theory Biosci. 139, 209–223. [doi:10.1007/s12064-020-00313-7](https://doi.org/10.1007/s12064-020-00313-7)
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2012). Local measures of information storage in complex distributed computation. Inf. Sci. 208, 39–54. [doi:10.1016/j.ins.2012.04.016](https://doi.org/10.1016/j.ins.2012.04.016)
- Metzinger, T. (2003). Being No One: The Self-Model Theory of Subjectivity. MIT Press. [doi:10.7551/mitpress/1551.001.0001](https://doi.org/10.7551/mitpress/1551.001.0001)
- von Neumann, J. (1966). Theory of Self-Reproducing Automata, ed. by A. W. Burks. University of Illinois Press.
- Popper, K. R. (1950). Indeterminism in quantum physics and in classical physics. Br. J. Philos. Sci. 1(2), 117–133 and 1(3), 173–195. [doi:10.1093/bjps/I.2.117](https://doi.org/10.1093/bjps/I.2.117)
- Rosas, F. E., Mediano, P. A. M., Biehl, M., Chandaria, S., Polani, D. (2020). Causal blankets: Theory and algorithmic framework. In: Active Inference (IWAI 2020), 187–198. [doi:10.1007/978-3-030-64919-7\_19](https://doi.org/10.1007/978-3-030-64919-7_19)
- Shalizi, C. R., Crutchfield, J. P. (2001). Computational mechanics: pattern and prediction, structure and simplicity. J. Stat. Phys. 104, 817–879.
- Wolpert, D. H. (2008). Physical limits of inference. Physica D 237(9), 1257–1281. [doi:10.1016/j.physd.2008.03.040](https://doi.org/10.1016/j.physd.2008.03.040)
