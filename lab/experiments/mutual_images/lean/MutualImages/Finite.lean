import MutualImages.Statement

/-!
# Lemmas on finite sets, integers and sums

Core Lean has no library of finite sets. This file proves the few facts that the other files need: a surjective
map of a finite set into itself is injective, counting along injective and surjective maps, the least natural
number with a property, subgroups of `ℤ`, and the sum over a permutation of `0, …, p - 1`.
-/

namespace MutualImages

open Function

universe u v

/-! ## Least elements and subgroups of the integers -/

theorem exists_least {p : Nat → Prop} (h : ∃ n, p n) : ∃ n, p n ∧ ∀ m, p m → n ≤ m := by
  obtain ⟨n, hn⟩ := h
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hm : ∃ m, m < n ∧ p m
    · obtain ⟨m, hlt, hpm⟩ := hm
      exact ih m hlt hpm
    · refine ⟨n, hn, fun m hpm => ?_⟩
      by_cases hle : n ≤ m
      · exact hle
      · exact absurd ⟨m, by omega, hpm⟩ hm

/-- `a ≡ b`, `b ≡ c` give `a ≡ c` modulo `P`. -/
theorem cong_trans {P a b c : Int} (h₁ : P ∣ a - b) (h₂ : P ∣ b - c) : P ∣ a - c := by
  have h := Int.dvd_add h₁ h₂
  have e : a - b + (b - c) = a - c := by omega
  rwa [e] at h

theorem cong_symm {P a b : Int} (h : P ∣ a - b) : P ∣ b - a := by
  have h' := Int.dvd_neg.mpr h
  have e : -(a - b) = b - a := by omega
  rwa [e] at h'

theorem cong_of_eq {P a b : Int} (h : a = b) : P ∣ a - b := by
  subst h
  have e : a - a = 0 := by omega
  rw [e]
  exact Int.dvd_zero P

/-- The representative of `c` modulo `P` in `0, …, P - 1`. -/
theorem exists_residue {P : Nat} (hP : 1 ≤ P) (c : Int) : ∃ n : Nat, n < P ∧ (P : Int) ∣ c - n := by
  have h0 : 0 ≤ c % (P : Int) := Int.emod_nonneg c (by omega)
  have h1 : c % (P : Int) < P := Int.emod_lt_of_pos c (by omega)
  refine ⟨(c % (P : Int)).toNat, by omega, ?_⟩
  have h2 := Int.mul_ediv_add_emod c (P : Int)
  have h3 : ((c % (P : Int)).toNat : Int) = c % (P : Int) := Int.toNat_of_nonneg h0
  refine ⟨c / (P : Int), ?_⟩
  omega

/-- Two representatives in `0, …, P - 1` of the same class are equal. -/
theorem residue_unique {P : Nat} {m n : Nat} (hm : m < P) (hn : n < P) (h : (P : Int) ∣ (m : Int) - n) :
    m = n := by
  have h0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h (by omega)
  omega

/-- A set of integers that contains a positive number and is closed under sums and negation consists of the
multiples of its least positive element. -/
theorem subgroup_int {J : Int → Prop} (hadd : ∀ a b, J a → J b → J (a + b)) (hneg : ∀ a, J a → J (-a))
    {R : Nat} (hR : 1 ≤ R) (hJR : J R) : ∃ p : Nat, 1 ≤ p ∧ ∀ j : Int, J j ↔ (p : Int) ∣ j := by
  obtain ⟨p, ⟨hp1, hJp⟩, hmin⟩ := exists_least (p := fun n : Nat => 1 ≤ n ∧ J n) ⟨R, hR, hJR⟩
  have h0 : J 0 := by
    have h := hadd _ _ hJp (hneg _ hJp)
    have e : (p : Int) + -(p : Int) = 0 := by omega
    rwa [e] at h
  have hmulNat : ∀ n : Nat, J ((p : Int) * n) := by
    intro n
    induction n with
    | zero => simpa using h0
    | succ n ih =>
      have h := hadd _ _ ih hJp
      have e : (p : Int) * n + p = (p : Int) * ((n + 1 : Nat) : Int) := by
        rw [Int.natCast_add, Int.mul_add]; simp
      rwa [e] at h
  have hmul : ∀ n : Int, J ((p : Int) * n) := by
    intro n
    rcases Int.le_total 0 n with hn | hn
    · obtain ⟨m, rfl⟩ := Int.eq_ofNat_of_zero_le hn
      exact hmulNat m
    · obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le (a := -n) (by omega)
      have h := hneg _ (hmulNat m)
      have e : -((p : Int) * (m : Int)) = (p : Int) * n := by
        rw [← hm, Int.mul_neg, Int.neg_neg]
      rwa [e] at h
  refine ⟨p, hp1, fun j => ⟨fun hj => ?_, fun ⟨n, hn⟩ => hn ▸ hmul n⟩⟩
  obtain ⟨r, hr, n, hn⟩ := exists_residue hp1 j
  have hJr : J r := by
    have h := hadd _ _ hj (hneg _ (hmul n))
    have e : j + -((p : Int) * n) = r := by omega
    rwa [e] at h
  rcases Nat.eq_zero_or_pos r with h | h
  · subst h
    exact ⟨n, by omega⟩
  · exact absurd (hmin r ⟨h, hJr⟩) (by omega)

