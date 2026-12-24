# Mutual images in elementary cellular automata: two blocks on the ring

Sub-report "Automata" for the study of mutual images, following the note on the boundary criterion ([`../../../../theory/identity/the-boundary-criterion.md`](../../../../theory/identity/the-boundary-criterion.md)) and the note on clause 4 ([`../../../../theory/identity/the-self-image.md`](../../../../theory/identity/the-self-image.md)) with their automata reports ([`../../boundary_criterion/automata/report.md`](../../boundary_criterion/automata/report.md), [`../../self_image/automata/report.md`](../../self_image/automata/report.md)). "The note" is the German note of the study, "Wechselseitige Bilder: Können Teile einander verlustfrei abbilden?", which is not in this repository; the English page here is [`../../../../theory/identity/mutual-images.md`](../../../../theory/identity/mutual-images.md). First version 23 December 2026, revised after verification on 24 December 2026. Computed on a cloud machine with two shared cores, one process per run.

**What this report is.** The automata study on mutual images was first computed on 16 December 2026; its code and data are lost. What survives is the section "Automaten: zwei Blöcke im Ring" of the note, a summary in seven paragraphs without tables. This report computes that study anew. The numbers of the section were the test. A definition was used only if it is a definition of the two earlier studies or the plain reading of the section; where the section leaves a parameter open (a threshold, a gap, a reference), the parameter that reproduces its number is reported and marked *inferred*. No definition was changed in order to hit a number. Section 4 lists every number and every statement of the section with the recomputed value.

**Revision after verification (24 December 2026).** An independent verifier, who had not seen this work, recomputed the study with its own code ([`../verification/automata.md`](../verification/automata.md)). It confirms all 24 numerical values, the closed form for adjacent blocks, the criterion over GF(2) and the one-time-pad lemma, and it found one false statement, two gaps and several inaccuracies in the wording of the first version of this report (23 December). Every finding was checked here by a computation of its own and is corrected in this version; no number of the section changes. Passages that were changed or added carry the mark *[after verification, finding n]*; n is the number of the finding in section 2 of the verifier's report. Where the definitions of this report differ from those of the theory ([`../proofs/proofs.md`](../proofs/proofs.md)), Section 1 says so in a table of its own.

Every number comes from a file in this folder; below each table are the CSV file and the script that produced it. The scripts are in `code/`; `pi_gth`, `wechsel`, `unbedingt`, `exakt` and `privat` are the programs built from the `.c` sources there. Prose and tables use decimal points. All information quantities are in bit. "The section" always means the section "Automaten: zwei Blöcke im Ring" of the note.

## 0. Summary

