import MutualImages.Runs

/-!
# Clocks, the period and the phase

`lemma_1_3`: the world has a period and a phase, and every clock is a function of the phase.
`phase_of_detFuture`: a part whose future is fixed by the present world state is a function of the phase. (This
takes the place of Lemma 1.3(b) of the proofs.)
`lemma_1_4`: a part carries no news exactly when it is a function of the phase.
-/

namespace MutualImages

open Function

universe u

variable {Ω S : Type u} {step : Ω → Ω → Prop}

/-! ## Sequences with a period -/

theorem Periodic.add_mul_nat {P : Nat} {u : Int → S} (hu : Periodic P u) (c : Int) :
    ∀ n : Nat, u (c + (P : Int) * n) = u c
  | 0 => by simp
  | n + 1 => by
    have e : c + (P : Int) * ((n + 1 : Nat) : Int) = c + (P : Int) * n + P := by
      rw [Int.natCast_add, Int.mul_add]; simp; omega
    rw [e, hu, hu.add_mul_nat c n]

theorem Periodic.eq_of_dvd {P : Nat} {u : Int → S} (hu : Periodic P u) {a b : Int} (h : (P : Int) ∣ a - b) :
    u a = u b := by
  obtain ⟨n, hn⟩ := h
  rcases Int.le_total 0 n with h0 | h0
  · obtain ⟨m, rfl⟩ := Int.eq_ofNat_of_zero_le h0
    have e : a = b + (P : Int) * m := by omega
    rw [e, hu.add_mul_nat]
  · obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le (a := -n) (by omega)
    have e : b = a + (P : Int) * m := by rw [← hm, Int.mul_neg]; omega
    rw [e, hu.add_mul_nat]

/-! ## Clocks -/

theorem IsClock.path {P : Nat} {C : Ω → Int} (hC : IsClock step P C) :
    ∀ {n : Nat} {x z : Ω}, Path step n x z → (P : Int) ∣ C z - (C x + n)
  | 0, x, z, h => by
    have h : x = z := h
    subst h
    exact cong_of_eq (by simp)
  | n + 1, x, z, ⟨y, hy, h⟩ => by
    have h1 := hC.path h
    have h2 := hC.tick x y hy
    have h3 := Int.dvd_add h1 h2
    have e : C z - (C y + n) + (C y - (C x + 1)) = C z - (C x + ((n + 1 : Nat) : Int)) := by omega
    rwa [e] at h3

theorem IsClock.closed {P : Nat} {C : Ω → Int} (hC : IsClock step P C) {n : Nat} {x : Ω}
    (h : Path step n x x) : P ∣ n := by
  have h1 := cong_symm (hC.path h)
  have e : C x + n - C x = n := by omega
  rw [e] at h1
  exact Int.ofNat_dvd.mp h1

/-- In a run the clock advances by one per step, forwards and backwards. -/
theorem IsClock.run {P : Nat} {C : Ω → Int} (hC : IsClock step P C) {X : Int → Ω} (hX : Run step X)
    (t k : Int) : (P : Int) ∣ C (X (t + k)) - (C (X t) + k) := by
  rcases Int.le_total 0 k with h | h
  · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le h
    exact hC.path (hX.path n t)
  · obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (a := -k) (by omega)
    have h1 := cong_symm (hC.path (hX.path n (t + k)))
    have e : t + k + (n : Int) = t := by omega
    rw [e] at h1
    have e2 : C (X (t + k)) + n - C (X t) = C (X (t + k)) - (C (X t) + k) := by omega
    rwa [e2] at h1

/-! ## The period and the phase -/

theorem exists_period (hw : IsWorld step) : ∃ d, 1 ≤ d ∧ IsPeriod step d := by
  obtain ⟨x₀⟩ := hw.nonempty
  obtain ⟨R, hR, hcl⟩ := hw.irreducible x₀ x₀
  -- the least positive number that every common divisor of the lengths divides
  obtain ⟨d, ⟨hd1, hd⟩, hmin⟩ := exists_least
    (p := fun d : Nat => 1 ≤ d ∧ ∀ e, (∀ x n, Path step n x x → e ∣ n) → e ∣ d)
    ⟨R, hR, fun e he => he x₀ R hcl⟩
  refine ⟨d, hd1, fun x n hn => ?_, hd⟩
  have hpos : 0 < d.gcd n := Nat.gcd_pos_of_pos_left n hd1
  have hle := hmin (d.gcd n) ⟨hpos, fun e he => Nat.dvd_gcd (hd e he) (he x n hn)⟩
  have heq : d.gcd n = d := Nat.le_antisymm (Nat.le_of_dvd hd1 (Nat.gcd_dvd_left d n)) hle
  rw [← heq]
  exact Nat.gcd_dvd_right d n

