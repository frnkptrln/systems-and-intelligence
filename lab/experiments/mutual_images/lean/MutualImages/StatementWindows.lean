import MutualImages.Statement

/-!
# Mutual images: definitions and statements for windows

This file contains only definitions and statements, no proofs. The proofs are in `Windows.lean`.
Sources: the note `theory/identity/mutual-images.md`, section "Windows", and the proofs, Definition 6 and
section 6.

The note's statements hold under the stationary distribution, that is, almost surely in the stationary process
`(X_t)`, `t ∈ ℤ`. Here they are made for every run (`Run`) in which the visits they speak of exist. A run in which
the other window was never visited before has no last visit and is not considered; such runs have probability 0.
-/

namespace MutualImages

open Function

universe u

/-! ## Definitions -/

section Windows

variable {Ω : Type u}

/-- Note: "Two windows are disjoint nonempty sets of world states." A window is given by its indicator function:
`A x` is true iff the state `x` lies in the window. States outside both windows, the rest, are allowed. -/
structure TwoWindows (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) : Prop where
  world : IsWorld step
  nonempty₁ : ∃ x, A₁ x
  nonempty₂ : ∃ x, A₂ x
  disjoint : ∀ x, ¬ (A₁ x ∧ A₂ x)

/-- In the run `X`, the last visit to the window `A` before the time `t` took place at the time `s`. The note's
"last visit", "the state in which the world was last there", is the state `X s`. -/
def LastVisitTime (A : Ω → Bool) (X : Int → Ω) (t s : Int) : Prop :=
  s < t ∧ A (X s) ∧ ∀ r, s < r → r < t → ¬ A (X r)

/-- Window 1 holds the last visit of window 2, and `β` reads it off: in every run, at every visit `X t` of window
1, the state in which the world was last in window 2 is `β (X t)`. -/
def HoldsLastVisitBy (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) (β : Ω → Ω) : Prop :=
  ∀ X, Run step X → ∀ t s, A₁ (X t) → LastVisitTime A₂ X t s → X s = β (X t)

/-- Window 1 holds the last visit of window 2: the image is lossless. -/
def HoldsLastVisit (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) : Prop :=
  ∃ β, HoldsLastVisitBy step A₁ A₂ β

/-- There is a path of at least one step from `b` to `a` with all intermediate states outside the window `A`. -/
inductive PathOutside (step : Ω → Ω → Prop) (A : Ω → Bool) (b : Ω) : Ω → Prop
  | single {a : Ω} : step b a → PathOutside step A b a
  | extend {x a : Ω} : PathOutside step A b x → ¬ A x → step x a → PathOutside step A b a

/-- A window is sealed, as far as this depends on the possible transitions: from all states outside from which the
window can be entered in one step, it can be entered at the same states. The note's "sealed" asks that the
probabilities of the entry states be the same as well (a common door: boundary criterion, proofs, Theorem 2.2). So
sealed in the sense of the note implies `SealedWindow`, and a window that is not `SealedWindow` is open in the
sense of the note. -/
def SealedWindow (step : Ω → Ω → Prop) (A : Ω → Bool) : Prop :=
  ∀ x y a b, ¬ A x → ¬ A y → A a → A b → step x a → step y b → step y a

/-- In the run `X`, a sojourn of the window `A` ends at the time `s` (the other window is `B`). Note: "A sojourn
comprises the visits of one window between two visits of the other; its last state is the exit state." So the
world is in `A` at the time `s`, and it comes to `B` before it comes to `A` again: `s` is the time of the last
visit to `A` before some visit to `B`. The exit state is `X s`. -/
def IsExitTime (A B : Ω → Bool) (X : Int → Ω) (s : Int) : Prop :=
  ∃ t, B (X t) ∧ LastVisitTime A X t s

/-- `x` is an exit state of the window `A` (the other window is `B`). -/
def IsExitState (step : Ω → Ω → Prop) (A B : Ω → Bool) (x : Ω) : Prop :=
  ∃ X s, Run step X ∧ IsExitTime A B X s ∧ X s = x

/-- The exit state `x` of the window `A` can be followed by the exit state `y` of the window `B`: in some run the
world leaves `A` from `x` at a time `s`, and the sojourn of `B` that comes next ends in `y` at a time `t`. -/
def FollowedBy (step : Ω → Ω → Prop) (A B : Ω → Bool) (x y : Ω) : Prop :=
  ∃ X s t, Run step X ∧ LastVisitTime A X t s ∧ IsExitTime B A X t ∧ X s = x ∧ X t = y

/-- The states of the window `A` that the run visits at the times `s + 1, …, s + n`, in this order. -/
def visits (A : Ω → Bool) (X : Int → Ω) (s : Int) (n : Nat) : List Ω :=
  ((List.range n).map fun i : Nat => X (s + 1 + i)).filter A

