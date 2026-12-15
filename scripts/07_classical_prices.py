"""Check 7. Theorem 3: the reflection law for the classical prices (quantum functionals).

Each site holds any of the three labels Y (the word), p (the permutation), b (= p Y).
A quantum functional with weights on a non-crossing family of cuts is realized by a tree: the cuts
are its edges and the weights their lengths. Its value on the tensor is, up to O(log n), the
weighted sum of the logarithms of the flattening ranks across the edges.

Part 1. The flattening ranks, for random assignments of the labels and every cut, are
        1, q^n, n!, n! q^n, the number of pairs of words of equal type, or the sum of d_lambda^2.
Part 2. Bookkeeping. On random trees the weighted count of those ranks equals
        (length of the hull of the controller) * log n!
        + (length spanned by the data on one copy of the tree and the output on a second copy,
           the two copies being glued along the hull of the controller) * n log q.
        For one data site and one output site this is the shortest path through the hull.
Part 3. Entropies across the two non-flat kinds of cut: case (iv) by enumeration in small cases;
        for larger n the formulas are evaluated and each is compared with log rank and with the
        bound (q^2 - 1) log(n + 1) of the lemma.
Part 4. The same three distances in a tripod and in the plane.
"""
import itertools
import math
import random

from common import gl_dim, partitions, rank_mod_p, specht_dim

P_BIG = 2_147_483_629
LABELS = ["", "Y", "p", "b", "Yp", "Yb", "pb", "Ypb"]      # a site may hold no label


def act(pi, word):
    out = [None] * len(word)
    for i, x in enumerate(word):
        out[pi[i]] = x
    return tuple(out)


def holds(roles, side, x):
    return any(x in roles[i] for i in side)


def units(roles, left, right):
    """(c, u): the flattening rank across the cut is about (n!)^c * q^(u n).
    kind tells which closed form is the exact rank."""
    lp, rp = holds(roles, left, "p"), holds(roles, right, "p")
    ld = holds(roles, left, "Y") or holds(roles, left, "b")
    rd = holds(roles, right, "Y") or holds(roles, right, "b")
    if lp and rp:
        return (1, 1, "fact*q^n") if (ld and rd) else (1, 0, "fact")
    if lp:
        left, right, ld, rd = right, left, rd, ld
    ly, lb = holds(roles, left, "Y"), holds(roles, left, "b")
    if not ly and not lb:
        return 0, 0, "one"
    if ly and lb:
        return (0, 2, "pairs") if rd else (0, 2, "hub")
    return 0, 1, "q^n"


def random_roles(k):
    while True:
        roles = [random.choice(LABELS) for _ in range(k)]
        if all(x in "".join(roles) for x in "Ypb"):
            return roles


random.seed(11)
print("Part 1. Flattening ranks for random assignments of the labels, all cuts")
checked = 0
seen_kinds = set()
for q, n in [(2, 3), (3, 3), (2, 4)]:
    words = list(itertools.product(range(q), repeat=n))
    perms = list(itertools.permutations(range(n)))
    types = {}
    for Y in words:
        types[tuple(sorted(Y))] = types.get(tuple(sorted(Y)), 0) + 1
    exact = {
        "one": 1,
        "q^n": q ** n,
        "fact": math.factorial(n),
        "fact*q^n": math.factorial(n) * q ** n,
        "pairs": sum(v * v for v in types.values()),
        "hub": sum(specht_dim(lam) ** 2 for lam in partitions(n, q)),
    }
    for _ in range(30 if n == 3 else 10):
        k = random.choice([3, 4, 5])
        roles = random_roles(k)
        terms = []
        for Y in words:
            for pi in perms:
                val = {"Y": Y, "p": pi, "b": act(pi, Y)}
                terms.append(tuple(tuple(val[x] for x in r) for r in roles))
        for size in range(1, k):
            for left in itertools.combinations(range(k), size):
                if 0 not in left:
                    continue
                right = [i for i in range(k) if i not in left]
                rows, cols = {}, {}
                for t in terms:
                    c = cols.setdefault(tuple(t[i] for i in right), len(cols))
                    rows.setdefault(tuple(t[i] for i in left), {})[c] = 1
                kind = units(roles, list(left), right)[2]
                assert rank_mod_p(list(rows.values()), P_BIG) == exact[kind], (q, n, roles, left)
                seen_kinds.add(kind)
                checked += 1
    print(f"  q={q} n={n}: PASS  (pairs of equal type = {exact['pairs']}, sum of d^2 = {exact['hub']})")
