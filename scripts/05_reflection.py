"""Check 5. The reflection formula is the reflection principle.

In the manuscript the permutation is known along a horizontal line. A wire that must pass through
a point of that line and has endpoints k and V above it has minimal length |k - V'|, where V' is
the mirror image of V: the classical reflection principle. So the "distance to the mirror image"
is the shortest detour through the control.

Also checked: the two values worked out in the manuscript.
"""
import math
import random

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

O, V = (0.0, 0.0), (-1.0, 1.0)
assert abs(math.dist(O, V) - math.sqrt(2)) < 1e-12        # data and control at O, output at V
assert abs(math.dist(V, (-1.0, 0.0)) - 1.0) < 1e-12        # data already at V, control on the axis
print("manuscript values: detour sqrt(2) with data and control at the origin; 1 when the data is already at V: PASS")