1. **Checks.** All 62 checks pass (Table 1). Rules 204, 0, 15 and 170 are checked against closed formulas, all nine additive classes against a closed form over GF(2) that shares no code with the C programs (181,440 values), the image of adjacent blocks after one step against its closed form in all 18,480 cases, and every quantity that overlaps with the self-image study (m = 2 and 3, n = 6 to 12; 14 quantities, 3,696 cases each) agrees to within 9.0e-12. Five cases were recomputed with the full transition matrix and 9 cases on 12 cells with a forward method in numpy; reflection and complement were checked on non-representatives. The unconditional image, added after verification, is checked in the same three ways (closed form over GF(2), full transition matrix, forward method). Compiled anew from the delivered sources, the programs reproduce the stored files character by character (3,450 files, 0 differences). The residuals of the 1,848 stationary distributions are at most 5.81e-14. "Exactly zero" does not rest on floating point: 147,840 cases (class, ring, block size, gap, horizon) were decided with integer arithmetic (Section 2).
2. **Reproduction.** Every number of the section is reproduced; none had to be changed (Section 4: all 29 rows, among them 24 numerical values). Six parameters that the section does not name had to be inferred: the threshold 0.01 bit and the horizon k ≤ 24 for "carries a mutual image"; the gap d = 1 for the three numbers on the two-phase rules; m = 3 and ε = 0.001 for the 2.709 bit; the 24 almost equicontinuous classes and the gaps d = 3 and 4 for "23 of 24 wall classes"; the product of three marginals π_B1 ⊗ π_B2 ⊗ π_R for the kink 0.704; the gap d = 0 and this reference for rule 7. Together the numbers fix these choices, but not each number alone *[after verification, finding 4]*: horizon limits from 24 to 33 give the same ten counts, 0.704 results also with G in place of F, and "23 of 24" results under three readings and on three rings (Section 1). 9 rows need a qualifier or an addition in the wording; they are named in items 3 to 9. The independent verifier recomputed all 24 values with its own code and confirms them ([`../verification/automata.md`](../verification/automata.md)).
3. **Near blocks see each other.** For adjacent blocks the image after one step is λ_r(1 − h(ε)) in one direction and λ_l(1 − h(ε)) in the other, with the rest averaged out or held fixed, exactly (proof in 3.1). All 78 classes whose rule depends on both neighbours carry a mutual image of at least 0.2298 bit per direction at ε = 0.01. With the gap the mutual image becomes rarer: on 12 cells with m = 2 it exceeds 0.01 bit in 82, 74, 53, 42, 46 classes for d = 0 to 4, at ε = 0.1 in 80, 42, 8, 7, 10. *Qualifier:* these counts are numbers for this ring, this threshold and this horizon. With k ≤ 48 they are 82, 74, 57, 44, 46 at ε = 0.01. Through the gap between the blocks alone, at horizons k ≤ d′ at which nothing can have come the other way round the ring, 78, 62, 33, 14, 5 classes carry a mutual image on 16 cells (the same on 14 cells; 78, 62, 32, 11, 0 on 12 cells). In every class that the section counts in addition, the second image exceeds 0.01 bit only at horizons at which it can have come round the ring; at d = 3 and 4 these are most of the counted classes (28 of 42 and 41 of 46).
4. **Never lossless.** Own memory and image of the other together are at most m(1 − h(ε)) at every horizon, under every reference (a theorem; largest computed excess 1.1e-13). A single image reaches at most 0.979 of the entropy of the other block (rule 15, adjacent blocks, k = 2, ε = 0.001). The shifts in symmetric position swap the contents of the two blocks: 0.971 of the block on 6 cells at ε = 0.001 and 0.684 on 12 cells at ε = 0.01, with zero memory of themselves at that horizon. *Qualifier:* they are the closest to a lossless mutual image on every even ring at ε = 0.001 and 0.01, but not at ε = 0.1; there the XOR rules 90, 105 and 150 with adjacent blocks come closest after one step (0.266 of the block on 12 cells). *[After verification, finding 2:]* this closeness is measured by F/H(B2), that is, with the block's own earlier state read together with its later one. The theory calls an image lossless if the later state alone determines the other block (Definition 1); measured in that way, by the unconditional image I(B1_(t+k); B2_t) under u, the shifts are again the closest at ε = 0.001 and 0.01 on every ring and keep their values 0.971 and 0.684, the XOR rules hold nothing at all on 12 cells, and at ε = 0.1 on 12 cells the classes 5/10/160 with adjacent blocks come closest (0.073 of the block at k = 1, against 0.053 for the shifts). *[After the check of the note, Ü1:]* both measures average over the rest. With the rest held fixed (G) the shifts are not the closest: on 12 cells rule 90 with adjacent blocks holds 0.809 of the block in both directions at k = 2 (m = 2, ε = 0.01), against 0.684 for the shifts (3.2). "The shifts come closest" is a statement about images under intervention with the rest averaged out: in the stationary process itself, where correlation counts, rule 7 holds more of the other block on 12 cells (0.962 and 0.728 against 0.947 and 0.684; Table 5a).
5. **One-way images.** In the seven one-sided classes (3, 12, 15, 34, 60, 136, 170) the image against the direction of flow is exactly zero until the ring closes, that is for k ≤ d′. With the flow, k = d + 1 is the first horizon at which G is exactly positive, in every arrangement *[after verification, finding 1; the first version said "exactly positive from k = d + 1 on", which is false]*. In the non-additive classes 3, 12, 34 and 136 the image then stays exactly positive at every horizon up to 24; in the additive classes 15, 60 and 170 it returns to exactly zero at later horizons (825 of 1,505 cases each for 15 and 170, 375 for 60): the shifted content moves on, and in class 60 it cancels. *Qualifier:* "the downstream block always sees" holds for the first horizon: through the gap only the downstream block sees, first after d + 1 steps; the other sees only after the ring has closed. Measured in bit and with the rest averaged out (F), class 12 has less than 0.01 bit with the flow from d = 1 on; G is 0.016 bit at d = 1 *[measure named when this folder was prepared]*. With the rest averaged out class 60 at d = 4 carries no image in either direction at any horizon, and at d = 0 none against the flow.
6. **Correlation without image.** For the two-phase rules 23/77/178/232 at d = 1 the blocks are correlated with 0.643 bit, F and G stay below 0.11 bit under u and π⊗ (largest: 0.104 bit, G under u), and given the rest 0.0023 bit of the correlation remain. *Qualifier:* the section does not name the gap; the three numbers belong to d = 1. The section says "every image"; other product references can give more, about 1 bit if the rest and the block's own state are nearly fixed (`code/other_reference.py`) *[references named after the reading of the English page]*. For adjacent blocks the correlation is 0.751 bit, the image under u 0.460 bit and 0.100 bit remain given the rest.
7. **Encrypted images.** Exactly the classes 30, 45, 60, 90, 105, 106, 150, 154 have horizons at which F under u is exactly zero while G is positive. For the additive rules 60, 90, 105 and 150 this holds at all horizons in 78 of the 280 arrangements (ring, block size, gap; computed for k ≤ 24, and by the criterion over GF(2) for every k), on 12 cells with m = 2 for 90, 105 and 150 in every arrangement in which the blocks are not adjacent; G reaches 2.709 bit there (rules 105/150, 12 cells, m = 3, ε = 0.001, d = 2). For the permutive rules 30, 45, 106 and 154 it holds at up to 4 horizons per arrangement, never at all. *Qualifier:* 2.709 bit is the maximum over all computed parameters, not a value for m = 2 and ε = 0.01; there the maximum is 1.444 bit (rule 90, d = 1). And it is the maximum over the arrangements in which F is zero at all horizons; at a single encrypted horizon G reaches 2.868 bit (rule 90, m = 3, adjacent blocks, k = 3). A criterion over GF(2) for the additive rules and a one-time-pad lemma for the permutive rules are proved in 3.5 and agree with the exact tests in every case.
8. **Privacy.** With noise a block is entirely private only in the classes 0, 51, 204, in every arrangement. What was computed is the weaker property "no image at any single horizon", G_k exactly zero for k = 1 to 24 (P3 of the theory); entire privacy in the sense of the theory (P2: the whole future path of the block does not depend on the other) follows for 0, 51 and 204 because the block is sealed there, and fails in every other class because P3 already fails: in no other class is there a single arrangement without an image up to k = 24 *[after verification, finding 3]*. In all 85 other classes the first horizon with an image is exactly the horizon at which the other block enters the dependency cone. *Qualifier:* besides the light cone, the upstream side and the one-time pad there is a fourth kind of exact zero, additive cancellation: in classes 15, 60, 90, 105, 150 and 170 G vanishes exactly at later horizons as well; in the 79 non-additive classes it never does. Without noise, on 12 cells with m = 2 and d = 3 or 4, a block is private in more than half of the states in 23 of the 24 almost equicontinuous classes (exception: rule 73); in all 15 equicontinuous classes it is private in every state, in the 49 classes without walls in at most 12.6% of the states. *Qualifier:* the count depends on the gap: 22 of 24 at d = 2, 17 at d = 1, 2 at d = 0.
9. **Trade-off.** Above e_u = 1 − 1/(2m) lie only the sealed rules 51 and 204, without an image (the theorem of the self-image study, confirmed for m = 2 and 3). Under u the kink, the largest self-share with a mutual image, is 0.737 for every gap (rule 35). Under the product of the marginals it is 0.935 at d = 0 and 0.944 at d = 1 (rule 50) and 0.704 from d = 2 on: it is again rule 35, whose self-share is lower under this reference. With the self-share under π, rule 7 has e = 0.910 and a mutual image of 0.661 bit at m = 3 (d = 0, product of the marginals; 0.588 bit under u). *Qualifier:* "lower from d = 2 on" holds at ε = 0.001 (0.701 against 0.738) and 0.01; at ε = 0.1 the kinks are 0.545 against 0.500 at d = 2.
10. **Where the definitions differ from the theory** *[after verification, finding 11]*. F and G are the degrees W̄ and W of Definition 3 of [`../proofs/proofs.md`](../proofs/proofs.md), and the product of the marginals, the bound, the light cone and privacy in a state are the same in both texts. Four terms are not: "lossless" (here with the block's own earlier state, there without it), "mutual image" (here the smaller of two maxima over the horizons, above 0.01 bit; there images at a pair of offsets, without a degree or a threshold), "entirely private" (here no image at any single horizon, there the whole path) and the self-share (here also under u and π⊗, there under π only). Section 1 has the table. The theorems of the theory on lossless images are about its Definition 1 and do not apply to the conditional measure of this report.

## 1. Framework and quantities

**Chain.** The ring has n cells, bit i of the state is cell i, cell i − 1 is the left neighbour. Rules after Wolfram: f(l, c, r) is bit 4l + 2c + r of the rule number. The chain is X_(t+1) = F(X_t) ⊕ η_t; after the step, each cell flips independently with probability ε. For ε > 0 all transitions are possible, π is unique and invariant under rotation. The computation covers the 88 class representatives (the smallest rule number of each class under reflection and complement), n = 6 to 12, ε ∈ {0.001, 0.01, 0.1}, blocks of m = 2 and 3 cells, horizons k = 0 to 24 and all gaps. This is the framework of the two earlier studies.

**Two blocks.** B1 consists of the cells 0 to m − 1, B2 of the cells m + d to 2m + d − 1: B2 lies to the right of B1 behind a gap of d cells. The rest R consists of these d cells and of the d′ = n − 2m − d cells on the other side of the ring. Because the ring and π are invariant under rotation, only the pair (d, d′) matters, and the arrangement (d′, d) is the arrangement (d, d′) seen from the other block. "Gap d" in the section is the smaller of the two; on 12 cells with m = 2, d = 0 to 4 means d′ = 8 to 4, and d = 4 is the symmetric position. There are two directions, the image of B2 in B1 (2→1) and the image of B1 in B2 (1→2). In the program the observer block is always the cells 0 to m − 1 and the source block lies behind a gap of g cells to its right, g = 0 to n − 2m; the direction 2→1 of the arrangement d is g = d, the direction 1→2 is g = d′. Reflection of the rule swaps the two directions, complement leaves them; statements about the pair of directions hold for the class, statements about one direction for the representative.

**Intervention and references.** As in the earlier studies, an intervention sets the full state X_t = x (start in x), and because X_t is the full state of a Markov chain the law of X_(t+k) after setting is P^k(x, ·). The reference fixes how the set states are weighted. The section names two: the uniform distribution u on all 2^n states, a stipulation, and the product of the marginals of π. The second is computed as π⊗ = π_B1 ⊗ π_B2 ⊗ π_R, the marginals of the two blocks and of the rest under π, combined independently (`pm3` in the files) *[inferred, see below]*. Both are product references: the two blocks and the rest are set independently of each other. Three more weightings are computed for comparison and are not used for any number of the section: π itself (`pi`), π_B ⊗ π_E, the weighting of the self-image study with E the complement of the block (`pm2`), and the product of the single-cell marginals (`pc`).

**Quantities.** All exact from the transition law, without sampling.

| Quantity | Definition | Role |
| --- | --- | --- |
| F_k | I(B1_(t+k); B2_t \| B1_t) under the reference | image of B2 in B1 under intervention at horizon k, rest averaged out |
| G_k | I(B1_(t+k); B2_t \| B1_t, R_t) under the reference | the same with the rest held fixed |
| U_k | I(B1_(t+k); B2_t) under the reference | unconditional image: what the later state of B1 alone holds of B2, without its own earlier state; the loss of Definition 1 of the theory is H(B2) − U_k *[added after verification, finding 2]* |
| Self_k | I(B1_(t+k); B1_t) | own memory of the block |
| Rec_k | I(B1_(t+k); X_t) = Self_k + I(B1_(t+k); R_t \| B1_t) + G_k | record of the earlier whole in the block (as in the self-image study) |
| W^F, W^G | max of F_k, of G_k over k = 1 to 24; k^F, k^G the horizon of the maximum | one value per direction, as W_u in the self-image study |
| mutual image | min(W^F(2→1), W^F(1→2)); "carries a mutual image" if > 0.01 bit, under u | both blocks see each other, each at its own horizon *[threshold and horizon inferred]* |
| mutual image at one horizon | max over k of min(F_k(2→1), F_k(1→2)) | both blocks hold an image of the other at the same time |
| e, e_u, e_π⊗ | I(B′; B)/I(B′; X) at k = 1 under π, u, π⊗; undefined if I(B′; X) < 0.01 bit | self-share of a block (clause 2), as in the earlier studies |
| kink | largest self-share among the classes that carry a mutual image; self-share and image under the same reference | trade-off, as in the self-image study |
| I(B1; B2), I(B1; B2 \| R) | under π | correlation of the blocks, and what remains of it given the rest |
| D^G_k, D^F_k | largest total variation between the laws of B1_(t+k) for two contents of B2, rest held fixed or averaged | zero tests in floating point |

**What F and G are.** F_k is the degree W_k of Definition 4 of the proofs for clause 4 ([`../../self_image/proofs/proofs.md`](../../self_image/proofs/proofs.md)), I(Y_(t+k); X_t | Y_t) under a stipulated reference, with B2 in place of the whole environment: the mean Kullback–Leibler divergence between the law of B1_(t+k) with B2 set and its mean over the contents of B2, the rest being drawn from the reference. G_k is the same quantity when the rest is not averaged out but held fixed, G_k = Σ_r ρ(r)·I(B1_(t+k); B2_t | B1_t, R_t = r). Three facts carry the reading:

- Under a product reference F_k ≤ G_k: I(B1′; B2 | B1, R) = I(B1′, R; B2 | B1) ≥ I(B1′; B2 | B1), because B2 and R are independent given B1. Holding the rest fixed never removes an image.
- G_k = 0 if and only if, for no content of B1 and no state of the rest, the content of B2 changes the law of B1_(t+k). This does not depend on the reference as long as it has full support. F_k = 0 under u if and only if the law of B1_(t+k), averaged over a uniformly distributed rest, does not depend on the content of B2.
- Under π itself or under π_B ⊗ π_E the rest is correlated with B2. Then I(B1_(t+k); B2_t | B1_t) is positive even where B2 cannot act on B1 at all: inside the light cone it reaches 2.757 bit (Table 1, the row "for comparison"). This is correlation carried by the rest, not an image. F is therefore read only under product references.

**Relation to the definitions of the theory** *[after verification, findings 2, 3 and 11]*. The theory of mutual images ([`../proofs/proofs.md`](../proofs/proofs.md), read in its version of 24 December 2026, which was being corrected at the same time; its section 1.5 has the same comparison from its side) defines some terms differently. The table states plainly where.

| Term | This report | Theory | Relation |
| --- | --- | --- | --- |
| G, F | I(B1′; B2 \| B1, R) and I(B1′; B2 \| B1) under a reference | W and W̄, the degrees of the image under intervention (Definition 3) | the same |
| product of the marginals | π_B1 ⊗ π_B2 ⊗ π_R | product reference ρ_1 ⊗ ρ_2 ⊗ ρ_R, "the product of the marginals of π" (Definition 3) | the same |
| bound, F ≤ G, light cone | 3.2, this section, 3.3 | Theorem 4.1, Definition 3, Theorem 4.2(d) | the same |
| lossless, "closest to lossless" | F_k/H(B2) close to 1; the limiting case is H(B2_t \| B1_(t+k), B1_t) = 0: the block's own earlier state is read together with its later one | H(B2_t \| B1_(t+k)) = 0: the later state alone determines the other block (Definition 1); a property of the support (Lemma 1.1) | **different.** Definition 1 is stronger: with a′ = a ⊕ b, F = H(B2) and yet the later state alone holds nothing. The measure that belongs to Definition 1 is U_k (3.2, Table 5a) |
| mutual image | the smaller of the two maxima of F_k over k = 1 to 24, one maximum per direction; "carried" if above 0.01 bit; a degree under intervention | images at a pair of offsets (k, l), one reading per direction, each with its loss; no degree and no threshold (Definition 2) | **different.** The pair of horizons (k^F(2→1), k^F(1→2)) is a pair of offsets in the sense of Definition 2; the threshold and the maximum over the horizons are choices of this report |
| F under π | not read as an image: under π the rest is correlated with B2 | W̄(π) is the observed conditional dependence, not an image under intervention (Definition 3 in its corrected version) | the same |
| entirely private | G_k = 0 at every single horizon that was computed (k ≤ 24): no image in any single state | never separated: the law of the whole future path of B1 does not depend on B2 (Definition 5; P2 in Theorem 5.2) | **different.** The property computed here is P3 of Theorem 5.2, which is weaker than P2. The result holds for P2 as well, by an argument that the first version did not give (3.6) |
| private in a state (ε = 0) | the trajectory of B1 is the same for all contents of B2, with (b1, r) held fixed | the local relation ≈_(a,r) of Definition 5 | the same |
| encrypted at all horizons | F_k = 0 under u at every k while G_k > 0 at some k | P4(u) without P3 (Theorem 5.2; the one-time pad X4) | the same |
| self-share | e under π, e_u under u and e_π⊗ under π⊗; undefined if I(B′; X) < 0.01 bit | e under π only | this report extends the term, as the section does (e_u, kink under the product of the marginals). The delay bound 4.3 of the theory is proved for e under π only |

What follows from the differences: the theorems of the theory on lossless images (its section 2) are statements about Definition 1 and cannot be set beside the F-based numbers of this report (0.979, Table 5) without the remark that these read the block's own earlier state as well; the numbers that belong to Definition 1 are those of Table 5a. For the shifts the two measures agree, so 0.971 and 0.684 hold in both readings. What does apply to F and G are the bounds of the theory's section 4. With noise no image is lossless in either sense.

**Classes of rules.** λ_l is the share of the four pairs (c, r) with f(0, c, r) ≠ f(1, c, r), λ_r the share of the four pairs (l, c) with f(l, c, 0) ≠ f(l, c, 1), as in the self-image study.

- *Sealed:* f depends on no neighbour, λ_l = λ_r = 0: classes 0, 51, 204.
- *One-sided:* f depends on exactly one neighbour: classes 3, 12, 15, 34, 60, 136, 170. The representatives 3, 12, 15 and 60 depend on the left neighbour, information moves to the right; 34, 136 and 170 depend on the right neighbour, information moves to the left. The section speaks of "the seven one-sided classes" and of "78 classes whose rule depends on both neighbours"; 3 + 7 + 78 = 88.
- *Two-sided:* the other 78 classes.
- *Additive:* f is affine over GF(2): 0, 15, 51, 60, 90, 105, 150, 170, 204. *Left-permutive:* f(l, c, r) = l ⊕ φ(c, r): 15, 30, 45, 60, 90, 105, 150. *Right-permutive:* f = r ⊕ φ(l, c): 90, 105, 106, 150, 154, 170.
- *Two-phase rules:* 23, 77, 178, 232, as in the self-image study.
- *Wall classes:* the 39 classes with a wall (Kůrka's blocking word) from the boundary-criterion study, 15 equicontinuous (K1) and 24 almost equicontinuous (K2), after Schüle and Stoop (2012) as listed in `klassen_88.csv` there.

**Exactly zero.** A mutual information computed in floating point is never exactly zero, and it scales with the square of the difference between the laws, so that a threshold cannot separate "zero" from "small". Every statement "exactly zero" in this report therefore rests on the integer test of Section 2: at ε = 1/4 all probabilities are integers over a common denominator and are compared exactly. The test is rigorous for ε = 1/4; that the zeros are identities in ε is shown for the light cone, the one-sided classes, the additive rules and the one-time pad by proof (3.1, 3.3, 3.5) and for all cases by a randomised test.

**Privacy without noise.** For ε = 0 the dynamics is the map F, and privacy is a property of the state. B2 is called *private in the state (b1, r)* if, with the content b1 of B1 and the state r of the rest held fixed, the trajectory of B1 is the same for all 2^m contents of B2, at all times t ≥ 0. This is the local relation ≈_(a,r) of Definition 5 of the theory. Without noise the trajectory is a function of the state, so that it is the same as G = 0 at all horizons, state by state. "Private in most states" means: in more than half of the 2^(n−m) states (b1, r), in both directions *[inferred]*.

**What was taken over and what was inferred.**

- *From the two earlier studies:* chain, noise, ring, rule numbers and the 88 representatives; intervention as a start in a set state and the reference as a weighting; the image under intervention as a conditional mutual information at horizon k; the horizons k = 1 to 24 and the maximum over them as one value; the self-share e with its limit of definition 0.01 bit; λ_l and λ_r; the kink; the two-phase rules; the wall classes with K1 and K2. (The threshold 0.01 bit for "has an image" also comes from the self-image study; that it is the threshold of the section is an inference and is listed below, in one place only *[after verification, finding 4]*.)
- *From the section itself:* two blocks with a gap of d cells and the rest; F with the rest averaged out and G with the rest held fixed; the references u and "the product of the marginals of π"; 12 cells, m = 2 and ε = 0.01 as the default.
- *Inferred, because the section does not say it.* Together the numbers fix these choices; not every number does so alone. The other readings that were tried are named with each item and listed in `tabellen/t13_lesarten.csv` *[after verification, finding 4; the first version called each choice "the only one found"]*:
  1. "Carries a mutual image at gap d" means: W^F under u exceeds 0.01 bit in both directions, k ≤ 24. This reproduces all ten counts (82, 74, 53, 42, 46 and 80, 42, 8, 7, 10). Threshold and horizon are those of the self-image study (its Table 6: "largest e with world image > 0.01 bit"); that they are meant here is the inference. The threshold is narrowly fixed: only thresholds from 0.00968 to 0.01005 bit give all ten counts. The horizon is not: every limit from 24 to 33 gives them. Other measures do not: with G instead of F the counts at ε = 0.01 would be 83, 79, 72, 62, 63, with both images at one common horizon 80, 63, 46, 41, 46, under π⊗ 72, 65, 47, 44, 44; with the threshold 0.005 bit 82, 75, 61, 50, 50, with 0.02 bit 82, 72, 49, 38, 37.
  2. "The product of the marginals of π" is the product of three marginals, π_B1 ⊗ π_B2 ⊗ π_R; this is also the product reference of the theory (Definition 3). The kink 0.704 alone does not decide it: it results as well if the mutual image is measured by G or at one common horizon, and under π_B ⊗ π_E if the image is measured by G; the single-cell marginals give 0.7035, which rounds to 0.703. With π_B ⊗ π_E and F, the weighting of the self-image study, the kink would stay at 0.944 for every gap. What decides is the 0.661 bit of rule 7: it results only with F under π⊗ at d = 0 (with G 0.706 bit; with F under u 0.588, under the single-cell marginals 0.593, under π_B ⊗ π_E 0.936, with π as weights 0.203 bit).
  3. The three numbers on the two-phase rules belong to the gap d = 1 on 12 cells with m = 2. The 0.643 bit fix this: no other ring, block size or gap gives them. The 0.0023 bit alone would not: at d = 1 they result for all four classes also on 8 and 10 cells, and for the classes 23 and 232 on 7, 9 and 11 cells.
  4. The 2.709 bit belong to m = 3 and ε = 0.001, although the section announces m = 2 and ε = 0.01 as the default; with two cells G cannot exceed 2 bit. They are the largest G among the arrangements in which F is zero at all horizons, which is how the section's sentence reads; the largest G at a single horizon with F_k = 0 would be 2.868 bit. No other reading that gives 2.709 was found.
  5. "24 wall classes" are the 24 almost equicontinuous classes (K2), the classes in which privacy without noise depends on the state at d ≥ 3; the count 23 belongs to d = 3 and d = 4 with m = 2 on 12 cells. This is weakly fixed: 23 results also if one direction suffices or if the mean of the two directions is taken, and at d = 3 on 10 and 11 cells.
  6. For rule 7, the self-share is taken under π, the mutual image under the product of the marginals, at d = 0. No other reading that gives 0.661 was found (other gaps: 0.698, 0.677, 0.707 bit).

## 2. Method and checks

- **Stationary distribution:** `pi_gth.c`, written anew with the method of the two earlier studies: reduction to the chain of the images A_t = F(X_t) on the image of F, Q(a, b) = Σ_(x: F(x) = b) N(a, x), Grassmann–Taksar–Heyman elimination without subtractions, then π = μN by the fast Kronecker application. The noise matrix N is never formed; Q has the size of the image of F (on 12 cells between 98 and 4032 states where F is not bijective; bijective F gives the uniform π). 1,848 solutions, residual ‖πP − π‖₁ at most 5.81e-14, recomputed by `wechsel` on every run; all solutions for 12 cells together took 11 minutes.
- **Profiles:** `wechsel.c`. Backward recursion g_k(x, ·) = P(B1_(t+k) = · | X_t = x) via g_k(x, ·) = (N g_(k−1))(F(x), ·), with N applied as a Kronecker product, one two-point mixing per cell; the arrays have 2^n × 2^m entries. For every gap, reference and horizon the joint tables of (B1_(t+k), B1_t, B2_t) and of (B1_(t+k), B1_t, R_t) are accumulated from g_k and the weights, and F, G, Self, Rec and the image of the rest follow from them; G is summed term by term in the Kullback–Leibler form. One run for 12 cells, one ε, both block sizes, nine or seven gaps, five references and 25 horizons takes about half a second.
- **Unconditional image** *[added after verification, finding 2]*: `unbedingt.c`. The same recursion; from the joint table of (B1_(t+k), B1_t, B2_t) it computes U_k = I(B1_(t+k); B2_t) under u, π and π⊗ and, for comparison, F_k once more. `sweep_unbedingt.py` runs it for all classes, n = 6 to 12, both block sizes and k ≤ 24 (about half a minute in all).
- **Exact zero tests:** `exakt.c`. The same recursion in integer arithmetic. *Mode A (rigorous, ε = 1/4):* the numerators 4^(nk)·g_k(x, c) are integers below 2^576; they are carried modulo ten primes below 2^62 whose product exceeds 2^619, so that two numerators, or two sums of numerators over the rest, are equal as integers if and only if they agree modulo all ten primes (Chinese remainder theorem). G_k = 0 is tested as equality of g_k for all contents of B2 with B1 and rest fixed, F_k = 0 under u as equality of the sums over the rest. *Mode B (identity in ε, randomised):* the same recursion in the field of 2^61 − 1 elements with ε replaced by two pseudo-random residues; a polynomial in ε of degree at most 288 that is not zero vanishes at both with probability below 2·10⁻³². The two modes agree in all cases.
- **Privacy without noise:** `privat.c`. The classes of states with the same trajectory of B1 for all times are computed by partition refinement (c_0(x) = x_B1, c_(j+1)(x) = (c_j(x), c_j(F(x))) until the number of classes is stable); B2 is private in (b1, r) if the 2^m states with the contents of B2 lie in one class. `waende.py` repeats this in numpy and compares with the wall words proved in the boundary-criterion study.
- **Larger rings:** for 14 and 16 cells `wechsel` runs without π and with the reference u only (`sweep_gross.py`), horizons up to 48.
- **Reproducibility:** `build.sh` compiles the five programs, `run_all.sh` runs the whole study in order; every step skips the parts that are finished, so an interrupted run is simply started again. `recheck.py` compiles the programs anew from the sources and recomputes all profiles for 6 to 12 cells (k ≤ 24 and k ≤ 48), the unconditional image for 6 to 12 cells, the stationary distributions and the exact tests for 6 to 10 cells and privacy without noise: 3,450 files, 0 of them different from the stored ones (`recheck.csv`). The stored data therefore belong to the last version of the code.
- **Evaluation:** `analysis.py` (summaries), `checks.py` (Table 1), `tables.py` (the tables of this report as CSV in `tabellen/`), `make_report.py` (this text).

**Table 1.** Checks. "Largest deviation" is an absolute value in bit, for the exact tests the number of disagreements. The row "for comparison" is not a check.

| Check | Quantities | Cases | Largest deviation | Tolerance | Passed |
| --- | --- | --- | --- | --- | --- |
| Rule 204: Self = Rec = m(1 - h(eps_k)), F = G = FR = 0 (all references) | Rec, Self, F, G, FR | 26,250 | 2.8e-13 | 1e-09 | yes |
| Rule 0: everything 0 for k >= 1 (all references) | Rec, Self, F, G, FR | 25,200 | 1.6e-13 | 1e-09 | yes |
| Rule 170: overlap formula (shift), uniform reference | Rec, Self, F, G, FR | 5,250 | 3.0e-13 | 1e-09 | yes |
| Rule 15: overlap formula (shift), uniform reference | Rec, Self, F, G, FR | 5,250 | 3.0e-13 | 1e-09 | yes |
| Additive classes (0, 15, 51, 60, 90, 105, 150, 170, 204): closed form over GF(2), uniform reference | Rec, Self, F, G | 181,440 | 3.3e-13 | 1e-09 | yes |
| Unconditional image, additive classes: closed form over GF(2), uniform reference | U | 45,360 | 1.3e-14 | 1e-09 | yes |
| Unconditional image: F recomputed by unbedingt.c agrees with wechsel.c (u, pi, pm3) | F | 1,386,000 | 0.0e+00 | 1e-10 | yes |
| Unconditional image at k = 0 under pi equals I(B1;B2) of the stationary rows | U | 18,480 | 3.3e-14 | 1e-10 | yes |
| Unconditional image: U <= F under product references (u, pm3); U >= 0 | largest excess | 887,040 | 1.8e-13 | 1e-10 | yes |
| Rules 15, 170: all references agree with u (pi uniform) | Rec, Self, F, G, FR | 42,000 | 0.0e+00 | 1e-09 | yes |
| Adjacent blocks, k = 1: F = G = lam_r (1 - h(eps)) and lam_l (1 - h(eps)); zero for d >= 1 | F, G (u) | 18,480 | 9.8e-14 | 1e-09 | yes |
| Light cone: G = 0 for k <= min(d, d') (all references) | G, DG | 95,040 | 6.8e-16 | 1e-12 | yes |
| Light cone: F = 0 for k <= min(d, d') (product references u, pm3, pc) | F, DF | 57,024 | 3.7e-15 | 1e-12 | yes |
| For comparison, not a check: largest F inside the light cone under pi and pm2 (correlation, no image) | F | 38,016 | 2.757 | – | – |
| Self-image study (m = 2, 3; n = 6..12): I1 | I1 | 3,696 | 5.1e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): Z | Z | 3,696 | 5.1e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): e | e | 3,696 | 9.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): I1_u | I1_u | 3,696 | 5.8e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): Z_u | Z_u | 3,696 | 5.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): e_u | e_u | 3,696 | 5.1e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): Z_ap | Z_ap | 3,696 | 5.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): e_ap | e_ap | 3,696 | 8.9e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): W_u | W_u | 3,696 | 6.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): W_pi | W_pi | 3,696 | 5.3e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): W_ap | W_ap | 3,696 | 5.3e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): C | C | 3,696 | 5.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): H_B | H_B | 3,696 | 5.0e-12 | 1e-10 | yes |
| Self-image study (m = 2, 3; n = 6..12): H_pi | H_pi | 3,696 | 0.0e+00 | 1e-10 | yes |
| Chain rule Rec = Self + FR + G | Rec - Self - FR - G | 2,217,600 | 3.4e-13 | 1e-10 | yes |
| Capacity: Rec <= m (1 - h(eps)) | largest excess | 2,217,600 | 1.1e-13 | 1e-10 | yes |
| Own memory plus image: Self + F <= Rec and Self + G <= Rec | largest excess | 2,217,600 | 3.3e-13 | 1e-10 | yes |
| Product references (u, pm3, pc): F <= G | largest excess | 1,330,560 | 3.0e-13 | 1e-10 | yes |
| Non-negativity (rounding only) | most negative value | 2,217,600 | 1.6e-13 | 1e-10 | yes |
| Stationary: I(B1;B2) and I(B1;B2\|R) symmetric under d <-> d' | I_OS, I_OS_R | 18,480 | 2.4e-14 | 1e-10 | yes |
| Residual \|\|pi P - pi\|\|_1 (recomputed by wechsel) | all pi | 1,848 | 5.8e-14 | 1e-12 | yes |
| Dense transition matrix: rule 110, n = 7, eps = 0.1, m = 3, k <= 6 | Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3) | 532 | 5.0e-13 | 1e-09 | yes |
| Dense transition matrix: rule 73, n = 8, eps = 0.01, m = 2, k <= 6 | Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3) | 1,330 | 5.0e-13 | 1e-09 | yes |
| Dense transition matrix: rule 184, n = 6, eps = 0.001, m = 2, k <= 8 | Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3) | 1,026 | 4.8e-13 | 1e-09 | yes |
| Dense transition matrix: rule 232, n = 6, eps = 0.01, m = 3, k <= 5 | Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3) | 228 | 4.0e-13 | 1e-09 | yes |
| Dense transition matrix: rule 30, n = 8, eps = 0.01, m = 3, k <= 5 | Rec, Self, F, G, FR, DF, DG, stationary quantities; 5 references; U (u, pi, pm3) | 684 | 5.0e-13 | 1e-09 | yes |
| Forward batch (numpy): rule 110, n = 12, eps = 0.01, m = 2, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 702 | 4.7e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 232, n = 12, eps = 0.01, m = 2, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 702 | 2.2e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 7, n = 12, eps = 0.01, m = 3, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 546 | 4.9e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 30, n = 12, eps = 0.1, m = 2, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 702 | 4.1e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 90, n = 12, eps = 0.001, m = 3, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 546 | 2.3e-13 | 1e-09 | yes |
| Forward batch (numpy): rule 73, n = 12, eps = 0.001, m = 2, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 702 | 5.5e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 7, n = 12, eps = 0.001, m = 2, k <= 12 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 1,404 | 5.6e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 7, n = 12, eps = 0.01, m = 2, k <= 12 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 1,404 | 4.9e-14 | 1e-09 | yes |
| Forward batch (numpy): rule 5, n = 12, eps = 0.1, m = 2, k <= 6 | Rec, Self, F, G, FR (u, pm3); U (u, pm3, pi) | 702 | 6.0e-14 | 1e-09 | yes |
| Reflection and complement: non-representatives of 10 classes on 9 cells | Rec, Self, F, G, FR; 5 references | 412,500 | 7.6e-14 | 1e-09 | yes |
| Exact tests: eps = 1/4 (CRT) and identity in eps (random residues) agree | zG, zF | 295,680 | 0 | 0 | yes |
| Exact: first horizon with G > 0 = entry of S into the dependency cone of O | first horizon | 6,160 | 0 | 0 | yes |
| Exact: G = 0 at every horizon before the cone is entered | zG | 11,881 | 0 | 0 | yes |
| Exact: non-additive classes have G > 0 at every horizon from the entry on | zG | 126,620 | 0 | 0 | yes |
| Additive classes: GF(2) criterion (A_S = 0; Im A_S in Im A_R) against the exact tests | zG, zF | 15,120 | 0 | 0 | yes |
| Additive classes: "F = 0 at all horizons, G > 0 at some" for k <= 24 is the same set as over the full period | arrangements | 420 | 0 | 0 | yes |
| Unconditional image, additive classes: zero exactly where Im A_S lies in Im A_O + Im A_R (values <= 1e-12 there, >= 1e-4 elsewhere at eps <= 0.01) | U | 45,360 | 0 | 0 | yes |
| One-time-pad lemma (permutive classes): predicted zeros of F are exact zeros | zF | 993 | 0 | 0 | yes |
| Rules 30, 45, 106, 154: every exact zero of F with G > 0 is predicted by the lemma | zF | 244 | 0 | 0 | yes |
| Floating point on exact zeros of G: total variation DG | DG | 44,457 | 9.3e-16 | 1e-12 | yes |
| Floating point on exact zeros of G: \|G\| | G | 44,457 | 3.3e-16 | 1e-12 | yes |
| Floating point on exact zeros of F (u): total variation DF | DF | 56,379 | 3.7e-15 | 1e-12 | yes |
| Floating point on exact zeros of F (u): \|F\| | F | 56,379 | 2.7e-15 | 1e-12 | yes |