/-! ## Finite sets -/

/-- From a list that contains all elements one gets such a list without repetition. -/
theorem exists_nodup {α : Type u} (l : List α) : ∃ l' : List α, l'.Nodup ∧ ∀ a, a ∈ l ↔ a ∈ l' := by
  classical
  induction l with
  | nil => exact ⟨[], List.nodup_nil, fun a => Iff.rfl⟩
  | cons b t ih =>
    obtain ⟨t', hnd, hmem⟩ := ih
    by_cases hb : b ∈ t'
    · refine ⟨t', hnd, fun a => ?_⟩
      rw [List.mem_cons, hmem a]
      constructor
      · rintro (h | h)
        · exact h ▸ hb
        · exact h
      · exact Or.inr
    · refine ⟨b :: t', List.nodup_cons.mpr ⟨hb, hnd⟩, fun a => ?_⟩
      rw [List.mem_cons, List.mem_cons, hmem a]

theorem exists_size {α : Type u} (h : ∃ l : List α, ∀ a, a ∈ l) : ∃ n, Size α n := by
  obtain ⟨l, hl⟩ := h
  obtain ⟨l', hnd, hmem⟩ := exists_nodup l
  exact ⟨l'.length, l', hnd, rfl, fun a => (hmem a).mp (hl a)⟩

theorem finite_of_surj {α : Type u} {β : Type v} (h : ∃ l : List α, ∀ a, a ∈ l) {f : α → β}
    (hf : Surjective f) : ∃ l : List β, ∀ b, b ∈ l := by
  obtain ⟨l, hl⟩ := h
  refine ⟨l.map f, fun b => ?_⟩
  obtain ⟨a, rfl⟩ := hf b
  exact List.mem_map.mpr ⟨a, hl a, rfl⟩

theorem nodup_map_of_inj {α : Type u} {β : Type v} {f : α → β} (hf : Injective f) {l : List α}
    (h : l.Nodup) : (l.map f).Nodup :=
  List.pairwise_map.mpr (h.imp fun hne heq => hne (hf heq))

theorem size_le_of_inj {α : Type u} {β : Type v} {n m : Nat} (hα : Size α n) (hβ : Size β m) {f : α → β}
    (hf : Injective f) : n ≤ m := by
  obtain ⟨l, hnd, hlen, _⟩ := hα
  obtain ⟨l', _, hlen', hmem'⟩ := hβ
  have h := (nodup_map_of_inj hf hnd).length_le_of_subset (l₂ := l') (fun b _ => hmem' b)
  rw [List.length_map] at h
  omega

theorem size_le_of_surj {α : Type u} {β : Type v} {n m : Nat} (hα : Size α n) (hβ : Size β m) {f : α → β}
    (hf : Surjective f) : m ≤ n := by
  obtain ⟨l, _, hlen, hmem⟩ := hα
  obtain ⟨l', hnd', hlen', _⟩ := hβ
  have h := hnd'.length_le_of_subset (l₂ := l.map f) (fun b _ => by
    obtain ⟨a, rfl⟩ := hf b
    exact List.mem_map.mpr ⟨a, hmem a, rfl⟩)
  rw [List.length_map] at h
  omega

