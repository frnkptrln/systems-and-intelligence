# Walls, compartments and noise in elementary cellular automata

Sub-report "Automata" on the draft "information for S" of 11 December 2026 (clauses Effect, Self-dependence, Boundary).
As of 15 December 2026. Computed and written by Claude; all computations ran on a cloud machine with two cores, one process each.

Every number comes from a file in this folder; below each table it says which file and which script produced it. The scripts are in `code/`; `walls`, `markov`, `penetrate`, `setsim` and `halfset` are the programs built from the `.c` sources there, and the compiled binaries are not in this repository. Prose and tables use decimal points; the tables match the CSV files.


**Corrections after independent verification** ([`../verification/automata.md`](../verification/automata.md); they take precedence over the text below):
1. **Rule 37 has no wall up to length 20.** All 20,971,520 pairs (word, column) of length 20 are exactly refuted; the witnesses are not included in this repository, and the scripts in `../verification/automata_code/` regenerate them. The candidates 1⁹ and 0¹¹ fall with 14 to 42 cells of extension. The reason is a traveling wave with spatial period 21 whose front advances one cell into any homogeneous region every 8 steps; this gives a computer-assisted proof that no homogeneous word is a wall. The search in this report drew too few random extensions (hits about 0.2% for 1⁹, 0.05% for 0¹¹). "Small rings show no moving structures" is also false: on the rings of size 7, 11, 17 and 21 there are traveling cycles. With this, all 88 classes agree with Schüle & Stoop up to word length 20.
2. **Rule 73:** "up to 49 cells, periods up to 396, 4 above 1000" are values of this sample, not properties of the rule. With other seeds: compartments up to 85 cells, exact periods up to 582,980. One of the four compartments "above 1000" has period exactly 594 and had not yet settled after 34,126 steps; "−1 means period above 1000" is therefore a misreading.
3. **Noise:** "For wall classes the leak falls with ε" holds in the median. Nine wall classes (1, 5, 28, 29, 33, 73, 94, 108, 156) keep a leak of 0.05 to 0.8 bit at ε = 0.001. The conditional zero leak holds when the edge cells of the block are themselves wall columns; it then follows from the definition.
4. **Rule 5:** In Corollary 5, Schüle & Stoop mean the shortest words; the shorter "11" is simply missing there. The explanation in Section 3 misreads the source.
5. **"Exactly for K1 ∪ K2"** rests, for word lengths above 20, on Proposition 3 of Schüle & Stoop, whose proof is only sketched for length above 4.

## 0. Summary

1. **Walls (Part 1).** 39 of the 88 classes have walls. For each, a shortest wall word is proved, and all shorter words are exactly refuted; the shortest length is therefore exact. 48 classes provably have no blocking word up to length 20: every word of length 20 is refuted in every column by a pair of extensions. Rule 37 remained open here; after verification it too has no wall up to length 20 (Correction 1).
2. **Literature (Part 2).** All 88 classes agree up to word length 20 with the classification of Schüle & Stoop (2012): wall exactly for K1 ∪ K2 (rule 37 only after verification, Correction 1). The separation K1/K2 (F^(q+p) = F^q) also agrees for all 39 wall classes. Deviation in detail: rule 5 has a shorter wall word than listed there ("11" instead of "010").
3. **Three-valued versus exact.** The three-valued simulation was a false positive in no case checked. But it misses exactly one wall class: rule 33 with the wall "000", column 1, period 2. It is found only by the exact prover, which enumerates all extensions and uses the recurrence of the word.
4. **Compartments (Part 3).** All 6538 compartments checked are "deaf": if everything outside the wall words is re-randomized, their trajectory does not change (0 deviations). In 16 wall classes every cell is wall after 1000 steps. In 14 classes there are only fixed-point compartments. In 9 classes there are compartments with period ≥ 2, mostly mere blinking with period 2 (plus period 3 for rule 94). Only rule 73 has rich inner dynamics: in this sample compartments up to 49 cells and inner periods up to 396 (with other seeds up to 85 cells and periods up to 582,980, Correction 2). The number of attractors of a compartment grows exponentially with its size; at 20 cells there are 4894 cycles.
5. **Noise (Part 4).** The leak is exactly zero when the edge cells of the block are wall columns (largest computed value 6.4·10⁻¹⁶). In the multistep leak it grows only with the noise. For wall classes the leak falls with ε in the median (median L(0.01)/L(0.001) = 6.5); nine wall classes keep a leak of 0.05 to 0.8 bit at ε = 0.001 (Correction 3). Without a wall it stays at about 0.68 bit (ratio 1.01). e changes smoothly with ε, and the curves do not become steeper from n = 8 to n = 12; no sharp transition is visible. e alone does not separate the groups: medians 0.956 versus 0.753 at k = 4, with overlapping distributions.
6. **Guiding idea.** It holds for all 88 classes (rule 37 after Correction 1): the dynamics splits into sealed parts exactly when there are walls, and without walls no finite part is sealed (proved up to word length 20). It has two limitations. Sealed almost always means frozen or blinking; "perspectives with self-dependence" in the rich sense exist only for rule 73. And under noise the sealing is only approximate: the leak grows with ε and with time, and there is no threshold at these ring sizes.

## 1. Method

### 1.1 Conventions
Rule numbers after Wolfram: f(a,b,c) is bit 4a+2b+c of the rule number, a is the left neighbor. Equivalence classes under reflection f(c,b,a) and complement 1−f(1−a,1−b,1−c); the representative is the smallest number (88 classes, the same convention as in Schüle & Stoop). Words are written from left to right, columns counted from 0 on the left.

### 1.2 Wall
A word w of length m with column p (0 ≤ p < m) is called a wall if F^t(x)_p = F^t(y)_p holds for all t ≥ 0 for all configurations x, y that carry w at the same position. This is Kůrka's r-blocking word with r = 1. At radius 1 the fixed column separates left and right: each side evolves as a function of its own initial state and the known column sequence. Two properties carry all proofs:
- (E1) If w is a wall in column p, every lengthening of w is a wall in the same column, because more knowledge about the extension changes nothing.
- (E2) If no word of length L is a wall in any column, no shorter word is a wall either. This follows from (E1), because every shorter word lies within a word of length L.

### 1.3 Three-valued simulation and why it is correct
The values are 0, 1 and * (unknown). The simulation runs on a window of 16 + m + 16 cells; outside it the value is always *. A cell becomes determined when all completions of its * neighbors yield the same rule value (`walls.c`, function `step3`).

*Correctness (soundness).* Claim: every determined value of the three-valued trajectory is correct in every actual extension. Proof by induction on t. At time 0 it holds by construction. In each step, the three neighbors of a cell in the actual trajectory form one of the completions of their three-valued values: determined values are correct by assumption, and * admits every value. If the rule yields the same value for all completions, it also yields it for the actual one. The * outside the window is the weakest assumption and therefore also correct, because the three-valued continuation is monotone: less knowledge never makes anything determined.

*For all times.* The window is a finite deterministic system over {0,1,*}. Once its state repeats (hash table, at most 100,000 steps), the trajectory is periodic from there on and completely known. If column p is determined throughout up to the first repetition, it is determined for all times. No run reached the step limit (`search_L16_all256.csv`, column `unresolved`).

*Incompleteness.* * forgets correlations between unknowns. For rule 33 and the word "000", the two neighbor cells of the middle depend at time 1 on the same outside value. Together they admit only combinations that fix the middle again; taken separately, both are *.

### 1.4 Exact enumeration and exact prover (`walls.c`, mode `prove`)
For all words up to length 6 and the horizon T = 8, all 2^16 extensions of the light cone are enumerated. For each column and time, a value counts as exactly determined if all extensions agree. Alongside, the three-valued simulation runs in the same window.

The exact prover marks a wall (w, p) as proved if column p is exactly determined for t ≤ t1 and at time t1 a contiguous block u around p is fixed for all extensions, and in addition one of the three conditions holds:
- (R) u contains w at the old position (recurrence),
- (B) u is three-valued blocking in the corresponding column,
- (K) a sub-block of u is an already proved pair. This rule is iterated to a fixed point.

*Correctness:* induction on t. For t ≤ t1 the column is determined directly. For t > t1, F^t(x)_p = F^(t−t1)(F^t1(x))_p holds, and F^t1(x) carries the same block u for all x. If u itself or a sub-block is proved, this fixes the column; under (R) the induction hypothesis applies for the shorter remaining time.

### 1.5 Exact refutation (`walls.c`, mode `refute`)
"No wall" is shown as follows: for every word of length L and every column p, two extensions are sought whose column trajectories differ. The simulation is exact within the light cone. The search runs in four stages: random extensions over 22 to 64 steps, all periodic extensions with period ≤ 4 on each side over 160 steps, then random ones over 400 steps. By (E2), no word up to length L is then a wall. This was used for
- (a) the minimality of every wall found: all words of length m_min − 1,
- (b) the 48 classes without a wall at L = 16 and L = 20,
- (c) completeness at m_min: every pair (word, column) of length m_min is either proved or refuted.

