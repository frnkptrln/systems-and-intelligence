import Lake
open Lake DSL

package MutualImages where
  leanOptions := #[⟨`autoImplicit, false⟩]

-- No dependencies: the project uses only what ships with Lean itself.
-- `weakLeanArgs` limits each `lean` process of this library to 2 threads.
@[default_target]
lean_lib MutualImages where
  weakLeanArgs := #["-j2"]
