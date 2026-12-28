"""Lecture 5. Test the exterior merge and split against the simple root operators."""

import itertools as it
from collections import defaultdict
import sympy as sp
v = sp.Symbol('v')

def coef(A, B):
    if A & B:
        return 0
    return (-v) ** sum((a > b for a in A for b in B))

def split(C, a):
    for A in it.combinations(C, a):
        A = frozenset(A)
        B = C - A
        yield (A, B, coef(A, B) * v ** (-a * len(B)))

def E(A, i, d):
    a = i + 1 if d == 1 else i
    b = i if d == 1 else i + 1
    if a in A and b not in A:
        return A - {a} | {b}

def wt(A, i):
    return (i in A) - (i + 1 in A)

def cop(A, B, i, d):
    X, Y = (E(A, i, d), E(B, i, d))
    if X is not None:
        yield (X, B, 1 if d == 1 else v ** (-wt(B, i)))
    if Y is not None:
        yield (A, Y, v ** wt(A, i) if d == 1 else 1)
sums = 0
for n in range(2, 7):
    sets = [frozenset(C) for k in range(n + 1) for C in it.combinations(range(n), k)]
    for d, i in it.product([1, -1], range(n - 1)):
        for A, B in it.product(sets, repeat=2):
            if len(A) + len(B) > n:
                continue
            tmp = defaultdict(int)
            for X, Y, u in cop(A, B, i, d):
                tmp[X | Y] += u * coef(X, Y)
            if coef(A, B):
                h = E(A | B, i, d)
                if h is not None:
                    tmp[h] -= coef(A, B)
            assert all((sp.expand(r) == 0 for r in tmp.values())), (n, A, B, i, d)
            sums += 1
        for C in sets:
            for a in range(len(C) + 1):
                tmp = defaultdict(int)
                for A, B, t in split(C, a):
                    for X, Y, u in cop(A, B, i, d):
                        tmp[X, Y] += t * u
                h = E(C, i, d)
                if h is not None:
                    for A, B, t in split(h, a):
                        tmp[A, B] -= t
                assert all((sp.expand(r) == 0 for r in tmp.values())), (n, C, i, d, tmp)
                sums += 1
print('fork and split tests passed', sums)
