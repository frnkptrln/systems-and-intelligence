import MutualImages.Statement
import MutualImages.StatementWindows

/-!
# Mutual images: the examples of the note, statements

Definitions and statements only; the proofs are in `Examples.lean`. The worlds are given by their possible steps,
without probabilities. That the world generates randomness (`h(K) > 0`) means here: from some state two different
next states are possible. The values of `h(K)` in the note are not formalized.
-/

namespace MutualImages

/-! ## The thermometer (2.1(d), and the case of round trip zero after 2.3) -/

/-- The thermometer. A world state is `(y, e)`; part 1 shows `y`, part 2 is the bit `e`. In one step `y` takes over
the value of `e`, and `e` stays or flips; for `0 < ε < 1` both are possible. So a step from `x` to `z` is possible
iff `z.1 = x.2`. -/
def thermometer (x z : Bool × Bool) : Prop := z.1 = x.2

/-- Note, under Theorem 2.1: "In a thermometer, part 2 is a bit that flips with probability `ε` at every step, and
part 1 takes over its previous value. Part 1 holds part 2 at offset 1 for every `ε`, and part 2 carries `h(ε)` bit
of news per step". Note, after Theorem 2.3: "If the round trip is zero, none of the consequences holds in general:
in the thermometer, part 1 holds the previous state of part 2 and part 2 the next state of part 1, the world is
aperiodic, and both carry news."
Here: the parts are free and hold each other at the offsets 1 and -1; from every state both next values of part 2
are possible; the world has period 1 and both parts carry news; the two parts divide the states differently, and
part 2 satisfies the condition `Sealed`. -/
def Example_thermometer : Prop :=
  TwoParts thermometer Prod.fst Prod.snd ∧ Free (Ω := Bool × Bool) Prod.fst Prod.snd ∧
    Holds thermometer Prod.fst Prod.snd 1 ∧ Holds thermometer Prod.snd Prod.fst (-1) ∧
    (∀ x, ∃ z w, thermometer x z ∧ thermometer x w ∧ z.2 ≠ w.2) ∧ IsPeriod thermometer 1 ∧
    CarriesNews thermometer Prod.fst ∧ CarriesNews thermometer Prod.snd ∧
    ¬ SameDivision (Ω := Bool × Bool) Prod.fst Prod.snd ∧ Sealed thermometer Prod.snd

/-! ## Two parts that hold each other in a world with randomness (2.3(i)) -/

/-- The four states of the proofs, 2.3(i): `0 → 3`, `1 → 3`, `3 → 2`, and `2 → 0` or `2 → 1`. -/
def fourStates (x z : Fin 4) : Prop := (x, z) ∈ [(0, 3), (1, 3), (3, 2), (2, 0), (2, 1)]

/-- Note, Theorem 2.3: "The world may still generate randomness, but only among states of the same phase, which
neither part distinguishes; an example with four states has `h(K) = 1/3` bit."
Here: part 1 shows whether the state is 3, part 2 whether it is 2. They hold each other at the offsets 2 and 1, the
period is 3, they divide the states differently, and from the state 2 two different next states are possible,
which neither part distinguishes. -/
def Example_fourStates : Prop :=
  TwoParts fourStates (fun x => x == 3) (fun x => x == 2) ∧
    Holds fourStates (fun x => x == 3) (fun x => x == 2) 2 ∧
    Holds fourStates (fun x => x == 2) (fun x => x == 3) 1 ∧ IsPeriod fourStates 3 ∧
    ¬ SameDivision (Ω := Fin 4) (fun x => x == 3) (fun x => x == 2) ∧
    (fourStates 2 0 ∧ fourStates 2 1) ∧ ∀ x z w, fourStates x z → fourStates x w →
      (z == 3) = (w == 3) ∧ (z == 2) = (w == 2)

/-! ## Two parts that read one clock and do not hold each other (after 2.3) -/

/-- The cycle `0 → 1 → … → 11 → 0`. -/
def twelveCycle (x z : Fin 12) : Prop := z = x + 1

/-- Note, after Theorem 2.3: "Reading one clock is not enough to hold each other."
Here, as in the proofs, section 10, point 2: on a cycle of 12 states the parts `c mod 4` and `c mod 6` are both
functions of the phase, and they do not hold each other at any offsets. -/
def Example_twelveCycle : Prop :=
  TwoParts twelveCycle (fun c => Fin.ofNat 4 c.val) (fun c => Fin.ofNat 6 c.val) ∧
    (∃ (D : Fin 12 → Int) (u₁ : Int → Fin 4) (u₂ : Int → Fin 6), IsPhase twelveCycle 12 D ∧
      Periodic 12 u₁ ∧ Periodic 12 u₂ ∧ (∀ c : Fin 12, Fin.ofNat 4 c.val = u₁ (D c)) ∧
      ∀ c : Fin 12, Fin.ofNat 6 c.val = u₂ (D c)) ∧
    ∀ k l : Int, ¬ (Holds twelveCycle (fun c => Fin.ofNat 4 c.val) (fun c => Fin.ofNat 6 c.val) k ∧
      Holds twelveCycle (fun c => Fin.ofNat 6 c.val) (fun c => Fin.ofNat 4 c.val) l)

