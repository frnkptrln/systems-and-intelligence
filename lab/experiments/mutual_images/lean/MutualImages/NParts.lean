import MutualImages.RoundTrip

/-!
# Theorems 7.1, 7.3 and the three bits of 7.4

`theorem_7_4_three_bits` rests on a finite check (`collision_check`, by `decide`): for a sequence of 8 bits whose
second half is the negation of the first, and for any two offsets, two of the 8 positions show the same three bits.
-/

namespace MutualImages

open Function

universe u

variable {Ω : Type u} {N : Nat} {S : Fin N → Type u} {step : Ω → Ω → Prop} {σ : (i : Fin N) → Ω → S i}
  {k : Fin N → Fin N → Int}

theorem AllHoldEachOther.two (h : AllHoldEachOther step σ k) (i j : Fin N) : TwoParts step (σ i) (σ j) :=
  ⟨h.world, h.part i, h.part j⟩

/-! ## Theorem 7.1 -/

/-- Every part is a function of the phase. -/
theorem AllHoldEachOther.exists_seq (h : AllHoldEachOther step σ k) {d : Nat} {D : Ω → Int}
    (hD : IsPhase step d D) (i₀ : Fin N) : ∃ s : Int → S i₀, Periodic d s ∧ ∀ x, σ i₀ x = s (D x) := by
  obtain ⟨i, j, hij, hm⟩ := h.roundTrip
  obtain ⟨f, hf⟩ := h.holds i j hij
  obtain ⟨u, hu, hσ, _⟩ := reading_of_hold (h.two i j) hf (h.holds j i (Ne.symm hij)) hm hD
  by_cases h0 : i = i₀
  · subst h0
    exact ⟨u, hu, hσ⟩
  · obtain ⟨f₀, hf₀⟩ := h.holds i i₀ h0
    refine ⟨fun c => f₀ (u (c + k i i₀)), fun c => ?_, hf₀.reading h.world hD.2 hu hσ⟩
    have e : c + d + k i i₀ = c + k i i₀ + d := by omega
    show f₀ (u (c + d + k i i₀)) = f₀ (u (c + k i i₀))
    rw [e, hu]

