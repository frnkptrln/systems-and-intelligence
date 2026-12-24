import MutualImages.Parts

/-!
# Sequences with a period: the bound `p ≥ q` and the case `p = q`

A sequence `u : ℤ → S` over `q` letters with a period; `p` is the least positive shift that respects the values of
`u` (`ShiftOK`). Suppose that for an offset `k` the pairs `(u c, u (c + k))` take all `q²` values.

* `size_le_lag`: then `q ≤ p` (proofs, 2.6(a)). The appendix counts the orbits of a permutation of the pairs. Here
  every letter `s` is sent to the position modulo `p` of a pair `(r s, s)`, where `r s` is a representative of the
  letters that are joined to `s` by shifts by multiples of `p`; this map is injective.
* `parity_of_lag_eq`: if `p = q`, then `q = 2h` and `k ≡ h (mod q)` (proofs, 2.6(b), and necessity in 2.5(c)). The
  proof is the sum argument that the appendix uses for 2.7(d) and 7.4(b).
-/

namespace MutualImages

open Function

universe u

variable {S : Type u}

theorem exists_lag {P : Nat} (hP : 1 ≤ P) {u : Int → S} (hu : Periodic P u) :
    ∃ p : Nat, 1 ≤ p ∧ ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j :=
  subgroup_int (fun _ _ => ShiftOK.add) (fun _ => ShiftOK.neg hP hu) hP (ShiftOK.of_period hu)

