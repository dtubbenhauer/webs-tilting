"""Lectures 10–11. Compare cabled crossings with divided powers, and test the signed transpose."""

from itertools import combinations, product
from collections import defaultdict
from functools import lru_cache
import sympy as sp
v = sp.Symbol('v')
N = 4

def inv(I, J):
    return sum((i > j for i in I for j in J))

def norm(D):
    return {k: sp.expand(m) for k, m in D.items() if sp.expand(m) != 0}

def merge(I, J):
    return (tuple(sorted(I + J)), 0 if set(I) & set(J) else (-v) ** inv(I, J))

def split(X, a):
    for I in combinations(X, a):
        J = tuple((x for x in X if x not in I))
        yield (I, J, (-v) ** inv(I, J) * v ** (-len(I) * len(J)))

@lru_cache(None)
def cross(I, J, sign=-1):
    a, b = (len(I), len(J))
    M = {I + J: 1}
    for j in range(b):
        for i in reversed(range(j, j + a)):
            T = defaultdict(int)
            for s, z in M.items():
                u, w = s[i:i + 2]
                if u == w:
                    T[s] += v ** sign * z
                else:
                    T[s[:i] + (w, u) + s[i + 2:]] += z
                    if (sign == 1) == (u < w):
                        T[s] += (v ** sign - v ** (-sign)) * z
            M = T
    D = defaultdict(int)
    for s, z in M.items():
        X, Y = (s[:b], s[b:])
        if len(set(X)) < b or len(set(Y)) < a:
            continue
        D[tuple(sorted(X)), tuple(sorted(Y))] += (-1) ** (a * b) * z * (-v) ** sum((x > y for pair in (X, Y) for j, x in enumerate(pair) for y in pair[j + 1:]))
    return norm(D)

def rung(I, J, sign):
    a, b = (len(I), len(J))
    D = defaultdict(int)
    for t in range(min(a, b) + 1):
        for L, M, y in split(I, t):
            R, z = merge(M, J)
            if z == 0:
                continue
            for U, V, w in split(R, b - t):
                T, g = merge(L, U)
                D[T, V] += (-v) ** (sign * t) * y * z * w * g
    return norm(D)

def schur(I, J, c):
    a, b = (len(I), len(J))
    d = a + b - c
    X, m = merge(I, J)
    D = defaultdict(int)
    for i in range(min(a, c) + 1):
        j = d - a + i
        if j < 0 or j > min(b, d):
            continue
        for S, U, y in split(I, i):
            for V, T, z in split(J, b - j):
                for (V1, U1), w in cross(U, V).items():
                    L, x = merge(S, V1)
                    R, h = merge(U1, T)
                    D[L, R] += v ** (-i * j) * y * z * w * x * h
    LHS = {} if m == 0 else {(A, B): w * m for A, B, w in split(X, c)}
    return norm(D) == norm(LHS)
choices = [t for i in range(N + 1) for t in combinations(range(N), i)]
count = 0
for I, J in product(choices, repeat=2):
    for sign in [-1, 1]:
        assert cross(I, J, sign) == rung(I, J, sign)
    for c in range(1, len(I) + len(J)):
        assert schur(I, J, c)
        count += 1
print('checked', len(choices) ** 2 * 2, 'signed crossings', count, 'Schur relations')

def sharp(A):
    n = len(A)
    r = len(A[0])
    p = tuple((sum(row) for row in A))
    si = sum((sum((A[i][j] * A[ii][jj] for ii in range(i) for jj in range(j + 1, r))) for i in range(n) for j in range(r))) + sum((k * (k - 1) // 2 for k in p))
    return (tuple((tuple(row) for row in zip(*A[::-1]))), (-1) ** si)

def legal(A, op, index):
    n = len(A)
    r = len(A[0])
    R = {}

    def emit(i, j, ii, jj, sgn, exponent):
        B = [list(row) for row in A]
        B[i][j] = 0
        B[ii][jj] = 1
        R[tuple((tuple(row) for row in B))] = (sgn, exponent)
    if op in 'ef':
        i = index
        for j in range(r):
            if op == 'e' and A[i + 1][j] and (not A[i][j]):
                emit(i + 1, j, i, j, 1, sum(A[i][:j]) - sum(A[i + 1][:j]))
            if op == 'f' and A[i][j] and (not A[i + 1][j]):
                emit(i, j, i + 1, j, 1, sum(A[i + 1][j + 1:]) - sum(A[i][j + 1:]))
    if op in 'EF':
        j = index
        X = tuple((i for i in range(n) if A[i][j]))
        Y = tuple((i for i in range(n) if A[i][j + 1]))
        for i in range(n):
            if op == 'E' and i in Y and (i not in X):
                x = inv(X, (i,)) + inv((i,), Y)
                emit(i, j + 1, i, j, (-1) ** x, x + 1 - len(Y))
            if op == 'F' and i in X and (i not in Y):
                x = inv(X, (i,)) + inv((i,), Y)
                emit(i, j, i, j + 1, (-1) ** x, x + 1 - len(X))
    return R
n = 3
r = 4
tested = 0
for u in product([0, 1], repeat=n * r):
    A = tuple((tuple(u[r * i:r * i + r]) for i in range(n)))
    M, s = sharp(A)
    for a, b in [('e', 'F'), ('f', 'E'), ('E', 'e'), ('F', 'f')]:
        for j in range((n if a.islower() else r) - 1):
            X = {sharp(B)[0]: (q * sharp(B)[1], k) for B, (q, k) in legal(A, a, j).items()}
            Y = {B: (q * s, k) for B, (q, k) in legal(M, b, n - 2 - j if a.islower() else j).items()}
            assert X == Y, (A, a, j, X, Y)
            tested += 1
print('checked', tested, 'generator action columns for the signed transpose')