theorem shiftOK_rename {A B : Type u} {s : Int → A} {r : A → B} (hr : Injective r) (t n : Int) :
    ShiftOK (fun c => r (s (c + t))) n ↔ ShiftOK s n := by
  constructor
  · intro h c c' hc
    have e1 : ∀ a : Int, a - t + t = a := fun a => by omega
    have e2 : ∀ a : Int, a - t + n + t = a + n := fun a => by omega
    have h1 := h (c - t) (c' - t) (by show r (s (c - t + t)) = r (s (c' - t + t)); rw [e1, e1, hc])
    have h2 : r (s (c - t + n + t)) = r (s (c' - t + n + t)) := h1
    rw [e2, e2] at h2
    exact hr h2
  · intro h c c' hc
    have h1 := h _ _ (hr hc)
    have e : ∀ a : Int, a + n + t = a + t + n := fun a => by omega
    show r (s (c + n + t)) = r (s (c' + n + t))
    rw [e, e, h1]

theorem theorem_7_1 : Theorem_7_1.{u} := by
  classical
  intro N Ω S step σ k h d D hD i₀
  obtain ⟨s, hs, hσ⟩ := h.exists_seq hD i₀
  -- the position and the renaming of each part
  have hex : ∀ j, ∃ (t : Int) (r : S i₀ → S j), (j = i₀ → t = 0) ∧ (j ≠ i₀ → t = k i₀ j) ∧ Bijective r ∧
      ∀ x, σ j x = r (s (D x + t)) := by
    intro j
    by_cases hj : j = i₀
    · subst hj
      exact ⟨0, id, fun _ => rfl, fun h => absurd rfl h, ⟨fun _ _ h => h, fun b => ⟨b, rfl⟩⟩, fun x => by
        rw [Int.add_zero]; exact hσ x⟩
    · obtain ⟨f, hf⟩ := h.holds i₀ j (Ne.symm hj)
      exact ⟨k i₀ j, f, fun h => absurd h hj, fun _ => rfl, hf.bijective (h.two i₀ j) (h.holds j i₀ hj),
        hf.reading h.world hD.2 hs hσ⟩
  let θ : Fin N → Int := fun j => Classical.choose (hex j)
  have hθ := fun j => Classical.choose_spec (hex j)
  let r : (j : Fin N) → S i₀ → S j := fun j => Classical.choose (hθ j)
  have hr : ∀ j, (j = i₀ → θ j = 0) ∧ (j ≠ i₀ → θ j = k i₀ j) ∧ Bijective (r j) ∧
      ∀ x, σ j x = r j (s (D x + θ j)) := fun j => Classical.choose_spec (hθ j)
  obtain ⟨p, hp1, hp⟩ := exists_lag hD.2.pos hs
  have hper : ∀ j, Periodic d (fun c => r j (s (c + θ j))) := by
    intro j c
    have e : c + d + θ j = c + θ j + d := by omega
    show r j (s (c + d + θ j)) = r j (s (c + θ j))
    rw [e, hs]
  refine ⟨s, θ, r, p, hs, fun j => (hr j).2.2.1, fun j => (hr j).2.2.2, (hr i₀).1 rfl, fun j => (hr j).2.1,
    fun j => ?_, fun i j n => ?_⟩
  · refine isSelfLag_of_reading h.world (h.part j) hD.2 (hper j) (hr j).2.2.2 hp1 fun n => ?_
    rw [shiftOK_rename (hr j).2.2.1.1, hp]
  · rw [holds_iff_of_reading (h.two i j) hD.2 (hper i) (hper j) (hr i).2.2.2 (hr j).2.2.2]
    have h1 : (∀ c c', r i (s (c + n + θ i)) = r i (s (c' + n + θ i)) → r j (s (c + θ j)) = r j (s (c' + θ j))) ↔
        ShiftOK s (θ j - θ i - n) := by
      constructor
      · intro h1 c c' hc
        have e1 : ∀ a : Int, a - n - θ i + n + θ i = a := fun a => by omega
        have e2 : ∀ a : Int, a - n - θ i + θ j = a + (θ j - θ i - n) := fun a => by omega
        have h2 := h1 (c - n - θ i) (c' - n - θ i) (by rw [e1, e1, hc])
        rw [e2, e2] at h2
        exact (hr j).2.2.1.1 h2
      · intro h1 c c' hc
        have h2 := h1 _ _ ((hr i).2.2.1.1 hc)
        have e : ∀ a : Int, a + n + θ i + (θ j - θ i - n) = a + θ j := fun a => by omega
        rw [e, e] at h2
        rw [h2]
    refine h1.trans ((hp _).trans ?_)
    have e : θ j - θ i - n = -(n - (θ j - θ i)) := by omega
    rw [e, Int.dvd_neg]

/-! ## Theorem 7.3 -/

/-- What 7.1 says about a closed world: the phase numbers all world states, there are `d = q^N` of them, and
`q^(N-1) ≤ p`. -/
theorem closed_world (h : AllHoldEachOther step σ k) (hcl : ClosedAll σ) (i₀ : Fin N) :
    ∃ (d : Nat) (D : Ω → Int) (s : Int → S i₀) (θ : Fin N → Int) (r : (j : Fin N) → S i₀ → S j) (p q : Nat),
      IsClock step d D ∧ (∀ x y, (d : Int) ∣ D x - D y → x = y) ∧ Periodic d s ∧ (∀ j, Bijective (r j)) ∧
      (∀ j x, σ j x = r j (s (D x + θ j))) ∧ (∀ j, IsSelfLag step (σ j) p) ∧
      (∀ i j n, Holds step (σ i) (σ j) n ↔ (p : Int) ∣ n - (θ j - θ i)) ∧
      (∀ j, Size (S j) q) ∧ d = q ^ N ∧ q ^ (N - 1) ≤ p ∧ p ∣ d := by
  obtain ⟨d, D, hD⟩ := exists_phase h.world
  obtain ⟨s, θ, r, p, hs, hr, hσ, hθ0, _, hself, hholds⟩ := theorem_7_1 N Ω S step σ k h d D hD i₀
  have hshift : ∀ {i i' t : Int}, (d : Int) ∣ i - i' → s (i + t) = s (i' + t) := by
    intro i i' t hi
    refine hs.eq_of_dvd ?_
    have e : i + t - (i' + t) = i - i' := by omega
    rwa [e]
  have hinj : ∀ x y, (d : Int) ∣ D x - D y → x = y := fun x y hxy =>
    hcl.2 x y fun j => by rw [hσ, hσ, hshift hxy]
  have hσ₀ : ∀ x, σ i₀ x = r i₀ (s (D x)) := fun x => by rw [hσ, hθ0, Int.add_zero]
  obtain ⟨q, hq⟩ := exists_size ((h.part i₀).finite h.world)
  -- all parts have `q` states
  obtain ⟨r', hr', hr''⟩ := exists_inverse (hr i₀)
  have hqS : ∀ j, Size (S j) q := fun j =>
    size_of_bij (size_of_bij hq (f := r') ⟨fun a b hab => by rw [← hr'' a, ← hr'' b, hab],
      fun b => ⟨r i₀ b, hr' b⟩⟩) (hr j)
  -- the number of world states, counted twice
  have hsize : Size Ω d := (cycle_of_clock h.world hD.2 hinj).size
  have hd : d = q ^ N := by
    refine size_unique (size_of_bij hsize (f := fun x => fun j => σ j x) ⟨fun x y hxy => ?_, fun a => ?_⟩)
      (size_pi hqS)
    · exact hcl.2 x y fun j => congrFun hxy j
    · obtain ⟨x, hx⟩ := hcl.1 a
      exact ⟨x, funext hx⟩
  -- the least self-determining lag, in terms of the sequence `s`
  have hlag : ∀ n : Int, ShiftOK s n ↔ (p : Int) ∣ n := by
    intro n
    have hper : Periodic d (fun c => r i₀ (s (c + 0))) := fun c => by
      show r i₀ (s (c + d + 0)) = r i₀ (s (c + 0))
      rw [Int.add_zero, Int.add_zero, hs]
    rw [← shiftOK_rename (hr i₀).1 0 n,
      ← holds_self_iff h.world (h.part i₀) hD.2 hper (fun x => by rw [hσ₀, Int.add_zero]) n, hholds]
    have e : -n - (θ i₀ - θ i₀) = -n := by omega
    rw [e, Int.dvd_neg]
  have hpd : p ∣ d := Int.ofNat_dvd.mp ((hlag d).mp (ShiftOK.of_period hs))
  refine ⟨d, D, s, θ, r, p, q, hD.2, hinj, hs, hr, hσ, hself, hholds, hqS, hd, ?_, hpd⟩
  -- a state in which every part shows the same letter `a`, and its images under the shift by `p`
  obtain ⟨e, he⟩ := hpd
  obtain ⟨x₀, hx₀⟩ := hcl.1 fun j => r j (s 0)
  have ha : ∀ j, s (D x₀ + θ j) = s 0 := fun j => (hr j).1 (by rw [← hσ, hx₀])
  have ha0 : s (D x₀) = s 0 := by
    have h1 := ha i₀
    rwa [hθ0, Int.add_zero] at h1
  have hp1 := (hself i₀).1
  have heq : e ≤ q := by
    refine size_ge_of_inj_nat (hqS i₀) (f := fun i => r i₀ (s (D x₀ + p * i))) fun i i' hi hi' hii => ?_
    have h1 : s (D x₀ + p * i) = s (D x₀ + p * i') := (hr i₀).1 hii
    have hmul : ∀ i : Int, ShiftOK s (p * i) := fun i => (hlag _).mpr ⟨i, rfl⟩
    have h2 : ∀ j, s (D x₀ + p * i + θ j) = s (D x₀ + p * i' + θ j) := by
      intro j
      have e1 : ∀ a : Int, D x₀ + a + θ j = D x₀ + θ j + a := fun a => by omega
      rw [e1, e1, hmul i _ _ ((ha j).trans ha0.symm), hmul i' _ _ ((ha j).trans ha0.symm), h1]
    obtain ⟨x, hx⟩ := hD.2.onto (D x₀ + p * i)
    obtain ⟨x', hx'⟩ := hD.2.onto (D x₀ + p * i')
    have h3 : x = x' := hcl.2 x x' fun j => by rw [hσ, hσ, hshift hx, hshift hx', h2 j]
    subst h3
    have h4 := cong_trans (cong_symm hx) hx'
    have e2 : D x₀ + (p : Int) * i - (D x₀ + p * i') = p * ((i : Int) - i') := by rw [Int.mul_sub]; omega
    rw [e2, he, Int.natCast_mul] at h4
    exact residue_unique hi hi' (Int.dvd_of_mul_dvd_mul_left (by omega) h4)
  -- `q^N = p e ≤ p q`
  have hN : 1 ≤ N := by
    have := i₀.isLt
    omega
  have hq1 : 0 < q := by
    obtain ⟨l, _, hlen, hmem⟩ := hqS i₀
    have h1 := List.length_pos_of_mem (hmem (r i₀ (s 0)))
    omega
  have h5 : q ^ (N - 1) * q ≤ p * q := by
    have e1 : q ^ (N - 1) * q = q ^ N := by
      rw [← Nat.pow_succ]
      congr 1
      omega
    rw [e1, ← hd, he]
    exact Nat.mul_le_mul_left p heq
  exact Nat.le_of_mul_le_mul_right h5 hq1

theorem lag_le_roundTrip {p : Nat} {a b m n : Int} (h₁ : (p : Int) ∣ m - (b - a)) (h₂ : (p : Int) ∣ n - (a - b))
    (hne : m + n ≠ 0) : p ≤ (m + n).natAbs := by
  have h := Int.dvd_add h₁ h₂
  have e : m - (b - a) + (n - (a - b)) = m + n := by omega
  rw [e] at h
  exact Nat.le_of_dvd (by omega) (natAbs_dvd h)

theorem theorem_7_3 : Theorem_7_3.{u} := by
  intro N Ω S step σ k h hcl
  obtain ⟨i₀, _, _, _⟩ := h.roundTrip
  obtain ⟨d, D, s, θ, r, p, q, hD, hinj, _, _, _, hself, hholds, hqS, hd, hle, hpd⟩ := closed_world h hcl i₀
  refine ⟨q, hqS, hd ▸ cycle_of_clock h.world hD hinj, fun i j hij hne => ?_, fun i p' hp' => ?_⟩
  · have h1 := (hholds i j _).mp (h.holds i j hij)
    have h2 := (hholds j i _).mp (h.holds j i (Ne.symm hij))
    exact Nat.le_trans hle (lag_le_roundTrip h1 h2 hne)
  · rw [← (hself i).unique hp']
    exact ⟨hle, hd ▸ hpd⟩

/-! ## Three bits -/

/-- The sequence of 8 bits (continued periodically) that starts with `w0 w1 w2 w3` and goes on with their
negations. -/
def halfTurn (w0 w1 w2 w3 : Bool) (c : Nat) : Bool :=
  match c % 8 with
  | 0 => w0 | 1 => w1 | 2 => w2 | 3 => w3 | 4 => !w0 | 5 => !w1 | 6 => !w2 | _ => !w3

/-- Two of the eight positions show the same three bits, read at the offsets 0, `s` and `t`. -/
def collision (w : Nat → Bool) (s t : Nat) : Bool :=
  (List.range 8).any fun c => (List.range c).any fun c' =>
    w c == w c' && w (c + s) == w (c' + s) && w (c + t) == w (c' + t)

set_option maxRecDepth 100000 in
/-- A finite check: 16 sequences times 64 pairs of offsets. -/
theorem collision_check : ∀ (w0 w1 w2 w3 : Bool) (s t : Fin 8),
    collision (halfTurn w0 w1 w2 w3) s.val t.val = true := by
  decide

theorem halfTurn_eq {w : Int → Bool} (h4 : ∀ c, w (c + 4) = !w c) (c : Nat) :
    w c = halfTurn (w 0) (w 1) (w 2) (w 3) c := by
  have h8 : Periodic 8 w := by
    intro c
    have e : c + ((8 : Nat) : Int) = c + 4 + 4 := by omega
    rw [e, h4, h4, Bool.not_not]
  have hred : w c = w ((c % 8 : Nat) : Int) := h8.eq_of_dvd ⟨((c / 8 : Nat) : Int), by omega⟩
  rw [hred]
  unfold halfTurn
  have hlt : c % 8 < 8 := Nat.mod_lt _ (by omega)
  match c % 8, hlt with
  | 0, _ => rfl
  | 1, _ => rfl
  | 2, _ => rfl
  | 3, _ => rfl
  | 4, _ => exact h4 0
  | 5, _ => exact h4 1
  | 6, _ => exact h4 2
  | 7, _ => exact h4 3
  | n + 8, h => omega

/-- For a sequence with `w (c + 4) = !w c` and any two offsets, two different positions below 8 show the same
three bits. -/
theorem exists_collision {w : Int → Bool} (h4 : ∀ c, w (c + 4) = !w c) (s t : Int) :
    ∃ c c' : Nat, c < 8 ∧ c' < c ∧ w c = w c' ∧ w (c + s) = w (c' + s) ∧ w (c + t) = w (c' + t) := by
  have h8 : Periodic 8 w := by
    intro c
    have e : c + ((8 : Nat) : Int) = c + 4 + 4 := by omega
    rw [e, h4, h4, Bool.not_not]
  obtain ⟨s', hs', hs⟩ := exists_residue (P := 8) (by omega) s
  obtain ⟨t', ht', ht⟩ := exists_residue (P := 8) (by omega) t
  have h := collision_check (w 0) (w 1) (w 2) (w 3) ⟨s', hs'⟩ ⟨t', ht'⟩
  unfold collision at h
  rw [List.any_eq_true] at h
  obtain ⟨c, hc, h⟩ := h
  rw [List.any_eq_true] at h
  obtain ⟨c', hc', h⟩ := h
  rw [List.mem_range] at hc hc'
  simp only [Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨⟨h0, h1⟩, h2⟩ := h
  have hoff : ∀ {t : Int} {t' : Nat}, ((8 : Nat) : Int) ∣ t - t' → ∀ c : Nat, w (c + t) = w ((c + t' : Nat) : Int) := by
    intro t t' ht c
    refine h8.eq_of_dvd ?_
    have e : (c : Int) + t - ((c + t' : Nat) : Int) = t - t' := by omega
    rwa [e]
  refine ⟨c, c', hc, hc', ?_, ?_, ?_⟩
  · rw [halfTurn_eq h4 c, halfTurn_eq h4 c', h0]
  · rw [hoff hs, hoff hs, halfTurn_eq h4 (c + s'), halfTurn_eq h4 (c' + s'), h1]
  · rw [hoff ht, hoff ht, halfTurn_eq h4 (c + t'), halfTurn_eq h4 (c' + t'), h2]

theorem theorem_7_4_three_bits : Theorem_7_4_three_bits.{u} := by
  intro Ω S step σ k h hcl h2
  obtain ⟨d, D, s, θ, r, p, q, hD, hinj, hs, hr, hσ, hself, hholds, hqS, hd, hle, hpd⟩ := closed_world h hcl 0
  have hq : q = 2 := size_unique (hqS 0) (h2 0)
  subst hq
  have hd8 : d = 8 := hd
  subst hd8
  have hp4 : 4 ≤ p := hle
  -- the least self-determining lag divides 8; it remains to exclude 4
  have hp8 : p = 8 := by
    have hple := Nat.le_of_dvd (by omega) hpd
    obtain ⟨e, he⟩ := hpd
    have he2 : e = 1 ∨ e = 2 := by
      rcases Nat.lt_or_ge e 3 with h3 | h3
      · match e, he with
        | 0, he => omega
        | 1, _ => exact Or.inl rfl
        | 2, _ => exact Or.inr rfl
      · have h5 := Nat.mul_le_mul hp4 h3
        omega
    rcases he2 with rfl | rfl
    · omega
    · exfalso
      have hp : p = 4 := by omega
      subst hp
      -- the shift by 4 respects the letters
      have hσ₀ : ∀ x, σ 0 x = r 0 (s (D x + θ 0)) := hσ 0
      have hper : Periodic 8 (fun c => r 0 (s (c + θ 0))) := by
        intro c
        have e : c + ((8 : Nat) : Int) + θ 0 = c + θ 0 + (8 : Nat) := by omega
        show r 0 (s (c + ((8 : Nat) : Int) + θ 0)) = r 0 (s (c + θ 0))
        rw [e, hs]
      have hOK : ∀ n : Int, (4 : Int) ∣ n → ShiftOK s n := by
        intro n hn
        rw [← shiftOK_rename (hr 0).1 (θ 0) n, ← holds_self_iff h.world (h.part 0) hD hper hσ₀ n, hholds]
        have e : -n - (θ 0 - θ 0) = -n := by omega
        rw [e]
        exact Int.dvd_neg.mpr hn
      obtain ⟨b, hb⟩ := exists_bool_names (h2 0)
      -- two different positions below 8 cannot show the same letters at all three positions
      have hdiff : ∀ {c c' : Nat}, c < 8 → c' < 8 → (∀ j, s (c + θ j) = s (c' + θ j)) → c = c' := by
        intro c c' hc hc' h1
        obtain ⟨x, hx⟩ := hD.onto c
        obtain ⟨x', hx'⟩ := hD.onto c'
        have hshift : ∀ {i i' t : Int}, ((8 : Nat) : Int) ∣ i - i' → s (i + t) = s (i' + t) := by
          intro i i' t hi
          refine hs.eq_of_dvd ?_
          have e : i + t - (i' + t) = i - i' := by omega
          rwa [e]
        have h3 : x = x' := hcl.2 x x' fun j => by rw [hσ, hσ, hshift hx, hshift hx', h1 j]
        subst h3
        exact residue_unique hc hc' (cong_trans (cong_symm hx) hx')
      -- the shift by 4 changes every letter
      have hne : ∀ c, s (c + 4) ≠ s c := by
        intro c hc
        have hall : ∀ c', s (c' + 4) = s c' := by
          intro c'
          by_cases hcc : s c' = s c
          · rw [hOK 4 (Int.dvd_refl 4) _ _ hcc, hc, hcc]
          · have h5 : s (c' + 4) ≠ s c := by
              intro h6
              have h7 := hOK (-4) ⟨-1, by omega⟩ _ _ (h6.trans hc.symm)
              have e : ∀ a : Int, a + 4 + -4 = a := fun a => by omega
              rw [e, e] at h7
              exact hcc h7
            -- there are only two letters
            apply hb.1
            have h8 : b (s c') ≠ b (s c) := fun h => hcc (hb.1 h)
            have h9 : b (s (c' + 4)) ≠ b (s c) := fun h => h5 (hb.1 h)
            cases h10 : b (s c) <;> cases h11 : b (s c') <;> cases h12 : b (s (c' + 4)) <;> simp_all
        have h1 := hdiff (c := 4) (c' := 0) (by omega) (by omega) fun j => by
          have e1 : ((4 : Nat) : Int) + θ j = θ j + 4 := by omega
          have e2 : ((0 : Nat) : Int) + θ j = θ j := by omega
          rw [e1, e2, hall]
        omega
      have h4 : ∀ c, b (s (c + 4)) = !b (s c) := by
        intro c
        have h5 : b (s (c + 4)) ≠ b (s c) := fun h => hne c (hb.1 h)
        cases h6 : b (s c) <;> cases h7 : b (s (c + 4)) <;> simp_all
      obtain ⟨c, c', hc, hc', h5, h6, h7⟩ := exists_collision
        (w := fun c => b (s (c + θ 0))) (fun c => by
          have e : c + 4 + θ 0 = c + θ 0 + 4 := by omega
          show b (s (c + 4 + θ 0)) = !b (s (c + θ 0))
          rw [e, h4]) (θ 1 - θ 0) (θ 2 - θ 0)
      have h8 := hdiff hc (Nat.lt_trans hc' hc) fun j => by
        have e : ∀ (a : Int) (j : Fin 3), a + (θ j - θ 0) + θ 0 = a + θ j := fun a j => by omega
        match j with
        | 0 => exact hb.1 h5
        | 1 =>
          have h9 := hb.1 h6
          rwa [e, e] at h9
        | 2 =>
          have h9 := hb.1 h7
          rwa [e, e] at h9
      omega
  subst hp8
  refine ⟨fun i j hij hne => ?_, hself⟩
  have h3 := (hholds i j _).mp (h.holds i j hij)
  have h4 := (hholds j i _).mp (h.holds j i (Ne.symm hij))
  exact lag_le_roundTrip h3 h4 hne

end MutualImages
