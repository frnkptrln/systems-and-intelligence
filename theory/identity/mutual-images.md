# Mutual Images: When Two Parts Hold Each Other Without Loss

**Status:** Working note of 24 December 2026, with proofs and exact computations, independently verified with the exceptions named under [Verification](#verification). An agent that had no part in it has read this page against the proofs, the tables and the reports, except for the later additions named there. Not a repository claim.

**Scope:** The note asks what two parts of a world can hold of each other without loss, for finite irreducible Markov chains whose parts are factors (simultaneous parts) or windows (alternating parts), and for two blocks in elementary cellular automata with noise.

**Epistemic status:** The larger part is known or known in its core. Of the 31 statements that the literature check and its supplement cover, 1 is known, 16 are known in their core and 14 were not found in this form, which says nothing about priority. The theorems neither support nor refute the strong thesis, that individual minds are perspectives of a single consciousness.

**Evidence:** [proofs](../../lab/experiments/mutual_images/proofs/proofs.md) · [cellular automata](../../lab/experiments/mutual_images/automata/report.md) · [verification of the theorems](../../lab/experiments/mutual_images/verification/theory.md) · [verification of the automata study](../../lab/experiments/mutual_images/verification/automata.md) · [literature check](../../lab/experiments/mutual_images/literature.md) · [Lean proofs](../../lab/experiments/mutual_images/lean/README.md) · [overview and reproduction](../../lab/experiments/mutual_images/README.md)

The image that one part carries of another is what its state says about the state of the other, at a fixed offset in time or, for windows, at the last visit. If it determines that state, the image is lossless, and the part holds the other. In one direction this is possible even in a world that generates randomness; a simultaneous part that holds an earlier state of another is open, that is, its environment can change its future, unless the state of the other follows from its own at the same time. Two simultaneous parts whose offsets do not add up to zero hold each other only in a periodic world, as readings of one clock. Two windows can hold each other's last visit in an aperiodic world with randomness as well. In both cases, what a part receives already follows from its own past.

In elementary cellular automata with noise, no image is lossless; if the rule depends on both neighbors, adjacent blocks carry lossy images of each other in both directions.

## At a glance

The terms are defined below. The theorem numbers refer to the [proof appendix](../../lab/experiments/mutual_images/proofs/proofs.md).

| Image | Lossless | Theorem |
| --- | --- | --- |
| Of another part, same time | if and only if the other is a coarsening of the holder; never between free parts | 3.1 |
| Of another part, offset k ≥ 1 | if and only if no state of the holder can be reached in k steps from two different states of the other; possible with randomness | 2.1 |
| Of any part, offset k ≠ 0, strictly positive kernel | never | 2.1(e) |
| Two simultaneous parts of each other, round trip not zero | only as delayed, renamed readings of one clock; never in an aperiodic world | 2.3 |
| Two free parts with q states each, positive round trip | only with a round trip of at least q steps; exactly q only for even q | 2.6 |
| Two windows, each of the other's last visit | possible in an aperiodic world with randomness; the exit states then run on a deterministic cycle | 6.2 |
| Two windows that cover the world, each of the other's whole last sojourn | if and only if the world is a deterministic cycle | 6.3 |

## The question

The draft definition of information for a part, of 11 December, had one consequence from the start: access to another perspective runs only through differences that cross the boundary, "I would have to listen to you" ([definition](../../lab/experiments/boundary_criterion/README.md#definition)). [The Self-Image](the-self-image.md#open) left open whether two open parts can represent each other losslessly. This note takes up both. When can one part hold the state of another without loss, and when can two hold each other? What does it cost the part that holds, in memory of itself and in dependence on itself? What of the other stays out of reach of every image? And what does this mean for the strong thesis: there is a single consciousness, and individual minds are its perspectives?

## Framework and definitions

The framework is that of [The Boundary Criterion](the-boundary-criterion.md) and [The Self-Image](the-self-image.md): a finite irreducible Markov chain with state Xₜ, kernel K and stationary distribution π. An intervention sets the full world state; "under π" means in the stationary process. The entropy rate h(K) is the randomness that the world generates per step; if it is zero, the world is a deterministic cycle. The kernel is strictly positive if every state can be reached from every state in one step.

- **Clock.** A clock grows by one at every step, modulo its length. The longest is the phase; its length is the period of the world, and every clock is a function of it (Lemma 1.3). With period 1 the world is aperiodic.
- **Simultaneous parts.** Y¹ₜ and Y²ₜ are the states of two parts, each a function of the world state with at least two values. If the state of one follows from that of the other at the same time, it is a coarsening of the other. Two parts are free if every combination of their states occurs. In product form, the world state consists of both and a rest Rₜ, and every combination occurs; without a rest, the world is closed. The same words are used for more than two parts.
- **Windows.** Two windows are disjoint nonempty sets of world states. The last visit of a window is the state in which the world was last there. A sojourn comprises the visits of one window between two visits of the other; its last state is the exit state.
- **Image, loss, holding.** Entropies H and mutual informations I are in bits. The image that part 1 carries of part 2 at offset k is what its state Y¹ₜ₊ₖ says about Y²ₜ; its loss is H(Y²ₜ | Y¹ₜ₊ₖ) under π. If the loss is zero, the image is lossless: Y²ₜ is a function of Y¹ₜ₊ₖ, and part 1 holds part 2 at offset k, an earlier state for k ≥ 1, a later one for k < 0. If part 2 also holds part 1, at offset l, they hold each other, and k + l is the round trip. For windows there is no fixed offset: the image is what the state at a visit says about the other window's last visit.
- **Open, news.** A part is sealed if no difference in its environment, the world state apart from the part itself, changes its future under intervention; otherwise it is open and hears its environment. A part carries news if its past path does not fix its next state. It carries none exactly when it is a function of the phase (Lemma 1.4). For windows, the sequence of exit states counts.

In product form, a lossy image after k ≥ 1 steps has a degree, with the rest held fixed (G) or averaged out (F); the proofs write W and W̄:

$$
G_k \;=\; I\big(Y^1_{t+k};\,Y^2_t \mid Y^1_t, R_t\big), \qquad F_k \;=\; I\big(Y^1_{t+k};\,Y^2_t \mid Y^1_t\big)
$$

The distribution from which the world state is set is the reference, a stipulation. A product reference sets the two parts and the rest independently and leaves out no state; under it, F ≤ G. Under π, F is an observed dependence, not an image under intervention.

## Simultaneous parts

**Theorem 3.1 (same time).** Part 1 holds part 2 at offset 0 if and only if part 2 is a coarsening of part 1. Two parts that hold each other at the same time are one part under two names; free parts never do.

**Theorem 2.1 (one direction).** Part 1 holds part 2 at offset k ≥ 1 if and only if no state of part 1 can be reached in k steps from world states in which part 2 differs. Only which transitions are possible counts, not their probabilities; in product form, lossless under π therefore means lossless under every product reference.

- **Possible with randomness and news.** In a thermometer, part 2 is a bit that flips with probability ε at every step, and part 1 takes over its previous value. Part 1 holds part 2 at offset 1 for every ε, and part 2 carries h(ε) bit of news per step, the entropy of the flip.
- **Not for sealed parts.** At an offset k ≥ 1, a sealed part holds at most its own coarsenings.
- **Not with a strictly positive kernel.** No part then holds any part at an offset k ≠ 0, not even itself (2.1(e)).

**Theorem 2.3 (each other).** Two parts that hold each other have the same number of states, and each is a renamed copy of the other, shifted in time. A round trip that is not zero has further consequences:

- Both read one clock. They are functions of the phase, their joint process is periodic, and neither carries news. In an aperiodic world this does not occur.
- If the two divide the world states differently, both are open.
- The world may still generate randomness, but only among states of the same phase, which neither part distinguishes; an example with four states has h(K) = 1/3 bit.

Reading one clock is not enough to hold each other. If the round trip is zero, none of the consequences holds in general: in the thermometer, part 1 holds the previous state of part 2 and part 2 the next state of part 1, the world is aperiodic, and both carry news.

**Theorems 2.4 to 2.8 (free parts).** Free parts that hold each other at the offsets (1, 1) are two bits in the twisted swap (a, b) → (b, ¬a) or in its mirror image (2.4). If two free parts with q states each hold each other, a positive round trip takes at least q steps, whatever the rest of the world does; exactly q steps occur for every even q and for no odd q (2.5, 2.6). A closed world whose two parts hold each other with a round trip that is not zero is a deterministic cycle through all q² states (2.5). Its smallest positive round trip can be any multiple of q that divides q², except q itself for odd q and 4 for two bits, and the offsets that occur are known (2.7, 2.8).

**Theorems 7.1 to 7.6 (N parts).** If N parts all hold each other, with at least one round trip that is not zero, they read one periodic sequence at N positions; the offset at which one part holds another is the difference of their positions, up to multiples of the smallest positive round trip (7.1). Such worlds exist for every N ≥ 2 and every number q ≥ 2 of states per part, built from de Bruijn sequences (7.2). If the world consists of the N parts alone, every positive round trip takes at least $q^{N-1}$ steps (7.3). For N ≥ 3 the bound is attained for every number of parts and states, with a single exception, three bits, that is, three parts with two states each (7.4, 7.5). For every N ≥ 3 the smallest positive round trip is the same for every pair of parts, $e\,q^{N-1}$ with a divisor e of q; every divisor occurs, except e = 1 for three bits (7.6). One way to attain the bound is a rotation: each part takes over the state of the next, and the last one that of the first plus 1, modulo q. If every prime factor of N divides q, there is a cycle through all world states in which this happens every $q^{N-1}/N$ steps; for two bits it is the twisted swap.

## Windows

Except where an intervention is named, these statements hold under π.

**Theorem 6.1 (the last visit).** What a state a of window 1 says about the last visit of window 2 is the distribution of the first state of window 2 that the time-reversed chain reaches from a. The image is lossless if and only if, for every a, all paths into a have the same last state in window 2. If a lossless image takes at least two values, the window that holds it is open. In one direction, what is held can be news; an example has four states.

**Theorem 6.2 (each other).** If two windows hold each other's last visit, each exit state of one is followed by exactly one exit state of the other, and together these form a deterministic cycle. At every visit, the other's last visit is a function of the window's own previous exit state: no news crosses. The world itself may be aperiodic and generate randomness. If both images take at least two values, the world has at least four states. An example with four is the cycle a₁ → b₁ → a₂ → b₂ → a₁ that stays in a₁ with probability ½. The windows {a₁, a₂} and {b₁, b₂} hold each other's last visit, and h(K) = 0.4 bit.

**Theorem 6.3 (the whole last sojourn).** If two windows together cover the world, and each holds at every visit the whole last sojourn of the other including its duration, the world is a deterministic cycle. With a rest beside the windows this fails: if the randomness lies in a waiting time outside both, both can hold the whole sojourn.

**Theorem 5.4(e) (the inside of a sojourn).** What a window goes through during a sojourn, and how long it lasts, reaches the other window, and everything after the sojourn, only through the exit state.

## What an image costs

This section is about simultaneous parts, in product form where flows are concerned.

**Memory (2.2, 2.3(h), 4.1).** If a part holds another with the same number of states, its state is a renamed copy of the other, and it says about its own earlier state exactly what the other's state said about it at that time, I(Y¹; Y²). If the two are independent under π, that is nothing: the image replaces the part's own state and is not added to it. For any two parts and any offsets, lossless or not, the two losses together are at least what either part forgets about itself over the round trip:

$$
H(Y^2_t \mid Y^1_{t+k}) \;+\; H(Y^1_t \mid Y^2_{t+l}) \;\ge\; H(Y^i_t \mid Y^i_{t+k+l}), \qquad i = 1, 2
$$

Self-memory, I(Y¹ₜ₊ₖ; Y¹ₜ), is what a part's state says about its own earlier state. Together with the image of the other, F or G, it is at most the entropy of the state reached after k ≥ 1 steps (4.1).

**Flow (4.2).** The inflow of a part is I(Yₜ₊₁; Xₜ | Yₜ), what the world state says about its next state beyond its present one; the outflow of part 2 is the inflow of its environment. Neither measure obeys all the bounds. Under π, after k ≥ 1 steps:

- G is at most k times the inflow of part 1 and k times the outflow of part 2. It can exceed the directed information from part 2 to part 1 (the sum over the k steps of what the past of part 2 says about the next state of part 1, given part 1's own past): if part 2 is a fair coin and part 1 becomes its sum modulo 2 with a second fair coin in the rest, a one-time pad, G is 1 bit and the directed information 0.
- F is at most the directed information and k times the inflow of part 1. It can exceed k times the outflow of part 2, for example if both parts read one source and do not hear each other.
- k times the direct flow, which is G after one step, bounds neither, because the rest can relay.

**Time (4.3).** The self-share e = I(Yₜ₊₁; Yₜ) / I(Yₜ₊₁; Xₜ), taken under π, is the share of what the world state says about a part's next state that the part's present state says already. If part 1, with self-share e and a positive inflow, holds part 2 at an offset k ≥ 1, then under π

$$
k \;\ge\; \frac{H(Y^2 \mid Y^1)}{(1-e)\; I(Y^1_{t+1};\,X_t)}
$$

The bound is sharp. A high self-share alone does not mean that a full image takes long: the thermometer with ε = 1/1000 has e = 0.988592 and holds the other after one step.

## What stays private

For simultaneous parts in product form, two states of part 2 are **never separated** by part 1 if setting the one or the other gives the whole future path of part 1 the same distribution, for every state of part 1 and of the rest. Such states form classes. Which state of its class is present is private for part 1, and the entropy of this, given the class, is the private share (5.1).

Under every product reference, every image that part 1 carries in a later state or in its whole path loses at least the private share (5.3). For the dependence observed under π this does not hold: through correlation, the state of a part can carry information about something that is private for it. If part 1 holds part 2 at an offset k ≥ 1, nothing is private for it; if part 1 is sealed, everything is (5.4).

Five degrees of privacy form a chain, from the strongest to the weakest. Each implies the next, and none of the implications can be reversed (5.2):

1. Part 2 is mute: its environment does not hear it.
2. Some sealed part of the world contains part 1 and does not distinguish the states of part 2.
3. No two states of part 2 are ever separated: part 2 is entirely private for part 1.
4. No single later state of part 1 carries an image of part 2: G is zero for every k ≥ 1.
5. The same with the rest averaged out: F is zero for every k ≥ 1, under one fixed product reference.

## Correlation without an image

The hull of a part is the smallest sealed part of the world that contains it. Two parts are independent under π if their hulls are free and move independently (8.1(a)). It follows where a correlation of free parts can come from:

- **Without a rest:** one part hears the other, or both share randomness in the same step (8.1(c)).
- **In networks,** where each coordinate draws its next value from the present world state with randomness of its own: there is a directed path of dependencies between the two parts, or they have a common ancestor (8.1(b)).
- **With a rest** there is a further way: one part shares randomness with the rest in one step, and the other hears the rest later (8.1(d)). In an example with three bits, the two states at the same time are correlated with 0.0229198 bit, although no difference ever passes from one part to the other.

Parts that are not free can also be correlated through a common coarsening.

## Automata: two blocks on a ring

In an elementary cellular automaton, the next value of a cell, 0 or 1, follows from its own value and those of its two neighbors. Rules that turn into each other by reflection or by exchanging 0 and 1 form a class, named after its smallest rule number. Everything was computed exactly from the transition law, without sampling and in floating point, for all 88 classes on rings of 6 to 12 cells. After each step, each cell flips independently with probability ε = 0.001, 0.01 or 0.1. The parts are two blocks of m = 2 or 3 cells, with d cells between them on one side and d′ ≥ d on the other; both gaps together are the rest. F and G were computed for k = 1 to 24 under two product references: the uniform distribution u, and π⊗, the product of the marginals of π on the two blocks and the rest. Under u, rings of 14 and 16 cells were added. Unless stated otherwise, the numbers are for 12 cells, m = 2 and ε = 0.01. The exact zeros named here are proved for every ε between 0 and 1/2.

A class **carries a mutual image** here if the largest F under u over k = 1 to 24 exceeds 0.01 bit in both directions. Threshold and maximum are stipulations. F also reads the block's own earlier state, whereas "holding" asks the later state alone.

**Near blocks carry images of each other.** For adjacent blocks (d = 0, d′ ≥ 1), the image after one step under u is λ\_r(1 − h(ε)) in one direction and λ\_l(1 − h(ε)) in the other, for F as for G; λ\_l and λ\_r are the fractions of neighborhoods in which the rule depends on the left or the right neighbor. All 78 classes whose rule depends on both neighbors therefore carry a mutual image, with at least 0.229 bit per direction. With the gap it becomes rarer. The number of classes with a mutual image, for m = 2:

| Ring, noise, offsets | d = 0 | d = 1 | d = 2 | d = 3 | d = 4 |
| --- | --- | --- | --- | --- | --- |
| 12 cells, ε = 0.001, k ≤ 24 | 82 | 74 | 58 | 51 | 54 |
| 12 cells, ε = 0.01, k ≤ 24 | 82 | 74 | 53 | 42 | 46 |
| 12 cells, ε = 0.1, k ≤ 24 | 80 | 42 | 8 | 7 | 10 |
| 16 cells, ε = 0.01, through the gap alone, k ≤ d′ | 78 | 62 | 33 | 14 | 5 |

The counts depend on ring, threshold, offsets, measure and reference. On a ring, the second image can also have come the other way round, which takes more than d′ steps. On 12 cells this way is shortest at d = 4, where both gaps are equal, and the count rises again there. The last row excludes it.

**It is never lossless.** Noise on every cell makes the kernel strictly positive (2.1(e)). Self-memory and the image of the other are together at most m(1 − h(ε)) (4.1). Under u, at ε = 0.001 and 0.01 and on rings with an even number of cells, the shifts (rules 15 and 170) with d = d′ come closest to a lossless mutual image, measured by F or by the later state alone. The blocks swap their contents: 0.971 of the block on 6 cells at ε = 0.001 after 3 steps, and 0.684 on 12 cells at ε = 0.01 after 6 steps. At ε = 0.1 on 12 cells, other classes lead. Measured by G, rule 90 with adjacent blocks is ahead on 12 cells at ε = 0.01, with 0.809 after 2 steps.

**One-way images.** In seven classes, the rule depends on one neighbor only. Influence then moves in one direction, at most one cell per step. The block that lies downstream across the gap of d cells carries an image of the other, first after d + 1 steps (G). The other block can be reached only the long way round the ring, across d′ cells, so its image is exactly zero for k ≤ d′. Downstream, G stays exactly positive for all computed k ≤ 24 in the classes 3, 12, 34 and 136; in the other three, 15, 60 and 170, it is exactly zero again at some later offsets.

**Correlation and image.** In the classes 23, 77, 178 and 232, two blocks at distance d = 1 are correlated with 0.643 bit under π, while F and G stay below 0.11 bit under both references and for all k ≤ 24. Other references can give more: a product reference that nearly fixes the rest and the block's own state gives about 1 bit. For adjacent blocks the bound does not hold; there, 0.751 bit of correlation stand beside an image of 0.460 bit under u. Given the rest, 0.0023 bit of the correlation at d = 1 remain: what the two blocks have in common is also in the rest.

**Encrypted images.** In the rules 60, 90, 105 and 150, whose new cell is a sum modulo 2, F under u is exactly zero at every offset in 78 of 280 cases (rule, ring, block size, gap and direction; for d = d′ only one direction counts), while G becomes positive, up to 2.709 bit (rules 105 and 150, m = 3, ε = 0.001, d = 2). The other block's state arrives as if encrypted with a one-time pad whose key the rest holds. In the rules 30, 45, 106 and 154, the same occurs only at single offsets; a sufficient condition is proved and covers all 244 offsets found.

**Privacy.** With noise, a block is entirely private only in the sealed classes 0, 51 and 204. Without noise, a block is private in a state of the other cells if none of its contents changes the later course of the other block. For d = 3 or 4, this holds in every state in the 15 equicontinuous classes, in more than half of the states in 23 of the 24 almost equicontinuous classes (the exception is rule 73), and in at most 12.6% of the states in the other 49. The first two groups are the classes with [walls](the-boundary-criterion.md#automata).

**Self-share.** A high self-share under π and a mutual image occur together: for m = 3, rule 7 has e = 0.910 and, at d = 0, a mutual image of 0.661 bit under π⊗ (0.588 bit under u). Only for the self-share measured under u is an upper bound proved for classes with an image, 1 − 1/(2m) ([The Self-Image](the-self-image.md#automata-the-trade-off-depends-on-the-reference)).

## What is known and what was not found

An agent that had no part in the note made the [literature check](../../lab/experiments/mutual_images/literature.md); another added a [supplement](../../lab/experiments/mutual_images/literature.md#supplement-24-december-2026) for the statements written after it. "Known in its core" means that the step that carries the statement is in the literature, with a different wording or framework; "not found" says only what the search produced. The table groups statements and leaves out 1.2 (not found, elementary), 1.3 and 8.2 (known in their core); the check has a verdict for each.

| Statement | Status | Reference |
| --- | --- | --- |
| Losslessness depends only on the possible transitions; one part holds another (1.1, 2.1(a)–(d)) | known in its core | Shannon 1956; Breuer 1995 |
| A strictly positive kernel leaves no image lossless (2.1(e)) | known, in the language of common information | Yu and Tan 2022 |
| A part carries no news exactly when it is a function of the phase (1.4) | known in its core | Daon 2013; Blackwell and Freedman 1964 |
| Two parts that hold each other with a nonzero round trip read one clock (2.3) | known in its core, not found as a theorem about two parts | Bradley 2005; Daon 2013 |
| Parts that hold each other at the same time are one part (3.1) | known | Wolpert 2008 |
| Offsets (1, 1), closed worlds, N positions (2.4, 2.5, 7.1, 7.3) | not found in this form, the closed worlds are known | Cooper and Graham 2004 |
| Round trip of free parts beside any rest; its tie to the offset in closed worlds of two parts (2.6, 2.7) | not found in this form, the parity step is known | Wanless 2007 |
| Each of N parts holds each (7.2) | construction known, reading not found | Martin 1934; de Bruijn 1946 (q = 2); Cooper and Graham 2004 |
| The bound of 7.3 is attained (7.4) | known in its core for q = 2 and N ≥ 4, as self-dual sequences; the condition that excludes three bits not found | Etzion 2025a, 2025b; Cooper and Graham 2004 |
| Which round trips occur in closed worlds whose parts all hold each other, for every q and N (2.8, 7.5, 7.6) | not found in this form beyond the row above; known at which offsets two parts can hold each other in a closed world at all | Cooper and Graham 2004 |
| Cost in memory (2.2, 2.3(h), 4.1) | known in its core: 2.2 and 2.3(h) are the triangle inequality of conditional entropy; the reading as a replacement not found | Rajski 1961; Lizier, Prokopenko and Zomaya 2014 |
| Flow bounds (4.2(a)–(d), (f)) | (a) known, the others known in their core | Massey 1990; Xu and Raginsky 2017 |
| Averaged image and outflow (4.2(e)); delay bound (4.3) | not found in this form; for 4.2(e) the phenomenon is known, for 4.3 the kind of bound, time at least information divided by inflow | related: Raginsky 2011; Xu and Raginsky 2017 |
| Privacy (5.1, 5.3, 5.4); chain of five degrees (5.2) | known in its core; the chain not found as a whole | Goguen and Meseguer 1982; Focardi and Gorrieri 1995 |
| Last visit through time reversal (6.1) | known in its core, criterion for losslessness not found | Mijatović and Vysotsky 2020 |
| Two windows hold each other (6.2, 6.3) | not found in this form | related to 6.2: Colquhoun and Hawkes 1987 |
| Sources of correlation (8.1(a)–(c)) | known in its core, for networks known; disputed as a general principle | Niemiro and Rajkowski 2023; Hitchcock and Rédei 2020 |
| Randomness shared between a part and the rest (8.1(d)) | known in its core, the example not found | Eichler 2012 |
| Encrypted images in additive automata | principle known, occurrence not found | Shannon 1949 |

The check found no computation like the one above, two blocks in all 88 classes with an image under intervention. Cassiano and Barbosa (2014) have the same setting and measure total correlation, not an image. Two findings of the automata section are known in their core: with noise no image is lossless, and one-way images are exactly zero until the ring closes.

## What this means for the strong thesis

In the strong thesis, perspectives have the form of windows: one process, many windows. The note does not assume the thesis. What follows from the theorems:

- **"I would have to listen to you" is a theorem for lossless images, in both forms.** A simultaneous part that holds an earlier state of another is open, unless the other is its own coarsening (2.1); a window whose lossless image takes at least two values is open (6.1). Under intervention, a sealed perspective carries no image of another that is free of it, not even a lossy one (5.4).
- **Two perspectives can hold each other.** Simultaneous parts with a round trip that is not zero can do so only in a periodic world (2.3). For windows, the form of the thesis, this condition does not apply (6.2). Neither form needs a world without randomness.
- **What passes between them is limited.** In both cases neither perspective carries news: what one receives from the other is already fixed by its own past path, for windows by its own previous exit state. A perspective that carries news can be held by another, but under these conditions not mutually (2.3, 6.2, 6.3).
- **Something can stay outside.** Outside both images of two windows stays what the exit state does not fix of the duration and the inside of a sojourn (5.4(e)). Only in a deterministic cycle can two windows that make up the world each hold the whole last sojourn of the other (6.3).
- **Correlation is not access.** Two perspectives can be correlated under π without either carrying an image of the other under intervention (8.1).

What does not follow: no theorem speaks of experience, and the theorems neither support nor refute the strong thesis. Everything is proved for finite irreducible chains only. Whether a deterministic exchange of exit states should be called "knowing each other" is not decided; for two windows, mutual losslessness allows no more. The image that the whole has of itself is not treated. That holding, hearing and privacy are defined here as properties of a dynamics speaks neither for information nor for consciousness as fundamental; the note does not decide that question.

## Open

- **Windows.** A lower bound for the two losses together, as 2.3(h) gives it for simultaneous parts, is missing; so is a degree for the image of the last visit under intervention. More than two windows are not treated.
- **Round trips.** For closed worlds whose parts all hold each other it is settled which round trips occur (2.8, 7.5, 7.6). It is open in general at which positions three or more parts can make up such a world; Cooper and Graham (2004) list them for three to five bits and for three parts with three states. If they attain the bound $q^{N-1}$, all positions differ by multiples of q (7.4), but not every such choice occurs: for five bits, 15 of the 35 possible sets of positions do. Beside a rest, it is open which round trips of free parts occur; the positive ones take at least q steps (2.6).
- **Privacy and self-share.** A measure of "almost private" is missing. The bound of 4.3 holds for the self-share under π; for product references no such bound is proved.
- **Framework.** Infinite systems, worlds without the Markov property, and description lengths are not treated.
- **Automata.** Windows and larger blocks are not computed. Whether the sufficient condition for encrypted images covers all cases on larger rings is open, and the sources of the correlation in the classes 23, 77, 178 and 232 have not been separated.
- **Literature.** For two windows (6.2, 6.3), the works on aggregated Markov chains were read only in excerpts or abstracts, and the search for 2.8 and 7.6 was thin; the supplement names the five full texts that would settle most.

## Verification

Proofs, code and data of a first version of 16 December 2026 are lost; the question, the text of the automata section, a table of the literature status and a list of sources survived. The theory and the automata study were worked out again on 23 and 24 December, and each was checked by a separate agent that had no part in writing it.

**Theorems.** [The verifier](../../lab/experiments/mutual_images/verification/theory.md) followed every proof line by line and recomputed the statements on small chains with its own code. In the proofs of the 21 theorems and three lemmas it had before it, it found no error. Beside the proofs it found eight errors, one gap and 14 imprecisions, most of them in conclusions that the text drew in words; one error lay in the claim of a theorem itself (5.2). The most important: the list of the sources of correlation was incomplete for worlds with a rest (8.1), all flow bounds had been ascribed to one measure (4.2), and "news" had no uniform definition (1.4, 2.3). All are corrected. The verifier settled three open points itself, among them Theorem 2.6, whose proof the author of the proofs checked in turn. It re-read every changed or added passage of the corrected version and found all theorems and proofs correct.

**Theorems 2.8, 7.5 and 7.6** came after that. A reader who had no part in writing them followed the proofs line by line and tested the theorems with separate programs; no gap was found. The author of the literature supplement had reached 7.5 independently and read its proof as well, with the same result.

**Automata.** [The second verifier](../../lab/experiments/mutual_images/verification/automata.md) recomputed all 24 numerical values that had survived from the first version, with its own code; all agree. It found one error, two gaps and six imprecisions. The error: the report took the image with the flow to be lasting in all seven one-way classes. All findings are worked in; none of the 24 values changed. Six stipulations, such as the threshold and the reference, had to be inferred from the surviving numbers.

**Lean.** What this page says under Theorems 2.1, 2.3 to 2.6, 3.1, 6.1 to 6.3, 7.1 and 7.3, and about the phase, news and three bits (1.3, 1.4, 7.4), is also stated and proved in the proof assistant Lean 4, as far as it depends only on which transitions are possible. The statements held; only the word "nonempty" had been missing in the definition of windows on this page, and without it 6.3 is false. Not in Lean: everything that contains a probability or an entropy (Lemma 1.1, which reduces losslessness to the possible transitions; the entropy rate, by which the proofs define news; 2.2, 2.3(h), 4.1 to 5.4, the distribution in 6.1, 8.1 and 8.2; all numbers in bits), the example of 6.1, Theorems 2.7, 2.8, 7.2, 7.5 and 7.6, the other cases of 7.4, and the automata. Lean checks proofs, not whether its statements say what this page says. The [overview](../../lab/experiments/mutual_images/lean/README.md) sets each statement beside the sentence it stands for and names the differences. A reader who had no part in writing the statements compared them with this page and the proofs and found none that says something else.

**This page** began as a shorter English version of a German note that is not in this repository. A third agent compared that note with the proofs, the report, both verifications and the literature check and found 26 points, one false statement among them; they are corrected. A further agent read this page against the proofs, the tables, both verifications and the literature check, recomputed the numbers of the automata section and the small examples with its own code, and read the last corrections of the proofs and of the automata report. Its findings are worked in. It did not have before it what the page now says about Theorems 2.8, 7.5 and 7.6, about Lean and from the literature supplement; the first two were read by the readers of those parts.

**Nobody has checked** the derivations that the literature supplement marks as its own or, with separate code, the counts over random families in the proofs and the walls. Of all verdicts on the literature, only three (2.3, 6.2, 7.2) were compared with it a second time; for 6.2 the cited source could not be opened. No independent reader has compared this page as a whole with the proofs since the later additions. The two verifiers and the readers of the German note and of this page are agents of one and the same model, and the later readers are agents too, so shared blind spots are not excluded. As of 24 December 2026 no human has read Theorems 2.8, 7.5 and 7.6 or the Lean statements; the reports mention no check of the rest by a human.

## Sources

The literature check compared the entries that have a DOI with the records at Crossref on 24 December 2026, without opening the DOI addresses, and states how far each source was read, most of them in excerpts. Nobody in this work read Blackwell and Freedman (1964), Focardi and Gorrieri (1995), Martin (1934) or Rajski (1961); of Colquhoun and Hawkes (1987) only the abstract was read.

- Blackwell, D., Freedman, D. (1964). The tail σ-field of a Markov chain and a theorem of Orey. Ann. Math. Stat. 35(3), 1291–1295. [doi:10.1214/aoms/1177703284](https://doi.org/10.1214/aoms/1177703284)
- Bradley, R. C. (2005). Basic properties of strong mixing conditions. A survey and some open questions. Probab. Surv. 2, 107–144. [doi:10.1214/154957805100000104](https://doi.org/10.1214/154957805100000104)
- Breuer, T. (1995). The impossibility of accurate state self-measurements. Philosophy of Science 62(2), 197–214. [doi:10.1086/289852](https://doi.org/10.1086/289852)
- de Bruijn, N. G. (1946). A combinatorial problem. Nederl. Akad. Wetensch. Proc. 49, 758–764. (volume and pages after the list of his publications at TU Eindhoven)
- Cassiano, K. K., Barbosa, V. C. (2014). Information integration in elementary cellular automata. [arXiv:1410.7584](https://arxiv.org/abs/1410.7584)
- Colquhoun, D., Hawkes, A. G. (1987). A note on correlations in single ion channel records. Proc. R. Soc. Lond. B 230(1258), 15–52. [doi:10.1098/rspb.1987.0008](https://doi.org/10.1098/rspb.1987.0008)
- Cooper, J. N., Graham, R. L. (2004). Generalized de Bruijn cycles. Ann. Comb. 8(1), 13–25. [doi:10.1007/s00026-004-0201-y](https://doi.org/10.1007/s00026-004-0201-y)
- Daon, Y. (2013). Bernoullicity of equilibrium measures on countable Markov shifts. Discrete Contin. Dyn. Syst. 33(9), 4003–4015. [doi:10.3934/dcds.2013.33.4003](https://doi.org/10.3934/dcds.2013.33.4003)
- Eichler, M. (2012). Graphical modelling of multivariate time series. Probab. Theory Relat. Fields 153(1–2), 233–268. [doi:10.1007/s00440-011-0345-8](https://doi.org/10.1007/s00440-011-0345-8)
- Etzion, T. (2025a). On de Bruijn array codes—Part I: Nonlinear codes. IEEE Trans. Inf. Theory 71(2), 1434–1449. [doi:10.1109/TIT.2024.3518434](https://doi.org/10.1109/TIT.2024.3518434)
- Etzion, T. (2025b). Binary and non-binary self-dual sequences and maximum period single-track Gray codes. [arXiv:2512.09655](https://arxiv.org/abs/2512.09655)
- Focardi, R., Gorrieri, R. (1995). A classification of security properties for process algebras. J. Comput. Secur. 3(1), 5–33. [doi:10.3233/JCS-1994/1995-3103](https://doi.org/10.3233/JCS-1994/1995-3103)
- Goguen, J. A., Meseguer, J. (1982). Security policies and security models. Proc. 1982 IEEE Symposium on Security and Privacy, 11–20. [doi:10.1109/SP.1982.10014](https://doi.org/10.1109/SP.1982.10014)
- Hitchcock, C., Rédei, M. (2020). Reichenbach's common cause principle. Stanford Encyclopedia of Philosophy. [plato.stanford.edu/entries/physics-Rpcc](https://plato.stanford.edu/entries/physics-Rpcc/)
- Lizier, J. T., Prokopenko, M., Zomaya, A. Y. (2014). A framework for the local information dynamics of distributed computation in complex systems. In: Guided Self-Organization: Inception, Springer, 115–158. [doi:10.1007/978-3-642-53734-9\_5](https://doi.org/10.1007/978-3-642-53734-9_5)
- Martin, M. H. (1934). A problem in arrangements. Bull. Amer. Math. Soc. 40(12), 859–864. [doi:10.1090/S0002-9904-1934-05988-3](https://doi.org/10.1090/S0002-9904-1934-05988-3)
- Massey, J. L. (1990). Causality, feedback and directed information. Proc. ISITA-90, 303–305. [preprint](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI532.pdf) (pages not confirmed)
- Mijatović, A., Vysotsky, V. (2020). Stationary entrance Markov chains, inducing, and level-crossings of random walks. [arXiv:1808.05010](https://arxiv.org/abs/1808.05010)
- Niemiro, W., Rajkowski, Ł. (2023). Local dependence graphs for discrete time processes. PMLR 213, 772–790. [proceedings.mlr.press/v213/niemiro23a](https://proceedings.mlr.press/v213/niemiro23a.html)
- Raginsky, M. (2011). Directed information and Pearl's causal calculus. Allerton 2011, 958–965. [doi:10.1109/Allerton.2011.6120270](https://doi.org/10.1109/Allerton.2011.6120270)
- Rajski, C. (1961). A metric space of discrete probability distributions. Inf. Control 4(4), 371–377. [doi:10.1016/S0019-9958(61)80055-7](https://doi.org/10.1016/S0019-9958%2861%2980055-7)
- Shannon, C. E. (1949). Communication theory of secrecy systems. Bell Syst. Tech. J. 28(4), 656–715. [doi:10.1002/j.1538-7305.1949.tb00928.x](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x)
- Shannon, C. E. (1956). The zero error capacity of a noisy channel. IRE Trans. Inf. Theory 2(3), 8–19. [doi:10.1109/TIT.1956.1056798](https://doi.org/10.1109/TIT.1956.1056798)
- Wanless, I. M. (2007). Transversals in Latin squares. Quasigroups Related Systems 15, 169–190. [arXiv:0903.5142](https://arxiv.org/abs/0903.5142)
- Wolpert, D. H. (2008). Physical limits of inference. Physica D 237(9), 1257–1281. [doi:10.1016/j.physd.2008.03.040](https://doi.org/10.1016/j.physd.2008.03.040)
- Xu, A., Raginsky, M. (2017). Information-theoretic lower bounds for distributed function computation. IEEE Trans. Inf. Theory 63(4), 2314–2337. [doi:10.1109/TIT.2017.2664813](https://doi.org/10.1109/TIT.2017.2664813)
- Yu, L., Tan, V. Y. F. (2022). Common information, noise stability, and their extensions. Found. Trends Commun. Inf. Theory 19(2), 107–389. [doi:10.1561/0100000122](https://doi.org/10.1561/0100000122)
