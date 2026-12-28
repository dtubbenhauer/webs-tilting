"""Lecture 17. Reconstruct the six-ended test from the 31 trivalent coefficients and 35 printed tests."""

import re, itertools
from functools import lru_cache
from sympy import *
import re
v = Symbol('v')
x = v + 1 / v
tex = '$036$&$-1$\n$216$&$-v^5$\n$342$&$v^8$\n$504$&$v^{10}$\n$045$&$v^2$\n$234$&$v^6$\n$351$&$-v^{11}$\n$513$&$-v^{11}$\n$054$&$-v^5$\n$243$&$-v^8$\n$360$&$-v^{10}$\n$531$&$v^{13}$\n$063$&$v^6$\n$261$&$v^{10}$\n$405$&$-v^7$\n$540$&$-v^{15}$\n$126$&$v^2$\n$306$&$v^6$\n$423$&$v^8$\n$603$&$-v^{10}$\n$135$&$-v^3$\n$315$&$v^5$\n$432$&$-v^{10}$\n$612$&$v^{12}$\n$153$&$v^5$\n$324$&$-v^8$\n$450$&$v^{12}$\n$621$&$-v^{15}$\n$162$&$-v^7$\n$333$&$v^9-v^5$\n$630$&$v^{16}$\n$000666$&4&0\n$010566$&21&4\n$031266$&25&3\n$001566$&15&2\n$010656$&9&2\n$031536$&31&2\n$001656$&23&4\n$012366$&20&3\n$033066$&12&0\n$003366$&16&0\n$012456$&34&6\n$033156$&28&2\n$003456$&24&3\n$012636$&29&3\n$033336$&33&0\n$003636$&18&0\n$015066$&11&2\n$033606$&14&0\n$004266$&22&4\n$015156$&27&4\n$036036$&17&0\n$004536$&30&3\n$015336$&32&2\n$060066$&1&0\n$006066$&3&0\n$015606$&13&2\n$060156$&5&2\n$006156$&7&2\n$030366$&19&0\n$060336$&6&0\n$006336$&8&0\n$030456$&26&3\n$060606$&0&0\n$006606$&2&0\n$030636$&10&0'
t0 = {tuple(map(int, w)): sympify(z.replace('^', '**').replace('{', '').replace('}', '')) for w, z in re.findall('\\$(\\d{3})\\$&\\$(.*?)\\$', tex)}
assert len(t0) == 31
b0 = {(i, 6 - i): z for i, z in enumerate([1, -v, v ** 4, -v ** 4 * x, v ** 6, -v ** 9, v ** 10])}
E = [{1: (0, 1), 3: (2, x), 4: (3, 1), 6: (5, 1)}, {2: (1, 1), 5: (4, 1)}]
F = [{0: (1, 1), 2: (3, 1), 3: (4, x), 5: (6, 1)}, {1: (2, 1), 4: (5, 1)}]
weight = [[1, -1, 2, 0, -2, 1, -1, 0], [0, 1, -1, 0, 1, -1, 0, 0]]

def ck(a, u=''):
    a = cancel(a)
    assert a == 0, (u, a)

def check(A, dim):
    n = len(next(iter(A)))
    for i, q in enumerate([v, v ** 3]):
        for order, op in [(1, E[i]), (-1, F[i])]:
            for w in itertools.product(range(dim), repeat=n):
                z = 0
                for j, u in enumerate(w):
                    if u not in op:
                        continue
                    a, b = op[u]
                    z += q ** (order * sum((weight[i][l] for l in (w[:j] if order > 0 else w[j + 1:])))) * b * A.get(w[:j] + (a,) + w[j + 1:], 0)
                ck(z, (w, i, order))
    print('invariance', n, dim, 'done')
check(b0, 7)
check(t0, 7)
E[0][7] = (2, 1)
F[0][7] = (4, 1)

def rr(w, A):
    return A.get(tuple((3 if a == 7 else a for a in w)), 0) / x ** w.count(7)
b = {(i, j): cancel(rr((i, j), b0) - (b0[3, 3] / x ** 2 if i == j == 7 else 0)) for i, j in itertools.product(range(8), repeat=2)}
t = {(i, j, k): cancel(rr((i, j, k), t0) - (v ** 6 * int(i == 7) * b[j, k] - int(j == 7) * b[i, k] + v ** 6 * int(k == 7) * b[i, j]) / x - (t0[3, 3, 3] / x ** 3 if i == j == k == 7 else 0)) for i, j, k in itertools.product(range(8), repeat=3)}
check(b, 8)
check(t, 8)
BI = Matrix(8, 8, lambda i, j: b[int(i), int(j)]).inv()
print('B det', factor(1 / BI.det()))
for pos, r1, r2 in [(0, -v ** 6, v ** 5 - v ** 9), (1, 1, v ** 7 - 2 * v ** 9), (2, -v ** 6, v ** 5 - v ** 9)]:
    for w in b:
        ck(x * t[w[:pos] + (7,) + w[pos:]] - t[w[:pos] + (3,) + w[pos:]] - r1 * b[w] - (r2 if w == (7, 7) else 0), ('ins', pos, w))