theorem exists_phase (hw : IsWorld step) : ∃ (d : Nat) (D : Ω → Int), IsPhase step d D := by
  classical
  obtain ⟨d, hd1, hd⟩ := exists_period hw
  obtain ⟨x₀⟩ := hw.nonempty
  have hlen : ∀ x, ∃ n, Path step n x₀ x := fun x => by
    obtain ⟨n, _, h⟩ := hw.irreducible x₀ x
    exact ⟨n, h⟩
  let len : Ω → Nat := fun x => Classical.choose (hlen x)
  have hl : ∀ x, Path step (len x) x₀ x := fun x => Classical.choose_spec (hlen x)
  -- two paths from `x₀` to the same state have the same length modulo `d`
  have key : ∀ {x : Ω} {m n : Nat}, Path step m x₀ x → Path step n x₀ x → (d : Int) ∣ (m : Int) - n := by
    intro x m n hm hn
    obtain ⟨r, _, hr⟩ := hw.irreducible x x₀
    have h1 : (d : Int) ∣ ((m + r : Nat) : Int) := Int.ofNat_dvd.mpr (hd.1 _ _ (hm.trans hr))
    have h2 : (d : Int) ∣ ((n + r : Nat) : Int) := Int.ofNat_dvd.mpr (hd.1 _ _ (hn.trans hr))
    have h3 := Int.dvd_sub h1 h2
    have e : ((m + r : Nat) : Int) - ((n + r : Nat) : Int) = (m : Int) - n := by omega
    rwa [e] at h3
  refine ⟨d, fun x => (len x : Int), hd, hd1, fun c => ?_, fun x z hxz => ?_⟩
  · obtain ⟨X, hX, h0⟩ := exists_run hw x₀
    obtain ⟨n, _, hn⟩ := exists_residue hd1 c
    refine ⟨X n, ?_⟩
    have h1 := hX.path n 0
    have e : (0 : Int) + n = n := by omega
    rw [h0, e] at h1
    exact cong_trans (key (hl (X n)) h1) (cong_symm hn)
  · have h1 := key (hl z) ((hl x).snoc hxz)
    have e : ((len x + 1 : Nat) : Int) = (len x : Int) + 1 := by omega
    rwa [e] at h1

theorem lemma_1_3 : Lemma_1_3.{u} := by
  intro Ω step hw
  obtain ⟨d, D, hD⟩ := exists_phase hw
  refine ⟨d, D, hD, fun P C hC => ?_⟩
  have hP : P ∣ d := hD.1.2 P fun x n h => hC.closed h
  refine ⟨hP, ?_⟩
  obtain ⟨x₀⟩ := hw.nonempty
  refine ⟨C x₀ - D x₀, fun x => ?_⟩
  obtain ⟨n, _, hn⟩ := hw.irreducible x₀ x
  have h1 := hC.path hn
  have h2 := Int.dvd_trans (Int.ofNat_dvd.mpr hP) (cong_symm (hD.2.path hn))
  have h3 := Int.dvd_add h1 h2
  have e : C x - (C x₀ + n) + (D x₀ + n - D x) = C x - (D x + (C x₀ - D x₀)) := by omega
  rwa [e] at h3

