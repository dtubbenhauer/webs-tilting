"""Lectures 5 and 7. Quantum dimensions and binary tensor words."""

from collections import defaultdict
from itertools import combinations, product
from functools import lru_cache
import sympy as sp
v = sp.Symbol('v')

def eq(a, b):
    assert sp.cancel(a - b) == 0, (a, b)

def quantum(n):
    return sum((v ** (n - 1 - 2 * j) for j in range(n)))

@lru_cache(None)
def qbin(n, j):
    if not 0 <= j <= n:
        return 0
    if j == 0:
        return 1
    return sp.expand(v ** (-j) * qbin(n - 1, j) + v ** (n - j) * qbin(n - 1, j - 1))
for n in range(0, 12):
    for j in range(n + 1):
        eq(qbin(n, j), sum((v ** sum((2 * i + 1 - n for i in J)) for J in combinations(range(n), j))))
print('quantum dim, subsets ok')
for n in range(1, 8):
    for w in product([1, -1], repeat=n):
        for isF in [True, False]:
            C = {w: sp.Integer(1)}
            for d in range(1, w.count(1 if isF else -1) + 1):
                z = defaultdict(int)
                for u, c in C.items():
                    for j, b in enumerate(u):
                        if b == (1 if isF else -1):
                            z[u[:j] + (-b,) + u[j + 1:]] += v ** (-sum(u[j + 1:]) if isF else sum(u[:j])) * c
                X = {}
                for J in combinations([j for j, b in enumerate(w) if b == (1 if isF else -1)], d):
                    X[tuple((-b if i in J else b for i, b in enumerate(w)))] = v ** (d * (d - 1) // 2 + sum((-sum(w[j + 1:]) if isF else sum(w[:j]) for j in J)))
                assert z.keys() == X.keys()
                for t, m in z.items():
                    eq(m, X[t] * quantum(d))
                C = X
print('tensor powers n<=7 ok')
