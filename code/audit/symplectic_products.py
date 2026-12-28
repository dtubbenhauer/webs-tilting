"""Lecture 15. Compare the product formula with matrices on active sites."""

from functools import lru_cache
from itertools import combinations
import numpy as np
from math import comb

def tests(p, v):

    @lru_cache(None)
    def C(n, k):
        return 0 if k < 0 or n < k else 1 if k in (0, n) else (pow(v, k, p) * C(n - 1, k) + pow(v, k - n, p) * C(n - 1, k - 1)) % p
    ct = 0
    for M in range(8):
        sites = set(range(M))

        @lru_cache(None)
        def mk(i):
            return [set(z) for z in combinations(range(M), i)]

        @lru_cache(None)
        def op(o, i):
            r = abs(o - i)
            A = np.zeros((comb(M, o), comb(M, i)), dtype='int64')
            for k, I in enumerate(mk(i)):
                W = [1 if j in I else -1 for j in range(M)]
                for l, O in enumerate(mk(o)):
                    if len(O ^ I) != r:
                        continue
                    a = r * (r - 1) // 2 + sum((sum(W[j + 1:]) if o > i else -sum(W[:j]) for j in O ^ I))
                    s = sum((sum(W[:j]) for j in O ^ I))
                    A[l, k] = (-1 if s % 2 else 1) * pow(v, a, p) % p
            return A

        @lru_cache(None)
        def D(a, b, j):
            return op(b, j) @ op(j, a) % p if j >= 0 else np.zeros((comb(M, b), comb(M, a)), dtype='int64')
        for a in range(M // 2 + 1):
            for b in range(M // 2 + 1):
                for c in range(M // 2 + 1):
                    for j in range(min(a, b) + 1):
                        for k in range(min(b, c) + 1):
                            s, r, w, u = (a - j, b - j, b - k, c - k)
                            A = D(b, c, k) @ D(a, b, j)
                            B = sum((C(M - j - k, t) * C(u + r - t, u) * C(w + s - t, s) * D(a, c, j + k - b + t) for t in range(min(w, r) + 1)))
                            ct += 1
                            assert not ((A - B) % p).any(), (p, v, M, a, b, c, j, k)
    print(p, v, ct)
for p, q in [(2, 1), (3, 1), (7, 2), (5, 2), (17, 3), (1009, 26)]:
    tests(p, q)
