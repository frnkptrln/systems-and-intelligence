import MutualImages.StatementExamples
import MutualImages.Windows
import MutualImages.Parts

/-!
# The examples of the note, proofs

`decide` is used here for statements about the four or five states of a world. What an image of the last visit or a
sojourn says about a whole run is reduced to such a finite check by `holdsLastVisitBy_of_check` and
`holdsLastSojourn_of_check`.
-/

namespace MutualImages

open Function

/-! ## Finite checks -/

instance decidablePath {m : Nat} {step : Fin m → Fin m → Prop} [∀ x z, Decidable (step x z)] :
    ∀ n x z, Decidable (Path step n x z)
  | 0, x, z => inferInstanceAs (Decidable (x = z))
  | n + 1, x, z =>
    haveI := decidablePath (step := step) n
    inferInstanceAs (Decidable (∃ y, step x y ∧ Path step n y z))

theorem isWorld_of_check {m : Nat} {step : Fin (m + 1) → Fin (m + 1) → Prop} (k : Nat)
    (h : ∀ x z, ∃ n : Fin k, Path step (n.val + 1) x z) : IsWorld step :=
  ⟨⟨0⟩, ⟨List.finRange _, List.mem_finRange⟩, fun x z => by
    obtain ⟨n, hn⟩ := h x z
    exact ⟨n.val + 1, by omega, hn⟩⟩

theorem isPeriod_one {Ω : Type} {step : Ω → Ω → Prop} {x : Ω} (h : step x x) : IsPeriod step 1 :=
  ⟨fun _ n _ => Nat.one_dvd n, fun _ he => he x 1 (Path.one h)⟩

section Windows

variable {Ω : Type} {step : Ω → Ω → Prop} {A B : Ω → Bool}

