"""Lectures 2–6. Symmetric Lucas rule, root determinants and idempotent lifting."""

import itertools as it
import math
import sympy as sp
from functools import lru_cache
v, x, a = sp.symbols('v x a')

def qint(i):
    return sum((v ** (i - 1 - 2 * j) for j in range(i))) if i > 0 else -qint(-i) if i < 0 else 0

def eq(a, b):
    assert sp.cancel(a - b) == 0, (a, b)
eq(qint(4) * qint(3) / qint(2), v ** (-4) + v ** (-2) + 2 + v ** 2 + v ** 4)
eq(qint(2) ** 2 - 1, qint(3))
eq((3 * a * a - 2 * a ** 3) ** 2 - (3 * a * a - 2 * a ** 3), (a * a - a) ** 2 * (4 * (a * a - a) - 3))
eq(qint(4) * qint(3) / qint(2), qint(3) * (v ** 2 + v ** (-2)))
print('small binomials, A2 and Hensel ok', flush=True)

def Dynkin(n, typ):
    d = x * sp.eye(n)
    for i in range(n - 2 if typ != 'A' else n - 1):
        d[i, i + 1] = d[i + 1, i] = 1
    if typ != 'A':
        k = 1 if typ == 'D' else 2
        d[k, n - 1] = d[n - 1, k] = 1
    return d
for typ, lo, hi in [('A', 1, 10), ('D', 4, 12), ('E', 6, 8)]:
    for n in range(lo, hi + 1):
        d = Dynkin(n, typ)
        val = d.det(method='berkowitz').expand().subs(x, v + 1 / v)
        if typ == 'A':
            eq(val, qint(n + 1))
        elif typ == 'D':
            eq(val, (v + 1 / v) * (v ** (n - 1) + v ** (1 - n)))
            if n % 2 == 0:
                eq(abs(d.subs(x, 1).minor_submatrix(0, n - 2).det()), 1)
                eq(d.minor_submatrix(0, n - 2).det(method='berkowitz').expand() ** 2, x * x)
                assert d.subs(x, 0).rank() == n - 2
        else:
            eq(val, qint(2) * qint(n) - qint(3) * qint(n - 3))
            if n == 8:
                eq(val * v ** 8, sp.cyclotomic_poly(60, v))
                eq(val * v ** 8 * (v ** 6 + 1) * (v ** 10 + 1), (v ** 30 + 1) * (v ** 2 + 1))
C = sp.Matrix([[-x, x], [x, 2 * x - x ** 3]])
eq(C.det(), Dynkin(4, 'D').det())
print('paths A1-10, trees D4-12, E6-8, D4, phi60, cofactors ok', flush=True)
for n in range(-9, 10):
    for t in range(0, 7):
        eq(sum((qint(n - 2 * j) for j in range(t))), qint(t) * qint(n - t + 1))
for a, c, t in it.product(range(7), range(-8, 9), range(7)):
    if t <= a + 1:
        eq(qint(a - t + 1) * qint(c - t + 1) + qint(c + a - t + 2) * qint(t), qint(a + 1) * qint(c + 1))
print('commutators, induction identities ok', flush=True)
lucas = 0
for p in [2, 3, 5, 7, 11, 13, 17, 19]:
    for q in range(1, p):
        z = q * q % p
        ell = p if z == 1 else next((i for i in range(1, p) if pow(z, i, p) == 1))

        @lru_cache(None)
        def qbin(n, r):
            if r == 0:
                return 1
            if n < r or r < 0:
                return 0
            return (pow(q, -r, p) * qbin(n - 1, r) + pow(q, n - r, p) * qbin(n - 1, r - 1)) % p
        for n in range(65):
            for r in range(n + 1):
                A, a0 = divmod(n, ell)
                B, b0 = divmod(r, ell)
                assert qbin(n, r) == pow(q, b0 * (a0 - b0) - r * (n - r), p) * qbin(a0, b0) * math.comb(A, B) % p
                lucas += 1
        if (p, q) == (7, 2):
            assert [n for n in range(26) if all((qbin(n, j) != 0 for j in range(n + 1)))] == [0, 1, 2, 5, 8, 11, 14, 17, 20]
            assert [sum((qbin(n, j) != 0 for j in range(n + 1))) for n in [19, 20, 21]] == [14, 21, 2]
            assert [j for j in range(26) if qbin(25, j) != 0] == [0, 1, 3, 4, 21, 22, 24, 25]
            assert qbin(24, 3) * qbin(25, 1) % p
print('Lucas and F7 examples ok', lucas, flush=True)
