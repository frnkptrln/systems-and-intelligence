/-!
# Mutual images: definitions and statements for simultaneous parts

This file contains only definitions and statements (as `Prop`-valued definitions), no proofs. The proofs are in
the other files of this folder; `AxiomCheck.lean` checks that every statement has a proof of exactly this type.

Sources: the note `theory/identity/mutual-images.md` ("note") and its proof appendix
`lab/experiments/mutual_images/proofs/proofs.md` ("proofs"). Theorem numbers are those of the proofs. Every
statement quotes the sentence of the note that it stands for, or names the place in the proofs.

What is formalized is most of the part of the theory that depends only on which transitions are possible; the
README of this folder lists the rest. The note has a finite irreducible Markov chain with kernel `K`; here the
world is a finite nonempty set of states with an irreducible relation `step`, and `step x z` stands for
`K(x, z) > 0`. Every irreducible kernel gives such a relation, and every such relation comes from an irreducible
kernel (for instance the uniform distribution on the possible next states). There are no probabilities, no
entropies and no stationary distribution in this file.

Integers "modulo `P`" are written as integers together with the condition `(P : Int) ∣ a - b`, that is,
`a ≡ b (mod P)`.
-/

namespace MutualImages

open Function

universe u v

/-! ## 1. The world -/

section World

variable {Ω : Type u} (step : Ω → Ω → Prop)

/-- `Path step n x z`: the world can go from `x` to `z` in exactly `n` steps, `Kⁿ(x, z) > 0`. -/
def Path : Nat → Ω → Ω → Prop
  | 0, x, z => x = z
  | n + 1, x, z => ∃ y, step x y ∧ Path n y z

/-- A world: finitely many states, at least one, and between any two states a path of at least one step.
For `x = z` this asks for a way back to `x`. A world with a single state therefore has the transition from this
state to itself, as under a stochastic kernel, whose rows sum to 1. -/
structure IsWorld : Prop where
  nonempty : Nonempty Ω
  finite : ∃ l : List Ω, ∀ x, x ∈ l
  irreducible : ∀ x z, ∃ n, 1 ≤ n ∧ Path step n x z

/-- A run of the world: a state `X t` for every time `t ∈ ℤ`, with a possible transition at every step. Runs take
the place of the stationary process `(X_t)`, `t ∈ ℤ`, of the proofs. -/
def Run (X : Int → Ω) : Prop :=
  ∀ t, step (X t) (X (t + 1))

/-- `Lag step k x z`, for an integer `k`: the world can be in `x` at some time `t` and in `z` at the time `t + k`.
For `k ≥ 0` a path of `k` steps leads from `x` to `z`; for `k ≤ 0` a path of `-k` steps leads from `z` to `x`.
(For `k = 0` both say `x = z`.) `lag_iff_run` in `Runs.lean` shows that this is what the words say. -/
def Lag (k : Int) (x z : Ω) : Prop :=
  (∃ n : Nat, k = n ∧ Path step n x z) ∨ (∃ n : Nat, k = -n ∧ Path step n z x)

/-- `d` is the period of the world: the greatest common divisor of the lengths of all closed paths. -/
def IsPeriod (d : Nat) : Prop :=
  (∀ x n, Path step n x x → d ∣ n) ∧ ∀ e, (∀ x n, Path step n x x → e ∣ n) → e ∣ d