@lru_cache(None)
def multiply(i, j):
    return {k: q for k in range(8) if (q := cancel(sum((t[i, j, l] * BI[l, k] for l in range(8))))) != 0}

@lru_cache(None)
def allbr(a):
    if len(a) == 1:
        return [{a[0]: 1}]
    out = []
    for i in range(1, len(a)):
        for X, Y in itertools.product(allbr(a[:i]), allbr(a[i:])):
            M = {}
            for k, p in X.items():
                for l, q in Y.items():
                    for j, r in multiply(k, l).items():
                        M[j] = M.get(j, 0) + p * q * r
            out.append({j: s for j in M if (s := cancel(M[j])) != 0})
    return out

def forest(a):
    return [cancel(sum((b[k, a[-1]] * p for k, p in m.items()))) for m in allbr(a[:-1])]

def four(a):
    i, j, k, l = a
    return [b[i, j] * b[k, l], b[i, l] * b[j, k], sum((t[r, k, l] * z for r, z in multiply(i, j).items())), sum((t[i, r, l] * z for r, z in multiply(j, k).items()))]

def five(a):
    x = [b[a[i], a[j]] * t[tuple((a[l] for l in range(5) if l not in (i, j)))] for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4))]
    i, j, k, l, m = a
    h = multiply
    x.extend([sum((z * w * t[r, k, s] for r, z in h(i, j).items() for s, w in h(l, m).items())), sum((z * w * t[r, s, m] for r, z in h(i, j).items() for s, w in h(k, l).items())), sum((z * w * t[i, r, s] for r, z in h(j, k).items() for s, w in h(l, m).items()))])
    x.extend([sum((z * t[i, r, m] for r, z in y.items())) for y in allbr((j, k, l))[::-1]])
    return x

def hexagon(a):
    z = 0
    for i in range(8):
        p = {i: 1}
        for l in a[::-1]:
            q = {}
            for r, s in p.items():
                for k, e in multiply(l, r).items():
                    q[k] = q.get(k, 0) + e * s
            p = {j: s for j in q if (s := cancel(q[j])) != 0}
            if str(a) == '(0, 1, 2, 4, 5, 6)' and i == 0:
                print('manual', p)
        for k, e in p.items():
            z += sum((BI[i, j] * e * b[k, j] for j in range(8)))
    return cancel(z)

def six(a):
    i, j, k, l, m, n = a
    x = [b[i, j] * b[k, l] * b[m, n], b[i, j] * b[k, n] * b[l, m], b[i, l] * b[j, k] * b[m, n], b[i, n] * b[j, k] * b[l, m], b[i, n] * b[j, m] * b[k, l]]
    for s, u in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)]:
        y = four(tuple((a[l] for l in range(6) if l not in (s, u))))
        x.extend([b[a[s], a[u]] * y[3], b[a[s], a[u]] * y[2]])
    x.extend([t[i, j, k] * t[l, m, n], t[j, k, l] * t[i, m, n], t[k, l, m] * t[i, j, n]])
    x.extend(forest(a))
    x.append(hexagon(a))
    return x
for f, ls in [(four, '0615 0156 2145 5214'), (five, '06432 00645 30066 03642 00366 04650 04452 01662 00465 01455')]:
    A = Matrix([f(tuple(map(int, w))) for w in ls.split()])
    print('matrix', A.shape, 'upper triangular', A.applyfunc(cancel).is_upper, 'diagonal', A.diagonal().applyfunc(cancel))
    assert A.applyfunc(cancel).is_upper
    if len(A) == 16:
        print(A.applyfunc(cancel))
pts = re.findall('\\$(\\d{6})\\$&(\\d+)&(\\d+)', tex)
assert len(pts) == 35
pts = pts[0:33:3] + pts[33:34] + pts[1:33:3] + pts[34:35] + pts[2:33:3]
B = Matrix([six(tuple(map(int, w))) for w, j, p in pts])
idx = [int(j) for w, j, p in pts]
C = B[:, idx].applyfunc(cancel)
print('lower triangular', C.is_lower, 'degree', sum((int(t) for _, _, t in pts)))
for i, (w, j, p) in enumerate(pts):
    for k in range(i, 35):
        ck(C[i, k] - (v ** int(p) if i == k else 0), (i, k, w, j, p))
assert C.is_lower and sum((int(x[2]) for x in pts)) == 58
