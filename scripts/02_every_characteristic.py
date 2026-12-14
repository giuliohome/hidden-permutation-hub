"""Check 2. The hub survives in positive characteristic.

Over a field of characteristic p the group algebra of S_n is not semisimple and T_n is no longer
a direct sum of matrix multiplication tensors. Two published theorems replace Schur-Weyl:

 * Alman-Li-Pratt (2026): the edge support functionals are spectral points over every field,
   and their value is the best matrix multiplication tensor one can restrict to.
 * Coulembier-Ostrik-Tubbenhauer (2023): the number b_n of indecomposable summands of the n-th
   tensor power of a representation V grows like (dim V)^n; for the natural module of GL_q,
   b_n is the sum of the dimensions of the simple S_n-modules D_lam with at most q rows.

T_n restricts to <d, d, 1> for every such simple module of dimension d, so the edge spectral
points are at least d^(d(S,K)+d(S,V)), and the largest d is q^(n - o(n)).

This script makes the binary case in characteristic 2 explicit:
 A. dimensions of the simple modules D^(n-k,k), computed directly (James: the Specht module is
    an intersection of kernels; the simple module is its quotient by the radical of its form);
 B. the same numbers as multiplicities of the indecomposable SL_2 tilting modules T(r) in the
    tensor power, which lets n go to the thousands;
 C. b_n^(1/n) -> 2 and (max dim D)^(1/n) -> 2;
 D. an observation: the constituents attached to T(2^k - 1) grow at rate 2 cos(pi / 2^(k+1)).
"""
import itertools
import math


def nullspace_gf2(rows, ncols):
    pivots = {}
    for r in rows:
        for c, pr in pivots.items():
            if (r >> c) & 1:
                r ^= pr
        if r:
            c = r.bit_length() - 1
            for c2 in list(pivots):
                if (pivots[c2] >> c) & 1:
                    pivots[c2] ^= r
            pivots[c] = r
    basis = []
    for f in range(ncols):
        if f in pivots:
            continue
        v = 1 << f
        for c, pr in pivots.items():
            if (pr >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return basis


def rank_gf2(rows):
    pivots = {}
    rank = 0
    for r in rows:
        while r:
            c = r.bit_length() - 1
            if c in pivots:
                r ^= pivots[c]
            else:
                pivots[c] = r
                rank += 1
                break
    return rank


def simple_dim_char2(n, k):
    """dim of D^(n-k,k) over F_2 for k < n/2."""
    subsets = list(itertools.combinations(range(n), k))
    col = {s: i for i, s in enumerate(subsets)}
    rows = []
    for i in range(k):
        acc = {}
        for s in subsets:
            bit = 1 << col[s]
            for sub in itertools.combinations(s, i):
                acc[sub] = acc.get(sub, 0) | bit
        rows.extend(acc.values())
    basis = nullspace_gf2(rows, len(subsets))
    assert len(basis) == math.comb(n, k) - (math.comb(n, k - 1) if k else 0)  # Specht dimension
    gram = []
    for a in basis:
        g = 0
        for j, b in enumerate(basis):
            if bin(a & b).count("1") & 1:
                g |= 1 << j
        gram.append(g)
    return rank_gf2(gram)


def tilting_character(m, cache={}):
    """Character of the SL_2 tilting module T(m) in characteristic 2, as {weight: multiplicity}."""
    if m in cache:
        return cache[m]
    if m == 0:
        res = {0: 1}
    elif m == 1:
        res = {1: 1, -1: 1}
    elif m == 2:
        res = {2: 1, 0: 2, -2: 1}
    else:
        b = 0 if m % 2 else 1                 # m = 2a + 1 + b: T(m) = T(1+b) (x) Frobenius twist of T(a)
        a = (m - 1 - b) // 2
        res = {}
        for w1, c1 in tilting_character(1 + b).items():
            for w2, c2 in tilting_character(a).items():
                res[w1 + 2 * w2] = res.get(w1 + 2 * w2, 0) + c1 * c2
    cache[m] = res
    return res


def tilting_multiplicities(n):
    coeff = {n - 2 * j: math.comb(n, j) for j in range(n + 1)}
    mult = {}
    for r in range(n, -1, -2):
        m = coeff.get(r, 0)
        mult[r] = m
        if m:
            for w, c in tilting_character(r).items():
                coeff[w] -= m * c
    assert all(v == 0 for v in coeff.values())
    return mult


NMAX = 13
print(f"A-B) simple modules computed directly agree with tilting multiplicities, n <= {NMAX}")
for n in range(3, NMAX + 1):
    mult = tilting_multiplicities(n)
    for k in range(0, (n - 1) // 2 + 1):
        d = simple_dim_char2(n, k)
        assert d == mult[n - 2 * k], (n, k, d, mult[n - 2 * k])
        if k == 1:
            assert d == (n - 1 if n % 2 else n - 2)      # classical value
print("   every dimension agrees: PASS")

print()
print("C) growth in characteristic 2 (binary alphabet)")
print(f"{'n':>6} {'b_n^(1/n)':>10} {'(max dim D)^(1/n)':>18} {'best r = n - 2k':>16}")
for n in (16, 64, 256, 1024, 4096):
    mult = tilting_multiplicities(n)
    b_n = sum(mult.values())
    r_best = max((r for r in mult if r > 0), key=lambda r: mult[r])
    print(f"{n:>6} {2 ** (math.log2(b_n) / n):>10.4f} {2 ** (math.log2(mult[r_best]) / n):>18.4f} {r_best:>16}")
print("   both tend to 2 = dim V: the largest simple constituent has dimension 2^(n - o(n))")

print()
print("D) growth rate of the constituents attached to T(2^k - 1)")
n = 4001
m_lo, m_hi = tilting_multiplicities(n), tilting_multiplicities(n + 2)
for k in (1, 2, 3, 4):
    r = 2 ** k - 1
    rate = math.sqrt(m_hi[r] / m_lo[r])
    target = 2 * math.cos(math.pi / 2 ** (k + 1))
    assert abs(rate - target) < 2e-3, (k, rate, target)
    print(f"   r = {r:>2}: observed rate {rate:.4f}   2 cos(pi / {2 ** (k + 1)}) = {target:.4f}")
print("   observed rates match 2 cos(pi / 2^(k+1)) to three decimals: PASS")
