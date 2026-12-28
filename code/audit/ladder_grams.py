"""Lectures 11–13. Enumerate paths, reconstruct the 34 columns and compute the Gram reductions."""

from itertools import combinations, permutations, product
from collections import defaultdict, Counter
from functools import lru_cache
import sympy as sp
from math import comb
d = sp.Symbol('d')
v = sp.Symbol('v')
t = d * d
g = t - 1
h = t - 2
f = t * t - 3 * t + 1
b = lambda seq: sum((comb(n, 2) for n in seq))

def inv(I, J):
    return sum((i > j for i in I for j in J))

def cols(r):
    return tuple((sum((i >= u for i in r)) for u in range(1, max(r) + 1)))

def paths(w, R, steps=(), legs=()):
    if not w:
        yield (R, steps, legs)
        return
    for S in combinations(range(len(R)), w[0]):
        new = tuple((i + (j in S) for j, i in enumerate(R)))
        if list(new) != sorted(new, reverse=True):
            continue
        num = Counter((R[j] for j in S))
        working = list(cols(R)) + [len(S)]
        ops = []

        def add(code, idx, a, b):
            if code == 's':
                assert working[idx] == a + b
                working[idx:idx + 1] = [a, b]
            elif code == 'm':
                assert working[idx:idx + 2] == [a, b]
                working[idx:idx + 2] = [a + b]
            else:
                assert working[idx:idx + 2] == [a, b]
                working[idx:idx + 2] = [b, a]
            ops.append((code, idx, a, b))
        l = len(working) - 1
        for idx, k in enumerate(sorted(num)[:-1]):
            add('s', l + idx, num[k], working[l + idx] - num[k])
        for k in sorted(num):
            if k == l:
                continue
            for j in range(l - 1, k, -1):
                add('x', j, working[j], num[k])
            add('m', k, working[k], num[k])
        assert tuple(working) == cols(new)
        yield from paths(w[1:], new, steps + (tuple((i + 1 for i in S)),), legs + tuple(ops))

def P(w):
    return list(paths(w, (0, 0, 0, 0)))

def inter(w):
    z = defaultdict(list)
    for r, ss, o in P(w):
        z[r].append((ss, o))
    return z

def tests(w):
    return (sum((len(p) ** 2 for p in inter(w).values())), sum((2 * len(p) * sum((1 for ss, o in p for op, *_ in o if op == 'x')) for p in inter(w).values())), sum(((b(w) - b(cols(r))) * len(p) ** 2 for r, p in inter(w).items())))
for word in [(1, 1, 1), (2, 2, 2), (2, 1, 2, 1)]:
    print(word, tests(word))

def row(L, R, flip=False):
    target = tuple((tuple(range(1, m + 1)) for m in cols(R)))
    D = {(target, 0): 1}
    for op, i, a, b0 in reversed(L):
        B = defaultdict(int)
        for (S, e), mult in D.items():
            if op == 's':
                I, J = S[i:i + 2]
                if set(I) & set(J):
                    continue
                aij = inv(I, J)
                B[S[:i] + (tuple(sorted(I + J)),) + S[i + 2:], e + aij - len(I) * len(J)] += mult * (-1) ** aij
            elif op == 'x' and flip:
                B[S[:i] + (S[i + 1], S[i]) + S[i + 2:], e] += mult * (-1) ** (a * b0)
            else:
                if op == 'm':
                    T = S[i]
                    shift = 0
                    sg = 1
                    skip = 1
                else:
                    I, J = S[i:i + 2]
                    if set(I) & set(J):
                        continue
                    T = tuple(sorted(I + J))
                    shift = inv(I, J) - len(I) * len(J)
                    sg = (-1) ** inv(I, J)
                    skip = 2
                for U in combinations(T, a):
                    V = tuple((j for j in T if j not in U))
                    B[S[:i] + (U, V) + S[i + skip:], e + shift + inv(U, V)] += mult * sg * (-1) ** inv(U, V)
        D = B
    out = defaultdict(int)
    for (s, e), k in D.items():
        out[s] += k * v ** e
    return out

def matrix(w, R, flip=False):
    data = inter(w)[R]
    A = [row(o, R, flip) for ss, o in data]
    W = sorted(set.union(*(set(r) for r in A)))
    M = sp.Matrix([[r[w] for w in W] for r in A])
    G = v ** (b(w) - b(cols(R))) * M * M.T
    return (G.applyfunc(sp.expand), M, W, sp.Matrix([[r[s] for s, o in data] for r in A]))
R0 = (2, 2, 1, 1)
w0 = (2, 1, 2, 1)
G, M, W, T = matrix(w0, R0)
print('M', M.shape, 'T', T)
print('merged switches', G.subs(v, 1), 'signed flips', matrix(w0, R0, True)[0].subs(v, 1))
z = -v
a = 1 + z ** 2
beta = 2 + z ** 2
L = [((1, 0, 0, 0), [0, 1, 1, 2]), ((a, 1, 0, 0), [0, 1]), ((a, 0, 1, 0), [0, 1]), ((z * beta, z, z, -1), [0, 1, 1, 2]), ((1, 1, 0, 0), [1, 2, 3, 4]), ((1, 0, 1, 0), [1, 2, 2, 3]), ((2 * z, z, z, -1), [1, 2]), ((z, 0, z, -1), [2, 2, 3, 3]), ((z, z, 0, -1), [2, 3, 3, 4]), ((a, 1, z ** 2, -z), [2, 3]), ((0, 0, 0, -1), [4, 5])]
expected = Counter([tuple((sp.expand(m * z ** i) for m in tvec)) for tvec, powers in L for i in powers])
actual = Counter([tuple((sp.expand(m) for m in tvec)) for tvec in M.T.tolist()])
assert expected == actual
print('34 columns agree')