/-! ## Two windows that hold each other's last visit in an aperiodic world (6.2(e)) -/

/-- The cycle `a₁ → b₁ → a₂ → b₂ → a₁` that may stay in `a₁`. The states `a₁, b₁, a₂, b₂` are `0, 1, 2, 3`. -/
def lazyCycle (x z : Fin 4) : Prop := (x, z) ∈ [(0, 1), (1, 2), (2, 3), (3, 0), (0, 0)]

/-- Note, Theorem 6.2: "An example with four is the cycle `a₁ → b₁ → a₂ → b₂ → a₁` that stays in `a₁` with
probability ½. The windows `{a₁, a₂}` and `{b₁, b₂}` hold each other's last visit".
Here also: each image takes two values (`a₁ ↦ b₂`, `a₂ ↦ b₁` and `b₁ ↦ a₁`, `b₂ ↦ a₂`), the world has period 1, and
from `a₁` two different next states are possible. -/
def Example_lazyCycle : Prop :=
  TwoWindows lazyCycle (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) ∧
    (∃ β₁, HoldsLastVisitBy lazyCycle (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) β₁ ∧
      β₁ 0 = 3 ∧ β₁ 2 = 1) ∧
    (∃ β₂, HoldsLastVisitBy lazyCycle (fun x => x == 1 || x == 3) (fun x => x == 0 || x == 2) β₂ ∧
      β₂ 1 = 0 ∧ β₂ 3 = 2) ∧
    IsPeriod lazyCycle 1 ∧ lazyCycle 0 0 ∧ lazyCycle 0 1

/-! ## Two windows with a rest that hold each other's whole last sojourn (6.3(d)) -/

/-- The world `a₁ → b₁ → a₂ → b₂ → r → a₁` of the proofs, 6.3(d), that may stay in `r`. The states
`a₁, b₁, a₂, b₂, r` are `0, 1, 2, 3, 4`. -/
def waitingRest (x z : Fin 5) : Prop := (x, z) ∈ [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (4, 4)]

/-- Note, Theorem 6.3: "With a rest beside the windows this fails: if the randomness lies in a waiting time outside
both, both can hold the whole sojourn."
Here: the windows `{a₁, a₂}` and `{b₁, b₂}` hold each other's whole last sojourn, and the world is not a
deterministic cycle. -/
def Example_waitingRest : Prop :=
  TwoWindows waitingRest (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) ∧
    HoldsLastSojourn waitingRest (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) ∧
    HoldsLastSojourn waitingRest (fun x => x == 1 || x == 3) (fun x => x == 0 || x == 2) ∧
    ¬ ∃ P, IsCycle waitingRest P

/-! ## Three bits that all hold each other (7.2 for `q = 2`, `N = 3`) -/

/-- The cycle `0 → 1 → … → 7 → 0`. -/
def eightCycle (x z : Fin 8) : Prop := z = x + 1

/-- Bit `i` (`i = 0, 1, 2`) shows the de Bruijn sequence `00010111`, read `i` positions later. -/
def deBruijnBit (i : Fin 3) (x : Fin 8) : Bool :=
  [false, false, false, true, false, true, true, true][(x.val + i.val) % 8]!

/-- The offsets of the proofs, Theorem 7.2: part `i` holds part `j` at `j - i` if `i < j`, and at `8 - (i - j)` if
`i > j`. -/
def deBruijnOffset (i j : Fin 3) : Int :=
  if i < j then (j.val : Int) - i.val else 8 - ((i.val : Int) - j.val)

/-- Proofs, Theorem 7.2, for three bits: in this closed world every part holds every other. So the hypotheses of
`Theorem_7_4_three_bits` can be satisfied, and its bound 8 is attained: every round trip takes exactly 8 steps. -/
def Example_threeBits : Prop :=
  AllHoldEachOther (S := fun _ => Bool) eightCycle deBruijnBit deBruijnOffset ∧
    ClosedAll (S := fun _ => Bool) deBruijnBit ∧
    ∀ i j : Fin 3, i ≠ j → deBruijnOffset i j + deBruijnOffset j i = 8

end MutualImages
