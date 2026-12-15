"""Shared helpers (pure Python 3, exact arithmetic, no dependencies)."""
import math

if not __debug__:
    raise SystemExit("These checks rely on assert statements; run Python without -O.")


def partitions(n, max_rows, max_part=None):
    """Partitions of n with at most max_rows rows, as weakly decreasing tuples."""
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    if max_rows == 0:
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, max_rows - 1, first):
            yield (first,) + rest


def specht_dim(lam):
    """Dimension of the Specht module (hook length formula)."""
    n = sum(lam)
    conj = [sum(1 for r in lam if r > c) for c in range(lam[0])] if lam else []
    hooks = 1
    for i, row in enumerate(lam):
        for j in range(row):
            hooks *= (row - j - 1) + (conj[j] - i - 1) + 1
    return math.factorial(n) // hooks


def gl_dim(lam, q):
    """Dimension of the irreducible GL_q module of highest weight lam (Weyl dimension formula)."""
    lam = list(lam) + [0] * (q - len(lam))
    num = den = 1
    for i in range(q):
        for j in range(i + 1, q):
            num *= lam[i] - lam[j] + j - i
            den *= j - i
    return num // den


def rank_mod_p(rows, p):
    """Rank over F_p of a list of sparse rows given as dicts {column: value}."""
    pivots = {}
    rank = 0
    for row in rows:
        row = dict(row)
        while row:
            c = min(row)
            if c not in pivots:
                inv = pow(row[c], -1, p)
                pivots[c] = {k: (v * inv) % p for k, v in row.items()}
                rank += 1
                break
            f = row[c]
            for k, v in pivots[c].items():
                nv = (row.get(k, 0) - f * v) % p
                if nv:
                    row[k] = nv
                else:
                    row.pop(k, None)
    return rank


def cycle_count(perm):
    seen = [False] * len(perm)
    c = 0
    for i in range(len(perm)):
        if not seen[i]:
            c += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
    return c
