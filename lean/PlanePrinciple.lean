import Mathlib

/-!
# A shortest path through a convex hull, from four hypotheses on a price

Plane `P = EuclideanSpace ℝ (Fin 2)`. For a finite set `S` of points with convex hull `H` and
two points `K`, `V`, let `δ(S, K, V)` be the minimum over `h ∈ H` of `dist K h + dist h V`
(`delta`).

A real function `τ : Finset P → P → P → ℝ` is given. It is the normalized price
`t(E) / log D` of the paper *The price of a hidden permutation* (Theorem 3 there):
`S` is the controller, `K` and `V` the two ends of a wire of dimension `D`. The structure
`PlanePrice` records the four facts about `τ` that the proof of that theorem uses:

* `lower`: `dist K V ≤ τ S K V` (the list consisting of the identity alone, statement (O1)
  of the paper together with the price of a label on two points);
* `upper`: `τ S K V ≤ dist K h + dist h V` for every `h ∈ H` (the upper bound of the paper's
  Proposition on the two-ended wire witness);
* `mono`: `τ S' K V ≤ τ S K V` when `S ⊆ S'` and `K`, `V` are not among the added points
  (the paper's Lemma "a larger controller", a consequence of (O5));
* `reflected`: the reflected formula of statement (O4) of the paper, for a line `ℓ` given by a
  point `o`, a unit normal `ν` and a unit direction `u`, applied to `A = {K}` and `B = {V}`:
  if `S'` contains `o` and points of `ℓ` on both sides of `o`, lies in one closed half-plane
  of `ℓ`, and `K`, `V` lie in the other closed half-plane with projections between two points
  of `S' ∩ ℓ`, then `τ S' K V = dist K V'`, where `V'` is the mirror image of `V` in `ℓ`.

**What is proved** (`PlanePrice.price_eq_shortest_path`, `PlanePrice.price_eq_delta`): for
every `PlanePrice`, every finite `S` with at least two points and all `K`, `V`,
`τ S K V = δ(S, K, V)`. This is the deduction of Theorem 3 of the paper from the four
hypotheses, that is the plane geometry of its proof: the minimizer `h`, the tangent line to
the ellipse with foci `K` and `V` through `h`, the first-order condition that keeps `H` on
one side of that line, the reflection of `V`, and the enlarged controller `S ∪ {h, a, b}`.

**What is not proved.** The four hypotheses themselves. They are statements about tensor
functionals taken from OpenAI's manuscript on the extended Riemann hypothesis, as explained
in Section 5 of the paper; nothing about tensors is formalized here.

Checked with Lean 4 (v4.37.0-rc1) and Mathlib; `#print axioms` reports only `propext`,
`Classical.choice` and `Quot.sound`.
-/

open scoped RealInnerProductSpace

namespace PlanePrinciple

/-- The Euclidean plane. -/
abbrev P := EuclideanSpace ℝ (Fin 2)

/-- `δ(S, K, V)`: the length of a shortest path from `K` to `V` that touches the convex hull
of `S`, that is the minimum over `h` in the hull of `dist K h + dist h V`. -/
noncomputable def delta (S : Finset P) (K V : P) : ℝ :=
  sInf ((fun h => dist K h + dist h V) '' convexHull ℝ (S : Set P))

/-- The hypotheses on the normalized price `τ`. -/
structure PlanePrice where
  τ : Finset P → P → P → ℝ
  /-- lower bound: the direct wire -/
  lower : ∀ (S : Finset P) (K V : P), dist K V ≤ τ S K V
  /-- upper bound through any point of the hull -/
  upper : ∀ (S : Finset P) (K V : P), ∀ h ∈ convexHull ℝ (S : Set P), τ S K V ≤ dist K h + dist h V
  /-- a larger controller never costs more, if K and V are not among the added points -/
  mono : ∀ (S S' : Finset P) (K V : P), S ⊆ S' → K ∉ S' \ S → V ∉ S' \ S → τ S' K V ≤ τ S K V
  /-- the reflected formula for a controller that contains, on a line ℓ, the foot o and
      two points on both sides, lies in one closed half-plane of ℓ, with K, V in the
      other closed half-plane and their projections between those two points.
      ν is a unit normal of ℓ, u a unit direction of ℓ, o a point of ℓ. -/
  reflected : ∀ (S' : Finset P) (K V o ν u : P),
      ‖ν‖ = 1 → ‖u‖ = 1 → ⟪ν, u⟫ = 0 →
      o ∈ S' →
      (∀ s ∈ S', ⟪ν, s - o⟫ ≤ 0) →
      (∃ a ∈ S', ⟪ν, a - o⟫ = 0 ∧ ⟪u, a - o⟫ < 0) →
      (∃ b ∈ S', ⟪ν, b - o⟫ = 0 ∧ 0 < ⟪u, b - o⟫) →
      0 ≤ ⟪ν, K - o⟫ → 0 ≤ ⟪ν, V - o⟫ →
      (∃ a ∈ S', ⟪ν, a - o⟫ = 0 ∧ ⟪u, a - o⟫ ≤ ⟪u, K - o⟫) →
      (∃ b ∈ S', ⟪ν, b - o⟫ = 0 ∧ ⟪u, K - o⟫ ≤ ⟪u, b - o⟫) →
      (∃ a ∈ S', ⟪ν, a - o⟫ = 0 ∧ ⟪u, a - o⟫ ≤ ⟪u, V - o⟫) →
      (∃ b ∈ S', ⟪ν, b - o⟫ = 0 ∧ ⟪u, V - o⟫ ≤ ⟪u, b - o⟫) →
      τ S' K V = dist K (V - (2 * ⟪ν, V - o⟫) • ν)

/-! ### Unit vectors and the bisector -/

section Geometry

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The unit vector in the direction of `x` (zero if `x = 0`). -/
noncomputable def unit (x : F) : F := ‖x‖⁻¹ • x

lemma norm_unit {x : F} (hx : x ≠ 0) : ‖unit x‖ = 1 := by
  rw [unit, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ (norm_ne_zero_iff.2 hx)]

lemma norm_smul_unit (x : F) : ‖x‖ • unit x = x := by
  by_cases hx : x = 0
  · simp [hx]
  · rw [unit, smul_smul, mul_inv_cancel₀ (norm_ne_zero_iff.2 hx), one_smul]

/-- (b) `⟪ξ + η, ξ⟫ = ‖ξ + η‖² / 2` for unit vectors. -/
lemma inner_add_left_unit {ξ η : F} (hξ : ‖ξ‖ = 1) (hη : ‖η‖ = 1) :
    ⟪ξ + η, ξ⟫ = ‖ξ + η‖ ^ 2 / 2 := by
  rw [norm_add_sq_real, inner_add_left, real_inner_self_eq_norm_sq, hξ, hη,
    real_inner_comm ξ η]
  ring

/-- (b) `⟪ξ + η, η⟫ = ‖ξ + η‖² / 2` for unit vectors. -/
lemma inner_add_right_unit {ξ η : F} (hξ : ‖ξ‖ = 1) (hη : ‖η‖ = 1) :
    ⟪ξ + η, η⟫ = ‖ξ + η‖ ^ 2 / 2 := by
  rw [add_comm ξ η]
  exact inner_add_left_unit hη hξ

/-- (a) If the two unit vectors from `h` towards `K` and `V` are opposite, then `h` lies on
the segment from `K` to `V`. -/
lemma dist_add_dist_of_unit_add_eq_zero {K V h : F}
    (hK : K ≠ h) (h0 : unit (K - h) + unit (V - h) = 0) :
    dist K h + dist h V = dist K V := by
  have hη : unit (V - h) = -unit (K - h) := (neg_eq_of_add_eq_zero_right h0).symm
  have hKV : K - V = (‖K - h‖ + ‖V - h‖) • unit (K - h) := by
    have h1 := norm_smul_unit (K - h)
    have h2 := norm_smul_unit (V - h)
    rw [hη, smul_neg] at h2
    calc K - V = (K - h) - (V - h) := by abel
      _ = ‖K - h‖ • unit (K - h) - -(‖V - h‖ • unit (K - h)) := by rw [h1, h2]
      _ = _ := by rw [add_smul, sub_neg_eq_add]
  rw [dist_eq_norm K V, hKV, norm_smul, norm_unit (sub_ne_zero.2 hK), mul_one,
    Real.norm_of_nonneg (by positivity), dist_eq_norm, dist_comm, dist_eq_norm]

/-! ### (c) The first-order condition -/

/-- The derivative of `g ↦ dist K g` at `h ≠ K` is `w ↦ -⟪unit (K - h), w⟫`. -/
lemma exists_hasFDerivAt_dist {K h : F} (hK : K ≠ h) :
    ∃ f' : F →L[ℝ] ℝ, HasFDerivAt (fun g => dist K g) f' h ∧
      ∀ w, f' w = -⟪unit (K - h), w⟫ := by
  have hne : ‖K - h‖ ≠ 0 := norm_ne_zero_iff.2 (sub_ne_zero.2 hK)
  have h1 : HasFDerivAt (fun g : F => K - g) (-(ContinuousLinearMap.id ℝ F)) h :=
    (hasFDerivAt_id h).const_sub K
  have h2 := h1.norm_sq.sqrt (pow_ne_zero 2 hne)
  have h3 : (fun g : F => dist K g) = fun y => √(‖K - y‖ ^ 2) := by
    funext y
    rw [Real.sqrt_sq (norm_nonneg _), dist_eq_norm]
  rw [h3]
  refine ⟨_, h2, fun w => ?_⟩
  rw [Real.sqrt_sq (norm_nonneg _)]
  simp only [smul_apply, ContinuousLinearMap.comp_apply, neg_apply, ContinuousLinearMap.id_apply,
    unit, real_inner_smul_left, smul_eq_mul, nsmul_eq_mul, Nat.cast_ofNat]
  rw [innerSL_apply_apply, inner_neg_right]
  field_simp

/-- (c) If `h` minimizes `g ↦ dist K g + dist g V` on a convex set `C` and `h ≠ K, V`, then
`C` lies in the closed half-space `⟪unit (K - h) + unit (V - h), g - h⟫ ≤ 0`. -/
lemma first_order {C : Set F} (hC : Convex ℝ C) {K V h g : F} (hh : h ∈ C) (hg : g ∈ C)
    (hmin : IsMinOn (fun g => dist K g + dist g V) C h) (hK : K ≠ h) (hV : V ≠ h) :
    ⟪unit (K - h) + unit (V - h), g - h⟫ ≤ 0 := by
  obtain ⟨f₁, hf₁, hf₁'⟩ := exists_hasFDerivAt_dist hK
  obtain ⟨f₂, hf₂, hf₂'⟩ := exists_hasFDerivAt_dist hV
  have hf₂V : HasFDerivAt (fun g => dist g V) f₂ h :=
    hf₂.congr_of_eventuallyEq (Filter.Eventually.of_forall fun g => dist_comm g V)
  have hf : HasFDerivAt (fun g => dist K g + dist g V) (f₁ + f₂) h := hf₁.add hf₂V
  have hcone : g - h ∈ posTangentConeAt C h := by
    apply mem_posTangentConeAt_of_segment_subset
    rw [add_sub_cancel]
    exact hC.segment_subset hh hg
  have := hmin.isLocalMinOn.hasFDerivWithinAt_nonneg hf.hasFDerivWithinAt hcone
  change 0 ≤ f₁ (g - h) + f₂ (g - h) at this
  rw [hf₁', hf₂'] at this
  rw [inner_add_left]
  linarith

/-! ### (d) The reflection -/

/-- (d) Reflecting `V` in the line through `h` orthogonal to `ν = unit (K - h) + unit (V - h)`
gives a point `V'` with `dist K V' = dist K h + dist h V`. -/
lemma dist_reflection {K V h : F} (hK : K ≠ h) (hV : V ≠ h)
    (h0 : unit (K - h) + unit (V - h) ≠ 0) :
    dist K (V - (2 * ⟪unit (unit (K - h) + unit (V - h)), V - h⟫) •
      unit (unit (K - h) + unit (V - h))) = dist K h + dist h V := by
  set ξ := unit (K - h) with hξ
  set η := unit (V - h) with hη
  have hξ1 : ‖ξ‖ = 1 := norm_unit (sub_ne_zero.2 hK)
  have hη1 : ‖η‖ = 1 := norm_unit (sub_ne_zero.2 hV)
  have hn : ‖ξ + η‖ ≠ 0 := norm_ne_zero_iff.2 h0
  have hKh : ‖K - h‖ • ξ = K - h := norm_smul_unit _
  have hVh : ‖V - h‖ • η = V - h := norm_smul_unit _
  have key : (2 * ⟪unit (ξ + η), V - h⟫) • unit (ξ + η) = ‖V - h‖ • (ξ + η) := by
    rw [← hVh, unit, real_inner_smul_left, real_inner_smul_right,
      inner_add_right_unit hξ1 hη1, smul_smul, hVh]
    congr 1
    field_simp
  have hKV : K - (V - ‖V - h‖ • (ξ + η)) = (‖K - h‖ + ‖V - h‖) • ξ := by
    rw [add_smul, hKh, smul_add, hVh]
    abel
  rw [key, dist_eq_norm, hKV, norm_smul, hξ1, mul_one, Real.norm_of_nonneg (by positivity),
    dist_eq_norm, dist_comm, dist_eq_norm]

/-- (b) `⟪ν̂, K - h⟫ > 0` for the normalized bisector `ν̂`. -/
lemma inner_unit_bisector_pos_left {K V h : F} (hK : K ≠ h) (hV : V ≠ h)
    (h0 : unit (K - h) + unit (V - h) ≠ 0) :
    0 < ⟪unit (unit (K - h) + unit (V - h)), K - h⟫ := by
  have hn : 0 < ‖unit (K - h) + unit (V - h)‖ := norm_pos_iff.2 h0
  have hk : 0 < ‖K - h‖ := norm_pos_iff.2 (sub_ne_zero.2 hK)
  have hid := inner_add_left_unit (norm_unit (sub_ne_zero.2 hK)) (norm_unit (sub_ne_zero.2 hV))
  rw [← norm_smul_unit (K - h), real_inner_smul_right, norm_smul_unit, unit,
    real_inner_smul_left, hid]
  positivity

/-- (b) `⟪ν̂, V - h⟫ > 0` for the normalized bisector `ν̂`. -/
lemma inner_unit_bisector_pos_right {K V h : F} (hK : K ≠ h) (hV : V ≠ h)
    (h0 : unit (K - h) + unit (V - h) ≠ 0) :
    0 < ⟪unit (unit (K - h) + unit (V - h)), V - h⟫ := by
  rw [add_comm] at h0 ⊢
  exact inner_unit_bisector_pos_left hV hK h0

end Geometry

/-! ### (e) The unit direction of the line -/

/-- (e) In the plane every unit vector has a unit vector orthogonal to it. -/
lemma exists_unit_orthogonal {ν : P} (hν : ‖ν‖ = 1) : ∃ u : P, ‖u‖ = 1 ∧ ⟪ν, u⟫ = 0 := by
  refine ⟨!₂[-(ν 1), ν 0], ?_, ?_⟩
  · have h1 := EuclideanSpace.real_norm_sq_eq ν
    have h2 := EuclideanSpace.real_norm_sq_eq (!₂[-(ν 1), ν 0] : P)
    rw [hν, Fin.sum_univ_two] at h1
    rw [Fin.sum_univ_two] at h2
    simp at h2
    have h3 : ‖(!₂[-(ν 1), ν 0] : P)‖ ^ 2 = 1 := by rw [h2]; linarith
    exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).1 h3
  · rw [PiLp.inner_apply, Fin.sum_univ_two]
    simp
    ring

/-! ### The main theorem -/

/-- (f), (g), (h): if `h` is a minimizer on the hull of `S` and does not lie on the segment
from `K` to `V`, then `dist K h + dist h V ≤ τ S K V`. -/
lemma PlanePrice.le_price_of_strict (p : PlanePrice) (S : Finset P) (K V h : P)
    (hh : h ∈ convexHull ℝ (S : Set P))
    (hmin : IsMinOn (fun g => dist K g + dist g V) (convexHull ℝ (S : Set P)) h)
    (hne : dist K h + dist h V ≠ dist K V) :
    dist K h + dist h V ≤ p.τ S K V := by
  classical
  have hK : K ≠ h := by rintro rfl; simp at hne
  have hV : V ≠ h := by rintro rfl; simp at hne
  have h0 : unit (K - h) + unit (V - h) ≠ 0 := fun h0 =>
    hne (dist_add_dist_of_unit_add_eq_zero hK h0)
  have hν1 := norm_unit h0
  have hKpos := inner_unit_bisector_pos_left hK hV h0
  have hVpos := inner_unit_bisector_pos_right hK hV h0
  have hrefl := dist_reflection hK hV h0
  have hS : ∀ s ∈ S, ⟪unit (unit (K - h) + unit (V - h)), s - h⟫ ≤ 0 := by
    intro s hs
    have := first_order (convex_convexHull ℝ _) hh (subset_convexHull ℝ _ hs) hmin hK hV
    rw [unit, real_inner_smul_left]
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity) this
  generalize unit (unit (K - h) + unit (V - h)) = ν at *
  obtain ⟨u, hu1, hνu⟩ := exists_unit_orthogonal hν1
  set R : ℝ := |⟪u, K - h⟫| + |⟪u, V - h⟫| + 1 with hR
  have hRpos : 0 < R := by positivity
  have huu : ⟪u, u⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hu1]; norm_num
  have ha : h - R • u - h = -(R • u) := by abel
  have hb : h + R • u - h = R • u := by abel
  have hνa : ⟪ν, h - R • u - h⟫ = 0 := by
    rw [ha, inner_neg_right, real_inner_smul_right, hνu]; simp
  have hνb : ⟪ν, h + R • u - h⟫ = 0 := by
    rw [hb, real_inner_smul_right, hνu]; simp
  have hua : ⟪u, h - R • u - h⟫ = -R := by
    rw [ha, inner_neg_right, real_inner_smul_right, huu, mul_one]
  have hub : ⟪u, h + R • u - h⟫ = R := by
    rw [hb, real_inner_smul_right, huu, mul_one]
  have hKR : |⟪u, K - h⟫| ≤ R := by
    have := abs_nonneg ⟪u, V - h⟫
    linarith
  have hVR : |⟪u, V - h⟫| ≤ R := by
    have := abs_nonneg ⟪u, K - h⟫
    linarith
  set S' : Finset P := insert h (insert (h - R • u) (insert (h + R • u) S)) with hS'
  have hhS' : h ∈ S' := by simp [hS']
  have haS' : h - R • u ∈ S' := by simp [hS']
  have hbS' : h + R • u ∈ S' := by simp [hS']
  have hsub : S ⊆ S' := fun s hs => by simp [hS', hs]
  -- a point strictly on the positive side of the line is not among the added points
  have hnew : ∀ X : P, 0 < ⟪ν, X - h⟫ → X ∉ S' \ S := by
    intro X hX hmem
    rw [Finset.mem_sdiff, hS', Finset.mem_insert, Finset.mem_insert, Finset.mem_insert] at hmem
    obtain ⟨rfl | rfl | rfl | hXS, hXS'⟩ := hmem
    · simp at hX
    · exact hX.ne' hνa
    · exact hX.ne' hνb
    · exact hXS' hXS
  have hτ : p.τ S' K V = dist K h + dist h V := by
    rw [← hrefl]
    refine p.reflected S' K V h ν u hν1 hu1 hνu hhS' ?_
      ⟨_, haS', hνa, by rw [hua]; linarith⟩ ⟨_, hbS', hνb, by rw [hub]; exact hRpos⟩
      hKpos.le hVpos.le
      ⟨_, haS', hνa, by rw [hua]; exact (abs_le.1 hKR).1⟩
      ⟨_, hbS', hνb, by rw [hub]; exact (abs_le.1 hKR).2⟩
      ⟨_, haS', hνa, by rw [hua]; exact (abs_le.1 hVR).1⟩
      ⟨_, hbS', hνb, by rw [hub]; exact (abs_le.1 hVR).2⟩
    intro s hs
    rw [hS', Finset.mem_insert, Finset.mem_insert, Finset.mem_insert] at hs
    obtain rfl | rfl | rfl | hs := hs
    · simp
    · exact hνa.le
    · exact hνb.le
    · exact hS s hs
  rw [← hτ]
  exact p.mono S S' K V hsub (hnew K hKpos) (hnew V hVpos)

/-- **Main theorem.** The price `τ S K V` is the length of a shortest path from `K` to `V`
touching the convex hull of `S`: it is a lower bound of `dist K h + dist h V` over the hull,
and it is attained. -/
theorem PlanePrice.price_eq_shortest_path (p : PlanePrice) (S : Finset P)
    (hS : 2 ≤ S.card) (K V : P) :
    (∀ h ∈ convexHull ℝ (S : Set P), p.τ S K V ≤ dist K h + dist h V) ∧
    ∃ h ∈ convexHull ℝ (S : Set P), p.τ S K V = dist K h + dist h V := by
  refine ⟨p.upper S K V, ?_⟩
  have hne : (convexHull ℝ (S : Set P)).Nonempty := by
    rw [convexHull_nonempty_iff, Finset.coe_nonempty, ← Finset.card_pos]
    omega
  obtain ⟨h, hh, hmin⟩ := (S.finite_toSet.isCompact_convexHull ℝ).exists_isMinOn hne
    (f := fun g => dist K g + dist g V) (by fun_prop)
  refine ⟨h, hh, le_antisymm (p.upper S K V h hh) ?_⟩
  by_cases heq : dist K h + dist h V = dist K V
  · rw [heq]
    exact p.lower S K V
  · exact p.le_price_of_strict S K V h hh hmin heq

/-- The main theorem restated with the infimum `delta`. -/
theorem PlanePrice.price_eq_delta (p : PlanePrice) (S : Finset P) (hS : 2 ≤ S.card) (K V : P) :
    p.τ S K V = delta S K V := by
  obtain ⟨hle, h, hh, heq⟩ := p.price_eq_shortest_path S hS K V
  have hleast : IsLeast ((fun h => dist K h + dist h V) '' convexHull ℝ (S : Set P))
      (p.τ S K V) := by
    refine ⟨⟨h, hh, heq.symm⟩, ?_⟩
    rintro _ ⟨g, hg, rfl⟩
    exact hle g hg
  unfold delta
  exact hleast.csInf_eq.symm

end PlanePrinciple