### 1.6 K1 versus K2, K4 (`eqcheck.py`)
K1 means: there are q, p with F^(q+p) = F^q (Kůrka). This was checked exactly for q + p ≤ 10, via the middle cell of all words of length 21. Added to this is the largest transient length on rings with n = 6 to 16 cells: if it grows with n, F is not eventually periodic. For ECA, K4 means left- and right-permutive (Schüle & Stoop 2012, Prop. 13); this is checked directly.

### 1.7 Compartments (`walls.c`, mode `ring`; `abteile.py`)
- Ring with n = 2000 cells, density ½, 8 independent seeds, transient length t0 = 1000.
- Walls are the columns that are fixed at time t0 by an occurrence of a proved wall word. Two variants: only shortest wall words (length m_min, "canonical"), or all proved wall words up to length 6.
- A compartment is a maximal run of non-wall cells. Measured are the periods of the compartment together with its walls, of the interior alone and of the walls, in the window [t0+1000, t0+3000), up to period 1000.
- Deafness check: per run, up to 30 compartments are checked. Everything outside the certified region (compartment plus wall words) is re-randomized, the system is run on for 3000 steps, and the compartment trajectory is compared.

*Correction during the work:* in the first run the 8 seeds were shifted copies of the same random sequence (Splitmix with an additive starting value). This is fixed (mixed starting value); all numbers come from the rerun.

### 1.8 Noise (`markov.c`, `noise_info.py`, `noise_table.py`, `noise_detail.py`)
The chain is X_(t+1) = F(X_t) ⊕ η with independently flipping cells (probability ε). Its stationary distribution π is determined exactly:
- reduction to the chain of the image A_t = F(X_t) with Q(a,b) = Σ_(x: F(x)=b) N(a,x),
- the Grassmann-Taksar-Heyman method, which needs no subtractions and stays stable even for small ε,
- then π = μN via the fast Kronecker application. N is never multiplied out densely.

The residual ‖πP − π‖₁ is at most 5.8·10⁻¹⁴ in all 1283 solutions (log files in `pi_cache/`, which is not included in this repository). If F is bijective, π is uniform.

The block Y consists of k adjacent cells. Y_(t+1) depends on X_t only through the window W (k+2 cells), so I(Y′;X) = I(Y′;W). From this:
- e = I(Y′;Y)/I(Y′;W),
- L = I(Y′;W|Y).

Checked against the full joint distribution (brute force, 5 cases, agreement to 10 places). e is shown as "–" when I(Y′;X) < 0.01 bit; then the block has almost nothing to predict, and the quotient is rounding noise.

*Conditional sealing.* A means: both edge cells of the block are wall columns, proved by a wall word that lies entirely within the block. Then, without noise, Y′ is a function of y, so I(Y′;W|Y=y) = 0 exactly, and L = P(not A)·L|not A. The multistep leak L_s = I(Y_(t+s); X_t | Y_t) is computed exactly via the backward recursion g_s(x,·) = (N g_(s−1))(F(x),·).

Scope:
- all 88 classes at n = 10 and n = 12 with ε ∈ {0.001, 0.01, 0.1},
- ten rules in detail: 25 values of ε between 10⁻⁴ and 0.5 at n = 8, 10, 12; multistep leak up to s = 20 at n = 10.

### 1.9 Local measures (`local_info.py`)
Local transfer entropy and active information storage after Lizier, Prokopenko & Zomaya (2008, 2012). Plug-in estimate over all space-time points, history length 8, ring with 2000 cells, 600 steps, statistics from t = 100.

## 2. Part 1: Walls in all 88 classes

**Three-valued search** (all 256 rules, all words up to length 16): 92 rules have a wall proved by the three-valued simulation. Shortest lengths: 1: 34 rules, 2: 54 rules, 3: 2 rules, 4: 2 rules. Within each class all members agree, which checks the symmetry handling. In addition, none of the 49 classes without a three-valued wall has a three-valued wall of length 20 (`search3v_L20_nowall.csv`). By (E1), this rules out three-valued walls for all lengths up to 20.

**Exact versus three-valued** (88 classes, words up to length 6, T = 8; `prove_m6_T8_reps.csv`): of 56496 pairs (word, column), 1034 have a later first undetermined time in the exact computation than in the three-valued one. These deviations occur in classes 9, 24, 25, 26, 27, 29, 30, 33, 37, 38, 44, 45, 46, 56, 57, 58, 62, 73, 74, 106, 108, 110, 130, 152, 154, 172. Conversely, there was no case (0) in which the three-valued computation determines something that is exactly undetermined; this confirms correctness. 432 pairs are exactly determined up to T = 8, but not three-valued. Of these, the exact prover proves 291 as walls:

| Class | Pairs exact up to T=8, not three-valued | Of these, exactly proved as walls |
|---|---|---|
| 27 | 49 | 0 |
| 29 | 116 | 84 |
| 33 | 198 | 184 |
| 44 | 5 | 5 |
| 58 | 1 | 0 |
| 62 | 34 | 0 |
| 108 | 21 | 13 |
| 152 | 3 | 0 |
| 172 | 5 | 5 |

The remaining pairs lie in sensitive classes (27, 58, 62, 152), where they break later; all words there are refuted up to length 20. Some lie in wall classes (29, 33, 108); they are irrelevant for the shortest length. Only for rule 33 does the exact computation shift the shortest wall length, from "none" to 3.

**Completeness and minimality:** at length m_min, in all 39 wall classes every pair (word, column) is either proved or refuted. 0 remain unresolved, and there are 0 contradictions (`minimal_words_completeness.csv`). All words of length m_min − 1 are refuted (`refute_minimality.csv`: 0 unrefuted).

**No wall:** in the 48 classes without a wall, each of the 2^20 words of length 20 is refuted in every column (`refute_L20_nowall.csv`: 0 unrefuted words). At length 16 the same holds for all 48 (`refute_L16_nowall.csv`); only rule 37 remained without success there, and it is treated separately.

**Table 1.** Walls in the 88 classes. "Proof" states how the shortest wall word is proved: three-valued or exact (enumeration and recurrence). "Period of wall column" is the period of the wall column of the given word. All shortest wall words of a class have the same column period (`search_L16_all256.csv`, columns `per_min`, `per_max`; for rule 33 both exactly proved words "000" and "111" have period 2). The K1/K2 column shows the smallest F^(q+p) = F^q found.

| Class | Rules of the class | Wall | m_min | Shortest wall word / column | Period of wall column | Proof | Kůrka class (Schüle & Stoop 2012) | F^(q+p)=F^q (q+p≤10) | Comparison |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 255 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^2=F^1 | agrees |
| 1 | 1 127 | yes | 1 | 1 / 0 | 2 | three-valued | K1 | F^3=F^1 | agrees |
| 2 | 2 16 191 247 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 3 | 3 17 63 119 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 4 | 4 223 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^2=F^1 | agrees |
| 5 | 5 95 | yes | 2 | 11 / 0 | 2 | three-valued | K1 | F^3=F^1 | agrees |
| 6 | 6 20 159 215 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 7 | 7 21 31 87 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 8 | 8 64 239 253 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^3=F^2 | agrees |
| 9 | 9 65 111 125 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 10 | 10 80 175 245 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 11 | 11 47 81 117 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 12 | 12 68 207 221 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^2=F^1 | agrees |
| 13 | 13 69 79 93 | yes | 2 | 01 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 14 | 14 84 143 213 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 15 | 15 85 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 18 | 18 183 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 19 | 19 55 | yes | 2 | 00 / 0 | 2 | three-valued | K1 | F^4=F^2 | agrees |
| 22 | 22 151 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 23 | 23 | yes | 2 | 00 / 0 | 2 | three-valued | K2 | no (q+p<=10) | agrees |
| 24 | 24 66 189 231 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 25 | 25 61 67 103 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 26 | 26 82 167 181 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 27 | 27 39 53 83 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 28 | 28 70 157 199 | yes | 2 | 01 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 29 | 29 71 | yes | 2 | 01 / 0 | 1 | three-valued | K1 | F^3=F^1 | agrees |
| 30 | 30 86 135 149 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | no (q+p<=10) | agrees |
| 32 | 32 251 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 33 | 33 123 | yes | 3 | 000 / 1 | 2 | exact | K2 | no (q+p<=10) | agrees |
| 34 | 34 48 187 243 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 35 | 35 49 59 115 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 36 | 36 219 | yes | 2 | 00 / 0 | 1 | three-valued | K1 | F^3=F^2 | agrees |
| 37 | 37 91 | open | – | – | – | no wall up to length 8 (exact); unrefuted candidates from 9 on; after verification no wall up to length 20 | K3 | no (q+p<=10) | agrees (after verification, Correction 1) |
| 38 | 38 52 155 211 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 40 | 40 96 235 249 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 41 | 41 97 107 121 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 42 | 42 112 171 241 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 43 | 43 113 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 44 | 44 100 203 217 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 45 | 45 75 89 101 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 46 | 46 116 139 209 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 50 | 50 179 | yes | 2 | 01 / 0 | 2 | three-valued | K2 | no (q+p<=10) | agrees |
| 51 | 51 | yes | 1 | 0 / 0 | 2 | three-valued | K1 | F^2=F^0 | agrees |
| 54 | 54 147 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 56 | 56 98 185 227 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 57 | 57 99 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 58 | 58 114 163 177 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 60 | 60 102 153 195 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 62 | 62 118 131 145 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 72 | 72 237 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^3=F^2 | agrees |
| 73 | 73 109 | yes | 4 | 0110 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 74 | 74 88 173 229 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 76 | 76 205 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^2=F^1 | agrees |
| 77 | 77 | yes | 2 | 01 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 78 | 78 92 141 197 | yes | 2 | 10 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 90 | 90 165 | no | – | – | – | no wall up to length 20 (exactly refuted) | K4 | no (q+p<=10) | agrees |
| 94 | 94 133 | yes | 3 | 101 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 104 | 104 233 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 105 | 105 | no | – | – | – | no wall up to length 20 (exactly refuted) | K4 | no (q+p<=10) | agrees |
| 106 | 106 120 169 225 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 108 | 108 201 | yes | 2 | 00 / 0 | 1 | three-valued | K1 | F^4=F^2 | agrees |
| 110 | 110 124 137 193 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | no (q+p<=10) | agrees |
| 122 | 122 161 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 126 | 126 129 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 128 | 128 254 | yes | 1 | 0 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 130 | 130 144 190 246 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 132 | 132 222 | yes | 1 | 0 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 134 | 134 148 158 214 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 136 | 136 192 238 252 | yes | 1 | 0 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 138 | 138 174 208 244 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 140 | 140 196 206 220 | yes | 1 | 0 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 142 | 142 212 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 146 | 146 182 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 150 | 150 | no | – | – | – | no wall up to length 20 (exactly refuted) | K4 | no (q+p<=10) | agrees |
| 152 | 152 188 194 230 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 154 | 154 166 180 210 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 156 | 156 198 | yes | 2 | 01 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 160 | 160 250 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 162 | 162 176 186 242 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 164 | 164 218 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 168 | 168 224 234 248 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 170 | 170 240 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | – | agrees |
| 172 | 172 202 216 228 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |
| 178 | 178 | yes | 2 | 01 / 0 | 2 | three-valued | K2 | no (q+p<=10) | agrees |
| 184 | 184 226 | no | – | – | – | no wall up to length 20 (exactly refuted) | K3 | no (q+p<=10) | agrees |
| 200 | 200 236 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^2=F^1 | agrees |
| 204 | 204 | yes | 1 | 0 / 0 | 1 | three-valued | K1 | F^1=F^0 | agrees |
| 232 | 232 | yes | 2 | 00 / 0 | 1 | three-valued | K2 | no (q+p<=10) | agrees |

