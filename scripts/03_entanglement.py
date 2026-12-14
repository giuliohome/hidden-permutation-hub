"""Check 3. The entanglement reading (characteristic zero, complex coefficients).

Normalise T_n to a tripartite pure state

        |T_n> = (n! q^n)^(-1/2)  sum_{pi, Y}  |Y>_K |pi>_S |pi Y>_V .

It is the state obtained from n log q ebits shared by K and V after a coherently controlled
permutation of V's half, the control being a uniform superposition held by S.

Schur-Weyl duality splits it into sectors lam with probability p_lam = d_lam m_lam / q^n, and in
sector lam it is a product of three maximally entangled pairs:
        K-S of dimension d_lam,   S-V of dimension d_lam,   K-V of dimension m_lam.
Hence the reduced state of S has eigenvalues p_lam / d_lam^2 with multiplicity d_lam^2, and

        I(K:S) = I(V:S) = 2 n log q - I(K:V),        I(K:V) = H(p) + 2 E_p[log m_lam].

A. Exact check of the spectrum of the control through its second and third moments, computed by
   brute force from  rho_S(pi, pi') = q^(cycles(pi^-1 pi')) / (n! q^n):
        sum_sigma q^(2 c(sigma))                         = n!   * sum_lam m_lam^2
        sum_{sigma,tau} q^(c(sigma)+c(tau)+c(sigma tau))  = n!^2 * sum_lam m_lam^3 / d_lam
B. Table: data and output keep only O(log n) bits of correlation; each is almost maximally
   correlated with the control. For comparison, the classical leak of a random permutation is
   the type (the letter counts) of the word.
"""
import itertools
import math
from fractions import Fraction

from common import cycle_count, gl_dim, partitions, specht_dim

print("A) moments of the reduced state of the control, brute force against the sector formula")
for q, n in ((2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (3, 4), (3, 5), (5, 4)):
    perms = list(itertools.permutations(range(n)))
    cyc = {p: cycle_count(p) for p in perms}
    lams = list(partitions(n, q))
    d = [specht_dim(l) for l in lams]
    m = [gl_dim(l, q) for l in lams]
    second = sum(q ** (2 * c) for c in cyc.values())
    assert second == math.factorial(n) * sum(x * x for x in m)
    third = 0
    for s in perms:
        for t in perms:
            st = tuple(s[t[i]] for i in range(n))
            third += q ** (cyc[s] + cyc[t] + cyc[st])
    assert Fraction(third, math.factorial(n) ** 2) == sum(Fraction(x ** 3, y) for x, y in zip(m, d))
    print(f"   q={q} n={n}: Tr rho^2 and Tr rho^3 agree with eigenvalues p_lam/d_lam^2 (multiplicity d_lam^2)")
print("   second and third moments: PASS (exact arithmetic)")


def informations(q, n):
    tot = q ** n
    H = Elog_m = 0.0
    for lam in partitions(n, q):
        d, m = specht_dim(lam), gl_dim(lam, q)
        p = d * m / tot
        if p > 0:
            H -= p * math.log2(p)
            Elog_m += p * math.log2(m)
    i_kv = H + 2 * Elog_m
    return 2 * n * math.log2(q) - i_kv, i_kv


def type_entropy(q, n):
    """Entropy of the letter counts of a uniform word: the classical leak of a random permutation."""
    H = 0.0
    for lam in partitions(n, q):
        counts = list(lam) + [0] * (q - len(lam))
        # number of words with this multiset of counts, summed over assignments of counts to letters
        distinct = math.factorial(q)
        for c in set(counts):
            distinct //= math.factorial(counts.count(c))
        words = math.factorial(n)
        for c in counts:
            words //= math.factorial(c)
        p = words / q ** n
        H -= distinct * p * math.log2(p)
    return H


print()
print("B) correlations in bits")
print(f"{'q':>2} {'n':>4} {'I(K:S) = I(V:S)':>16} {'maximum 2 n log2 q':>19} {'I(K:V)':>8} {'classical leak H(type)':>23}")
for q, ns in ((2, (8, 32, 128, 512)), (3, (9, 27, 81))):
    for n in ns:
        i_ks, i_kv = informations(q, n)
        assert 0 < i_kv < 0.25 * n * math.log2(q) + 12
        print(f"{q:>2} {n:>4} {i_ks:>16.2f} {2 * n * math.log2(q):>19.2f} {i_kv:>8.2f} {type_entropy(q, n):>23.2f}")
print("   the control is almost maximally correlated with both ends; the ends share only O(log n) bits")
