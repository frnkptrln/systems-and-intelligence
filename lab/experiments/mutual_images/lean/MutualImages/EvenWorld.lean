import MutualImages.RoundTrip

/-!
# Theorem 2.5(c): a closed world with round trip `q` for every even `q`

The world of the proofs, 2.5(c), existence. With `q = 2h` the world is the cycle `0 → 1 → … → q² - 1 → 0`. The
position `c = j + q s` (`0 ≤ j < q`) shows the letter `s - α j` modulo `q`, where `α j = 0` for `j < h` and
`α j = j - h` for `j ≥ h`. Part 1 shows this letter, part 2 the letter `h` positions later.
-/

namespace MutualImages

open Function

namespace EvenWorld

/-- The displacement `α` of the proofs. -/
def disp (h j : Nat) : Nat := if j < h then 0 else j - h

/-- The letter at position `c`. -/
def letter (h c : Nat) : Nat := (c / (2 * h) + 2 * h - disp h (c % (2 * h))) % (2 * h)

/-- One step on the cycle of `q²` positions. -/
def next (h : Nat) (x z : Fin (2 * h * (2 * h))) : Prop := z.val = (x.val + 1) % (2 * h * (2 * h))

theorem mod_cases {x q : Nat} (hx : x < 2 * q) : (x < q ∧ x % q = x) ∨ (q ≤ x ∧ x % q = x - q) := by
  by_cases h : x < q
  · exact Or.inl ⟨h, Nat.mod_eq_of_lt h⟩
  · refine Or.inr ⟨by omega, ?_⟩
    rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

variable {h : Nat}

theorem letter_lt (hh : 1 ≤ h) (c : Nat) : letter h c < 2 * h :=
  Nat.mod_lt _ (by omega)

theorem letter_at {j : Nat} (hj : j < 2 * h) (s : Nat) :
    letter h (j + 2 * h * s) = (s + 2 * h - disp h j) % (2 * h) := by
  unfold letter
  rw [Nat.add_mul_div_left _ _ (by omega), Nat.add_mul_mod_self_left, Nat.div_eq_of_lt hj, Nat.mod_eq_of_lt hj,
    Nat.zero_add]

/-- Every position is `j + q s`. -/
theorem split (hh : 1 ≤ h) (c : Nat) : ∃ j s, j < 2 * h ∧ c = j + 2 * h * s :=
  ⟨c % (2 * h), c / (2 * h), Nat.mod_lt _ (by omega), (Nat.mod_add_div c (2 * h)).symm⟩

theorem disp_low {j : Nat} (hj : j < h) : disp h j = 0 :=
  if_pos hj

theorem disp_high (j : Nat) : disp h (j + h) = j := by
  unfold disp
  rw [if_neg (by omega)]
  omega

theorem disp_le {j : Nat} (hj : j < 2 * h) : disp h j ≤ h := by
  unfold disp
  split <;> omega

/-- `q` positions later the letter has grown by one. -/
theorem letter_add_q (hh : 1 ≤ h) (c : Nat) : letter h (c + 2 * h) = (letter h c + 1) % (2 * h) := by
  obtain ⟨j, s, hj, rfl⟩ := split hh c
  have e : j + 2 * h * s + 2 * h = j + 2 * h * (s + 1) := by rw [Nat.mul_add]; omega
  have hd := disp_le hj
  rw [e, letter_at hj, letter_at hj, Nat.mod_add_mod]
  congr 1
  omega

/-- The letters have the period `q²`. -/
theorem letter_add_mul (hh : 1 ≤ h) (c : Nat) : ∀ n, letter h (c + 2 * h * (2 * h) * n) = letter h c := by
  intro n
  obtain ⟨j, s, hj, rfl⟩ := split hh c
  have e : j + 2 * h * s + 2 * h * (2 * h) * n = j + 2 * h * (s + 2 * h * n) := by
    rw [Nat.mul_add, ← Nat.mul_assoc (2 * h) (2 * h) n, Nat.add_assoc]
  have hd := disp_le hj
  have e2 : s + 2 * h * n + 2 * h - disp h j = s + 2 * h - disp h j + 2 * h * n := by omega
  rw [e, letter_at hj, letter_at hj, e2, Nat.add_mul_mod_self_left]

