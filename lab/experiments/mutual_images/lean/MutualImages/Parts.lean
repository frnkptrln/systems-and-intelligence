import MutualImages.Clock

/-!
# Theorems 3.1, 2.1 and 2.3

The proofs of 3.1 and 2.1 follow the appendix. The proof of 2.3(d) goes to the phase directly, like the "shorter
route" in the remarks of the appendix: with a round trip that is not zero, the state of a part `n` steps ahead is
fixed by the present world state (`detFuture_of_hold`), and such a part is a function of the phase
(`phase_of_detFuture` in `Clock.lean`).
-/

namespace MutualImages

open Function

universe u

variable {Ω S S₁ S₂ : Type u} {step : Ω → Ω → Prop} {σ : Ω → S} {σ₁ : Ω → S₁} {σ₂ : Ω → S₂}

theorem TwoParts.symm (h : TwoParts step σ₁ σ₂) : TwoParts step σ₂ σ₁ :=
  ⟨h.world, h.part₂, h.part₁⟩

/-! ## Holding, in terms of runs -/

theorem HoldsBy.run {k : Int} {f : S₁ → S₂} (h : HoldsBy step σ₁ σ₂ k f) {X : Int → Ω} (hX : Run step X)
    (t : Int) : σ₂ (X t) = f (σ₁ (X (t + k))) :=
  h _ _ (hX.lag t k)

theorem holdsBy_iff_runs : HoldsBy_iff_runs.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k f
  refine ⟨fun h X hX t => h.run hX t, fun h x z hxz => ?_⟩
  obtain ⟨X, hX, rfl, rfl⟩ := (lag_iff_run hT.world).mp hxz
  have h' := h X hX 0
  rwa [Int.zero_add] at h'

theorem Holds.of_criterion (hT : TwoParts step σ₁ σ₂) {k : Int}
    (h : ∀ x x' z z', Lag step k x z → Lag step k x' z' → σ₁ z = σ₁ z' → σ₂ x = σ₂ x') :
    Holds step σ₁ σ₂ k := by
  classical
  -- every state `s` of part 1 is reached at the lag `k` from some world state
  have hex : ∀ s, ∃ x z, Lag step k x z ∧ σ₁ z = s := by
    intro s
    obtain ⟨z, hz⟩ := hT.part₁.onto s
    obtain ⟨X, hX, h0⟩ := exists_run hT.world z
    have h1 := hX.lag (-k) k
    have e : -k + k = 0 := by omega
    rw [e, h0] at h1
    exact ⟨_, z, h1, hz⟩
  refine ⟨fun s => σ₂ (Classical.choose (hex s)), fun x z hxz => ?_⟩
  obtain ⟨z', h1, h2⟩ := Classical.choose_spec (hex (σ₁ z))
  exact h _ _ _ _ hxz h1 h2.symm

