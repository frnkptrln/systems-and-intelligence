import MutualImages.StatementWindows
import MutualImages.Cycle

/-!
# Theorems 6.1(b), (c), 6.2 and 6.3(b)

For 6.2 the appendix counts exit states class by class. Here the count is a map: let `β₁`, `β₂` read the last
visits. Then `β₂` maps the exit states of window 2 onto those of window 1, and `β₁` the other way round. Between
finite sets, two surjections in opposite directions are bijections, so an exit state also determines the exit
state that follows it. That all exit states lie on one cycle follows from irreducibility (`exit_chain`).

For 6.3(b) the proof shows directly that every state has only one possible predecessor.
-/

namespace MutualImages

open Function

universe u

variable {Ω : Type u} {step : Ω → Ω → Prop} {A B A₁ A₂ : Ω → Bool} {X : Int → Ω}

theorem TwoWindows.symm (h : TwoWindows step A₁ A₂) : TwoWindows step A₂ A₁ :=
  ⟨h.world, h.nonempty₂, h.nonempty₁, fun x hx => h.disjoint x ⟨hx.2, hx.1⟩⟩

/-- A relation that gives at most one value is a function where it is defined. -/
theorem exists_fun {α β : Type _} [Nonempty β] {R : α → β → Prop} (h : ∀ a b b', R a b → R a b' → b = b') :
    ∃ f : α → β, ∀ a b, R a b → b = f a := by
  classical
  exact ⟨fun a => Classical.epsilon (R a), fun a b hab => h a _ _ hab (Classical.epsilon_spec ⟨b, hab⟩)⟩

/-! ## Times of visits -/

theorem exists_lastVisit {s t : Int} (hst : s < t) (hs : A (X s)) : ∃ r, s ≤ r ∧ LastVisitTime A X t r := by
  have hback : ∀ {r : Int}, r < t → A (X r) → 1 ≤ (t - r).toNat ∧ A (X (t - ((t - r).toNat : Int))) := by
    intro r hr hAr
    have e : t - ((t - r).toNat : Int) = r := by omega
    exact ⟨by omega, by rw [e]; exact hAr⟩
  obtain ⟨n, ⟨hn1, hn⟩, hmin⟩ := exists_least (p := fun n : Nat => 1 ≤ n ∧ A (X (t - n))) ⟨_, hback hst hs⟩
  have hle := hmin _ (hback hst hs)
  refine ⟨t - n, by omega, by omega, hn, fun r h1 h2 hr => ?_⟩
  have h3 := hmin _ (hback h2 hr)
  omega

theorem exists_firstVisit {s t : Int} (hst : s < t) (ht : A (X t)) :
    ∃ r, s < r ∧ r ≤ t ∧ A (X r) ∧ ∀ q, s < q → q < r → ¬ A (X q) := by
  have hfwd : ∀ {r : Int}, s < r → A (X r) → 1 ≤ (r - s).toNat ∧ A (X (s + ((r - s).toNat : Int))) := by
    intro r hr hAr
    have e : s + ((r - s).toNat : Int) = r := by omega
    exact ⟨by omega, by rw [e]; exact hAr⟩
  obtain ⟨n, ⟨hn1, hn⟩, hmin⟩ := exists_least (p := fun n : Nat => 1 ≤ n ∧ A (X (s + n))) ⟨_, hfwd hst ht⟩
  have hle := hmin _ (hfwd hst ht)
  refine ⟨s + n, by omega, by omega, hn, fun q h1 h2 hq => ?_⟩
  have h3 := hmin _ (hfwd h1 hq)
  omega

theorem LastVisitTime.unique {t s s' : Int} (h : LastVisitTime A X t s) (h' : LastVisitTime A X t s') :
    s = s' := by
  rcases Int.lt_trichotomy s s' with h1 | h1 | h1
  · exact absurd h'.2.1 (h.2.2 s' h1 h'.1)
  · exact h1
  · exact absurd h.2.1 (h'.2.2 s h1 h.1)

/-- Joining the past of `X` before the time `c` to the future of `Y` after the time `c'`. -/
theorem exists_join {Y : Int → Ω} (hX : Run step X) (hY : Run step Y) {c c' : Int} (h : X c = Y c') :
    ∃ Z, Run step Z ∧ (∀ t, t ≤ c → Z t = X t) ∧ ∀ t, c ≤ t → Z t = Y (t - c + c') := by
  refine ⟨fun t => if t ≤ c then X t else Y (t - c + c'), fun t => ?_, fun t ht => by simp [ht], fun t ht => ?_⟩
  · by_cases h1 : t + 1 ≤ c
    · simpa [show t ≤ c by omega, h1] using hX t
    · have e : t + 1 - c + c' = t - c + c' + 1 := by omega
      by_cases h0 : t ≤ c
      · have e0 : t = c := by omega
        subst e0
        have h2 := hY c'
        rw [← h] at h2
        have e1 : t - t + c' + 1 = c' + 1 := by omega
        simpa [h1, e, e1] using h2
      · simpa [h0, h1, e] using hY (t - c + c')
  · by_cases h0 : t ≤ c
    · have e0 : t = c := by omega
      subst e0
      simp [h]
    · simp [h0]

/-- Every state can be reached, at any given time, in a run that has been in the window `A` before. -/
theorem exists_run_with_past (hw : IsWorld step) (hA : ∃ x, A x) (x : Ω) (t : Int) :
    ∃ X s, Run step X ∧ X t = x ∧ LastVisitTime A X t s := by
  obtain ⟨a, ha⟩ := hA
  obtain ⟨n, hn, hp⟩ := hw.irreducible a x
  obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hw hp
  have hrun := hY.shift (n - t)
  have e1 : t + ((n : Int) - t) = n := by omega
  have e2 : t - (n : Int) + (n - t) = 0 := by omega
  obtain ⟨s, _, hs⟩ := exists_lastVisit (A := A) (X := fun r => Y (r + (n - t))) (s := t - n) (t := t) (by omega)
    (by show A (Y (t - n + (n - t))); rw [e2, h0]; exact ha)
  exact ⟨_, s, hrun, by show Y (t + (n - t)) = x; rw [e1, h1], hs⟩

/-! ## Theorem 6.1(b) -/

theorem PathOutside.exists_run (hw : IsWorld step) {a b : Ω} (hb : A b) (h : PathOutside step A b a) :
    ∃ X s, Run step X ∧ X 0 = a ∧ X s = b ∧ LastVisitTime A X 0 s := by
  induction h with
  | single hba =>
    obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hw (Path.one hba)
    have e : (-1 : Int) + 1 = 0 := by omega
    refine ⟨_, -1, hY.shift 1, h1, by show Y (-1 + 1) = b; rw [e, h0], by omega, ?_, fun r h1 h2 => by omega⟩
    show A (Y (-1 + 1))
    rw [e, h0]
    exact hb
  | @extend x a _ hx hxa ih =>
    obtain ⟨X, s, hX, hX0, hXs, hs⟩ := ih
    obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hw (Path.one hxa)
    obtain ⟨Z, hZ, hpast, hfut⟩ := exists_join hX hY (hX0.trans h0.symm)
    have hs0 := hs.1
    refine ⟨_, s - 1, hZ.shift 1, ?_, ?_, by omega, ?_, fun r h2 h3 => ?_⟩
    · show Z (0 + 1) = a
      rw [hfut _ (by omega)]
      exact h1
    · show Z (s - 1 + 1) = b
      have e : s - 1 + 1 = s := by omega
      rw [e, hpast _ (by omega), hXs]
    · show A (Z (s - 1 + 1))
      have e : s - 1 + 1 = s := by omega
      rw [e, hpast _ (by omega)]
      exact hs.2.1
    · show ¬ A (Z (r + 1))
      rw [hpast _ (by omega)]
      by_cases h4 : r + 1 = 0
      · rw [h4, hX0]
        exact hx
      · exact hs.2.2 _ (by omega) (by omega)

theorem LastVisitTime.pathOutside (hX : Run step X) {t s : Int} (h : LastVisitTime A X t s) :
    PathOutside step A (X s) (X t) := by
  have key : ∀ n : Nat, s + n + 1 ≤ t → PathOutside step A (X s) (X (s + n + 1)) := by
    intro n
    induction n with
    | zero =>
      intro _
      have e : s + ((0 : Nat) : Int) + 1 = s + 1 := by omega
      rw [e]
      exact PathOutside.single (hX s)
    | succ n ih =>
      intro hn
      have e : s + ((n + 1 : Nat) : Int) = s + n + 1 := by omega
      rw [e]
      exact PathOutside.extend (ih (by omega)) (h.2.2 _ (by omega) (by omega)) (hX _)
  have h1 := h.1
  have h2 := key (t - s - 1).toNat (by omega)
  have e : s + ((t - s - 1).toNat : Int) + 1 = t := by omega
  rwa [e] at h2

theorem theorem_6_1_b : Theorem_6_1_b.{u} := by
  intro Ω step A₁ A₂ hW
  constructor
  · rintro ⟨β, hβ⟩ a ha b b' hb hb' h h'
    have key : ∀ {b}, A₂ b → PathOutside step A₂ b a → b = β a := by
      intro b hb h
      obtain ⟨X, s, hX, h0, h1, hs⟩ := h.exists_run hW.world hb
      have h2 := hβ X hX 0 s (by rw [h0]; exact ha) hs
      rwa [h0, h1] at h2
    exact (key hb h).trans (key hb' h').symm
  · intro h
    haveI := hW.world.nonempty
    obtain ⟨β, hβ⟩ := exists_fun (R := fun a b => A₁ a ∧ A₂ b ∧ PathOutside step A₂ b a)
      fun a b b' hb hb' => h a hb.1 b b' hb.2.1 hb'.2.1 hb.2.2 hb'.2.2
    exact ⟨β, fun X hX t s ht hs => hβ _ _ ⟨ht, hs.2.1, hs.pathOutside hX⟩⟩

/-! ## Theorem 6.1(c) -/

/-- For every state `a` of window 1 there is a step into window 1 from a state `x` such that every state of window
1 that can be entered from `x` has the last visit `β a`. -/
theorem exists_entry (hW : TwoWindows step A₁ A₂) {β : Ω → Ω} (hβ : HoldsLastVisitBy step A₁ A₂ β) {a : Ω}
    (ha : A₁ a) : ∃ x c, ¬ A₁ x ∧ A₁ c ∧ step x c ∧ ∀ c', A₁ c' → step x c' → β c' = β a := by
  obtain ⟨X, s, hX, h0, hs⟩ := exists_run_with_past hW.world hW.nonempty₂ a 0
  have hs0 := hs.1
  have hA : A₁ (X 0) := by rw [h0]; exact ha
  -- the first entry into window 1 after the time `s`
  obtain ⟨r, hr1, hr2, hAr, hmin⟩ := exists_firstVisit hs0 hA
  have hout : ¬ A₁ (X (r - 1)) := by
    by_cases h1 : s = r - 1
    · rw [← h1]
      exact fun h => hW.disjoint _ ⟨h, hs.2.1⟩
    · exact hmin _ (by omega) (by omega)
  have e : r - 1 + 1 = r := by omega
  refine ⟨X (r - 1), X r, hout, hAr, by have h := hX (r - 1); rwa [e] at h, fun c' hc' hstep => ?_⟩
  obtain ⟨Y, hY, hY0, hY1⟩ := exists_run_of_path hW.world (Path.one hstep)
  obtain ⟨Z, hZ, hpast, hfut⟩ := exists_join hX hY hY0.symm
  have hZr : Z r = c' := by
    rw [hfut r (by omega)]
    have e1 : r - (r - 1) + 0 = 1 := by omega
    rw [e1]
    exact hY1
  have hlast : LastVisitTime A₂ Z r s := by
    refine ⟨hr1, by rw [hpast s (by omega)]; exact hs.2.1, fun q h1 h2 => ?_⟩
    rw [hpast q (by omega)]
    exact hs.2.2 q h1 (by omega)
  have h1 := hβ Z hZ r s (by rw [hZr]; exact hc') hlast
  have h2 := hβ X hX 0 s hA hs
  rw [hZr, hpast s (by omega)] at h1
  rw [h0] at h2
  exact h1.symm.trans h2

theorem theorem_6_1_c : Theorem_6_1_c.{u} := by
  intro Ω step A₁ A₂ hW β hβ ⟨a, a', ha, ha', hne⟩ hs
  obtain ⟨x, c, hx, hc, hxc, h⟩ := exists_entry hW hβ ha
  obtain ⟨x', c', hx', hc', hxc', h'⟩ := exists_entry hW hβ ha'
  exact hne ((h c hc hxc).symm.trans (h' c hc (hs x x' c c' hx hx' hc hc' hxc hxc')))

/-! ## Exit states -/

theorem IsExitTime.mem {s : Int} (h : IsExitTime A B X s) : A (X s) := by
  obtain ⟨_, _, h⟩ := h
  exact h.2.1

theorem IsExitState.mem {x : Ω} (h : IsExitState step A B x) : A x := by
  obtain ⟨X, s, _, hs, rfl⟩ := h
  exact hs.mem

/-- The last visit of window `A`, seen from a visit of window `B`, is an exit state of `A`. -/
theorem exit_of_mem (hW : TwoWindows step A B) {β : Ω → Ω} (hβ : HoldsLastVisitBy step B A β) {y : Ω}
    (hy : B y) : IsExitState step A B (β y) := by
  obtain ⟨X, s, hX, h0, hs⟩ := exists_run_with_past hW.world hW.nonempty₁ y 0
  have hB : B (X 0) := by rw [h0]; exact hy
  refine ⟨X, s, hX, ⟨0, hB, hs⟩, ?_⟩
  rw [hβ X hX 0 s hB hs, h0]

/-- Every exit state of `A` is followed by some exit state of `B`. -/
theorem exists_followedBy (hW : TwoWindows step A B) {x : Ω} (hx : IsExitState step A B x) :
    ∃ y, FollowedBy step A B x y := by
  obtain ⟨X, s, hX, ⟨t, hBt, hs⟩, rfl⟩ := hx
  -- after the visit to `B` at the time `t`, let the world go back to `A`
  obtain ⟨a, ha⟩ := hW.nonempty₁
  obtain ⟨n, hn, hp⟩ := hW.world.irreducible (X t) a
  obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hW.world hp
  obtain ⟨Z, hZ, hpast, hfut⟩ := exists_join hX hY h0.symm
  have hA : A (Z (t + n)) := by
    rw [hfut _ (by omega)]
    have e : t + (n : Int) - t + 0 = n := by omega
    rw [e, h1]
    exact ha
  obtain ⟨r, hr1, hr2, hAr, hrmin⟩ := exists_firstVisit (s := t) (by omega) hA
  obtain ⟨q, hq1, hq⟩ := exists_lastVisit (A := B) (X := Z) (s := t) (t := r) hr1 (by
    rw [hpast t (by omega)]; exact hBt)
  have hst := hs.1
  refine ⟨Z q, Z, s, q, hZ, ⟨by omega, ?_, fun u hu1 hu2 => ?_⟩, ⟨r, hAr, hq⟩, hpast s (by omega), rfl⟩
  · rw [hpast s (by omega)]
    exact hs.2.1
  · by_cases h2 : u < t
    · rw [hpast u (by omega)]
      exact hs.2.2 u hu1 h2
    · by_cases h3 : u = t
      · subst h3
        rw [hpast u (by omega)]
        exact fun h => hW.disjoint _ ⟨h, hBt⟩
      · have hqr := hq.1
        exact hrmin u (by omega) (by omega)

/-- If `β` reads the last visit of `A` off the states of `B`, then `x` is followed by `y` exactly when `y` is an
exit state of `B` and `x = β y`. -/
theorem followedBy_iff (hW : TwoWindows step A B) {β : Ω → Ω} (hβ : HoldsLastVisitBy step B A β) {x y : Ω} :
    FollowedBy step A B x y ↔ IsExitState step B A y ∧ x = β y := by
  constructor
  · rintro ⟨X, s, t, hX, hs, ht, rfl, rfl⟩
    exact ⟨⟨X, t, hX, ht, rfl⟩, hβ X hX t s ht.mem hs⟩
  · rintro ⟨⟨X, t, hX, ⟨r, hAr, ht⟩, rfl⟩, rfl⟩
    -- give the run a past in which it was in `A`
    obtain ⟨Y, s, hY, h0, hs⟩ := exists_run_with_past hW.world hW.nonempty₁ (X t) t
    obtain ⟨Z, hZ, hpast, hfut⟩ := exists_join hY hX h0
    have hfut : ∀ q, t ≤ q → Z q = X q := by
      intro q hq
      rw [hfut q hq]
      congr 1
      omega
    have hst := hs.1
    have htr := ht.1
    have hsZ : LastVisitTime A Z t s := by
      refine ⟨hst, ?_, fun q h1 h2 => ?_⟩
      · rw [hpast s (by omega)]
        exact hs.2.1
      · rw [hpast q (by omega)]
        exact hs.2.2 q h1 h2
    have htZ : IsExitTime B A Z t := by
      refine ⟨r, by rw [hfut r (by omega)]; exact hAr, htr, ?_, fun q h1 h2 => ?_⟩
      · rw [hfut t (by omega)]
        exact ht.2.1
      · rw [hfut q (by omega)]
        exact ht.2.2 q h1 h2
    refine ⟨Z, s, t, hZ, hsZ, htZ, ?_, hfut t (by omega)⟩
    rw [hβ Z hZ t s htZ.mem hsZ, hfut t (by omega)]

/-! ## Theorem 6.2 -/

section Cycle

variable (β₁ β₂ : Ω → Ω)

/-- One round backwards, on the exit states of window 1: from an exit state to the exit state of window 1 that came
before it. -/
def back (step : Ω → Ω → Prop) (A₁ A₂ : Ω → Bool) (x z : {x : Ω // IsExitState step A₁ A₂ x}) : Prop :=
  z.1 = β₂ (β₁ x.1)

variable {β₁ β₂}

/-- Going back from the time `t` along a run, round by round, one comes to every earlier exit state of window
1. -/
theorem exit_chain (hW : TwoWindows step A₁ A₂) (h₁ : HoldsLastVisitBy step A₁ A₂ β₁)
    (h₂ : HoldsLastVisitBy step A₂ A₁ β₂) (hX : Run step X) {s t' : Int} (ht' : A₂ (X t'))
    (hs : LastVisitTime A₁ X t' s) (hexit : IsExitState step A₁ A₂ (X s)) :
    ∀ (n : Nat) (t : Int), t - t' ≤ n → t' < t → ∀ hx : IsExitState step A₁ A₂ (X t),
      ∃ m, 1 ≤ m ∧ Path (back β₁ β₂ step A₁ A₂) m ⟨X t, hx⟩ ⟨X s, hexit⟩ := by
  intro n
  induction n with
  | zero => intro t h1 h2; omega
  | succ n ih =>
    intro t htn htt hx
    obtain ⟨r, hr1, hr⟩ := exists_lastVisit htt ht'
    have hst := hs.1
    obtain ⟨q, hq1, hq⟩ := exists_lastVisit (A := A₁) (X := X) (s := s) (t := r) (by omega) hs.2.1
    have e1 : X r = β₁ (X t) := h₁ X hX t r hx.mem hr
    have e2 : X q = β₂ (X r) := h₂ X hX r q hr.2.1 hq
    rw [e1] at e2
    by_cases hqs : q = s
    · subst hqs
      exact ⟨1, Nat.le_refl 1, Path.one e2⟩
    · have hqt : t' < q := by
        rcases Int.lt_trichotomy q t' with h3 | h3 | h3
        · exact absurd hq.2.1 (hs.2.2 q (by omega) h3)
        · subst h3
          exact absurd ⟨hq.2.1, ht'⟩ (hW.disjoint _)
        · exact h3
      have hqx : IsExitState step A₁ A₂ (X q) := ⟨X, q, hX, ⟨r, hr.2.1, hq⟩, rfl⟩
      have h3 := hq.1
      have h4 := hr.1
      obtain ⟨m, hm, hp⟩ := ih q (by omega) hqt hqx
      exact ⟨m + 1, by omega, ⟨X q, hqx⟩, e2, hp⟩

theorem finite_subtype (h : ∃ l : List Ω, ∀ x, x ∈ l) (Q : Ω → Prop) :
    ∃ l : List {x : Ω // Q x}, ∀ x, x ∈ l := by
  classical
  obtain ⟨l, hl⟩ := h
  refine ⟨l.filterMap fun x => if hx : Q x then some ⟨x, hx⟩ else none, fun x => ?_⟩
  exact List.mem_filterMap.mpr ⟨x.1, hl x.1, by simp [x.2]⟩

/-- The exit states of window 1 with the step `back` form a world. -/
theorem back_isWorld (hW : TwoWindows step A₁ A₂) (h₁ : HoldsLastVisitBy step A₁ A₂ β₁)
    (h₂ : HoldsLastVisitBy step A₂ A₁ β₂) : IsWorld (back β₁ β₂ step A₁ A₂) := by
  refine ⟨?_, finite_subtype hW.world.finite _, fun x z => ?_⟩
  · obtain ⟨y, hy⟩ := hW.nonempty₂
    exact ⟨⟨_, exit_of_mem hW h₂ hy⟩⟩
  · -- a run that leaves window 1 from `z` and later comes to `x`
    obtain ⟨z, hz⟩ := z
    obtain ⟨x, hx⟩ := x
    obtain ⟨X, s, hX, ⟨t', ht', hs⟩, rfl⟩ := id hz
    obtain ⟨n, hn, hp⟩ := hW.world.irreducible (X t') x
    obtain ⟨Y, hY, h0, h1⟩ := exists_run_of_path hW.world hp
    obtain ⟨Z, hZ, hpast, hfut⟩ := exists_join hX hY h0.symm
    have hst := hs.1
    have e1 : Z (t' + n) = x := by
      rw [hfut _ (by omega)]
      have e : t' + (n : Int) - t' + 0 = n := by omega
      rw [e, h1]
    have e2 : Z s = X s := hpast s (by omega)
    have hs' : LastVisitTime A₁ Z t' s := by
      refine ⟨hst, by rw [e2]; exact hs.2.1, fun q h3 h4 => ?_⟩
      rw [hpast q (by omega)]
      exact hs.2.2 q h3 h4
    obtain ⟨m, hm, hpath⟩ := exit_chain hW h₁ h₂ hZ (by rw [hpast t' (by omega)]; exact ht') hs' (by rw [e2]; exact hz)
      n (t' + n) (by omega) (by omega) (by rw [e1]; exact hx)
    refine ⟨m, hm, ?_⟩
    have e3 : (⟨Z (t' + n), by rw [e1]; exact hx⟩ : {x : Ω // IsExitState step A₁ A₂ x}) = ⟨x, hx⟩ :=
      Subtype.ext e1
    have e4 : (⟨Z s, by rw [e2]; exact hz⟩ : {x : Ω // IsExitState step A₁ A₂ x}) = ⟨X s, hz⟩ :=
      Subtype.ext e2
    rw [e3, e4] at hpath
    exact hpath

end Cycle

theorem theorem_6_2_c : Theorem_6_2_c.{u} := by
  intro Ω step A₁ A₂ hW ⟨β₁, h₁⟩ ⟨β₂, h₂⟩
  have hworld := back_isWorld hW h₁ h₂
  obtain ⟨p, hp1, e, honto, heq, hstep⟩ := cycle_of_unique_next hworld
    fun x z w hz hzw => Subtype.ext (Eq.trans hz (Eq.symm hzw))
  -- `a i` is the exit state `e (-i)`; `b i` is the last visit of window 2 before `a (i + 1)`
  have hback : ∀ i : Int, β₂ (β₁ (e (-(i + 1))).1) = (e (-i)).1 := by
    intro i
    have h := (hstep (-(i + 1)) (e (-(i + 1) + 1))).mpr rfl
    have e1 : -(i + 1) + 1 = -i := by omega
    rw [e1] at h
    exact Eq.symm h
  have ha : ∀ i j : Int, (e (-i)).1 = (e (-j)).1 ↔ (p : Int) ∣ i - j := by
    intro i j
    have e1 : -i - -j = -(i - j) := by omega
    rw [← Subtype.ext_iff, heq, e1, Int.dvd_neg]
  have hexit₁ : ∀ x, IsExitState step A₁ A₂ x ↔ ∃ i : Int, x = (e (-i)).1 := by
    intro x
    constructor
    · intro hx
      obtain ⟨i, hi⟩ := honto ⟨x, hx⟩
      exact ⟨-i, by rw [Int.neg_neg, hi]⟩
    · rintro ⟨i, rfl⟩
      exact (e (-i)).2
  have hexit₂ : ∀ y, IsExitState step A₂ A₁ y ↔ ∃ i : Int, y = β₁ (e (-(i + 1))).1 := by
    intro y
    constructor
    · intro hy
      obtain ⟨x, hyx⟩ := exists_followedBy hW.symm hy
      obtain ⟨hx, hyx⟩ := (followedBy_iff hW.symm h₁).mp hyx
      subst hyx
      obtain ⟨i, rfl⟩ := (hexit₁ x).mp hx
      exact ⟨i - 1, by rw [show i - 1 + 1 = i by omega]⟩
    · rintro ⟨i, rfl⟩
      exact exit_of_mem hW.symm h₁ (e (-(i + 1))).2.mem
  have hb : ∀ i j : Int, β₁ (e (-(i + 1))).1 = β₁ (e (-(j + 1))).1 ↔ (p : Int) ∣ i - j := by
    intro i j
    constructor
    · intro h
      have h1 := congrArg β₂ h
      rw [hback, hback] at h1
      exact (ha i j).mp h1
    · intro h
      have h1 : (p : Int) ∣ i + 1 - (j + 1) := by
        have e1 : i + 1 - (j + 1) = i - j := by omega
        rwa [e1]
      rw [(ha _ _).mpr h1]
  refine ⟨p, fun i => (e (-i)).1, fun i => β₁ (e (-(i + 1))).1, hp1, ha, hb, hexit₁, hexit₂, fun x y => ?_,
    fun y x => ?_⟩
  · rw [followedBy_iff hW h₂, hexit₂]
    constructor
    · rintro ⟨⟨i, rfl⟩, rfl⟩
      exact ⟨i, hback i, rfl⟩
    · rintro ⟨i, rfl, rfl⟩
      exact ⟨⟨i, rfl⟩, (hback i).symm⟩
  · rw [followedBy_iff hW.symm h₁, hexit₁]
    constructor
    · rintro ⟨⟨i, rfl⟩, rfl⟩
      have e1 : i - 1 + 1 = i := by omega
      refine ⟨i - 1, ?_, by rw [e1]⟩
      show β₁ (e (-i)).1 = β₁ (e (-(i - 1 + 1))).1
      rw [e1]
    · rintro ⟨i, rfl, rfl⟩
      exact ⟨⟨i + 1, rfl⟩, rfl⟩

theorem theorem_6_2_c_own_exit : Theorem_6_2_c_own_exit.{u} := by
  intro Ω step A₁ A₂ hW h₁ h₂
  haveI := hW.world.nonempty
  obtain ⟨p, a, b, _, ha, hb, _, _, hab, _⟩ := theorem_6_2_c Ω step A₁ A₂ hW h₁ h₂
  obtain ⟨ε, hε⟩ := exists_fun (R := FollowedBy step A₁ A₂) fun x y y' h h' => by
    obtain ⟨i, rfl, rfl⟩ := (hab _ _).mp h
    obtain ⟨j, hij, rfl⟩ := (hab _ _).mp h'
    exact (hb i j).mpr ((ha i j).mp hij)
  exact ⟨ε, fun X hX t s r ht hs hr => hε _ _ ⟨X, r, s, hX, hr, ⟨t, ht, hs⟩, rfl, rfl⟩⟩

theorem theorem_6_2_e_four_states : Theorem_6_2_e_four_states.{u} := by
  intro Ω step A₁ A₂ hW β₁ β₂ h₁ h₂ ⟨a, a', ha, ha', hne⟩ ⟨b, b', hb, hb', hne'⟩ n hn
  have m₁ := (exit_of_mem hW.symm h₁ ha).mem
  have m₁' := (exit_of_mem hW.symm h₁ ha').mem
  have m₂ := (exit_of_mem hW h₂ hb).mem
  have m₂' := (exit_of_mem hW h₂ hb').mem
  have hdis : ∀ {x y}, A₁ x → A₂ y → y ≠ x := fun hx hy h => hW.disjoint _ ⟨hx, h ▸ hy⟩
  obtain ⟨l, _, hlen, hmem⟩ := hn
  have hnd : [β₁ a, β₁ a', β₂ b, β₂ b'].Nodup := by
    simp [hne, hne', hdis m₂ m₁, hdis m₂' m₁, hdis m₂ m₁', hdis m₂' m₁']
  have h := hnd.length_le_of_subset (l₂ := l) fun x _ => hmem x
  rw [hlen] at h
  exact h

/-! ## Theorem 6.3(b) -/

theorem visits_last {s : Int} {n : Nat} (hn : 1 ≤ n) (h : A (X (s + n))) :
    (visits A X s n).getLast? = some (X (s + n)) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have e : s + 1 + (m : Int) = s + ((m + 1 : Nat) : Int) := by omega
  unfold visits
  rw [List.range_succ, List.map_append, List.filter_append, List.map_cons, List.map_nil, e,
    List.filter_cons_of_pos h, List.filter_nil, List.getLast?_concat]

theorem visits_all {s : Int} {n : Nat} (h : ∀ r, s < r → r ≤ s + n → A (X r)) :
    visits A X s n = (List.range n).map fun i : Nat => X (s + 1 + i) := by
  unfold visits
  rw [List.filter_eq_self]
  intro x hx
  obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
  rw [List.mem_range] at hi
  exact h _ (by omega) (by omega)

/-- In a world covered by two windows that hold each other's last sojourn, a state of window `B` has only one
possible predecessor. -/
theorem unique_prev_of_sojourns (hW : TwoWindows step A B) (hcov : ∀ x, A x ∨ B x)
    (hA : HoldsLastSojourn step A B) (hB : HoldsLastSojourn step B A) {w w' z : Ω} (hz : B z) (hw : step w z)
    (hw' : step w' z) : w = w' := by
  obtain ⟨WA, hWA⟩ := hA
  obtain ⟨WB, hWB⟩ := hB
  -- a run through `z` at time 0 that goes on to window `A`, first reached at the time `m`
  obtain ⟨a, ha⟩ := hW.nonempty₁
  obtain ⟨n, hn, hp⟩ := hW.world.irreducible z a
  obtain ⟨F, hF, hF0, hFn⟩ := exists_run_of_path hW.world hp
  obtain ⟨m, hm0, _, hAm, hmmin⟩ := exists_firstVisit (A := A) (X := F) (s := 0) (t := n) (by omega)
    (by rw [hFn]; exact ha)
  have hFB : ∀ r, 0 ≤ r → r < m → B (F r) := by
    intro r h1 h2
    by_cases h3 : r = 0
    · rw [h3, hF0]
      exact hz
    · exact (hcov (F r)).resolve_left (hmmin r (by omega) h2)
  -- the same with a given predecessor `v` of `z` at time -1 and a window `C` visited before
  have hrun : ∀ (C : Ω → Bool), (∃ x, C x) → ∀ v, step v z →
      ∃ Y s, Run step Y ∧ Y (-1) = v ∧ (∀ r, 0 ≤ r → Y r = F r) ∧ LastVisitTime C Y (-1) s := by
    intro C hC v hv
    obtain ⟨Y₀, s, hY₀, h0, hs⟩ := exists_run_with_past hW.world hC v (-1)
    obtain ⟨Y₁, hY₁, h1, h2⟩ := exists_run_of_path hW.world (Path.one hv)
    obtain ⟨Y₂, hY₂, hpast₂, hfut₂⟩ := exists_join hY₀ hY₁ (h0.trans h1.symm)
    have e0 : Y₂ 0 = F 0 := by
      rw [hfut₂ 0 (by omega), hF0]
      exact h2
    obtain ⟨Y, hY, hpast, hfut⟩ := exists_join hY₂ hF e0
    have hYpast : ∀ r, r ≤ -1 → Y r = Y₀ r := fun r hr => by rw [hpast r (by omega), hpast₂ r hr]
    refine ⟨Y, s, hY, by rw [hYpast _ (by omega), h0], fun r hr => ?_, hs.1, ?_, fun q h3 h4 => ?_⟩
    · rw [hfut r hr]
      congr 1
      omega
    · have h5 := hs.1
      rw [hYpast s (by omega)]
      exact hs.2.1
    · rw [hYpast q (by omega)]
      exact hs.2.2 q h3 h4
  by_cases hboth : A w ∧ A w'
  · -- both predecessors in `A`: `z` holds the last sojourn of `A`, whose last state is the predecessor
    have key : ∀ v, A v → step v z → (WB z).getLast? = some v := by
      intro v hv hvz
      obtain ⟨Y, s, hY, h1, h2, hs⟩ := hrun B hW.nonempty₂ v hvz
      have h3 := hs.1
      have hY0 : Y 0 = z := by rw [h2 0 (by omega), hF0]
      obtain ⟨n, hsn⟩ : ∃ n : Nat, s + n = -1 := ⟨(-1 - s).toNat, by omega⟩
      have hvis := hWB Y hY 0 s n (by rw [hY0]; exact hz)
        (by rw [hsn]; exact ⟨by omega, by rw [h1]; exact hv, fun r h4 h5 => by omega⟩) (by rw [hsn]; exact hs)
      have hlast := visits_last (A := A) (X := Y) (s := s) (n := n) (by omega) (by rw [hsn, h1]; exact hv)
      rw [hvis, hY0, hsn, h1] at hlast
      exact hlast
    have h1 := key w hboth.1 hw
    have h2 := key w' hboth.2 hw'
    rw [h1] at h2
    exact Option.some.inj h2
  · -- otherwise compare the last sojourns of `B`, seen from the state `F m` of window `A`
    have key : ∀ v, step v z → ∃ Y s, ∃ n : Nat, Run step Y ∧ Y (-1) = v ∧ s ≤ -1 ∧ s + n = m - 1 ∧ A (Y s) ∧
        (List.range n).map (fun i : Nat => Y (s + 1 + i)) = WA (F m) := by
      intro v hv
      obtain ⟨Y, s₀, hY, h1, h2, hs₀⟩ := hrun A hW.nonempty₁ v hv
      have h3 := hs₀.1
      obtain ⟨s, hs1, hs⟩ := exists_lastVisit (A := A) (X := Y) (s := s₀) (t := m - 1) (by omega) hs₀.2.1
      have h4 := hs.1
      have hsneg : s ≤ -1 := by
        by_cases h5 : 0 ≤ s
        · have h6 := hFB s h5 (by omega)
          rw [← h2 s h5] at h6
          exact absurd ⟨hs.2.1, h6⟩ (hW.disjoint _)
        · omega
      obtain ⟨n, hsn⟩ : ∃ n : Nat, s + n = m - 1 := ⟨(m - 1 - s).toNat, by omega⟩
      have hBlast : LastVisitTime B Y m (m - 1) := by
        refine ⟨by omega, ?_, fun r h5 h6 => by omega⟩
        rw [h2 _ (by omega)]
        exact hFB _ (by omega) (by omega)
      have hvis := hWA Y hY m s n (by rw [h2 m (by omega)]; exact hAm) (by rw [hsn]; exact hBlast)
        (by rw [hsn]; exact hs)
      rw [visits_all fun r h5 h6 => ?_, h2 m (by omega)] at hvis
      · exact ⟨Y, s, n, hY, h1, hsneg, hsn, hs.2.1, hvis⟩
      · by_cases h7 : r = m - 1
        · rw [h7]
          exact hBlast.2.1
        · exact (hcov (Y r)).resolve_left (hs.2.2 r h5 (by omega))
    obtain ⟨Y, s, n, hY, h1, hs, hsn, hAs, hword⟩ := key w hw
    obtain ⟨Y', s', n', hY', h1', hs', hsn', hAs', hword'⟩ := key w' hw'
    have hwords := hword.trans hword'.symm
    have hn : n = n' := by
      have h2 := congrArg List.length hwords
      simpa using h2
    subst hn
    have hss : s = s' := by omega
    subst hss
    -- not both predecessors are in `A`, so the common sojourn began before the time -1
    have hs2 : s ≠ -1 := by
      intro h2
      subst h2
      exact hboth ⟨h1 ▸ hAs, h1' ▸ hAs'⟩
    have h2 := List.map_inj_left.mp hwords (-2 - s).toNat (List.mem_range.mpr (by omega))
    have e : s + 1 + ((-2 - s).toNat : Int) = -1 := by omega
    simp only [e, h1, h1'] at h2
    exact h2

theorem theorem_6_3_b : Theorem_6_3_b.{u} := by
  intro Ω step A₁ A₂ hW hcov
  constructor
  · rintro ⟨h₁, h₂⟩
    refine cycle_of_unique_prev hW.world fun x y z hx hy => ?_
    rcases hcov z with hz | hz
    · exact unique_prev_of_sojourns hW.symm (fun x => (hcov x).symm) h₂ h₁ hz hx hy
    · exact unique_prev_of_sojourns hW hcov h₁ h₂ hz hx hy
  · rintro ⟨P, hP⟩
    -- in a deterministic cycle the present state fixes the whole past
    have key : ∀ A B : Ω → Bool, HoldsLastSojourn step A B := by
      intro A B
      obtain ⟨W, hWW⟩ := exists_fun
        (R := fun (a : Ω) (l : List Ω) => ∃ X, ∃ t s : Int, ∃ n : Nat, Run step X ∧ X t = a ∧
          LastVisitTime B X t (s + n) ∧ LastVisitTime A X (s + n) s ∧ l = visits B X s n) (by
        rintro a l l' ⟨X, t, s, n, hX, rfl, h1, h2, rfl⟩ ⟨Y, t', s', n', hY, hYt, h1', h2', rfl⟩
        have hagree : ∀ q : Int, Y q = X (q + (t - t')) := by
          intro q
          have h3 := Run.agree hW.world hP.unique_next hY hX hYt (q - t')
          have e1 : t' + (q - t') = q := by omega
          have e2 : t + (q - t') = q + (t - t') := by omega
          rwa [e1, e2] at h3
        have htrans : ∀ {C : Ω → Bool} {u v : Int}, LastVisitTime C Y u v →
            LastVisitTime C X (u + (t - t')) (v + (t - t')) := by
          intro C u v h
          refine ⟨by have := h.1; omega, by rw [← hagree]; exact h.2.1, fun r h3 h4 => ?_⟩
          have h5 := h.2.2 (r - (t - t')) (by omega) (by omega)
          rw [hagree] at h5
          have e1 : r - (t - t') + (t - t') = r := by omega
          rwa [e1] at h5
        have h3 := htrans h1'
        have e1 : t' + (t - t') = t := by omega
        rw [e1] at h3
        have h4 := h1.unique h3
        have h5 := htrans h2'
        rw [← h4] at h5
        have h6 := h2.unique h5
        have hn : n = n' := by omega
        subst hn
        unfold visits
        congr 1
        refine List.map_inj_left.mpr fun i _ => ?_
        rw [hagree]
        congr 1
        omega)
      exact ⟨W, fun X hX t s n _ h1 h2 => hWW _ _ ⟨X, t, s, n, hX, rfl, h1, h2, rfl⟩⟩
    exact ⟨key A₁ A₂, key A₂ A₁⟩

end MutualImages