Sources: `klassen_88.csv`, compiled by `make_tables.py` from `search_L16_all256.csv`, `prove_m6_T8_reps.csv`, `refute_L20_nowall.csv` and `eq_check.csv` (scripts `walls.c`, `eqcheck.py`).

## 3. Part 2: Comparison with the literature

The comparison is with the complete classification of **Schüle & Stoop (2012)**, Table I and Propositions 6, 8, 9, 11, 12 (read in arXiv:1107.2080v8):
- K1, equicontinuous: 0, 1, 4, 5, 8, 12, 19, 29, 36, 51, 72, 76, 108, 200, 204;
- K2, almost equicontinuous: 13, 23, 28, 32, 33, 40, 44, 50, 73, 77, 78, 94, 104, 128, 132, 136, 140, 156, 160, 164, 168, 172, 178, 232;
- K3, sensitive: the remaining 46 classes;
- K4, positively expansive: 90, 105, 150.

The authors rely on Kůrka (1997): almost equicontinuous if and only if there is a blocking word. Cattaneo, Finelli & Margara (2000) is cited there for chaoticity; I have not read that paper itself.

**Rule by rule:**
- Wall exactly for K1 ∪ K2: agrees for all 88 classes up to word length 20. Rule 37 remained open in this report; the verification decided it (Correction 1).
- K1 versus K2: for all 15 K1 classes there is F^(q+p) = F^q with q + p ≤ 4 (Table 1). For all 24 K2 classes there is none up to q + p = 10, and the largest transient length on rings grows with n, for example for rule 128 from 3 (n = 6) to 8 (n = 16), for rule 73 from 5 to 20 (`eq_check.csv`). The separation therefore agrees for all 39 wall classes.
- K4: exactly 90, 105 and 150 are left- and right-permutive (`eq_check.csv`). Otherwise our computation does not separate K3 and K4; both are wall-free.

**Explained deviations in detail:**
1. *Rule 5:* In Corollary 5, Schüle & Stoop list "010" with period 1. Shorter is "11" with period 2: the neighbors of an 11 pair become 0 in the next step, from which 11 → 00 → 11 follows. Their list is ordered by period and not meant as the shortest word per rule. This changes nothing about the class.
2. *Rule 33:* There "000" is listed with period 2, as in our results. Our three-valued search misses this word; only the exact prover finds it: recurrence after 2 steps, column sequence 0101….
3. *Rule 37 (left open here; after verification no wall up to length 20, Correction 1).* In Schüle & Stoop it is K3, and Proposition 3 asserts that every almost equicontinuous ECA has a blocking word of length ≤ 4. Our findings:
   - All words up to length 8 are exactly refuted. From length 9 on, words survive every refutation attempt (Table 9), for instance 1⁹ in column 4 or 0¹¹ in columns 4 to 6.
   - Computed exhaustively, no left extension up to length 22 penetrates deeper than 5 cells into a homogeneous region within 60 steps (Table 10). For comparison: rules 54, 62 and 184 penetrate 59 cells deep, 27 and 35 exactly 29.
   - Small rings show no moving structures. An apparent glider on the 11-cell ring freezes into a blinker in the long background. This check ran in an analysis cell and is not stored as a file.
   - Proof attempts in both directions failed. The three-valued simulation fails. The set simulation with arbitrary boundary input breaks every bound after about 50 steps (`rule37_halfset.csv`), but its witness input sequence cannot be realized by any actual left extension: the back-computation already fails at the second column (not realizable, `rule37_halfset_witness.csv`). The approach via regular languages (`sofic_front.py`) ran out of memory.

   If rule 37 has a wall, it would be K2, not K1, because the transient lengths on rings grow from 1 to 24 (`eq_check.csv`), and it would be a counterexample to Proposition 3 of Schüle & Stoop. This is not decided.

**Table 9.** Rule 37, exact refutation by word length.

| Word length | Words | Unrefuted words | Unrefuted (word, column) | Examples (columns from 0) |
|---|---|---|---|---|
| 4 | 16 | 0 | 0 | – |
| 5 | 32 | 0 | 0 | – |
| 6 | 64 | 0 | 0 | – |
| 7 | 128 | 0 | 0 | – |
| 8 | 256 | 0 | 0 | – |
| 9 | 512 | 5 | 6 | word=111110011 cols=4 ; word=111100111 cols=4 ; word=111001111 cols=4  |
| 10 | 1024 | 35 | 50 | word=1110011000 cols=3 ; word=0111001100 cols=5 ; word=1111001100 cols=4  |
| 11 | 2048 | 123 | 211 | word=00000000000 cols=4 5 6 ; word=10000000000 cols=5 ; word=11100000000 cols=6  |
| 12 | 4096 | 379 | 683 | word=000000000000 cols=4 5 6 7 ; word=100000000000 cols=5 6 7 ; word=010000000000 cols=7  |
| 13 | 8192 | 1121 | 2262 | word=0000000000000 cols=4 5 6 7 8 ; word=1000000000000 cols=5 6 7 8 ; word=0100000000000 cols=7 8  |
| 14 | 16384 | 3041 | 6644 | word=00000000000000 cols=4 5 6 7 8 9 ; word=10000000000000 cols=5 6 7 8 ; word=01000000000000 cols=7 8 9  |

Source: `rule37_refute_by_length.csv` (`rule37_evidence.py` → `walls refute`).

**Table 10.** Exhaustive penetration depth into a homogeneous region over all left extensions of the given length (background beyond them), 60 steps.

| Rule | Region (t=0) | Length of left extension (all) | Steps | Max. penetration depth |
|---|---|---|---|---|
| 37 | 0 | 8 | 60 | 4 |
| 37 | 0 | 12 | 60 | 4 |
| 37 | 0 | 16 | 60 | 5 |
| 37 | 0 | 20 | 60 | 5 |
| 37 | 0 | 22 | 60 | 5 |
| 37 | 1 | 8 | 60 | 3 |
| 37 | 1 | 16 | 60 | 4 |
| 37 | 1 | 20 | 60 | 5 |
| 184 | 0 | 16 | 60 | 59 |
| 54 | 0 | 16 | 60 | 59 |
| 62 | 0 | 16 | 60 | 59 |
| 27 | 0 | 16 | 60 | 29 |
| 35 | 0 | 16 | 60 | 29 |
| 110 | 0 | 16 | 60 | -1 |

Source: `rule37_penetration.csv` (`penetrate.c`).

## 4. Part 3: Compartments

The computation ran on rings with n = 2000 cells, 8 independent seeds, t0 = 1000, for all 39 wall classes. 48915 compartments are counted with canonical walls. Of these, 34474 have period 1 and 14437 period ≥ 2; for 4 the period is greater than 1000 (all for rule 73). The deafness check covers 6538 compartments and found 0 deviations.

