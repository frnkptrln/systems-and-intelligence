import MutualImages.Clock

/-!
# Deterministic cycles

Three ways to see that a world is a deterministic cycle: a clock tells all states apart (`cycle_of_clock`), every
state has only one possible successor (`cycle_of_unique_next`), or only one possible predecessor
(`cycle_of_unique_prev`). At the end, the cycle `0 → 1 → … → M - 1 → 0` on `Fin M`, which the examples use.
-/

namespace MutualImages

open Function

universe u

variable {Ω : Type u} {step : Ω → Ω → Prop}

theorem IsCycle.size {P : Nat} (h : IsCycle step P) : Size Ω P := by
  obtain ⟨hP, e, honto, heq, _⟩ := h
  refine ⟨(List.range P).map (fun i : Nat => e (i : Int)), ?_, by simp, fun x => ?_⟩
  · refine List.pairwise_map.mpr ?_
    refine List.Pairwise.imp_of_mem ?_ (List.nodup_range (n := P))
    intro i j hi hj hij h
    exact hij (residue_unique (List.mem_range.mp hi) (List.mem_range.mp hj) ((heq i j).mp h))
  · obtain ⟨i, rfl⟩ := honto x
    obtain ⟨n, hn, hi⟩ := exists_residue hP i
    exact List.mem_map.mpr ⟨n, List.mem_range.mpr hn, (heq n i).mpr (cong_symm hi)⟩

/-- A world in which a clock tells all states apart is a deterministic cycle. -/
theorem cycle_of_clock (hw : IsWorld step) {P : Nat} {C : Ω → Int} (hC : IsClock step P C)
    (hinj : ∀ x y, (P : Int) ∣ C x - C y → x = y) : IsCycle step P := by
  classical
  let e : Int → Ω := fun c => Classical.choose (hC.onto c)
  have he : ∀ c, (P : Int) ∣ C (e c) - c := fun c => Classical.choose_spec (hC.onto c)
  have hnext : ∀ i z, step (e i) z → z = e (i + 1) := by
    intro i z h
    apply hinj
    have h1 := Int.dvd_add (hC.tick _ _ h) (Int.dvd_sub (he i) (he (i + 1)))
    have e1 : C z - (C (e i) + 1) + (C (e i) - i - (C (e (i + 1)) - (i + 1))) = C z - C (e (i + 1)) := by omega
    rwa [e1] at h1
  refine ⟨hC.pos, e, fun x => ⟨C x, hinj _ _ (he (C x))⟩, fun i j => ⟨fun h => ?_, fun h => ?_⟩, fun i z =>
    ⟨hnext i z, ?_⟩⟩
  · have h1 := he i
    rw [h] at h1
    exact cong_trans (cong_symm h1) (he j)
  · exact hinj _ _ (cong_trans (he i) (cong_trans h (cong_symm (he j))))
  · rintro rfl
    obtain ⟨z, hz⟩ := hw.exists_next (e i)
    exact hnext i z hz ▸ hz

/-- In a finite world, if every state has one possible predecessor, every state has one possible successor. -/
theorem unique_next_of_unique_prev (hw : IsWorld step) (h : ∀ x y z, step x z → step y z → x = y) :
    ∀ x z w, step x z → step x w → z = w := by
  classical
  let pv : Ω → Ω := fun z => Classical.choose (hw.exists_prev z)
  have hpv : ∀ z, step (pv z) z := fun z => Classical.choose_spec (hw.exists_prev z)
  have hinj : Injective pv := inj_of_surj hw.finite fun x => by
    obtain ⟨z, hz⟩ := hw.exists_next x
    exact ⟨z, h _ _ z (hpv z) hz⟩
  exact fun x z w hz hzw => hinj ((h _ _ z (hpv z) hz).trans (h _ _ w (hpv w) hzw).symm)