Source: `checks.csv`, produced by `code/checks.py` (from `profile/profile_n*.csv`, `exakt_nullen.csv`, `forward_check.csv` and `lab/experiments/self_image/automata/zusammenfassung.csv` of the repository). The quantities of the self-image study, in its names: I1 = I(B′; X), Z = inflow and e = self-share under π; I1_u, Z_u, e_u the same under u; Z_ap, e_ap under π_B ⊗ π_E; W_u, W_pi, W_ap the largest world image over k = 1 to 24 under the three weightings; C = I(B; E), H_B and H_pi under π. Here they are computed from the two-block profiles (world image = image of the rest plus G). zG, zF: G, F exactly zero.

The closed form for the additive classes (`additive_closed_form` in `checks.py`): over GF(2), B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ const ⊕ ξ, where ξ is a sum of independent noise bits; the noise bit added to cell c after the step t + k − j reaches the cells of B1 given by column c of the j-th power of the rule's matrix. The law of ξ follows from its Fourier coefficients φ(a) = (1 − 2ε)^(number of noise bits whose pattern has odd overlap with a), and under u the law of B1_(t+k) given some of the three parts is the law of ξ averaged over the span of the columns of the others. This gives Rec, Self, F and G for the classes 0, 15, 51, 60, 90, 105, 150, 170 and 204 at every ring, block size, gap, horizon and ε without the recursion of `wechsel.c`.

The other closed formulas: for rule 204, Self_k = Rec_k = m(1 − h(ε_k)) with ε_k = (1 − (1 − 2ε)^k)/2 and no image of anything. For rule 0 everything is zero for k ≥ 1. For the shifts 170 (x′_i = x_(i+1)) and 15 (x′_i = 1 − x_(i−1)), B1_(t+k) consists of the cells k to k + m − 1 (for 15: −k to −k + m − 1) of X_t; the number of these cells that lie in B1, in B2 and in the rest gives Self_k, F_k = G_k and the image of the rest, each times (1 − h(ε_k)). On the 44,457 exact zeros of G (three ε each) the floating-point total variation is at most 9.3e-16. The converse does not hold: at ε = 0.001 there are images that are exactly positive and numerically below 10⁻¹² (Section 3.6).

## 3. Results

The seven subsections follow the seven paragraphs of the section. Unless stated otherwise the numbers are for 12 cells, m = 2 and ε = 0.01, as in the section.

### 3.1 Near blocks see each other

**Closed form.** Let the blocks be adjacent (d = 0), d′ ≥ 1, m ≥ 2 and the reference u. Then for every ε

    F_1(2→1) = G_1(2→1) = λ_r (1 − h(ε)),        F_1(1→2) = G_1(1→2) = λ_l (1 − h(ε)).

*Proof.* Under u all cells are independent and uniform. Given B1 = b, the cell m − 1 of B1 becomes f(b_(m−2), b_(m−1), s) ⊕ η, where s is the leftmost cell of B2; the cell 0 becomes f(x_(n−1), b_0, b_1) ⊕ η′ with x_(n−1) in the rest, and the cells in between depend on b alone. Given b the parts are independent of each other, and only the cell m − 1 depends on B2. If f(b_(m−2), b_(m−1), 0) ≠ f(b_(m−2), b_(m−1), 1), this cell is a copy or a negation of the uniform bit s through a binary symmetric channel and carries 1 − h(ε) bit about it; otherwise it carries nothing. The pair (b_(m−2), b_(m−1)) is uniform, so the mean is λ_r(1 − h(ε)). Holding the rest fixed changes nothing: x_(n−1) enters only the cell 0, which is independent of B2 given b. The other direction is the mirror image. ∎

With a gap on both sides (d ≥ 1) the image after one step is zero. If there is no rest (n = 2m, here only m = 3 on 6 cells), both neighbours of B1 belong to B2 and the image is (λ_l + λ_r)(1 − h(ε)) in both directions. Checked in all 18,480 cases (88 classes, all n, m, ε and gaps): largest deviation 9.8e-14 bit. This is the closed form of the inflow of the self-image study, Z_u = (λ_l + λ_r)(1 − h(ε)), split into its two edges.

**Table 2.** The 88 classes by the pair of shares {λ_l, λ_r} (a class contains a rule and its mirror image, so the pair is unordered), and the image of adjacent blocks after one step in the two directions.

| smaller λ | larger λ | kind | Number | smaller image, ε = 0.01 | larger image, ε = 0.01 | smaller image, ε = 0.001 | smaller image, ε = 0.1 | Classes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | sealed | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0 51 204 |
| 0 | 0.5 | one-sided | 4 | 0.000 | 0.460 | 0.000 | 0.000 | 3 12 34 136 |
| 0 | 1 | one-sided | 3 | 0.000 | 0.919 | 0.000 | 0.000 | 15 60 170 |
| 0.25 | 0.25 | two-sided | 12 | 0.230 | 0.230 | 0.247 | 0.133 | 1 2 4 8 19 32 35 50 76 128 140 200 |
| 0.25 | 0.75 | two-sided | 16 | 0.230 | 0.689 | 0.247 | 0.133 | 7 11 13 14 25 28 38 42 44 56 … |
| 0.5 | 0.5 | two-sided | 31 | 0.460 | 0.460 | 0.494 | 0.266 | 5 6 9 10 18 23 24 27 29 33 … |
| 0.5 | 1 | two-sided | 4 | 0.460 | 0.919 | 0.494 | 0.266 | 30 45 106 154 |
| 0.75 | 0.75 | two-sided | 12 | 0.689 | 0.689 | 0.741 | 0.398 | 22 26 37 41 73 74 94 104 122 134 146 164 |
| 1 | 1 | two-sided | 3 | 0.919 | 0.919 | 0.989 | 0.531 | 90 105 150 |

Source: `tabellen/t02_benachbart.csv`, produced by `code/tables.py` (λ from the rule table; the images are checked against the profiles in Table 1).

All 78 two-sided classes therefore carry a mutual image after one step. The smallest value per direction belongs to λ = 1/4: 0.230 bit at ε = 0.01 (0.247 bit at ε = 0.001, 0.133 bit at ε = 0.1).

**With the gap it becomes rarer.** A class carries a mutual image at gap d if W^F under u exceeds 0.01 bit in both directions. Table 3 shows the number of classes.

**Table 3.** Number of classes (of 88) that carry a mutual image, by gap. First block: the definition of the section. Second block: what changes if one choice is varied (12 cells, m = 2). Third block: other rings (m = 2; on 8 to 11 cells fewer gaps exist). Fourth block: only horizons k ≤ d′, at which the image cannot have come the other way round the ring.

| Definition | n | m | ε | d = 0 | d = 1 | d = 2 | d = 3 | d = 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 2 | 0.001 | 82 | 74 | 58 | 51 | 54 |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 2 | 0.01 | 82 | 74 | 53 | 42 | 46 |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 2 | 0.1 | 80 | 42 | 8 | 7 | 10 |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 3 | 0.001 | 83 | 79 | 67 | 61 | – |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 3 | 0.01 | 83 | 78 | 60 | 61 | – |
| section: F under u, > 0.01 bit, k ≤ 24 | 12 | 3 | 0.1 | 80 | 59 | 13 | 21 | – |
| threshold 0.005 bit | 12 | 2 | 0.01 | 82 | 75 | 61 | 50 | 50 |
| threshold 0.005 bit | 12 | 2 | 0.1 | 80 | 59 | 13 | 13 | 19 |
| threshold 0.02 bit | 12 | 2 | 0.01 | 82 | 72 | 49 | 38 | 37 |
| threshold 0.02 bit | 12 | 2 | 0.1 | 78 | 21 | 3 | 5 | 6 |
| G instead of F | 12 | 2 | 0.01 | 83 | 79 | 72 | 62 | 63 |
| G instead of F | 12 | 2 | 0.1 | 80 | 72 | 32 | 12 | 19 |
| horizon k ≤ 12 | 12 | 2 | 0.01 | 81 | 73 | 53 | 41 | 45 |
| horizon k ≤ 12 | 12 | 2 | 0.1 | 80 | 42 | 8 | 7 | 10 |
| horizon k ≤ 48 | 12 | 2 | 0.001 | 82 | 74 | 58 | 51 | 54 |
| horizon k ≤ 48 | 12 | 2 | 0.01 | 82 | 74 | 57 | 44 | 46 |
| horizon k ≤ 48 | 12 | 2 | 0.1 | 80 | 42 | 8 | 7 | 10 |
| reference π⊗ instead of u | 12 | 2 | 0.01 | 72 | 65 | 47 | 44 | 44 |
| reference π⊗ instead of u | 12 | 2 | 0.1 | 78 | 39 | 8 | 7 | 10 |
| section's definition, k ≤ 24 | 8 | 2 | 0.01 | 83 | 77 | 63 | – | – |
| section's definition, k ≤ 24 | 8 | 2 | 0.1 | 81 | 56 | 35 | – | – |
| section's definition, k ≤ 24 | 9 | 2 | 0.01 | 83 | 76 | 64 | – | – |
| section's definition, k ≤ 24 | 9 | 2 | 0.1 | 81 | 50 | 22 | – | – |
| section's definition, k ≤ 24 | 10 | 2 | 0.01 | 83 | 75 | 59 | 57 | – |
| section's definition, k ≤ 24 | 10 | 2 | 0.1 | 80 | 47 | 13 | 21 | – |
| section's definition, k ≤ 24 | 11 | 2 | 0.01 | 83 | 74 | 55 | 51 | – |
| section's definition, k ≤ 24 | 11 | 2 | 0.1 | 80 | 45 | 10 | 10 | – |
| section's definition, k ≤ 24 | 14 | 2 | 0.01 | 82 | 72 | 51 | 40 | 35 |
| section's definition, k ≤ 24 | 14 | 2 | 0.1 | 78 | 42 | 5 | 2 | 5 |
| section's definition, k ≤ 48 | 14 | 2 | 0.01 | 82 | 72 | 55 | 41 | 35 |
| section's definition, k ≤ 48 | 14 | 2 | 0.1 | 78 | 42 | 5 | 2 | 5 |
| section's definition, k ≤ 24 | 16 | 2 | 0.01 | 82 | 72 | 51 | 38 | 34 |
| section's definition, k ≤ 24 | 16 | 2 | 0.1 | 78 | 40 | 3 | 2 | 2 |
| section's definition, k ≤ 48 | 16 | 2 | 0.01 | 82 | 72 | 55 | 39 | 34 |
| section's definition, k ≤ 48 | 16 | 2 | 0.1 | 78 | 40 | 3 | 2 | 2 |
| through the gap alone: horizons k ≤ d′ | 12 | 2 | 0.001 | 78 | 62 | 34 | 20 | 0 |
| through the gap alone: horizons k ≤ d′ | 12 | 2 | 0.01 | 78 | 62 | 32 | 11 | 0 |
| through the gap alone: horizons k ≤ d′ | 12 | 2 | 0.1 | 78 | 40 | 3 | 0 | 0 |
| through the gap alone: horizons k ≤ d′ | 14 | 2 | 0.001 | 78 | 62 | 34 | 23 | 9 |
| through the gap alone: horizons k ≤ d′ | 14 | 2 | 0.01 | 78 | 62 | 33 | 14 | 5 |
| through the gap alone: horizons k ≤ d′ | 14 | 2 | 0.1 | 78 | 40 | 3 | 0 | 0 |
| through the gap alone: horizons k ≤ d′ | 16 | 2 | 0.001 | 78 | 62 | 34 | 24 | 10 |
| through the gap alone: horizons k ≤ d′ | 16 | 2 | 0.01 | 78 | 62 | 33 | 14 | 5 |
| through the gap alone: horizons k ≤ d′ | 16 | 2 | 0.1 | 78 | 40 | 3 | 0 | 0 |

Source: `tabellen/t03_klassenzahlen.csv` (all variants, also m = 3 and ε = 0.001) and `tabellen/t03b_durch_die_luecke.csv` (through the gap alone: mutual, one-way, none, and the classes counted in addition), produced by `code/tables.py` from `profile/profile_n*.csv`, `profile/profile_k48_n12.csv` and `profile/profile_u_n14.csv`, `profile/profile_u_n16.csv`.

- **The section's ten counts are reproduced:** 82, 74, 53, 42, 46 at ε = 0.01 and 80, 42, 8, 7, 10 at ε = 0.1. At ε = 0.001 they are 82, 74, 58, 51, 54; for blocks of 3 cells 83, 78, 60, 61 at ε = 0.01 (d = 0 to 3; d = 3 is the symmetric position there).
- **Which classes.** At d = 0 these are the 78 two-sided classes and the one-sided classes 3, 15, 34, 170, whose image against the flow arrives the long way round the ring (3.3); missing are 0, 12, 51, 60, 136, 204. Table 4 lists every class.
- **Why d = 4 has more classes than d = 3.** On 12 cells with m = 2, d = 4 is the symmetric position with gaps of 4 and 4 cells; d = 3 has gaps of 3 and 5. A class that passes information in one direction only needs the long gap for the second image.
- **Ring.** On a ring the second image can come the other way round. At horizons k ≤ d′ this is excluded: an image then came through the gap between the blocks alone. Counted in this way (fourth block of Table 3), 78, 62, 32, 11, 0 classes carry a mutual image on 12 cells, 78, 62, 33, 14, 5 on 14 cells and 78, 62, 33, 14, 5 on 16 cells at ε = 0.01; the counts on 14 and 16 cells agree although the horizons differ by two steps. At d = 0 these are exactly the 78 two-sided classes. The section's definition counts 12, 20, 28 and 41 classes more at d = 1 to 4. In every one of them the weaker of the two images exceeds 0.01 bit on 12 cells only at horizons k > d′, at which it can have come round the ring. On 16 cells, 12, 20, 27 and 32 of them have an image through the gap in one direction only (k ≤ d′) and the others in neither: one block sees the other through the gap, the other only at horizons that allow the way round the ring, as for the four one-sided classes at d = 0. Through the gap alone, 7, 15, 29, 36, 32 classes are one-way in this sense at d = 0 to 4 and 3, 11, 26, 38, 51 carry no image in either direction. With the section's definition the counts on 16 cells are 82, 72, 51, 38, 34 at ε = 0.01 and 78, 40, 3, 2, 2 at ε = 0.1 (third block); a ring of 16 cells still closes within 24 steps. "It becomes rarer with the gap" holds more sharply without the ring: 78, 62, 33, 14, 5 instead of 82, 74, 53, 42, 46.
- **Horizon.** The images of some classes grow slowly: in 86 of the 792 pairs (class, gap) the maximum of F_k lies at the last horizon k = 24 *[after verification, finding 7: the first version counted 87; one pair, class 12 at g = 2, has values of 8e-16 bit, which is rounding]*. With k ≤ 48 the counts at ε = 0.01 are 82, 74, 57, 44, 46: at d = 2 the two-phase rules 23, 77, 178, 232 cross 0.01 bit, at d = 3 the classes 13, 78. At ε = 0.001 and 0.1 nothing changes.
- **Threshold.** The counts move with the threshold as Table 3 shows; the threshold 0.01 bit is the one of the self-image study. Closest to it at ε = 0.01 are rule 41 at d = 4 with 0.01005 bit (counted) and rule 30 at d = 3 with 0.00968 bit (not counted); at ε = 0.1 rule 10 at d = 4 with 0.01031 bit (counted). The smallest distance to the threshold, 2.4e-05 bit, is far above the rounding error, so the counts are numerically safe; a threshold moved by a few per cent changes single counts (`tabellen/t03c_schwellennah.csv`).

**Table 4.** All 88 classes on 12 cells, m = 2, ε = 0.01, reference u: mutual image min(W^F(2→1), W^F(1→2)) and the same with the rest held fixed, by gap. Kind: S sealed, 1 one-sided, 2 two-sided; K1, K2 wall classes, K3, K4 without walls.

