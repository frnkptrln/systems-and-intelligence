# Identity Abduction: Minimal Finite-System Sanity Check

**Status:** First executable sanity check  
**Scope:** Toy example for explicit correspondence, invariant preservation, and adversarial rejection  
**Epistemic status:** Demonstrates the verification pattern only; it is not evidence for general scientific abduction.

## Question

Can we separate three things that are easy to blur together?

1. **surface similarity**;
2. **shared weak invariants**;
3. **an explicit equivalence witness**.

The smallest useful example is a finite graph represented by an adjacency matrix.

Let `A` be the adjacency matrix of a 6-cycle. Create `B` by permuting the vertex labels with a known permutation matrix `P`:

```text
B = P . A . Transpose[P]
```

`A` and `B` are the same structure under an explicit correspondence. The permutation is the witness.

For an adversarial decoy, let `D` be two disconnected triangles. `A` and `D` have the same degree sequence — every vertex has degree 2 — so that weak invariant cannot distinguish them. Stronger checks reject the identity claim: their spectra differ, and one graph is connected while the other is not.

## Run it

```bash
python -m lab.experiments.identity_abduction.identity_checks
```

[`identity_checks.py`](identity_checks.py) computes every quantity below, and
`tests/test_identity_abduction.py` asserts the recorded values, so the result
block in this file is checked on each CI run rather than only when someone
retypes it.

## Wolfram verification

The same quantities were evaluated independently with Wolfram Language on
2026-08-11. That transcript is kept as provenance: a second implementation, in
another system, of the claim the module now checks.

```wl
a = {
  {0,1,0,0,0,1},
  {1,0,1,0,0,0},
  {0,1,0,1,0,0},
  {0,0,1,0,1,0},
  {0,0,0,1,0,1},
  {1,0,0,0,1,0}
};

perm = {3,6,2,5,1,4};
p = IdentityMatrix[6][[perm]];
b = p . a . Transpose[p];

d = {
  {0,1,1,0,0,0},
  {1,0,1,0,0,0},
  {1,1,0,0,0,0},
  {0,0,0,0,1,1},
  {0,0,0,1,0,1},
  {0,0,0,1,1,0}
};

<|
  "positivePermutationWitness" -> (b === p . a . Transpose[p]),
  "positiveDegreeSequenceEqual" -> (Sort[Total[a]] === Sort[Total[b]]),
  "positiveSpectrumEqual" -> (Sort[Eigenvalues[a]] === Sort[Eigenvalues[b]]),
  "negativeDegreeSequenceEqual" -> (Sort[Total[a]] === Sort[Total[d]]),
  "negativeSpectrumEqual" -> (Sort[Eigenvalues[a]] === Sort[Eigenvalues[d]]),
  "spectrumCycle6" -> Sort[Eigenvalues[a]],
  "spectrumTwoTriangles" -> Sort[Eigenvalues[d]],
  "negativeConnectednessDiffers" -> {
    ConnectedGraphQ[AdjacencyGraph[a]],
    ConnectedGraphQ[AdjacencyGraph[d]]
  }
|>
```

Observed result:

```text
positivePermutationWitness   -> True
positiveDegreeSequenceEqual  -> True
positiveSpectrumEqual        -> True
negativeDegreeSequenceEqual  -> True
negativeSpectrumEqual        -> False
spectrumCycle6               -> {-2,-1,-1,1,1,2}
spectrumTwoTriangles         -> {-1,-1,-1,-1,2,2}
negativeConnectednessDiffers -> {True,False}
```

## What this establishes

Only a very small point:

- a proposed identity can be made explicit as a mapping;
- invariant checks can support that mapping;
- a weak shared invariant is insufficient;
- an adversarial decoy can be rejected by a stronger invariant;
- verification is downstream of the hypothesis rather than a substitute for generating it.

This mirrors the discipline proposed for identity abduction without importing the stronger claim that a model can discover useful cross-domain correspondences autonomously.

## What it does not establish

It does not show that:

- representational transformation is necessary for the positive case;
- a language or multimodal model can recover `P` from unfamiliar representations;
- graph spectra are complete invariants (they are not in general);
- finite graph isomorphism captures scientific identity;
- any mechanistic explanation has been discovered.

## Next experiment: representation ablation

The useful version should hide the witness and vary what the reasoner receives.

Candidate conditions:

1. raw adjacency matrices with unrelated labels;
2. edge lists;
3. rendered diagrams;
4. weak invariant summary only (degree sequence);
5. richer invariant summary;
6. mixed representations across source and target.

