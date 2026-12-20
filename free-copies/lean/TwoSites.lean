import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# A quantitative consequence of the three-site copositive bound

Lean checks real inequalities only. The hypotheses are supplied by
Zhou's Lemma 3.2, the metric triangle inequality, a CAT(0) comparison
with the point at fraction a/(a+b) on a segment, and the proposed
controlled-vector bounds. None of those inputs is formalized here.

From this directory, run `lake env lean TwoSites.lean` after fetching mathlib.
-/

namespace TwoSites

/-- Apply the copositive inequality with weights (w,w,2*(s-w)) in
the only nontrivial case. L is the diameter, s the sum of distances
from a free point to the two endpoints, and w the controller width. -/
theorem sum_bound {L w s : ℝ} (hw : 0 < w) (hs : 0 ≤ s) (tri : L ≤ s)
    (cop : ∀ a t : ℝ, 0 ≤ a → 0 ≤ t →
      4 * (a^2 * L + a*t*s) ≤ w * (2*a+t)^2) :
    (s-w)^2 ≤ w * (w-L) := by
  by_cases h : s ≤ w
  · nlinarith [mul_nonneg hs (sub_nonneg.mpr h),
      mul_nonneg hw.le (sub_nonneg.mpr tri)]
  · have ht : 0 ≤ 2*(s-w) := by linarith
    have hc := cop w (2*(s-w)) hw.le ht
    apply le_of_mul_le_mul_left _ hw
    linarith only [hc]

theorem exact_segment {L s : ℝ} (hL : 0 < L) (tri : L ≤ s)
    (cop : ∀ a t : ℝ, 0 ≤ a → 0 ≤ t →
      4 * (a^2 * L + a*t*s) ≤ L * (2*a+t)^2) :
    s = L := by
  have bound := sum_bound hL (le_trans hL.le tri) tri cop
  nlinarith [sq_nonneg (s-L)]

/-- The nonnegative parameter r stands for sqrt(w*(w-L)). -/
theorem sum_upper {w s r : ℝ} (hr : 0 ≤ r) (h : (s-w)^2 ≤ r^2) :
    s ≤ w + r := by
  by_contra! hbad
  nlinarith [mul_pos (by linarith : 0 < s-w-r) (by linarith : 0 < s-w+r)]

/-- The CAT(0) comparison after clearing denominators. Here a,b are the
distances to the endpoints and q the distance to the chosen segment point. -/
theorem close_to_segment {a b L q U : ℝ} (hL : 0 < L) (tri : L ≤ a+b)
    (hub : a+b ≤ U)
    (cat : (a+b)^2*q^2 ≤ a*b*((a+b)^2-L^2)) :
    4*q^2 ≤ U^2-L^2 := by
  have hsum : 0 < a+b := lt_of_lt_of_le hL tri
  have ht : 0 ≤ (a+b)^2-L^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr tri) (add_nonneg hsum.le hL.le)]
  have hs : (a+b)^2 ≤ U^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hub) (by linarith : 0 ≤ U+(a+b))]
  have hl : 4*q^2 ≤ (a+b)^2-L^2 := by
    apply le_of_mul_le_mul_left _ (pow_pos hsum 2)
    linarith only [cat, mul_nonneg (sq_nonneg (a-b)) ht]
  linarith

/-- The price gap is controlled by the distance g between feet plus
twice the error in replacing a free point by a segment point. -/
theorem price_gap {tau detour mK mV k v g rho : ℝ}
    (lo : mK+mV ≤ tau) (hi : tau ≤ detour) (route : detour ≤ k+g+v)
    (hk : k ≤ mK+rho) (hv : v ≤ mV+rho) :
    0 ≤ detour-tau ∧ detour-tau ≤ g+2*rho := by
  constructor <;> linarith

end TwoSites
