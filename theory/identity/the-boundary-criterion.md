# The Boundary Criterion: When One Dynamics Splits into Sealed Perspectives

**Status:** Working note of 15 December 2026, with proofs and exact computations, independently verified. Not a repository claim.

**Scope:** The note asks when a single dynamics splits into many mutually sealed perspectives and where the cut in clause 2 lies, for finite irreducible Markov chains whose parts are factors (simultaneous parts) or windows (alternating parts), and for elementary cellular automata.

**Epistemic status:** Almost all of it is known in substance; according to the literature check, two smaller pieces are new: the forgetting identity in explicit form with its equality case, and the gap between observation and intervention for windows. The question of information versus consciousness is not decided here; the note only locates where both sides need a rule, a boundary rule that the dynamics leaves open within this framework and that either side can stipulate.

**Evidence:** [proofs](../../lab/experiments/boundary_criterion/proofs/proofs.md) · [cellular automata](../../lab/experiments/boundary_criterion/automata/report.md) · [verification of the theorems](../../lab/experiments/boundary_criterion/verification/theory.md) · [verification of the automata study](../../lab/experiments/boundary_criterion/verification/automata.md) · [literature check](../../lab/experiments/boundary_criterion/literature.md) · [overview and reproduction](../../lab/experiments/boundary_criterion/README.md)

A dynamics splits into mutually sealed perspectives exactly when every window has only a single door (alternating parts), or when its kernel is no-signaling with respect to the decomposition (simultaneous parts; with more than two parts, also for every union). Sealed perspectives receive no information about the rest. In the finite case, the structure of the clauses fixes no threshold for self-dependence. Within this framework, a formal difference between the information-based and the consciousness-based approach can lie in a stipulated boundary rule, but either side can stipulate such a rule.

Almost all of this is known in substance. According to the literature check, two smaller pieces are new: the forgetting identity in explicit form with its equality case, and the gap between observation and intervention for windows. The independence of sealed windows generalizes a finding from ion-channel kinetics; the general form was not specifically searched for.

## The question

The question comes from a thesis about consciousness, called the strong thesis here: there is a single consciousness, the One, and individual minds are its perspectives. The note does not assume the thesis; it asks what a dynamics alone says about perspectives.

On 11 December, the definition "information for S" was in place, with three clauses. Effect: a difference in the environment counts if, under intervention, it changes S's future. Self-dependence: S is a "who" if its future depends mainly on itself. Boundary: world states that make no difference for S collapse into one for S.

What remained open was the boundary criterion. When does a single dynamics split into many mutually sealed perspectives, and where does the cut in clause 2 lie? This is where a consciousness-based approach could differ formally from an information-based one.

## Framework and definition

The world is a finite, irreducible Markov chain with kernel K and stationary distribution π. This covers Hoffman's networks of conscious agents with finitely many states, and cellular automata on finite lattices with noise of full support. An intervention sets the full world state.

There are two kinds of parts:

- **Simultaneous part (factor).** A map σ from the world states to the states of the part, for example the cells of a block. The part is always there and sees only itself.
- **Alternating part (window).** A subset A of the world states. The part experiences the trace: the sequence of states at its visits to A, in its own time. This is Hoffman's trace chain, the form of the strong thesis: one process, many windows.

Together, clauses 1 and 3 yield a definition. Two world states that S does not distinguish at present collapse into one for S if S's future has the same law under intervention into either of them. The resulting partition of the world is S's perspective. S is called **sealed** if no difference in the environment counts.

This partition is known as the "causal partition" of Chalupka, Eberhardt and Perona (2016), with the future of S together with its present state as the effect variable. For a factor, it is probabilistic trace equivalence; this "trace" is a different notion from Hoffman's trace.

Clause 2 becomes a degree, the self-share. It is defined under the stationary measure if I(Yₜ₊₁; Xₜ) > 0, and there it measures how well the part predicts its own future from itself (see the addendum). Y is the state of the part, X the world state:

