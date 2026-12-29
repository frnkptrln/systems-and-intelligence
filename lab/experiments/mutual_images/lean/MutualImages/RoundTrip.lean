import MutualImages.Sequences
import MutualImages.Cycle

/-!
# Theorems 2.6, 2.5(a) and 2.4

By 2.3(d) both parts read the phase through one sequence `u` and its shift by `k`. Which offsets are possible is
then a question about `u` alone (`holds_iff_of_reading`), and `Sequences.lean` answers it.
-/

namespace MutualImages

open Function

universe u

variable {Ω S S₁ S₂ : Type u} {step : Ω → Ω → Prop} {σ : Ω → S} {σ₁ : Ω → S₁} {σ₂ : Ω → S₂}

/-! ## Holding and self-lags for readings of a clock -/

/-- For two readings `u₁`, `u₂` of one clock: part 1 holds part 2 at offset `n` iff `u₂ c` is a function of
`u₁ (c + n)`. -/
theorem holds_iff_of_reading (hT : TwoParts step σ₁ σ₂) {P : Nat} {C : Ω → Int} (hC : IsClock step P C)
    {u₁ : Int → S₁} {u₂ : Int → S₂} (hu₁ : Periodic P u₁) (hu₂ : Periodic P u₂)
    (hσ₁ : ∀ x, σ₁ x = u₁ (C x)) (hσ₂ : ∀ x, σ₂ x = u₂ (C x)) (n : Int) :
    Holds step σ₁ σ₂ n ↔ ∀ c c', u₁ (c + n) = u₁ (c' + n) → u₂ c = u₂ c' := by
  constructor
  · rintro ⟨f, hf⟩
    have key : ∀ c, u₂ c = f (u₁ (c + n)) := by
      intro c
      obtain ⟨x, hx⟩ := hC.onto c
      obtain ⟨X, hX, h0⟩ := exists_run hT.world x
      have h1 := hf.run hX 0
      have h2 := hC.run hX 0 n
      rw [h0] at h1 h2
      have h3 : (P : Int) ∣ C (X (0 + n)) - (c + n) := by
        have h4 := Int.dvd_add h2 hx
        have e : C (X (0 + n)) - (C x + n) + (C x - c) = C (X (0 + n)) - (c + n) := by omega
        rwa [e] at h4
      rw [← hu₂.eq_of_dvd hx, ← hσ₂, h1, hσ₁, hu₁.eq_of_dvd h3]
    intro c c' h
    rw [key, key, h]
  · intro h
    refine Holds.of_criterion hT fun x x' z z' hx hx' hz => ?_
    have hlag : ∀ {x z : Ω}, Lag step n x z → (P : Int) ∣ C z - (C x + n) := by
      intro x z hxz
      obtain ⟨X, hX, rfl, rfl⟩ := (lag_iff_run hT.world).mp hxz
      have h1 := hC.run hX 0 n
      rwa [Int.zero_add] at h1
    rw [hσ₂, hσ₂]
    apply h
    rw [← hu₁.eq_of_dvd (hlag hx), ← hu₁.eq_of_dvd (hlag hx'), ← hσ₁, ← hσ₁, hz]

/-- A part that reads a clock holds itself at the offset `-j` iff the shift by `j` respects its sequence. -/
theorem holds_self_iff (hw : IsWorld step) (hσ : IsPart σ) {P : Nat} {C : Ω → Int} (hC : IsClock step P C)
    {u : Int → S} (hu : Periodic P u) (h : ∀ x, σ x = u (C x)) (j : Int) :
    Holds step σ σ (-j) ↔ ShiftOK u j := by
  rw [holds_iff_of_reading ⟨hw, hσ, hσ⟩ hC hu hu h h]
  constructor
  · intro h1 c c' hc
    apply h1
    have e : ∀ a : Int, a + j + -j = a := fun a => by omega
    rw [e, e, hc]
  · intro h1 c c' hc
    have h2 := h1 _ _ hc
    have e : ∀ a : Int, a + -j + j = a := fun a => by omega
    rwa [e, e] at h2

theorem isSelfLag_of_reading (hw : IsWorld step) (hσ : IsPart σ) {P : Nat} {C : Ω → Int}
    (hC : IsClock step P C) {u : Int → S} (hu : Periodic P u) (h : ∀ x, σ x = u (C x)) {p : Nat}
    (hp1 : 1 ≤ p) (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) : IsSelfLag step σ p := by
  refine ⟨hp1, (holds_self_iff hw hσ hC hu h p).mpr ((hp p).mpr (Int.dvd_refl _)), fun j hj hj' => ?_⟩
  have h1 := (hp j).mp ((holds_self_iff hw hσ hC hu h j).mp hj')
  exact Nat.le_of_dvd hj (Int.ofNat_dvd.mp h1)

theorem IsSelfLag.unique {p p' : Nat} (h : IsSelfLag step σ p) (h' : IsSelfLag step σ p') : p = p' :=
  Nat.le_antisymm (h.2.2 p' h'.1 h'.2.1) (h'.2.2 p h.1 h.2.1)

theorem natAbs_dvd {p : Nat} {m : Int} (h : (p : Int) ∣ m) : p ∣ m.natAbs := by
  have h' := Int.natAbs_dvd_natAbs.mpr h
  rwa [Int.natAbs_natCast] at h'

/-! ## Theorem 2.6 -/

/-- What the hypotheses of 2.6 say about the sequence `u` of part 1: every pair of values occurs at two positions
that are `k` apart, and the round trip is a multiple of the least self-determining lag `p`. -/
theorem free_reading (hT : TwoParts step σ₁ σ₂) (hfree : Free σ₁ σ₂) {k l : Int} (h₁ : Holds step σ₁ σ₂ k)
    (h₂ : Holds step σ₂ σ₁ l) (hm : k + l ≠ 0) :
    ∃ (d : Nat) (u : Int → S₁) (p : Nat), 1 ≤ d ∧ Periodic d u ∧ 1 ≤ p ∧
      (∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) ∧ IsSelfLag step σ₁ p ∧ (p : Int) ∣ k + l ∧
      ∀ a a', ∃ c, u c = a ∧ u (c + k) = a' := by
  obtain ⟨f, hf⟩ := h₁
  have hbf := hf.bijective hT h₂
  obtain ⟨d, D, hD⟩ := exists_phase hT.world
  obtain ⟨u, hu, hσ₁, hσ₂⟩ := reading_of_hold hT hf h₂ hm hD
  obtain ⟨p, hp1, hp⟩ := exists_lag hD.2.pos hu
  have hu₂ : Periodic d (fun c => f (u (c + k))) := by
    intro c
    have e : c + d + k = c + k + d := by omega
    show f (u (c + d + k)) = f (u (c + k))
    rw [e, hu]
  refine ⟨d, u, p, hD.2.pos, hu, hp1, hp, isSelfLag_of_reading hT.world hT.part₁ hD.2 hu hσ₁ hp1 hp, ?_, ?_⟩
  · have h3 := (holds_iff_of_reading hT.symm hD.2 hu₂ hu hσ₂ hσ₁ l).mp h₂
    have h4 : ShiftOK u (-(k + l)) := by
      intro c c' h
      apply h3
      have e : ∀ a : Int, a + -(k + l) + l + k = a := fun a => by omega
      show f (u (c + -(k + l) + l + k)) = f (u (c' + -(k + l) + l + k))
      rw [e, e, h]
    exact Int.dvd_neg.mp ((hp _).mp h4)
  · intro a a'
    obtain ⟨x, hx1, hx2⟩ := hfree a (f a')
    refine ⟨D x, by rw [← hσ₁, hx1], hbf.1 ?_⟩
    rw [← hσ₂, hx2]

theorem theorem_2_6_a : Theorem_2_6_a.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hfree k l q h₁ h₂ hm hq
  obtain ⟨d, u, p, hd, hu, hp1, hp, hself, hdvd, hpairs⟩ := free_reading hT hfree h₁ h₂ hm
  have hle := size_le_lag hp hp1 hpairs hq
  exact ⟨Nat.le_trans hle (Nat.le_of_dvd (by omega) (natAbs_dvd hdvd)), p, hself, hdvd, hle⟩

theorem theorem_2_6_b : Theorem_2_6_b.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hfree k l q h₁ h₂ hm hq hcase
  obtain ⟨d, u, p, hd, hu, hp1, hp, hself, hdvd, hpairs⟩ := free_reading hT hfree h₁ h₂ hm
  have hle := size_le_lag hp hp1 hpairs hq
  have hpq : p = q := by
    rcases hcase with h | h
    · have h1 := Nat.le_of_dvd (by omega) (natAbs_dvd hdvd)
      omega
    · exact hself.unique h
  subst hpq
  obtain ⟨x, y, hne⟩ := hT.part₁.two
  obtain ⟨h, hh, hk⟩ := parity_of_lag_eq hp hp1 hd hu hpairs hq hne
  refine ⟨h, hh, hk, ?_⟩
  have h1 := Int.dvd_sub (Int.dvd_sub hdvd hk) (Int.dvd_refl (p : Int))
  have e : k + l - (k - h) - p = l - h := by omega
  rwa [e] at h1

/-! ## Theorem 2.5(a) -/

theorem theorem_2_5_a : Theorem_2_5_a.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hcl k l h₁ h₂ hm
  obtain ⟨f, hf⟩ := h₁
  obtain ⟨d, D, hD⟩ := exists_phase hT.world
  obtain ⟨u, hu, hσ₁, hσ₂⟩ := reading_of_hold hT hf h₂ hm hD
  have hcyc : IsCycle step d := by
    refine cycle_of_clock hT.world hD.2 fun x y h => hcl.2 x y ?_ ?_
    · rw [hσ₁, hσ₁, hu.eq_of_dvd h]
    · rw [hσ₂, hσ₂, hu.eq_of_dvd (a := D x + k) (b := D y + k) (by
        have e : D x + k - (D y + k) = D x - D y := by omega
        rwa [e])]
  obtain ⟨q, hq⟩ := exists_size (hT.part₁.finite hT.world)
  have hq₂ := size_of_bij hq (hf.bijective hT h₂)
  refine ⟨q, hq, hq₂, ?_⟩
  have hpair : Bijective (fun x => (σ₁ x, σ₂ x)) := by
    refine ⟨fun x y h => hcl.2 x y (Prod.mk.inj h).1 (Prod.mk.inj h).2, fun ⟨a, b⟩ => ?_⟩
    obtain ⟨x, h1, h2⟩ := hcl.1 a b
    exact ⟨x, Prod.ext h1 h2⟩
  have hsize := size_unique (size_of_bij hcyc.size hpair) (size_prod hq hq₂)
  rwa [hsize] at hcyc

/-! ## Theorem 2.4 -/

theorem exists_bool_names (h : Size S 2) : ∃ e : S → Bool, Bijective e := by
  classical
  obtain ⟨l, hnd, hlen, hmem⟩ := h
  match l, hlen with
  | [a, b], _ =>
    have hab : a ≠ b := by
      intro h
      subst h
      exact (List.nodup_cons.mp hnd).1 List.mem_cons_self
    have hcases : ∀ s, s = a ∨ s = b := by
      intro s
      have h := hmem s
      simpa using h
    refine ⟨fun s => if s = a then true else false, fun s t h => ?_, fun t => ?_⟩
    · have h : (if s = a then true else false) = if t = a then true else false := h
      rcases hcases s with rfl | rfl <;> rcases hcases t with rfl | rfl <;> simp_all
    · cases t
      · exact ⟨b, if_neg (Ne.symm hab)⟩
      · exact ⟨a, if_pos rfl⟩

theorem exists_inverse {α β : Type _} {f : α → β} (hf : Bijective f) :
    ∃ g : β → α, (∀ a, g (f a) = a) ∧ ∀ b, f (g b) = b := by
  classical
  have h : ∀ b, f (Classical.choose (hf.2 b)) = b := fun b => Classical.choose_spec (hf.2 b)
  exact ⟨fun b => Classical.choose (hf.2 b), fun a => hf.1 (h (f a)), h⟩

theorem Path.invariant {Q : Ω → Prop} (h : ∀ x z, step x z → Q x → Q z) :
    ∀ {n : Nat} {x z : Ω}, Path step n x z → Q x → Q z
  | 0, _, _, hn, hx => (show _ = _ from hn) ▸ hx
  | _ + 1, _, _, ⟨y, hy, hn⟩, hx => Path.invariant h hn (h _ y hy hx)

/-- A property that every step preserves and that holds in one state holds in all. -/
theorem IsWorld.invariant (hw : IsWorld step) {Q : Ω → Prop} (h : ∀ x z, step x z → Q x → Q z) {x : Ω}
    (hx : Q x) (z : Ω) : Q z := by
  obtain ⟨n, _, hn⟩ := hw.irreducible x z
  exact hn.invariant h hx

theorem theorem_2_4 : Theorem_2_4.{u} := by
  intro Ω S₁ S₂ step σ₁ σ₂ hT hfree h₁ h₂
  obtain ⟨f, hf⟩ := h₁
  obtain ⟨g, hg⟩ := h₂
  have hbf := hf.bijective hT ⟨g, hg⟩
  have hbg := hg.bijective hT.symm ⟨f, hf⟩
  obtain ⟨q, hq⟩ := exists_size (hT.part₁.finite hT.world)
  have hq2 : q = 2 := by
    have h := (theorem_2_6_a _ _ _ _ _ _ hT hfree 1 1 q ⟨f, hf⟩ ⟨g, hg⟩ (by omega) hq).1
    obtain ⟨x, y, hne⟩ := hT.part₁.two
    have h' := two_le_size hq hne
    have e : ((1 : Int) + 1).natAbs = 2 := rfl
    omega
  subst hq2
  refine ⟨?_, fun e₁ e₂ he₁ he₂ => ?_⟩
  · obtain ⟨e₁, he₁⟩ := exists_bool_names hq
    obtain ⟨e₂, he₂⟩ := exists_bool_names (size_of_bij hq hbf)
    exact ⟨e₁, e₂, he₁, he₂⟩
  -- the step in the new names: `a' = F b`, `b' = G a`
  obtain ⟨f', hf', _⟩ := exists_inverse hbf
  obtain ⟨g', hg', _⟩ := exists_inverse hbg
  obtain ⟨n₁, hn₁, hn₁'⟩ := exists_inverse he₁
  obtain ⟨n₂, hn₂, hn₂'⟩ := exists_inverse he₂
  let F : Bool → Bool := fun b => e₁ (f' (n₂ b))
  let G : Bool → Bool := fun a => e₂ (g' (n₁ a))
  have hF : ∀ x z, step x z → e₁ (σ₁ z) = F (e₂ (σ₂ x)) := by
    intro x z h
    show e₁ (σ₁ z) = e₁ (f' (n₂ (e₂ (σ₂ x))))
    rw [hn₂, hf x z (lag_natCast (n := 1).mpr (Path.one h)), hf']
  have hG : ∀ x z, step x z → e₂ (σ₂ z) = G (e₁ (σ₁ x)) := by
    intro x z h
    show e₂ (σ₂ z) = e₂ (g' (n₁ (e₁ (σ₁ x))))
    rw [hn₁, hg x z (lag_natCast (n := 1).mpr (Path.one h)), hg']
  -- every pair of names occurs, so no pair can be a fixed point
  have hocc : ∀ a b, ∃ x, e₁ (σ₁ x) = a ∧ e₂ (σ₂ x) = b := by
    intro a b
    obtain ⟨x, h1, h2⟩ := hfree (n₁ a) (n₂ b)
    exact ⟨x, by rw [h1, hn₁'], by rw [h2, hn₂']⟩
  have hfix : ∀ a b, F b = a → G a = b → False := by
    intro a b h1 h2
    obtain ⟨x, hx1, hx2⟩ := hocc a b
    obtain ⟨y, hy1, _⟩ := hocc (!a) b
    have h := hT.world.invariant (Q := fun x => e₁ (σ₁ x) = a ∧ e₂ (σ₂ x) = b)
      (fun x z hxz h => ⟨by rw [hF x z hxz, h.2, h1], by rw [hG x z hxz, h.1, h2]⟩) ⟨hx1, hx2⟩ y
    rw [hy1] at h
    cases a <;> simp at h
  -- the four cases for the injective maps `F` and `G`
  have hFinj : F true ≠ F false := by
    intro h
    obtain ⟨x, hx1, hx2⟩ := hocc true true
    obtain ⟨y, hy1, hy2⟩ := hocc true false
    obtain ⟨z, hz⟩ := hT.world.exists_next x
    obtain ⟨w, hw⟩ := hT.world.exists_next y
    have h1 := hF x z hz
    have h2 := hF y w hw
    rw [hx2] at h1
    rw [hy2, ← h, ← h1] at h2
    have h3 := hf y w (lag_natCast (n := 1).mpr (Path.one hw))
    rw [he₁.1 h2, ← hf x z (lag_natCast (n := 1).mpr (Path.one hz))] at h3
    rw [h3, hx2] at hy2
    exact Bool.noConfusion hy2
  have hGinj : G true ≠ G false := by
    intro h
    obtain ⟨x, hx1, hx2⟩ := hocc true true
    obtain ⟨y, hy1, hy2⟩ := hocc false true
    obtain ⟨z, hz⟩ := hT.world.exists_next x
    obtain ⟨w, hw⟩ := hT.world.exists_next y
    have h1 := hG x z hz
    have h2 := hG y w hw
    rw [hx1] at h1
    rw [hy1, ← h, ← h1] at h2
    have h3 := hg y w (lag_natCast (n := 1).mpr (Path.one hw))
    rw [he₂.1 h2, ← hg x z (lag_natCast (n := 1).mpr (Path.one hz))] at h3
    rw [h3, hx1] at hy1
    exact Bool.noConfusion hy1
  have hFcases : (∀ b, F b = b) ∨ (∀ b, F b = !b) := by
    cases ht : F true <;> cases hf : F false <;> simp_all
  have hGcases : (∀ b, G b = b) ∨ (∀ b, G b = !b) := by
    cases ht : G true <;> cases hf : G false <;> simp_all
  rcases hFcases with hF' | hF' <;> rcases hGcases with hG' | hG'
  · exact (hfix true true (hF' _) (hG' _)).elim
  · exact Or.inl fun x z h => ⟨by rw [hF x z h, hF'], by rw [hG x z h, hG']⟩
  · exact Or.inr fun x z h => ⟨by rw [hF x z h, hF'], by rw [hG x z h, hG']⟩
  · exact (hfix true false (hF' _) (hG' _)).elim

end MutualImages