theorem theorem_2_1_a : Theorem_2_1_a.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k
  refine ⟨?_, Holds.of_criterion hT⟩
  rintro ⟨f, hf⟩ x x' z z' h h' hz
  rw [hf x z h, hf x' z' h', hz]

/-! ## Theorem 3.1 -/

theorem holds_zero_iff (hT : TwoParts step σ₁ σ₂) : Holds step σ₁ σ₂ 0 ↔ IsCoarsening σ₂ σ₁ := by
  rw [theorem_2_1_a _ _ _ _ _ _ hT 0]
  constructor
  · intro h x y hxy
    exact h x y x y (lag_zero.mpr rfl) (lag_zero.mpr rfl) hxy
  · intro h x x' z z' hx hx' hz
    rw [lag_zero.mp hx, lag_zero.mp hx']
    exact h z z' hz

theorem not_coarsening_of_free (h₁ : IsPart σ₁) (h₂ : IsPart σ₂) (hfree : Free σ₁ σ₂) :
    ¬ IsCoarsening σ₂ σ₁ := by
  intro h
  obtain ⟨x₀, _, _⟩ := h₁.two
  obtain ⟨y, y', hne⟩ := h₂.two
  obtain ⟨x, hx1, hx2⟩ := hfree (σ₁ x₀) (σ₂ y)
  obtain ⟨x', hx1', hx2'⟩ := hfree (σ₁ x₀) (σ₂ y')
  have h' := h x x' (hx1.trans hx1'.symm)
  rw [hx2, hx2'] at h'
  exact hne h'

theorem Free.symm (h : Free σ₁ σ₂) : Free σ₂ σ₁ := fun a b => by
  obtain ⟨x, h1, h2⟩ := h b a
  exact ⟨x, h2, h1⟩

theorem theorem_3_1 : Theorem_3_1.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT
  refine ⟨holds_zero_iff hT, ?_, fun hfree => ⟨?_, ?_⟩⟩
  · rw [holds_zero_iff hT, holds_zero_iff hT.symm]
    exact ⟨fun h x y => ⟨h.1 x y, h.2 x y⟩, fun h => ⟨fun x y => (h x y).mp, fun x y => (h x y).mpr⟩⟩
  · rw [holds_zero_iff hT]
    exact not_coarsening_of_free hT.part₁ hT.part₂ hfree
  · rw [holds_zero_iff hT.symm]
    exact not_coarsening_of_free hT.part₂ hT.part₁ hfree.symm

/-! ## Theorem 2.1 -/

theorem HoldsBy.surjective (hT : TwoParts step σ₁ σ₂) {k : Int} {f : S₁ → S₂}
    (h : HoldsBy step σ₁ σ₂ k f) : Surjective f := by
  intro b
  obtain ⟨x, hx⟩ := hT.part₂.onto b
  obtain ⟨X, hX, h0⟩ := exists_run hT.world x
  refine ⟨σ₁ (X (0 + k)), ?_⟩
  rw [← h.run hX 0, h0, hx]

theorem theorem_2_1_b : Theorem_2_1_b.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k f h
  exact ⟨h.surjective hT, fun q₁ q₂ h₁ h₂ => size_le_of_surj h₁ h₂ (h.surjective hT)⟩

theorem Sealed.path (h : Sealed step σ) :
    ∀ {n : Nat} {x y z : Ω}, σ x = σ y → Path step n x z → ∃ w, Path step n y w ∧ σ w = σ z
  | 0, x, y, z, hxy, hz => by
    have hz : x = z := hz
    exact ⟨y, rfl, by rw [← hz, hxy]⟩
  | n + 1, x, y, z, hxy, ⟨x', hx', hz⟩ => by
    obtain ⟨y', hy', hs⟩ := h x y x' hxy hx'
    obtain ⟨w, hw, hws⟩ := h.path hs.symm hz
    exact ⟨w, ⟨y', hy', hw⟩, hws⟩

theorem theorem_2_1_c : Theorem_2_1_c.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hs k hk ⟨f, hf⟩ x y hxy
  obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le (a := k) (by omega)
  obtain ⟨X, hX, h0⟩ := exists_run hT.world x
  have h1 := hX.path n 0
  rw [h0] at h1
  obtain ⟨w, hw, hws⟩ := hs.path hxy h1
  rw [hf _ _ (lag_natCast.mpr h1), hf _ _ (lag_natCast.mpr hw), hws]

theorem path_of_all (h : ∀ x z, step x z) : ∀ (n : Nat) (x z : Ω), Path step (n + 1) x z
  | 0, x, z => ⟨z, h x z, rfl⟩
  | n + 1, x, z => ⟨x, h x x, path_of_all h n x z⟩

theorem theorem_2_1_e : Theorem_2_1_e.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hall k hk ⟨f, hf⟩
  have hlag : ∀ x z, Lag step k x z := by
    intro x z
    rcases Int.le_total 0 k with h | h
    · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le h
      match n, hk with
      | n + 1, _ => exact lag_natCast.mpr (path_of_all hall n x z)
    · obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (a := -k) (by omega)
      have e : k = -(n : Int) := by omega
      subst e
      match n, hk with
      | n + 1, _ => exact lag_neg.mpr (lag_natCast.mpr (path_of_all hall n z x))
  obtain ⟨x, y, hne⟩ := hT.part₂.two
  exact hne ((hf x x (hlag x x)).trans (hf y x (hlag y x)).symm)

/-! ## Theorem 2.3(a) -/

theorem IsPart.finite (hw : IsWorld step) (h : IsPart σ) : ∃ l : List S, ∀ s, s ∈ l :=
  finite_of_surj hw.finite h.onto

theorem HoldsBy.bijective (hT : TwoParts step σ₁ σ₂) {k l : Int} {f : S₁ → S₂}
    (hf : HoldsBy step σ₁ σ₂ k f) (hg : Holds step σ₂ σ₁ l) : Bijective f := by
  obtain ⟨g, hg⟩ := hg
  exact bij_of_surj_surj (hT.part₁.finite hT.world) (hf.surjective hT) (hg.surjective hT.symm)

theorem theorem_2_3_a : Theorem_2_3_a.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k l f g hf hg
  have hbf := hf.bijective hT ⟨g, hg⟩
  obtain ⟨q, hq⟩ := exists_size (hT.part₁.finite hT.world)
  exact ⟨hbf, hg.bijective hT.symm ⟨f, hf⟩, q, hq, size_of_bij hq hbf⟩

/-! ## Theorem 2.3(d) and (e) -/

/-- With a round trip that is not zero, equal states of part 1 at a time `a` give equal states `|k + l|` steps
later, also in different runs. -/
theorem shift_of_hold (hT : TwoParts step σ₁ σ₂) {k l : Int} (h₁ : Holds step σ₁ σ₂ k)
    (h₂ : Holds step σ₂ σ₁ l) {X Y : Int → Ω} (hX : Run step X) (hY : Run step Y) (a : Int)
    (h : σ₁ (X a) = σ₁ (Y a)) : σ₁ (X (a + (k + l).natAbs)) = σ₁ (Y (a + (k + l).natAbs)) := by
  obtain ⟨f, hf⟩ := h₁
  obtain ⟨g, hg⟩ := h₂
  have hbf := hf.bijective hT ⟨g, hg⟩
  have hbg := hg.bijective hT.symm ⟨f, hf⟩
  -- the state of part 1 is read off its own state one round trip later
  have key : ∀ {Z : Int → Ω}, Run step Z → ∀ t, σ₁ (Z t) = g (f (σ₁ (Z (t + (k + l))))) := by
    intro Z hZ t
    have e : t + l + k = t + (k + l) := by omega
    rw [hg.run hZ t, hf.run hZ (t + l), e]
  rcases Int.le_total 0 (k + l) with h0 | h0
  · have e : a + ((k + l).natAbs : Int) = a + (k + l) := by omega
    rw [e]
    have hX' := key hX a
    have hY' := key hY a
    rw [h, hY'] at hX'
    exact (hbf.1 (hbg.1 hX')).symm
  · have e : a + ((k + l).natAbs : Int) + (k + l) = a := by omega
    rw [key hX, key hY, e, h]

theorem detFuture_of_hold (hT : TwoParts step σ₁ σ₂) {k l : Int} (h₁ : Holds step σ₁ σ₂ k)
    (h₂ : Holds step σ₂ σ₁ l) (hm : k + l ≠ 0) : DetFuture step σ₁ := by
  intro n x z w hz hw
  obtain ⟨X, hX, hX0, hXn⟩ := exists_run_of_path hT.world hz
  obtain ⟨Y, hY, hY0, hYn⟩ := exists_run_of_path hT.world hw
  -- the past of `X`, joined at time 0 to the future of `Y`
  have hZ := hX.glue hY (hX0.trans hY0.symm)
  have hshift : ∀ (j : Nat) (a : Int), a ≤ 0 →
      σ₁ (X (a + ((k + l).natAbs : Int) * j)) =
        σ₁ ((fun t : Int => if t ≤ 0 then X t else Y t) (a + ((k + l).natAbs : Int) * j)) := by
    intro j a ha
    induction j with
    | zero => simp [ha]
    | succ j ih =>
      have e : a + ((k + l).natAbs : Int) * ((j + 1 : Nat) : Int) =
          a + ((k + l).natAbs : Int) * j + (k + l).natAbs := by
        rw [Int.natCast_add, Int.mul_add]; simp; omega
      rw [e]
      exact shift_of_hold hT h₁ h₂ hX hZ _ ih
  have hle : (n : Int) ≤ ((k + l).natAbs : Int) * n := by
    have h := Nat.le_mul_of_pos_left n (show 0 < (k + l).natAbs by omega)
    have h' := Int.ofNat_le.mpr h
    rwa [Int.natCast_mul] at h'
  have h := hshift n ((n : Int) - ((k + l).natAbs : Int) * n) (by omega)
  have e : (n : Int) - ((k + l).natAbs : Int) * n + ((k + l).natAbs : Int) * n = n := by omega
  rw [e, hXn] at h
  rw [h]
  by_cases h0 : (n : Int) ≤ 0
  · have e0 : (n : Int) = 0 := by omega
    rw [e0] at hYn
    simp only [h0, if_true]
    rw [e0, hX0, ← hY0, hYn]
  · simp only [h0, if_false]
    rw [hYn]

/-- If part 1 reads a clock as `u`, a part that it holds at offset `k` reads the clock as `f (u (· + k))`. -/
theorem HoldsBy.reading (hw : IsWorld step) {k : Int} {f : S₁ → S₂} (hf : HoldsBy step σ₁ σ₂ k f) {P : Nat}
    {C : Ω → Int} (hC : IsClock step P C) {u : Int → S₁} (hu : Periodic P u) (hσ₁ : ∀ x, σ₁ x = u (C x))
    (x : Ω) : σ₂ x = f (u (C x + k)) := by
  obtain ⟨X, hX, h0⟩ := exists_run hw x
  have h1 := hf.run hX 0
  have h2 := hC.run hX 0 k
  rw [h0] at h1 h2
  rw [h1, hσ₁, hu.eq_of_dvd h2]

/-- Theorem 2.3(d) in the form in which the other files use it: `u` is the sequence of part 1 along the phase. -/
theorem reading_of_hold (hT : TwoParts step σ₁ σ₂) {k l : Int} {f : S₁ → S₂}
    (hf : HoldsBy step σ₁ σ₂ k f) (h₂ : Holds step σ₂ σ₁ l) (hm : k + l ≠ 0) {d : Nat} {D : Ω → Int}
    (hD : IsPhase step d D) :
    ∃ u : Int → S₁, Periodic d u ∧ (∀ x, σ₁ x = u (D x)) ∧ ∀ x, σ₂ x = f (u (D x + k)) := by
  have hdet := detFuture_of_hold hT ⟨f, hf⟩ h₂ hm
  obtain ⟨u, hu, hσ⟩ := exists_reading hD.2 fun x y h => phase_of_detFuture hT.world hdet hD h
  exact ⟨u, hu, hσ, hf.reading hT.world hD.2 hu hσ⟩

theorem theorem_2_3_d : Theorem_2_3_d.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k l f hf h₂ hm
  have hper : ∀ {d : Nat} {u : Int → S₁}, Periodic d u → Periodic d (fun c => f (u (c + k))) := by
    intro d u hu c
    have e : c + d + k = c + k + d := by omega
    show f (u (c + d + k)) = f (u (c + k))
    rw [e, hu]
  obtain ⟨d₀, D₀, hD₀⟩ := exists_phase hT.world
  obtain ⟨u₀, hu₀, h₀₁, h₀₂⟩ := reading_of_hold hT hf h₂ hm hD₀
  refine ⟨fun d D hD => ?_, no_news_of_reading hD₀.2 hu₀ h₀₁, no_news_of_reading hD₀.2 (hper hu₀) h₀₂⟩
  obtain ⟨u, hu, hσ₁, hσ₂⟩ := reading_of_hold hT hf h₂ hm hD
  have hu₂ := hper hu
  refine ⟨⟨u, fun c => f (u (c + k)), hu, hu₂, hσ₁, hσ₂, fun c => rfl⟩, fun X hX t => ?_, fun x z w hz hw => ?_⟩
  · have h1 := hD.2.run hX t d
    have h2 : (d : Int) ∣ D (X (t + d)) - D (X t) := cong_trans h1 ⟨1, by omega⟩
    exact ⟨by rw [hσ₁, hσ₁, hu.eq_of_dvd h2], by rw [hσ₂, hσ₂]; exact hu₂.eq_of_dvd h2⟩
  · have h2 := cong_trans (hD.2.tick x z hz) (cong_symm (hD.2.tick x w hw))
    exact ⟨h2, by rw [hσ₁, hσ₁, hu.eq_of_dvd h2], by rw [hσ₂, hσ₂]; exact hu₂.eq_of_dvd h2⟩

theorem theorem_2_3_e : Theorem_2_3_e.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hper k l hm ⟨⟨f, hf⟩, h₂⟩
  obtain ⟨d, D, hD⟩ := exists_phase hT.world
  have hd : d = 1 := period_unique hD.1 hper
  subst hd
  obtain ⟨u, hu, hσ₁, _⟩ := reading_of_hold hT hf h₂ hm hD
  obtain ⟨x, y, hne⟩ := hT.part₁.two
  apply hne
  rw [hσ₁, hσ₁]
  exact hu.eq_of_dvd ⟨D x - D y, by omega⟩

/-! ## Shifts of a sequence that respect its values -/

/-- `ShiftOK u j`: the value of `u` at `c + j` is a function of its value at `c`. -/
def ShiftOK (u : Int → S) (j : Int) : Prop :=
  ∀ c c', u c = u c' → u (c + j) = u (c' + j)

theorem ShiftOK.add {u : Int → S} {i j : Int} (hi : ShiftOK u i) (hj : ShiftOK u j) : ShiftOK u (i + j) := by
  intro c c' h
  have h' := hj _ _ (hi c c' h)
  have e : ∀ a : Int, a + i + j = a + (i + j) := fun a => by omega
  rwa [e, e] at h'

theorem ShiftOK.mul_nat {u : Int → S} {j : Int} (hj : ShiftOK u j) : ∀ n : Nat, ShiftOK u (j * n)
  | 0 => fun c c' h => by simpa using h
  | n + 1 => by
    have e : j * ((n + 1 : Nat) : Int) = j * n + j := by rw [Int.natCast_add, Int.mul_add]; simp
    rw [e]
    exact (hj.mul_nat n).add hj

theorem ShiftOK.neg {P : Nat} (hP : 1 ≤ P) {u : Int → S} (hu : Periodic P u) {j : Int} (hj : ShiftOK u j) :
    ShiftOK u (-j) := by
  obtain ⟨n, rfl⟩ : ∃ n, P = n + 1 := ⟨P - 1, by omega⟩
  intro c c' h
  -- `-j ≡ n j` modulo the period `n + 1`
  have h' := hj.mul_nat n c c' h
  have e : ∀ a : Int, u (a + j * n) = u (a + -j) := by
    intro a
    refine hu.eq_of_dvd ⟨j, ?_⟩
    rw [Int.natCast_add, Int.add_mul, Int.mul_comm j n]
    simp
    omega
  rwa [e, e] at h'

theorem ShiftOK.of_period {P : Nat} {u : Int → S} (hu : Periodic P u) : ShiftOK u P := by
  intro c c' h
  rw [hu, hu, h]

theorem ShiftOK.all_of_one {P : Nat} (hP : 1 ≤ P) {u : Int → S} (hu : Periodic P u) (h : ShiftOK u 1)
    (j : Int) : ShiftOK u j := by
  rcases Int.le_total 0 j with hj | hj
  · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le hj
    simpa using h.mul_nat n
  · obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (a := -j) (by omega)
    have h' := (h.mul_nat n).neg hP hu
    have e : -((1 : Int) * n) = j := by omega
    rwa [e] at h'

/-! ## Theorem 2.3(f) and (g) -/

theorem sameDivision_of_sealed (hT : TwoParts step σ₁ σ₂) {k l : Int} (h₁ : Holds step σ₁ σ₂ k)
    (h₂ : Holds step σ₂ σ₁ l) (hm : k + l ≠ 0) (hs : Sealed step σ₂) : SameDivision σ₁ σ₂ := by
  obtain ⟨f, hf⟩ := h₁
  obtain ⟨d, D, hD⟩ := exists_phase hT.world
  obtain ⟨u, hu, hσ₁, hσ₂⟩ := reading_of_hold hT hf h₂ hm hD
  have hinj := (hf.bijective hT h₂).1
  -- the sequence of part 2
  let v : Int → S₂ := fun c => f (u (c + k))
  have hv : Periodic d v := by
    intro c
    have e : c + d + k = c + k + d := by omega
    show f (u (c + d + k)) = f (u (c + k))
    rw [e, hu]
  have hone : ShiftOK v 1 := by
    intro c c' h
    obtain ⟨x, hx⟩ := hD.2.onto c
    obtain ⟨y, hy⟩ := hD.2.onto c'
    have hxy : σ₂ x = σ₂ y := by
      rw [hσ₂, hσ₂]
      exact (hv.eq_of_dvd hx).trans (h.trans (hv.eq_of_dvd hy).symm)
    obtain ⟨z, hz⟩ := hT.world.exists_next x
    obtain ⟨w, hw, hwz⟩ := hs x y z hxy hz
    rw [hσ₂, hσ₂] at hwz
    have next : ∀ {a b : Ω} {c : Int}, step a b → (d : Int) ∣ D a - c → v (D b) = v (c + 1) := by
      intro a b c hab hac
      refine hv.eq_of_dvd ?_
      have h1 := Int.dvd_add (hD.2.tick a b hab) hac
      have e : D b - (D a + 1) + (D a - c) = D b - (c + 1) := by omega
      rwa [e] at h1
    exact (next hz hx).symm.trans (hwz.symm.trans (next hw hy))
  have hall := ShiftOK.all_of_one hD.2.pos hv hone
  have e1 : ∀ c, v (c + -k) = f (u c) := by
    intro c
    have e : c + -k + k = c := by omega
    show f (u (c + -k + k)) = f (u c)
    rw [e]
  intro x y
  rw [hσ₁, hσ₁, hσ₂, hσ₂]
  constructor
  · intro h
    have h1 : v (D x + -k) = v (D y + -k) := by rw [e1, e1, h]
    have h2 := hall k _ _ h1
    have e2 : ∀ a : Int, a + -k + k = a := fun a => by omega
    rw [e2, e2] at h2
    exact h2
  · intro h
    have h1 := hall (-k) (D x) (D y) h
    rw [e1, e1] at h1
    exact hinj h1

theorem theorem_2_3_f : Theorem_2_3_f.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT k l h₁ h₂ hm hne
  refine ⟨fun hs => hne ?_, fun hs => hne (sameDivision_of_sealed hT h₁ h₂ hm hs)⟩
  have h := sameDivision_of_sealed hT.symm h₂ h₁ (by omega) hs
  exact fun x y => (h x y).symm

theorem theorem_2_3_g : Theorem_2_3_g.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT P C u₁ f k hC hu hf hσ₁ hσ₂
  have hlag : ∀ {n : Int} {x z : Ω}, Lag step n x z → (P : Int) ∣ C z - (C x + n) := by
    intro n x z h
    obtain ⟨X, hX, rfl, rfl⟩ := (lag_iff_run hT.world).mp h
    have h1 := hC.run hX 0 n
    rwa [Int.zero_add] at h1
  have hk : HoldsBy step σ₁ σ₂ k f := by
    intro x z h
    rw [hσ₂, hσ₁, hu.eq_of_dvd (hlag h)]
  have hl : ∀ l : Int, (∃ φ : S₁ → S₁, ∀ c, u₁ (c + k + l) = φ (u₁ c)) → Holds step σ₂ σ₁ l := by
    rintro l ⟨φ, hφ⟩
    have hsurj : Surjective φ := by
      intro s
      obtain ⟨x, rfl⟩ := hT.part₁.onto s
      refine ⟨u₁ (C x - k - l), ?_⟩
      have e : C x - k - l + k + l = C x := by omega
      rw [← hφ, e, hσ₁]
    have hinj := inj_of_surj (hT.part₁.finite hT.world) hsurj
    refine Holds.of_criterion hT.symm fun x x' z z' h h' hz => ?_
    rw [hσ₂, hσ₂] at hz
    have e1 : ∀ {x z : Ω}, Lag step l x z → u₁ (C z + k) = φ (u₁ (C x)) := by
      intro x z h
      rw [← hφ]
      refine hu.eq_of_dvd ?_
      have h1 := hlag h
      have e : C z - (C x + l) = C z + k - (C x + k + l) := by omega
      rwa [e] at h1
    have h1 := hf.1 hz
    rw [e1 h, e1 h'] at h1
    rw [hσ₁, hσ₁]
    exact hinj h1
  refine ⟨⟨f, hk⟩, hl, fun l hPl => hl l ⟨id, fun c => ?_⟩⟩
  refine hu.eq_of_dvd ?_
  have e : c + k + l - c = k + l := by omega
  rwa [e]

end MutualImages
