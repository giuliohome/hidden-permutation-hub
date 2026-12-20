import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Numerical checks for the follow-up on two control sites.
The mesh estimate is conditional on preserving the old distances and
on finding a free point in the segment. The trapezoid check assumes the
midpoint lower bound and a route of the specified lengths.
The three-wire check assumes the selected logarithmic price attains
the bound for the product. This file does not formalize spectral
extension, selection, or the matching argument.
-/
namespace TwoSitesFollowup

/-- A point of a preserved mesh approximates the new minimizing site.
The four real variables are the original infimum, the extended minimum,
the error in locating the new site, and the distance to the chosen mesh point. -/
theorem mesh_comparison {r m e y : ℝ} (original : r ≤ y) (nearby : y ≤ m + e) :
    r ≤ m + e := by
  linarith

/-- Every mesh may have a different witness and a different extension. -/
theorem mesh_limit {r m : ℝ} (upper : m ≤ r)
    (mesh : ∀ e : ℝ, 0 < e → ∃ y : ℝ, r ≤ y ∧ y ≤ m + e) :
    m = r := by
  by_contra h
  have strict : m < r := lt_of_le_of_ne upper h
  obtain ⟨y, hy, near⟩ := mesh ((r-m)/2) (by linarith)
  have := mesh_comparison hy near
  linarith

/-- Numerical part of the one-product argument. In units of log 2,
the wire prices e, k, z are bounded by 2v, 2h, r. The first pair
is split at q (lengths a,b) and the second at m (lengths c,d).
Equality on the product is equality of the sum of the three prices. -/
theorem three_wire_saturation {e k z v h r a b c d : ℝ}
    (he : e ≤ 2*v) (hk : k ≤ 2*h) (hz : z ≤ r)
    (sat : e+k+z = 2*v+2*h+r)
    (tq : e ≤ a+b) (tm : k ≤ c+d)
    (ha : a ≤ v) (hb : b ≤ v) (hc : c ≤ h) (hd : d ≤ h) :
    e = 2*v ∧ k = 2*h ∧ z = r ∧ a = v ∧ b = v ∧ c = h ∧ d = h := by
  have e_eq : e = 2*v := by linarith only [he, hk, hz, sat]
  have k_eq : k = 2*h := by linarith only [he, hk, hz, sat]
  exact ⟨e_eq, k_eq, by linarith only [sat, e_eq, k_eq],
    by linarith only [e_eq, tq, ha, hb], by linarith only [e_eq, tq, ha, hb],
    by linarith only [k_eq, tm, hc, hd], by linarith only [k_eq, tm, hc, hd]⟩

/-- At the chosen point on the base, the two squared lengths
are scalar multiples of the squared reflected distance. -/
theorem trapezoid_lengths {a b L s T : ℝ}
    (loc : (a+b)*s = a*L) (len : T^2 = L^2+(a+b)^2) :
    (a+b)^2*(s^2+a^2) = a^2*T^2 ∧
    (a+b)^2*((L-s)^2+b^2) = b^2*T^2 := by
  have loc' : (a+b)*(L-s) = b*L := by linarith
  constructor
  · rw [mul_add, ← mul_pow, loc, len]
    ring
  · rw [mul_add, ← mul_pow, loc', len]
    ring

private theorem eq_nonneg_of_sq {x y : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x^2 = y^2) : x = y := by
  rcases lt_trichotomy x y with hlt | heq | hgt
  · nlinarith [mul_pos (by linarith : 0 < y-x) (by linarith : 0 < y+x)]
  · exact heq
  · nlinarith [mul_pos (by linarith : 0 < x-y) (by linarith : 0 < x+y)]

/-- A midpoint lower bound and a route through the base agree in the
flat trapezoid. A and B are route lengths, R the midpoint distance. -/
theorem trapezoid_exact {a b L s A B R T tau : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hR : 0 ≤ R) (hT : 0 ≤ T)
    (loc : (a+b)*s = a*L) (len : T^2 = L^2+(a+b)^2)
    (left : A^2 = s^2+a^2) (right : B^2 = (L-s)^2+b^2)
    (mid : 4*R^2 = L^2+(a+b)^2)
    (lower : 2*R ≤ tau) (upper : tau ≤ A+B) : tau = T := by
  obtain ⟨l1,l2⟩ := trapezoid_lengths loc len
  have hab := add_pos ha hb
  have u : (a+b)*A = a*T := by
    apply eq_nonneg_of_sq (mul_nonneg hab.le hA) (mul_nonneg ha.le hT)
    rw [mul_pow, mul_pow, left]
    exact l1
  have v : (a+b)*B = b*T := by
    apply eq_nonneg_of_sq (mul_nonneg hab.le hB) (mul_nonneg hb.le hT)
    rw [mul_pow, mul_pow, right]
    exact l2
  have w : A+B=T := by
    apply mul_left_cancel₀ (ne_of_gt hab)
    linarith only [u,v]
  have z : 2*R=T := eq_nonneg_of_sq (by linarith) hT (by linarith only [mid,len])
  linarith

end TwoSitesFollowup
