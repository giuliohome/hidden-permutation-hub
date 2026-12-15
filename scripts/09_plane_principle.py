"""Check 9. The elementary geometry behind the principle in the plane.

The paper proves, given OpenAI's manuscript, that the normalized price of a hidden permutation
between K and V is the shortest path from K to V through the convex hull H of the controller. The
proof enlarges the controller along a line l through the optimal point h of H and uses the
manuscript's reflection formula for the larger controller. This script checks the plane geometry
that the proof uses. It does not evaluate any price and does not check the manuscript's statements.

1. For random controllers and random K, V whose segment misses H: the line l through h orthogonal
   to xi + eta keeps H on one closed side and K, V strictly on the other, and the mirror image of V
   in l is at distance |K-h| + |h-V| from K (reflection property of the ellipse).
2. No line that separates H from K and V gives a larger mirror distance (so the bound obtained
   from a larger controller never exceeds the upper bound).
3. The half-perimeter identity at the end of the proof of the proposition on reflected labels.
4. The two examples of the paper.
"""
import math
import random

if not __debug__:
    raise SystemExit("These checks rely on assert statements; run Python without -O.")


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(points):
    """Vertices of the convex hull, counterclockwise (Andrew's monotone chain)."""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def width(points):
    """Half the perimeter of the convex hull; a segment has perimeter twice its length."""
    h = hull(points)
    if len(h) == 1:
        return 0.0
    if len(h) == 2:
        return math.dist(h[0], h[1])
    return 0.5 * sum(math.dist(h[i], h[(i + 1) % len(h)]) for i in range(len(h)))


def edges(h):
    if len(h) == 1:
        return [(h[0], h[0])]
    if len(h) == 2:
        return [(h[0], h[1])]
    return [(h[i], h[(i + 1) % len(h)]) for i in range(len(h))]


def segments_meet(p, q, a, b):
    d1, d2 = cross(p, q, a), cross(p, q, b)
    d3, d4 = cross(a, b, p), cross(a, b, q)
    return (d1 > 0) != (d2 > 0) and (d3 > 0) != (d4 > 0)


def inside(p, h):
    return len(h) >= 3 and all(cross(h[i], h[(i + 1) % len(h)], p) >= 0 for i in range(len(h)))


def shortest_through(K, V, h):
    """Minimum over the hull of |K-g| + |g-V| and a minimizer; the function is convex."""
    if inside(K, h) or inside(V, h) or any(segments_meet(K, V, a, b) for a, b in edges(h)):
        return math.dist(K, V), None
    best = (float("inf"), None)
    for a, b in edges(h):
        f = lambda t: (math.dist(K, (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
                       + math.dist((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), V))
        lo, hi = 0.0, 1.0
        for _ in range(200):
            m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            if f(m1) < f(m2):
                hi = m2
            else:
                lo = m1
        t = (lo + hi) / 2
        best = min(best, (f(t), (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))))
    return best


def mirror(p, u, c):
    """Mirror image of p in the line <x,u> = c, for a unit vector u."""
    s = p[0] * u[0] + p[1] * u[1] - c
    return (p[0] - 2 * s * u[0], p[1] - 2 * s * u[1])


random.seed(9)
TOL = 1e-6

# 1 and 2.
second_case = lines_tried = 0
while second_case < 2000:
    S = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(random.randint(2, 6))]
    K = (random.uniform(-4, 4), random.uniform(-4, 4))
    V = (random.uniform(-4, 4), random.uniform(-4, 4))
    h_S = hull(S)
    delta, h = shortest_through(K, V, h_S)
    if h is None:
        continue
    rK, rV = math.dist(K, h), math.dist(V, h)
    if min(rK, rV) < 0.05:
        continue
    xi = ((K[0] - h[0]) / rK, (K[1] - h[1]) / rK)
    eta = ((V[0] - h[0]) / rV, (V[1] - h[1]) / rV)
    nu = (xi[0] + eta[0], xi[1] + eta[1])
    norm = math.hypot(*nu)
    if norm < 0.05:
        continue
    second_case += 1
    u = (nu[0] / norm, nu[1] / norm)
    c = h[0] * u[0] + h[1] * u[1]
    assert all(s[0] * u[0] + s[1] * u[1] - c <= TOL for s in S)            # H on the closed far side
    assert K[0] * u[0] + K[1] * u[1] - c > 0 and V[0] * u[0] + V[1] * u[1] - c > 0
    V1 = mirror(V, u, c)
    assert abs(math.dist(K, V1) - delta) < TOL                              # reflection property
    assert math.dist(V1, (h[0] - rV * xi[0], h[1] - rV * xi[1])) < TOL      # V' = h - |V-h| xi
    # lines that separate H from K and V never give more than delta
    for _ in range(40):
        a = random.uniform(0, 2 * math.pi)
        w = (math.cos(a), math.sin(a))
        low = max(s[0] * w[0] + s[1] * w[1] for s in S)
        high = min(K[0] * w[0] + K[1] * w[1], V[0] * w[0] + V[1] * w[1])
        if high < low:
            continue
        lines_tried += 1
        assert math.dist(K, mirror(V, w, random.uniform(low, high))) <= delta + TOL
