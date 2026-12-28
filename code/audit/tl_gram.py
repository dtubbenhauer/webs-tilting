"""Lectures 8–9. Stack half diagrams, interpolate Gram determinants, and compare ranks to the digit rule."""

from functools import cache
from itertools import product
from collections import Counter
from sympy import Matrix
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'verification'))
from check_rank_one import support, carry, digits

@cache
def paths(n, r):
    if min(n, r) < 0 or r > n:
        return []
    if n == 0:
        return [()]
    return [h + (1,) for h in paths(n - 1, r - 1)] + [h + (-1,) for h in paths(n - 1, r + 1)]

def half(h):
    cups = []
    st = []
    for i, b in enumerate(h):
        if b == 1:
            st.append(i)
        else:
            cups.append((st.pop(), i))
    return (st, cups)

def gram(h1, h2):
    a, U = h1
    b, V = h2
    n = len(a) + 2 * len(U)
    z = list(range(n))

    def f(i):
        while z[i] != i:
            i = z[i]
        return i
    c = 0
    for i, j in U + V:
        i, j = (f(i), f(j))
        if i == j:
            c += 1
        else:
            z[i] = j
    return c if [f(i) for i in a] == [f(j) for j in b] else -1

def rank(g, p):
    n = len(g)
    r = 0
    for col in zip(*g):
        v = list(col)
        for i in range(n):
            if not v[i] % p:
                continue
            if i in base:
                v = [(x - v[i] * b) % p for x, b in zip(v, base[i])]
            else:
                base[i] = [x * pow(v[i], -1, p) % p for x in v]
                r += 1
                break
    return r

def digit_rule(m, p, h):
    D = digits(m, p, h)
    d = h
    result = [m + 1]
    for j, (i, a) in enumerate(D):
        if a > 1:
            result.append(m - 2 * i + 1)
        if a == 1 and j < len(D) - 1:
            result.extend([m - 2 * i + 1] * 2)
        if a != d - 1:
            break
        d = p
    return sorted(result)

def determinant(hs, delta):
    f = [1, -delta]
    for i in range(10):
        f.append(-delta * f[-1] - f[-2])
    A = B = 1
    for path in hs:
        j = 0
        for s in path:
            if s < 0:
                A *= -f[j]
                B *= f[j - 1]
            j += s
    return divmod(A, B)
C = F = Y = 0
for n in range(11):
    for r in range(n % 2, n + 1, 2):
        hs = paths(n, r)
        mats = [half(h) for h in hs]
        g = [[gram(u, v) for u in mats] for v in mats]
        if n <= 8:
            import math
            degree = len(hs) * ((n - r) // 2)
            for d in range(2, 3 + degree):
                m = [[0 if i < 0 else d ** i for i in row] for row in g]
                assert determinant(hs, d) == (Matrix(m).det(method='domain-ge'), 0)
                F += 1
            Y += 1
        for p in [2, 3, 5, 7, 11, 13, 17]:
            for q in range(1, p):
                h = next((i for i in range(1, p + 1) if (q ** (2 * i) - 1) % p == 0)) if q not in [1, p - 1] else p
                d = (-q - pow(q, -1, p)) % p
                G = [[0 if i < 0 else pow(d, i, p) for i in row] for row in g]
                T = Counter({1: 1})
                for j in range(n):
                    W = Counter()
                    for m, k in T.items():
                        for x in digit_rule(m, p, h):
                            W[x] += k
                    T = W
                base = {}
                assert rank(G, p) == T[r + 1], (n, r, p, q)
                C += 1
print('Grams by interpolation', Y, 'points', F, 'finite ranks', C)
from math import inf
L = 0
for p, h in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 4), (7, 3), (7, 7), (inf, 2), (inf, 3), (7, inf), (inf, inf)]:
    for m in range(1, 2049):
        assert sorted(carry(m, p, h)) == digit_rule(m, p, h)
        L += 1
print('digit comparison', L)