| Class | Kind | λ_l | λ_r | F: d = 0 | d = 1 | d = 2 | d = 3 | d = 4 | G: d = 0 | d = 1 | d = 2 | d = 3 | d = 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | S, K1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 1 | 2, K1 | 0.25 | 0.25 | 0.238 | 0.062 | 0.000 | 0.000 | 0.000 | 0.277 | 0.105 | 0.002 | 0.000 | 0.000 |
| 2 | 2, K3 | 0.25 | 0.25 | 0.261 | 0.225 | 0.243 | 0.263 | 0.285 | 0.325 | 0.349 | 0.374 | 0.402 | 0.432 |
| 3 | 1, K3 | 0.5 | 0 | 0.417 | 0.417 | 0.462 | 0.513 | 0.571 | 0.457 | 0.505 | 0.558 | 0.618 | 0.686 |
| 4 | 2, K1 | 0.25 | 0.25 | 0.230 | 0.001 | 0.000 | 0.000 | 0.000 | 0.230 | 0.003 | 0.000 | 0.000 | 0.000 |
| 5 | 2, K1 | 0.5 | 0.5 | 0.460 | 0.132 | 0.003 | 0.000 | 0.000 | 0.460 | 0.209 | 0.005 | 0.001 | 0.000 |
| 6 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.128 | 0.096 | 0.108 | 0.126 | 0.577 | 0.305 | 0.328 | 0.379 | 0.405 |
| 7 | 2, K3 | 0.75 | 0.25 | 0.336 | 0.301 | 0.300 | 0.312 | 0.328 | 0.483 | 0.504 | 0.528 | 0.554 | 0.585 |
| 8 | 2, K1 | 0.25 | 0.25 | 0.230 | 0.000 | 0.000 | 0.000 | 0.000 | 0.230 | 0.000 | 0.000 | 0.000 | 0.000 |
| 9 | 2, K3 | 0.5 | 0.5 | 0.538 | 0.097 | 0.042 | 0.040 | 0.039 | 0.666 | 0.383 | 0.281 | 0.303 | 0.298 |
| 10 | 2, K3 | 0.5 | 0.5 | 0.467 | 0.414 | 0.351 | 0.368 | 0.387 | 0.484 | 0.509 | 0.535 | 0.564 | 0.606 |
| 11 | 2, K3 | 0.75 | 0.25 | 0.244 | 0.220 | 0.250 | 0.278 | 0.305 | 0.438 | 0.483 | 0.524 | 0.569 | 0.610 |
| 12 | 1, K1 | 0.5 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 13 | 2, K2 | 0.75 | 0.25 | 0.230 | 0.026 | 0.001 | 0.003 | 0.010 | 0.230 | 0.051 | 0.011 | 0.024 | 0.050 |
| 14 | 2, K3 | 0.75 | 0.25 | 0.309 | 0.146 | 0.158 | 0.165 | 0.206 | 0.490 | 0.388 | 0.432 | 0.427 | 0.499 |
| 15 | 1, K3 | 1 | 0 | 1.117 | 1.174 | 1.234 | 1.299 | 1.369 | 1.117 | 1.174 | 1.234 | 1.299 | 1.369 |
| 18 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.078 | 0.049 | 0.021 | 0.024 | 0.772 | 0.570 | 0.446 | 0.311 | 0.309 |
| 19 | 2, K1 | 0.25 | 0.25 | 0.297 | 0.030 | 0.002 | 0.000 | 0.000 | 0.300 | 0.053 | 0.008 | 0.001 | 0.000 |
| 22 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.091 | 0.025 | 0.006 | 0.005 | 1.056 | 0.793 | 0.556 | 0.428 | 0.398 |
| 23 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.042 | 0.005 | 0.001 | 0.000 | 0.460 | 0.104 | 0.025 | 0.006 | 0.002 |
| 24 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.189 | 0.153 | 0.167 | 0.182 | 0.460 | 0.467 | 0.506 | 0.548 | 0.595 |
| 25 | 2, K3 | 0.25 | 0.75 | 0.275 | 0.052 | 0.022 | 0.025 | 0.041 | 0.436 | 0.297 | 0.279 | 0.284 | 0.311 |
| 26 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.080 | 0.090 | 0.057 | 0.069 | 0.959 | 0.602 | 0.463 | 0.530 | 0.598 |
| 27 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.355 | 0.399 | 0.446 | 0.503 | 0.460 | 0.477 | 0.534 | 0.598 | 0.672 |
| 28 | 2, K2 | 0.75 | 0.25 | 0.240 | 0.035 | 0.005 | 0.001 | 0.003 | 0.338 | 0.127 | 0.025 | 0.013 | 0.031 |
| 29 | 2, K1 | 0.5 | 0.5 | 0.460 | 0.062 | 0.001 | 0.000 | 0.000 | 0.460 | 0.106 | 0.003 | 0.000 | 0.000 |
| 30 | 2, K3 | 1 | 0.5 | 0.460 | 0.003 | 0.008 | 0.010 | 0.013 | 0.614 | 0.377 | 0.457 | 0.627 | 0.820 |
| 32 | 2, K2 | 0.25 | 0.25 | 0.230 | 0.026 | 0.004 | 0.001 | 0.000 | 0.230 | 0.051 | 0.011 | 0.002 | 0.001 |
| 33 | 2, K2 | 0.5 | 0.5 | 0.466 | 0.142 | 0.011 | 0.002 | 0.000 | 0.741 | 0.309 | 0.111 | 0.038 | 0.012 |
| 34 | 1, K3 | 0 | 0.5 | 0.563 | 0.527 | 0.561 | 0.598 | 0.638 | 0.573 | 0.606 | 0.645 | 0.687 | 0.733 |
| 35 | 2, K3 | 0.25 | 0.25 | 0.381 | 0.185 | 0.222 | 0.253 | 0.299 | 0.384 | 0.275 | 0.316 | 0.367 | 0.437 |
| 36 | 2, K1 | 0.5 | 0.5 | 0.460 | 0.051 | 0.001 | 0.000 | 0.000 | 0.460 | 0.104 | 0.003 | 0.001 | 0.000 |
| 37 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.096 | 0.046 | 0.022 | 0.023 | 1.016 | 0.617 | 0.382 | 0.281 | 0.269 |
| 38 | 2, K3 | 0.25 | 0.75 | 0.359 | 0.347 | 0.423 | 0.410 | 0.499 | 0.506 | 0.551 | 0.594 | 0.649 | 0.703 |
| 40 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.024 | 0.003 | 0.003 | 0.007 | 0.460 | 0.108 | 0.032 | 0.014 | 0.018 |
| 41 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.098 | 0.024 | 0.010 | 0.010 | 0.962 | 0.647 | 0.474 | 0.410 | 0.433 |
| 42 | 2, K3 | 0.25 | 0.75 | 0.686 | 0.726 | 0.770 | 0.817 | 0.868 | 0.808 | 0.856 | 0.907 | 0.963 | 1.024 |
| 43 | 2, K3 | 0.5 | 0.5 | 0.597 | 0.334 | 0.191 | 0.198 | 0.302 | 0.723 | 0.540 | 0.424 | 0.500 | 0.590 |
| 44 | 2, K2 | 0.75 | 0.25 | 0.230 | 0.026 | 0.002 | 0.000 | 0.000 | 0.230 | 0.051 | 0.011 | 0.002 | 0.004 |
| 45 | 2, K3 | 1 | 0.5 | 0.460 | 0.016 | 0.022 | 0.043 | 0.100 | 0.598 | 0.390 | 0.499 | 0.659 | 0.831 |
| 46 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.321 | 0.348 | 0.378 | 0.411 | 0.476 | 0.511 | 0.549 | 0.591 | 0.637 |
| 50 | 2, K2 | 0.25 | 0.25 | 0.363 | 0.037 | 0.004 | 0.000 | 0.000 | 0.433 | 0.096 | 0.021 | 0.005 | 0.002 |
| 51 | S, K1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 54 | 2, K3 | 0.5 | 0.5 | 0.656 | 0.080 | 0.023 | 0.007 | 0.010 | 0.906 | 0.626 | 0.421 | 0.320 | 0.313 |
| 56 | 2, K3 | 0.75 | 0.25 | 0.252 | 0.161 | 0.180 | 0.206 | 0.229 | 0.399 | 0.445 | 0.498 | 0.554 | 0.607 |
| 57 | 2, K3 | 0.5 | 0.5 | 0.579 | 0.080 | 0.033 | 0.015 | 0.018 | 0.628 | 0.347 | 0.226 | 0.198 | 0.204 |
| 58 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.130 | 0.124 | 0.132 | 0.139 | 0.492 | 0.371 | 0.395 | 0.419 | 0.443 |
| 60 | 1, K3 | 1 | 0 | 0.000 | 0.258 | 0.593 | 0.270 | 0.000 | 0.458 | 0.536 | 0.593 | 0.768 | 0.940 |
| 62 | 2, K3 | 0.75 | 0.25 | 0.230 | 0.030 | 0.008 | 0.011 | 0.017 | 0.476 | 0.214 | 0.117 | 0.136 | 0.174 |
| 72 | 2, K1 | 0.5 | 0.5 | 0.460 | 0.063 | 0.000 | 0.000 | 0.000 | 0.460 | 0.102 | 0.000 | 0.000 | 0.000 |
| 73 | 2, K2 | 0.75 | 0.75 | 0.689 | 0.119 | 0.043 | 0.005 | 0.005 | 0.859 | 0.523 | 0.309 | 0.207 | 0.185 |
| 74 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.139 | 0.109 | 0.090 | 0.139 | 0.799 | 0.437 | 0.486 | 0.519 | 0.578 |
| 76 | 2, K1 | 0.25 | 0.25 | 0.230 | 0.002 | 0.000 | 0.000 | 0.000 | 0.230 | 0.005 | 0.000 | 0.000 | 0.000 |
| 77 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.042 | 0.005 | 0.001 | 0.000 | 0.460 | 0.104 | 0.025 | 0.006 | 0.002 |
| 78 | 2, K2 | 0.5 | 0.5 | 0.463 | 0.143 | 0.027 | 0.006 | 0.004 | 0.547 | 0.208 | 0.054 | 0.020 | 0.021 |
| 90 | 2, K4 | 1 | 1 | 0.919 | 0.000 | 0.000 | 0.000 | 0.000 | 1.617 | 1.444 | 1.174 | 1.064 | 1.064 |
| 94 | 2, K2 | 0.75 | 0.75 | 0.689 | 0.177 | 0.014 | 0.004 | 0.002 | 0.970 | 0.596 | 0.363 | 0.212 | 0.174 |
| 104 | 2, K2 | 0.75 | 0.75 | 0.689 | 0.056 | 0.020 | 0.002 | 0.001 | 0.874 | 0.438 | 0.197 | 0.072 | 0.043 |
| 105 | 2, K4 | 1 | 1 | 0.919 | 0.000 | 0.000 | 0.000 | 0.000 | 1.587 | 1.327 | 1.055 | 0.907 | 0.907 |
| 106 | 2, K3 | 0.5 | 1 | 0.460 | 0.059 | 0.120 | 0.080 | 0.144 | 0.607 | 0.509 | 0.611 | 0.749 | 0.912 |
| 108 | 2, K1 | 0.5 | 0.5 | 0.460 | 0.061 | 0.001 | 0.000 | 0.000 | 0.476 | 0.206 | 0.046 | 0.003 | 0.001 |
| 110 | 2, K3 | 0.25 | 0.75 | 0.284 | 0.035 | 0.006 | 0.003 | 0.011 | 0.654 | 0.353 | 0.325 | 0.321 | 0.399 |
| 122 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.162 | 0.023 | 0.009 | 0.008 | 1.053 | 0.840 | 0.646 | 0.508 | 0.525 |
| 126 | 2, K3 | 0.5 | 0.5 | 0.474 | 0.163 | 0.028 | 0.012 | 0.014 | 0.901 | 0.691 | 0.549 | 0.457 | 0.425 |
| 128 | 2, K2 | 0.25 | 0.25 | 0.230 | 0.035 | 0.006 | 0.001 | 0.000 | 0.230 | 0.052 | 0.011 | 0.002 | 0.001 |
| 130 | 2, K3 | 0.5 | 0.5 | 0.460 | 0.192 | 0.206 | 0.222 | 0.240 | 0.460 | 0.409 | 0.438 | 0.471 | 0.506 |
| 132 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.019 | 0.003 | 0.000 | 0.000 | 0.460 | 0.100 | 0.021 | 0.004 | 0.002 |
| 134 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.157 | 0.067 | 0.060 | 0.103 | 0.857 | 0.501 | 0.359 | 0.388 | 0.441 |
| 136 | 1, K2 | 0 | 0.5 | 0.000 | 0.001 | 0.002 | 0.004 | 0.011 | 0.001 | 0.002 | 0.004 | 0.009 | 0.021 |
| 138 | 2, K3 | 0.25 | 0.75 | 0.629 | 0.667 | 0.708 | 0.752 | 0.800 | 0.759 | 0.806 | 0.855 | 0.909 | 0.968 |
| 140 | 2, K2 | 0.25 | 0.25 | 0.230 | 0.005 | 0.000 | 0.001 | 0.004 | 0.246 | 0.014 | 0.002 | 0.004 | 0.010 |
| 142 | 2, K3 | 0.5 | 0.5 | 0.597 | 0.334 | 0.191 | 0.198 | 0.302 | 0.723 | 0.540 | 0.424 | 0.500 | 0.590 |
| 146 | 2, K3 | 0.75 | 0.75 | 0.689 | 0.057 | 0.014 | 0.003 | 0.002 | 0.930 | 0.697 | 0.494 | 0.364 | 0.321 |
| 150 | 2, K4 | 1 | 1 | 0.919 | 0.000 | 0.000 | 0.000 | 0.000 | 1.587 | 1.327 | 1.055 | 0.907 | 0.907 |
| 152 | 2, K3 | 0.25 | 0.75 | 0.368 | 0.224 | 0.070 | 0.077 | 0.084 | 0.554 | 0.378 | 0.315 | 0.343 | 0.374 |
| 154 | 2, K3 | 0.5 | 1 | 0.525 | 0.432 | 0.872 | 0.487 | 0.682 | 0.809 | 0.877 | 0.927 | 1.023 | 1.111 |
| 156 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.197 | 0.021 | 0.009 | 0.002 | 0.514 | 0.231 | 0.092 | 0.041 | 0.035 |
| 160 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.132 | 0.051 | 0.020 | 0.015 | 0.460 | 0.209 | 0.094 | 0.041 | 0.036 |
| 162 | 2, K3 | 0.25 | 0.75 | 0.587 | 0.621 | 0.658 | 0.698 | 0.741 | 0.716 | 0.756 | 0.798 | 0.843 | 0.892 |
| 164 | 2, K2 | 0.75 | 0.75 | 0.689 | 0.059 | 0.019 | 0.008 | 0.006 | 0.881 | 0.483 | 0.223 | 0.100 | 0.077 |
| 168 | 2, K2 | 0.25 | 0.75 | 0.230 | 0.070 | 0.077 | 0.097 | 0.141 | 0.233 | 0.107 | 0.119 | 0.151 | 0.217 |
| 170 | 1, K3 | 0 | 1 | 1.117 | 1.174 | 1.234 | 1.299 | 1.369 | 1.117 | 1.174 | 1.234 | 1.299 | 1.369 |
| 172 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.100 | 0.037 | 0.052 | 0.077 | 0.460 | 0.189 | 0.117 | 0.156 | 0.210 |
| 178 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.042 | 0.005 | 0.001 | 0.000 | 0.460 | 0.104 | 0.025 | 0.006 | 0.002 |
| 184 | 2, K3 | 0.5 | 0.5 | 0.651 | 0.355 | 0.252 | 0.214 | 0.363 | 0.728 | 0.548 | 0.433 | 0.471 | 0.584 |
| 200 | 2, K1 | 0.25 | 0.25 | 0.230 | 0.007 | 0.000 | 0.000 | 0.000 | 0.230 | 0.010 | 0.000 | 0.000 | 0.000 |
| 204 | S, K1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 232 | 2, K2 | 0.5 | 0.5 | 0.460 | 0.042 | 0.005 | 0.001 | 0.000 | 0.460 | 0.104 | 0.025 | 0.006 | 0.002 |

Source: `tabellen/t04_klassen_n12_m2.csv` (with both directions separately; `t04_klassen_n12_m3.csv` for m = 3), produced by `code/tables.py` from `anordnungen.csv`.

### 3.2 It never becomes lossless

**Bound.** For every reference, every arrangement and every horizon k ≥ 1

    Self_k + F_k ≤ Rec_k ≤ m (1 − h(ε)),        Self_k + G_k ≤ Rec_k,        F_k ≤ G_k (product references).

*Proof.* B1_(t+k) = Y ⊕ η, where η is the noise of the last step on the m cells of B1 and is independent of X_t and of Y. Hence H(B1_(t+k) | X_t) ≥ H(η) = m·h(ε) and Rec_k = H(B1_(t+k)) − H(B1_(t+k) | X_t) ≤ m − m·h(ε). Self_k + F_k = I(B1_(t+k); B1_t, B2_t) ≤ Rec_k, and Rec_k = Self_k + I(B1_(t+k); R_t | B1_t) + G_k by the chain rule. ∎

In the data the largest excess over the bound is 1.1e-13 bit and that of Self + F or Self + G over Rec 3.3e-13 bit (2,217,600 values each), that is, rounding. The bound is attained: (Self_k + F_k)/(m(1 − h(ε))) reaches 1.0000.

**The image stays below the entropy of the other block.** F_k and G_k are at most min(H(B2), m(1 − h(ε))), and with noise strictly less than H(B2), because every content of B1_(t+k) has positive probability from every start. Under u the largest share F_k/H(B2) over all classes, rings, block sizes, gaps and horizons is 0.9792 (rule 15, ε = 0.001, m = 2, adjacent blocks, k = 2: a shift has moved the whole neighbouring block in, 1 − h(ε_2)); under the product of the marginals the largest share is the same (0.9792), because π is uniform for the shifts. This is a one-way image; the other block holds nothing of the first at that horizon.

**Shifts in symmetric position.** For rule 170, B1_(t+k) consists of the cells k to k + m − 1 of X_t, each passed through k steps of noise. If the two gaps are equal, n = 2(m + d), then at k = m + d = n/2 the block B1 holds exactly the earlier content of B2 and B2 that of B1: F_k = G_k = m(1 − h(ε_(n/2))) in both directions and Self_k = 0. Rule 15 does the same with a complement.

- 6 cells, ε = 0.001, m = 2, d = 1, k = 3: 1.9412 bit in each direction, 0.9706 of the block; own memory 8e-17 bit. The same share for m = 3, d = 0.
- 12 cells, ε = 0.01, m = 2, d = 4, k = 6: 1.3685 bit in each direction, 0.6843 of the block; own memory 1e-14 bit.

**Table 5.** The class that comes closest to a lossless mutual image, per ring and ε, over all classes, m = 2 and 3 and all gaps (reference u). "Same horizon": max over k of min(F_k(2→1), F_k(1→2)), divided by m. "Own horizons": min(W^F(2→1), W^F(1→2))/m. Formula: 1 − h(ε_(n/2)) for a shift in symmetric position (even n).

| n | ε | Same horizon | Classes | Arrangement | k | Formula | Own horizons | Classes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 0.001 | 0.9706 | 15/170 | m=2,d=1 m=3,d=0 | 3 | 0.9706 | 0.9706 | 15/170 |
| 6 | 0.01 | 0.8086 | 15/170 | m=2,d=1 m=3,d=0 | 3 | 0.8086 | 0.8086 | 15/170 |
| 6 | 0.1 | 0.3540 | 90/105/150 | m=3,d=0 | 1 | 0.1984 | 0.3540 | 90/105/150 |
| 7 | 0.001 | 0.6490 | 90 | m=3,d=0 | 2 | – | 0.9625 | 15/170 |
| 7 | 0.01 | 0.5481 | 90 | m=3,d=0 | 2 | – | 0.7632 | 15/170 |
| 7 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | – | 0.2655 | 90/105/150 |
| 8 | 0.001 | 0.9625 | 15/170 | m=2,d=2 m=3,d=1 | 4 | 0.9625 | 0.9625 | 15/170 |
| 8 | 0.01 | 0.7632 | 15/170 | m=2,d=2 m=3,d=1 | 4 | 0.7632 | 0.7632 | 15/170 |
| 8 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | 0.1247 | 0.2655 | 90/105/150 |
| 9 | 0.001 | 0.6416 | 15/170 | m=3,d=1 | 4 | – | 0.9547 | 15/170 |
| 9 | 0.01 | 0.5088 | 15/170 | m=3,d=1 | 4 | – | 0.7220 | 15/170 |
| 9 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | – | 0.2655 | 90/105/150 |
| 10 | 0.001 | 0.9547 | 15/170 | m=2,d=3 m=3,d=2 | 5 | 0.9547 | 0.9547 | 15/170 |
| 10 | 0.01 | 0.7220 | 15/170 | m=2,d=3 m=3,d=2 | 5 | 0.7220 | 0.7220 | 15/170 |
| 10 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | 0.0789 | 0.2655 | 90/105/150 |
| 11 | 0.001 | 0.6365 | 15/170 | m=3,d=2 | 5 | – | 0.9473 | 15/170 |
| 11 | 0.01 | 0.4813 | 15/170 | m=3,d=2 | 5 | – | 0.6843 | 15/170 |
| 11 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | – | 0.2655 | 90/105/150 |
| 12 | 0.001 | 0.9473 | 15/170 | m=2,d=4 m=3,d=3 | 6 | 0.9473 | 0.9473 | 15/170 |
| 12 | 0.01 | 0.6843 | 15/170 | m=2,d=4 m=3,d=3 | 6 | 0.6843 | 0.6843 | 15/170 |
| 12 | 0.1 | 0.2655 | 90/105/150 | m=2,d=0 | 1 | 0.0502 | 0.2655 | 90/105/150 |