/-- Note: "A clock grows by one at every step, modulo its length." Here `C x` is an integer that is read modulo
the length `P`; every value modulo `P` occurs (proofs, Lemma 1.3: "a surjective map C: Ω → ℤ_P with
C(z) = C(x) + 1 whenever K(x,z) > 0"). -/
structure IsClock (P : Nat) (C : Ω → Int) : Prop where
  pos : 1 ≤ P
  onto : ∀ c : Int, ∃ x, (P : Int) ∣ C x - c
  tick : ∀ x z, step x z → (P : Int) ∣ C z - (C x + 1)

/-- The phase: a clock whose length is the period of the world. `Lemma_1_3` says that it exists. -/
def IsPhase (d : Nat) (D : Ω → Int) : Prop :=
  IsPeriod step d ∧ IsClock step d D

/-- The world is a deterministic cycle through `P` states: the states can be listed as `e 0, e 1, …, e (P - 1)`
(continued to all integers with `e i = e j` iff `i ≡ j (mod P)`), and the only possible step from `e i` is the
one to `e (i + 1)`. -/
def IsCycle (P : Nat) : Prop :=
  1 ≤ P ∧ ∃ e : Int → Ω, (∀ x, ∃ i, e i = x) ∧ (∀ i j, e i = e j ↔ (P : Int) ∣ i - j) ∧
    ∀ i z, step (e i) z ↔ z = e (i + 1)

end World

/-! ## 2. Parts and images -/

section Parts

variable {Ω S S₁ S₂ : Type u}

/-- The type `α` has exactly `n` elements: a list of length `n` without repetition contains all of them. -/
def Size (α : Type u) (n : Nat) : Prop :=
  ∃ l : List α, l.Nodup ∧ l.length = n ∧ ∀ a, a ∈ l

/-- A bijection. -/
def Bijective {α : Type u} {β : Type v} (f : α → β) : Prop :=
  Injective f ∧ Surjective f

/-- A (simultaneous) part, note: "a function of the world state with at least two values". As in the proofs
(1.1), the part is the map `σ : Ω → S` onto the set `S` of its states, and `Y_t = σ (X_t)`. -/
structure IsPart (σ : Ω → S) : Prop where
  onto : ∀ s, ∃ x, σ x = s
  two : ∃ x y, σ x ≠ σ y

/-- A world with two parts. (The two may be the same part.) -/
structure TwoParts (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) : Prop where
  world : IsWorld step
  part₁ : IsPart σ₁
  part₂ : IsPart σ₂

/-- Part 1 holds part 2 at offset `k`, and `f` is the function that reads part 2 off part 1:
`Y²_t = f (Y¹_{t+k})`. This is the condition of Lemma 1.1 of the proofs: `σ₂ x = f (σ₁ z)` for all `x`, `z` such
that the world can be in `x` at a time `t` and in `z` at the time `t + k`. All integers `k` are allowed: `k ≥ 1`
is an earlier state of part 2, `k ≤ -1` a later one. -/
def HoldsBy (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) (k : Int) (f : S₁ → S₂) : Prop :=
  ∀ x z, Lag step k x z → σ₂ x = f (σ₁ z)

/-- Note: "part 1 holds part 2 at offset `k`". -/
def Holds (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) (k : Int) : Prop :=
  ∃ f, HoldsBy step σ₁ σ₂ k f

/-- `IsCoarsening σ₂ σ₁`: part 2 is a coarsening of part 1. Note: "the state of one follows from that of the other
at the same time". -/
def IsCoarsening (σ₂ : Ω → S₂) (σ₁ : Ω → S₁) : Prop :=
  ∀ x y, σ₁ x = σ₁ y → σ₂ x = σ₂ y

/-- The two parts divide the world states in the same way: they are "one part under two names". -/
def SameDivision (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) : Prop :=
  ∀ x y, σ₁ x = σ₁ y ↔ σ₂ x = σ₂ y

/-- Note: "Two parts are free if every combination of their states occurs." -/
def Free (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) : Prop :=
  ∀ a b, ∃ x, σ₁ x = a ∧ σ₂ x = b

/-- A closed world: the two parts are the whole world. Every combination of their states occurs, and it fixes the
world state. -/
def Closed (σ₁ : Ω → S₁) (σ₂ : Ω → S₂) : Prop :=
  Free σ₁ σ₂ ∧ ∀ x y, σ₁ x = σ₁ y → σ₂ x = σ₂ y → x = y

/-- A part is sealed, as far as this depends on the possible transitions: which states the part can take next
depends only on its present state. The note's "sealed" asks for this of the probabilities of the part's future,
not only of what is possible. So sealed in the sense of the note implies `Sealed`, and a part that is not
`Sealed` is open in the sense of the note. -/
def Sealed (step : Ω → Ω → Prop) (σ : Ω → S) : Prop :=
  ∀ x y z, σ x = σ y → step x z → ∃ w, step y w ∧ σ w = σ z

/-- `p` is the smallest number of steps, at least one, after which the state of the part is a function of its
present state (proofs, 2.5(b): "the smallest j ≥ 1 for which Y^1_{t+j} is a function of Y^1_t"). That `Y_{t+j}`
is a function of `Y_t` is the same as: the part holds itself at the offset `-j`. -/
def IsSelfLag (step : Ω → Ω → Prop) (σ : Ω → S) (p : Nat) : Prop :=
  1 ≤ p ∧ Holds step σ σ (-(p : Int)) ∧ ∀ j : Nat, 1 ≤ j → Holds step σ σ (-(j : Int)) → p ≤ j

/-- A sequence with period `P`: `u (c + P) = u c` for all integers `c`. A reading of a clock `C` of length `P` is
`x ↦ u (C x)` with such a sequence. -/
def Periodic (P : Nat) (u : Int → S) : Prop :=
  ∀ c, u (c + P) = u c

/-- Note: "A part carries news if its past path does not fix its next state." Here: two runs in which the part goes
through the same states up to the time 0 can differ in its state at the time 1. In the proofs (Definition 7) a
part carries news if its process has a positive entropy rate. The two agree, because each fails exactly for the
functions of the phase: Lemma 1.4 of the proofs, and `Lemma_1_4` here. -/
def CarriesNews (step : Ω → Ω → Prop) (σ : Ω → S) : Prop :=
  ∃ X Y, Run step X ∧ Run step Y ∧ (∀ s, s ≤ 0 → σ (X s) = σ (Y s)) ∧ σ (X 1) ≠ σ (Y 1)

end Parts

/-! ## 3. Statements: one direction -/

/-- Check of the definition of `HoldsBy` against the note ("Y²ₜ is a function of Y¹ₜ₊ₖ"): it says that
`Y²_t = f (Y¹_{t+k})` in every run at every time. -/
def HoldsBy_iff_runs : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ (k : Int) (f : S₁ → S₂),
      HoldsBy step σ₁ σ₂ k f ↔ ∀ X, Run step X → ∀ t, σ₂ (X t) = f (σ₁ (X (t + k)))

/-- Note, Theorem 3.1: "Part 1 holds part 2 at offset 0 if and only if part 2 is a coarsening of part 1. Two
parts that hold each other at the same time are one part under two names; free parts never do." -/
def Theorem_3_1 : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    (Holds step σ₁ σ₂ 0 ↔ IsCoarsening σ₂ σ₁) ∧
    (Holds step σ₁ σ₂ 0 ∧ Holds step σ₂ σ₁ 0 ↔ SameDivision σ₁ σ₂) ∧
    (Free σ₁ σ₂ → ¬ Holds step σ₁ σ₂ 0 ∧ ¬ Holds step σ₂ σ₁ 0)

/-- Note, Theorem 2.1: "Part 1 holds part 2 at offset `k ≥ 1` if and only if no state of part 1 can be reached in
`k` steps from world states in which part 2 differs."
Stated for every integer `k`. For `k ≥ 1`, `Lag step k x z` is a path of `k` steps from `x` to `z`. -/
def Theorem_2_1_a : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ k : Int, Holds step σ₁ σ₂ k ↔
      ∀ x x' z z', Lag step k x z → Lag step k x' z' → σ₁ z = σ₁ z' → σ₂ x = σ₂ x'

/-- Proofs, 2.1(b), without the entropies: if part 1 holds part 2, the function `f` that reads part 2 off part 1
is onto, so part 2 has at most as many states as part 1. For every integer `k`. -/
def Theorem_2_1_b : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ (k : Int) (f : S₁ → S₂), HoldsBy step σ₁ σ₂ k f →
      Surjective f ∧ ∀ q₁ q₂, Size S₁ q₁ → Size S₂ q₂ → q₂ ≤ q₁

/-- Note, under Theorem 2.1: "At an offset `k ≥ 1`, a sealed part holds at most its own coarsenings." -/
def Theorem_2_1_c : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    Sealed step σ₁ → ∀ k : Int, 1 ≤ k → Holds step σ₁ σ₂ k → IsCoarsening σ₂ σ₁

/-- Note, under Theorem 2.1, for a strictly positive kernel ("every state can be reached from every state in one
step"): "No part then holds any part at an offset `k ≠ 0`, not even itself (2.1(e))."
(`σ₁` and `σ₂` may be the same part.) -/
def Theorem_2_1_e : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    (∀ x z, step x z) → ∀ k : Int, k ≠ 0 → ¬ Holds step σ₁ σ₂ k

/-! ## 4. Statements: two parts that hold each other -/

/-- Note, "Clock": "The longest is the phase; its length is the period of the world, and every clock is a function
of it (Lemma 1.3)."
Here: the world has a period `d` and a phase `D`; the length `P` of every clock `C` divides `d`, and
`C = D + c₀ (mod P)` for a constant `c₀`. -/
def Lemma_1_3 : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop), IsWorld step →
    ∃ (d : Nat) (D : Ω → Int), IsPhase step d D ∧
      ∀ (P : Nat) (C : Ω → Int), IsClock step P C →
        P ∣ d ∧ ∃ c₀ : Int, ∀ x, (P : Int) ∣ C x - (D x + c₀)

/-- Note: a part carries no news "exactly when it is a function of the phase (Lemma 1.4)". Proofs, Lemma 1.4: "In
an aperiodic world every part carries news".
Here with `CarriesNews`, not with the entropy rate. "A function of the phase `D`" is `σ x = u (D x)` with a
sequence `u` whose period is the length `d` of the phase. -/
def Lemma_1_4 : Prop :=
  ∀ (Ω S : Type u) (step : Ω → Ω → Prop) (σ : Ω → S), IsWorld step → IsPart σ →
    (∀ (d : Nat) (D : Ω → Int), IsPhase step d D →
      (¬ CarriesNews step σ ↔ ∃ u : Int → S, Periodic d u ∧ ∀ x, σ x = u (D x))) ∧
    (IsPeriod step 1 → CarriesNews step σ)

/-- Note, Theorem 2.3: "Two parts that hold each other have the same number of states, and each is a renamed copy
of the other, shifted in time."
Here: the functions `f`, `g` with `Y²_t = f (Y¹_{t+k})` and `Y¹_t = g (Y²_{t+l})` are bijections. For all integers
`k`, `l`; the round trip `k + l` may be zero. -/
def Theorem_2_3_a : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ (k l : Int) (f : S₁ → S₂) (g : S₂ → S₁), HoldsBy step σ₁ σ₂ k f → HoldsBy step σ₂ σ₁ l g →
      Bijective f ∧ Bijective g ∧ ∃ q, Size S₁ q ∧ Size S₂ q

/-- Note, Theorem 2.3, for "a round trip that is not zero": "Both read one clock. They are functions of the phase,
their joint process is periodic, and neither carries news." And: "The world may still generate randomness, but only
among states of the same phase, which neither part distinguishes".
Here, for all integers `k`, `l` with `k + l ≠ 0` and for the phase `D` of the world, of length `d`:
* there are sequences `u₁`, `u₂` of period `d` with `Y¹_t = u₁ (D (X_t))` and `Y²_t = u₂ (D (X_t))`, and
  `u₂ (c) = f (u₁ (c + k))`: part 2 shows what part 1 shows `k` steps later, renamed by `f`;
* in every run both parts repeat after `d` steps;
* two possible next states `z`, `w` of a state `x` have the same phase, and neither part distinguishes them;
* neither part carries news. -/
def Theorem_2_3_d : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ (k l : Int) (f : S₁ → S₂), HoldsBy step σ₁ σ₂ k f → Holds step σ₂ σ₁ l → k + l ≠ 0 →
      (∀ (d : Nat) (D : Ω → Int), IsPhase step d D →
        (∃ (u₁ : Int → S₁) (u₂ : Int → S₂), Periodic d u₁ ∧ Periodic d u₂ ∧
          (∀ x, σ₁ x = u₁ (D x)) ∧ (∀ x, σ₂ x = u₂ (D x)) ∧ ∀ c, u₂ c = f (u₁ (c + k))) ∧
        (∀ X, Run step X → ∀ t, σ₁ (X (t + d)) = σ₁ (X t) ∧ σ₂ (X (t + d)) = σ₂ (X t)) ∧
        ∀ x z w, step x z → step x w → (d : Int) ∣ D z - D w ∧ σ₁ z = σ₁ w ∧ σ₂ z = σ₂ w) ∧
      ¬ CarriesNews step σ₁ ∧ ¬ CarriesNews step σ₂

/-- Note, Theorem 2.3: "In an aperiodic world this does not occur." With period 1, no two parts (each has at least
two values) hold each other with a round trip `k + l ≠ 0`. -/
def Theorem_2_3_e : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    IsPeriod step 1 → ∀ k l : Int, k + l ≠ 0 → ¬ (Holds step σ₁ σ₂ k ∧ Holds step σ₂ σ₁ l)

/-- Note, Theorem 2.3, for a round trip that is not zero: "If the two divide the world states differently, both
are open." (`¬ Sealed` implies the note's "open", see `Sealed`.) -/
def Theorem_2_3_f : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ k l : Int, Holds step σ₁ σ₂ k → Holds step σ₂ σ₁ l → k + l ≠ 0 →
      ¬ SameDivision σ₁ σ₂ → ¬ Sealed step σ₁ ∧ ¬ Sealed step σ₂

/-- Proofs, 2.3(g), the converse of (a) and (d): two parts that read one clock `C` of length `P` as
`Y¹ = u₁ (C)` and `Y² = u₂ (C)` with `u₂ (c) = f (u₁ (c + k))` and a bijection `f` hold each other at the offsets
`(k, l)` for every `l` for which `u₁ (c + k + l)` is a function of `u₁ (c)`; in particular for every
`l ≡ -k (mod P)`. -/
def Theorem_2_3_g : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    ∀ (P : Nat) (C : Ω → Int) (u₁ : Int → S₁) (f : S₁ → S₂) (k : Int),
      IsClock step P C → Periodic P u₁ → Bijective f →
      (∀ x, σ₁ x = u₁ (C x)) → (∀ x, σ₂ x = f (u₁ (C x + k))) →
        Holds step σ₁ σ₂ k ∧
        (∀ l : Int, (∃ φ : S₁ → S₁, ∀ c, u₁ (c + k + l) = φ (u₁ c)) → Holds step σ₂ σ₁ l) ∧
        (∀ l : Int, (P : Int) ∣ k + l → Holds step σ₂ σ₁ l)

/-! ## 5. Statements: free parts and closed worlds -/

/-- Note, Theorem 2.4: "Free parts that hold each other at the offsets (1, 1) are two bits in the twisted swap
`(a, b) → (b, ¬a)` or in its mirror image".
Here: the states of each part can be named by the two truth values, and under every such naming `e₁`, `e₂` either
every step of the world is `(a, b) → (b, ¬a)` or every step is `(a, b) → (¬b, a)`. -/
def Theorem_2_4 : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    Free σ₁ σ₂ → Holds step σ₁ σ₂ 1 → Holds step σ₂ σ₁ 1 →
      (∃ (e₁ : S₁ → Bool) (e₂ : S₂ → Bool), Bijective e₁ ∧ Bijective e₂) ∧
      ∀ (e₁ : S₁ → Bool) (e₂ : S₂ → Bool), Bijective e₁ → Bijective e₂ →
        (∀ x z, step x z → e₁ (σ₁ z) = e₂ (σ₂ x) ∧ e₂ (σ₂ z) = !e₁ (σ₁ x)) ∨
        (∀ x z, step x z → e₁ (σ₁ z) = !e₂ (σ₂ x) ∧ e₂ (σ₂ z) = e₁ (σ₁ x))

/-- Note, Theorem 2.5: "A closed world whose two parts hold each other with a round trip that is not zero is a
deterministic cycle through all `q²` states". (`q` is the number of states of each part.) -/
def Theorem_2_5_a : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    Closed σ₁ σ₂ → ∀ k l : Int, Holds step σ₁ σ₂ k → Holds step σ₂ σ₁ l → k + l ≠ 0 →
      ∃ q, Size S₁ q ∧ Size S₂ q ∧ IsCycle step (q * q)

/-- Note, Theorems 2.5 and 2.6: "If two free parts with `q` states each hold each other, a positive round trip
takes at least `q` steps, whatever the rest of the world does".
Here for every round trip `k + l ≠ 0`, also a negative one: `|k + l| ≥ q`. As in the proofs, 2.6(a): the smallest
self-determining lag `p` of part 1 divides `k + l`, and `p ≥ q`. -/
def Theorem_2_6_a : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    Free σ₁ σ₂ → ∀ (k l : Int) (q : Nat), Holds step σ₁ σ₂ k → Holds step σ₂ σ₁ l → k + l ≠ 0 → Size S₁ q →
      q ≤ (k + l).natAbs ∧ ∃ p, IsSelfLag step σ₁ p ∧ (p : Int) ∣ k + l ∧ q ≤ p

/-- Note, Theorems 2.5 and 2.6: exactly `q` steps occur "for no odd `q`".
Here, as in the proofs, 2.6(b): if the round trip takes exactly `q` steps, or only `p = q`, then `q` is even,
`q = 2h`, and both offsets are `h` modulo `q`. -/
def Theorem_2_6_b : Prop :=
  ∀ (Ω S₁ S₂ : Type u) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ →
    Free σ₁ σ₂ → ∀ (k l : Int) (q : Nat), Holds step σ₁ σ₂ k → Holds step σ₂ σ₁ l → k + l ≠ 0 → Size S₁ q →
      ((k + l).natAbs = q ∨ IsSelfLag step σ₁ q) →
        ∃ h : Nat, q = 2 * h ∧ (q : Int) ∣ k - h ∧ (q : Int) ∣ l - h

/-- Note, Theorems 2.5 and 2.6: "exactly `q` steps occur for every even `q`".
Here, as in the proofs, 2.5(c): for every `h ≥ 1` there is a closed world whose two parts have `q = 2h` states
each and hold each other at the offsets `(h, h)`, so that the round trip takes `q` steps. -/
def Theorem_2_5_c : Prop :=
  ∀ h : Nat, 1 ≤ h →
    ∃ (Ω S₁ S₂ : Type) (step : Ω → Ω → Prop) (σ₁ : Ω → S₁) (σ₂ : Ω → S₂), TwoParts step σ₁ σ₂ ∧
      Closed σ₁ σ₂ ∧ Size S₁ (2 * h) ∧ Size S₂ (2 * h) ∧ Holds step σ₁ σ₂ h ∧ Holds step σ₂ σ₁ h

/-! ## 6. Statements: more than two parts -/

section NParts

variable {Ω : Type u} {N : Nat} {S : Fin N → Type u}

/-- The hypotheses of Theorem 7.1: `N` parts of a world such that for `i ≠ j` part `i` holds part `j` at the offset
`k i j`, and at least one round trip `k i j + k j i` is not zero. -/
structure AllHoldEachOther (step : Ω → Ω → Prop) (σ : (i : Fin N) → Ω → S i) (k : Fin N → Fin N → Int) :
    Prop where
  world : IsWorld step
  part : ∀ i, IsPart (σ i)
  holds : ∀ i j, i ≠ j → Holds step (σ i) (σ j) (k i j)
  roundTrip : ∃ i j, i ≠ j ∧ k i j + k j i ≠ 0

/-- Note: "the world consists of the `N` parts alone". Every combination of their states occurs, and it fixes the
world state. -/
def ClosedAll (σ : (i : Fin N) → Ω → S i) : Prop :=
  (∀ a : (i : Fin N) → S i, ∃ x, ∀ i, σ i x = a i) ∧ ∀ x y, (∀ i, σ i x = σ i y) → x = y

end NParts

/-- Note, Theorem 7.1: "If `N` parts all hold each other, with at least one round trip that is not zero, they read
one periodic sequence at `N` positions; the offset at which one part holds another is the difference of their
positions, up to multiples of the smallest positive round trip".
Here: with the phase `D` of the world and any part `i₀` as the reference, there are a sequence `s` of period `d`,
positions `θ j` and bijections `r j` (new names for the states) with `Y^j_t = r j (s (D (X_t) + θ j))` for every
part `j`; `θ i₀ = 0`, and `θ j = k i₀ j` for the other parts. As in the proofs, 7.1(b): all parts have the same
smallest self-determining lag `p`, and part `i` holds part `j` exactly at the offsets `n ≡ θ j - θ i (mod p)`. So
the round trips of two parts are the multiples of `p`. -/
def Theorem_7_1 : Prop :=
  ∀ (N : Nat) (Ω : Type u) (S : Fin N → Type u) (step : Ω → Ω → Prop) (σ : (i : Fin N) → Ω → S i)
    (k : Fin N → Fin N → Int), AllHoldEachOther step σ k →
    ∀ (d : Nat) (D : Ω → Int), IsPhase step d D → ∀ i₀ : Fin N,
      ∃ (s : Int → S i₀) (θ : Fin N → Int) (r : (j : Fin N) → S i₀ → S j) (p : Nat),
        Periodic d s ∧ (∀ j, Bijective (r j)) ∧ (∀ j x, σ j x = r j (s (D x + θ j))) ∧
        θ i₀ = 0 ∧ (∀ j, j ≠ i₀ → θ j = k i₀ j) ∧
        (∀ j, IsSelfLag step (σ j) p) ∧
        ∀ i j n, Holds step (σ i) (σ j) n ↔ (p : Int) ∣ n - (θ j - θ i)

/-- Note, Theorem 7.3: "If the world consists of the `N` parts alone, every positive round trip takes at least
`q^(N-1)` steps". Here for every round trip that is not zero, also a negative one. As in the proofs, 7.3 and, for
two parts, 2.5(b): all parts have the same number `q` of states, the world is a deterministic cycle through all
`q^N` states, and the smallest self-determining lag of each part is at least `q^(N-1)` and divides `q^N`. -/
def Theorem_7_3 : Prop :=
  ∀ (N : Nat) (Ω : Type u) (S : Fin N → Type u) (step : Ω → Ω → Prop) (σ : (i : Fin N) → Ω → S i)
    (k : Fin N → Fin N → Int), AllHoldEachOther step σ k → ClosedAll σ →
    ∃ q, (∀ i, Size (S i) q) ∧ IsCycle step (q ^ N) ∧
      (∀ i j, i ≠ j → k i j + k j i ≠ 0 → q ^ (N - 1) ≤ (k i j + k j i).natAbs) ∧
      ∀ i p, IsSelfLag step (σ i) p → q ^ (N - 1) ≤ p ∧ p ∣ q ^ N

/-- Note, on the bound `q^(N-1)` of 7.3: for `N ≥ 3` it is attained "with a single exception, three bits". For
three bits the bound is 4.
Here: in a closed world of three parts with two states each that all hold each other, every round trip that is not
zero takes at least 8 steps, and the smallest self-determining lag is 8. -/
def Theorem_7_4_three_bits : Prop :=
  ∀ (Ω : Type u) (S : Fin 3 → Type u) (step : Ω → Ω → Prop) (σ : (i : Fin 3) → Ω → S i)
    (k : Fin 3 → Fin 3 → Int), AllHoldEachOther step σ k → ClosedAll σ → (∀ i, Size (S i) 2) →
      (∀ i j, i ≠ j → k i j + k j i ≠ 0 → 8 ≤ (k i j + k j i).natAbs) ∧ ∀ i, IsSelfLag step (σ i) 8

end MutualImages
