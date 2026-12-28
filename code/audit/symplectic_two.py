"""Lecture 14. Verify the weighted adjoints, mixed slides and braid identities."""

from sympy import *
import itertools
v = Symbol('v', nonzero=True)
h = v + 1 / v

def check(T, n):
    err = [(i, j, factor(T[i, j])) for i, j in T.todok().keys() if cancel(T[i, j]) != 0]
    assert not err, (n, err[:3])
    print(n, 'passed')
m = zeros(6, 16)
for i, j in enumerate((1, 2, 3, 6, 7, 11)):
    m[i, j] = 1
    m[i, j // 4 + j % 4 * 4] = -v ** (2 if i in (2, 3) else 1)
m[3, 12] = v ** 3 - v
J = zeros(1, 16)
for i, a in enumerate((1, -v, v ** 3, -v ** 4)):
    J[3 + 3 * i] = a
K = zeros(1, 36)
for i, j, a in [(0, 5, 1), (1, 4, -v ** 2), (2, 2, v ** 3), (3, 3, v ** 3), (4, 1, -v ** 4), (5, 0, v ** 6)]:
    K[6 * i + j] = a
n = diag(1, v, v ** 3, v ** 4)
N = diag(1, v ** 2, v ** 3, v ** 3, v ** 4, v ** 6)
T = kronecker_product
d = T(n.inv(), n.inv()) * m.T * N
t = Matrix([[0, 0, 1 / v, -1, 0, 0]])
z = Matrix([0, 0, 1, -v, 0, 0])
b = T(n.inv(), n.inv()) * J.T
cup = -b
e = eye(6) - z * t / h
i = d * e
p = -e * m
U = eye(4)
W = eye(6)
A = T(U, J, U) * T(i, i)
check(p * i + h * e, 'digon')
check(T(J, J) * T(U, i, U) * T(U, W, cup) - T(J, W) * T(U, i), 'xx') if False else None
check(K * T(p, W) - J * T(U, J, U) * T(U, U, i), 'rot p vs i')
check(T(J, U) * T(U, i) * T(p, U) * T(U, cup) - eye(16) / h - i * p + cup * J / h, 'rung') if False else None
R = T(U, J) * T(i, U)
L = T(J, U) * T(U, i)
kc = T(N.inv(), N.inv()) * K.T
check(T(L, R) * T(U, kc, U) - eye(16) / h - i * p + cup * J / h, 'rung')
check(p * T(R, U) * T(W, i), 'triangle')
I = T(m, U) * T(U, d)
S = T(z, U).row_join(T(m, U) * T(U, b))
P = T(U, t).col_join(T(J, U) * T(U, d))
idg = T(n.inv(), N.inv()) * I.T * T(N, n)
sdg = T(U, U) * S.T * T(N, n) if False else T(eye(2), n.inv()) * S.T * T(N, n)
pdg = T(n.inv(), N.inv()) * P.T * T(eye(2), n)
check(sdg * S - T(Matrix([[v ** 4 * h, -v ** 3], [-v ** 3, v ** 3 + v + v ** (-3)]]), U), 'G')
check(sdg * I - T(Matrix([[0, v ** 3], [v ** 5 + v, 1 / v]]), U) * P, 'H0')
check(idg * I - eye(24) - pdg * T(Matrix([[v ** 7, v ** 3], [v ** 3, v]]), U) * P, 'J')
check(P * pdg - T(Matrix([[v ** (-4) * h, -1 / v], [-1 / v, v ** 3 + v + v ** (-3)]]), U), 'Gram')
print('det I', factor(I.det(method='domain-ge')))
for a in [-1, 1]:
    X = -v ** a * I + S * T(Matrix([[v, 1 / v], [v ** 3, v ** (-a)]]), U) * P
    Q = eye(16) / v - d * m + (v - 1 / v) * (eye(16) + b * J) * (1 + a) / 2
    check(X * T(U, m) - T(m, U) * T(U, Q) * T(Q, U), f'slide {a}')
    check(T(Q, U) * T(U, Q) * T(Q, U) - T(U, Q) * T(Q, U) * T(U, Q), f'braid {a}')
assert expand(I.det(method='domain-ge') - (v ** 4 + 1) ** 4) == 0