/-- `s` and `s'` are joined by a shift by a multiple of `p`. -/
def Linked (u : Int → S) (p : Nat) (s s' : S) : Prop :=
  ∃ c i : Int, u c = s ∧ u (c + p * i) = s'

section Lag

variable {u : Int → S} {p : Nat}

theorem shiftOK_mul (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) (i : Int) : ShiftOK u (p * i) :=
  (hp _).mpr ⟨i, rfl⟩

theorem Linked.symm {s s' : S} (h : Linked u p s s') : Linked u p s' s := by
  obtain ⟨c, i, h1, h2⟩ := h
  refine ⟨c + p * i, -i, h2, ?_⟩
  have e : c + (p : Int) * i + p * -i = c := by rw [Int.mul_neg]; omega
  rw [e, h1]

theorem Linked.trans (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) {s s' s'' : S} (h : Linked u p s s')
    (h' : Linked u p s' s'') : Linked u p s s'' := by
  obtain ⟨c, i, h1, h2⟩ := h
  obtain ⟨c', i', h1', h2'⟩ := h'
  refine ⟨c, i + i', h1, ?_⟩
  have h3 := shiftOK_mul hp i' _ _ (h2.trans h1'.symm)
  have e : c + (p : Int) * (i + i') = c + p * i + p * i' := by rw [Int.mul_add]; omega
  rw [e, h3, h2']

/-- Every letter `s` has a position `pos s < p`: there `u` takes the values `r s` and, `k` later, `s`. Different
letters have different positions. -/
theorem exists_positions (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) (hp1 : 1 ≤ p) {k : Int}
    (hfree : ∀ a a', ∃ c, u c = a ∧ u (c + k) = a') :
    ∃ (r : S → S) (pos : S → Nat), (∀ s, pos s < p) ∧ (∀ s s', pos s = pos s' → s = s') ∧
      (∀ s, Linked u p s (r s)) ∧ ∀ s, ∃ i : Int, u (pos s + p * i) = r s ∧ u (pos s + p * i + k) = s := by
  classical
  haveI : Nonempty S := ⟨u 0⟩
  let r : S → S := fun s => Classical.epsilon (Linked u p s)
  have hr : ∀ s, Linked u p s (r s) := by
    intro s
    refine Classical.epsilon_spec (p := Linked u p s) ⟨s, ?_⟩
    obtain ⟨c, hc, _⟩ := hfree s s
    exact ⟨c, 0, hc, by simpa using hc⟩
  -- linked letters have the same representative
  have hr' : ∀ {s s'}, Linked u p s s' → r s = r s' := by
    intro s s' h
    have e : Linked u p s = Linked u p s' :=
      funext fun t => propext ⟨fun h' => h.symm.trans hp h', fun h' => h.trans hp h'⟩
    show Classical.epsilon (Linked u p s) = Classical.epsilon (Linked u p s')
    rw [e]
  have hex : ∀ s, ∃ n : Nat, n < p ∧ ∃ i : Int, u (n + p * i) = r s ∧ u (n + p * i + k) = s := by
    intro s
    obtain ⟨c, h1, h2⟩ := hfree (r s) s
    obtain ⟨n, hn, i, hi⟩ := exists_residue hp1 c
    have e : c = n + p * i := by omega
    exact ⟨n, hn, i, e ▸ h1, e ▸ h2⟩
  let pos : S → Nat := fun s => Classical.choose (hex s)
  have hpos : ∀ s, pos s < p ∧ ∃ i : Int, u (pos s + p * i) = r s ∧ u (pos s + p * i + k) = s :=
    fun s => Classical.choose_spec (hex s)
  refine ⟨r, pos, fun s => (hpos s).1, ?_, hr, fun s => (hpos s).2⟩
  intro s s' hss
  obtain ⟨i, h1, h2⟩ := (hpos s).2
  obtain ⟨i', h1', h2'⟩ := (hpos s').2
  rw [← hss] at h1' h2'
  -- `m` shifts the pair of `s` to the pair of `s'`
  have shift := shiftOK_mul hp (i' - i)
  have e1 : ∀ a : Int, a + p * i + p * (i' - i) = a + p * i' := fun a => by rw [Int.mul_sub]; omega
  have e2 : (pos s : Int) + p * i + k + p * (i' - i) = pos s + p * i' + k := by rw [Int.mul_sub]; omega
  have hrr : r s = r s' := hr' ⟨_, i' - i, h2, by rw [e2, h2']⟩
  -- the shift by `m` fixes `r s`, hence also `s`, which is linked to it
  obtain ⟨c, j, hc, hcj⟩ := hr s
  have h3 : u (c + p * j + p * (i' - i)) = r s := by
    rw [shift _ _ (hcj.trans h1.symm), e1, h1', hrr]
  have h4 : u (c + p * (i' - i)) = s := by
    have h := shiftOK_mul hp (-j) _ _ (h3.trans hcj.symm)
    have e3 : c + (p : Int) * j + p * (i' - i) + p * -j = c + p * (i' - i) := by rw [Int.mul_neg]; omega
    have e4 : c + (p : Int) * j + p * -j = c := by rw [Int.mul_neg]; omega
    rw [e3, e4, hc] at h
    exact h
  have h5 := shift _ _ (hc.trans h2.symm)
  rw [h4, e2, h2'] at h5
  exact h5

/-- Proofs, 2.6(a) and 2.5(b): `p ≥ q`. -/
theorem size_le_lag (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) (hp1 : 1 ≤ p) {k : Int}
    (hfree : ∀ a a', ∃ c, u c = a ∧ u (c + k) = a') {q : Nat} (hq : Size S q) : q ≤ p := by
  obtain ⟨_, pos, hlt, hinj, _⟩ := exists_positions hp hp1 hfree
  exact size_le_of_inj_nat hq hlt hinj

/-! ## The case `p = q` -/

theorem surj_of_inj_nat {n : Nat} (hS : Size S n) {f : S → Nat} (hlt : ∀ s, f s < n)
    (hf : ∀ s s', f s = f s' → s = s') : ∀ m, m < n → ∃ s, f s = m := by
  intro m hm
  by_cases h : ∃ s, f s = m
  · exact h
  · exfalso
    obtain ⟨l, hnd, hlen, _⟩ := hS
    have hnd' : (m :: l.map f).Nodup := by
      refine List.nodup_cons.mpr ⟨fun hmem => ?_, nodup_map_of_inj (fun a b => hf a b) hnd⟩
      obtain ⟨s, _, hs⟩ := List.mem_map.mp hmem
      exact h ⟨s, hs⟩
    have hle := hnd'.length_le_of_subset (l₂ := List.range n) (by
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact List.mem_range.mpr hm
      · obtain ⟨s, _, rfl⟩ := List.mem_map.mp hx
        exact List.mem_range.mpr (hlt s))
    rw [List.length_cons, List.length_map, List.length_range] at hle
    omega

/-- If `p = q`, all letters are linked: the permutation of the letters by the shift by `p` is one cycle. -/
theorem linked_of_lag_eq (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) (hp1 : 1 ≤ p) {k : Int}
    (hfree : ∀ a a', ∃ c, u c = a ∧ u (c + k) = a') (hS : Size S p) (s s' : S) : Linked u p s s' := by
  obtain ⟨r, pos, hlt, hinj, hr, hpos⟩ := exists_positions hp hp1 hfree
  obtain ⟨c, hc, hck⟩ := hfree s s'
  obtain ⟨n, hn, m, hm⟩ := exists_residue hp1 c
  obtain ⟨t, rfl⟩ := surj_of_inj_nat hS hlt hinj n hn
  obtain ⟨i, h1, h2⟩ := hpos t
  have e : (p : Int) * (i - m) = p * i - p * m := Int.mul_sub _ _ _
  have l1 : Linked u p s (r t) := ⟨c, i - m, hc, by
    have e1 : c + (p : Int) * (i - m) = pos t + p * i := by omega
    rw [e1, h1]⟩
  have l2 : Linked u p t s' := Linked.symm ⟨c + k, i - m, hck, by
    have e1 : c + k + (p : Int) * (i - m) = pos t + p * i + k := by omega
    rw [e1, h2]⟩
  exact (l1.trans hp (hr t).symm).trans hp l2

/-- Proofs, 2.6(b) and 2.5(c), necessity: if `p = q ≥ 2`, then `q` is even and `k ≡ q/2 (mod q)`. -/
theorem parity_of_lag_eq (hp : ∀ j : Int, ShiftOK u j ↔ (p : Int) ∣ j) (hp1 : 1 ≤ p) {P : Nat} (hP : 1 ≤ P)
    (hu : Periodic P u) {k : Int} (hfree : ∀ a a', ∃ c, u c = a ∧ u (c + k) = a') (hS : Size S p)
    {a b : S} (hab : a ≠ b) : ∃ h : Nat, p = 2 * h ∧ (p : Int) ∣ k - h := by
  classical
  have hlink := linked_of_lag_eq hp hp1 hfree hS
  have mul_add : ∀ i j : Int, (p : Int) * (i + j) = p * i + p * j := Int.mul_add _
  -- the letters in the order of the cycle: `u (p * i)`
  have honto : ∀ s, ∃ i : Int, u (p * i) = s := by
    intro s
    obtain ⟨c, i, h1, h2⟩ := hlink (u 0) s
    have h := shiftOK_mul hp i _ _ h1
    rw [h2, Int.zero_add] at h
    exact ⟨i, h.symm⟩
  have hshift : ∀ {i i' : Int} (j : Int), u (p * i) = u (p * i') → u (p * (i + j)) = u (p * (i' + j)) := by
    intro i i' j h
    rw [mul_add, mul_add]
    exact shiftOK_mul hp j _ _ h
  -- this order has length `p`
  obtain ⟨L, hL1, hL⟩ := subgroup_int (J := fun j => u (p * j) = u (p * 0))
    (fun i j hi hj => by
      have h := hshift j hi
      rw [Int.zero_add] at h
      exact h.trans hj)
    (fun i hi => by
      have h := hshift (-i) hi
      rw [Int.zero_add, Int.add_right_neg] at h
      exact h.symm)
    hP (by
      rw [Int.mul_zero, Int.mul_comm]
      have h := hu.eq_of_dvd (a := (P : Int) * p) (b := 0) ⟨p, by omega⟩
      exact h)
  have hE : ∀ i i' : Int, u (p * i) = u (p * i') ↔ (L : Int) ∣ i - i' := by
    intro i i'
    rw [← hL]
    constructor
    · intro h
      have h' := hshift (-i') h
      rwa [Int.add_right_neg] at h'
    · intro h
      have h' := hshift i' h
      have e : i - i' + i' = i := by omega
      rwa [e, Int.zero_add] at h'
  have hLp : L = p := by
    apply Nat.le_antisymm
    · refine size_ge_of_inj_nat hS (f := fun i => u (p * i)) fun i j hi hj h => ?_
      exact residue_unique hi hj ((hE i j).mp h)
    · refine size_le_of_surj_nat hS (f := fun i => u (p * i)) fun s => ?_
      obtain ⟨i, rfl⟩ := honto s
      obtain ⟨n, hn, hi⟩ := exists_residue hL1 i
      exact ⟨n, hn, (hE n i).mpr (cong_symm hi)⟩
  subst hLp
  -- `num c` is the number of the letter `u c` in this order
  let num : Int → Int := fun c => Classical.choose (honto (u c))
  have hnum : ∀ c, u (L * num c) = u c := fun c => Classical.choose_spec (honto (u c))
  have hnum_shift : ∀ c m : Int, (L : Int) ∣ num (c + L * m) - (num c + m) := by
    intro c m
    rw [← hE, hnum, mul_add]
    exact (shiftOK_mul hp m _ _ (hnum c)).symm
  -- the sum of `num` over `L` consecutive positions grows by one if the positions are shifted by one
  let T : Int → Int := fun t => sumTo (fun c => num (c + t)) L
  have hT1 : ∀ t, (L : Int) ∣ T (t + 1) - (T t + 1) := by
    intro t
    have h1 := sumTo_shift (fun c => num (c + t)) L
    have h2 : sumTo (fun c => num (c + (t + 1))) L = sumTo (fun c : Nat => num (((c + 1 : Nat) : Int) + t)) L := by
      congr 1
      funext c
      congr 1
      omega
    have h3 := hnum_shift t 1
    have e1 : t + (L : Int) * 1 = L + t := by omega
    have e2 : ((0 : Nat) : Int) + t = t := by omega
    rw [e1] at h3
    simp only [e2] at h1
    show (L : Int) ∣ sumTo (fun c => num (c + (t + 1))) L - (sumTo (fun c => num (c + t)) L + 1)
    rw [h2, h1]
    have e3 : sumTo (fun c => num (c + t)) L + num (L + t) - num t - (sumTo (fun c => num (c + t)) L + 1) =
        num (L + t) - (num t + 1) := by omega
    rwa [e3]
  have hTn : ∀ (n : Nat) (t : Int), (L : Int) ∣ T (t + n) - (T t + n) := by
    intro n
    induction n with
    | zero => intro t; exact cong_of_eq (by simp)
    | succ n ih =>
      intro t
      have h := Int.dvd_add (hT1 (t + n)) (ih t)
      have e1 : t + ((n + 1 : Nat) : Int) = t + n + 1 := by omega
      have e2 : T (t + n + 1) - (T (t + n) + 1) + (T (t + n) - (T t + n)) =
          T (t + n + 1) - (T t + ((n + 1 : Nat) : Int)) := by omega
      rw [e1, ← e2]
      exact h
  have hTk : (L : Int) ∣ T k - T 0 - k := by
    rcases Int.le_total 0 k with h | h
    · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le h
      have h' := hTn n 0
      rw [Int.zero_add] at h'
      have e : T n - (T 0 + n) = T n - T 0 - n := by omega
      rwa [e] at h'
    · obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (a := -k) (by omega)
      have h' := cong_symm (hTn n k)
      have e1 : k + (n : Int) = 0 := by omega
      rw [e1] at h'
      have e : T k + n - T 0 = T k - T 0 - k := by omega
      rwa [e] at h'
  -- the differences `num (c + k) - num c` for `0 ≤ c < L` are `0, …, L - 1` modulo `L`, in some order
  have hres : ∀ c : Nat, ∃ n : Nat, n < L ∧ (L : Int) ∣ num (c + k) - num c - n := fun c =>
    exists_residue hL1 _
  let g : Nat → Nat := fun c => Classical.choose (hres c)
  have hg : ∀ c, g c < L ∧ (L : Int) ∣ num (c + k) - num c - g c := fun c => Classical.choose_spec (hres c)
  have hsurj : ∀ r, r < L → ∃ c, c < L ∧ g c = r := by
    intro r hr
    obtain ⟨c, h1, h2⟩ := hfree (u (L * 0)) (u (L * r))
    obtain ⟨n, hn, m, hm⟩ := exists_residue hL1 c
    refine ⟨n, hn, residue_unique (hg n).1 hr ?_⟩
    have h3 := (hE (num c) 0).mp ((hnum c).trans h1)
    have h4 := (hE (num (c + k)) r).mp ((hnum (c + k)).trans h2)
    have h5 := hnum_shift n m
    have h6 := hnum_shift (n + k) m
    have e1 : (n : Int) + L * m = c := by omega
    have e2 : (n : Int) + k + L * m = c + k := by omega
    rw [e1] at h5
    rw [e2] at h6
    have h7 := Int.dvd_sub (Int.dvd_sub (Int.dvd_sub h4 h3) (Int.dvd_sub h6 h5)) (hg n).2
    have e3 : num (c + k) - r - (num c - 0) - (num (c + k) - (num (n + k) + m) - (num c - (num n + m))) -
        (num (n + k) - num n - g n) = (g n : Int) - r := by omega
    rwa [e3] at h7
  have hsum : (L : Int) ∣ T k - T 0 - sumTo (fun i => (i : Int)) L := by
    have h1 := sumTo_congr (P := (L : Int)) (p := L) (f := fun c => num (c + k) - num c) (g := fun c => (g c : Int))
      fun c _ => (hg c).2
    rw [sumTo_sub, sumTo_perm (fun i _ => (hg i).1) hsurj] at h1
    have e : T 0 = sumTo (fun c => num c) L := by
      show sumTo (fun c => num (c + 0)) L = _
      simp only [Int.add_zero]
    rw [e]
    exact h1
  have hW := sumTo_id L
  have hk : (L : Int) ∣ k - sumTo (fun i => (i : Int)) L := by
    have h := Int.dvd_sub hsum hTk
    have e : T k - T 0 - sumTo (fun i => (i : Int)) L - (T k - T 0 - k) =
        k - sumTo (fun i => (i : Int)) L := by omega
    rwa [e] at h
  obtain ⟨h, hh | hh⟩ : ∃ h, L = 2 * h ∨ L = 2 * h + 1 := ⟨L / 2, by omega⟩
  · refine ⟨h, hh, ?_⟩
    have e1 : (L : Int) * L = 2 * (L * h) := by
      have e : (L : Int) = 2 * h := by omega
      calc (L : Int) * L = L * (2 * h) := by rw [← e]
        _ = 2 * (L * h) := Int.mul_left_comm _ _ _
    -- the sum is `L h - h`, so `k - h = (k - sum) + L (h - 1)`
    have h1 := Int.dvd_add hk (Int.dvd_sub (Int.dvd_mul_right (L : Int) h) (Int.dvd_refl (L : Int)))
    have e2 : k - sumTo (fun i => (i : Int)) L + (L * h - L) = k - h := by omega
    rwa [e2] at h1
  · exfalso
    have e1 : (L : Int) * L = 2 * (L * h) + L := by
      have e : (L : Int) = 2 * h + 1 := by omega
      calc (L : Int) * L = L * (2 * h + 1) := by rw [← e]
        _ = L * (2 * h) + L := by rw [Int.mul_add, Int.mul_one]
        _ = 2 * (L * h) + L := by rw [Int.mul_left_comm]
    -- the sum is `L h`, so `L` divides `k`, and then `u c` fixes `u (c + k)`
    have h1 := Int.dvd_add hk (Int.dvd_mul_right (L : Int) h)
    have e2 : k - sumTo (fun i => (i : Int)) L + L * h = k := by omega
    rw [e2] at h1
    obtain ⟨c, h2, h3⟩ := hfree a a
    obtain ⟨c', h2', h3'⟩ := hfree a b
    have h4 := (hp k).mpr h1 c c' (h2.trans h2'.symm)
    rw [h3, h3'] at h4
    exact hab h4

end Lag

end MutualImages
