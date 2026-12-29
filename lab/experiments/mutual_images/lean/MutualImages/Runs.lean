import MutualImages.Finite

/-!
# Paths, runs and lags

Two runs that are in the same state at the same time can be cut there and joined (`Run.glue`). This is the place
where the proofs use the Markov property. `lag_iff_run`: `Lag step k x z` holds exactly when some run is in `x` at
time 0 and in `z` at time `k`.
-/

namespace MutualImages

open Function

universe u

variable {Ω : Type u} {step : Ω → Ω → Prop}

/-! ## Paths -/

theorem Path.trans : ∀ {m n : Nat} {x y z : Ω}, Path step m x y → Path step n y z → Path step (m + n) x z
  | 0, n, x, y, z, h, h' => by
    have h : x = y := h
    subst h
    rwa [Nat.zero_add]
  | m + 1, n, x, y, z, ⟨w, hw, h⟩, h' => by
    have e : m + 1 + n = (m + n) + 1 := by omega
    rw [e]
    exact ⟨w, hw, h.trans h'⟩

theorem Path.one {x z : Ω} (h : step x z) : Path step 1 x z :=
  ⟨z, h, rfl⟩

theorem Path.snoc {n : Nat} {x y z : Ω} (h : Path step n x y) (h' : step y z) : Path step (n + 1) x z :=
  h.trans (Path.one h')

/-- The last step of a path. -/
theorem Path.last : ∀ {n : Nat} {x z : Ω}, Path step (n + 1) x z → ∃ y, Path step n x y ∧ step y z
  | 0, x, z, ⟨w, hw, h⟩ => ⟨x, rfl, by have h : w = z := h; exact h ▸ hw⟩
  | n + 1, x, z, ⟨w, hw, h⟩ => by
    obtain ⟨y, hy, hyz⟩ := Path.last h
    exact ⟨y, ⟨w, hw, hy⟩, hyz⟩

theorem IsWorld.exists_next (hw : IsWorld step) (x : Ω) : ∃ z, step x z := by
  obtain ⟨n, hn, h⟩ := hw.irreducible x x
  match n, hn, h with
  | n + 1, _, ⟨y, hy, _⟩ => exact ⟨y, hy⟩

theorem IsWorld.exists_prev (hw : IsWorld step) (z : Ω) : ∃ x, step x z := by
  obtain ⟨n, hn, h⟩ := hw.irreducible z z
  match n, hn, h with
  | n + 1, _, h =>
    obtain ⟨y, _, hy⟩ := h.last
    exact ⟨y, hy⟩

/-! ## Runs -/

theorem Run.shift {X : Int → Ω} (hX : Run step X) (c : Int) : Run step (fun t => X (t + c)) := by
  intro t
  have h := hX (t + c)
  have e : t + c + 1 = t + 1 + c := by omega
  rwa [e] at h

/-- Joining the past of one run to the future of another. -/
theorem Run.join {X Y : Int → Ω} (hX : Run step X) (hY : Run step Y) (h : step (X 0) (Y 1)) :
    Run step (fun t => if t ≤ 0 then X t else Y t) := by
  intro t
  by_cases h1 : t + 1 ≤ 0
  · simpa [show t ≤ 0 by omega, h1] using hX t
  · by_cases h0 : t ≤ 0
    · have e : t = 0 := by omega
      subst e
      simpa using h
    · simpa [h0, h1] using hY t

/-- Cutting two runs at a common state at time 0. -/
theorem Run.glue {X Y : Int → Ω} (hX : Run step X) (hY : Run step Y) (h : X 0 = Y 0) :
    Run step (fun t => if t ≤ 0 then X t else Y t) :=
  hX.join hY (by rw [h]; exact hY 0)

theorem exists_run (hw : IsWorld step) (x : Ω) : ∃ X, Run step X ∧ X 0 = x := by
  classical
  have hn : ∀ y, ∃ z, step y z := hw.exists_next
  have hp : ∀ z, ∃ y, step y z := hw.exists_prev
  let nx : Ω → Ω := fun y => Classical.choose (hn y)
  let pv : Ω → Ω := fun z => Classical.choose (hp z)
  have hnx : ∀ y, step y (nx y) := fun y => Classical.choose_spec (hn y)
  have hpv : ∀ z, step (pv z) z := fun z => Classical.choose_spec (hp z)
  let fw : Nat → Ω := fun n => Nat.rec x (fun _ y => nx y) n
  let bw : Nat → Ω := fun n => Nat.rec x (fun _ y => pv y) n
  refine ⟨fun t => if 0 ≤ t then fw t.toNat else bw (-t).toNat, ?_, rfl⟩
  intro t
  by_cases h0 : 0 ≤ t
  · have h1 : 0 ≤ t + 1 := by omega
    have e : (t + 1).toNat = t.toNat + 1 := by omega
    simp only [h0, h1, if_true, e]
    exact hnx _
  · by_cases h1 : 0 ≤ t + 1
    · have e : t = -1 := by omega
      subst e
      exact hpv x
    · have e : (-t).toNat = (-(t + 1)).toNat + 1 := by omega
      simp only [h0, h1, if_false, e]
      exact hpv _

/-- Every path can be extended to a run. -/
theorem exists_run_of_path (hw : IsWorld step) :
    ∀ {n : Nat} {x z : Ω}, Path step n x z → ∃ X, Run step X ∧ X 0 = x ∧ X n = z
  | 0, x, z, h => by
    have h : x = z := h
    subst h
    obtain ⟨X, hX, h0⟩ := exists_run hw x
    exact ⟨X, hX, h0, h0⟩
  | n + 1, x, z, ⟨y, hy, h⟩ => by
    obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hw h
    obtain ⟨X, hX, hx⟩ := exists_run hw x
    refine ⟨_, hX.join (hY.shift (-1)) ?_, ?_, ?_⟩
    · have e : (1 : Int) + -1 = 0 := by omega
      show step (X 0) (Y (1 + -1))
      rw [e, hx, h0]
      exact hy
    · simpa using hx
    · have e1 : ¬ ((n + 1 : Nat) : Int) ≤ 0 := by omega
      have e2 : ((n + 1 : Nat) : Int) + -1 = n := by omega
      simp only [e1, if_false, e2]
      exact h1

theorem Run.path {X : Int → Ω} (hX : Run step X) : ∀ (n : Nat) (t : Int), Path step n (X t) (X (t + n))
  | 0, t => by
    have e : t + ((0 : Nat) : Int) = t := by omega
    rw [e]
    rfl
  | n + 1, t => by
    have h := hX.path n (t + 1)
    have e : t + 1 + (n : Int) = t + ((n + 1 : Nat) : Int) := by omega
    rw [e] at h
    exact ⟨_, hX t, h⟩

/-! ## Lags -/

theorem Run.lag {X : Int → Ω} (hX : Run step X) (t k : Int) : Lag step k (X t) (X (t + k)) := by
  rcases Int.le_total 0 k with h | h
  · refine Or.inl ⟨k.toNat, by omega, ?_⟩
    have h' := hX.path k.toNat t
    have e : t + (k.toNat : Int) = t + k := by omega
    rwa [e] at h'
  · refine Or.inr ⟨(-k).toNat, by omega, ?_⟩
    have h' := hX.path (-k).toNat (t + k)
    have e : t + k + ((-k).toNat : Int) = t := by omega
    rwa [e] at h'

/-- `Lag step k x z` says what its description says: some run is in `x` at time 0 and in `z` at time `k`. -/
theorem lag_iff_run (hw : IsWorld step) {k : Int} {x z : Ω} :
    Lag step k x z ↔ ∃ X, Run step X ∧ X 0 = x ∧ X k = z := by
  constructor
  · rintro (⟨n, rfl, h⟩ | ⟨n, rfl, h⟩)
    · exact exists_run_of_path hw h
    · obtain ⟨X, hX, h0, h1⟩ := exists_run_of_path hw h
      refine ⟨_, hX.shift n, ?_, ?_⟩
      · have e : (0 : Int) + n = n := by omega
        show X (0 + n) = x
        rw [e, h1]
      · have e : (-(n : Int)) + n = 0 := by omega
        show X (-(n : Int) + n) = z
        rw [e, h0]
  · rintro ⟨X, hX, rfl, rfl⟩
    have h := hX.lag 0 k
    have e : (0 : Int) + k = k := by omega
    rwa [e] at h

theorem lag_zero {x z : Ω} : Lag step 0 x z ↔ x = z := by
  constructor
  · rintro (⟨n, hn, h⟩ | ⟨n, hn, h⟩)
    · have e : n = 0 := by omega
      subst e
      exact h
    · have e : n = 0 := by omega
      subst e
      exact h.symm
  · intro h
    exact Or.inl ⟨0, rfl, h⟩

theorem lag_natCast {n : Nat} {x z : Ω} : Lag step n x z ↔ Path step n x z := by
  constructor
  · rintro (⟨m, hm, h⟩ | ⟨m, hm, h⟩)
    · have e : m = n := by omega
      exact e ▸ h
    · have e1 : m = 0 := by omega
      have e2 : n = 0 := by omega
      subst e1 e2
      exact Eq.symm h
  · intro h
    exact Or.inl ⟨n, rfl, h⟩

theorem lag_neg {k : Int} {x z : Ω} : Lag step (-k) x z ↔ Lag step k z x := by
  constructor
  · rintro (⟨n, hn, h⟩ | ⟨n, hn, h⟩)
    · exact Or.inr ⟨n, by omega, h⟩
    · exact Or.inl ⟨n, by omega, h⟩
  · rintro (⟨n, hn, h⟩ | ⟨n, hn, h⟩)
    · exact Or.inr ⟨n, by omega, h⟩
    · exact Or.inl ⟨n, by omega, h⟩

end MutualImages
