"""Lecture 10. Compute the Schur expansion and the two inverse crossings on subsets of a five-element set."""

"""Independent sparse integral Laurent arithmetic on subsets, read bottom-up."""
from collections import Counter
from itertools import combinations
from functools import cache

def inv(I, J):
    return sum((i > j for i in I for j in J))

@cache
def merge(I, J):
    if set(I) & set(J):
        return ()
    n = inv(I, J)
    return ((tuple(sorted(I + J)), n, (-1) ** n),)

@cache
def split(I, k):
    forJ = []
    for J in combinations(I, k):
        K = tuple((x for x in I if x not in J))
        u = inv(J, K)
        forJ.append((J, K, u - len(J) * len(K), (-1) ** u))
    return tuple(forJ)

def trim(d):
    return tuple(((*k, a) for k, a in d.items() if a))

@cache
def C(A, B, sign):
    a, b = (len(A), len(B))
    z = Counter()
    for t in range(min(a, b) + 1):
        for S, T, r, u in split(A, t):
            for M, q, w in merge(T, B):
                for Y, Z, s, v in split(M, b - t):
                    for X, o, h in merge(S, Y):
                        z[X, Z, r + q + s + o + sign * t] += u * w * v * h * (-1) ** t
    return trim(z)

def sch(A, B, c):
    a, b = (len(A), len(B))
    d = a + b - c
    z = Counter()
    for i in range(min(a, c) + 1):
        j = i + d - a
        if not 0 <= j <= min(b, d):
            continue
        for S, T, r, u in split(A, i):
            for U, V, s, v in split(B, b - j):
                for Y, Z, f, g in C(T, U, -1):
                    for X, o, h in merge(S, Y):
                        for W, p, w in merge(Z, V):
                            z[X, W, r + s + o + p + f - i * j] += h * w * g * u * v
    for M, q, w in merge(A, B):
        for X, Y, r, u in split(M, c):
            z[X, Y, q + r] -= w * u
    assert not trim(z), (A, B, c, trim(z))

def inverse(A, B):
    z = Counter()
    for U, V, r, u in C(A, B, -1):
        for X, Y, q, w in C(U, V, 1):
            z[X, Y, r + q] += u * w
    assert trim(z) == ((A, B, 0, 1),)
n = 5
P = [A for i in range(1, n + 1) for A in combinations(range(n), i)]
m = h = 0
for A in P:
    for B in P:
        inverse(A, B)
        for c in range(1, len(A) + len(B)):
            sch(A, B, c)
            m += 1
            h += c <= n and len(A) + len(B) - c <= n
print('inverse:', len(P) ** 2, 'Schur:', m, 'output labels <=5:', h)