theorem period_unique {d d' : Nat} (h : IsPeriod step d) (h' : IsPeriod step d') : d = d' :=
  Nat.dvd_antisymm (h'.2 d h.1) (h.2 d' h'.1)

/-- A world with a clock of length `P` and a closed path of `P` steps has the period `P`. -/
theorem isPeriod_of_clock {P : Nat} {C : Ω → Int} (hC : IsClock step P C) {x : Ω} (h : Path step P x x) :
    IsPeriod step P :=
  ⟨fun _ _ hn => hC.closed hn, fun _ he => he x P h⟩

/-! ## Parts that are functions of the phase -/

/-- The state of the part `n` steps ahead is fixed by the present world state, for every `n`. -/
def DetFuture (step : Ω → Ω → Prop) (σ : Ω → S) : Prop :=
  ∀ (n : Nat) (x z w : Ω), Path step n x z → Path step n x w → σ z = σ w

theorem phase_of_detFuture (hw : IsWorld step) {σ : Ω → S} (h : DetFuture step σ) {d : Nat} {D : Ω → Int}
    (hD : IsPhase step d D) {x y : Ω} (hxy : (d : Int) ∣ D x - D y) : σ x = σ y := by
  obtain ⟨X, hX, h0⟩ := exists_run hw x
  -- `v n` is the state of the part `n` steps after `x`
  let v : Nat → S := fun n => σ (X n)
  have hv : ∀ {n : Nat} {z : Ω}, Path step n x z → σ z = v n := by
    intro n z hz
    have h1 := hX.path n 0
    have e : (0 : Int) + n = n := by omega
    rw [h0, e] at h1
    exact h n x z (X n) hz h1
  let J : Int → Prop := fun j => ∀ m n : Nat, (m : Int) - n = j → v m = v n
  have hneg : ∀ a, J a → J (-a) := fun a ha m n hmn => (ha n m (by omega)).symm
  have hadd : ∀ a b, J a → J b → J (a + b) := by
    intro a b ha hb m n hmn
    by_cases hnb : 0 ≤ (n : Int) + b
    · obtain ⟨r, hr⟩ := Int.eq_ofNat_of_zero_le hnb
      exact (ha m r (by omega)).trans (hb r n (by omega))
    · obtain ⟨r, hr⟩ := Int.eq_ofNat_of_zero_le (a := (n : Int) + a) (by omega)
      exact (hb m r (by omega)).trans (ha r n (by omega))
  have hclosed : ∀ {R : Nat}, Path step R x x → J R := by
    intro R hR m n hmn
    have h1 := hX.path n 0
    have e : (0 : Int) + n = n := by omega
    rw [h0, e] at h1
    have e2 : R + n = m := by omega
    have h2 := hv (hR.trans h1)
    rw [e2] at h2
    exact h2.symm
  obtain ⟨R, hR, hcl⟩ := hw.irreducible x x
  obtain ⟨p, hp1, hp⟩ := subgroup_int hadd hneg hR (hclosed hcl)
  have hpd : p ∣ d := by
    refine hD.1.2 p fun z n hn => ?_
    obtain ⟨a, _, ha⟩ := hw.irreducible x z
    obtain ⟨b, _, hb⟩ := hw.irreducible z x
    have h1 := (hp _).mp (hclosed ((ha.trans hn).trans hb))
    have h2 := (hp _).mp (hclosed (ha.trans hb))
    have h3 := Int.dvd_sub h1 h2
    have e : ((a + n + b : Nat) : Int) - ((a + b : Nat) : Int) = (n : Int) := by omega
    rw [e] at h3
    exact Int.ofNat_dvd.mp h3
  obtain ⟨n, _, hn⟩ := hw.irreducible x y
  have h1 := cong_symm (hD.2.path hn)
  have h2 := Int.dvd_sub h1 hxy
  have e : D x + n - D y - (D x - D y) = n := by omega
  rw [e] at h2
  have h3 : v n = v 0 := (hp n).mpr (Int.dvd_trans (Int.ofNat_dvd.mpr hpd) h2) n 0 (by omega)
  have h4 : σ x = v 0 := hv (n := 0) rfl
  rw [h4, hv hn, h3]

/-- A function of the clock values modulo `P` is a sequence of period `P`. -/
theorem exists_reading {P : Nat} {C : Ω → Int} (hC : IsClock step P C) {σ : Ω → S}
    (h : ∀ x y, (P : Int) ∣ C x - C y → σ x = σ y) : ∃ u : Int → S, Periodic P u ∧ ∀ x, σ x = u (C x) := by
  classical
  refine ⟨fun c => σ (Classical.choose (hC.onto c)), fun c => ?_, fun x => ?_⟩
  · apply h
    have h1 := Classical.choose_spec (hC.onto (c + P))
    have h2 := Classical.choose_spec (hC.onto c)
    have h3 : (P : Int) ∣ c + P - c := ⟨1, by omega⟩
    exact cong_trans (cong_trans h1 h3) (cong_symm h2)
  · exact h _ _ (cong_symm (Classical.choose_spec (hC.onto (C x))))

/-! ## News -/

/-- If the past path of a part fixes its next state, its whole future is fixed by the present world state: two runs
through this state can be given the same past. -/
theorem detFuture_of_no_news (hw : IsWorld step) {σ : Ω → S} (h : ¬ CarriesNews step σ) : DetFuture step σ := by
  have h : ∀ X Y, Run step X → Run step Y → (∀ s, s ≤ 0 → σ (X s) = σ (Y s)) → σ (X 1) = σ (Y 1) := by
    intro X Y hX hY hXY
    by_cases h1 : σ (X 1) = σ (Y 1)
    · exact h1
    · exact absurd ⟨X, Y, hX, hY, hXY, h1⟩ h
  intro n x z w hz hw'
  obtain ⟨X, hX, hX0, hXn⟩ := exists_run_of_path hw hz
  obtain ⟨Y, hY, hY0, hYn⟩ := exists_run_of_path hw hw'
  obtain ⟨Z, hZ, hpast, hfut⟩ : ∃ Z, Run step Z ∧ (∀ t, t ≤ 0 → Z t = X t) ∧ ∀ t, 0 < t → Z t = Y t :=
    ⟨_, hX.glue hY (hX0.trans hY0.symm), fun t ht => by simp [ht], fun t ht => by
      simp [show ¬ t ≤ 0 by omega]⟩
  have key : ∀ m : Nat, ∀ s : Int, s ≤ m → σ (X s) = σ (Z s) := by
    intro m
    induction m with
    | zero => intro s hs; rw [hpast s hs]
    | succ m ih =>
      intro s hs
      by_cases h1 : s ≤ m
      · exact ih s h1
      · have h2 := h _ _ (hX.shift m) (hZ.shift m) fun s hs => ih (s + m) (by omega)
        have e : (1 : Int) + m = s := by omega
        simp only [e] at h2
        exact h2
  have h3 := key n n (Int.le_refl _)
  rcases Nat.eq_zero_or_pos n with h0 | h0
  · subst h0
    exact congrArg σ ((show x = z from hz).symm.trans (show x = w from hw'))
  · rw [hXn, hfut n (by omega), hYn] at h3
    exact h3

theorem no_news_of_reading {σ : Ω → S} {d : Nat} {D : Ω → Int} (hD : IsClock step d D) {u : Int → S}
    (hu : Periodic d u) (hσ : ∀ x, σ x = u (D x)) : ¬ CarriesNews step σ := by
  rintro ⟨X, Y, hX, hY, hXY, hne⟩
  have hread : ∀ {X : Int → Ω}, Run step X → ∀ s, σ (X s) = u (D (X 0) + s) := by
    intro X hX s
    have h := hD.run hX 0 s
    rw [Int.zero_add] at h
    rw [hσ, hu.eq_of_dvd h]
  -- the state at the time 1 is the state at the time `1 - d ≤ 0`
  have hback : ∀ {X : Int → Ω}, Run step X → σ (X 1) = σ (X (1 - d)) := by
    intro X hX
    rw [hread hX, hread hX]
    exact hu.eq_of_dvd ⟨1, by omega⟩
  have hpos := hD.pos
  apply hne
  rw [hback hX, hback hY]
  exact hXY _ (by omega)

theorem lemma_1_4 : Lemma_1_4.{u} := by
  intro Ω S step σ hw hσ
  have key : ∀ (d : Nat) (D : Ω → Int), IsPhase step d D →
      (¬ CarriesNews step σ ↔ ∃ u : Int → S, Periodic d u ∧ ∀ x, σ x = u (D x)) := by
    intro d D hD
    constructor
    · intro h
      exact exists_reading hD.2 fun x y hxy => phase_of_detFuture hw (detFuture_of_no_news hw h) hD hxy
    · rintro ⟨u, hu, h⟩
      exact no_news_of_reading hD.2 hu h
  refine ⟨key, fun h1 => ?_⟩
  by_cases h : CarriesNews step σ
  · exact h
  · exfalso
    obtain ⟨d, D, hD⟩ := exists_phase hw
    have hd : d = 1 := period_unique hD.1 h1
    subst hd
    obtain ⟨u, hu, hσu⟩ := (key 1 D hD).mp h
    obtain ⟨x, y, hne⟩ := hσ.two
    apply hne
    rw [hσu, hσu]
    exact hu.eq_of_dvd ⟨D x - D y, by omega⟩

end MutualImages