Source: `tabellen/t05_am_naechsten.csv`, produced by `code/tables.py` from `anordnungen.csv`.

- **Even rings, ε = 0.001 and 0.01:** the shifts 15 and 170 in symmetric position are the closest in all eight cases, measured by F, with exactly the value of the formula. The section's two numbers are the entries for 6 cells at ε = 0.001 and 12 cells at ε = 0.01.
- **ε = 0.1:** the shifts are not the closest. On 12 cells a shift in symmetric position keeps 0.050 of the block after its 6 steps; the XOR rules 90, 105 and 150 with adjacent blocks hold 0.266 of it after one step (λ_l = λ_r = 1: one of the two cells is a noisy copy of a cell of the other block). The section's sentence "the closest are the shifts in symmetric position" needs the restriction to small noise.
- **Odd rings** have no symmetric position. At their own horizons the shifts are still the closest; at one common horizon they reach only two thirds of that, and on 7 cells rule 90 is slightly ahead.
- **With the rest held fixed (G) the shifts are not the closest** *[after the check of the note, Ü1]*. Table 5 compares F only. Measured by G in the same way, both directions at the same horizon and divided by m, rule 90 with adjacent blocks is ahead of them at ε = 0.001 and 0.01 on every ring of 7 to 12 cells; on 6 cells it ties with them. On 12 cells (m = 2, k = 2) it holds 0.9706 and 0.8086 of the block, against 0.9473 and 0.6843 for the shifts, for which G = F. After two steps each cell of B1 is there the sum of a cell of B2 and a cell of the rest: with the rest known it is a noisy copy of the cell of B2, with the rest averaged out a fair coin (3.5). At ε = 0.1 the rules of Table 5 lead in G as well.
- **At that horizon neither block knows anything about itself.** For the shifts this is exact: Self_k = 0 when no cell of B1_(t+k) comes from B1. The bound would allow own memory up to m(h(ε_(n/2)) − h(ε)); it is the dynamics that has moved the content away.

**Which measure: with or without the block's own earlier state** *[after verification, finding 2]*. Table 5 measures closeness by F_k = I(B1_(t+k); B2_t | B1_t). F_k = H(B2) means H(B2_t | B1_(t+k), B1_t) = 0: the other block can be read off the later state of B1 together with its earlier state. The theory calls an image lossless if the later state alone suffices, H(B2_t | B1_(t+k)) = 0 (Definition 1 of [`../proofs/proofs.md`](../proofs/proofs.md)). The measure that belongs to it is the unconditional image U_k = I(B1_(t+k); B2_t) = H(B2) − H(B2_t | B1_(t+k)). Under a product reference U_k ≤ F_k, because B2_t and B1_t are independent, and the inequality can be strict in the extreme: for a′ = a ⊕ b, F = 1 bit and U = 0. U was computed anew for all classes, rings, block sizes, gaps and horizons (`unbedingt.c`) under u, under π⊗ and under π, and checked in 5 ways (Table 1).

**Table 5a.** As Table 5, with the unconditional image U_k in place of F_k, divided by H(B2) under the reference: the class that comes closest to a lossless mutual image in the sense of Definition 1 of the theory, per ring and ε, over all classes, m = 2 and 3 and all gaps. Reference u: under intervention, the blocks and the rest set independently and uniformly. Reference π: the stationary process, in which correlation counts as image; "at k = 0" is the share that the two blocks hold of each other at the same time, I(B1; B2)/H(B2), for the arrangement in the column before. "Shifts": the best value of the classes 15/170.

| Reference | n | ε | Same horizon | Classes | Arrangement | k | at k = 0 | Own horizons | Classes | Shifts, same horizon |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u | 6 | 0.001 | 0.9706 | 15/170 | m=2,d=1 m=3,d=0 | 3 | – | 0.9706 | 15/170 | 0.9706 |
| u | 6 | 0.01 | 0.8086 | 15/170 | m=2,d=1 m=3,d=0 | 3 | – | 0.8086 | 15/170 | 0.8086 |
| u | 6 | 0.1 | 0.2133 | 15/170 | m=3,d=0 | 2 | – | 0.2133 | 15/170 | 0.2133 |
| u | 7 | 0.001 | 0.6471 | 15/170 | m=3,d=0 | 3 | – | 0.9625 | 15/170 | 0.6471 |
| u | 7 | 0.01 | 0.5391 | 15/170 | m=3,d=0 | 3 | – | 0.7632 | 15/170 | 0.5391 |
| u | 7 | 0.1 | 0.1322 | 15/170 | m=3,d=0 | 3 | – | 0.1322 | 15/170 | 0.1322 |
| u | 8 | 0.001 | 0.9625 | 15/170 | m=2,d=2 m=3,d=1 | 4 | – | 0.9625 | 15/170 | 0.9625 |
| u | 8 | 0.01 | 0.7632 | 15/170 | m=2,d=2 m=3,d=1 | 4 | – | 0.7632 | 15/170 | 0.7632 |
| u | 8 | 0.1 | 0.1322 | 15/170 | m=3,d=1 | 3 | – | 0.1322 | 15/170 | 0.1322 |
| u | 9 | 0.001 | 0.6416 | 15/170 | m=3,d=1 | 4 | – | 0.9547 | 15/170 | 0.6416 |
| u | 9 | 0.01 | 0.5088 | 15/170 | m=3,d=1 | 4 | – | 0.7220 | 15/170 | 0.5088 |
| u | 9 | 0.1 | 0.0831 | 15/170 | m=3,d=1 | 4 | – | 0.0831 | 15/170 | 0.0831 |
| u | 10 | 0.001 | 0.9547 | 15/170 | m=2,d=3 m=3,d=2 | 5 | – | 0.9547 | 15/170 | 0.9547 |
| u | 10 | 0.01 | 0.7220 | 15/170 | m=2,d=3 m=3,d=2 | 5 | – | 0.7220 | 15/170 | 0.7220 |
| u | 10 | 0.1 | 0.0831 | 15/170 | m=3,d=2 | 4 | – | 0.0831 | 15/170 | 0.0831 |
| u | 11 | 0.001 | 0.6365 | 15/170 | m=3,d=2 | 5 | – | 0.9473 | 15/170 | 0.6365 |
| u | 11 | 0.01 | 0.4813 | 15/170 | m=3,d=2 | 5 | – | 0.6843 | 15/170 | 0.4813 |
| u | 11 | 0.1 | 0.0734 | 5/10/160 | m=2,d=0 | 1 | – | 0.0734 | 5/10/160 | 0.0526 |
| u | 12 | 0.001 | 0.9473 | 15/170 | m=2,d=4 m=3,d=3 | 6 | – | 0.9473 | 15/170 | 0.9473 |
| u | 12 | 0.01 | 0.6843 | 15/170 | m=2,d=4 m=3,d=3 | 6 | – | 0.6843 | 15/170 | 0.6843 |
| u | 12 | 0.1 | 0.0734 | 5/10/160 | m=2,d=0 | 1 | – | 0.0734 | 5/10/160 | 0.0526 |
| π | 6 | 0.001 | 0.9706 | 15/170 | m=2,d=1 m=3,d=0 | 3 | 0.0000 | 0.9706 | 15/170 | 0.9706 |
| π | 6 | 0.01 | 0.8086 | 15/170 | m=2,d=1 m=3,d=0 | 3 | 0.0000 | 0.8086 | 15/170 | 0.8086 |
| π | 6 | 0.1 | 0.2133 | 15/170 | m=3,d=0 | 2 | 0.0000 | 0.2133 | 15/170 | 0.2133 |
| π | 7 | 0.001 | 0.9629 | 7 | m=2,d=1 | 7 | 0.9536 | 0.9639 | 7 | 0.6471 |
| π | 7 | 0.01 | 0.7567 | 7 | m=2,d=1 | 7 | 0.7044 | 0.7632 | 15/170 | 0.5391 |
| π | 7 | 0.1 | 0.1396 | 23/232 | m=2,d=0 | 1 | 0.1209 | 0.1396 | 23/232 | 0.1322 |
| π | 8 | 0.001 | 0.9635 | 7 | m=2,d=2 | 8 | 0.9470 | 0.9635 | 7 | 0.9625 |
| π | 8 | 0.01 | 0.7632 | 15/170 | m=2,d=2 m=3,d=1 | 4 | 0.0000 | 0.7632 | 15/170 | 0.7632 |
| π | 8 | 0.1 | 0.1322 | 15/170 | m=3,d=1 | 3 | 0.0000 | 0.1322 | 15/170 | 0.1322 |
| π | 9 | 0.001 | 0.9609 | 7 | m=2,d=2 | 9 | 0.9408 | 0.9630 | 7 | 0.6416 |
| π | 9 | 0.01 | 0.7398 | 7 | m=2,d=2 | 9 | 0.6353 | 0.7456 | 7 | 0.5088 |
| π | 9 | 0.1 | 0.1299 | 5 | m=2,d=0 | 1 | 0.0552 | 0.1299 | 5 | 0.0831 |
| π | 10 | 0.001 | 0.9626 | 7 | m=2,d=3 | 10 | 0.9333 | 0.9626 | 7 | 0.9547 |
| π | 10 | 0.01 | 0.7414 | 7 | m=2,d=3 | 10 | 0.5982 | 0.7414 | 7 | 0.7220 |
| π | 10 | 0.1 | 0.1301 | 5 | m=2,d=0 | 1 | 0.0556 | 0.1301 | 5 | 0.0831 |
| π | 11 | 0.001 | 0.9590 | 7 | m=2,d=3 | 11 | 0.9262 | 0.9621 | 7 | 0.6365 |
| π | 11 | 0.01 | 0.7233 | 7 | m=2,d=3 | 11 | 0.5654 | 0.7319 | 7 | 0.4813 |
| π | 11 | 0.1 | 0.1299 | 5 | m=2,d=0 | 1 | 0.0552 | 0.1299 | 5 | 0.0526 |
| π | 12 | 0.001 | 0.9618 | 7 | m=2,d=4 | 12 | 0.9180 | 0.9618 | 7 | 0.9473 |
| π | 12 | 0.01 | 0.7280 | 7 | m=2,d=4 | 12 | 0.5297 | 0.7280 | 7 | 0.6843 |
| π | 12 | 0.1 | 0.1299 | 5 | m=2,d=0 | 1 | 0.0552 | 0.1299 | 5 | 0.0526 |

Source: `tabellen/t05c_am_naechsten_unbedingt.csv` (also m = 2 alone and the reference π⊗), produced by `code/tables.py` from `unbedingt_anordnungen.csv` (`code/analysis.py`, from `profile/unbedingt_n*.csv`).

- **Under intervention (u), ε = 0.001 and 0.01:** the shifts are the closest on every ring, with the same values as in Table 5 on the even rings. For a shift B1_(t+k) consists of earlier cells of the ring and does not depend on B1_t beyond them, so that U = F. The section's 0.971 and 0.684 hold in both readings.
- **The XOR rules hold nothing without the block's own earlier state.** On 12 cells the unconditional image of the rules 90, 105 and 150 under u is exactly zero at every horizon in all 48 arrangements (48 of 48; criterion below), also for adjacent blocks, where F_1 = 0.531 bit at ε = 0.1: the cell of B1 next to B2 becomes the sum of a cell of B2 and of cells of B1, and without these cells of B1 the sum is a fair coin. Their place in Table 5 at ε = 0.1 is therefore a property of the conditional measure. On the smaller rings they do hold an unconditional image in some arrangements (rule 90: 20 of 70; rules 105 and 150: 5 of 70 each; `tabellen/t05d_additiv_unbedingt.csv`).
- **Under intervention (u), ε = 0.1:** on 6 to 10 cells the shifts are still the closest; on 11 and 12 cells the classes 5/10/160 with adjacent blocks are, with 0.0734 of the block at k = 1, against 0.0526 for the shifts (0.0502 with m = 2). The restriction "small noise only" for the section's sentence holds in both readings on 12 cells; which classes take the place of the shifts depends on the reading.
- **In the stationary process (π)** the ranking is different, because there correlation counts: the loss of Definition 1 is stated under π, and under π the blocks of a nearly periodic world know each other without any flow. On 12 cells rule 7 at d = 4 and k = 12 reaches 0.9618 (ε = 0.001) and 0.7280 (ε = 0.01) of the block, against 0.9473 and 0.6843 for the shifts; 0.918 and 0.530 of the block are already there at the same time (k = 0). This is the observed image, not an image under intervention: under u the same arrangement of rule 7 reaches 0.238 and 0.164. "The shifts come closest" is a statement about images under intervention. This item goes beyond the verifier's finding and has not been seen by the verifier.

*Criterion for the additive classes.* With B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ const ⊕ ξ as in 3.5 and the reference u, the law of B1_(t+k) given b2 is the law of ξ averaged over im A_1 + im A_R and shifted by A_2·b2; by the Fourier argument of 3.5 it determines A_2·b2 modulo im A_1 + im A_R. Hence U_k = 0 ⇔ im A_2 ⊆ im A_1 + im A_R. The criterion was evaluated over preperiod and period of the matrix powers, so "every horizon" means every k ≥ 1, and it agrees with the computed values (Table 1).

### 3.3 One-way images

**Dependency cone.** B1_(t+k) is a function of the noise and of those cells of X_t that lie at most k cells to the left of B1 if f depends on its left argument, and at most k cells to the right if f depends on its right argument. If f does not depend on the right neighbour, B1 never depends on cells to its right, except through the ring. Hence for a rule that depends only on the left neighbour (information moves to the right) the image of a block on the right in the block on the left is exactly zero for k ≤ d′: the content has to travel the d′ cells of the other gap. With the flow the image is zero for k ≤ d (light cone).

The exact tests confirm this and show that it is sharp: in all 6,160 cases (88 classes, n = 6 to 12, m = 2 and 3, all gaps) the first horizon at which G is not exactly zero is the horizon at which the source block enters the dependency cone, k = d + 1 with the flow and k = d′ + 1 against it.

**Table 6.** The seven one-sided classes on 12 cells, m = 2, ε = 0.01, reference u. "With the flow": the image of the upstream block in the downstream block. "Against the flow": the image of the downstream block in the upstream block. First k: first horizon with G exactly positive (exact test); "never" in a column W^F: F is exactly zero at all horizons 1 to 24.

| Class | Flow | d | d′ | With: first k | W^F | W^G | Against: first k | W^F | W^G |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | right | 0 | 8 | 1 | 0.998 | 1.084 | 9 | 0.417 | 0.457 |
| 3 | right | 1 | 7 | 2 | 0.804 | 0.958 | 8 | 0.417 | 0.505 |
| 3 | right | 2 | 6 | 3 | 0.714 | 0.854 | 7 | 0.462 | 0.558 |
| 3 | right | 3 | 5 | 4 | 0.637 | 0.764 | 6 | 0.513 | 0.618 |
| 3 | right | 4 | 4 | 5 | 0.571 | 0.686 | 5 | 0.571 | 0.686 |
| 12 | right | 0 | 8 | 1 | 0.460 | 0.460 | 9 | 0.000 | 0.000 |
| 12 | right | 1 | 7 | 2 | 0.005 | 0.016 | 8 | 0.000 | 0.000 |
| 12 | right | 2 | 6 | 3 | 0.000 | 0.000 | 7 | 0.000 | 0.000 |
| 12 | right | 3 | 5 | 4 | 0.000 | 0.000 | 6 | 0.000 | 0.000 |
| 12 | right | 4 | 4 | 5 | 0.000 | 0.000 | 5 | 0.000 | 0.000 |
| 15 | right | 0 | 8 | 1 | 1.719 | 1.719 | 9 | 1.117 | 1.117 |
| 15 | right | 1 | 7 | 2 | 1.617 | 1.617 | 8 | 1.174 | 1.174 |
| 15 | right | 2 | 6 | 3 | 1.526 | 1.526 | 7 | 1.234 | 1.234 |
| 15 | right | 3 | 5 | 4 | 1.444 | 1.444 | 6 | 1.299 | 1.299 |
| 15 | right | 4 | 4 | 5 | 1.369 | 1.369 | 5 | 1.369 | 1.369 |
| 34 | left | 0 | 8 | 1 | 0.976 | 0.976 | 9 | 0.563 | 0.573 |
| 34 | left | 1 | 7 | 2 | 0.784 | 0.903 | 8 | 0.527 | 0.606 |
| 34 | left | 2 | 6 | 3 | 0.730 | 0.840 | 7 | 0.561 | 0.645 |
| 34 | left | 3 | 5 | 4 | 0.681 | 0.784 | 6 | 0.598 | 0.687 |
| 34 | left | 4 | 4 | 5 | 0.638 | 0.733 | 5 | 0.638 | 0.733 |
| 60 | right | 0 | 8 | 1 | 1.644 | 1.644 | 9 | never | 0.458 |
| 60 | right | 1 | 7 | 2 | 0.809 | 1.458 | 8 | 0.258 | 0.536 |
| 60 | right | 2 | 6 | 3 | 1.242 | 1.242 | 7 | 0.593 | 0.593 |
| 60 | right | 3 | 5 | 4 | 0.587 | 1.113 | 6 | 0.270 | 0.768 |
| 60 | right | 4 | 4 | 5 | never | 0.940 | 5 | never | 0.940 |
| 136 | left | 0 | 8 | 1 | 0.494 | 0.494 | 9 | 0.000 | 0.001 |
| 136 | left | 1 | 7 | 2 | 0.167 | 0.227 | 8 | 0.001 | 0.002 |
| 136 | left | 2 | 6 | 3 | 0.069 | 0.103 | 7 | 0.002 | 0.004 |
| 136 | left | 3 | 5 | 4 | 0.029 | 0.046 | 6 | 0.004 | 0.009 |
| 136 | left | 4 | 4 | 5 | 0.011 | 0.021 | 5 | 0.011 | 0.021 |
| 170 | left | 0 | 8 | 1 | 1.719 | 1.719 | 9 | 1.117 | 1.117 |
| 170 | left | 1 | 7 | 2 | 1.617 | 1.617 | 8 | 1.174 | 1.174 |
| 170 | left | 2 | 6 | 3 | 1.526 | 1.526 | 7 | 1.234 | 1.234 |
| 170 | left | 3 | 5 | 4 | 1.444 | 1.444 | 6 | 1.299 | 1.299 |
| 170 | left | 4 | 4 | 5 | 1.369 | 1.369 | 5 | 1.369 | 1.369 |

Source: `tabellen/t06_einseitig.csv` (also m = 3 and the other ε), produced by `code/tables.py` from `anordnungen.csv` and `exakt_nullen.csv`.

