"""Check 6. Theorem 1 in every characteristic, and the comparison with an extended controller.

Part 1. The independence lemma behind Theorem 1. For a shape lam with standard tableaux T_1..T_d
        and words Y_i (letter at position x = row of x in T_i), the d*d vectors
            w_ij = sum of e_pi over the permutations pi with pi Y_i = Y_j
        are linearly independent over every field. The proof identity is checked:
            Phi_{U,U'}(w_ij) = c_{U,i} * c_{U',j},   C = (c_{U,i}) with determinant +-1,
        where c_{U,i} is the coefficient of the tabloid of T_i in the polytabloid of U, and
            Phi_{U,U'}(f) = sum over sigma in the column group of U of sign(sigma) f(pi_{UU'} sigma^-1).
        The ranks are also computed directly modulo a large prime (full rank there certifies
        full rank over the rationals) and modulo 2 and 3.
Part 2. Size of the largest Specht module with at most q rows: q^n up to a polynomial factor.
Part 3. Flattening ranks of the smallest example with an extended controller.
Part 4. What wires inside the tensor can certify (the integral over lines of the log flattening
        rank), against the values stated in OpenAI's manuscript.
Part 5. Entropy of the two ends against the log of the flattening rank (used by Theorem 3).
"""
import itertools
import math
from fractions import Fraction

from common import cycle_count, gl_dim, partitions, rank_mod_p, specht_dim

P_BIG = 2_147_483_629


def act(pi, word):
    """(pi Y)_{pi(i)} = Y_i."""
    out = [None] * len(word)
    for i, x in enumerate(word):
        out[pi[i]] = x
    return tuple(out)


def sign(pi):
    return -1 if (len(pi) - cycle_count(pi)) % 2 else 1


def compose(a, b):
    """(a o b)(i) = a(b(i))."""
    return tuple(a[b[i]] for i in range(len(b)))


def inverse(pi):
    inv = [0] * len(pi)
    for i, x in enumerate(pi):
        inv[x] = i
    return tuple(inv)


def standard_tableaux(shape):
    n = sum(shape)
    res = []

    def rec(filling, k):
        if k == n:
            res.append(tuple(tuple(r) for r in filling))
            return
        for r in range(len(shape)):
            if len(filling[r]) < shape[r] and (r == 0 or len(filling[r - 1]) > len(filling[r])):
                filling[r].append(k)
                rec(filling, k + 1)
                filling[r].pop()

    rec([[] for _ in shape], 0)
    return res


def word_of(tab, n):
    w = [None] * n
    for r, row in enumerate(tab):
        for x in row:
            w[x] = r
    return tuple(w)


def column_group(tab, n):
    """All permutations of 0..n-1 preserving every column of the tableau."""
    cols = [[row[c] for row in tab if len(row) > c] for c in range(len(tab[0]))]
    group = [tuple(range(n))]
    for col in cols:
        new = []
        for g in group:
            for image in itertools.permutations(col):
                h = list(g)
                for x, y in zip(col, image):
                    h[x] = y
                new.append(tuple(h))
        group = new
    return group


def det_int(matrix):
    m = [[Fraction(x) for x in row] for row in matrix]
    n = len(m)
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            det = -det
        det *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                for k in range(c, n):
                    m[r][k] -= f * m[c][k]
    return det


print("Part 1. Independence lemma: the d*d vectors w_ij, for standard tableaux of a given shape")
for shape in [(2, 1), (2, 2), (3, 2), (3, 3), (4, 2), (2, 2, 1), (2, 2, 2), (3, 2, 1)]:
    n = sum(shape)
    tabs = standard_tableaux(shape)
    d = len(tabs)
    assert d == specht_dim(shape)
    words = [word_of(t, n) for t in tabs]
    index = {w: i for i, w in enumerate(words)}
    perms = list(itertools.permutations(range(n)))
    col_of = {pi: c for c, pi in enumerate(perms)}

    # the vectors w_ij as sparse rows over the permutations
    rows = [dict() for _ in range(d * d)]
    for pi in perms:
        for i, Y in enumerate(words):
            j = index.get(act(pi, Y))
            if j is not None:
                rows[i * d + j][col_of[pi]] = 1
    ranks = [rank_mod_p(rows, p) for p in (P_BIG, 2, 3)]
    assert ranks == [d * d] * 3, (shape, ranks)

    # the proof identity
    groups = [column_group(U, n) for U in tabs]
    C = [[0] * d for _ in range(d)]
    for u, U in enumerate(tabs):
        for sigma in groups[u]:
            moved = tuple(tuple(sigma[x] for x in row) for row in U)
            i = index.get(word_of(moved, n))
            if i is not None:
                C[u][i] += sign(sigma)
    assert abs(det_int(C)) == 1, shape
    for u, U in enumerate(tabs):
        for v, U2 in enumerate(tabs):
            pi_uv = [0] * n
            for row, row2 in zip(U, U2):
                for x, y in zip(row, row2):
                    pi_uv[x] = y
            pi_uv = tuple(pi_uv)
            for i in range(d):
                for j in range(d):
                    phi = 0
                    for sigma in groups[u]:
                        g = compose(pi_uv, inverse(sigma))
                        if act(g, words[i]) == words[j]:
                            phi += sign(sigma)
                    assert phi == C[u][i] * C[v][j], (shape, u, v, i, j)
    print(f"  shape {shape}: d = {d}, rank {d * d} of {d * d} modulo a large prime (hence over Q), 2 and 3; "
          "identity Phi = C x C with det C = +-1: PASS")

