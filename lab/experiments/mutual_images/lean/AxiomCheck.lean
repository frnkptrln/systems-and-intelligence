import MutualImages

/-!
Every statement of `Statement.lean`, `StatementWindows.lean` and `StatementExamples.lean` has a proof of exactly
this type; then the axioms on which each proof depends.
-/

open MutualImages

#check (holdsBy_iff_runs : HoldsBy_iff_runs)
#check (theorem_3_1 : Theorem_3_1)
#check (theorem_2_1_a : Theorem_2_1_a)
#check (theorem_2_1_b : Theorem_2_1_b)
#check (theorem_2_1_c : Theorem_2_1_c)
#check (theorem_2_1_e : Theorem_2_1_e)
#check (lemma_1_3 : Lemma_1_3)
#check (lemma_1_4 : Lemma_1_4)
#check (theorem_2_3_a : Theorem_2_3_a)
#check (theorem_2_3_d : Theorem_2_3_d)
#check (theorem_2_3_e : Theorem_2_3_e)
#check (theorem_2_3_f : Theorem_2_3_f)
#check (theorem_2_3_g : Theorem_2_3_g)
#check (theorem_2_4 : Theorem_2_4)
#check (theorem_2_5_a : Theorem_2_5_a)
#check (theorem_2_6_a : Theorem_2_6_a)
#check (theorem_2_6_b : Theorem_2_6_b)
#check (theorem_2_5_c : Theorem_2_5_c)
#check (theorem_7_1 : Theorem_7_1)
#check (theorem_7_3 : Theorem_7_3)
#check (theorem_7_4_three_bits : Theorem_7_4_three_bits)
#check (theorem_6_1_b : Theorem_6_1_b)
#check (theorem_6_1_c : Theorem_6_1_c)
#check (theorem_6_2_c : Theorem_6_2_c)
#check (theorem_6_2_c_own_exit : Theorem_6_2_c_own_exit)
#check (theorem_6_2_e_four_states : Theorem_6_2_e_four_states)
#check (theorem_6_3_b : Theorem_6_3_b)
#check (example_thermometer : Example_thermometer)
#check (example_fourStates : Example_fourStates)
#check (example_twelveCycle : Example_twelveCycle)
#check (example_lazyCycle : Example_lazyCycle)
#check (example_waitingRest : Example_waitingRest)
#check (example_threeBits : Example_threeBits)

#print axioms holdsBy_iff_runs
#print axioms theorem_3_1
#print axioms theorem_2_1_a
#print axioms theorem_2_1_b
#print axioms theorem_2_1_c
#print axioms theorem_2_1_e
#print axioms lemma_1_3
#print axioms lemma_1_4
#print axioms theorem_2_3_a
#print axioms theorem_2_3_d
#print axioms theorem_2_3_e
#print axioms theorem_2_3_f
#print axioms theorem_2_3_g
#print axioms theorem_2_4
#print axioms theorem_2_5_a
#print axioms theorem_2_6_a
#print axioms theorem_2_6_b
#print axioms theorem_2_5_c
#print axioms theorem_7_1
#print axioms theorem_7_3
#print axioms theorem_7_4_three_bits
#print axioms theorem_6_1_b
#print axioms theorem_6_1_c
#print axioms theorem_6_2_c
#print axioms theorem_6_2_c_own_exit
#print axioms theorem_6_2_e_four_states
#print axioms theorem_6_3_b
#print axioms example_thermometer
#print axioms example_fourStates
#print axioms example_twelveCycle
#print axioms example_lazyCycle
#print axioms example_waitingRest
#print axioms example_threeBits