/-- If `last` is consistent along every step that does not enter `B`, it gives the state in which the world was
last in `B`. -/
theorem holdsLastVisitBy_of_check (hdis : ∀ x, ¬ (A x ∧ B x)) (last : Ω → Ω)
    (h : ∀ x z, step x z → ¬ B z → last z = if B x then x else last x) : HoldsLastVisitBy step A B last := by
  intro X hX t s ht hs
  have key : ∀ n : Nat, s + n + 1 ≤ t → last (X (s + n + 1)) = X s := by
    intro n
    have hB : s + n + 1 ≤ t → ¬ B (X (s + n + 1)) := by
      intro hn
      by_cases h1 : s + n + 1 = t
      · rw [h1]
        exact fun h2 => hdis _ ⟨ht, h2⟩
      · exact hs.2.2 _ (by omega) (by omega)
    induction n with
    | zero =>
      intro hn
      have h1 := h _ _ (hX (s + ((0 : Nat) : Int))) (hB hn)
      have e : s + ((0 : Nat) : Int) = s := by omega
      rw [e] at h1 ⊢
      rw [h1, if_pos hs.2.1]
    | succ n ih =>
      intro hn
      have h1 := h _ _ (hX (s + ((n + 1 : Nat) : Int))) (hB hn)
      have e : s + ((n + 1 : Nat) : Int) = s + n + 1 := by omega
      have hB' : ¬ B (X (s + n + 1)) := hs.2.2 _ (by omega) (by omega)
      rw [e] at h1 ⊢
      rw [h1, if_neg hB']
      exact ih (fun _ => hB') (by omega)
  have hst := hs.1
  have h1 := key (t - s - 1).toNat (by omega)
  have e : s + ((t - s - 1).toNat : Int) + 1 = t := by omega
  rw [e] at h1
  exact h1.symm

/-- `side x` says which window was visited last (`true` for `A`), up to and including now. If it is consistent and
the two windows are visited in turn, one visit each, then every sojourn of `B` is a single visit. -/
theorem holdsLastSojourn_of_check {last : Ω → Ω} (hlast : HoldsLastVisitBy step A B last) (side : Ω → Bool)
    (h : ∀ x z, step x z → (A z → side z = true) ∧ (B z → side z = false ∧ side x = true) ∧
      (¬ A z → ¬ B z → side z = side x)) : HoldsLastSojourn step A B := by
  refine ⟨fun x => [last x], fun X hX t s n ht hB hA => ?_⟩
  have hsn := hA.1
  -- there is no other visit to `B` between the times `s` and `s + n`
  have hnone : ∀ q, s < q → q < s + n → ¬ B (X q) := by
    intro q h1 h2 hq
    have key : ∀ m : Nat, q + m < s + n → side (X (q + m)) = false := by
      intro m
      induction m with
      | zero =>
        intro _
        have h3 := (h _ _ (hX (q - 1))).2.1
        have e : q - 1 + 1 = q + ((0 : Nat) : Int) := by omega
        have e' : q + ((0 : Nat) : Int) = q := by omega
        rw [e, e'] at h3
        rw [e']
        exact (h3 hq).1
      | succ m ih =>
        intro hm
        have h3 := h _ _ (hX (q + m))
        have e : q + (m : Int) + 1 = q + ((m + 1 : Nat) : Int) := by omega
        rw [e] at h3
        have hnA : ¬ A (X (q + ((m + 1 : Nat) : Int))) := hA.2.2 _ (by omega) (by omega)
        by_cases h4 : B (X (q + ((m + 1 : Nat) : Int)))
        · exact (h3.2.1 h4).1
        · rw [h3.2.2 hnA h4]
          exact ih (by omega)
    have h3 := (h _ _ (hX (s + n - 1))).2.1
    have e : s + (n : Int) - 1 + 1 = s + n := by omega
    rw [e] at h3
    have h4 := key (s + n - 1 - q).toNat (by omega)
    have e2 : q + ((s + n - 1 - q).toNat : Int) = s + n - 1 := by omega
    rw [e2, (h3 hB.2.1).2] at h4
    exact absurd h4 (by decide)
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have e : s + 1 + (m : Int) = s + ((m + 1 : Nat) : Int) := by omega
  unfold visits
  rw [List.range_succ, List.map_append, List.filter_append, List.map_cons, List.map_nil, e,
    List.filter_cons_of_pos hB.2.1, List.filter_nil, hlast X hX t _ ht hB]
  have hnil : ((List.range m).map fun i : Nat => X (s + 1 + i)).filter B = [] := by
    rw [List.filter_eq_nil_iff]
    intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
    rw [List.mem_range] at hi
    exact hnone _ (by omega) (by omega)
  rw [hnil, List.nil_append]

end Windows

/-! ## The thermometer -/

theorem thermometer_isWorld : IsWorld thermometer :=
  ⟨⟨(false, false)⟩, ⟨[(false, false), (false, true), (true, false), (true, true)], fun ⟨a, b⟩ => by
      cases a <;> cases b <;> decide⟩, fun x z => ⟨2, by omega, (x.2, z.1), rfl, z, rfl, rfl⟩⟩

theorem example_thermometer : Example_thermometer := by
  have hT : TwoParts thermometer Prod.fst Prod.snd :=
    ⟨thermometer_isWorld, ⟨fun s => ⟨(s, s), rfl⟩, (false, false), (true, true), by decide⟩,
      ⟨fun s => ⟨(s, s), rfl⟩, (false, false), (true, true), by decide⟩⟩
  have hstep : ∀ {x z : Bool × Bool}, Path thermometer 1 x z → z.1 = x.2 := by
    rintro x z ⟨y, hy, rfl⟩
    exact hy
  have hper : IsPeriod thermometer 1 := isPeriod_one (x := (false, false)) rfl
  refine ⟨hT, fun a b => ⟨(a, b), rfl, rfl⟩, ⟨id, fun x z h => ?_⟩, ⟨id, fun x z h => ?_⟩,
    fun x => ⟨(x.2, false), (x.2, true), rfl, rfl, Bool.false_ne_true⟩, hper,
    (lemma_1_4 _ _ _ _ hT.world hT.part₁).2 hper, (lemma_1_4 _ _ _ _ hT.world hT.part₂).2 hper, ?_, ?_⟩
  · exact (hstep ((lag_natCast (n := 1)).mp h)).symm
  · exact hstep ((lag_natCast (n := 1)).mp (lag_neg.mp h))
  · intro h
    exact absurd ((h (false, false) (false, true)).mp rfl) (by decide)
  · intro x y z hxy _
    exact ⟨(y.2, z.2), rfl, rfl⟩

/-! ## The four states of 2.3(i) -/

instance (x z : Fin 4) : Decidable (fourStates x z) := inferInstanceAs (Decidable (_ ∈ _))

theorem fourStates_isWorld : IsWorld fourStates :=
  isWorld_of_check 5 (by decide)

/-- The phase of the four-state world: the states 0 and 1 have phase 0, 3 has phase 1, 2 has phase 2. -/
def fourPhase (x : Fin 4) : Int := if x = 3 then 1 else if x = 2 then 2 else 0

theorem fourStates_clock : IsClock fourStates 3 fourPhase := by
  refine ⟨by omega, fun c => ?_, by decide⟩
  obtain ⟨n, hn, h⟩ := exists_residue (P := 3) (by omega) c
  match n, hn with
  | 0, _ => exact ⟨0, cong_symm h⟩
  | 1, _ => exact ⟨3, cong_symm h⟩
  | 2, _ => exact ⟨2, cong_symm h⟩

theorem example_fourStates : Example_fourStates := by
  have h₁ : ∀ x z : Fin 4, Path fourStates 2 x z → (x == 2) = (z == 3) := by decide
  have h₂ : ∀ x z : Fin 4, Path fourStates 1 x z → (x == 3) = (z == 2) := by decide
  exact ⟨⟨fourStates_isWorld, ⟨by decide, 0, 3, by decide⟩, ⟨by decide, 0, 2, by decide⟩⟩,
    ⟨id, fun x z h => h₁ x z ((lag_natCast (n := 2)).mp h)⟩,
    ⟨id, fun x z h => h₂ x z ((lag_natCast (n := 1)).mp h)⟩,
    isPeriod_of_clock fourStates_clock (x := 3) (by decide),
    fun h => absurd ((h 0 2).mp (by decide)) (by decide), by decide, by decide⟩

/-! ## Two readings of one clock -/

theorem twelveCycle_iff (x z : Fin 12) : twelveCycle x z ↔ z.val = (x.val + 1) % 12 :=
  Fin.ext_iff

/-- By 2.3(a) two parts that hold each other have equally many states; here one has 4 and the other 6. -/
theorem example_twelveCycle : Example_twelveCycle := by
  have hT : TwoParts twelveCycle (fun c => Fin.ofNat 4 c.val) (fun c => Fin.ofNat 6 c.val) :=
    ⟨isWorld_count (by omega) twelveCycle_iff, ⟨by decide, 0, 1, by decide⟩, ⟨by decide, 0, 1, by decide⟩⟩
  refine ⟨hT, ⟨_, fun c => Fin.ofNat 4 (c % 12).toNat, fun c => Fin.ofNat 6 (c % 12).toNat,
    isPhase_count (by omega) twelveCycle_iff, fun c => ?_, fun c => ?_, fun c => ?_, fun c => ?_⟩, ?_⟩
  · have e : (c + ((12 : Nat) : Int)) % 12 = c % 12 := by omega
    show Fin.ofNat 4 ((c + ((12 : Nat) : Int)) % 12).toNat = _
    rw [e]
  · have e : (c + ((12 : Nat) : Int)) % 12 = c % 12 := by omega
    show Fin.ofNat 6 ((c + ((12 : Nat) : Int)) % 12).toNat = _
    rw [e]
  · have e : ((c.val : Int) % 12).toNat = c.val := by omega
    show _ = Fin.ofNat 4 ((c.val : Int) % 12).toNat
    rw [e]
  · have e : ((c.val : Int) % 12).toNat = c.val := by omega
    show _ = Fin.ofNat 6 ((c.val : Int) % 12).toNat
    rw [e]
  · rintro k l ⟨⟨f, hf⟩, ⟨g, hg⟩⟩
    obtain ⟨_, _, q, h4, h6⟩ := theorem_2_3_a _ _ _ _ _ _ hT k l f g hf hg
    have h1 := size_unique h4 (size_fin 4)
    have h2 := size_unique h6 (size_fin 6)
    omega

/-! ## The lazy cycle of 6.2(e) -/

instance (x z : Fin 4) : Decidable (lazyCycle x z) := inferInstanceAs (Decidable (_ ∈ _))

theorem lazyCycle_windows :
    TwoWindows lazyCycle (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) :=
  ⟨isWorld_of_check 5 (by decide), ⟨0, rfl⟩, ⟨1, rfl⟩, by decide⟩

/-- In both directions the last visit of the other window is the state before on the cycle. -/
theorem example_lazyCycle : Example_lazyCycle :=
  ⟨lazyCycle_windows,
    ⟨fun x => x - 1, holdsLastVisitBy_of_check lazyCycle_windows.disjoint _ (by decide), rfl, rfl⟩,
    ⟨fun x => x - 1, holdsLastVisitBy_of_check lazyCycle_windows.symm.disjoint _ (by decide), rfl, rfl⟩,
    isPeriod_one (x := 0) (by decide), by decide, by decide⟩

/-! ## The waiting rest of 6.3(d) -/

instance (x z : Fin 5) : Decidable (waitingRest x z) := inferInstanceAs (Decidable (_ ∈ _))

theorem waitingRest_windows :
    TwoWindows waitingRest (fun x => x == 0 || x == 2) (fun x => x == 1 || x == 3) :=
  ⟨isWorld_of_check 6 (by decide), ⟨0, rfl⟩, ⟨1, rfl⟩, by decide⟩

theorem example_waitingRest : Example_waitingRest := by
  refine ⟨waitingRest_windows, ?_, ?_, fun ⟨P, hP⟩ => ?_⟩
  · -- seen from `a₁` the last visit of the other window is `b₂`, seen from `a₂` it is `b₁`
    exact holdsLastSojourn_of_check
      (holdsLastVisitBy_of_check waitingRest_windows.disjoint (fun x => if x = 2 then 1 else 3) (by decide))
      (fun x => x == 0 || x == 2) (by decide)
  · -- seen from `b₁` it is `a₁`, seen from `b₂` it is `a₂`
    exact holdsLastSojourn_of_check
      (holdsLastVisitBy_of_check waitingRest_windows.symm.disjoint (fun x => if x = 1 then 0 else 2) (by decide))
      (fun x => x == 1 || x == 3 || x == 4) (by decide)
  · exact absurd (hP.unique_next 4 0 4 (by decide) (by decide)) (by decide)

/-! ## Three bits -/

theorem eightCycle_iff (x z : Fin 8) : eightCycle x z ↔ z.val = (x.val + 1) % 8 :=
  Fin.ext_iff

theorem example_threeBits : Example_threeBits := by
  refine ⟨⟨isWorld_count (by omega) eightCycle_iff, fun i => ⟨by revert i; decide, by revert i; decide⟩, fun i j hij => ?_,
    0, 1, by decide, by decide⟩, ⟨fun a => ?_, by decide⟩, by decide⟩
  · -- the offset is a number `n` with `n + i ≡ j (mod 8)`
    obtain ⟨n, hn, h8⟩ : ∃ n : Nat, deBruijnOffset i j = n ∧ (n + i.val) % 8 = j.val := by
      have hj := j.isLt
      unfold deBruijnOffset
      by_cases h : i < j
      · have h' := Fin.lt_def.mp h
        exact ⟨j.val - i.val, by rw [if_pos h]; omega, by omega⟩
      · have h' : ¬ i.val < j.val := fun h1 => h (Fin.lt_def.mpr h1)
        have hi := i.isLt
        exact ⟨8 - (i.val - j.val), by rw [if_neg h]; omega, by omega⟩
    rw [hn]
    refine ⟨id, fun x z h => ?_⟩
    have h1 := (path_count eightCycle_iff).mp (lag_natCast.mp h)
    have h2 : (x.val + j.val) % 8 = (z.val + i.val) % 8 := by omega
    show deBruijnBit j x = deBruijnBit i z
    unfold deBruijnBit
    rw [h2]
  · have h : ∀ a b c : Bool, ∃ x, deBruijnBit 0 x = a ∧ deBruijnBit 1 x = b ∧ deBruijnBit 2 x = c := by decide
    obtain ⟨x, h0, h1, h2⟩ := h (a 0) (a 1) (a 2)
    exact ⟨x, fun i => match i with
      | 0 => h0
      | 1 => h1
      | 2 => h2⟩

end MutualImages
