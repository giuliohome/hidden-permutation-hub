"""Check of the matching step in the two-ended version of the 'Wire witness' argument.
Over F_2, d = 2, L = 4: for vectors v, w in F_2^2 the bipartite graph on full-row-rank d x L
matrices with an edge (A, B) when A B^T = v w^T is regular of positive degree, so by Hall's
theorem there is a bijection sigma with A sigma(A)^T = v w^T."""
import itertools

if not __debug__:
    raise SystemExit("These checks rely on assert statements; run Python without -O.")

d, L = 2, 4
rows = list(itertools.product((0, 1), repeat=L))
mats = [(r1, r2) for r1 in rows for r2 in rows if any(r1) and any(r2) and r1 != r2]
assert len(mats) == 210

def prod(A, B):
    return tuple(tuple(sum(a * b for a, b in zip(ra, rb)) % 2 for rb in B) for ra in A)

vecs = list(itertools.product((0, 1), repeat=d))
for v in vecs:
    for w in vecs:
        target = tuple(tuple(v[i] * w[j] for j in range(d)) for i in range(d))
        deg_left = [sum(1 for B in mats if prod(A, B) == target) for A in mats]
        deg_right = {B: 0 for B in mats}
        for A in mats:
            for B in mats:
                if prod(A, B) == target:
                    deg_right[B] += 1
        assert len(set(deg_left)) == 1 and deg_left[0] > 0
        assert set(deg_right.values()) == {deg_left[0]}
        print(f"v={v} w={w}: regular of degree {deg_left[0]}")
print("PASS: a perfect matching exists for every pair (v, w)")
