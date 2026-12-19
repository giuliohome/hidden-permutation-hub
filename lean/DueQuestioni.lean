import PlanePrinciple

/-!
Conditional checks for the two-page argument. No tensor, spectral selection or
permutation theorem is imported. Requires the local module PlanePrinciple.
Run lake build PlanePrinciple and lake env lean DueQuestioni.lean.
-/

open scoped RealInnerProductSpace
open PlanePrinciple

namespace TwoQuestions

/-- In Example 22 add the two midpoints and bound the cost of the last site.
The six sites, in order, are the two data sites, v1, v2, O and w. -/
theorem example22 (W : Finset (Fin 6) → ℝ) (t : ℝ)
    (sub : ∀ (A B : Finset (Fin 6)) (z : Fin 6), A.Nonempty → A ⊆ B →
      W (insert z B) - W B ≤ W (insert z A) - W A)
    (mid₁ : W {0, 1, 2} ≤ W {0, 1})
    (mid₂ : W {2, 3, 4} ≤ W {2, 3})
    (page₁ : W {0, 1, 4} = 1 + √2)
    (page₂ : W {0, 1, 4, 5} = 1 + √5)
    (full : W {0, 1, 2, 3, 4, 5} = 2 + √5)
    (fit : W {0, 1, 3} ≤ t)
    (upper : t ≤ 2 + √2) : t = 2 + √2 := by
  have f := sub {0,1} {0,1,3} 2 (by decide) (by decide)
  have g := sub {2,3} {0,1,2,3} 4 (by decide) (by decide)
  have h := sub {0,1,4} {0,1,2,3,4} 5 (by decide) (by decide)
  rw [show ({2,0,1,3} : Finset (Fin 6)) = {0,1,2,3} by decide,
      show ({2,0,1} : Finset (Fin 6)) = {0,1,2} by decide] at f
  rw [show ({4,0,1,2,3} : Finset (Fin 6)) = {0,1,2,3,4} by decide,
      show ({4,2,3} : Finset (Fin 6)) = {2,3,4} by decide] at g
  rw [show ({5,0,1,2,3,4} : Finset (Fin 6)) = {0,1,2,3,4,5} by decide,
      show ({5,0,1,4} : Finset (Fin 6)) = {0,1,4,5} by decide] at h
  linarith

/-- Distinct normals separate even when both contacts are at one vertex. -/
theorem offset_margin {u v h k : P} {ε : ℝ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (support : ⟪v, h-k⟫ ≤ 0) :
    ⟪v, (h + ε • u) - (k + ε • v)⟫ ≤ -(ε / 2) * ‖u-v‖ ^ 2 := by
  rw [show h + ε • u - (k + ε • v) = (h-k) + ε • (u-v) by
        rw [smul_sub]; abel,
      inner_add_right, real_inner_smul_right, inner_sub_right v u v,
      real_inner_self_eq_norm_sq, norm_sub_sq_real, real_inner_comm u v, hu, hv]
  linarith

/-- A small positive fraction works for all constraints at once.
The variable m j denotes the slack, w j the directional increase. -/
theorem small_fraction {ι : Type*} [Fintype ι] (m w : ι → ℝ)
    (hm : ∀ j, 0 ≤ m j) (face : ∀ j, m j = 0 → w j ≤ 0) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ ∀ j, t * w j ≤ m j := by
  classical
  let bound (j : ι) := if 0 < w j then m j / w j else 1
  let bounds := insert (1:ℝ) (Finset.univ.image bound)
  have h1 : (1:ℝ) ∈ bounds := Finset.mem_insert_self _ _
  let t := bounds.min' ⟨_, h1⟩
  have ht : 0 < t := by
    have a : t ∈ bounds := Finset.min'_mem _ _
    rcases Finset.mem_insert.mp a with a | a
    · rw [a]; norm_num
    obtain ⟨i, _, h⟩ := Finset.mem_image.mp a
    rw [← h]
    unfold bound
    split_ifs with hpos
    · exact div_pos (lt_of_le_of_ne (hm i) (fun e => hpos.not_ge (face i e.symm))) hpos
    · norm_num
  have top : t ≤ 1 := Finset.min'_le _ _ h1
  refine ⟨t/2, by linarith, by linarith, fun j => ?_⟩
  by_cases hw : 0 < w j
  · have hb : t ≤ bound j := Finset.min'_le _ _
        (Finset.mem_insert_of_mem (Finset.mem_image_of_mem bound (Finset.mem_univ j)))
    simp only [bound, ite_eq_left hw] at hb
    exact (le_div_iff₀ hw).mp (by linarith)
  · exact (mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ t/2)
        (not_lt.mp hw)).trans (hm j)

/-- Reduction from a short reflected segment to the whole wire. The
midpoint inequality is the only input that uses both pages jointly.
The variables r,s are distances to the original contact. -/
theorem short_segment {X a q p ξ : P} {r s t mixed whole orig ε : ℝ}
    (unitξ : ‖ξ‖ = 1) (hr : 0 ≤ r) (hs : 0 ≤ s) (ht : 0 < t)
    (ray : X = p + r • ξ) (mirror : (2:ℝ) • q - a = p - (t*s) • ξ)
    (joint : 2 * ‖(2:ℝ)⁻¹ • (X+a) - q‖ ≤ mixed)
    (convex : mixed ≤ (1-t)*r + t*whole)
    (transport : whole ≤ orig + 2*ε) : r + s - 2*ε ≤ orig := by
  have id : (2:ℝ) • ((2:ℝ)⁻¹ • (X+a) - q) = (r+t*s) • ξ := by
    rw [smul_sub, smul_smul, mul_inv_cancel₀ (by norm_num : (2:ℝ) ≠ 0),
        one_smul, show X + a - (2:ℝ) • q = X - ((2:ℝ) • q - a) by abel,
        mirror, ray, add_smul]
    abel
  have e := congrArg (fun x : P => ‖x‖) id
  simp only [norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2), unitξ,
    Real.norm_of_nonneg (by positivity : 0 ≤ r+t*s), mul_one] at e
  have lower : r + s ≤ whole := by
    apply le_of_mul_le_mul_left _ ht
    linarith only [e, joint, convex]
  linarith

/-- The two common sites on a crossing segment are c and d. -/
theorem crossing {t xc xd xy mixed : ℝ} (ht : 0 < t)
    (order : xd = (1-t)*xc + t*xy)
    (convex : xd ≤ (1-t)*xc + t*mixed) : xy ≤ mixed := by
  apply le_of_mul_le_mul_left _ ht
  linarith

/-- Only the total weighting factor remains once every pair is treated. -/
theorem remove_loss {value target weight : ℝ}
    (approx : ∀ᶠ ε : ℝ in nhdsWithin 0 (Set.Ioi 0), target - 2*ε*weight ≤ value)
    (upper : value ≤ target) : value = target := by
  have cont : Continuous (fun ε : ℝ => target - 2*ε*weight) := by fun_prop
  have h := le_of_tendsto cont.continuousWithinAt approx
  exact le_antisymm upper (by simpa using h)

end TwoQuestions

#print axioms TwoQuestions.example22
#print axioms TwoQuestions.offset_margin
#print axioms TwoQuestions.small_fraction
#print axioms TwoQuestions.short_segment
#print axioms TwoQuestions.crossing
#print axioms TwoQuestions.remove_loss