**Share of sealed cells.** On the ring every cell is wall or lies in a compartment between two walls. After the transient, 100% of the cells are sealed in all 39 wall classes. What is interesting is therefore the division between wall and interior. The wall share rises from between 0.24 and 1.0 at t = 0 to between 0.45 and 1.0 at t0: walls form over time.

- **All wall at t0** (no interior cells): 0, 8, 19, 23, 32, 40, 50, 51, 77, 128, 136, 160, 168, 178, 204, 232. Among them are the trivial rules 0, 51 and 204, which consist only of walls already at t = 0; only they are sealed for every environment.
- **Only fixed-point compartments:** 4, 12, 13, 36, 44, 72, 76, 78, 104, 132, 140, 164, 172, 200.
- **Compartments with period ≥ 2:** 1, 5, 28, 29, 33, 73, 94, 108, 156. Mostly the interior blinks with period 2 (for 1, 28, 29, 33, 156 and for parts of 5 and 108); for 94 there is period 3.
- **Rule 73:** 1363 compartments. Sizes: median 5, 99th percentile 29, maximum 49. Inner periods: -1 (×4), 2 (×694), 3 (×324), 5 (×46), 8 (×28), 11 (×1), 12 (×49), 14 (×5), 18 (×70), 20 (×5), 22 (×8), 24 (×17), 26 (×3), 34 (×13), 36 (×2), 40 (×41), 46 (×1), 48 (×17), 64 (×1), 66 (×1), 77 (×3), 84 (×1), 86 (×1), 88 (×1), 90 (×2), 92 (×1), 134 (×1), 180 (×18), 294 (×1), 320 (×1), 364 (×2), 396 (×1) (−1 means period above 1000). The walls "0110" stay fixed (period 1).

If all proved wall words up to length 6 are taken as walls, only 29, 33, 73, 94, 108 still keep interior cells. In all other classes every cell is then fixed by a local word.

**Table 2.** Compartments with canonical walls (shortest wall words); last column with all proved wall words up to length 6.

| Class | Word length | Wall share t=0 | Wall share t0=1000 | Interior share | Compartments (8 rings) | Mean size | Max. size | Share P=1 | Share P≥2 | Interior periods | Wall periods | Interior share (words ≤6) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1.000 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 1 | 1 | 0.507 | 0.763 | 0.237 | 962 | 3.94 | 15 | 0.000 | 1.000 | 2 | 2 | 0.000 |
| 4 | 1 | 0.504 | 0.879 | 0.121 | 1931 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 5 | 2 | 0.373 | 0.467 | 0.533 | 1250 | 6.82 | 40 | 0.000 | 1.000 | 1,2 | 2 | 0.000 |
| 8 | 1 | 0.496 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 12 | 1 | 0.503 | 0.750 | 0.250 | 3996 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 13 | 2 | 0.502 | 0.875 | 0.125 | 1996 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 19 | 2 | 0.747 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 23 | 2 | 0.740 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 28 | 2 | 0.504 | 0.875 | 0.125 | 2006 | 1.00 | 1 | 0.000 | 1.000 | 2 | 1 | 0.000 |
| 29 | 2 | 0.501 | 0.623 | 0.378 | 2977 | 2.03 | 15 | 0.000 | 1.000 | 2 | 1 | 0.008 |
| 32 | 2 | 0.742 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 33 | 3 | 0.249 | 0.618 | 0.382 | 2627 | 2.33 | 4 | 0.000 | 1.000 | 2 | 2 | 0.204 |
| 36 | 2 | 0.752 | 0.940 | 0.060 | 955 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 40 | 2 | 0.374 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 44 | 2 | 0.377 | 0.834 | 0.166 | 2658 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 50 | 2 | 0.754 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 51 | 1 | 1.000 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 72 | 1 | 0.495 | 0.874 | 0.126 | 1011 | 2.00 | 2 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 73 | 4 | 0.243 | 0.454 | 0.546 | 1363 | 6.41 | 49 | 0.000 | 0.997 | -1,2,3,5,8,11,12,14,18,20,22,24,26,34,36,40,46,48,64,66,77,84,86,88,90,92,134,180,294,320,364,396 | 1 | 0.546 |
| 76 | 1 | 0.511 | 0.628 | 0.372 | 4955 | 1.20 | 2 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 77 | 2 | 0.745 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 78 | 2 | 0.497 | 0.876 | 0.124 | 1990 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 94 | 3 | 0.336 | 0.903 | 0.097 | 546 | 2.84 | 8 | 0.000 | 1.000 | 2,3 | 1 | 0.097 |
| 104 | 2 | 0.367 | 0.933 | 0.067 | 533 | 2.00 | 2 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 108 | 2 | 0.369 | 0.662 | 0.338 | 3232 | 1.67 | 15 | 0.781 | 0.219 | 1,2 | 1 | 0.030 |
| 128 | 1 | 0.503 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 132 | 1 | 0.494 | 0.837 | 0.163 | 2611 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 136 | 1 | 0.499 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 140 | 1 | 0.507 | 0.751 | 0.249 | 3987 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 156 | 2 | 0.500 | 0.875 | 0.125 | 2002 | 1.00 | 1 | 0.000 | 1.000 | 2 | 1 | 0.000 |
| 160 | 2 | 0.368 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 164 | 2 | 0.380 | 0.917 | 0.083 | 1334 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 168 | 2 | 0.374 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 172 | 2 | 0.374 | 0.876 | 0.124 | 1985 | 1.00 | 1 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 178 | 2 | 0.756 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 200 | 1 | 0.497 | 0.626 | 0.374 | 2008 | 2.98 | 15 | 1.000 | 0.000 | 1 | 1 | 0.000 |
| 204 | 1 | 1.000 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |
| 232 | 2 | 0.755 | 1.000 | 0.000 | – | – | – | – | – | – | – | 0.000 |

Sources: `abteile_summary_mwmin.csv`, `abteile_summary_mw6.csv` (from `abteile_runs.csv`, `abteile_compartments.csv`; `abteile.py` → `walls ring`).

**Self-dependence in a compartment (rule 73).** A compartment between two walls "0110" is a finite automaton with fixed boundary values 0. For s ≤ 20, all 2^s initial states were worked through: cycles, periods and basins. The number of attractors grows roughly like 2^(0.6 s). At s = 20 the entropy of the attractor reached is 10.54 bit. That much of its initial state the compartment carries permanently in its trajectory, without ever receiving anything from outside.

**Table 3.** Rule 73, sealed compartment with boundary values 0, all initial states.

| Compartment size s | Number of cycles | log2 cycles | Max. period | States on cycles | Entropy of basins (bit) | Share of largest basin |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.00 | 2 | 2 | 0.00 | 1.000 |
| 2 | 1 | 0.00 | 1 | 1 | 0.00 | 1.000 |
| 3 | 4 | 2.00 | 3 | 7 | 1.75 | 0.500 |
| 4 | 4 | 2.00 | 3 | 8 | 1.77 | 0.438 |
| 5 | 4 | 2.00 | 2 | 7 | 1.46 | 0.594 |
| 6 | 9 | 3.17 | 3 | 17 | 2.65 | 0.391 |
| 7 | 17 | 4.09 | 12 | 50 | 3.59 | 0.156 |
| 8 | 23 | 4.52 | 6 | 61 | 3.77 | 0.176 |
| 9 | 29 | 4.86 | 18 | 105 | 4.33 | 0.100 |
| 10 | 52 | 5.70 | 12 | 148 | 4.90 | 0.081 |
| 11 | 87 | 6.44 | 12 | 264 | 5.37 | 0.104 |
| 12 | 128 | 7.00 | 18 | 494 | 6.05 | 0.057 |
| 13 | 187 | 7.55 | 48 | 794 | 6.50 | 0.060 |
| 14 | 315 | 8.30 | 18 | 1259 | 7.11 | 0.037 |
| 15 | 520 | 9.02 | 24 | 2257 | 7.81 | 0.020 |
| 16 | 771 | 9.59 | 48 | 3690 | 8.23 | 0.026 |
| 17 | 1189 | 10.22 | 48 | 5724 | 8.73 | 0.035 |
| 18 | 1966 | 10.94 | 60 | 9888 | 9.44 | 0.009 |
| 19 | 3173 | 11.63 | 77 | 17026 | 10.03 | 0.008 |
| 20 | 4894 | 12.26 | 120 | 29115 | 10.54 | 0.011 |

Source: `rule73_compartment_cycles.csv`, produced by `rule73_cycles.py` (functional graph by repeated squaring, all states).

## 5. Part 4: Noise

**Conditional sealing.** Conditioned on walls at both block edges, proved within the block, the one-step leak is exactly zero. The largest computed value over all 88 classes, three ε and k = 1 to 4 is 6.4·10⁻¹⁶ at n = 12 and 3.3·10⁻¹⁶ at n = 10. Over several steps L_s|A grows slowly and only through noise that destroys walls (Table 7). For rule 4 with ε = 0.001 it is 0.0057 bit after 20 steps; for rule 108 it is 0.017 bit. Without the condition, the sensitive rules at ε = 0.001 carry, over s = 1 to 20, a leak of 0.90 to 2.07 bit (rule 30), 0.99 to 2.15 bit (rule 110) and up to 3.89 bit (rule 90). For rule 90 it drops to 0.05 bit at s = 6, 12, 18; this is a ring effect of the linear rule on 10 cells.