For each condition, ask for an explicit vertex correspondence and then verify it independently. Include decoys chosen to preserve some weak invariants. Measure:

- correspondence recovery rate;
- false-positive identity claims;
- abstention rate;
- verification success;
- inference cost / number of attempts.

The interesting hypothesis is not that one representation is universally best. It is that some transformations make the task-relevant invariant materially more accessible while preserving what correctness requires.

## A Bit at One Place

*Exact worked example · 12 December 2026*

What could a single place learn about the whole? Take the complements
of the graphs above. Remove each edge and join every pair of distinct
places that previously had no edge between them. The two triangles
become the complete bipartite graph K₃,₃. The six-cycle becomes a triangular
prism. Now both graphs are connected and every place has three neighbours.

Put a single 1 at a chosen place, the root. All other bits start at 0.
At each step every place counts its active neighbours and updates at
the same time. A known rule assigns one bit to each possible count
0, 1, 2, 3, in that order. There are 16 such rules. Keep the rule fixed
across the two graphs and read only at the root.

### Two questions with one-bit answers

Choose XOR (`0101`). A place lights up when an odd number of neighbours
are lit. Read the same run in two ways.

| What the root reports | K₃,₃ from round 0 | Prism from round 0 |
|---|---|---|
| Am I lit? | `101010…` | `101010…` |
| Does any neighbour have my value? | `000000…` | `001111…` |

On K₃,₃ the two groups alternate after the pulse. In the prism, the pair
*(own bit, active neighbours)* cycles from round 2 between *(1, 2)* and
*(0, 1)*. In each phase at least one neighbour agrees. The first question
misses this difference forever. The second catches it even if recording
begins a million rounds late.

Both reports cost one output bit. Agreement also reads the neighbour
count. It uses information already available to the update rule, and it
cannot be reconstructed from the root bit alone.

### How much timing information matters

With the start known, count rounds from the initial pulse at round 0.
With the start unknown, ask how many **consecutive samples** always suffice
to identify the graph. The two candidate explanations of a recording may
use different starting rounds, including round 0.

| Rule | First differing own bit, known start | Own bit, unknown start | Agreement, unknown start |
|---|---:|---:|---:|
| `0101` (XOR) | never | impossible | 3 samples |
| `0110` | round 3 | impossible | impossible |
| `0111` (OR) | round 3 | 4 samples | 3 samples |
| `1001` | round 3 | impossible | impossible |
| `1010` (even parity) | never | impossible | 3 samples |
| All other 11 rules | never | impossible | impossible |

For `0110` and `1001` the own bits differ only in round 3. A late start
can lose the entire distinction. With OR, activity follows walks of exactly
the elapsed length. The prism has a triangle through the root. It admits
returns of length 2 and 3, hence every length from 2 onward. The root is
dark just once, in round 1. K₃,₃ admits only even returns. Every four
samples there contain two zeros. Even an unordered count works, while
three samples can give `101` in both graphs.

**Three samples are optimal for the local pair.** In both graphs the pair starts
at *(1, 0)*. After one update it is *(f(0), 3 f(1))* for rule *f*.
The first two samples are therefore identical in both graphs.
Agreement attains the bound for the three rules shown. For each of the
other 13 rules the full pair itself has a common infinite continuation
across the graphs, as the finite check below verifies. No memoryless
encoding of that pair can rescue such a recording.

### Reproduce the comparison

Run from the repository root.

```bash
python -m lab.experiments.identity_abduction.local_echo
python -m pytest -q tests/test_local_echo.py
```

[`local_echo.py`](local_echo.py) follows each six-bit state until it
repeats, in at most 64 updates. Every possible starting round has a
representative in the prefix or cycle. For each pair of starts the check
advances both runs until the readings differ or the pair of positions
repeats. Repetition certifies identical future readings. Otherwise the
largest first mismatch offset plus one is the required sample count.
The [tests](../../../tests/test_local_echo.py) cover all rules and roots.
In the output, a dash marks a pair of identical infinite readings for the
specified comparison.

The pulse already singles out a place. A uniform start stays uniform
under every rule here, because every place sees the same count. The
comparison also assumes a shared update rhythm and a way to count
samples. It answers a question about access to a difference. The origin
of [the first distinction](../../../ideas/2026-12-12-the-first-distinction.md)
remains open.

## Related

- `ideas/2026-08-09-representational-grounding-and-mechanistic-world-models.md`
- `theory/emergence/trace-to-generator.md`
- `theory/core/the-generator-question.md`
- `theory/core/competence-constraint-and-verification.md`
