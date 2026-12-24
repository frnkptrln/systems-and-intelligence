# Mutual images in Lean

Most of the theorems of the note [Mutual Images](../../../../theory/identity/mutual-images.md) that depend only on which transitions of the world are possible, stated and proved in Lean 4; the rest is listed under [Not formalized](#not-formalized). The project uses nothing but Lean itself, no Mathlib and no other library.

Lean checks that the proofs prove the statements. It does not check that the statements say what the note says. For that reason the statements stand in three files without proofs, and the tables below set each one beside the sentence it stands for.

**Result.** All 33 statements are proved. The sentences of the note held, with one hypothesis missing on the page: it did not say that windows are nonempty, while the proofs do (1.2). Without it Theorem 6.3 is false: if window 1 is the whole world and window 2 is empty, no visit has a last sojourn to hold, and the world can be any irreducible chain. The word has been added to the note.

**State, 24 December 2026.** A reader who had no part in writing them has read the statement files against the note and the proofs; none says something other than they do. The same reader has tested the definitions for two parts and two windows against the stationary chain, on all irreducible relations on 2, 3 and 4 states, without a mismatch. No human has read the statements.

## What is formalized

The note's world is a finite irreducible Markov chain. By Lemma 1.1 of the [proofs](../proofs/proofs.md), whether a part holds another depends only on the support of the kernel, that is, on the relation that says from which state to which state a step is possible. The Lean files start from this relation:

- **World.** A finite nonempty set of states with a relation `step`, irreducible: from every state to every state there is a path of at least one step. A world with a single state therefore has the step from this state to itself, as under a stochastic kernel; it has no parts, because a part has at least two values. Every irreducible kernel gives such a relation, and every such relation comes from an irreducible kernel.
- **Holding.** "Part 1 holds part 2 at offset k" is the condition of Lemma 1.1, for every integer k. Negative offsets are included throughout; a theorem that needs k ≥ 1 or k + l ≠ 0 says so.
- **Runs.** Where the note speaks of the stationary process, Lean speaks of runs: a state for every time in ℤ, with a possible transition at every step. Where the note says almost surely, Lean says in every run.

| Term in Lean | In the note | Difference |
| --- | --- | --- |
| `IsWorld`, `Path`, `Run` | the irreducible chain, its paths, the stationary process | only what is possible, no probabilities |
| `HoldsBy`, `Holds` | part 1 holds part 2 at offset k | the condition of Lemma 1.1; `HoldsBy_iff_runs` proves that it says: in every run, Y²ₜ is a function of Y¹ₜ₊ₖ |
| `IsClock`, `IsPeriod`, `IsPhase` | clock, period, phase | clock values are integers, read modulo the length |
| `IsPart`, `Free`, `Closed`, `ClosedAll`, `IsCoarsening`, `SameDivision` | part, free, closed world, coarsening, same division of the states | none |
| `Sealed`, `SealedWindow` | sealed | weaker: which next states of the part, or entry states of the window, are possible, not how probable they are. A theorem about sealed parts is therefore stronger in Lean, and a part that is not `Sealed` is open |
| `CarriesNews` | carries news | "its past path does not fix its next state", over all runs; the proofs define news by a positive entropy rate. Lemma 1.4 there and `Lemma_1_4` here give the same parts |
| `HoldsLastVisit`, `HoldsLastSojourn` | holds the last visit, the whole last sojourn | in every run in which the visits exist; the other runs have probability 0 |
| `IsExitState`, `FollowedBy` | exit state, the exit state that follows | none |
| `IsCycle` | deterministic cycle | none |

## The statements beside the note

"None" in the last column means: the same statement in the terms above.

### Simultaneous parts

Statements in [`MutualImages/Statement.lean`](MutualImages/Statement.lean).

| Lean | Sentence of the note, or place in the proofs | Difference |
| --- | --- | --- |
| `Theorem_3_1` | 3.1: "Part 1 holds part 2 at offset 0 if and only if part 2 is a coarsening of part 1. Two parts that hold each other at the same time are one part under two names; free parts never do." | none |
| `Theorem_2_1_a` | 2.1: "Part 1 holds part 2 at offset k ≥ 1 if and only if no state of part 1 can be reached in k steps from world states in which part 2 differs." | for every integer k; close to the definition of `Holds`, because the step from zero loss to this condition is Lemma 1.1, which is not in Lean |
| `Theorem_2_1_b` | proofs, 2.1(b) | only the counting (part 2 has at most as many states as part 1), not the inequality between the entropies |
| `Theorem_2_1_c` | 2.1: "At an offset k ≥ 1, a sealed part holds at most its own coarsenings." | stronger: assumes only the weaker condition `Sealed` |
| `Theorem_2_1_e` | 2.1, strictly positive kernel: "No part then holds any part at an offset k ≠ 0, not even itself" | none |
| `Lemma_1_3` | "The longest is the phase; its length is the period of the world, and every clock is a function of it" | adds that the length of every clock divides the period, and that the clock is the phase plus a constant |
| `Lemma_1_4` | A part carries no news "exactly when it is a function of the phase" | news as in the table above; adds from the proofs that in an aperiodic world every part carries news |
| `Theorem_2_3_a` | 2.3: "Two parts that hold each other have the same number of states, and each is a renamed copy of the other, shifted in time." | none |
| `Theorem_2_3_d` | 2.3, round trip not zero: "Both read one clock. They are functions of the phase, their joint process is periodic, and neither carries news." "The world may still generate randomness, but only among states of the same phase, which neither part distinguishes" | news as in the table above |
| `Theorem_2_3_e` | 2.3: "In an aperiodic world this does not occur." | none |
| `Theorem_2_3_f` | 2.3: "If the two divide the world states differently, both are open." | stronger: neither part satisfies even the weaker condition `Sealed` |
| `Theorem_2_3_g` | proofs, 2.3(g), the converse of (a) and (d) | none |
| `Theorem_2_4` | 2.4: "Free parts that hold each other at the offsets (1, 1) are two bits in the twisted swap (a, b) → (b, ¬a) or in its mirror image" | none; for every way of naming the states by truth values |
| `Theorem_2_5_a` | 2.5: "A closed world whose two parts hold each other with a round trip that is not zero is a deterministic cycle through all q² states" | none |
| `Theorem_2_5_c` | 2.5, 2.6: "exactly q steps occur for every even q" | adds that the world is closed and the offsets are (q/2, q/2) |
| `Theorem_2_6_a` | 2.6: "If two free parts with q states each hold each other, a positive round trip takes at least q steps, whatever the rest of the world does" | also for negative round trips; adds that the smallest self-determining lag p divides the round trip, and p ≥ q |
| `Theorem_2_6_b` | 2.5, 2.6: exactly q steps occur "for no odd q" | adds that both offsets are q/2 modulo q, and that p = q is enough |
| `Theorem_7_1` | 7.1: "If N parts all hold each other, with at least one round trip that is not zero, they read one periodic sequence at N positions; the offset at which one part holds another is the difference of their positions, up to multiples of the smallest positive round trip" | in place of the smallest positive round trip stands the smallest self-determining lag p, which is the same for all parts (proofs, 7.1(b)); the two agree, because the round trips of two parts are the multiples of p |
| `Theorem_7_3` | 7.3: "If the world consists of the N parts alone, every positive round trip takes at least q^(N−1) steps" | also for negative round trips; adds the deterministic cycle through q^N states, that p ≥ q^(N−1), and that p divides q^N (for two parts 2.5(b)) |
| `Theorem_7_4_three_bits` | 7.4: the bound is attained "with a single exception, three bits" | says more about three bits: every round trip that is not zero takes at least 8 steps, the bound is 4; nothing about the other cases |

`HoldsBy_iff_runs`, in the same file, is a check of the definition of holding, not a statement of the note.

### Windows

Statements in [`MutualImages/StatementWindows.lean`](MutualImages/StatementWindows.lean).

| Lean | Sentence of the note | Difference |
| --- | --- | --- |
| `Theorem_6_1_b` | 6.1: "The image is lossless if and only if, for every a, all paths into a have the same last state in window 2." | none |
| `Theorem_6_1_c` | 6.1: "If a lossless image takes at least two values, the window that holds it is open." | stronger: the window does not satisfy even the weaker condition `SealedWindow` |
| `Theorem_6_2_c` | 6.2: "If two windows hold each other's last visit, each exit state of one is followed by exactly one exit state of the other, and together these form a deterministic cycle." | none |
| `Theorem_6_2_c_own_exit` | 6.2: "At every visit, the other's last visit is a function of the window's own previous exit state: no news crosses." | none; written for window 1, and exchanging the windows gives window 2 |
| `Theorem_6_2_e_four_states` | 6.2: "If both images take at least two values, the world has at least four states." | none |
| `Theorem_6_3_b` | 6.3: "If two windows together cover the world, and each holds at every visit the whole last sojourn of the other including its duration, the world is a deterministic cycle", and the converse from the table of the note | none |

### Examples

Statements in [`MutualImages/StatementExamples.lean`](MutualImages/StatementExamples.lean). The worlds are given by their possible steps. No probability and no value of h(K) is formalized. That the world generates randomness means here: from some state two different next states are possible.

| Lean | In the note | What is proved |
| --- | --- | --- |
| `Example_thermometer` | the thermometer, under 2.1 and after 2.3 | the two parts are free and hold each other at the offsets 1 and −1, the world is aperiodic, both parts carry news, they divide the states differently, and part 2 is `Sealed` (the note's "sealed" says more) |
| `Example_fourStates` | "an example with four states", under 2.3 | two parts hold each other at the offsets (2, 1) in a world with period 3 and with randomness, which neither part sees |
| `Example_twelveCycle` | "Reading one clock is not enough to hold each other." | c mod 4 and c mod 6 on a cycle of 12 states |
| `Example_lazyCycle` | "An example with four is the cycle a₁ → b₁ → a₂ → b₂ → a₁ that stays in a₁", under 6.2 | the two windows hold each other's last visit, with two values each, in an aperiodic world with randomness |
| `Example_waitingRest` | "With a rest beside the windows this fails", under 6.3 | five states (proofs, 6.3(d)): both windows hold the whole last sojourn, the world is not a deterministic cycle |
| `Example_threeBits` | proofs, 7.2, for three bits | the hypotheses of `Theorem_7_4_three_bits` can be satisfied, with round trips of exactly 8 steps |

## Not formalized

- Everything that contains a probability or an entropy: that the loss of an image is zero exactly under the condition of Lemma 1.1; the entropy rate in the definition of news; 2.2; 2.3(b) and (h); sections 4, 5 and 8 of the proofs; the hitting distribution in 6.1(a); every value of h(K).
- 1.2; 1.3(b); 1.4(ii), and in 1.4 that in a deterministic world no part carries news; 2.3(c); in 2.4(b), that 4 divides the period; in 2.6(b), that the pair runs through a cycle of length q²; 3.1(d).
- 2.4(a); the case of a prime q in 2.5(d); 2.6(c); 2.7; 2.8; the example in 6.1(d); the classes in 6.2(a) and (b), 6.2(d), and the list of all examples on four states in 6.2(e); 6.3(c); 7.1(c); 7.2 except for three bits; 7.4(a), and the general condition in 7.4(b); 7.5; 7.6.
- The automata section of the note.

## The proofs

| File | Content |
| --- | --- |
| `Finite.lean` | finite sets, integers modulo P, sums; what core Lean lacks |
| `Runs.lean` | paths, runs, lags; joining the past of one run to the future of another |
| `Clock.lean` | period, phase, Lemmas 1.3 and 1.4 |
| `Cycle.lean` | deterministic cycles |
| `Parts.lean` | 3.1, 2.1, 2.3 |
| `Sequences.lean` | the inequality p ≥ q and the case p = q, for periodic sequences |
| `RoundTrip.lean` | 2.4, 2.5(a), 2.6 |
| `EvenWorld.lean` | 2.5(c), the construction for every even q |
| `NParts.lean` | 7.1, 7.3, three bits |
| `Windows.lean` | 6.1 to 6.3 |
| `Examples.lean` | the examples |

Some proofs take another way than the appendix:

- 2.3(d) goes to the phase directly, like the "shorter route" in the remarks of the appendix, without the clock of Lemma 1.3(b).
- 2.6(a) sends every state of a part to a position modulo p and shows that this map is injective, instead of counting orbits.
- 2.6(b), and with it the necessity in 2.5(c), uses the sum that the appendix uses for 2.7(d) and 7.4(b).
- 6.2 uses that two surjections between finite sets in opposite directions are bijections, instead of counting the exit states class by class.
- 6.3(b) shows from single sojourns that every state has only one possible predecessor, instead of following the whole past.
- 7.4 for three bits is a finite check, not the general condition.

## Check outside Lean

The definitions of a world, of holding at an offset, of free and sealed parts, of the phase, and of the last visit and the last sojourn of a window were written again as a short Python program, which is not in the repository. It evaluates them on the 65 and 2325 irreducible relations on 3 and 4 states with at most two possible next states per state, those that the study uses; without this restriction there are 144 and 25,696. (For the last visit it uses the criterion of `Theorem_6_1_b`.) The counts agree with those of the study, which come from exact probabilities and from entropies (`../proofs/checks/out_m1_state_images.txt`, `../proofs/checks/out_m4_windows.txt`):

| Count | 3 states | 4 states |
| --- | --- | --- |
| part 1 holds part 2 at offset k: triples (world, ordered pair of parts, k from −3 to 3) | 647 | 122,361 |
| of these with k ≥ 1 | 96 | 8814 |
| the parts hold each other at (k, l) with k + l ≠ 0, k and l from −3 to 3 | 270 | 6246 |
| of the 270 and 6246: with free parts | 0 | 144 |
| of the 270 and 6246: with parts that divide the states differently (in none of them is a part `Sealed`) | 24 | 720 |
| parts that are functions of the phase: pairs (world, part) | 11 | 231 |
| window 1 holds the last visit of window 2: pairs (world, ordered pair of windows) | 717 | 93,528 |
| the windows hold each other's last visit | 654 | 74,460 |
| of these with at least two values each | 0 | 192 |
| covering windows that hold each other's whole last sojourn | 12 | 84 |

## Build

```sh
cd lab/experiments/mutual_images/lean
lake build
lake env lean -j2 AxiomCheck.lean        # the type and the axioms of every theorem
lake env leanchecker MutualImages        # optional: runs all proofs through the kernel again
```

Versions: Lean 4.33.0 (commit 5da8a13c6736) and Lake 5.0.0, which comes with it. `lean-toolchain` pins the version, and elan fetches it. There are no dependencies. A clean build needs about 45 seconds of computing time and took one to two minutes on a shared Linux machine with two cores; `.lake` takes 11 MB.

**Axioms.** `AxiomCheck.lean` checks for each of the 33 statements that the theorem has exactly this type. 29 theorems depend on `propext`, `Classical.choice` and `Quot.sound`, the other four on `propext` and `Quot.sound`. These are the three standard axioms of Lean.

**Rules kept.** The Lean files contain no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by` or `extern`. `decide` occurs in two places: in `Examples.lean`, for statements about the states of a single world or about bits, and once in `NParts.lean` (`collision_check`: 16 sequences of bits times 64 pairs of offsets, for 7.4).