print()
print("Part 2. Largest Specht module with at most q rows: deficit n*log2(q) - log2(d) against log2(n)")
for q, ns in [(2, (16, 64, 256, 1024)), (3, (27, 81, 243))]:
    for n in ns:
        best = max(specht_dim(lam) for lam in partitions(n, q))
        total = sum(specht_dim(lam) * gl_dim(lam, q) for lam in partitions(n, q))
        assert total == q ** n
        deficit = n * math.log2(q) - math.log2(best)
        bound = (q - 1) * (q + 2) / 2 * math.log2(n + 1)
        assert 0 <= deficit <= bound
        print(f"  q={q} n={n:<5} deficit = {deficit:6.2f} bits   bound (q-1)(q+2)/2*log2(n+1) = {bound:6.2f}")

print()
print("Part 3. Smallest example with an extended controller: parties s-, s+, O, V")
print("        s-, s+ hold pi; O holds (Y, pi); V holds (Y, pi Y)")


def cut_rank(terms, left, p):
    right = [i for i in range(len(terms[0])) if i not in left]
    rows, cols = {}, {}
    for t in terms:
        l = tuple(t[i] for i in left)
        r = tuple(t[i] for i in right)
        c = cols.setdefault(r, len(cols))
        rows.setdefault(l, {})[c] = 1
    return rank_mod_p(list(rows.values()), p)


for q, n in [(2, 3), (2, 4), (3, 3)]:
    all_words = list(itertools.product(range(q), repeat=n))
    perms = list(itertools.permutations(range(n)))
    terms = [(pi, pi, (Y, pi), (Y, act(pi, Y))) for Y in all_words for pi in perms]
    types = {}
    for Y in all_words:
        key = tuple(sorted(Y))
        types[key] = types.get(key, 0) + 1
    pairs = sum(v * v for v in types.values())
    fact = math.factorial(n)
    expected = [((3,), pairs), ((0,), fact), ((0, 3), fact * q ** n), ((0, 2), fact * q ** n), ((0, 2, 3), fact)]
    for left, value in expected:
        for p in (P_BIG, q):
            assert cut_rank(terms, list(left), p) == value, (q, n, left, p)
    print(f"  q={q} n={n}: V against the rest = {pairs} (pairs of words of equal type); "
          f"lines cutting the controller = {fact} or {fact * q ** n}: PASS over a large prime and over F_{q}")

print()
print("Part 4. What wires inside the tensor can certify, against the manuscript (per lane, units of log q)")


def half_perimeter(points):
    pts = sorted(set(points))
    if len(pts) == 1:
        return 0.0
    if len(pts) == 2:
        return math.dist(pts[0], pts[1])

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for pt in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], pt) <= 0:
            lower.pop()
        lower.append(pt)
    for pt in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], pt) <= 0:
            upper.pop()
        upper.append(pt)
    hull = lower[:-1] + upper[:-1]
    if len(hull) == 2:
        return math.dist(hull[0], hull[1])
    return 0.5 * sum(math.dist(hull[i], hull[(i + 1) % len(hull)]) for i in range(len(hull)))


O, a, V, V_mirror = (0.0, 0.0), (0.0, 1.0), (-1.0, 1.0), (-1.0, -1.0)
print("  twisted wire, both ends at a=(0,1), controller on {(-T,0), O, (T,0)}")
print("  T       wires: 2*W(a|S)     manuscript   one-point controller (Theorem 1)")
for T in (0.0, 0.5, 1.0, 3.0, 10.0):
    S = [(-T, 0.0), O, (T, 0.0)]
    cap = 2 * (half_perimeter(S + [a]) - half_perimeter(S))
    assert abs(cap - 2 * (math.sqrt(T * T + 1) - T)) < 1e-12
    one_point = 2 * math.dist(O, a)
    print(f"  {T:<7} {cap:<19.4f} {2.0:<12.4f} {one_point:.4f}")
print("  mirror example, data at O and V=(-1,1), permuted copy added at V")
print("  T       wires: W(V|S)       manuscript   one-point controller (Theorem 1)")
for T in (1.0, 3.0, 10.0):
    S = [(-T, 0.0), O, (T, 0.0)]
    cap = half_perimeter(S + [V]) - half_perimeter(S)
    manuscript = half_perimeter([O, V, V_mirror]) - half_perimeter([O, V])
    assert abs(manuscript - 1.0) < 1e-12
    one_point = (half_perimeter([O, V]) + half_perimeter([V, O])) - half_perimeter([O, V])
    assert abs(one_point - math.sqrt(2)) < 1e-12
    print(f"  {T:<7} {cap:<19.4f} {manuscript:<12.4f} {one_point:.4f}")

print()
print("Part 5. Complex numbers: entropy of the two ends against the log of the flattening rank")
print("        (both divided by 2n*log q; the quantum functional lies between them)")
for q, ns in [(2, (32, 128, 512)), (3, (27, 81))]:
    for n in ns:
        lams = list(partitions(n, q))
        log_rank = math.log(sum(specht_dim(lam) ** 2 for lam in lams))
        entropy = 0.0
        for lam in lams:
            d, m = specht_dim(lam), gl_dim(lam, q)
            p = d * m / q ** n
            if p > 0:
                entropy += p * (2 * math.log(d) - math.log(p))
        full = 2 * n * math.log(q)
        assert entropy <= log_rank + 1e-9 <= full + 1e-9
        print(f"  q={q} n={n:<4} entropy = {entropy / full:.4f}   log rank = {log_rank / full:.4f}")
print("All checks passed.")
