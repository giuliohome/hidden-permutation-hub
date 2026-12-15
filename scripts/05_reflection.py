"""Check 5. The reflection formula is the reflection principle.

In the manuscript the permutation is known along a horizontal line. A wire that must pass through
a point of that line and has endpoints k and V above it has minimal length |k - V'|, where V' is
the mirror image of V: the classical reflection principle. So the "distance to the mirror image"
is the shortest detour through the control.

Also checked: the value of Theorem 1 for a one-point controller at the origin, and the value the
manuscript states for the same example when the controller is extended along the horizontal axis.
"""
import math
import random

if not __debug__:
    raise SystemExit("These checks rely on assert statements; run Python without -O.")

random.seed(4)
for _ in range(2000):
    k = (random.uniform(-3, 3), random.uniform(0.05, 3))
    v = (random.uniform(-3, 3), random.uniform(0.05, 3))
    lo, hi = -10.0, 10.0
    f = lambda c: math.dist(k, (c, 0.0)) + math.dist((c, 0.0), v)
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    reflected = math.dist(k, (v[0], -v[1]))
    assert abs(f((lo + hi) / 2) - reflected) < 1e-9
print("shortest path through the control line = distance to the mirror image: PASS on 2000 random pairs")

O, V, V_mirror = (0.0, 0.0), (-1.0, 1.0), (-1.0, -1.0)
# one-point controller at O (Theorem 1): the permuted copy at V costs the wire from O to V
assert abs(math.dist(O, V) - math.sqrt(2)) < 1e-12
# controller extended along the axis (manuscript): half perimeter of O, V, V' minus the width of O, V
triangle = 0.5 * (math.dist(O, V) + math.dist(V, V_mirror) + math.dist(V_mirror, O))
assert abs(triangle - math.dist(O, V) - 1.0) < 1e-12
assert abs(math.dist(V, (-1.0, 0.0)) - 1.0) < 1e-12        # which is the distance from V to the axis
print("worked example, data at O and V, permuted copy added at V: sqrt(2) with a one-point controller at O; "
      "1, the distance from V to the axis, with the controller extended along the axis: PASS")

# The example of the paper with a wire: controller on [0,1] x {0}, K = (-1,1), V = (1,4). The value
# is the shortest path through the controller (see 09_plane_principle.py); the two numbers below are
# smaller.
K, V, V_mirror = (-1.0, 1.0), (1.0, 4.0), (1.0, -4.0)
through = min(math.dist(K, (i / 10000, 0.0)) + math.dist((i / 10000, 0.0), V) for i in range(10001))
assert abs(through - (math.sqrt(2) + math.sqrt(17))) < 1e-9          # attained at (0,0)
nearest_sum = math.sqrt(2) + 4.0                                     # dist(K,H) + dist(V,H)
reflected = math.dist(K, V_mirror)
assert abs(reflected - math.sqrt(29)) < 1e-12
crossing = K[0] + (V_mirror[0] - K[0]) * (K[1] / (K[1] - V_mirror[1]))
assert abs(crossing + 0.6) < 1e-12 and not (0.0 <= crossing <= 1.0)
assert max(nearest_sum, reflected) < through
print(f"example with a wire: nearest points {nearest_sum:.3f}, mirror image in the line of the controller "
      f"{reflected:.3f}, shortest path through the controller {through:.3f}; "
      "the reflected segment misses the controller: PASS")
