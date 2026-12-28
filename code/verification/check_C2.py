"""Reproduce the rank two calculations in Lecture 14 of Webs and tilting modules.

Use Python 3 with SymPy. Run 'python check_C2.py'.  Checks are exact identities
of Laurent polynomials in the indeterminate v. There is no numeric sampling.
Matrices act on columns. Tensor products are ordered left factor first.
"""

from sympy import Matrix, diag, expand, eye, kronecker_product, symbols, zeros

v = symbols("v", nonzero=True)
h = v+v**-1
tensor = kronecker_product


def table(rows, columns, entries):
    out = zeros(rows, columns)
    for row, column, entry in entries:
        out[row, column] = entry
    return out


def equal(lhs, rhs, name):
    diff = lhs-rhs
    for (row, col), x in diff.todok().items():
        if expand(x) != 0:
            raise AssertionError(f"{name}, entry ({row}, {col}): {expand(x)}")
    print("ok   ", name)


def adj(f, source, target):
    return source.inv()*f.T*target


# Thin V and green L.
V, L = eye(4), eye(6)
NV = diag(1, v, v**3, v**4)
NL = diag(1, v**2, v**3, v**3, v**4, v**6)
NVL, NLV = tensor(NV, NL), tensor(NL, NV)
NVV, NLL = tensor(NV, NV), tensor(NL, NL)

m = table(6, 16, [
    (0, 1, 1), (0, 4, -v), (1, 2, 1), (1, 8, -v),
    (2, 3, 1), (2, 12, -v**2), (3, 6, 1), (3, 9, -v**2),
    (3, 12, v**3-v), (4, 7, 1), (4, 13, -v),
    (5, 11, 1), (5, 14, -v)
])
d = adj(m, NVV, NL)
beta = table(1, 16, [(0, 3, 1), (0, 6, -v), (0, 9, v**3), (0, 12, -v**4)])
gamma = table(1, 36, [(0, 5, 1), (0, 10, -v**2), (0, 14, v**3),
                      (0, 21, v**3), (0, 25, -v**4), (0, 30, v**6)])
beta_adj = adj(beta, NVV, eye(1))
tau = Matrix([[0, 0, v**-1, -1, 0, 0]])
z = Matrix([0, 0, 1, -v, 0, 0])
equal(z, v**4*adj(tau, NL, eye(1)), "dot adjoint")
equal(-beta.reshape(4, 4)*beta_adj.reshape(4, 4), V, "thin snake")
equal(gamma.reshape(6, 6)*adj(gamma, NLL, eye(1)).reshape(6, 6), L, "green snake")

EVs = table(4, 4, [(0, 1, 1), (2, 3, 1)])
EVt = table(4, 4, [(1, 2, 1)])
ELs = table(6, 6, [(1, 2, v), (1, 3, 1), (2, 4, 1), (3, 4, 1/v)])
FLs = table(6, 6, [(2, 1, 1), (3, 1, 1/v), (4, 2, v), (4, 3, 1)])
ELt = table(6, 6, [(0, 1, 1), (4, 5, 1)])

for root, ev, fv, kv, el, fl, kl in [
    ("s", EVs, EVs.T, diag(v, 1/v, v, 1/v), ELs, FLs, diag(1, v**2, 1, 1, v**-2, 1)),
    ("t", EVt, EVt.T, diag(1, v**2, v**-2, 1), ELt, ELt.T, diag(v**2, v**-2, 1, 1, v**2, v**-2)),
]:
    equal(adj(ev, NV, NV), kv*fv, f"{root} form on V")
    equal(adj(el, NL, NL), kl*fl, f"{root} form on L")
    for name, x, y, a, counit in [
        ("E", tensor(ev, V)+tensor(kv, ev), tensor(el, L)+tensor(kl, el), el, 0),
        ("F", tensor(fv, kv.inv())+tensor(V, fv), tensor(fl, kl.inv())+tensor(L, fl), fl, 0),
        ("K", tensor(kv, kv), tensor(kl, kl), kl, 1),
    ]:
        equal(m*x, a*m, f"{name}_{root} merge")
        equal(beta*x, counit*beta, f"{name}_{root} thin cap")
        equal(gamma*y, counit*gamma, f"{name}_{root} green cap")
        equal(tau*a, counit*tau, f"{name}_{root} dot")

equal(m*d, h*L + v**2*(v**2-1)*z*tau, "lens")
equal(beta*d, (1+v**6)*tau, "thin lollipop")
I = tensor(m, V)*tensor(V, d)
equal(Matrix([I.det()]), Matrix([(v**4+1)**4]), "determinant of two forks")
T = tensor(V, tau)
U = tensor(z, V)
B0 = tensor(beta, V)*tensor(V, d)
C0 = tensor(m, V)*tensor(V, beta_adj)
P = Matrix.vstack(T, B0)
S = Matrix.hstack(U, C0)
G = Matrix([[v**4*h, -v**3], [-v**3, v**3+v+v**-3]])
H0 = Matrix([[0, v**3], [v**5+v, v**-1]])
J = Matrix([[v**7, v**3], [v**3, v]])
Sd = adj(S, diag(NV, NV), NLV)
Pd = adj(P, NVL, diag(NV, NV))
gram = Matrix([[v**-4*h, -1/v], [-1/v, v**3+v+v**-3]])
equal(P*Pd, tensor(gram, V), "zero-move composition pairing")
equal(Sd*S, tensor(G, V), "S dagger S")
equal(Sd*I, tensor(H0, V)*P, "S dagger I")
equal(adj(I, NVL, NLV)*I, eye(24)+Pd*tensor(J, V)*P, "I dagger I")
equal(P[[0, 4], [2, 3]]*Matrix([[v-v**3, -v], [-v**2, -1]]), eye(2), "zero tests")

Xm = -v**-1*I + (U+v**2*C0)*(v*T+v**-1*B0)
Xp = -v*I + S*tensor(Matrix([[v, v**-1], [v**3, v**-1]]), V)*P
equal(adj(Xp, NVL, NLV)*Xm, eye(24), "inverse mixed crossing")
Qm = v**-1*eye(16) - d*m
Qp = v*eye(16) - d*m + (v-v**-1)*beta_adj*beta
equal(Qp*Qm, eye(16), "inverse thin crossing")
for sign, Q, X in [("-", Qm, Xm), ("+", Qp, Xp)]:
    Q1, Q2 = tensor(Q, V), tensor(V, Q)
    equal(Q1*Q2*Q1, Q2*Q1*Q2, "braid "+sign)
    equal(X*tensor(V, m), tensor(m, V)*Q2*Q1, "slide "+sign)

# The algebra of the paired thin strands in the SO(5) lattice.
A = d*m
Pcap = beta_adj*beta
g = v**3+v**-3
equal(A*A, h*A+v**4*(v**2-1)*Pcap, "square of merge-split")
equal(A*Pcap, v**2*g*Pcap, "merge-split times cap")
equal(Pcap*A, v**2*g*Pcap, "cap times merge-split")
equal(Pcap*Pcap, h*g*Pcap, "cap square")

# Four elementary ladder moves whose input is not a single fork or a dot.
a, b, c, d_letter = V.columnspace()
A0, B, X, Y, D, H = L.columnspace()
equal(tensor(V, beta)*tensor(d, V)*tensor(A0, c), -a, "step c")
equal(tensor(V, beta, V)*tensor(d, d)*tensor(A0, B), tensor(a, a), "step B")
equal(m*tensor(V, B0)*tensor(a, a, D), -A0, "step D")
equal(gamma*tensor(A0, H), eye(1), "step H")