def valid(G, hm):
    return (G - hm.subs(d, v + v ** (-1))).applyfunc(sp.expand) == sp.zeros(G.rows)
Q = d * sp.Matrix([[3 * t * t - t, t * t, t * t, d * (2 * t - 1)], [t * t, g * g, t, d * g], [t * t, t, g * g, d * g], [d * (2 * t - 1), d * g, d * g, g * g]])
assert valid(G, Q)
Q0 = Q.applyfunc(lambda n: sp.cancel(n / d))
Q0[1, :] = Q0[1, :] - (t - 2) * Q0[2, :]
assert sp.expand(Q0[1, 1]) == 1
Q1 = (Q0 - Q0[:, 1] * Q0[1, :]).extract([0, 2, 3], [0, 2, 3]).applyfunc(lambda n: sp.cancel(n / f))
assert Q1 == sp.Matrix([[t * g * (t + 1), t * t * g, d * (t * t - t - 1)], [t * t, t * t - t + 1, d * g], [d * (t * t - t - 1), d * g * g, g * g]]).applyfunc(sp.expand)
Q2 = Q1 * sp.Matrix([[-t, -1, 0], [t + 1, 1, 0], [0, 0, 1]])
assert sp.expand(Q2[1, 0]) == 1
Q3 = (Q2 - Q2[:, 0] * Q2[1, :]).extract([0, 2], [1, 2]).applyfunc(sp.expand)
assert Q3 == sp.Matrix([[-t * g, d * (t * t - t - 1)], [d, -g]]).applyfunc(sp.expand)
print('diag check', Q3, sp.factor(Q3.det()))
L = [(4, 2, 0, 0), (4, 1, 1, 0), (3, 3, 0, 0), (3, 2, 1, 0), (3, 1, 1, 1), (2, 2, 2, 0), (2, 2, 1, 1)]

def md(*r):
    return sp.Matrix(r)
Z = {k: md([x]) for k, x in zip([12, 13, 26, 35, 36, 45, 46, 57, 67], [d, d, d * g, d * g, d * g, g, g, d, d])}
Z.update({16: g * md([g, d], [d, t]), 24: md([d, 1], [1, d]), 34: md([d, 1], [1, d]), 47: d * md([g, d], [d, g]), 14: md([t, d, d, 1], [d, g, 1, d], [d, 1, t, d], [1, d, d, t]), 15: g * md([t, d, 0], [d, 2 * t - 1, g], [0, g, h]), 25: md([d * g, g, 0], [g, d * g, g], [0, g, d * h]), 27: md([t * g, d ** 3, t], [d ** 3, t * g, d * g], [t, d * g, t * h]), 37: md([g * h, d ** 3, 1], [d ** 3, d ** 6, d * g ** 2], [1, d * g ** 2, g * h]), 17: Q})
B = sp.zeros(7)
for i, RR in enumerate(L):
    for j, SS in enumerate(L):
        w = cols(RR)
        ij = 10 * (i + 1) + j + 1
        if SS in inter(w):
            G, M, W, T = matrix(w, SS)
            B[i, j] = G.rows
            if i != j and ij != 17:
                assert valid(G, Z[ij]), (ij, G, Z[ij])
                print(ij, sp.factor(Z[ij].det()))
print(B)
for l, poly in [(2, d), (3, g), (4, h), (5, f), (6, t - 3)]:
    R = sp.eye(7)
    for ij, H in Z.items():
        i, j = divmod(ij, 10)
        r = 0
        for n in range(H.rows, 0, -1):
            if any((sp.rem(H.extract(a, b).det(), poly, d) != 0 for a in combinations(range(H.rows), n) for b in combinations(range(H.rows), n))):
                r = n
                break
        R[i - 1, j - 1] = r
    print('ell', l, [(10 * i + j + 11, R[i, j]) for i in range(7) for j in range(7) if B[i, j] != R[i, j]], R.inv() * B)
    if l == 2:
        R[2, 6] -= 1
        print('char3', R.inv() * B)

@lru_cache(None)
def quant(n):
    if n < 2:
        return sp.Integer(n)
    return sp.expand(d * quant(n - 1) - quant(n - 2))

def pathnorm(path):
    r = [0, 0, 0, 0, 0]
    z = sp.Integer(1)
    for S in path:
        for j in S:
            for i in range(1, j):
                if i not in S:
                    n = r[i] - r[j] + j - i
                    assert n > 1
                    z *= quant(n) / quant(n - 1)
        for j in S:
            r[j] += 1
    return sp.cancel(z)
for (seq, ops), pred in zip(inter(w0)[R0], [d ** 3 * h * f / g ** 2, d * f, d * f, d * g ** 2]):
    assert sp.cancel(pathnorm(seq) - pred) == 0
print('matches all four norms')
n = 0
for w in [cols(r) for r in L] + [w0, (1, 1, 1)]:
    for r, paths_ in inter(w).items():
        G, M, W, T = matrix(w, r)
        val = sp.cancel(sp.prod((pathnorm(seq) for seq, ops in paths_)))
        diff = sp.cancel(val.subs(d, v + 1 / v) - G.det(method='berkowitz'))
        assert diff == 0, (w, r, diff)
        n += 1
print('matches determinant products for', n, 'blocks')