assert seen_kinds == {"one", "q^n", "fact", "fact*q^n", "pairs", "hub"}, seen_kinds
print(f"  {checked} cuts checked; every case of the lemma occurs")

print()
print("Part 2. Random trees: weighted rank count = hull of the controller + glued span")


def components(n_vertices, edges, removed):
    adj = {v: [] for v in range(n_vertices)}
    for idx, (a, b) in enumerate(edges):
        if idx != removed:
            adj[a].append(b)
            adj[b].append(a)
    seen = {edges[removed][0]}
    stack = [edges[removed][0]]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen


def tree_distances(n_vertices, edges, lengths, source):
    adj = {v: [] for v in range(n_vertices)}
    for (a, b), ell in zip(edges, lengths):
        adj[a].append((b, ell))
        adj[b].append((a, ell))
    dist = {source: 0.0}
    stack = [source]
    while stack:
        v = stack.pop()
        for w, ell in adj[v]:
            if w not in dist:
                dist[w] = dist[v] + ell
                stack.append(w)
    return dist


trials = wires = 0
for _ in range(3000):
    nv = random.randint(3, 9)
    edges = [(random.randrange(v), v) for v in range(1, nv)]
    lengths = [random.uniform(0.1, 1.0) for _ in edges]
    k = random.randint(3, min(6, nv))
    site_vertex = random.sample(range(nv), k)
    if random.random() < 0.4:      # one data site, one output site
        roles = ["p"] * k
        i, j = random.sample(range(k), 2)
        roles[i], roles[j] = "Y", "b"
        if "p" not in roles:
            continue
        single = (site_vertex[i], site_vertex[j])
    else:
        roles = random_roles(k)
        single = None

    # weighted count of the rank exponents over the edges
    C = U = 0.0
    hull_edges = set()
    for e in range(len(edges)):
        side = components(nv, edges, e)
        left = [s for s in range(k) if site_vertex[s] in side]
        right = [s for s in range(k) if site_vertex[s] not in side]
        if not left or not right:
            continue
        c, u, _ = units(roles, left, right)
        C += c * lengths[e]
        U += u * lengths[e]
        if holds(roles, left, "p") and holds(roles, right, "p"):
            hull_edges.add(e)

    # independent computation: hull of the controller and the glued span
    assert abs(C - sum(lengths[e] for e in hull_edges)) < 1e-9
    hull_vertices = {v for e in hull_edges for v in edges[e]}
    if not hull_vertices:
        hull_vertices = {site_vertex[s] for s in range(k) if "p" in roles[s]}
        if len(hull_vertices) != 1:
            hull_vertices = set()   # controller sites at one vertex only; none split
    def node(v, page):
        return (v, 0) if v in hull_vertices else (v, page)
    g_edges, g_len = [], []
    for e, (a, b) in enumerate(edges):
        pages = (0,) if e in hull_edges else (1, 2)
        for pg in pages:
            g_edges.append((node(a, pg), node(b, pg)))
            g_len.append(lengths[e])
    terminals = {node(site_vertex[s], 1) for s in range(k) if "Y" in roles[s]}
    terminals |= {node(site_vertex[s], 2) for s in range(k) if "b" in roles[s]}
    span = 0.0
    for idx, (a, b) in enumerate(g_edges):
        adj = {}
        for j2, (x, y) in enumerate(g_edges):
            if j2 != idx:
                adj.setdefault(x, []).append(y)
                adj.setdefault(y, []).append(x)
        seen, stack = {a}, [a]
        while stack:
            v = stack.pop()
            for w in adj.get(v, []):
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if (terminals & seen) and (terminals - seen):
            span += g_len[idx]
    assert abs(U - span) < 1e-9, (edges, roles, site_vertex, U, span)
    trials += 1
    if single is not None:
        dk = tree_distances(nv, edges, lengths, single[0])
        dv = tree_distances(nv, edges, lengths, single[1])
        assert abs(U - min(dk[h] + dv[h] for h in hull_vertices)) < 1e-9
        wires += 1