**Group comparison** (n = 12, k = 4, e at ε = 0.01). In 8 wall classes e is undefined because I(Y′;X) < 0.01 bit: the stationary distribution sits almost entirely on one state.

| Group | Classes | Median e (k=1) | Median e (k=2) | Median e (k=4) | Median L (ε=0.001) | Median L (ε=0.01) | Median L (ε=0.1) | Median L(0.01)/L(0.001) | Median P(A) |
|---|---|---|---|---|---|---|---|---|---|
| with wall | 39 | 0.878 | 0.914 | 0.956 | 0.007 | 0.059 | 0.224 | 6.516 | 0.857 |
| open (37) | 1 | 0.187 | 0.328 | 0.696 | 0.916 | 1.015 | 0.775 | 1.109 | 0.000 |
| without wall | 48 | 0.021 | 0.509 | 0.753 | 0.684 | 0.756 | 0.518 | 1.014 | 0.000 |

Source: `rauschen_88_n12.csv` (from `noise_table_n12.csv`, `noise_table.py`).

**What distinguishes the wall rules.** The clearest separation comes from how the leak scales with the noise:
- For freezing wall rules, L goes to 0 with ε, roughly in proportion to ε.
- For wall-free rules, L stays large even at ε = 0.001: median 0.68 bit, 10th to 90th percentile 0.11 to 1.31 bit. There, information flows continually across the edge, even without noise.

There are exceptions in both directions:
- Wall rules with periodic compartments or large unwalled regions on the small ring keep a leak of 0.06 to 0.95 bit even at ε = 0.001: 1, 5, 28, 29, 33, 73, 94, 108 and 156. For rules 108 and 33 the multistep leak jumps with the parity of s (Table 7). There the leak is the *phase* of blinking neighbors, that is, fixed, periodic edge information and not new inflow. A one-step measure with one step of memory cannot separate the two.
- Some sensitive rules have a small leak on n = 12 at small ε: rule 7 with 0.014 bit, rules 14, 43 and 142 with about 0.06 bit. Their stationary distribution on the small ring sits on a few uniform attractors in which nothing flows across the edge.

**e is above all a surface-to-volume ratio.** For rules 15 and 170 (shift) and 60 (x_(i−1) ⊕ x_i), e = 0.75 = 3/4 exactly: three of four output bits depend only on the block. For rule 90, e = 0.5; for 30, 45 and 154, e = 0.625. As k grows, e tends to 1 for every rule, because the edge is only two cells wide. e thus measures the location of the boundary rather than its tightness.

**Table 4.** All 88 classes, n = 12, e at ε = 0.01 (block of k cells), I(Y′;X) at ε = 0.01, leak L at three ε, P(A) = probability that both block edges are wall (at ε = 0.01). In all rows L|A = 0 up to rounding.