/-- Window 1 holds the whole last sojourn of window 2, and `W` reads it off, as a word of states. In every run, at
every visit `X t` of window 1: if the last visit to window 2 was at the time `s + n` and the last visit to window
1 before that at the time `s`, then the last sojourn of window 2 consists of its visits at the times
`s + 1, …, s + n`, and this word is `W (X t)`.
If the two windows cover the world, all of these `n` times are visits to window 2, so the length of the word is
the duration of the sojourn. -/
def HoldsLastSojournBy (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) (W : Ω → List Ω) : Prop :=
  ∀ X, Run step X → ∀ (t s : Int) (n : Nat), A₁ (X t) → LastVisitTime A₂ X t (s + n) →
    LastVisitTime A₁ X (s + n) s → visits A₂ X s n = W (X t)

/-- Window 1 holds the whole last sojourn of window 2, including its duration. -/
def HoldsLastSojourn (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) : Prop :=
  ∃ W, HoldsLastSojournBy step A₁ A₂ W

end Windows

/-! ## Statements -/

/-- Note, Theorem 6.1: "The image is lossless if and only if, for every `a`, all paths into `a` have the same last
state in window 2."
Here: for every state `a` of window 1, paths into `a` that start at states `b`, `b'` of window 2 and do not
return to window 2 before `a` have `b = b'`. -/
def Theorem_6_1_b : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ →
    (HoldsLastVisit step A₁ A₂ ↔
      ∀ a, A₁ a → ∀ b b', A₂ b → A₂ b' → PathOutside step A₂ b a → PathOutside step A₂ b' a → b = b')

/-- Note, Theorem 6.1: "If a lossless image takes at least two values, the window that holds it is open."
(`¬ SealedWindow` implies the note's "open", see `SealedWindow`.) -/
def Theorem_6_1_c : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ →
    ∀ β : Ω → Ω, HoldsLastVisitBy step A₁ A₂ β → (∃ a a', A₁ a ∧ A₁ a' ∧ β a ≠ β a') → ¬ SealedWindow step A₁

/-- Note, Theorem 6.2: "If two windows hold each other's last visit, each exit state of one is followed by exactly
one exit state of the other, and together these form a deterministic cycle."
Here: there are `p ≥ 1` different exit states `a 0, …, a (p - 1)` of window 1 and `p` different exit states
`b 0, …, b (p - 1)` of window 2, and no others (both lists continued to all integers with period `p`); `a i` is
followed by `b i` and by no other exit state, and `b i` is followed by `a (i + 1)` and by no other. -/
def Theorem_6_2_c : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ →
    HoldsLastVisit step A₁ A₂ → HoldsLastVisit step A₂ A₁ →
      ∃ (p : Nat) (a b : Int → Ω), 1 ≤ p ∧
        (∀ i j, a i = a j ↔ (p : Int) ∣ i - j) ∧ (∀ i j, b i = b j ↔ (p : Int) ∣ i - j) ∧
        (∀ x, IsExitState step A₁ A₂ x ↔ ∃ i, x = a i) ∧ (∀ y, IsExitState step A₂ A₁ y ↔ ∃ i, y = b i) ∧
        (∀ x y, FollowedBy step A₁ A₂ x y ↔ ∃ i, x = a i ∧ y = b i) ∧
        (∀ y x, FollowedBy step A₂ A₁ y x ↔ ∃ i, y = b i ∧ x = a (i + 1))

/-- Note, Theorem 6.2: "At every visit, the other's last visit is a function of the window's own previous exit
state: no news crosses."
Here for a visit `X t` of window 1; the statement for window 2 is the same with the windows exchanged. The last
visit to window 2 is at the time `s`, and the last visit to window 1 before it, at the time `r`, is window 1's own
previous exit. -/
def Theorem_6_2_c_own_exit : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ →
    HoldsLastVisit step A₁ A₂ → HoldsLastVisit step A₂ A₁ →
      ∃ ε : Ω → Ω, ∀ X, Run step X → ∀ t s r, A₁ (X t) → LastVisitTime A₂ X t s → LastVisitTime A₁ X s r →
        X s = ε (X r)

/-- Note, Theorem 6.2: "If both images take at least two values, the world has at least four states." -/
def Theorem_6_2_e_four_states : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ →
    ∀ β₁ β₂ : Ω → Ω, HoldsLastVisitBy step A₁ A₂ β₁ → HoldsLastVisitBy step A₂ A₁ β₂ →
      (∃ a a', A₁ a ∧ A₁ a' ∧ β₁ a ≠ β₁ a') → (∃ b b', A₂ b ∧ A₂ b' ∧ β₂ b ≠ β₂ b') →
        ∀ n, Size Ω n → 4 ≤ n

/-- Note, Theorem 6.3 and the table: two windows that cover the world hold each other's whole last sojourn,
including its duration, "if and only if the world is a deterministic cycle". -/
def Theorem_6_3_b : Prop :=
  ∀ (Ω : Type u) (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool), TwoWindows step A₁ A₂ → (∀ x, A₁ x ∨ A₂ x) →
    ((HoldsLastSojourn step A₁ A₂ ∧ HoldsLastSojourn step A₂ A₁) ↔ ∃ P, IsCycle step P)

end MutualImages