theorem unique_prev_of_unique_next (hw : IsWorld step) (h : ∀ x z w, step x z → step x w → z = w) :
    ∀ x y z, step x z → step y z → x = y := by
  classical
  let nx : Ω → Ω := fun x => Classical.choose (hw.exists_next x)
  have hnx : ∀ x, step x (nx x) := fun x => Classical.choose_spec (hw.exists_next x)
  have hinj : Injective nx := inj_of_surj hw.finite fun z => by
    obtain ⟨x, hx⟩ := hw.exists_prev z
    exact ⟨x, h x _ _ (hnx x) hx⟩
  exact fun x y z hx hy => hinj ((h x _ _ (hnx x) hx).trans (h y _ _ (hnx y) hy).symm)

/-- With unique successors, two runs that are in the same state at the times `a` and `b` agree from there on in
both directions. -/
theorem Run.agree (hw : IsWorld step) (h : ∀ x z w, step x z → step x w → z = w) {X Y : Int → Ω}
    (hX : Run step X) (hY : Run step Y) {a b : Int} (hab : X a = Y b) (n : Int) : X (a + n) = Y (b + n) := by
  have hprev := unique_prev_of_unique_next hw h
  have hup : ∀ (n : Nat) (a b : Int), X a = Y b → X (a + n) = Y (b + n) := by
    intro n
    induction n with
    | zero => intro a b hab; simpa using hab
    | succ n ih =>
      intro a b hab
      have h1 := hX (a + n)
      have h2 := hY (b + n)
      rw [ih a b hab] at h1
      have e : ∀ c : Int, c + ((n + 1 : Nat) : Int) = c + n + 1 := fun c => by omega
      rw [e, e]
      exact h _ _ _ h1 h2
  have hdown : ∀ (n : Nat) (a b : Int), X a = Y b → X (a - n) = Y (b - n) := by
    intro n
    induction n with
    | zero => intro a b hab; simpa using hab
    | succ n ih =>
      intro a b hab
      have h1 := hX (a - ((n + 1 : Nat) : Int))
      have h2 := hY (b - ((n + 1 : Nat) : Int))
      have e : ∀ c : Int, c - ((n + 1 : Nat) : Int) + 1 = c - n := fun c => by omega
      rw [e, ih a b hab] at h1
      rw [e] at h2
      exact hprev _ _ _ h1 h2
  rcases Int.le_total 0 n with hn | hn
  · obtain ⟨m, rfl⟩ := Int.eq_ofNat_of_zero_le hn
    exact hup m a b hab
  · obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le (a := -n) (by omega)
    have h1 := hdown m a b hab
    have e : ∀ c : Int, c - (m : Int) = c + n := fun c => by omega
    rwa [e, e] at h1

theorem cycle_of_unique_next (hw : IsWorld step) (h : ∀ x z w, step x z → step x w → z = w) :
    ∃ P, IsCycle step P := by
  obtain ⟨x₀⟩ := hw.nonempty
  obtain ⟨R, hR, hcl⟩ := hw.irreducible x₀ x₀
  obtain ⟨X, hX, h0, hXR⟩ := exists_run_of_path hw hcl
  have hagree : ∀ {i j : Int} (n : Int), X i = X j → X (i + n) = X (j + n) := fun n hij =>
    Run.agree hw h hX hX hij n
  obtain ⟨P, hP1, hP⟩ := subgroup_int (J := fun j => X j = X 0)
    (fun i j hi hj => by
      have h1 := hagree j hi
      rw [Int.zero_add] at h1
      exact h1.trans hj)
    (fun i hi => by
      have h1 := hagree (-i) hi
      rw [Int.zero_add, Int.add_right_neg] at h1
      exact h1.symm)
    hR (hXR.trans h0.symm)
  refine ⟨P, hP1, X, fun x => ?_, fun i j => ?_, fun i z => ⟨fun hz => h _ _ _ hz (hX i), fun hz => hz ▸ hX i⟩⟩
  · obtain ⟨n, _, hn⟩ := hw.irreducible x₀ x
    obtain ⟨Y, hY, hY0, hYn⟩ := exists_run_of_path hw hn
    have h1 := Run.agree hw h hX hY (h0.trans hY0.symm) n
    rw [Int.zero_add, hYn] at h1
    exact ⟨n, h1⟩
  · rw [← hP]
    constructor
    · intro hij
      have h1 := hagree (-j) hij
      rwa [Int.add_right_neg] at h1
    · intro hij
      have h1 := hagree j hij
      have e : i - j + j = i := by omega
      rwa [e, Int.zero_add] at h1