- **Exactly zero against the flow until the ring closes:** first horizon k = d′ + 1 in all seven classes and all gaps, also for m = 3 and on all rings.
- **Which side the gap is on decides who sees whom.** In the arrangement (d, d′) the downstream block sees after d + 1 steps, the upstream block after d′ + 1; in the symmetric position both see at the same time.
- **How much the downstream block sees.** For adjacent blocks at least 0.460 bit in all seven classes (closed form). With a gap, k = d + 1 is the first horizon with an exactly positive image with the flow, but the image need not be large: class 12 (a wall class whose rule satisfies F² = F) has 0.0053 bit at d = 1 and 0.0001 bit at d = 2; class 136 has 0.167, 0.069, 0.029 and 0.011 bit at d = 1 to 4.
- **The image with the flow is not permanent in the additive classes** *[after verification, finding 1; the first version said "exactly positive from k = d + 1 on" for all seven classes]*. The dependency cone gives the zeros before k = d + 1; it does not give positivity afterwards, and positivity does not hold in general. Over all rings, block sizes and gaps there are 1,505 cases (arrangement, horizon) with k ≥ d + 1 per class. In the non-additive classes 3, 12, 34 and 136 G and F are exactly positive in all of them. In the shifts 15 and 170 G is exactly zero again in 825 of them: the content of the upstream block passes through the downstream block and moves on. Rule 170 on 12 cells with m = 2 and d = 1 has an image at k = 2 to 4, none from k = 5 to 13, and again at k = 14 to 16, when the content has gone once round the ring. In class 60 G is exactly zero in 375 of the cases and F in 1,020 (additive cancellation, 3.6): for adjacent blocks on 12 cells F with the flow is positive only at k = 1, 2, 3. Source: `tabellen/t06b_mit_dem_fluss.csv`, `tabellen/t06c_beispiele_mit_dem_fluss.csv` (from `exakt_nullen.csv`).
- **After the ring has closed** the shifts 15 and 170 and the conveyors 3 and 34 carry a large image against the flow as well; this is why they are counted at d = 0 in Table 3. Class 60 (x′_i = x_(i−1) ⊕ x_i) is additive: at d = 0 and d = 4 its image against the flow stays exactly zero with the rest averaged out, at all horizons, while G becomes positive (3.5). At d = 4, the symmetric position, the two directions are the same arrangement: there, with the rest averaged out, the downstream block sees nothing either *[after verification, finding 1]*.

### 3.4 Correlation without image

**Table 7.** The two-phase rules 23, 77, 178 and 232 on 12 cells, m = 2, ε = 0.01, by gap (on this ring the four classes give the same numbers; on rings with an odd number of cells 77 and 178 differ from 23 and 232). I(B1; B2) and I(B1; B2 | R) under π; W^F and W^G under u, under the product of the marginals π⊗ and with π as weights.

| d | d′ | I(B1; B2) | I(B1; B2 \| R) | W^F (u) | W^G (u) | W^F (π⊗) | W^G (π⊗) | W^F (π) | W^G (π) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 8 | 0.7506 | 0.10041 | 0.4596 | 0.4596 | 0.1102 | 0.1189 | 0.0368 | 0.0192 |
| 1 | 7 | 0.6426 | 0.00227 | 0.0424 | 0.1044 | 0.0586 | 0.0656 | 0.0299 | 0.0032 |
| 2 | 6 | 0.5738 | 0.00010 | 0.0051 | 0.0246 | 0.0007 | 0.0019 | 0.0241 | 0.0003 |
| 3 | 5 | 0.5362 | 0.00001 | 0.0006 | 0.0056 | 0.0001 | 0.0003 | 0.0205 | 0.0000 |
| 4 | 4 | 0.5241 | 0.00001 | 0.0001 | 0.0020 | 0.0000 | 0.0000 | 0.0194 | 0.0000 |

Source: `tabellen/t07_zweiphasen.csv` (also m = 3 and the other ε), produced by `code/tables.py` from `anordnungen.csv`.

- **The section's three numbers belong to d = 1:** correlation 0.6426 bit, of which 0.00227 bit remain given the rest; the images are 0.042 bit (F) and 0.104 bit (G) under u and 0.059 and 0.066 bit under the product of the marginals, all below 0.11 bit. With k ≤ 48 the largest of them is still 0.104 bit; F under u grows slowly, from 0.042 to 0.047 bit.
- **Adjacent blocks are different:** the image under u is 0.460 bit after one step (λ_l = λ_r = 1/2), and 0.100 bit of the 0.751 bit of correlation remain given the rest. "Every image below 0.11 bit" does not hold for d = 0; under the product of the marginals the images are 0.110 and 0.119 bit there.
- **With the gap** the correlation falls slowly, to 0.524 bit at d = 4, while the images and the correlation given the rest fall by orders of magnitude. The correlation is a common phase that the rest carries; this is measured under π, and where it comes from is not decomposed here either.
- **With π as weights** (last two columns) F is not an image: B2 and the rest are correlated, and F stays near 0.02 to 0.04 bit at every gap, also inside the light cone. G with π as weights is the flow in stationary operation and is small.

### 3.5 Encrypted images

An image is called encrypted at horizon k if F_k under u is exactly zero while G_k is positive: B1 depends on B2, but only together with the rest. In the exact tests this occurs in exactly eight classes: 30, 45, 60, 90, 105, 106, 150, 154 (30: 61, 45: 61, 60: 645, 90: 965, 105: 1,060, 106: 61, 150: 1,060, 154: 61 cases (ring, block size, gap, horizon) of 1,680 per class).

**Additive rules.** Let f(l, c, r) = a_0 ⊕ a_l·l ⊕ a_c·c ⊕ a_r·r. Then B1_(t+k) = A_1·b1 ⊕ A_2·b2 ⊕ A_R·r ⊕ const ⊕ ξ over GF(2), where (A_1 | A_2 | A_R) are the rows of the k-th power of the rule's matrix that belong to B1, split by the columns of B1, B2 and the rest, and ξ is a sum of noise bits independent of X_t. For 0 < ε < 1/2 and the reference u:

    G_k = 0  ⇔  A_2 = 0,            F_k = 0  ⇔  im A_2 ⊆ im A_R.

*Proof.* The law of v ⊕ ξ has the Fourier coefficients (−1)^(a·v)·φ(a) with φ(a) = E(−1)^(a·ξ), a product of powers of 1 − 2ε, hence not zero; so the law determines v. With b1 and r fixed, v = A_2·b2 up to a constant: G_k = 0 exactly if A_2·b2 does not depend on b2. With r uniform, A_R·r is uniform on im A_R, and the law of A_2·b2 ⊕ A_R·r ⊕ ξ has the coefficients (−1)^(a·A_2·b2)·φ(a) for a orthogonal to im A_R and zero otherwise; it does not depend on b2 exactly if A_2·b2 lies in im A_R for every b2. ∎

The content of B2 arrives in B1 added to cells of the rest that are uniform and independent: a one-time pad whose key the rest holds. The criterion agrees with the exact tests in all 181,440 cases of the nine additive classes.

**Permutive rules (one-time-pad lemma).** Let f be left-permutive, f(l, c, r) = l ⊕ φ(c, r), the reference u, m ≤ k and m + 2k ≤ n. If none of the cells −k, …, −k + m − 1 (mod n) belongs to B2, that is, if k ≤ d′ or k ≥ d′ + 2m for the image of the right block in the left one, then B1_(t+k) is uniform and independent of (B1_t, B2_t); in particular F_k = 0 and Self_k = 0. For right-permutive rules the same holds with the cells k, …, k + m − 1, that is, for k ≤ d or k ≥ d + 2m.

*Proof.* For 2k + 1 ≤ n, the cell i at time t + k is x_(i−k) ⊕ Ψ_i(x_(i−k+1), …, x_(i+k); noise), where x is the state at time t. For k = 1 this is the rule with its noise. If it holds for k − 1, then the cell i at time t + k is the cell i − 1 at time t + k − 1, which is x_(i−k) ⊕ Ψ(x_(i−k+1), …, x_(i+k−2)), plus φ of the cells i and i + 1 at time t + k − 1, which depend on x_(i−k+1), …, x_(i+k), plus noise. Because m + 2k ≤ n, the cells −k, …, m − 1 + k are distinct. Cell i of B1_(t+k) is p_i ⊕ Ψ_i with the pad p_i = x_(i−k), and Ψ_i contains, among the pads, only p_j with j > i. Given all other cells and the noise, the map (p_0, …, p_(m−1)) ↦ B1_(t+k) is therefore a bijection (solve from i = m − 1 downward). Because k ≥ m, no pad lies in B1; if none lies in B2, the pads are m independent uniform cells of the rest, and B1_(t+k) is uniform whatever the other cells are. ∎

The lemma gives zeros of F only; G is positive at these horizons as soon as B2 lies in the dependency cone (exact tests). Every zero predicted by the lemma is an exact zero (993 cases over all permutive classes), and for the four non-additive permutive classes 30, 45, 106 and 154 the lemma accounts for every encrypted case found (244 cases, 61 per class). The earlier verifier's proof for these rules is lost; this lemma takes its place. *[After verification:]* the independent verifier went through the proof step by step (induction, distinctness of the cells, triangular form, position of the pads) and found it complete and correct; with its own code it found 252 further encrypted cases of the four classes on rings of 13 and 14 cells, all of them predicted by the lemma ([`../verification/automata.md`](../verification/automata.md), section 4; not recomputed here). The lemma is a sufficient condition; that it also accounts for every encrypted case of these four classes remains a finding of the computation.

**Table 8.** Encrypted images by class, over all 70 arrangements (ring n = 6 to 12, gap) per block size. "All horizons": number of arrangements in which F is exactly zero at all horizons (computed: 1 to 24; see the first item below) and G is positive at some; "some": at least one encrypted horizon; "most": largest number of encrypted horizons in one arrangement. Largest W^G over the arrangements of the column "all horizons".

| Class | m | Arrangements | All horizons | Some | Most | W^G, ε = 0.001 | ε = 0.01 | ε = 0.1 | Where (ring: gaps g to the right of the observer) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 2 | 42 | 3 | 42 | 16 | 1.802 | 0.940 | 0.006 | n8:g0 n12:g0,4 |
| 60 | 3 | 28 | 0 | 27 | 15 | – | – | – | – |
| 90 | 2 | 42 | 22 | 42 | 23 | 1.941 | 1.617 | 0.397 | n6:g1 n8:g1,2,3 n9:g1,4 n10:g1,2,3,4,5 n11:g1,2,5,6 n12:g1,2,3,4,5,6,7 |
| 90 | 3 | 28 | 3 | 26 | 21 | 1.873 | 1.242 | 0.082 | n12:g2,3,4 |
| 105 | 2 | 42 | 22 | 42 | 23 | 1.938 | 1.587 | 0.308 | n6:g1 n8:g1,2,3 n9:g1,4 n10:g1,2,3,4,5 n11:g1,2,5,6 n12:g1,2,3,4,5,6,7 |
| 105 | 3 | 28 | 3 | 25 | 22 | 2.709 | 1.415 | 0.047 | n12:g2,3,4 |
| 150 | 2 | 42 | 22 | 42 | 23 | 1.938 | 1.587 | 0.308 | n6:g1 n8:g1,2,3 n9:g1,4 n10:g1,2,3,4,5 n11:g1,2,5,6 n12:g1,2,3,4,5,6,7 |
| 150 | 3 | 28 | 3 | 25 | 22 | 2.709 | 1.415 | 0.047 | n12:g2,3,4 |
| 30 | 2 | 42 | 0 | 23 | 4 | – | – | – | – |
| 30 | 3 | 28 | 0 | 9 | 2 | – | – | – | – |
| 45 | 2 | 42 | 0 | 23 | 4 | – | – | – | – |
| 45 | 3 | 28 | 0 | 9 | 2 | – | – | – | – |
| 106 | 2 | 42 | 0 | 23 | 4 | – | – | – | – |
| 106 | 3 | 28 | 0 | 9 | 2 | – | – | – | – |
| 154 | 2 | 42 | 0 | 23 | 4 | – | – | – | – |
| 154 | 3 | 28 | 0 | 9 | 2 | – | – | – | – |

Source: `tabellen/t08_verschluesselt.csv`, produced by `code/tables.py` from `exakt_nullen.csv` and `zusammenfassung.csv`.

- **Additive rules.** F is exactly zero at all horizons in 78 arrangements: 25 of 70 for each of 90, 105 and 150, 3 for class 60. On 12 cells with m = 2 this covers every arrangement of 90, 105 and 150 in which the blocks are not adjacent (d = 1 to 4, both directions); for adjacent blocks F_1 = 0.919 bit. For class 60 it covers the image against the flow at d = 0 and both directions at d = 4. *[After verification, finding 8:]* the tests were computed for k ≤ 24, but the statement holds for every horizon: the matrix powers of an additive rule on a finite ring are eventually periodic, and the criterion im A_2 ⊆ im A_R, evaluated over preperiod and period, holds at every k in exactly these 78 arrangements; for all 420 arrangements of the classes 15, 60, 90, 105, 150 and 170 the classification by k ≤ 24 is the classification by all k (Table 1). In the terms of the theory this is P4(u) without P3 (Theorem 5.2).
- **G up to 2.709 bit.** The largest W^G among these arrangements is 2.7094 bit: rules 105/150, 12 cells, m = 3, ε = 0.001, gap d = 2 (g = 2 and 4), horizon k = 5; F is at most 1e-15 bit there in floating point and exactly zero in the integer test. This is the section's number. It is the maximum over all computed parameters. With the section's default, m = 2 and ε = 0.01 on 12 cells, the maximum is 1.4440 bit (rule 90, d = 1, k = 3); with m = 3 and ε = 0.01 it is 1.4154 bit.
- **Which maximum.** 2.709 bit is the largest G among the arrangements in which F is zero at all horizons, as the section's sentence says. Taken over single encrypted horizons instead (F_k exactly zero, G_k positive, whatever F does at other horizons), the largest G is 2.8685 bit: rule 90, m = 3, adjacent blocks, k = 3, ε = 0.001, on the rings of 9, 10, 11, 12 cells (2.1801 bit at ε = 0.01). There all three cells of B1 carry the content of B2 added to cells of the rest, while F_1 = 0.989 bit is not zero. With m = 2 and ε = 0.01 on 12 cells this maximum is 1.6172 bit (rule 90, adjacent blocks, k = 2). Source: `tabellen/t08a_groesstes_G.csv` and `tabellen/t08c_groesstes_G_einzelhorizont.csv`.
- **Permutive rules 30, 45, 106, 154.** Encrypted horizons occur in 32 of the 70 arrangements of each class, at up to 4 horizons, never at all horizons: "at times", as the section says. Table 8a shows the pattern on 12 cells.

**Table 8a.** 12 cells, m = 2: horizons k at which the image of the source block (gap g to the right of the observer block) is encrypted (exact), and the largest G_k at these horizons at ε = 0.01. For 30 and 45 the pads come from the left, for 106 and 154 from the right; the patterns are mirror images. For the additive classes only the number of horizons is given.

| Class | g | gap on the other side | Encrypted horizons | Largest G_k there |
| --- | --- | --- | --- | --- |
| 30 | 0 | 8 | 2 3 4 5 | 0.614 |
| 30 | 1 | 7 | 2 3 4 5 | 0.330 |
| 30 | 2 | 6 | 3 4 5 | 0.164 |
| 30 | 3 | 5 | 4 5 | 0.036 |
| 30 | 4 | 4 | – | – |
| 30 | 5 | 3 | – | – |
| 30 | 6 | 2 | – | – |
| 30 | 7 | 1 | 5 | 0.722 |
| 30 | 8 | 0 | 4 5 | 0.981 |
| 45 | 0 | 8 | 2 3 4 5 | 0.598 |
| 45 | 1 | 7 | 2 3 4 5 | 0.300 |
| 45 | 2 | 6 | 3 4 5 | 0.153 |
| 45 | 3 | 5 | 4 5 | 0.065 |
| 45 | 4 | 4 | – | – |
| 45 | 5 | 3 | – | – |
| 45 | 6 | 2 | – | – |
| 45 | 7 | 1 | 5 | 0.716 |
| 45 | 8 | 0 | 4 5 | 0.913 |
| 106 | 0 | 8 | 4 5 | 0.670 |
| 106 | 1 | 7 | 5 | 0.714 |
| 106 | 2 | 6 | – | – |
| 106 | 3 | 5 | – | – |
| 106 | 4 | 4 | – | – |
| 106 | 5 | 3 | 4 5 | 0.071 |
| 106 | 6 | 2 | 3 4 5 | 0.164 |
| 106 | 7 | 1 | 2 3 4 5 | 0.312 |
| 106 | 8 | 0 | 2 3 4 5 | 0.607 |
| 154 | 0 | 8 | 4 5 | 0.302 |
| 154 | 1 | 7 | 5 | 0.668 |
| 154 | 2 | 6 | – | – |
| 154 | 3 | 5 | – | – |
| 154 | 4 | 4 | – | – |
| 154 | 5 | 3 | 4 5 | 0.035 |
| 154 | 6 | 2 | 3 4 5 | 0.084 |
| 154 | 7 | 1 | 2 3 4 5 | 0.215 |
| 154 | 8 | 0 | 2 3 4 5 | 0.491 |

| Class | g = 0 | g = 1 | g = 2 | g = 3 | g = 4 | g = 5 | g = 6 | g = 7 | g = 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 9 | 11 | 9 | 13 | 9 | 11 | 10 | 14 | 12 |
| 90 | 17 | 23 | 17 | 11 | 5 | 11 | 17 | 23 | 17 |
| 105 | 12 | 23 | 22 | 21 | 10 | 21 | 22 | 23 | 12 |
| 150 | 12 | 23 | 22 | 21 | 10 | 21 | 22 | 23 | 12 |

Source: `tabellen/t08b_muster_n12_m2.csv`, produced by `code/tables.py` from `exakt_nullen.csv` and `profile/profile_n12.csv`. Second part: number of encrypted horizons among k = 1 to 24.

Whether an encrypted image is an image for B1 depends on the reading, as the section says: with the rest averaged out it is none, with the rest held fixed it is one. The classes show that this is not a marginal case: for 90, 105 and 150 the two readings differ in every arrangement on 12 cells in which the blocks are not adjacent.

### 3.6 Privacy

**With noise.** G is exactly zero at all horizons 1 to 24, in every arrangement, exactly in the classes 0, 51, 204. In no other class is there a single arrangement (ring, block size, gap, direction) without an image at all these horizons. The first horizon with an image is, in all 6,160 cases, the horizon at which the other block enters the dependency cone (3.3).

*What this says about entire privacy* *[after verification, finding 3]*. "G_k = 0 at every single horizon" is the property P3 of Theorem 5.2 of the theory: no single later state of B1 holds an image of B2. The theory calls B2 entirely private for B1 if the law of the whole future path of B1 does not depend on B2 (Definition 5; P2), and P2 is strictly stronger than P3: a pair of later states can reveal what no single one does (example X3 there). The first version of this report wrote "entirely private" for the weaker property and tested it up to k = 24 only. The result holds for P2 all the same, by two steps that need no further computation. In the classes 0, 51 and 204 the rule depends on no neighbour; the next state of B1 is a function of its own state and its own noise, B1 is sealed, and for a sealed part every other part is entirely private (Theorem 5.4(a) of the theory): P2 holds, for all horizons and all paths. In each of the other 85 classes G_k is exactly positive at some k ≤ 24 in every arrangement, so P3 fails, and with it P2, since P2 implies P3. This is the exact form of "with noise a block is entirely private only in the sealed classes".

Exact privacy at single horizons has four sources, three of which the section names:

