"""Check 4. What makes the control a hub: non-commutativity.

For a finite group G acting linearly on M over a field where the group algebra is split
semisimple, the action tensor  sum_{g, x} e_x x e_g x e_{g x}  is a direct sum of matrix
multiplication tensors <d_i, d_i, m_i>, one for each irreducible representation of dimension d_i
occurring m_i times in M. Every spectral point is therefore

        F = sum_i d_i^(d(S,K) + d(S,V)) * m_i^(d(K,V)).

An abelian control has all d_i = 1: the wire stays between K and V and nothing is routed.
The symmetric group acting on words has d_i = q^(n - o(n)) and m_i polynomial: everything is routed.

Brute force for the cyclic group C_n acting on words by cyclic shifts: the control flattening has
rank at most n (the number of characters), the other two have rank q^n.

Only these three flattening ranks are computed. They do not depend on whether the field contains
the roots of unity needed to split the group algebra, so a large prime field is used.
"""
import itertools

from common import rank_mod_p


def cyclic_ranks(q, n, p):
    words = list(itertools.product(range(q), repeat=n))
    idx = {w: i for i, w in enumerate(words)}
    N = len(words)
    by_g, by_y, by_z = [], [dict() for _ in range(N)], [dict() for _ in range(N)]
    for g in range(n):
        row = {}
        for y, w in enumerate(words):
            z = idx[w[g:] + w[:g]]
            row[y * N + z] = 1
            by_y[y][g * N + z] = 1
            by_z[z][g * N + y] = 1
        by_g.append(row)
    return rank_mod_p(by_g, p), rank_mod_p(by_y, p), rank_mod_p(by_z, p)


BIG = 1_000_003
print(f"{'q':>2} {'n':>3} {'control rank':>13} {'data rank':>10} {'output rank':>12}")
for q, n in ((2, 3), (2, 5), (2, 8), (3, 4), (3, 6)):
    r = cyclic_ranks(q, n, BIG)
    assert r == (n, q ** n, q ** n)
    print(f"{q:>2} {n:>3} {r[0]:>13} {r[1]:>10} {r[2]:>12}")
print("abelian control: rank n on the control leg, q^n on the others: PASS")
print("price of the cyclic action = d(K,V) n log q + O(log n): the wire is not routed through S")
