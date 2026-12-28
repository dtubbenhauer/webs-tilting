"""Verify the new diagrammatic reductions in Lectures 14–15. Run with check_C2.py in this folder."""

import sympy as sp

v = sp.Symbol("v", nonzero=True)
import check_C2 as c

V, L = c.V, c.L
M = c.d * c.m
U = -c.beta_adj * c.beta
O = c.eye(16)
c.equal(M * M, c.h * M - v**4 * (v**2 - 1) * U, "two forks")
c.equal(U * M, (v**-1 + v**5) * U, "closures")
a, b, g = c.gram[0, 0], c.gram[0, 1], c.gram[1, 1]
P = c.tensor(V, c.tau)
B = c.B0
Pd = c.adj(P, c.NVL, c.NV)
Bd = c.adj(B, c.NVL, c.NV)
e = -v * Pd * B
f = Bd + v * g * Pd
d = P + v * a * B
c.equal(d * f, v**-3 * sum(v**i for i in [-4, -2, 0, 2, 4]) * V, "remaining half")
c.equal(e * f, c.zeros(24, 4), "orthogonal")
c.equal(d * e, c.zeros(4, 24), "orthogonal")
c.equal(
    f * d,
    Bd * P + v * a * Bd * B + v * g * Pd * P + v**2 * a * g * Pd * B,
    "second projector",
)
A = c.adj(c.gamma, c.NLL, c.eye(1))
TT = c.tensor(c.tau, c.tau)
ZZ = c.tensor(c.z, c.z)
c.equal(
    c.gamma * A, sp.Matrix([[sum(v**i for i in [-6, -2, 0, 0, 2, 6])]]), "green circle"
)
c.equal(TT * A, c.h * v**-4 * c.eye(1), "green lower")
c.equal(c.gamma * ZZ, c.h * v**4 * c.eye(1), "green upper")


def test(n):
    from itertools import product

    a = [*range(1, n + 1), *range(-n, 0)]

    def m(i, j):
        if i == j:
            return {}
        if a.index(i) < a.index(j):
            return {(i, j): 1}
        if i != -j:
            return {(j, i): -v}
        return {
            (j, i): -(v**2),
            **{(r, -r): (v - v**-1) * (-v) ** (r - j + 1) for r in range(j + 1, n + 1)},
        }

    def d(u):
        return {(i, j): m(i, j)[u] for i, j in product(a, a) if u in m(i, j)}

    def F(u):
        return (-v) ** (u[0] - 1) if u[0] == -u[1] else 0

    def beta(i, j):
        return sum(x * F(y) for y, x in m(i, j).items())

    def E(i, t):
        if i < 0:
            return 0
        for k in range(1, n + 1):
            if k != i and tuple(sorted((k, -k, i), key=a.index)) == t:
                return (-1) ** (k - 1 - int(k > i)) * v ** (k - n + int(i > k))
        return 0

    rows = []
    for i, (j, k), t in (
        (1, (2, 3), (1, 2, 3)),
        (2, (1, -1), (1, 2, -1)),
        (2, (1, -2), (1, 2, -2)),
    ):
        N = F((j, k)) * E(i, t)
        P = sum(c * beta(i, r) * E(s, t) for (r, s), c in d((j, k)).items())
        rows.append([1 if i == 1 else -v, N, P])
    A = sp.Matrix(rows)
    c.equal(
        A,
        sp.Matrix([[1, 0, 0], [-v, v ** (2 - n), 0], [-v, 0, v ** (4 - n)]]),
        f"three ends for rank {n}",
    )
    assert (A.det() - v ** (6 - 2 * n)).expand() == 0


for n in range(3, 9):
    test(n)