| Class | Kůrka | Wall | e (k=1) | e (k=2) | e (k=3) | e (k=4) | I(Y′;X) k=4 [bit] | L k=4, ε=0.001 | L k=4, ε=0.01 | L k=4, ε=0.1 | P(A) k=4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | K1 | yes | – | – | – | – | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| 1 | K1 | yes | 0.437 | 0.595 | 0.723 | 0.784 | 2.753 | 0.629 | 0.595 | 0.377 | 0.183 |
| 2 | K3 | no | 0.072 | 0.552 | 0.691 | 0.764 | 2.136 | 0.534 | 0.504 | 0.314 | 0.000 |
| 3 | K3 | no | 0.547 | 0.775 | 0.843 | 0.880 | 3.104 | 0.382 | 0.373 | 0.263 | 0.000 |
| 4 | K1 | yes | 0.944 | 0.970 | 0.980 | 0.985 | 2.275 | 0.006 | 0.035 | 0.114 | 0.676 |
| 5 | K1 | yes | 0.000 | 0.548 | 0.694 | 0.775 | 3.329 | 0.765 | 0.748 | 0.527 | 0.088 |
| 6 | K3 | no | 0.013 | 0.448 | 0.635 | 0.742 | 2.870 | 0.730 | 0.741 | 0.530 | 0.000 |
| 7 | K3 | no | 0.843 | 0.893 | 0.910 | 0.921 | 1.387 | 0.014 | 0.110 | 0.418 | 0.000 |
| 8 | K1 | yes | – | – | – | – | 0.003 | 0.000 | 0.001 | 0.024 | 0.990 |
| 9 | K3 | no | 0.093 | 0.448 | 0.664 | 0.741 | 3.202 | 0.779 | 0.829 | 0.584 | 0.000 |
| 10 | K3 | no | 0.000 | 0.556 | 0.690 | 0.763 | 2.758 | 0.682 | 0.653 | 0.439 | 0.000 |
| 11 | K3 | no | 0.011 | 0.746 | 0.806 | 0.840 | 2.695 | 0.095 | 0.430 | 0.488 | 0.000 |
| 12 | K1 | yes | 0.962 | 0.981 | 0.987 | 0.990 | 2.653 | 0.004 | 0.027 | 0.094 | 0.745 |
| 13 | K2 | yes | 0.875 | 0.911 | 0.928 | 0.936 | 1.410 | 0.010 | 0.090 | 0.385 | 0.448 |
| 14 | K3 | no | 0.006 | 0.787 | 0.833 | 0.863 | 2.544 | 0.068 | 0.348 | 0.479 | 0.000 |
| 15 | K3 | no | 0.000 | 0.500 | 0.667 | 0.750 | 3.677 | 0.989 | 0.919 | 0.531 | 0.000 |
| 18 | K3 | no | 0.184 | 0.203 | 0.465 | 0.596 | 2.926 | 1.268 | 1.183 | 0.663 | 0.000 |
| 19 | K1 | yes | 0.947 | 0.956 | 0.965 | 0.971 | 1.912 | 0.007 | 0.055 | 0.151 | 0.858 |
| 22 | K3 | no | 0.007 | 0.224 | 0.484 | 0.613 | 3.071 | 1.017 | 1.188 | 0.805 | 0.000 |
| 23 | K2 | yes | 0.935 | 0.943 | 0.953 | 0.959 | 1.480 | 0.007 | 0.061 | 0.267 | 0.909 |
| 24 | K3 | no | 0.051 | 0.527 | 0.676 | 0.753 | 2.162 | 0.535 | 0.533 | 0.412 | 0.000 |
| 25 | K3 | no | 0.160 | 0.518 | 0.718 | 0.792 | 3.400 | 0.631 | 0.707 | 0.516 | 0.000 |
| 26 | K3 | no | 0.051 | 0.205 | 0.473 | 0.604 | 3.360 | 1.382 | 1.331 | 0.817 | 0.000 |
| 27 | K3 | no | 0.336 | 0.589 | 0.753 | 0.817 | 3.444 | 0.622 | 0.629 | 0.467 | 0.000 |
| 28 | K2 | yes | 0.607 | 0.700 | 0.769 | 0.812 | 2.011 | 0.079 | 0.377 | 0.483 | 0.383 |
| 29 | K1 | yes | 0.052 | 0.549 | 0.708 | 0.776 | 3.424 | 0.800 | 0.766 | 0.498 | 0.134 |
| 30 | K3 | no | 0.001 | 0.248 | 0.499 | 0.625 | 3.675 | 1.414 | 1.378 | 0.797 | 0.000 |
| 32 | K2 | yes | – | – | – | – | 0.003 | 0.000 | 0.001 | 0.046 | 0.980 |
| 33 | K2 | yes | 0.392 | 0.541 | 0.691 | 0.761 | 2.902 | 0.672 | 0.694 | 0.555 | 0.000 |
| 34 | K3 | no | 0.149 | 0.546 | 0.689 | 0.764 | 2.653 | 0.678 | 0.626 | 0.345 | 0.000 |
| 35 | K3 | no | 0.384 | 0.780 | 0.847 | 0.881 | 3.126 | 0.331 | 0.371 | 0.286 | 0.000 |
| 36 | K1 | yes | 0.871 | 0.925 | 0.950 | 0.962 | 1.703 | 0.010 | 0.065 | 0.224 | 0.582 |
| 37 | K3 | open | 0.187 | 0.328 | 0.581 | 0.696 | 3.339 | 0.916 | 1.015 | 0.775 | 0.000 |
| 38 | K3 | no | 0.003 | 0.453 | 0.633 | 0.719 | 3.001 | 0.893 | 0.844 | 0.520 | 0.000 |
| 40 | K2 | yes | – | – | – | – | 0.005 | 0.000 | 0.002 | 0.090 | 0.970 |
| 41 | K3 | no | 0.137 | 0.269 | 0.507 | 0.632 | 3.254 | 1.038 | 1.198 | 0.815 | 0.000 |
| 42 | K3 | no | 0.008 | 0.529 | 0.680 | 0.757 | 3.311 | 0.854 | 0.804 | 0.495 | 0.000 |
| 43 | K3 | no | 0.006 | 0.795 | 0.840 | 0.866 | 2.517 | 0.063 | 0.336 | 0.487 | 0.000 |
| 44 | K2 | yes | 0.881 | 0.929 | 0.952 | 0.964 | 2.234 | 0.012 | 0.080 | 0.274 | 0.482 |
| 45 | K3 | no | 0.000 | 0.250 | 0.500 | 0.625 | 3.677 | 1.405 | 1.378 | 0.797 | 0.000 |
| 46 | K3 | no | 0.013 | 0.686 | 0.762 | 0.807 | 2.872 | 0.538 | 0.556 | 0.465 | 0.000 |
| 50 | K2 | yes | 0.939 | 0.951 | 0.961 | 0.968 | 1.809 | 0.007 | 0.059 | 0.207 | 0.857 |
| 51 | K1 | yes | 1.000 | 1.000 | 1.000 | 1.000 | 3.677 | 0.000 | 0.000 | 0.000 | 1.000 |
| 54 | K3 | no | 0.122 | 0.478 | 0.687 | 0.763 | 3.463 | 0.368 | 0.822 | 0.562 | 0.000 |
| 56 | K3 | no | 0.276 | 0.582 | 0.703 | 0.770 | 2.723 | 0.595 | 0.626 | 0.474 | 0.000 |
| 57 | K3 | no | 0.538 | 0.662 | 0.745 | 0.797 | 2.227 | 0.112 | 0.453 | 0.489 | 0.000 |
| 58 | K3 | no | 0.326 | 0.742 | 0.804 | 0.843 | 2.436 | 0.119 | 0.383 | 0.416 | 0.000 |
| 60 | K3 | no | 0.000 | 0.500 | 0.667 | 0.750 | 3.677 | 0.989 | 0.919 | 0.531 | 0.000 |
| 62 | K3 | no | 0.133 | 0.594 | 0.733 | 0.801 | 3.353 | 0.460 | 0.667 | 0.514 | 0.000 |
| 72 | K1 | yes | 0.597 | 0.700 | 0.791 | 0.839 | 0.106 | 0.002 | 0.017 | 0.115 | 0.970 |
| 73 | K2 | yes | 0.067 | 0.331 | 0.585 | 0.691 | 3.492 | 0.946 | 1.080 | 0.770 | 0.126 |
| 74 | K3 | no | 0.047 | 0.358 | 0.606 | 0.717 | 3.157 | 0.869 | 0.894 | 0.669 | 0.000 |
| 76 | K1 | yes | 0.981 | 0.984 | 0.989 | 0.992 | 3.240 | 0.004 | 0.026 | 0.089 | 0.871 |
| 77 | K2 | yes | 0.935 | 0.943 | 0.953 | 0.959 | 1.480 | 0.007 | 0.061 | 0.267 | 0.909 |
| 78 | K2 | yes | 0.878 | 0.885 | 0.911 | 0.925 | 1.731 | 0.016 | 0.130 | 0.400 | 0.408 |
| 90 | K4 | no | 0.000 | 0.000 | 0.333 | 0.500 | 3.677 | 1.977 | 1.838 | 1.062 | 0.000 |
| 94 | K2 | yes | 0.519 | 0.615 | 0.753 | 0.811 | 2.781 | 0.123 | 0.526 | 0.698 | 0.000 |
| 104 | K2 | yes | 0.508 | 0.629 | 0.744 | 0.805 | 0.083 | 0.001 | 0.016 | 0.231 | 0.951 |
| 105 | K4 | no | 0.000 | 0.000 | 0.450 | 0.696 | 3.677 | 0.239 | 1.117 | 1.062 | 0.000 |
| 106 | K3 | no | 0.002 | 0.269 | 0.513 | 0.635 | 3.645 | 0.757 | 1.329 | 0.797 | 0.000 |
| 108 | K1 | yes | 0.713 | 0.803 | 0.867 | 0.900 | 3.088 | 0.264 | 0.309 | 0.374 | 0.462 |
| 110 | K3 | no | 0.029 | 0.422 | 0.613 | 0.712 | 3.543 | 1.014 | 1.021 | 0.590 | 0.000 |
| 122 | K3 | no | 0.006 | 0.231 | 0.517 | 0.639 | 3.386 | 1.158 | 1.224 | 0.787 | 0.000 |
| 126 | K3 | no | 0.000 | 0.292 | 0.511 | 0.625 | 3.149 | 1.275 | 1.182 | 0.636 | 0.000 |
| 128 | K2 | yes | – | – | – | – | 0.000 | 0.000 | 0.000 | 0.004 | 1.000 |
| 130 | K3 | no | 0.072 | 0.552 | 0.691 | 0.764 | 2.137 | 0.534 | 0.505 | 0.338 | 0.000 |
| 132 | K2 | yes | 0.946 | 0.967 | 0.977 | 0.983 | 2.328 | 0.006 | 0.040 | 0.152 | 0.660 |
| 134 | K3 | no | 0.012 | 0.430 | 0.628 | 0.744 | 3.008 | 0.708 | 0.772 | 0.646 | 0.000 |
| 136 | K2 | yes | – | – | – | – | 0.003 | 0.000 | 0.001 | 0.027 | 0.990 |
| 138 | K3 | no | 0.009 | 0.546 | 0.687 | 0.761 | 3.024 | 0.759 | 0.722 | 0.471 | 0.000 |
| 140 | K2 | yes | 0.962 | 0.978 | 0.985 | 0.988 | 2.666 | 0.005 | 0.031 | 0.111 | 0.740 |
| 142 | K3 | no | 0.006 | 0.795 | 0.840 | 0.866 | 2.517 | 0.063 | 0.336 | 0.487 | 0.000 |
| 146 | K3 | no | 0.166 | 0.191 | 0.456 | 0.589 | 2.903 | 1.262 | 1.193 | 0.736 | 0.000 |
| 150 | K4 | no | 0.000 | 0.000 | 0.450 | 0.696 | 3.677 | 0.239 | 1.117 | 1.062 | 0.000 |
| 152 | K3 | no | 0.050 | 0.527 | 0.676 | 0.753 | 2.162 | 0.535 | 0.533 | 0.424 | 0.000 |
| 154 | K3 | no | 0.000 | 0.250 | 0.500 | 0.625 | 3.677 | 1.484 | 1.379 | 0.797 | 0.000 |
| 156 | K2 | yes | 0.664 | 0.727 | 0.788 | 0.825 | 1.859 | 0.062 | 0.325 | 0.480 | 0.401 |
| 160 | K2 | yes | – | – | – | – | 0.003 | 0.000 | 0.001 | 0.054 | 0.980 |
| 162 | K3 | no | 0.176 | 0.551 | 0.691 | 0.765 | 2.719 | 0.686 | 0.640 | 0.395 | 0.000 |
| 164 | K2 | yes | 0.876 | 0.906 | 0.937 | 0.953 | 1.902 | 0.014 | 0.090 | 0.343 | 0.501 |
| 168 | K2 | yes | – | – | – | – | 0.005 | 0.000 | 0.002 | 0.099 | 0.970 |
| 170 | K3 | no | 0.000 | 0.500 | 0.667 | 0.750 | 3.677 | 0.989 | 0.919 | 0.531 | 0.000 |
| 172 | K2 | yes | 0.880 | 0.914 | 0.942 | 0.956 | 2.296 | 0.015 | 0.101 | 0.362 | 0.480 |
| 178 | K2 | yes | 0.935 | 0.943 | 0.953 | 0.959 | 1.480 | 0.007 | 0.061 | 0.267 | 0.909 |
| 184 | K3 | no | 0.194 | 0.618 | 0.732 | 0.795 | 2.861 | 0.557 | 0.587 | 0.487 | 0.000 |
| 200 | K1 | yes | 0.775 | 0.829 | 0.877 | 0.904 | 0.316 | 0.003 | 0.030 | 0.130 | 0.967 |
| 204 | K1 | yes | 1.000 | 1.000 | 1.000 | 1.000 | 3.677 | 0.000 | 0.000 | 0.000 | 1.000 |
| 232 | K2 | yes | 0.935 | 0.943 | 0.953 | 0.959 | 1.480 | 0.007 | 0.061 | 0.267 | 0.909 |

Sources: `rauschen_88_n12.csv`, `noise_table_n12.csv`. The same table for n = 10: `noise_table_n10.csv` (`noise_table.py`, `markov.c`).

**Smooth or sharp?** Table 5 shows e(ε) at k = 4 on the fine grid for n = 8, 10, 12. All curves are smooth. The transition between "almost sealed" and "mixed" stretches over one to two decades of ε; for rule 4, e falls from 1.000 (ε = 10⁻⁴) to 0.823 (ε ≈ 0.25). A phase transition would become steeper as n grows. That is not the case: the largest slope |de/dlog10 ε| (Table 6, ε ≤ 0.3) is at most 0.26 over all ten rules and three ring sizes and does not grow systematically from n = 8 to 12. Where n = 8, 10 and 12 differ (rules 30, 37, 73, 90, 110), this is due to the ring size itself. Rule 90 is nilpotent on the 8-cell ring, and compartments of rule 73 and blocks of rule 37 fit differently onto the ring depending on n.

**Table 5.** e(ε), k = 4.

