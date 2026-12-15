"""Check 1. The hub formula in characteristic zero.

Three sites: K holds a word Y in [q]^n, S holds a permutation pi in S_n, V holds pi(Y):

        T_n = sum over pi and Y of   e_Y (at K)  x  e_pi (at S)  x  e_{pi Y} (at V)

Wedderburn and Schur-Weyl duality give, up to invertible maps on each leg and a zero part,

        T_n  =  direct sum over partitions lam of n with at most q rows of  <d_lam, d_lam, m_lam>

so every spectral point F satisfies  F(T_n) = sum_lam d_lam^(d(S,K)+d(S,V)) * m_lam^(d(K,V)).

A. sum_lam d_lam m_lam = q^n, and the largest d_lam is q^(n - o(n)).
B. The three flattening ranks of T_n are (sum d_lam^2, q^n, q^n): at the three gauge points
   (flattening ranks) the formula holds exactly. Computed over a large prime field, a proxy
   for the rationals, and over F_q itself.
"""
import itertools
import math

from common import gl_dim, partitions, rank_mod_p, specht_dim

print("A) Schur-Weyl bookkeeping")
print(f"{'q':>3} {'n':>4} {'sum d*m = q^n':>14} {'log_q(max d)/n':>15}")
for q, ns in ((2, (4, 16, 64, 256)), (3, (3, 12, 48)), (5, (5, 20))):
    for n in ns:
        lams = list(partitions(n, q))
        ds = [specht_dim(l) for l in lams]
        assert sum(d * gl_dim(l, q) for d, l in zip(ds, lams)) == q ** n
        print(f"{q:>3} {n:>4} {'ok':>14} {math.log(max(ds), q) / n:>15.4f}")
print("   sum_lam d_lam m_lam = q^n: PASS; the largest block has d = q^(n - o(n))")


def flattening_ranks(q, n, p):
    words = list(itertools.product(range(q), repeat=n))
    idx = {w: i for i, w in enumerate(words)}
    N = len(words)
    by_pi, by_y, by_z = [], [dict() for _ in range(N)], [dict() for _ in range(N)]
    for a, pi in enumerate(itertools.permutations(range(n))):
        row = {}
        for y, w in enumerate(words):
            out = [0] * n
            for i in range(n):
                out[pi[i]] = w[i]
            z = idx[tuple(out)]
            row[y * N + z] = 1
            by_y[y][a * N + z] = 1
            by_z[z][a * N + y] = 1
        by_pi.append(row)
    return rank_mod_p(by_pi, p), rank_mod_p(by_y, p), rank_mod_p(by_z, p)


print()
print("B) flattening ranks of T_n: (control leg, data leg, output leg)")
BIG = 1_000_003
for q, n in ((2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (3, 4)):
    expected = (sum(specht_dim(l) ** 2 for l in partitions(n, q)), q ** n, q ** n)
    assert flattening_ranks(q, n, BIG) == expected
    assert flattening_ranks(q, n, q) == expected
    print(f"   q={q} n={n}: {expected} over a large prime field and over F_{q}")
print("   ranks = (sum d^2, q^n, q^n) in both characteristics: PASS")
print("   at the three gauge points the distances (d(S,K), d(S,V)) are (1,1), (1,0), (0,1); the log of the rank is")
print("   (d(S,K) + d(S,V)) n log q up to O(log n): exactly so on the data and output legs, and on the control leg")
print("   log(sum d^2) = 2 n log q - O(log n), for example log2(5) against 6 for q=2, n=3")