theorem cycle_of_unique_prev (hw : IsWorld step) (h : ∀ x y z, step x z → step y z → x = y) :
    ∃ P, IsCycle step P :=
  cycle_of_unique_next hw (unique_next_of_unique_prev hw h)

/-- In a deterministic cycle every state has one possible successor. -/
theorem IsCycle.unique_next {P : Nat} (h : IsCycle step P) : ∀ x z w, step x z → step x w → z = w := by
  obtain ⟨_, e, honto, _, hstep⟩ := h
  intro x z w hz hw
  obtain ⟨i, rfl⟩ := honto x
  exact ((hstep i z).mp hz).trans ((hstep i w).mp hw).symm

/-! ## The cycle `0 → 1 → … → M - 1 → 0` -/

section Count

variable {M : Nat} {step : Fin M → Fin M → Prop}

theorem path_count (h : ∀ x z : Fin M, step x z ↔ z.val = (x.val + 1) % M) :
    ∀ {n : Nat} {x z : Fin M}, Path step n x z ↔ z.val = (x.val + n) % M
  | 0, x, z => by
    rw [Nat.add_zero, Nat.mod_eq_of_lt x.isLt]
    exact ⟨fun hxz => congrArg Fin.val (show x = z from hxz).symm, fun hz => (Fin.ext hz).symm⟩
  | n + 1, x, z => by
    have hpos : 0 < M := Nat.lt_of_le_of_lt (Nat.zero_le _) x.isLt
    constructor
    · rintro ⟨y, hy, hyz⟩
      rw [(path_count h).mp hyz, (h x y).mp hy, Nat.mod_add_mod]
      congr 1
      omega
    · intro hz
      refine ⟨⟨(x.val + 1) % M, Nat.mod_lt _ hpos⟩, (h _ _).mpr rfl, (path_count h).mpr ?_⟩
      show z.val = ((x.val + 1) % M + n) % M
      rw [hz, Nat.mod_add_mod]
      congr 1
      omega

theorem isWorld_count (hM : 0 < M) (h : ∀ x z : Fin M, step x z ↔ z.val = (x.val + 1) % M) : IsWorld step := by
  refine ⟨⟨⟨0, hM⟩⟩, ⟨List.finRange _, List.mem_finRange⟩, fun x z => ?_⟩
  have hx := x.isLt
  refine ⟨M + z.val - x.val, by omega, (path_count h).mpr ?_⟩
  have e : x.val + (M + z.val - x.val) = z.val + M := by omega
  rw [e, Nat.add_mod_right, Nat.mod_eq_of_lt z.isLt]

/-- The states themselves are the values of the phase. -/
theorem isPhase_count (hM : 0 < M) (h : ∀ x z : Fin M, step x z ↔ z.val = (x.val + 1) % M) :
    IsPhase step M (fun x => (x.val : Int)) := by
  have hC : IsClock step M (fun x => (x.val : Int)) := by
    refine ⟨hM, fun c => ?_, fun x z hxz => ?_⟩
    · obtain ⟨n, hn, h1⟩ := exists_residue hM c
      exact ⟨⟨n, hn⟩, cong_symm h1⟩
    · show (M : Int) ∣ (z.val : Int) - ((x.val : Int) + 1)
      rw [(h x z).mp hxz]
      refine ⟨-(((x.val + 1) / M : Nat) : Int), ?_⟩
      have e := Nat.mod_add_div (x.val + 1) M
      have e' : (((x.val + 1) % M : Nat) : Int) + (M : Int) * (((x.val + 1) / M : Nat) : Int) = (x.val : Int) + 1 := by
        rw [← Int.natCast_mul]
        omega
      rw [Int.mul_neg]
      omega
  refine ⟨isPeriod_of_clock hC (x := ⟨0, hM⟩) ((path_count h).mpr ?_), hC⟩
  show 0 = (0 + M) % M
  rw [Nat.zero_add, Nat.mod_self]

end Count

end MutualImages