| Rule | n | ε=0.0001 | ε=0.00041 | ε=0.0017 | ε=0.0071 | ε=0.029 | ε=0.12 | ε=0.25 |
|---|---|---|---|---|---|---|---|---|
| 4 | 8 | 1.000 | 0.999 | 0.996 | 0.989 | 0.964 | 0.894 | 0.823 |
| 4 | 10 | 1.000 | 0.999 | 0.996 | 0.989 | 0.964 | 0.894 | 0.823 |
| 4 | 12 | 1.000 | 0.999 | 0.996 | 0.989 | 0.964 | 0.894 | 0.823 |
| 30 | 8 | 0.704 | 0.699 | 0.685 | 0.658 | 0.632 | 0.625 | 0.625 |
| 30 | 10 | 0.746 | 0.722 | 0.676 | 0.634 | 0.625 | 0.625 | 0.625 |
| 30 | 12 | 0.650 | 0.644 | 0.633 | 0.626 | 0.625 | 0.625 | 0.625 |
| 33 | 8 | 0.786 | 0.784 | 0.780 | 0.767 | 0.737 | 0.688 | 0.668 |
| 33 | 10 | 0.784 | 0.783 | 0.779 | 0.766 | 0.737 | 0.688 | 0.668 |
| 33 | 12 | 0.784 | 0.783 | 0.779 | 0.766 | 0.737 | 0.688 | 0.668 |
| 37 | 8 | 0.808 | 0.804 | 0.791 | 0.757 | 0.686 | 0.615 | 0.599 |
| 37 | 10 | 0.818 | 0.809 | 0.783 | 0.728 | 0.662 | 0.613 | 0.599 |
| 37 | 12 | 0.751 | 0.747 | 0.736 | 0.707 | 0.657 | 0.613 | 0.599 |
| 73 | 8 | 0.682 | 0.682 | 0.679 | 0.671 | 0.651 | 0.623 | 0.612 |
| 73 | 10 | 0.797 | 0.790 | 0.768 | 0.716 | 0.657 | 0.623 | 0.612 |
| 73 | 12 | 0.757 | 0.753 | 0.737 | 0.702 | 0.656 | 0.623 | 0.612 |
| 90 | 8 | 0.736 | 0.719 | 0.696 | 0.660 | 0.600 | 0.512 | 0.500 |
| 90 | 10 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 |
| 90 | 12 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 |
| 108 | 8 | 0.918 | 0.917 | 0.913 | 0.902 | 0.870 | 0.798 | 0.760 |
| 108 | 10 | 0.924 | 0.923 | 0.919 | 0.906 | 0.872 | 0.798 | 0.760 |
| 108 | 12 | 0.922 | 0.921 | 0.917 | 0.906 | 0.871 | 0.798 | 0.760 |
| 110 | 8 | 0.803 | 0.799 | 0.787 | 0.757 | 0.718 | 0.712 | 0.717 |
| 110 | 10 | 0.740 | 0.739 | 0.735 | 0.725 | 0.712 | 0.712 | 0.717 |
| 110 | 12 | 0.745 | 0.740 | 0.727 | 0.714 | 0.709 | 0.712 | 0.717 |
| 128 | 8 | – | – | – | – | – | 0.592 | 0.637 |
| 128 | 10 | – | – | – | – | – | 0.592 | 0.637 |
| 128 | 12 | – | – | – | – | – | 0.592 | 0.637 |
| 184 | 8 | 0.811 | 0.810 | 0.808 | 0.801 | 0.781 | 0.750 | 0.747 |
| 184 | 10 | 0.812 | 0.811 | 0.808 | 0.799 | 0.777 | 0.749 | 0.747 |
| 184 | 12 | 0.814 | 0.813 | 0.810 | 0.799 | 0.774 | 0.748 | 0.747 |

Source: `noise_detail_grid.csv` (`noise_detail.py`). At ε = 0.5, e is undefined (I = 0); it is not shown there.

**Table 6.** Largest slope |de/dlog10 ε| on the grid with ε ≤ 0.3.

| Rule | n=8 | n=10 | n=12 |
|---|---|---|---|
| 4 | 0.257 | 0.257 | 0.257 |
| 30 | 0.051 | 0.085 | 0.018 |
| 33 | 0.083 | 0.083 | 0.083 |
| 37 | 0.139 | 0.112 | 0.086 |
| 73 | 0.048 | 0.106 | 0.076 |
| 90 | 0.153 | 0.000 | 0.000 |
| 108 | 0.139 | 0.140 | 0.140 |
| 110 | 0.070 | 0.024 | 0.024 |
| 128 | 0.171 | 0.171 | 0.171 |
| 184 | 0.055 | 0.052 | 0.052 |

Source: `noise_detail_grid.csv`, evaluation in `make_report.py`.

**Table 7.** Multistep leak L_s = I(Y_(t+s); X_t | Y_t) and conditioned on walls at both block edges (L_s|A), k = 4, n = 10. P(A) is the probability of the condition. Where no wall is possible, "–" is shown.

| Rule | ε | L₁ | L₂ | L₅ | L₁₀ | L₂₀ | P(A) | L₁\|A | L₂\|A | L₅\|A | L₁₀\|A | L₂₀\|A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0.001 | 0.0056 | 0.0048 | 0.0045 | 0.0052 | 0.0071 | 0.6802 | 0.0000 | 0.0001 | 0.0009 | 0.0026 | 0.0057 |
| 4 | 0.01 | 0.0345 | 0.0267 | 0.0219 | 0.0212 | 0.0185 | 0.6763 | 0.0000 | 0.0011 | 0.0073 | 0.0146 | 0.0177 |
| 30 | 0.001 | 1.1828 | 1.7251 | 1.9630 | 1.7647 | 1.4404 | 0.0000 | – | – | – | – | – |
| 30 | 0.01 | 1.3603 | 2.1319 | 2.0415 | 0.8756 | 0.1651 | 0.0000 | – | – | – | – | – |
| 33 | 0.001 | 0.6718 | 0.0319 | 0.6392 | 0.0343 | 0.0427 | 0.0000 | – | – | – | – | – |
| 33 | 0.01 | 0.6938 | 0.1823 | 0.4817 | 0.1085 | 0.0619 | 0.0000 | – | – | – | – | – |
| 37 | 0.001 | 0.6042 | 0.1846 | 0.6513 | 0.1613 | 0.1427 | 0.0000 | – | – | – | – | – |
| 37 | 0.01 | 0.8983 | 0.8291 | 0.9035 | 0.3419 | 0.1238 | 0.0000 | – | – | – | – | – |
| 73 | 0.001 | 0.7676 | 0.7494 | 0.9208 | 0.7104 | 0.6272 | 0.1800 | 0.0000 | 0.0029 | 0.0067 | 0.0122 | 0.0211 |
| 73 | 0.01 | 1.0337 | 1.1498 | 0.9637 | 0.4976 | 0.2242 | 0.1425 | 0.0000 | 0.0224 | 0.0379 | 0.0379 | 0.0348 |
| 90 | 0.001 | 1.9772 | 3.8942 | 1.9457 | 3.4249 | 3.0120 | 0.0000 | – | – | – | – | – |
| 90 | 0.01 | 1.8384 | 3.2883 | 1.4741 | 1.2844 | 0.4669 | 0.0000 | – | – | – | – | – |
| 108 | 0.001 | 0.2591 | 0.0201 | 0.2459 | 0.0241 | 0.0325 | 0.4717 | 0.0000 | 0.0013 | 0.0036 | 0.0084 | 0.0167 |
| 108 | 0.01 | 0.3058 | 0.1094 | 0.2229 | 0.0931 | 0.0804 | 0.4620 | 0.0000 | 0.0103 | 0.0204 | 0.0351 | 0.0404 |
| 110 | 0.001 | 0.9907 | 1.6310 | 1.8811 | 1.9350 | 1.5359 | 0.0000 | – | – | – | – | – |
| 110 | 0.01 | 0.9789 | 1.5830 | 1.5602 | 0.7535 | 0.1679 | 0.0000 | – | – | – | – | – |
| 128 | 0.001 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 128 | 0.01 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9998 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 184 | 0.001 | 0.5786 | 1.1220 | 2.0984 | 0.0342 | 0.0398 | 0.0000 | – | – | – | – | – |
| 184 | 0.01 | 0.5973 | 1.0351 | 1.4691 | 0.1263 | 0.0938 | 0.0000 | – | – | – | – | – |

Source: `noise_multistep.csv` (`noise_detail.py`, `noise_info.multistep_leak`).

## 6. Part 5 (optional): Local transfer entropy

**Table 8.** Mean local active information storage (AIS) and transfer entropy (TE, sum of left and right source). Ring with 2000 cells, history length 8, statistics from t = 100. Walls are marked at time 100 by shortest wall words.