theorem letter_mod (hh : 1 ≤ h) (c : Nat) : letter h (c % (2 * h * (2 * h))) = letter h c := by
  have h1 := letter_add_mul hh (c % (2 * h * (2 * h))) (c / (2 * h * (2 * h)))
  rw [Nat.mod_add_div] at h1
  exact h1.symm

/-- Every pair of letters occurs at two positions that are `h` apart. -/
theorem exists_pair {a b : Nat} (ha : a < 2 * h) (hb : b < 2 * h) :
    ∃ c, c < 2 * h * (2 * h) ∧ letter h c = a ∧ letter h (c + h) = b := by
  have hbound : ∀ {j s : Nat}, j < 2 * h → s < 2 * h → j + 2 * h * s < 2 * h * (2 * h) := by
    intro j s hj hs
    have h1 : 2 * h * (s + 1) ≤ 2 * h * (2 * h) := Nat.mul_le_mul_left _ hs
    rw [Nat.mul_add] at h1
    omega
  -- `r` is the difference `a - b` modulo `q`
  obtain ⟨r, hr, hrab⟩ : ∃ r, r < 2 * h ∧ (r + b = a ∨ r + b = a + 2 * h) := by
    by_cases hab : b ≤ a
    · exact ⟨a - b, by omega, by omega⟩
    · exact ⟨a + 2 * h - b, by omega, by omega⟩
  by_cases hrh : r < h
  · have hj : r < 2 * h := hr
    have hj' : r + h < 2 * h := by omega
    refine ⟨r + 2 * h * a, hbound hj ha, ?_, ?_⟩
    · have hd := disp_low hrh
      rw [letter_at hj, hd]
      rcases mod_cases (x := a + 2 * h - 0) (q := 2 * h) (by omega) with h1 | h1 <;> omega
    · have e : r + 2 * h * a + h = r + h + 2 * h * a := by omega
      have hd := disp_high (h := h) r
      rw [e, letter_at hj', hd]
      rcases mod_cases (x := a + 2 * h - r) (q := 2 * h) (by omega) with h1 | h1 <;> omega
  · -- `j' = q - 1 - r < h`
    obtain ⟨j', hj', hjr⟩ : ∃ j', j' < h ∧ j' + r + 1 = 2 * h := ⟨2 * h - 1 - r, by omega, by omega⟩
    obtain ⟨s, hs, hsa⟩ : ∃ s, s < 2 * h ∧ (s = a + j' ∨ s + 2 * h = a + j') := by
      by_cases h1 : a + j' < 2 * h
      · exact ⟨a + j', h1, Or.inl rfl⟩
      · exact ⟨a + j' - 2 * h, by omega, by omega⟩
    have hj : j' + h < 2 * h := by omega
    refine ⟨j' + h + 2 * h * s, hbound hj hs, ?_, ?_⟩
    · have hd := disp_high (h := h) j'
      rw [letter_at hj, hd]
      rcases mod_cases (x := s + 2 * h - j') (q := 2 * h) (by omega) with h1 | h1 <;> omega
    · have e : j' + h + 2 * h * s + h = j' + 2 * h * (s + 1) := by rw [Nat.mul_add]; omega
      have hd := disp_low hj'
      rw [e, letter_at (by omega), hd, Nat.sub_zero, Nat.add_mod_right]
      rcases mod_cases (x := s + 1) (q := 2 * h) (by omega) with h1 | h1 <;> omega

end EvenWorld

open EvenWorld in
theorem theorem_2_5_c : Theorem_2_5_c := by
  intro h hh
  let σ₁ : Fin (2 * h * (2 * h)) → Fin (2 * h) := fun x => ⟨letter h x.val, letter_lt hh _⟩
  let σ₂ : Fin (2 * h * (2 * h)) → Fin (2 * h) := fun x => ⟨letter h (x.val + h), letter_lt hh _⟩
  have hfree : Free σ₁ σ₂ := by
    intro a b
    obtain ⟨c, hc, h1, h2⟩ := exists_pair a.isLt b.isLt
    exact ⟨⟨c, hc⟩, Fin.ext h1, Fin.ext h2⟩
  have h01 : (⟨0, by omega⟩ : Fin (2 * h)) ≠ ⟨1, by omega⟩ :=
    fun h1 => Nat.zero_ne_one (congrArg Fin.val h1)
  have hpart₁ : IsPart σ₁ := by
    refine ⟨fun a => ?_, ?_⟩
    · obtain ⟨x, hx, _⟩ := hfree a a
      exact ⟨x, hx⟩
    · obtain ⟨x, hx, _⟩ := hfree ⟨0, by omega⟩ ⟨0, by omega⟩
      obtain ⟨y, hy, _⟩ := hfree ⟨1, by omega⟩ ⟨0, by omega⟩
      exact ⟨x, y, by rw [hx, hy]; exact h01⟩
  have hpart₂ : IsPart σ₂ := by
    refine ⟨fun a => ?_, ?_⟩
    · obtain ⟨x, _, hx⟩ := hfree a a
      exact ⟨x, hx⟩
    · obtain ⟨x, _, hx⟩ := hfree ⟨0, by omega⟩ ⟨0, by omega⟩
      obtain ⟨y, _, hy⟩ := hfree ⟨0, by omega⟩ ⟨1, by omega⟩
      exact ⟨x, y, by rw [hx, hy]; exact h01⟩
  have hinj : Injective (fun x => (σ₁ x, σ₂ x)) := by
    refine inj_of_surj_of_size (size_fin _) (size_prod (size_fin _) (size_fin _)) fun ⟨a, b⟩ => ?_
    obtain ⟨x, h1, h2⟩ := hfree a b
    exact ⟨x, Prod.ext h1 h2⟩
  have hcount : ∀ x z, next h x z ↔ z.val = (x.val + 1) % (2 * h * (2 * h)) := fun _ _ => Iff.rfl
  have hT : TwoParts (next h) σ₁ σ₂ :=
    ⟨isWorld_count (Nat.mul_pos (by omega) (by omega)) hcount, hpart₁, hpart₂⟩
  refine ⟨_, _, _, next h, σ₁, σ₂, hT, ⟨hfree, fun x y h1 h2 => hinj (Prod.ext h1 h2)⟩, size_fin _, size_fin _,
    ⟨id, fun x z hxz => ?_⟩, Holds.of_criterion hT.symm fun x x' z z' hxz hxz' hz => ?_⟩
  · have h1 := (path_count hcount).mp (lag_natCast.mp hxz)
    apply Fin.ext
    show letter h (x.val + h) = letter h z.val
    rw [h1, letter_mod hh]
  · -- part 2 shows, `h` steps later, the letter of part 1 plus one
    have key : ∀ {x z : Fin (2 * h * (2 * h))}, Lag (next h) h x z →
        letter h (z.val + h) = (letter h x.val + 1) % (2 * h) := by
      intro x z hxz
      have h1 := (path_count hcount).mp (lag_natCast.mp hxz)
      have h2 := letter_mod hh ((x.val + h) % (2 * h * (2 * h)) + h)
      rw [Nat.mod_add_mod, letter_mod hh] at h2
      have e : x.val + h + h = x.val + 2 * h := by omega
      rw [h1, ← h2, e, letter_add_q hh]
    have h1 : letter h (z.val + h) = letter h (z'.val + h) := congrArg Fin.val hz
    rw [key hxz, key hxz'] at h1
    have h2 := letter_lt hh x.val
    have h3 := letter_lt hh x'.val
    apply Fin.ext
    show letter h x.val = letter h x'.val
    rcases mod_cases (x := letter h x.val + 1) (q := 2 * h) (by omega) with h4 | h4 <;>
      rcases mod_cases (x := letter h x'.val + 1) (q := 2 * h) (by omega) with h5 | h5 <;> omega

end MutualImages