$$
e(S) \;=\; \frac{I(Y_{t+1};\,Y_t)}{I(Y_{t+1};\,X_t)} \;=\; 1-\frac{I(Y_{t+1};\,X_t\mid Y_t)}{I(Y_{t+1};\,X_t)}
$$

In the quantities of Krakauer et al. (2020), e = A\*/(A\* + nC). For windows, the self-share under intervention e(A) serves as the degree of self-dependence, and the hitting information Δ(A) as the degree of openness. Δ(A) measures how much the state of the environment says about the next experience of A.

## What sealed means

**Theorem 1 (factor).** A simultaneous part is sealed if and only if K is strongly lumpable with respect to σ. Equivalently: I(Yₜ₊₁; Xₜ | Yₜ) = 0, and, if the denominator is positive, e(S) = 1. This is known (Kemeny–Snell; Geiger and Temmel 2014, Theorem 9).

The perspective lies between probabilistic bisimulation and the partition by σ. In general, it is not itself lumpable. The smallest example has five states; there is none with fewer.

**Theorem 2 (a single door).** A window A is sealed if and only if all entries from outside have the same entry distribution ρ: K(x,·) on A is K(x,A)·ρ for every x outside A. Equivalently, the block K\_BA of transitions from outside into A has rank 1. Then:

$$
T_A \;=\; K_{AA} + \big((I-K_{AA})\,\mathbf 1\big)\,\rho^{\top}
$$

The trace sees the environment only through the door. No change in the outside dynamics changes it, as long as the door remains and A remains reachable from everywhere. The rank-1 condition is known from ion-channel kinetics (Colquhoun and Hawkes 1987; Bruno et al. 2005) and as an exactness condition of aggregation methods (Marek and Mayer 2002). It does not appear there as a criterion for sealing.

**Theorem 3 (observation is not intervention).** If one conditions on the part's own history instead of on the world state, one takes parts whose memory lies in the environment to be sealed. In the cycle a₁ → b₁ → a₂ → b₂ → a₁ with A = {a₁, a₂}, the observed self-share is 1, the self-share under intervention 0. The environment carries where A exited and gives it back on the return.

Among all irreducible kernels on four states with entries in {0, ½, 1}, this occurs in 1056 of 32,550 pairs of kernel and window. For factors, the difference is known (Ay and Polani 2008, information flow versus transfer entropy). For windows, the literature check did not find it. Clause 1 must therefore be formulated under intervention.

## Forgetting

**Theorem 4 (forgetting identity).** For every window A, under the stationary measure:

$$
h(K) \;=\; \pi(A)\,\big[\,h(T_A) + F_A\,\big], \qquad F_A \;=\; H(E \mid a, a')
$$

Here h(K) is the entropy rate of the world, h(T\_A) that of the trace, and E the excursion outside A between two visits a and a′. Per step of its own, each perspective carries the world entropy that accrues between two of its visits, h(K)/π(A): as what it experiences, h(T\_A), plus what it forgets, F\_A. Converted to world steps, the sum is h(K) for every window; how it is divided depends on the window.

It follows that π(A)·h(T\_A) ≤ h(K). Equality holds if and only if, between any two states a, a′ of A, there is at most one path a → x₁ → … → xₘ → a′ with all xᵢ outside A, counting the direct step. The excursion is then fixed by its endpoints. This makes the assessment from the literature review of 14 December 2026 (not in this repository) a theorem. In the example used there (a → b → c, c → a or c with ½ each, window {c, a}), h(K) = 0.5 bit, h(T\_A) = 2/3 bit, π(A) = 3/4, hence equality and F\_A = 0.

The [proof](../../lab/experiments/boundary_criterion/proofs/proofs.md) is elementary: entropy of stopped paths plus Kac's cycle formula. Independently of it, the identity was recomputed by enumerating the excursions, on all 32,940 pairs of window and irreducible kernel with entries in {0, ½, 1} on three and four states, with a remainder bound below 10⁻¹² bit, and in addition on random kernels with five and six states. In substance, the identity follows from Abramov's formula (1959); the case of a single state is Ekroot and Cover (1993). The literature check did not find it in explicit form, with the equality condition.

## Splitting into many perspectives

**Theorem 5 (alternating).** A decomposition of the world into windows A₁, …, A\_k is fully sealed if and only if every block of transitions from A\_j to A\_i has the form e\_ji·ρ\_iᵀ: rank at most 1, with the same door ρ\_i for every origin. Then each trace depends only on its own block and its own door. From the first switch on, the sequence of visited windows is a Markov chain, the handover chain.

**Theorem 6 (independence).** Pairwise disjoint windows, each sealed against its entire complement, have stochastically independent traces for a fixed start. For a fixed initial state, alternating perspectives are therefore correlated only if at least one of them hears. Under the stationary measure, sealed windows can be correlated as well, but only through the shared initial state: their joint law is a mixture of independent laws.

Being sealed against each other is not enough. If a remaining part outside both windows copies the exit state, the traces are dependent from every start. For two windows, the core of the result is known from ion-channel kinetics, as uncorrelated dwell times under rank-1 coupling (Bruno et al. 2005).

**Theorem 7 (simultaneous).** A decomposition of the world into two simultaneous parts is fully sealed if and only if K is no-signaling as a box. With more parts, no-signaling is equivalent to every union of parts being sealed; every single part being sealed is weaker. An example with three bits shows this: each bit is sealed on its own, but the third controls the coupling of the first two.

If two simultaneous parts are sealed, each is an autonomous chain, and neither is information for the other, over any horizon. They may nevertheless be correlated, up to the PR box with CHSH = 4. Three kernels with the same setting kernels show this; each part has a setting bit that flips with probability ¼, and an outcome bit:

| Box between the parts | CHSH | Clause data of both parts |
| --- | --- | --- |
| PR | 4 | sealed, e = 1, I(Yₜ₊₁; Yₜ) = 0.18872 bit |
| isotropic, v = 7/10 (quantum-mechanically realizable) | 2.8 | the same |
| isotropic, v = 1/2 (local) | 2 | the same |

The clauses see only the marginal laws of the parts. They therefore cannot tell local, quantum-mechanical and super-quantum correlations apart. The correlation changes only the future of a third part that reads both; for the two parts themselves it makes no difference.

This is known. The equivalence is Markovian coupling (Levin and Peres 2017). Plávala and Ziman (2020) and Jenčová and Plávala (2020) realize the PR box as a classical no-signaling channel. Barandes, Hasan and Kagan (2026) state that no-signaling does not single out the Tsirelson bound, and show which additional structure does: causal locality as factorization plus unistochastic kernels. For Hoffman's agents, the same statement appears in a software project (hoffman-agents, Example 13).

For Hoffman's Conjecture 8, Theorem 6 implies: disjoint windows, each sealed against its entire complement, have independent traces for a fixed start; under π, their joint law is a mixture of independent ones. Anyone who wants to obtain more than classical correlation from them needs open windows, or simultaneous instead of alternating parts.

## Deaf, and no distinguished threshold

**Theorem 8 (deafness).** A sealed part receives no information about the rest, over any horizon and under any initial distribution. Every transfer entropy to it is zero; for a window, this holds when its own exit decisions count as part of its own history. Deaf does not mean uncorrelated: the environment may copy the part. It speaks, but it does not hear.

In deterministic dynamics, a sealed factor runs into a loop after at most |Σ| steps, a loop determined by its own initial state alone. In a single deterministic cycle of length n, exactly the partitions into residue classes modulo a divisor d with 1 < d < n are sealed; for prime n, no nontrivial one is. A window in such a cycle is sealed if and only if it is a contiguous arc. Perceiving requires a permeable boundary.

**Theorem 9 (no distinguished threshold).** For factors with a fiber of at least two states, and for windows with at least two states inside and outside, sealing is an algebraic exceptional set, a null set in the space of kernels. All graded measures are continuous where they are defined. Exceptions: the door capacity jumps, and the self-shares cannot be extended continuously to the kernels without self-dependence (denominator zero).

Outside a null set, the perspective is the same everywhere, while the self-share varies continuously. So the structure of clauses 1 and 3 does not fix a threshold for the self-share. Only null sets on which the perspective changes are distinguished; among them, only the case e = 1 means sealing. A kernel with coupling strength c shows the smooth course; at c = 0 the part is sealed, and at every c > 0 its perspective is the same partition into single points:

| Coupling c | 0 | 1/100 | 1/10 | 1/4 | 1/2 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| Self-share e(S) | 1 | 0.99997 | 0.99683 | 0.98066 | 0.92875 | 0.78336 |

A maximum criterion is a rule that has to be stipulated, and on the self-share it is biased. The check used 300 random kernels on three bits: the bits were conditionally independent, their transition probabilities drawn uniformly from {1/8, …, 7/8}, and the candidates were all nonempty proper sets of coordinates. In 298 kernels there are at least two strict local maxima, and in 281 two of them overlap without one lying inside the other. The global maximum was unique in all samples, but almost always lies at a largest possible proper subset: with three bits in 934 of 1000 kernels, and with four bits in 300 of 300. The self-share grows with the size of the part. This concerns the self-share, not IIT's integration φ.

## Automata

In elementary cellular automata, sealing arises not from the rule alone but from the state: through walls. A wall is a word after whose occurrence a column is fixed for all time, whatever stands outside. This is Kůrka's blocking word. Between two walls lies a compartment whose future does not depend on the outside.

- **Walls.** 39 of the 88 classes have walls. The shortest wall words have length 1 to 4; each is proved, and all shorter words are refuted. In the remaining 49 classes, every word up to length 20 is refuted. This agrees with the published classification: walls occur in the equicontinuous and almost equicontinuous rules (Kůrka 1997; Schüle and Stoop 2012). That longer words are not walls is stated there only with a sketched proof.
- **Compartments.** The trajectory of a compartment depends only on the compartment itself and the wall words. This follows from the definition and was checked on 6538 compartments: everything outside was re-randomized, and no trajectory changed. In 16 classes everything is wall after 1000 steps, in 14 the compartments are frozen, and in 9 there are periodic compartments, mostly blinking with period 2.
- **Rule 73 is the exception.** In runs on 2000 cells, its compartments grow to several dozen cells, with periods from 2 to well over 1000 steps. An isolated compartment of 20 cells has 4894 distinct cycles. With a random start, the choice of cycle permanently fixes 10.5 bit of the initial state, without anything ever coming in from outside. These are perspectives with self-dependence, deaf to the outside and, by Theorem 8, in a loop.
- **Noise.** On rings of up to 12 cells, each cell flips independently with probability ε. If the edge cells of a block are themselves walls, its one-step leak conditional on this is exactly zero; this follows from the definition. Over several steps it grows, because the noise destroys walls. In most wall classes, the leak falls roughly in proportion to ε. Nine wall classes with blinking compartments retain up to 0.8 bit at ε = 0.001. Without walls, the median leak is about 0.7 bit. The self-share changes smoothly with ε, and the curves do not become steeper with ring size: no sharp transition.
- **Rule 37 has no wall up to length 20.** The candidates 1⁹ and 0¹¹, which a first search could not refute, already fall to extensions of 14 to 42 cells. The reason is a traveling wave with spatial period 21: every 8 steps, its front pushes one cell further into every homogeneous region. Hence no homogeneous word is a wall, however long. That rule 37 is wall-free for all word lengths, as Schüle and Stoop write, is not proved by this; all computations support it.

For the boundary criterion, this means: in automata, sealed perspectives are compartments between walls, and almost all of them are frozen or blink. Rich inner worlds behind walls exist only in rule 73, and they too receive nothing.

## What is new and what is known

| Statement | Status | Reference |
| --- | --- | --- |
| Perspective as the partition by the law of the future under intervention | known in substance | Chalupka et al. 2016; Rosas et al. 2024 |
| Self-share e | variant | Krakauer et al. 2020 |
| Theorem 1, factor sealed ⇔ strongly lumpable | known | Kemeny–Snell; Geiger and Temmel 2014 |
| Theorem 2, a single door | known in substance, not as sealing | Colquhoun and Hawkes 1987; Marek and Mayer 2002 |
| Theorem 3, observation ≠ intervention for windows | not found | (factor: Ay and Polani 2008) |
| Theorem 4, forgetting identity with equality case | substance known, explicit form not found | Abramov 1959; Ekroot and Cover 1993 |
| Theorem 5, block structure | known in substance | Marek and Mayer 2002 |
| Theorem 5, handover chain for k windows | variant, not found as a theorem | Colquhoun and Hawkes 1987 |
| Theorem 6, independence of sealed windows | known in substance for two windows; general form not searched for | Bruno et al. 2005 |
| Theorem 7, no-signaling and PR box | known | Levin and Peres 2017; Plávala and Ziman 2020; Barandes, Hasan and Kagan 2026 |
| Theorem 8, deafness | known in substance | Bertschinger et al. 2008 |
| Theorem 9, threshold and maximum | parts known, the sharpened version not found | IIT 4.0; Krakauer et al. 2020 |
| Walls in automata | known | Kůrka 1997; Schüle and Stoop 2012 |

## What this means for information versus consciousness

**The stronger concept of information needs no consciousness axiom.** "Information for S" is the partition of the world by the law of S's future under intervention. For a given S, the dynamics itself supplies what counts for S. It does not supply which parts are a "who"; that is the boundary criterion.

**The exact boundary is purely dynamical as well.** For a given S, lumpability, a single door, no-signaling and walls decide whether it is sealed. This requires no postulate.

**But exactly sealed perspectives receive no information about the rest.** If that is what perceiving means, they perceive nothing. In deterministic worlds, they run into a loop after at most |Σ| steps, a loop determined by their own initial state alone. A perspective that perceives has a permeable boundary. Its self-dependence is a matter of degree, under π one of predictability from itself (see the addendum), and in the finite case the structure of clauses 1 and 3 fixes no threshold for it. A maximum criterion usually chooses uniquely, but by a stipulated rule.

**The boundary rule is open, for both sides.** Within this framework, the dynamics leaves it open. A consciousness-based theory can fill it by a stipulation, as a threshold or as exclusion by the maximum, like IIT. An information-based theory can do the same, for example like Krakauer et al. (2020): enlarge the system until autonomy no longer increases. What the consciousness side posits beyond this is experience. Whether the two approaches differ formally elsewhere, for instance in clause 4 or beyond Markov dynamics, is open.

**For the strong thesis, this means:** forgetting can be computed exactly from the kernel (Theorem 4), and sealed windows of a process are independent for a fixed start (Theorem 6). "I would have to listen to you" requires doors whose entry depends on where one comes from. A sealed perspective cannot listen.

**For the quantum side, this means:** for two simultaneous parts, sealing is no-signaling. The One can correlate simultaneous sealed parts more strongly than quantum mechanics allows. Alternating parts, the form of the strong thesis, are independent for a fixed start and only classically correlated under π. The clauses for single parts do not single out the Tsirelson bound. An information principle over several parties can, at least for CHSH correlations: information causality (Pawłowski et al. 2009). So can additional structure, as in Barandes, Hasan and Kagan. These theorems do not say whether a consciousness-based stipulation achieves this.

## Open

- Clause 4, Self-image, is not addressed.
- In infinite systems, for example automata on all of ℤ with noise, genuine transitions are possible. Theorem 9 holds only in the finite case.
- The reference for the environment is stipulated: independent of the window in e(A), and π for the self-share of factors (see the addendum). The equivalence with sealing does not depend on it; the numerical values do.
- Coarse-graining without the Markov property, Barandes's route to quantum structure, is not investigated.
- Whether Theorem 6 is known in general form was not specifically researched.
- That the wall-free rules have no wall for words beyond length 20 either rests on the literature, whose proof of this is only sketched.

## Verification

[A verifier](../../lab/experiments/boundary_criterion/verification/theory.md) who had no part in writing it read every proof and recomputed every number in this note with their own code; all numbers matched. The verifier found two errors: in the first version, Theorem 7 held only for two parts, and the equality case in Theorem 4 was described too weakly. In addition, there was a missing condition (Theorem 6 holds for a fixed start), an outdated statement (the smallest example for Theorem 1 has five states, not six) and several overreaches in the closing section. Everything has been corrected, here and in the [proof appendix](../../lab/experiments/boundary_criterion/proofs/proofs.md).

[A second verifier](../../lab/experiments/boundary_criterion/verification/automata.md) recomputed the [automata part](../../lab/experiments/boundary_criterion/automata/report.md) with their own programs. The recomputation confirmed all 39 shortest wall words together with their minimality, the refutation up to length 12 in all wall-free classes, the classification following Schüle and Stoop, the cycle counts of rule 73 for compartments of up to 20 cells, the deafness on 720 further compartments and the noise values on ten cells. The second verifier corrected three things. In the draft, rule 37 was considered open; the verifier refuted all words up to length 20 and found the traveling wave. The sizes and periods of the rule-73 compartments were sample values; with other seeds, the verifier found compartments of up to 85 cells and periods of up to 582,980. And the statement on the leak under noise held only for the median.

## Addendum of 16 December 2026: what the self-share measures

The work on clause 4 produced a finding that concerns this note without changing any of its theorems. A thermometer in a slow world copies its environment at every step. Every sealed kernel differs from it by at least ½ in total variation in at least one row, and this bound is sharp. Under π the thermometer nevertheless has the self-share e(S) = 1 − h(ε), which tends to 1 as ε → 0.

Under π, then, e measures how well S's state predicts its own future, not how strongly that future depends on it. "Clause 2 becomes a degree" is to be read in this sense. Whoever grounds clause 2 in the thermometer, as the draft of 11 December does, needs a reference that sets the environment independently of the part. With such a product reference the thermometer has self-share 0. Which reference clause 2 should carry is a decision. For windows the note already uses an independent reference; for factors it does not.

Theorem 1, Theorem 8 and the structural part of Theorem 9 are unaffected. The exact boundary depends on no reference: sealed means e = 1, under π as with the product reference. Theorem 9 becomes sharper if anything, since a self-share close to 1 does not mean that the kernel is close to a sealed one. The numerical values of Theorem 9, however, depend on π. In the coupling example little changes: at c = 1, e = 0.7834 under π and 0.7519 with the product reference. The statistics on the maximum criterion have not been recomputed with any other reference.

In substance this is known. Under π the self-share is informational closure in the sense of Bertschinger et al. (2008), and according to Krakauer et al. (2020) closure does not require causal independence. An independent verifier recomputed the example, the bound ½, and the coincidence of the two versions of e = 1.

## Sources

- Abramov, L. M. (1959). The entropy of a derived automorphism. [doi:10.1090/trans2/049/07](https://doi.org/10.1090/trans2/049/07) (not read first-hand)
- Albantakis, L. et al. (2023). Integrated information theory (IIT) 4.0. PLOS Comput. Biol. 19, e1011465. [doi:10.1371/journal.pcbi.1011465](https://doi.org/10.1371/journal.pcbi.1011465)
- Ay, N., Polani, D. (2008). Information flows in causal networks. Adv. Complex Syst. 11, 17–41. [doi:10.1142/S0219525908001465](https://doi.org/10.1142/S0219525908001465)
- Barandes, J. A., Hasan, M., Kagan, D. (2026). Clauser-Horne-Shimony-Holt game, Tsirelson's bound, and causal locality. Phys. Rev. A 114, 022208. [doi:10.1103/xfpf-734d](https://doi.org/10.1103/xfpf-734d)
- Bertschinger, N., Olbrich, E., Ay, N., Jost, J. (2008). Autonomy: An information theoretic perspective. Biosystems 91, 331–345. [doi:10.1016/j.biosystems.2007.05.018](https://doi.org/10.1016/j.biosystems.2007.05.018)
- Bruno, W. J., Yang, J., Pearson, J. E. (2005). Using independent open-to-closed transitions to simplify aggregated Markov models of ion channel gating kinetics. PNAS 102, 6326–6331. [doi:10.1073/pnas.0409110102](https://doi.org/10.1073/pnas.0409110102)
- Chalupka, K., Eberhardt, F., Perona, P. (2016). Multi-Level Cause-Effect Systems. AISTATS. [arXiv:1512.07942](https://arxiv.org/abs/1512.07942)
- Colquhoun, D., Hawkes, A. G. (1987). A note on correlations in single ion channel records. Proc. R. Soc. Lond. B 230, 15–52. [doi:10.1098/rspb.1987.0008](https://doi.org/10.1098/rspb.1987.0008)
- Ekroot, L., Cover, T. M. (1993). The entropy of Markov trajectories. IEEE Trans. Inf. Theory 39, 1418–1421. [doi:10.1109/18.243461](https://doi.org/10.1109/18.243461)
- Geiger, B. C., Temmel, C. (2014). Lumpings of Markov chains, entropy rate preservation, and higher-order lumpability. J. Appl. Probab. 51, 1114–1132. [doi:10.1239/jap/1421763331](https://doi.org/10.1239/jap/1421763331)
- Hoffman, D., Prakash, C., Chattopadhyay, S. (2024). Traces of Consciousness. Preprint. [doi:10.20944/preprints202410.1305.v1](https://doi.org/10.20944/preprints202410.1305.v1)
- hoffman-agents (software, GitHub), Example 13 "Bell test through the headset". [github.com/ben42-01/hoffman-agents](https://github.com/ben42-01/hoffman-agents)
- Jenčová, A., Plávala, M. (2020). Structure of quantum and classical implementations of the Popescu-Rohrlich box. Phys. Rev. A 102, 042208. [doi:10.1103/PhysRevA.102.042208](https://doi.org/10.1103/PhysRevA.102.042208)
- Kac, M. (1947). On the notion of recurrence in discrete stochastic processes. Bull. AMS 53, 1002–1010. [doi:10.1090/S0002-9904-1947-08927-8](https://doi.org/10.1090/S0002-9904-1947-08927-8)
- Kemeny, J. G., Snell, J. L. (1960). Finite Markov Chains. Van Nostrand.
- Krakauer, D. et al. (2020). The information theory of individuality. Theory Biosci. 139, 209–223. [doi:10.1007/s12064-020-00313-7](https://doi.org/10.1007/s12064-020-00313-7)
- Kůrka, P. (1997). Languages, equicontinuity and attractors in cellular automata. Ergod. Theory Dyn. Syst. 17, 417–433. [doi:10.1017/S014338579706985X](https://doi.org/10.1017/S014338579706985X)
- Levin, D. A., Peres, Y. (2017). Markov Chains and Mixing Times, 2nd ed., §5.1. [doi:10.1090/mbk/107](https://doi.org/10.1090/mbk/107)
- Marek, I., Mayer, P. (2002). Aggregation/disaggregation iterative methods applied to Leontev systems and Markov chains. Appl. Math. 47, 139–156. [doi:10.1023/A:1021785102298](https://doi.org/10.1023/A:1021785102298)
- Pawłowski, M. et al. (2009). Information causality as a physical principle. Nature 461. [arXiv:0905.2292](https://arxiv.org/abs/0905.2292)
- Plávala, M., Ziman, M. (2020). Popescu-Rohrlich box implementation in general probabilistic theory of processes. Phys. Lett. A 384, 126323. [doi:10.1016/j.physleta.2020.126323](https://doi.org/10.1016/j.physleta.2020.126323)
- Rosas, F. E. et al. (2024). Software in the natural world: A computational approach to hierarchical emergence. [arXiv:2402.09090](https://arxiv.org/abs/2402.09090)
- Schüle, M., Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. Chaos 22, 043143. [doi:10.1063/1.4771662](https://doi.org/10.1063/1.4771662)
- Trace Institute (2026). A Science of Reality: Observers, Interfaces, and Traces. Whitepaper. [traceinstitute.org](https://traceinstitute.org/papers/Trace-Whitepaper.pdf)