| Rule | ε | Cells | Count | Mean AIS [bit] | Mean TE left+right [bit] | Mean \|TE\| | Share TE = 0 |
|---|---|---|---|---|---|---|---|
| 73 | 0 | wall | 993 | 1.002 | 0.004 | 0.015 | 0.540 |
| 73 | 0 | interior | 1007 | 0.727 | 0.117 | 0.148 | 0.299 |
| 73 | 0 | all | 2000 | 0.864 | 0.061 | 0.082 | 0.419 |
| 108 | 0 | wall | 1332 | 0.528 | 0.000 | 0.000 | 1.000 |
| 108 | 0 | interior | 668 | 1.609 | 0.000 | 0.000 | 1.000 |
| 108 | 0 | all | 2000 | 0.889 | 0.000 | 0.000 | 1.000 |
| 110 | 0 | interior | 2000 | 0.754 | 0.225 | 0.235 | 0.262 |
| 110 | 0 | all | 2000 | 0.754 | 0.225 | 0.235 | 0.262 |
| 37 | 0 | interior | 2000 | 0.959 | 0.000 | 0.000 | 1.000 |
| 37 | 0 | all | 2000 | 0.959 | 0.000 | 0.000 | 1.000 |
| 73 | 0.01 | wall | 1013 | 0.573 | 0.164 | 0.266 | 0.000 |
| 73 | 0.01 | interior | 987 | 0.558 | 0.172 | 0.277 | 0.000 |
| 73 | 0.01 | all | 2000 | 0.566 | 0.168 | 0.271 | 0.000 |
| 108 | 0.01 | wall | 1306 | 0.710 | 0.034 | 0.070 | 0.001 |
| 108 | 0.01 | interior | 694 | 0.801 | 0.037 | 0.075 | 0.001 |
| 108 | 0.01 | all | 2000 | 0.742 | 0.035 | 0.072 | 0.001 |
| 110 | 0.01 | interior | 2000 | 0.220 | 0.648 | 0.776 | 0.000 |
| 110 | 0.01 | all | 2000 | 0.220 | 0.648 | 0.776 | 0.000 |
| 37 | 0.01 | interior | 2000 | 0.487 | 0.215 | 0.316 | 0.000 |
| 37 | 0.01 | all | 2000 | 0.487 | 0.215 | 0.316 | 0.000 |

Source: `local_info.csv` (`local_info.py`).

**Findings:**
- Without noise, the walls of rule 73 appear as places with almost no transfer: mean TE 0.004 bit, exactly 0 at 54% of the points. In the interior of the compartments, by contrast, information flows (0.117 bit), namely between cells of the same compartment.
- For rule 108 and, on this ring, for rule 37, everything is periodic with period ≤ 2 < 8 after t = 100. The TE is then 0 everywhere, and the storage carries everything.
- Rule 110 has transfer everywhere (0.225 bit).
- With ε = 0.01 the difference between wall and interior blurs in the pooled estimates, because noise destroys the walls marked at time 100 and new ones form. This part is only rough.

## 7. Answers to the questions

**Does the guiding idea hold?** Largely yes, point by point:
1. *Sealed for every environment only for trivial rules.* Correct: a block is sealed for every environment if its edge cells do not depend on the outside, that is, if f depends only on the middle. These are the classes 0, 51 and 204. Exactly these are already entirely wall at time 0 (Table 2).
2. *Sealing arises state-dependently through walls.* Correct for 39 classes. Walls also form over time; the wall share grows from t = 0 to t0 (Table 2).
3. *Between two walls lies a compartment whose future is independent of the outside.* Confirmed on 6538 compartments, without deviation. Strictly speaking, the independence holds from the space outside the *wall words*; the wall words themselves reach one to three cells beyond the wall column.
4. *A finite sealed compartment is eventually periodic, hence deaf.* Correct. All measured compartments are periodic, except for 4 compartments of rule 73 whose period was not resolved here (after verification, one has period 594, Correction 2); as finite systems they too are periodic.
5. *Kůrka: wall exactly for almost equicontinuity.* Confirmed against the published classification for all 88 classes up to word length 20 (rule 37 after Correction 1).
6. *Boundary criterion.* For all 88 classes the following holds up to word length 20: splitting into sealed parts exactly when there are walls. Without walls no word up to length 20 is sealed, and every column can be changed from outside. Rule 37 was open here; after verification it has no wall up to length 20 (Correction 1).

**Are there rules with sealed compartments and nontrivial inner dynamics, that is, "perspectives with self-dependence"?** Yes, in 9 classes (1, 5, 28, 29, 33, 73, 94, 108, 156). Mostly this is mere blinking with period 2, a self-dependence that only inverts its own state. Only rule 73 is rich: in this sample compartments up to 49 cells and periods up to 396, with other seeds up to 85 cells and periods up to 582,980 (Correction 2). A compartment of 20 cells has 4894 different attractors and permanently carries about 10.5 bit of its initial state. This is a perspective in the sense of the draft: its future depends only on itself (clause 2 fully satisfied), and the world collapses for it into a partition (clause 3), but it receives nothing anymore (deaf). Clause 1, Effect from outside, is empty for it.

**Does e change smoothly with ε, or is there a sharp transition?** Smoothly. On n ≤ 12 the chain is analytic in ε, and the curves do not become steeper from n = 8 to 12. This decides nothing for the infinite system.

**What distinguishes rules with walls?**
- (i) There is a condition of positive probability, walls at the block edges, under which the leak is exactly zero (Table 4, column P(A)).
- (ii) Without this condition, the leak for freezing wall rules falls to 0 with ε. For wall-free rules it stays large (median 0.68 bit at ε = 0.001).
- (iii) e is higher on average, but e alone does not separate, because it mainly measures the surface.
- (iv) The compartments are deaf. What self-dependence they have is memory of their initial state (rule 73), not receiving.

## 8. Limitations

- **Word lengths.**
  - Three-valued: all words up to length 16 for all 256 rules, plus length 20 for the 49 classes without a wall.
  - Exact enumeration: words up to length 6, horizon T = 8.
  - Exact refutation: up to length 20.

  "No wall" is therefore proved only up to length 20. For longer words the result rests on the literature; for permutive rules it is clear anyway.
- **Rule 37** remained open in this report. The verification decided it: no wall up to length 20, and a traveling wave penetrates every homogeneous region (Correction 1). This report's evidence for a wall from length 9 on was due to too few random extensions.
- **Noise.** n ≤ 12 is small. The stationary distribution is dominated by a few attractors, and walls plus compartment (for rule 73 already 4 + s cells) barely fit on the ring. Statements about the limit of large systems are not possible. The one-step measure with one step of memory cannot separate fixed periodic edge information from inflow; the multistep measure shows the parity but does not resolve it.
- **Compartments.** The walls are marked at time t0 by shortest wall words; the choice shifts the compartment sizes (variant "words ≤ 6" in Table 2). Periods are resolved up to 1000.
- **Local measures.** Plug-in estimate, history length 8, homogeneous (pooled) statistics; only rough under noise.
- **Figures:** I produced none; all results are in tables and CSV files.

## 9. References

- Schüle, M., & Stoop, R. (2012). A full computation-relevant topological dynamics classification of elementary cellular automata. *Chaos*, 22(4), 043143. https://doi.org/10.1063/1.4771662 (read: arXiv:1107.2080v8).
- Kůrka, P. (1997). Languages, equicontinuity and attractors in cellular automata. *Ergodic Theory and Dynamical Systems*, 17(2), 417–433. https://doi.org/10.1017/S014338579706985X (not read myself; statements according to Schüle & Stoop and Kůrka's survey text).
- Cattaneo, G., Finelli, M., & Margara, L. (2000). Investigating topological chaos by elementary cellular automata dynamics. *Theoretical Computer Science*, 244(1–2), 219–241 (not read; cited from Schüle & Stoop).
- Lizier, J. T., Prokopenko, M., & Zomaya, A. Y. (2008). Local information transfer as a spatiotemporal filter for complex systems. *Physical Review E*, 77, 026110. https://doi.org/10.1103/PhysRevE.77.026110
- Lizier, J. T., Prokopenko, M., & Zomaya, A. Y. (2012). Local measures of information storage in complex distributed computation. *Information Sciences*, 208, 39–54. https://doi.org/10.1016/j.ins.2012.04.016

## 10. Files

Scripts in `code/`:
- `walls.c`: three-valued search, exact prover, refutation, ring compartments
- `setsim.c`, `halfset.c`, `penetrate.c`: proof attempts and penetration depth
- `markov.c`: stationary distribution
- `noise_info.py`, `noise_table.py`, `noise_detail.py`: noise
- `abteile.py`: compartments
- `eqcheck.py`: K1/K2, permutivity
- `rule37_evidence.py`: rule 37
- `local_info.py`: local measures
- `rule73_cycles.py`: attractors of the compartments of rule 73
- `sofic_front.py`: language approach, failed
- `make_tables.py`: class tables `klassen_88.csv`, `rauschen_88_n12.csv`
- `make_report.py`: the German original of this report
- `pipeline.py`: all calls with the parameters used (rerun possible step by step; not recomputed as a whole)

Results in this folder:
- `klassen_88.csv`
- `search_L16_all256.csv`
- `prove_m6_T8_reps.csv`, `prove_m6_T8_reps_summary.csv`
- `minimal_words_completeness.csv`
- `refute_minimality.csv`
- `refute_L16_nowall.csv`, `refute_L20_nowall.csv`
- `search3v_L20_nowall.csv`
- `eq_check.csv`
- `rule37_*.csv`
- `abteile_*.csv`
- `rule73_compartment_cycles.csv`
- `noise_table_n10.csv`, `noise_table_n12.csv`, `rauschen_88_n12.csv`
- `noise_detail_grid.csv`, `noise_multistep.csv`
- `local_info.csv`
- `walltables/`: wall-word tables for the ring
- `pi_cache/`: stationary distributions with residuals (not included in this repository)