print(f"  {trials} random trees: PASS; in {wires} of them, with one data site and one output site, "
      "the glued span is the shortest path through the hull")

print()
print("Part 3. Entropy against log rank for the two non-flat cuts (divided by 2 n log q)")


def type_counts(n, q):
    """Number of words of each type, for every composition of n into q parts."""
    def rec(remaining, parts):
        if parts == 1:
            yield (remaining,)
            return
        for first in range(remaining + 1):
            for rest in rec(remaining - first, parts - 1):
                yield (first,) + rest
    for comp in rec(n, q):
        count = math.factorial(n)
        for c in comp:
            count //= math.factorial(c)
        yield count


# Case (iv) by enumeration: the reduced state is diagonal on the pairs (Y, pi Y).
for q, n in [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4)]:
    weight = {}
    for Y in itertools.product(range(q), repeat=n):
        for pi in itertools.permutations(range(n)):
            key = (Y, act(pi, Y))
            weight[key] = weight.get(key, 0) + 1
    total = sum(weight.values())
    enumerated = -sum(w / total * math.log(w / total) for w in weight.values())
    counts = list(type_counts(n, q))
    formula = n * math.log(q) + sum(c * math.log(c) for c in counts) / q ** n
    assert abs(enumerated - formula) < 1e-9, (q, n)
print("  case (iv): entropy by enumeration agrees with the formula for five small cases")

for q, ns in [(2, (32, 128, 512)), (3, (27, 81))]:
    for n in ns:
        full = 2 * n * math.log(q)
        counts = list(type_counts(n, q))
        log_pairs = math.log(sum(c * c for c in counts))
        ent_pairs = n * math.log(q) + sum(c * math.log(c) for c in counts) / q ** n
        lams = list(partitions(n, q))
        log_hub = math.log(sum(specht_dim(lam) ** 2 for lam in lams))
        ent_hub = 0.0
        for lam in lams:
            d, m = specht_dim(lam), gl_dim(lam, q)
            p = d * m / q ** n
            ent_hub += p * (2 * math.log(d) - math.log(p))
        assert ent_pairs <= log_pairs + 1e-9 <= full + 1e-9
        assert ent_hub <= log_hub + 1e-9 <= full + 1e-9
        bound = (q * q - 1) * math.log(n + 1)
        assert full - ent_pairs <= bound and full - ent_hub <= bound
        print(f"  q={q} n={n:<4} pairs: entropy {ent_pairs / full:.4f}, log rank {log_pairs / full:.4f}"
              f"   hub: entropy {ent_hub / full:.4f}, log rank {log_hub / full:.4f}")

print()
print("Part 4. Controller at (-T,0) and (T,0), both ends at a = (0,1): the same three distances")
print("        in a tripod (classical prices) and in the plane (Euclidean price)")
print("  T      distance from a to the hull: tripod   plane      value per lane / log q: tripod   plane")
for T in (0.5, 1.0, 3.0, 10.0):
    side = math.sqrt(T * T + 1)
    # tripod with legs x, x, y: x + x = 2T, x + y = side
    leg_a = side - T
    assert abs((T + leg_a) - side) < 1e-12
    print(f"  {T:<6} {leg_a:<38.4f} {1.0:<10.4f} {2 * leg_a:<32.4f} {2.0:.4f}")
print("All checks passed.")