- **Light cone:** G_k = 0 for k ≤ min(d, d′), for every class.
- **Upstream, before the ring closes:** in the seven one-sided classes G_k = 0 against the flow for k ≤ d′ (3.3).
- **One-time pad:** F_k = 0 with G_k > 0, in the classes 30, 45, 60, 90, 105, 106, 150 and 154 (3.5). This is privacy only if the rest is averaged out.
- **Additive cancellation** (not named in the section): in the additive classes 15, 60, 90, 105, 150, 170 G_k is exactly zero at 2,938 later horizons as well. For the shifts the content of the other block has passed through or not yet arrived; for 60, 90, 105 and 150 the contributions of the other block cancel over GF(2) (A_2 = 0; for rule 90 the cell i at time t + 4 is x_(i−4) ⊕ x_(i+4), so that after four steps a block of two cells does not depend on an adjacent block). In the 79 non-additive classes G_k is exactly positive at every horizon from the entry into the cone on (126,620 cases).

Exactly positive does not mean visible. Of the exactly positive images under u, 2,162 (ε = 0.001), 1,562 (ε = 0.01) and 774 (ε = 0.1) of 133,021 have a total variation below 10⁻¹², and 20,982 at ε = 0.01 stay below 0.01 bit (`tabellen/t09b_unsichtbar.csv`). A floating-point threshold therefore cannot decide what is zero.

**Without noise.** For ε = 0 privacy is a property of the state (Section 1). Table 9 gives, for the 39 wall classes, the share of the 2^(n−m) = 1024 states (b1, r) in which B2 is private, the smaller of the two directions.

**Table 9.** Privacy without noise in the 39 wall classes, 12 cells, m = 2: share of states in which the other block is private (smaller of the two directions), by gap. "Walled, d = 4": share of the states of the rest in which each of the two gaps contains a proved wall word of the boundary-criterion study entirely.

| Class | Kůrka | d = 0 | d = 1 | d = 2 | d = 3 | d = 4 | Walled, d = 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | K1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1 | K1 | 0.500 | 0.875 | 1.000 | 1.000 | 1.000 | 1.000 |
| 4 | K1 | 0.750 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 5 | K1 | 0.375 | 0.750 | 1.000 | 1.000 | 1.000 | 0.879 |
| 8 | K1 | 0.750 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 12 | K1 | 0.500 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 13 | K2 | 0.250 | 0.562 | 0.781 | 0.891 | 0.945 | 0.562 |
| 19 | K1 | 0.625 | 0.938 | 1.000 | 1.000 | 1.000 | 1.000 |
| 23 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.998 | 0.766 |
| 28 | K2 | 0.250 | 0.562 | 0.781 | 0.891 | 0.945 | 0.562 |
| 29 | K1 | 0.250 | 0.875 | 1.000 | 1.000 | 1.000 | 0.562 |
| 32 | K2 | 0.625 | 0.906 | 0.977 | 0.994 | 0.998 | 0.766 |
| 33 | K2 | 0.000 | 0.375 | 0.734 | 0.917 | 0.971 | 0.316 |
| 36 | K1 | 0.500 | 0.875 | 1.000 | 1.000 | 1.000 | 1.000 |
| 40 | K2 | 0.375 | 0.688 | 0.844 | 0.922 | 0.961 | 0.473 |
| 44 | K2 | 0.250 | 0.562 | 0.891 | 0.973 | 0.993 | 0.660 |
| 50 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.998 | 0.766 |
| 51 | K1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 72 | K1 | 0.500 | 0.875 | 1.000 | 1.000 | 1.000 | 1.000 |
| 73 | K2 | 0.072 | 0.150 | 0.253 | 0.308 | 0.331 | 0.004 |
| 76 | K1 | 0.750 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 77 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.998 | 0.766 |
| 78 | K2 | 0.250 | 0.664 | 0.844 | 0.922 | 0.961 | 0.562 |
| 94 | K2 | 0.125 | 0.312 | 0.476 | 0.590 | 0.628 | 0.062 |
| 104 | K2 | 0.250 | 0.500 | 0.719 | 0.874 | 0.926 | 0.316 |
| 108 | K1 | 0.375 | 0.688 | 0.938 | 1.000 | 1.000 | 0.316 |
| 128 | K2 | 0.750 | 0.938 | 0.984 | 0.996 | 0.999 | 0.879 |
| 132 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.997 | 0.879 |
| 136 | K2 | 0.500 | 0.750 | 0.875 | 0.938 | 0.969 | 0.879 |
| 140 | K2 | 0.500 | 0.875 | 0.938 | 0.969 | 0.984 | 0.879 |
| 156 | K2 | 0.250 | 0.622 | 0.867 | 0.922 | 0.938 | 0.562 |
| 160 | K2 | 0.375 | 0.656 | 0.820 | 0.908 | 0.938 | 0.316 |
| 164 | K2 | 0.250 | 0.500 | 0.719 | 0.852 | 0.909 | 0.316 |
| 168 | K2 | 0.250 | 0.438 | 0.578 | 0.684 | 0.763 | 0.250 |
| 172 | K2 | 0.250 | 0.500 | 0.594 | 0.672 | 0.734 | 0.250 |
| 178 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.998 | 0.766 |
| 200 | K1 | 0.750 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 204 | K1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 232 | K2 | 0.500 | 0.875 | 0.969 | 0.992 | 0.998 | 0.766 |

Source: `tabellen/t09_privat_wandklassen_n12_m2.csv`, produced by `code/tables.py` from `privat_waende.csv` (`code/waende.py`); the counts of `code/privat.c` in `privat_ohne_rauschen.csv` agree with it in every row.

**Table 9a.** Number of almost equicontinuous classes (K2, 24 classes) and of equicontinuous classes (K1, 15) in which a block is private in more than half of the states, in both directions; in addition the largest share among the 49 classes without walls.

| n | m | d | d′ | K2: private in most states | K2 classes that are not | K1: in most states | K1: in all states | No wall: largest share | K2, counted over states of the rest |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 12 | 2 | 0 | 8 | 2 of 24 | 22 classes | 8 of 15 | 3 of 15 | 0.125 | 0 of 24 |
| 12 | 2 | 1 | 7 | 17 of 24 | 33 73 94 104 164 168 172 | 15 of 15 | 8 of 15 | 0.125 | 2 of 24 |
| 12 | 2 | 2 | 6 | 22 of 24 | 73 94 | 15 of 15 | 14 of 15 | 0.125 | 12 of 24 |
| 12 | 2 | 3 | 5 | 23 of 24 | 73 | 15 of 15 | 15 of 15 | 0.125 | 20 of 24 |
| 12 | 2 | 4 | 4 | 23 of 24 | 73 | 15 of 15 | 15 of 15 | 0.126 | 21 of 24 |
| 12 | 3 | 0 | 6 | 2 of 24 | 22 classes | 8 of 15 | 3 of 15 | 0.004 | 0 of 24 |
| 12 | 3 | 1 | 5 | 17 of 24 | 33 73 94 104 164 168 172 | 15 of 15 | 8 of 15 | 0.012 | 0 of 24 |
| 12 | 3 | 2 | 4 | 22 of 24 | 73 94 | 15 of 15 | 14 of 15 | 0.035 | 11 of 24 |
| 12 | 3 | 3 | 3 | 22 of 24 | 73 94 | 15 of 15 | 15 of 15 | 0.045 | 16 of 24 |
| 11 | 2 | 0 | 7 | 2 of 24 | 22 classes | 8 of 15 | 3 of 15 | 0.125 | 0 of 24 |
| 11 | 2 | 1 | 6 | 17 of 24 | 33 73 94 104 164 168 172 | 15 of 15 | 8 of 15 | 0.125 | 2 of 24 |
| 11 | 2 | 2 | 5 | 22 of 24 | 73 94 | 15 of 15 | 14 of 15 | 0.125 | 12 of 24 |
| 11 | 2 | 3 | 4 | 23 of 24 | 73 | 15 of 15 | 15 of 15 | 0.125 | 20 of 24 |
| 10 | 2 | 0 | 6 | 2 of 24 | 22 classes | 8 of 15 | 3 of 15 | 0.125 | 0 of 24 |
| 10 | 2 | 1 | 5 | 17 of 24 | 33 73 94 104 164 168 172 | 15 of 15 | 8 of 15 | 0.125 | 2 of 24 |
| 10 | 2 | 2 | 4 | 22 of 24 | 73 94 | 15 of 15 | 14 of 15 | 0.125 | 12 of 24 |
| 10 | 2 | 3 | 3 | 23 of 24 | 73 | 15 of 15 | 15 of 15 | 0.125 | 19 of 24 |
| 10 | 3 | 0 | 4 | 2 of 24 | 22 classes | 8 of 15 | 3 of 15 | 0.000 | 0 of 24 |
| 10 | 3 | 1 | 3 | 17 of 24 | 33 73 94 104 164 168 172 | 15 of 15 | 8 of 15 | 0.000 | 0 of 24 |
| 10 | 3 | 2 | 2 | 22 of 24 | 73 94 | 15 of 15 | 14 of 15 | 0.031 | 11 of 24 |

Source: `tabellen/t09a_privat_zahlen.csv`, produced by `code/tables.py` from `privat_waende.csv`. Last column: a state r of the rest counts if B2 is private for every content of B1.

- **23 of 24.** On 12 cells with m = 2, a block is private in most states in 23 of the 24 almost equicontinuous classes at d = 3 and in 23 at d = 4; the exception is rule 73 with 0.308 and 0.331. This reproduces the section's "23 of 24 wall classes" if the 24 are the K2 classes. In the 15 equicontinuous classes a block at d ≥ 3 is private in every state, because their rules satisfy F^(q+p) = F^q with q + p ≤ 4 and nothing travels further than three cells; there privacy is a property of the distance, not of the state. So all 39 wall classes but rule 73 are private in most states at d = 3 and 4.
- **It depends on the gap.** 22 of 24 at d = 2 (also rule 94), 17 at d = 1, 2 at d = 0. With blocks of 3 cells on 12 cells it is 22 of 24 at d = 3 (73 and 94).
- **Without walls** a block is private in at most 12.6% of the states at d = 4 (classes 2, 37, 57, 58, 62 above 10%; 32 of the 49 classes at exactly zero).
- **Behind walls.** A state of the rest in which both gaps contain a proved wall word is private for every content of the two blocks; this follows from the definition of a wall and holds without exception (0 violations over all classes, rings of 10 to 12 cells, both block sizes and all gaps). The converse is not true: in most classes far more states are private than are walled at time 0 (last column of Table 9), because walls form during the first steps. For rule 232 at d = 4, 0.766 of the rest states are walled and 0.998 of the states are private.

### 3.7 Trade-off

**Theorem under u.** The self-image study proved e_u ≤ 1 − 1/(2m) for every class that is not sealed, because the inflow under u is (λ_l + λ_r)(1 − h(ε)) ≥ (1 − h(ε))/2 and I_u(B′; X) ≤ m(1 − h(ε)). e_u depends neither on the ring nor on the gap. Recomputed for m = 2 and 3:

| m | ε | Bound 1 − 1/(2m) | Classes above the bound | Largest e_u below | Classes |
| --- | --- | --- | --- | --- | --- |
| 2 | 0.001 | 0.7500 | 51, 204 | 0.7375 | 35/140 |
| 2 | 0.01 | 0.7500 | 51, 204 | 0.7371 | 35/140 |
| 2 | 0.1 | 0.7500 | 51, 204 | 0.7352 | 35/140 |
| 3 | 0.001 | 0.8333 | 51, 204 | 0.8221 | 35/140 |
| 3 | 0.01 | 0.8333 | 51, 204 | 0.8219 | 35/140 |
| 3 | 0.1 | 0.8333 | 51, 204 | 0.8220 | 35/140 |

Source: `zusammenfassung.csv` (column `e`, `ref = u`), produced by `code/analysis.py`. Above the bound lie only 51 and 204; they are sealed and carry no image at any horizon.

**Kink by gap.** The kink is the largest self-share among the classes that carry a mutual image at gap d, self-share and image under the same reference. The self-share is the same for both blocks of an arrangement.

**Table 10.** Kink on 12 cells: largest self-share with a mutual image above 0.01 bit, the class that attains it, and its mutual image in bit.

| m | ε | Reference | d = 0 | d = 1 | d = 2 | d = 3 | d = 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.001 | u | 0.7375 (35/140; 0.628) | 0.7375 (35; 0.653) | 0.7375 (35; 0.691) | 0.7375 (35; 0.671) | 0.7375 (35; 0.692) |
| 2 | 0.001 | π⊗ | 0.9901 (50; 0.032) | 0.9942 (23/77/178/232; 0.017) | 0.7014 (35; 0.877) | 0.7014 (35; 0.859) | 0.7014 (35; 0.900) |
| 2 | 0.01 | u | 0.7371 (35/140; 0.381) | 0.7371 (35; 0.185) | 0.7371 (35; 0.222) | 0.7371 (35; 0.253) | 0.7371 (35; 0.299) |
| 2 | 0.01 | π⊗ | 0.9348 (50; 0.108) | 0.9443 (50; 0.047) | 0.7036 (35; 0.263) | 0.7036 (35; 0.300) | 0.7036 (35; 0.355) |
| 2 | 0.1 | u | 0.7352 (35/140; 0.133) | 0.7352 (35; 0.018) | 0.5000 (15/43/142/170; 0.041) | 0.6667 (34; 0.014) | 0.6667 (34; 0.026) |
| 2 | 0.1 | π⊗ | 0.8837 (76; 0.055) | 0.7131 (35; 0.019) | 0.5448 (162; 0.014) | 0.5805 (34; 0.016) | 0.5805 (34; 0.029) |
| 3 | 0.001 | u | 0.8221 (35/140; 1.232) | 0.8221 (35; 1.265) | 0.8221 (35/140; 1.251) | 0.8221 (35/140; 1.295) | – |
| 3 | 0.001 | π⊗ | 0.9906 (50; 0.028) | 0.9913 (50; 0.010) | 0.7871 (35; 1.400) | 0.7871 (35; 1.442) | – |
| 3 | 0.01 | u | 0.8219 (35/140; 0.396) | 0.8219 (35; 0.413) | 0.8219 (35; 0.473) | 0.8219 (35/140; 0.560) | – |
| 3 | 0.01 | π⊗ | 0.9524 (76; 0.056) | 0.9492 (19; 0.043) | 0.7904 (35; 0.520) | 0.7904 (35; 0.601) | – |
| 3 | 0.1 | u | 0.8220 (35/140; 0.133) | 0.8220 (35; 0.019) | 0.7746 (34; 0.028) | 0.7755 (3; 0.012) | – |
| 3 | 0.1 | π⊗ | 0.9223 (76; 0.055) | 0.8048 (35; 0.020) | 0.7210 (34; 0.030) | 0.7851 (3; 0.015) | – |

Source: `tabellen/t10_knick.csv`, produced by `code/tables.py` from `anordnungen.csv`.

- **Under u** the kink is 0.7371 for every gap at ε = 0.01 (rule 35; rule 140 has the same self-share, but its mutual image is 0.230 bit at d = 0 and 0.0048 bit at d = 1). It lies just below the bound 0.75.
- **Under the product of the marginals** it is 0.9348 at d = 0 and 0.9443 at d = 1 (rule 50), far above the bound of the theorem under u, and 0.7036 at d = 2, 3 and 4. This reproduces "0.704 against 0.737 from d = 2 on". The class at the kink is rule 35 in both cases: its self-share is 0.7371 under u and 0.7036 under the product of the marginals. The classes with a high self-share under π⊗ (50, 76, 19, the two-phase rules) lose their mutual image above 0.01 bit from d = 2 on. For d ≥ 1 the self-share under π⊗ is the e_ap of the self-image study, because both neighbours of the block then lie in the rest.
- **Blocks of 3 cells** behave the same way: 0.7904 against 0.8219 from d = 2 on.
- **ε = 0.1** is different: few classes keep a mutual image at d ≥ 2, the kink under u falls to 0.500 (the shift) and under π⊗ it is 0.545. "Lower from d = 2 on" is a finding for ε = 0.001 and 0.01, as the section says a finding and not a theorem.

**Self-share under π.** With the self-share of the note (under π) and the mutual image under intervention there is a high self-share with a mutual image. Table 11 lists the classes with e ≥ 0.85 under π that carry a mutual image under the product of the marginals, for blocks of 3 cells.

**Table 11.** 12 cells, m = 3, ε = 0.01: classes with self-share e ≥ 0.85 under π; self-shares under the three references and mutual image (bit) under π⊗ and under u by gap. Under π and under u the self-share does not depend on the gap. Under π⊗ it does: for adjacent blocks one neighbour of the block lies in the other block and is drawn independently of the other neighbour; from d = 1 on both neighbours lie in the rest *[after verification, finding 5: the first version gave one column, which held the values for d ≥ 1]*.

| Class | e (π) | e (π⊗), d = 0 | e (π⊗), d ≥ 1 | e_u | π⊗: d = 0 | d = 1 | d = 2 | d = 3 | u: d = 0 | d = 1 | d = 2 | d = 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 76 | 0.989 | 0.952 | 0.952 | 0.813 | 0.056 | 0.002 | 0.000 | 0.000 | 0.230 | 0.002 | 0.000 | 0.000 |
| 140 | 0.985 | 0.902 | 0.902 | 0.822 | 0.004 | 0.001 | 0.000 | 0.000 | 0.248 | 0.005 | 0.006 | 0.014 |
| 4 | 0.980 | 0.865 | 0.865 | 0.673 | 0.108 | 0.000 | 0.000 | 0.000 | 0.230 | 0.001 | 0.000 | 0.000 |
| 132 | 0.977 | 0.856 | 0.856 | 0.581 | 0.118 | 0.000 | 0.000 | 0.000 | 0.460 | 0.066 | 0.004 | 0.001 |
| 19 | 0.965 | 0.948 | 0.949 | 0.797 | 0.103 | 0.043 | 0.001 | 0.000 | 0.300 | 0.032 | 0.003 | 0.000 |
| 50 | 0.961 | 0.947 | 0.949 | 0.813 | 0.126 | 0.050 | 0.000 | 0.000 | 0.425 | 0.059 | 0.006 | 0.001 |
| 23 | 0.953 | 0.929 | 0.933 | 0.619 | 0.132 | 0.063 | 0.000 | 0.000 | 0.460 | 0.078 | 0.008 | 0.001 |
| 232 | 0.953 | 0.929 | 0.933 | 0.619 | 0.132 | 0.063 | 0.000 | 0.000 | 0.460 | 0.078 | 0.008 | 0.001 |
| 77 | 0.953 | 0.929 | 0.933 | 0.619 | 0.132 | 0.063 | 0.000 | 0.000 | 0.460 | 0.078 | 0.008 | 0.001 |
| 178 | 0.953 | 0.929 | 0.933 | 0.619 | 0.132 | 0.063 | 0.000 | 0.000 | 0.460 | 0.078 | 0.008 | 0.001 |
| 44 | 0.952 | 0.825 | 0.825 | 0.641 | 0.105 | 0.003 | 0.000 | 0.000 | 0.230 | 0.031 | 0.004 | 0.004 |
| 36 | 0.950 | 0.845 | 0.845 | 0.553 | 0.102 | 0.027 | 0.000 | 0.000 | 0.460 | 0.063 | 0.001 | 0.000 |
| 172 | 0.942 | 0.824 | 0.824 | 0.656 | 0.117 | 0.018 | 0.002 | 0.001 | 0.460 | 0.175 | 0.149 | 0.211 |
| 164 | 0.937 | 0.815 | 0.815 | 0.464 | 0.156 | 0.040 | 0.002 | 0.000 | 0.689 | 0.346 | 0.043 | 0.042 |
| 13 | 0.928 | 0.680 | 0.688 | 0.623 | 0.037 | 0.018 | 0.002 | 0.012 | 0.230 | 0.030 | 0.012 | 0.034 |
| 78 | 0.911 | 0.679 | 0.687 | 0.650 | 0.068 | 0.026 | 0.002 | 0.004 | 0.540 | 0.157 | 0.030 | 0.022 |
| 7 | 0.910 | 0.692 | 0.697 | 0.638 | 0.661 | 0.698 | 0.677 | 0.707 | 0.588 | 0.533 | 0.535 | 0.561 |
| 200 | 0.877 | 0.969 | 0.969 | 0.797 | 0.005 | 0.000 | 0.000 | 0.000 | 0.230 | 0.008 | 0.000 | 0.000 |
| 108 | 0.867 | 0.793 | 0.793 | 0.650 | 0.252 | 0.039 | 0.003 | 0.000 | 0.460 | 0.099 | 0.002 | 0.001 |