theorem size_unique {α : Type u} {n m : Nat} (h : Size α n) (h' : Size α m) : n = m :=
  Nat.le_antisymm (size_le_of_inj h h' (f := id) fun _ _ e => e) (size_le_of_inj h' h (f := id) fun _ _ e => e)

/-- A surjective map between finite sets with the same number of elements is injective. -/
theorem inj_of_surj_of_size {α : Type u} {β : Type v} {n : Nat} (hα : Size α n) (hβ : Size β n) {f : α → β}
    (hf : Surjective f) : Injective f := by
  classical
  intro a b hab
  by_cases hne : a = b
  · exact hne
  · exfalso
    obtain ⟨l, hnd, hlen, hmem⟩ := hα
    obtain ⟨l', hnd', hlen', _⟩ := hβ
    have hsub : l' ⊆ (l.erase b).map f := by
      intro c _
      obtain ⟨x, rfl⟩ := hf c
      by_cases hx : x = b
      · subst hx
        exact List.mem_map.mpr ⟨a, (List.mem_erase_of_ne hne).mpr (hmem a), hab⟩
      · exact List.mem_map.mpr ⟨x, (List.mem_erase_of_ne hx).mpr (hmem x), rfl⟩
    have h := hnd'.length_le_of_subset hsub
    rw [List.length_map, List.length_erase_of_mem (hmem b)] at h
    have hpos : 0 < l.length := List.length_pos_of_mem (hmem b)
    omega

/-- A surjective map of a finite set onto itself is injective. -/
theorem inj_of_surj {α : Type u} (h : ∃ l : List α, ∀ a, a ∈ l) {f : α → α} (hf : Surjective f) :
    Injective f := by
  obtain ⟨n, hn⟩ := exists_size h
  exact inj_of_surj_of_size hn hn hf

/-- Two surjections in opposite directions between finite sets are bijections. -/
theorem bij_of_surj_surj {α : Type u} {β : Type v} (hα : ∃ l : List α, ∀ a, a ∈ l) {f : α → β} {g : β → α}
    (hf : Surjective f) (hg : Surjective g) : Bijective f := by
  refine ⟨fun a b hab => ?_, hf⟩
  have hgf : Surjective (g ∘ f) := fun a => by
    obtain ⟨b, rfl⟩ := hg a
    obtain ⟨c, rfl⟩ := hf b
    exact ⟨c, rfl⟩
  exact inj_of_surj hα hgf (show g (f a) = g (f b) by rw [hab])

theorem size_of_bij {α : Type u} {β : Type v} {n : Nat} (hα : Size α n) {f : α → β} (hf : Bijective f) :
    Size β n := by
  obtain ⟨l, hnd, hlen, hmem⟩ := hα
  refine ⟨l.map f, nodup_map_of_inj hf.1 hnd, by rw [List.length_map, hlen], fun b => ?_⟩
  obtain ⟨a, rfl⟩ := hf.2 b
  exact List.mem_map.mpr ⟨a, hmem a, rfl⟩

theorem size_fin (n : Nat) : Size (Fin n) n :=
  ⟨List.finRange n, List.nodup_finRange n, List.length_finRange, List.mem_finRange⟩

theorem size_bool : Size Bool 2 :=
  ⟨[false, true], by simp, rfl, fun b => by cases b <;> simp⟩

/-- A set with `n` elements that embeds into `0, …, p - 1` has `n ≤ p`. -/
theorem size_le_of_inj_nat {α : Type u} {n p : Nat} (hα : Size α n) {f : α → Nat} (hlt : ∀ a, f a < p)
    (hf : ∀ a b, f a = f b → a = b) : n ≤ p :=
  size_le_of_inj hα (size_fin p) (f := fun a => (⟨f a, hlt a⟩ : Fin p))
    fun a b h => hf a b (congrArg Fin.val h)

/-- A set with `n` elements onto which `0, …, p - 1` is mapped has `n ≤ p`. -/
theorem size_le_of_surj_nat {α : Type u} {n p : Nat} (hα : Size α n) {f : Nat → α}
    (hf : ∀ a, ∃ i, i < p ∧ f i = a) : n ≤ p :=
  size_le_of_surj (size_fin p) hα (f := fun i : Fin p => f i.val) fun a => by
    obtain ⟨i, hi, rfl⟩ := hf a
    exact ⟨⟨i, hi⟩, rfl⟩

/-- A set with `n` elements into which `0, …, p - 1` embeds has `p ≤ n`. -/
theorem size_ge_of_inj_nat {α : Type u} {n p : Nat} (hα : Size α n) {f : Nat → α}
    (hf : ∀ i j, i < p → j < p → f i = f j → i = j) : p ≤ n :=
  size_le_of_inj (size_fin p) hα (f := fun i : Fin p => f i.val)
    fun i j h => Fin.ext (hf i.val j.val i.isLt j.isLt h)

/-- A set with at least two elements has size at least 2. -/
theorem two_le_size {α : Type u} {n : Nat} (hα : Size α n) {a b : α} (hab : a ≠ b) : 2 ≤ n := by
  refine size_le_of_inj size_bool hα (f := fun t => if t then a else b) ?_
  intro s t h
  cases s <;> cases t <;> simp_all

/-! ## Products and functions -/

theorem nodup_flatMap {α : Type u} {β : Type v} {l : List α} {f : α → List β} (hl : l.Nodup)
    (hf : ∀ a, a ∈ l → (f a).Nodup) (hdis : ∀ a b, a ≠ b → ∀ x, x ∈ f a → x ∉ f b) : (l.flatMap f).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a t ih =>
    rw [List.flatMap_cons, List.nodup_append]
    obtain ⟨ha, ht⟩ := List.nodup_cons.mp hl
    refine ⟨hf a List.mem_cons_self, ih ht fun b hb => hf b (List.mem_cons_of_mem a hb), ?_⟩
    intro x hx y hy hxy
    subst hxy
    obtain ⟨b, hb, hxb⟩ := List.mem_flatMap.mp hy
    exact hdis a b (fun e => ha (e ▸ hb)) x hx hxb

theorem length_flatMap_const {α : Type u} {β : Type v} (l : List α) (f : α → List β) (m : Nat)
    (h : ∀ a, (f a).length = m) : (l.flatMap f).length = l.length * m := by
  induction l with
  | nil => simp
  | cons a t ih =>
    rw [List.flatMap_cons, List.length_append, ih, h a, List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem size_prod {α : Type u} {β : Type v} {n m : Nat} (hα : Size α n) (hβ : Size β m) :
    Size (α × β) (n * m) := by
  obtain ⟨l, hnd, hlen, hmem⟩ := hα
  obtain ⟨l', hnd', hlen', hmem'⟩ := hβ
  refine ⟨l.flatMap fun a => l'.map (Prod.mk a), ?_, ?_, ?_⟩
  · refine nodup_flatMap hnd (fun a _ => nodup_map_of_inj (fun b c h => (Prod.mk.inj h).2) hnd') ?_
    intro a b hab x hx hx'
    obtain ⟨c, _, rfl⟩ := List.mem_map.mp hx
    obtain ⟨d, _, hd⟩ := List.mem_map.mp hx'
    exact hab (Prod.mk.inj hd).1.symm
  · rw [length_flatMap_const l _ m (fun a => by rw [List.length_map, hlen']), hlen]
  · intro ⟨a, b⟩
    exact List.mem_flatMap.mpr ⟨a, hmem a, List.mem_map.mpr ⟨b, hmem' b, rfl⟩⟩

/-- There are `q^N` functions that choose one of `q` elements at each of `N` places. -/
theorem size_pi {q : Nat} : ∀ {N : Nat} {S : Fin N → Type u}, (∀ i, Size (S i) q) →
    Size ((i : Fin N) → S i) (q ^ N)
  | 0, S, _ => ⟨[fun i => i.elim0], by simp, by simp, fun f => by
      rw [List.mem_singleton]; funext i; exact i.elim0⟩
  | N + 1, S, h => by
    have h1 := size_pi (N := N) (S := fun i => S i.succ) fun i => h i.succ
    have h2 := size_prod (h 0) h1
    have e : q * q ^ N = q ^ (N + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
    rw [e] at h2
    refine size_of_bij h2 (f := fun x => fun i => Fin.cases x.1 x.2 i) ⟨?_, ?_⟩
    · intro x y hxy
      apply Prod.ext
      · exact congrFun hxy 0
      · funext i
        exact congrFun hxy i.succ
    · intro f
      refine ⟨(f 0, fun i => f i.succ), ?_⟩
      funext i
      cases i using Fin.cases with
      | zero => rfl
      | succ i => rfl

/-! ## Sums -/

/-- `sumTo f p = f 0 + … + f (p - 1)`. -/
def sumTo (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sumTo f n + f n

theorem sumTo_congr {f g : Nat → Int} {P : Int} : ∀ {p : Nat}, (∀ i, i < p → P ∣ f i - g i) →
    P ∣ sumTo f p - sumTo g p
  | 0, _ => by simp [sumTo]
  | p + 1, h => by
    have h1 := sumTo_congr (p := p) fun i hi => h i (by omega)
    have h2 := h p (by omega)
    have h3 := Int.dvd_add h1 h2
    have e : sumTo f p - sumTo g p + (f p - g p) = sumTo f (p + 1) - sumTo g (p + 1) := by
      simp only [sumTo]; omega
    rwa [e] at h3

theorem sumTo_sub (f g : Nat → Int) : ∀ p, sumTo (fun i => f i - g i) p = sumTo f p - sumTo g p
  | 0 => by simp [sumTo]
  | p + 1 => by simp only [sumTo, sumTo_sub f g p]; omega

theorem sumTo_shift (f : Nat → Int) : ∀ p, sumTo (fun i => f (i + 1)) p = sumTo f p + f p - f 0
  | 0 => by simp [sumTo]
  | p + 1 => by simp only [sumTo, sumTo_shift f p]; omega

theorem sumTo_natCast (f : Nat → Nat) : ∀ p, sumTo (fun i => (f i : Int)) p = (((List.range p).map f).sum : Nat)
  | 0 => by simp [sumTo]
  | p + 1 => by
    simp only [sumTo, sumTo_natCast f p, List.range_succ, List.map_append, List.sum_append, List.map_cons,
      List.map_nil, List.sum_cons, List.sum_nil]
    omega

/-- The sum of `g 0, …, g (p - 1)` is `0 + 1 + … + (p - 1)` if `g` maps `0, …, p - 1` onto itself. -/
theorem sumTo_perm {p : Nat} {g : Nat → Nat} (hlt : ∀ i, i < p → g i < p)
    (hsurj : ∀ r, r < p → ∃ i, i < p ∧ g i = r) :
    sumTo (fun i => (g i : Int)) p = sumTo (fun i => (i : Int)) p := by
  have hinj : Injective (fun i : Fin p => (⟨g i.val, hlt i.val i.isLt⟩ : Fin p)) := by
    refine inj_of_surj ⟨List.finRange p, List.mem_finRange⟩ fun r => ?_
    obtain ⟨i, hi, hir⟩ := hsurj r.val r.isLt
    exact ⟨⟨i, hi⟩, Fin.ext hir⟩
  have hperm : ((List.range p).map g).Perm (List.range p) := by
    refine (List.perm_ext_iff_of_nodup ?_ List.nodup_range).mpr fun r => ?_
    · refine List.pairwise_map.mpr ?_
      refine List.Pairwise.imp_of_mem ?_ (List.nodup_range (n := p))
      intro i j hi hj hij h
      rw [List.mem_range] at hi hj
      have h' := hinj (a₁ := ⟨i, hi⟩) (a₂ := ⟨j, hj⟩) (Fin.ext h)
      exact hij (congrArg Fin.val h')
    · rw [List.mem_map, List.mem_range]
      constructor
      · rintro ⟨i, hi, rfl⟩
        exact hlt i (List.mem_range.mp hi)
      · intro hr
        obtain ⟨i, hi, hir⟩ := hsurj r hr
        exact ⟨i, List.mem_range.mpr hi, hir⟩
  rw [sumTo_natCast g p, hperm.sum_nat]
  have h := sumTo_natCast id p
  rw [List.map_id] at h
  exact h.symm

theorem sumTo_id : ∀ p : Nat, 2 * sumTo (fun i => (i : Int)) p = (p : Int) * p - p
  | 0 => by simp [sumTo]
  | p + 1 => by
    have h := sumTo_id p
    simp only [sumTo, Int.mul_add, h, Int.natCast_add, Int.add_mul]
    simp only [Int.natCast_one, Int.mul_one, Int.one_mul]
    omega

end MutualImages