print(f"tangent line and reflection property: PASS on {second_case} random configurations; "
      f"{lines_tried} separating lines, none gives more than the shortest path through the hull")

# 3. Half-perimeter identity: A above the axis, B' below, E0 = endpoints of hull(A u B') on the axis.
checked = 0
for _ in range(3000):
    A = [(random.uniform(-3, 3), random.uniform(0.01, 3)) for _ in range(random.randint(1, 4))]
    B1 = [(random.uniform(-3, 3), -random.uniform(0.01, 3)) for _ in range(random.randint(1, 4))]
    Q = hull(A + B1)
    xs = []
    for p, q in edges(Q):
        if (p[1] > 0) != (q[1] > 0):
            xs.append(p[0] + (q[0] - p[0]) * p[1] / (p[1] - q[1]))
    assert xs
    E0 = [(min(xs), 0.0), (max(xs), 0.0)]
    assert abs(width(A + E0) + width(B1 + E0) - width(E0) - width(A + B1)) < 1e-9
    checked += 1
print(f"half perimeters across the axis add up: PASS on {checked} random pairs of sets")

# 4a. Example with a wire: controller {(0,0),(1,0)}, K = (-1,1), V = (1,4).
K, V = (-1.0, 1.0), (1.0, 4.0)
delta, h = shortest_through(K, V, hull([(0.0, 0.0), (1.0, 0.0)]))
assert abs(delta - (math.sqrt(2) + math.sqrt(17))) < 1e-9 and math.dist(h, (0.0, 0.0)) < 1e-6
nu = (-1 / math.sqrt(2) + 1 / math.sqrt(17), 1 / math.sqrt(2) + 4 / math.sqrt(17))
assert abs(nu[0] + 0.465) < 1e-3 and abs(nu[1] - 1.677) < 1e-3 and nu[0] * 1.0 + nu[1] * 0.0 < 0
norm = math.hypot(*nu)
V1 = mirror(V, (nu[0] / norm, nu[1] / norm), 0.0)
r = math.sqrt(17 / 2)
assert math.dist(V1, (r, -r)) < 1e-9 and abs(math.dist(K, V1) - delta) < 1e-9
assert 4 + math.sqrt(2) < delta and math.sqrt(29) < delta
print(f"example with a wire: shortest path through the hull {delta:.3f} = distance from K to the mirror "
      f"image of V in the tangent line; nearest points give {4 + math.sqrt(2):.3f}, the line of the "
      f"controller {math.sqrt(29):.3f}: PASS")

# 4b. Example with a label on three points: controller {(0,0),(0,-1)}, A = {(-1,1),(1,1)}, B = {(0,1)}.
A, V = [(-1.0, 1.0), (1.0, 1.0)], (0.0, 1.0)
upper = width(A + [(0.0, 0.0)]) + 1.0
assert abs(upper - (2 + math.sqrt(2))) < 1e-12
for i in range(41):                      # E0 = the segment from (0,-s1) to (0,-s2), 0 <= s1 <= s2 <= 1
    for j in range(i, 41):
        s1, s2 = i / 40, j / 40
        E0 = [(0.0, -s1), (0.0, -s2)]
        assert width(A + E0) + width([V] + E0) - width(E0) >= upper - 1e-12
lower = width(A + [(0.0, -1.0)])
assert abs(lower - (1 + math.sqrt(5))) < 1e-12
best = 0.0
for i in range(3600):                    # lines <x,w> = c with the controller below and A, B above
    a = 2 * math.pi * i / 3600
    w = (math.cos(a), math.sin(a))
    low = max(0.0, -w[1])
    high = min(-w[0] + w[1], w[0] + w[1], w[1])
    if high < low:
        continue
    for k in range(101):
        c = low + (high - low) * k / 100
        best = max(best, width(A + [mirror(V, w, c)]))
assert abs(best - lower) < 1e-9
for i in range(2001):                    # on the unit circle the sum of distances is largest at (0,-1)
    a = 2 * math.pi * i / 2000
    p = (math.sin(a), -math.cos(a))
    assert math.dist(p, A[0]) + math.dist(p, A[1]) <= 2 * math.sqrt(5) + 1e-12
print(f"example with a label on three points: lower bound {lower:.3f} (best separating line is the "
      f"horizontal axis), upper bound {upper:.3f}: PASS")