Source: `tabellen/t10b_zielkonflikt_n12_m3.csv` (all 88 classes; `t10b_zielkonflikt_n12_m2.csv` for m = 2), produced by `code/tables.py` from `zusammenfassung.csv` and `anordnungen.csv`. In 9 of the 19 classes of the table the two columns for π⊗ differ in the third digit.

- **Rule 7** has e = 0.9105 under π and a mutual image of 0.6614 bit under the product of the marginals at d = 0 (directions 0.661 bit at k = 16 and 0.954 bit at k = 4); this reproduces the section's "e = 0.910 and 0.661 bit at m = 3". At d = 1, 2 and 3 its mutual image is 0.698, 0.677 and 0.707 bit; under u it is 0.588 to 0.561 bit. Under u or π⊗ its own self-share is only 0.638 (u) and 0.692 (π⊗ at d = 0, the gap of the 0.661 bit; 0.697 from d = 1 on) *[after verification, finding 5]*: under π the self-share measures what the dynamics reaches, not what it can do, as in the self-image study.
- Among the classes with e ≥ 0.9 under π, rule 7 has by far the largest mutual image at every gap, and from d = 2 on it is the only class with e ≥ 0.85 that keeps one above 0.02 bit under π⊗.

## 4. Every number of the section

The rows follow the text of the section. "Inferred" marks a parameter that the section does not name and that was identified from its numbers (Section 1). No value of the section had to be changed. For the rows with numerical values the word "reproduced" is set by the script and not by hand *[after verification, finding 9]*: the recomputed value, rounded to the digits of the section, is compared with the value of the section ("below 0.11 bit" is tested as an upper bound); the comparison is in `tabellen/t12_dokumentzahlen.csv`. For the rows without a number the verdict is a judgement in words, argued in Section 3.

| No. | Statement of the section | Value in the section | Recomputed | Verdict |
| --- | --- | --- | --- | --- |
| 1 | Image of adjacent blocks after one step | λ_r(1 − h(ε)), λ_l(1 − h(ε)) | exact in 18,480 cases, largest deviation 1e-13 bit; proof in 3.1 | reproduced |
| 2 | Classes whose rule depends on both neighbours | 78 | 78 | reproduced |
| 3 | Their mutual image per direction, at least | 0.230 bit | 0.2298 bit (λ = 1/4, ε = 0.01) | reproduced |
| 4 | Classes with a mutual image, d = 0 to 4 | 82, 74, 53, 42, 46 | 82, 74, 53, 42, 46 (F under u, > 0.01 bit in both directions, k ≤ 24) | reproduced; definition inferred. Qualifier: numbers for this ring and horizon (k ≤ 48: 82, 74, 57, 44, 46; through the gap alone: 78, 62, 33, 14, 5) |
| 5 | The same at ε = 0.1 | 80, 42, 8, 7, 10 | 80, 42, 8, 7, 10 | reproduced; definition inferred, as in row 4 |
| 6 | Own memory and image of the other together | at most m(1 − h(ε)) | theorem (3.2); largest excess 1e-13 bit in 2,217,600 values | reproduced |
| 7 | With noise the image stays below the entropy of the other block | – | largest share 0.979 (one direction) | reproduced |
| 8 | Shifts in symmetric position, 6 cells, ε = 0.001 | 0.971 of the block | 0.9706 (m = 2, d = 1, k = 3; also m = 3, d = 0) | reproduced |
| 9 | Shifts in symmetric position, 12 cells, ε = 0.01 | 0.684 | 0.6843 (m = 2, d = 4, k = 6) | reproduced |
| 10 | At this horizon neither block knows anything about itself | – | Self_k = 0 (exact by the overlap formula) | reproduced |
| 11 | The shifts in symmetric position come closest | – | under intervention, on even rings at ε = 0.001 and 0.01: true if the rest is averaged out, with and without the block's own earlier state (F, U); false if it is held fixed (G): on 12 cells rule 90, adjacent, k = 2 with 0.809 of the block against 0.684 (m = 2, ε = 0.01). At ε = 0.1 on 12 cells: rules 90/105/150, adjacent, k = 1 with 0.266 of the block if the own earlier state is read too (F); classes 5/10/160, adjacent, k = 1 with 0.073 if it is not (U) | reproduced; qualifier: small noise only, and F or U, not G [after the check of the note, Ü1]; which classes lead at ε = 0.1 depends on the measure; under π rule 7 is closer (3.2) |
| 12 | One-sided classes | seven | 7: 3, 12, 15, 34, 60, 136, 170 | reproduced |
| 13 | Image against the flow until the ring closes | exactly zero | exactly zero for k ≤ d′, first positive at k = d′ + 1, in all cases (integer test, proof in 3.3) | reproduced |
| 14 | The downstream block always sees | – | k = d + 1 is the first horizon with an exactly positive image, in all arrangements; at d = 0 at least 0.460 bit. Not permanent: in 15, 60 and 170 the image is exactly zero again at later horizons; F in class 12 stays below 0.01 bit from d = 1 on [measure named when this folder was prepared] | reproduced for the first horizon; qualifier: through the gap only the downstream block sees, first after d + 1 steps; the image is not permanent in the additive classes [corrected after verification, finding 1] |
| 15 | Two-phase rules: correlation of the blocks | 0.643 bit | 0.6426 bit at d = 1 (0.751 at d = 0, 0.524 at d = 4) | reproduced; d = 1 inferred |
| 16 | Two-phase rules: every image stays below | 0.11 bit | largest 0.1044 bit at d = 1 (G under u); at d = 0: 0.460 bit under u | reproduced for d = 1 (inferred); qualifier: not for adjacent blocks, and for u and π⊗, not for every product reference [references named after the reading of the English page] |
| 17 | Two-phase rules: correlation given the rest | 0.0023 bit | 0.00227 bit at d = 1 | reproduced; d = 1 inferred |
| 18 | Additive rules 60, 90, 105, 150: F under u exactly zero at all horizons in many arrangements | – | 78 of 280 arrangements, at every horizon k ≥ 1 (integer test for k ≤ 24, criterion over the full period in 3.5); on 12 cells with m = 2 every non-adjacent arrangement of 90, 105, 150 | reproduced |
| 19 | G reaches up to | 2.709 bit | 2.7094 bit (rules 105/150, 12 cells, m = 3, ε = 0.001, d = 2, k = 5) | reproduced; parameters inferred. Qualifier: not the default m = 2, ε = 0.01 (there 1.444 bit); maximum over arrangements with F = 0 at all horizons (at a single horizon with F_k = 0: 2.868 bit) |
| 20 | The same at times in the permutive rules 30, 45, 106, 154; proved | – | exactly these four non-additive classes, at up to 4 horizons; lemma proved in 3.5 | reproduced; the proof given here is new and was checked by the verifier |
| 21 | With noise a block is entirely private only in | 0, 51, 204 | 0, 51, 204: no image at any single horizon k ≤ 24 (integer test, all arrangements); entire privacy follows because the block is sealed, and fails in all other classes (3.6) | reproduced; qualifier: what was computed is the weaker property P3 of the theory, entire privacy (P2) follows by argument |
| 22 | Otherwise exact privacy in the light cone, upstream before the ring closes, as a one-time pad | – | confirmed; in addition exact zeros of G by additive cancellation in 15, 60, 90, 105, 150, 170 | reproduced; one source added |
| 23 | Without noise, behind walls, private in most states | 23 of 24 wall classes | 23 of 24 (d = 3) and 23 of 24 (d = 4) almost equicontinuous classes; exception 73 | reproduced; "24" = K2 and d inferred. Qualifier: 22, 17, 2 of 24 at d = 2, 1, 0 |
| 24 | Above e_u = 1 − 1/(2m) lie only | 51 and 204, without image | 51 and 204 (m = 2: bound 0.75, next 0.737; m = 3: 0.833, next 0.822) | reproduced |
| 25 | Kink under the product of the marginals from d = 2 on | 0.704 | 0.7036 (rule 35; d = 2, 3, 4) | reproduced; three marginals inferred |
| 26 | Kink under u | 0.737 | 0.7371 (rule 35; every d) | reproduced |
| 27 | "From d = 2 on" | d = 2 | d = 0: 0.935, d = 1: 0.944, d ≥ 2: 0.704 | reproduced; qualifier: ε = 0.001 and 0.01 |
| 28 | Rule 7, self-share under π | e = 0.910 | 0.9105 (m = 3) | reproduced |
| 29 | Rule 7, mutual image at m = 3 | 0.661 bit | 0.6614 bit (d = 0, product of the marginals; 0.588 bit under u) | reproduced; d and reference inferred |

In numbers: the section contains 24 numerical values (rows 2, 3, 4, 5, 8, 9, 12, 15, 16, 17, 19, 23, 25, 26, 28, 29), three closed forms or bounds, four lists of classes and several statements about exactness. All 28 comparisons of the script agree (the 24 values; "23 of 24" is compared at d = 3 and at d = 4 and with the number of K2 classes, the kink 0.704 at d = 2, 3 and 4), and all 29 rows are reproduced, row 14 for the first horizon only. 9 rows needed a parameter that the section does not name (rows 4, 5, 15, 16, 17, 19, 23, 25, 29) *[after verification, finding 6: the first version counted 7 and did not mark rows 5 and 16]*; 9 rows need a qualifier or an addition in the wording of the section. The setting of the section (88 classes, rings of 6 to 12 cells, ε = 0.001, 0.01 and 0.1, blocks of 2 or 3 cells, gaps 0 to 4) was computed in full. The independent verifier recomputed the 24 values with its own code and gives the same values ([`../verification/automata.md`](../verification/automata.md), section 3).

## 5. Limitations and open points

- **Reconstruction.** The first study is lost. The definitions here are those of the two earlier studies and the wording of the section; six parameters were inferred from the numbers (Section 1). Together the numbers fix the choices, but not each number alone *[after verification, finding 4]*: horizon limits from 24 to 33 give the same ten counts; 0.704 also results with G in place of F; "23 of 24" also results with one direction only, with the mean of both, and at d = 3 on 10 and 11 cells; 0.0023 bit results at d = 1 on other rings as well. It cannot be excluded that the first study used a different choice that gives the same values. The inferred parameters should be written into the note.
- **Definitions.** "Lossless", "mutual image", "entirely private" and the self-share are used here in a sense that differs from the theory (table in Section 1). Numbers of this report can be set beside the theorems of the theory only with that table: Table 5 and the 0.979 of 3.2 read the block's own earlier state together with its later one, Table 5a does not; "entirely private" was computed as "no image at any single horizon up to 24" and extended to whole paths by an argument (3.6). The theory was being corrected while this revision was written; the comparison refers to its version of 24 December 2026.
- **The unconditional image under π** (Table 5a, second half) is an observed dependence, not an image under intervention; it contains the correlation that the blocks have at the same time. That rule 7 is closer to a lossless mutual image than the shifts in this reading was found while checking finding 2 and has not been seen by the verifier.
- **Small rings.** n ≤ 12 for everything that needs π, n ≤ 16 under u. The counts of classes with a mutual image are numbers for the ring of 12 cells: at d = 3 and 4 most of the counted classes get their second image only at horizons at which it can have come round the ring, and d = 4 is the symmetric position only on 12 cells. Through the gap alone the counts are 78, 62, 33, 14, 5 (Table 3); these are limited to horizons k ≤ d′, that is 12 to 8 steps on 16 cells, and a slowly growing image through the gap would be missed.
- **Horizon and threshold.** k ≤ 24 and 0.01 bit, as in the self-image study. Slowly growing images (two-phase rules, classes 13 and 78) cross the threshold later; with k ≤ 48 two of the ten counts change.
- **Blocks.** m = 2 and 3 only, as in the section.
- **Exactly zero.** Rigorous at ε = 1/4 (integer arithmetic). That the zeros hold for every ε is proved for the light cone, the one-sided classes, the additive criterion and the one-time-pad lemma, and otherwise supported by a randomised test of the polynomial identity. For the additive cancellation at later horizons the criterion A_2 = 0 is the proof. The integer tests cover k ≤ 24. "At all horizons" beyond 24 is shown only where it is said: for the additive classes by the criteria over the full period of the matrix powers (F in 3.5, U in 3.2), for the sealed classes by sealing. That the non-additive classes keep an image at every horizon from the entry into the cone on is a finding for k ≤ 24.
- **The one-time-pad lemma** for the permutive rules replaces the lost proof of the first verifier. It accounts for all 244 encrypted cases of the classes 30, 45, 106 and 154 in the computed range. *[After verification:]* the independent verifier checked the proof and found it correct, and found the 252 encrypted cases on 13 and 14 cells covered as well ([`../verification/automata.md`](../verification/automata.md)). Whether these classes have encrypted horizons on still larger rings that the lemma does not cover is open; that the lemma is also necessary for them is a finding of the computation, not a theorem.
- **Correlation.** For the two-phase rules the correlation is measured under π; where it comes from is not decomposed, as in the section.
- **Privacy without noise** is computed for two blocks at fixed positions on rings of up to 12 cells. "Behind walls" is exact only in one direction: walled states are private; most private states are not walled at time 0.
- **Reference.** Under u and π⊗ the three parts are set independently. With π or π_B ⊗ π_E the quantity F is not an image (it is positive inside the light cone); these weightings are in the files for comparison only.
- **Windows.** Only simultaneous parts (blocks) are computed, no alternating parts.
- **Figures:** none; all numbers are in the CSV files.

## 6. Files

Code in `code/`:
- `pi_gth.c`: stationary distribution (GTH on the chain of the images); `run_pi.py`: all 1848 solutions
- `wechsel.c`: profiles of all quantities for two blocks; `sweep.py`: all runs for n = 6 to 12; `sweep_k48.py`: horizons up to 48 on 12 cells; `sweep_gross.py`: rings of 14 and 16 cells, reference u
- `unbedingt.c`: the unconditional image I(B1_(t+k); B2_t) under u, π and π⊗ (added after verification); `sweep_unbedingt.py`: all runs for n = 6 to 12
- `exakt.c`: exact zero tests in integer arithmetic; `run_exakt.py`: all runs
- `privat.c`: privacy without noise; `run_privat.py`: all runs; `waende.py`: second implementation and comparison with the wall words
- `other_reference.py`: F and G of the two-phase rules under another product reference (added after the reading of the English page, not part of `run_all.sh`)
- `dense_check.py`, `forward_check.py` (`run_forward.sh`): independent recomputation with the full transition matrix and with a forward batch on 12 cells
- `analysis.py`: summaries; `checks.py`: Table 1; `tables.py`: tables of this report; `make_report.py`: this report; `common.py`: classes and rule properties
- `build.sh`: compiles the five C programs (`gcc -O3 -march=native`); `run_all.sh`: the whole study in order, resumable; `recheck.py`: fresh build, recomputation and comparison with the stored files

Data in this folder. The files marked † and everything below `profile/`, `pi_cache/` and `logs/` are not in this repository (raw tables above 1 MB, caches, run logs); `code/run_all.sh` regenerates them.
- `zusammenfassung.csv` †: one row per class, n, ε, m, gap g to the right of the observer block and reference (92,400 rows)
- `anordnungen.csv` †: one row per class, n, ε, m, arrangement d ≤ d′ and reference, both directions (51,480 rows)
- `klassenzahlen.csv`: numbers of classes with a mutual image for all n, m, ε, references and several thresholds
- `unbedingt_anordnungen.csv` †: the unconditional image per class, n, ε, m, arrangement and reference (u, π, π⊗); `profile/unbedingt_n6.csv` to `unbedingt_n12.csv`: its profiles per horizon (columns `U`, `F` recomputed, `HS` = H(B2))
- `exakt_nullen.csv` †: exact zero tests, one row per class, n, m, gap and horizon (147,840 rows)
- `privat_ohne_rauschen.csv`, `privat_waende.csv`: privacy without noise
- `checks.csv`, `forward_check.csv`, `recheck.csv`, `pi_log.csv` (image size, residual and entropy of every π)
- `tabellen/`: the tables of this report as CSV; added after verification: `t05c`, `t05d` (unconditional image), `t06b`, `t06c` (image with the flow at later horizons), `t12` (comparison of the section's values by the script), `t13` (other readings of the inferred parameters)
- `profile/profile_n6.csv` to `profile_n12.csv`: all quantities per horizon k = 0 to 24, five references; `profile/stat_n*.csv`: stationary quantities; `profile/pi_residuals_n*.csv`; `profile/profile_k48_n12.csv`; `profile/profile_u_n14.csv`, `profile/profile_u_n16.csv`
- `profile/parts/`, `parts_k48/`, `parts_gross/`, `parts_exakt/`: the raw output of the single runs, from which the files above are put together; they are what makes the runs resumable and what `recheck.py` compares
- `pi_cache/`: the stationary distributions (binary, 2^n doubles each); `logs/`: run logs

Column names of the profiles: `g` gap to the right of the observer block (direction 2→1 of the arrangement d is g = d, direction 1→2 is g = n − 2m − d), `ref` reference (`u`, `pi`, `pm3` = π_B1 ⊗ π_B2 ⊗ π_R, `pm2` = π_B ⊗ π_E, `pc` = single-cell marginals), `Rec`, `Self`, `F`, `G` as in Section 1, `FR` = I(B1_(t+k); R_t | B1_t), `DF`, `DG` the largest total variations.

## 7. References

- Note "Wechselseitige Bilder: Können Teile einander verlustfrei abbilden?" (draft of 16 December 2026, German, not in this repository), section "Automaten: zwei Blöcke im Ring".
- Verification report on this study (24 December 2026), [`../verification/automata.md`](../verification/automata.md), with the verifier's code and results in `../verification/automata_code/`.
- "Mutual images in the finite Markov setting: what two parts can hold of each other", [`../proofs/proofs.md`](../proofs/proofs.md) (version of 24 December 2026): Definitions 1 to 5, Lemma 1.1, Theorems 4.1 to 4.3 and 5.2, 5.4 as cited in Section 1 and 3.6; its section 1.5 lists the same differences of terms from its side.
- Report "Clause 4 in elementary cellular automata", [`../../self_image/automata/report.md`](../../self_image/automata/report.md), with its verification report and the proofs [`../../self_image/proofs/proofs.md`](../../self_image/proofs/proofs.md).
- Report "Walls, compartments and noise in elementary cellular automata", [`../../boundary_criterion/automata/report.md`](../../boundary_criterion/automata/report.md).
- Schüle, M., Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. Chaos 22, 043143 (classes K1 to K4 as listed in `klassen_88.csv` of the boundary-criterion study; not reread here).

