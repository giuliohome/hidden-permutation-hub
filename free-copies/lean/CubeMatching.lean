import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Field.Defs
import Mathlib.Data.Fintype.Basic
import Mathlib.Logic.Equiv.Basic

/-!
The bit-string construction in Section 3. Words of one common type
are presented by their position-to-occurrence bijections. No tensor
price, analytic limit or spectral assertion is assumed or proved here.
-/

namespace CubeMatching

variable {C : Type*} [DecidableEq C]

abbrev Vertex (C : Type*) := C → Bool

def flip (c : C) (x : Vertex C) : Vertex C :=
  fun i => if i = c then !(x i) else x i

theorem flip_twice (c : C) : Function.Involutive (flip c) := by
  intro x
  funext i
  by_cases h : i = c <;> simp [flip, h]

theorem read_bit (x : Vertex C) : Function.Injective (fun c => flip c x) := by
  intro c d h
  by_contra hn
  have hc : flip c x c = flip d x c := congrFun h c
  cases hx : x c <;> simp [flip, hn, hx] at hc

section Algebra
variable {K : Type*} [Field K] [Fintype C]

def R (P : C → K) (x : Vertex C) : K :=
  ∑ i, if x i then P i else 0

/-- Each entry of the matrix difference for an arbitrary field. -/
theorem difference (P : C → K) (x : Vertex C) (c : C) :
    R P x - R P (flip c x) = if x c then P c else -P c := by
  unfold R
  rw [← Finset.sum_sub_distrib, Finset.sum_eq_single c]
  · cases h : x c <;> simp [flip, h]
  · intro i _ h
    simp [flip, h]
  · simp

/-- The two sums are the entries from the two halves of [I R] [-R' I]^T.
The evaluation does not require the two vector families to be equal. -/
theorem contraction {I : Type*} [Fintype I] [DecidableEq I]
    (u v : C → I → K) (x : Vertex C) (c : C) (a b : I) :
    (∑ i, (if i = a then (1:K) else 0) * -R (fun j => u j i * v j b) (flip c x)) +
    (∑ i, R (fun j => u j a * v j i) x * (if i = b then (1:K) else 0)) =
    (if x c then u c a * v c b else -(u c a * v c b)) := by
  rw [Finset.sum_eq_single a, Finset.sum_eq_single b]
  · simp only [ite_true, one_mul, mul_one]
    rw [add_comm, ← sub_eq_add_neg]
    exact difference (fun j => u j a * v j b) x c
  · intro i _ h
    simp [h]
  · simp
  · intro i _ h
    simp [h]
  · simp

end Algebra

section Blocks
variable {P : Type*} {n : C → ℕ}

abbrev Occ (n : C → ℕ) := Σ c, Fin (n c)
abbrev Words (n : C → ℕ) (P : Type*) := Vertex C → (P ≃ Occ n)

/-- At the target vertex, invert its own word's occurrence map. -/
def send (L R : Words n P) (s : Vertex C × P) : Vertex C × P :=
  let z := L s.1 s.2
  let y := flip z.1 s.1
  (y, (R y).symm z)

theorem target (L R : Words n P) (x : Vertex C) (i : P) :
    (send L R (x,i)).1 = flip (L x i).1 x ∧
    R (send L R (x,i)).1 (send L R (x,i)).2 = L x i := by
  simp [send]

theorem back (L R : Words n P) : Function.LeftInverse (send R L) (send L R) := by
  rintro ⟨x,i⟩
  have inv : flip (L x i).1 (flip (L x i).1 x) = x := flip_twice _ _
  simp [send, inv]

def matching (L R : Words n P) : Equiv.Perm (Vertex C × P) where
  toFun := send L R
  invFun := send R L
  left_inv := back L R
  right_inv := back R L

theorem read_left (L R L' R' : Words n P)
    (same : matching L R = matching L' R') (x : Vertex C) (i : P) :
    (L x i).1 = (L' x i).1 := by
  apply read_bit x
  exact congrArg (fun e : Equiv.Perm (Vertex C × P) => (e (x,i)).1) same

/-- The permutation determines both letter arrays. We do not claim that
arbitrary additional occurrence numbers can be inferred from the letters. -/
theorem read_both (L R L' R' : Words n P)
    (same : matching L R = matching L' R') :
    (∀ x i, (L x i).1 = (L' x i).1) ∧ (∀ x i, (R x i).1 = (R' x i).1) := by
  refine ⟨read_left L R L' R' same, read_left R L R' L' ?_⟩
  exact congrArg (fun e : Equiv.Perm (Vertex C × P) => e.symm) same

end Blocks
end CubeMatching
