"""Verify the exceptional two-letter calculation in Webs and tilting modules.

Run with Python 3.9+ and SymPy. Matrices act on columns. All identities in
the first part are exact over Z[v,v^-1]. The finite-field checks at the end
solve the intertwining equations again after reducing the integral matrices.

Root coordinates below are (coefficient of alpha, coefficient of beta), in
the order short, long. The two simple coroot evaluations are 2a-3b and 2b-a.
"""
from functools import lru_cache
from sympy import (Matrix, Poly, cancel, cyclotomic_poly, diag, expand, eye,
                   kronecker_product, symbols, zeros)


v = symbols('v', nonzero=True)
x = v + v**-1
d = expand(x*x - 1)
z = v**3 + v**-3
y = expand(x*z-d)
assert y == v**4 + v**-4 - 1
assert expand(v**4*y) == cyclotomic_poly(24, v)
assert expand(y - d*(d-2)) == -2


def require(test, name):
    if not test:
        raise AssertionError(name)


def equal(lhs, rhs, name):
    diff = lhs - rhs
    for place, val in diff.todok().items():
        if expand(val) != 0:
            raise AssertionError(f'{name} at {place}: {expand(val)}')


@lru_cache(None)
def laurent(t):
    """Cancel first, then certify that every coefficient is integral."""
    ans = expand(cancel(t))
    for exponent, coeff in ans.as_coefficients_dict(v).items():
        if not coeff.is_Integer or not exponent.as_powers_dict().get(v, 0) == int(
                exponent.as_powers_dict().get(v, 0)):
            raise ValueError(f'Not Laurent integral: {t} gave {ans}')
        power = exponent.as_powers_dict().get(v, 0)
        if exponent != v**power:
            raise ValueError(f'Uncancelled denominator: {ans}')
    return ans


def integral(A):
    return A.applyfunc(laurent)


def arrows(n, entries):
    """An entry (i,j,c) sends the i-th basis vector to c times the j-th."""
    result = zeros(n)
    for i, j, c in entries:
        result[j, i] = c
    return result


def coroot(root, weight):
    a, b = weight
    return 2*a-3*b if root == 1 else 2*b-a


def qint(r, root):
    q = v if root == 1 else v**3
    return (1 if r > 0 else -1)*sum(q**(abs(r)-1-2*i) for i in range(abs(r)))


@lru_cache(None)
def qbinom(m, t, root):
    if t == 0:
        return 1
    return laurent(qbinom(m, t-1, root)*qint(m-t+1, root)/qint(t, root))


maxpower = {1: 3, 2: 2}


def powers(e1, f1, e2, f2):
    """Form divided powers generically and return only Laurent matrices."""
    ops = {}
    for op, i, action in [('E', 1, e1), ('F', 1, f1), ('E', 2, e2), ('F', 2, f2)]:
        prev = eye(action.rows)
        for r in range(1, maxpower[i]+1):
            prev = integral(prev*action/qint(r, i))
            ops[op, i, r] = prev
        equal(prev*action, zeros(action.rows), f'higher {op}_{i}')
    return ops


def check_module(name, weights, ops):
    """Weight shifts, mixed relations, divided powers and quantum Serre."""
    n = len(weights)
    one, zero = eye(n), zeros(n)

    def power(op, i, r):
        return one if r == 0 else ops.get((op, i, r), zero)

    for (op, i, r), matrix in ops.items():
        sign = 1 if op == 'E' else -1
        for row, col in matrix.todok():
            a, b = weights[col]
            target = (a+r*sign, b) if i == 1 else (a, b+r*sign)
            require(weights[row] == target, (name, op, i, r, 'weight shift', row, col))

    for i, j in [(1, 2), (2, 1)]:
        for op in ('E', 'F'):
            length = 4 if i == 1 else 2
            serre = zeros(n)
            for a in range(length+1):
                serre += ((-1)**a * power(op, i, a) * power(op, j, 1)
                          * power(op, i, length-a))
            equal(serre, zero, (name, op, i, 'Serre'))
            for a in range(1, maxpower[i]+1):
                for b in range(1, maxpower[i]+1):
                    equal(power(op, i, a)*power(op, i, b),
                          qbinom(a+b, a, i)*power(op, i, a+b),
                          (name, op, i, a, b, 'divided powers'))
        for a in range(1, maxpower[i]+1):
            for b in range(1, maxpower[j]+1):
                equal(power('E', i, a)*power('F', j, b),
                      power('F', j, b)*power('E', i, a),
                      (name, 'different roots', i, a, b))
            for b in range(1, maxpower[i]+1):
                right = zeros(n)
                for t in range(min(a, b)+1):
                    coeff = diag(*[qbinom(coroot(i, w)+a-b, t, i) for w in weights])
                    right += power('F', i, b-t)*power('E', i, a-t)*coeff
                equal(power('E', i, a)*power('F', i, b), right,
                      (name, 'EF formula', i, a, b))
    print(f'ok   {name}, dimension {n}, including all nonzero divided powers')


def morphism(f, src, dst, label):
    for k in src:
        equal(f*src[k], dst[k]*f, (label, k))


# Seven and eight. The added vector h comes last.
VH = [(2, 1), (1, 1), (1, 0), (0, 0), (-1, 0), (-1, -1), (-2, -1), (0, 0)]
e1 = arrows(8, [(1, 0, 1), (3, 2, x), (4, 3, 1), (6, 5, 1), (7, 2, 1)])
f1 = arrows(8, [(0, 1, 1), (2, 3, 1), (3, 4, x), (5, 6, 1), (7, 4, 1)])
f2 = arrows(8, [(1, 2, 1), (4, 5, 1)])
H = powers(e1, f1, f2.T, f2)
V = {k: M[:7, :7] for k, M in H.items()}
unit = {k: zeros(1) for k in H}
check_module('V', VH[:7], V)
check_module('H', VH, H)
iota = x*eye(8)[:, 7] - eye(8)[:, 3]
p = eye(8)[7, :]
morphism(iota, unit, H, 'i')
morphism(p, H, unit, 'p')
equal(p*iota, x*eye(1), 'unit bubble')

# Fourteen. The order is gamma, 3 alpha + beta, theta, alpha + beta, beta,
# alpha, t1, t2, followed by the negatives in reverse order.
positive = [(3, 2), (3, 1), (2, 1), (1, 1), (0, 1), (1, 0)]
WU = positive + [(0, 0)]*2 + [(-a, -b) for a, b in reversed(positive)]
fu1 = arrows(14, [(1, 2, 1), (2, 3, x), (3, 4, d), (5, 6, 1),
                  (6, 8, x), (7, 8, 1), (9, 10, 1), (10, 11, x), (11, 12, d)])
eu1 = arrows(14, [(4, 3, 1), (3, 2, x), (2, 1, d), (8, 6, 1),
                  (6, 5, x), (7, 5, 1), (12, 11, 1), (11, 10, x), (10, 9, d)])
fu2 = arrows(14, [(0, 1, 1), (3, 5, 1), (4, 7, 1), (6, 9, d),
                  (7, 9, z), (8, 10, 1), (12, 13, 1)])
eu2 = arrows(14, [(1, 0, 1), (5, 3, 1), (9, 7, 1), (6, 4, d),
                  (7, 4, z), (10, 8, 1), (13, 12, 1)])
U = powers(eu1, fu1, eu2, fu2)
check_module('U', WU, U)
short = [2, 3, 5, 8, 10, 11]


def dual(ops):
    return {(op, i, a): ops['F' if op == 'E' else 'E', i, a].T for op, i, a in ops}


DU, DV = dual(U), dual(V)
c = eye(14)
for index in short:
    c[index, index] = d
c[6:8, 6:8] = Matrix([[x*d, d], [d, z]])
cv = diag(1, 1, 1, x, 1, 1, 1)
morphism(cv, V, DV, 'V Gram')
morphism(c, U, DU, 'U Gram')
require(expand(c[6:8, 6:8].det()-d*y) == 0, 'zero determinant')
require(expand(c.det()-d**7*y) == 0, 'Gram determinant')
print('ok   Gram forms, including the zero block and full determinant')

# The quotient C = V/d + 1/y. The first coordinate map is read modulo d,
# the second modulo y. Here and throughout, cancellation precedes reduction.
a, b = eye(14)[:, 6], eye(14)[:, 7]
s = x*a + b
r = a-x*s
equal(Matrix.hstack(s, r)[6:8, :].det()*eye(1), -eye(1), 'unimodular change')
equal(c[:, 6], d*s, 'zero relation 1')
equal(c[:, 7], -y*r+d*(x-z)*s, 'zero relation 2')
Q7, Q0 = zeros(7, 14), zeros(1, 14)
for k, row, value in zip(short, [0, 1, 2, 4, 5, 6], [1, x, x, x, x, 1]):
    Q7[row, k] = value
Q7[3, 6] = 1
Q0[0, 6], Q0[0, 7] = 1, -x
integral(Q7*c/d)
integral(Q0*c/y)
for k in U:
    integral((Q7*DU[k]-V[k]*Q7)/d)
    integral((Q0*DU[k])/y)

# Build the lift S by the indicated lowering path.
S = zeros(14, 8)
S[:, 0] = eye(14)[:, 2]
for source, target, root, degree in [
        (0, 1, 1, 1), (1, 2, 2, 1), (2, 3, 1, 1),
        (2, 4, 1, 2), (4, 5, 2, 1), (5, 6, 1, 1)]:
    S[:, target] = DU['F', root, degree]*S[:, source]
equal(S[:, 3], x*s, 'S(t)')
S[:, 7] = x*x*s+r
S = integral(S)
rho7 = eye(8)[:7, :]
rho7[3, 7] = x
integral((Q7*S-rho7)/d)
integral((Q0*S-p)/y)
ell = integral(d*eye(8)-z*iota*p)
integral(rho7*ell/d)
integral(p*ell/y)
morphism(ell, H, H, 'kernel embedding')
print('ok   cokernel actions, lift S and kernel embedding')

# The new letter, in the U+H coordinates of the pullback. Only use c^-1
# and ell^-1 over Q(v) for intermediate computations.
ci = eye(14)
for index in short:
    ci[index, index] = 1/d
ci[6:8, 6:8] = Matrix([[z, -d], [-d, x*d]])/(d*y)
equal(integral(ci*c), eye(14), 'Gram inverse')
li = eye(8)/d
li[7, 7], li[3, 7] = -1/y, z/(d*y)
equal(integral(li*ell), eye(8), 'ell inverse')
X = {}
for k in U:
    mixed = integral(ci*(DU[k]*S - S*H[k]))
    X[k] = Matrix.vstack(Matrix.hstack(U[k], mixed),
                         Matrix.hstack(zeros(8, 14), H[k]))
WX = WU + VH
check_module('X', WX, X)
inc = eye(22)[:, :14]
pi = eye(22)[14:, :]
j = Matrix.vstack(integral(-ci*S*ell), ell)
out = Matrix.hstack(c, S)
morphism(inc, U, X, 'inclusion')
morphism(pi, X, H, 'pi')
morphism(j, H, X, 'j')
morphism(out, X, DU, 'dual quotient')
equal(out*j, zeros(14, 8), 'kernel of dual quotient')
equal(pi*j, d*eye(8)-z*iota*p, 'second bubble')
equal(p*pi*j*iota, -x*y*eye(1), 'nested bubble')

# Certify exactness under arbitrary base change by giving a linear splitting
# of X -> DU. Send r to h-x*t and the first component back into V.
T = Matrix.vstack(Q7, zeros(1, 14)) + (eye(8)[:, 7]-x*eye(8)[:, 3])*Q0
section = Matrix.vstack(integral(ci*(eye(14)-S*T)), T)
projection = integral(li*(pi-T*out))
split = Matrix.hstack(section, j)
unsplit = Matrix.vstack(out, projection)
equal(unsplit*split, eye(22), 'left inverse for the splitting')
equal(split*unsplit, eye(22), 'right inverse for the splitting')
print('ok   integral splitting of both underlying module sequences and both bubbles')

# The highest vector of weight gamma in V tensor V.
tensor = kronecker_product
top = eye(7)[:, 0]
second = eye(7)[:, 1]
w = tensor(top, second)-v*tensor(second, top)
for root in (1, 2):
    K = diag(*[v**((1 if root == 1 else 3)*coroot(root, w0)) for w0 in VH[:7]])
    E = V['E', root, 1]
    equal((tensor(E, eye(7))+tensor(K, E))*w, zeros(49, 1), 'highest tensor')
# Normalize the sigma form by changing the diagonal weight scalars from
# the tau form. The ratio along F_i from weight mu is v_i^(2-mu_i).
weights = [1]
for u, root in enumerate([1, 2, 1, 1, 2, 1]):
    weights.append(weights[-1]*v**((1 if root == 1 else 3)*(2-coroot(root, VH[u]))))
sigma = cv*diag(*weights)
for root in (1, 2):
    K = diag(*[v**((1 if root == 1 else 3)*coroot(root, w0)) for w0 in VH[:7]])
    equal(V['E', root, 1].T*sigma, sigma*K*V['F', root, 1], 'sigma form')
equal(w.T*tensor(sigma, sigma)*w, v**2*x*eye(1), 'gamma pairing')
print('ok   highest tensor and local pairing in V tensor V')

# More checks after specialization. These use exact field arithmetic,
# including the cyclotomic field Q[q]/(Phi_24) and the field with four elements.
from collections import Counter, defaultdict
from sympy import QQ, GF
from sympy.polys.agca.extensions import FiniteExtension


vin = eye(8)[:, :7]
vout = Matrix.hstack(cv, eye(7)[:, 3])
morphism(vin, V, H, 'V into H')
morphism(vout, H, DV, 'H onto DV')
equal(vout*pi*j*vin, d*cv, 'theta pairing')
equal(vout*vin, cv, 'theta normalization')

# A Laurent endomorphism which contracts H modulo x.
homotopy = arrows(8, [(0, 1, 1), (5, 6, 1), (2, 7, 1), (3, 4, 1)])
integral((e1*homotopy + homotopy*e1 - eye(8))/x)
K1 = diag(*[v**coroot(1, wt) for wt in VH])
integral((K1*homotopy + homotopy*K1)/x)

# Every normal form in the three-object presentation.
objects = [('1', [(0, 0)], unit), ('H', VH, H), ('X', WX, X)]
paths = [
    [[eye(1)], [iota], [j*iota]],
    [[p], [eye(8), iota*p], [j, j*iota*p]],
    [[p*pi], [pi, iota*p*pi], [eye(22), j*pi, j*iota*p*pi]],
]


def rank(columns, zero):
    """Column rank by sparse Gaussian elimination over any of our fields."""
    pivots = {}
    for column in columns:
        vec = {i: t for i, t in column.items() if t}
        while vec:
            first = min(vec)
            lead = vec[first]
            if first not in pivots:
                inv = lead**(-1)
                pivots[first] = {i: val*inv for i, val in vec.items()}
                break
            for i, t in pivots[first].items():
                val = vec.get(i, zero)-lead*t
                if val:
                    vec[i] = val
                else:
                    vec.pop(i, None)
    return len(pivots)


def check_fibre(label, field, q, expected):
    zero, one = field.zero, field.one

    @lru_cache(None)
    def scalar(expr):
        val = zero
        for term, c0 in expand(expr).as_coefficients_dict(v).items():
            exponent = int(term.as_powers_dict().get(v, 0))
            val += (q**exponent)*field.convert(int(c0))
        return val

    def array(M):
        return {pos: scalar(t) for pos, t in M.todok().items() if scalar(t)}

    def colrank(A, ncols):
        columns = [{} for _ in range(ncols)]
        for (row, col), value in A.items():
            columns[col][row] = value
        return rank(columns, zero)

    def add(A, B, c0=one):
        result = A.copy()
        for pos, entry in B.items():
            val = result.get(pos, zero)+c0*entry
            if val:
                result[pos] = val
            else:
                result.pop(pos, None)
        return result

    def mul(A, B):
        byrow = defaultdict(list)
        for (b0, c0), coeff in B.items():
            byrow[b0].append((c0, coeff))
        result = {}
        for (a0, b0), left in A.items():
            for c0, right in byrow[b0]:
                key = (a0, c0)
                result[key] = result.get(key, zero)+left*right
        return {key: t for key, t in result.items() if t}

    # Solve A_target L - L A_source = 0 after restricting to weight-preserving L.
    # Each column corresponds to one elementary weight-preserving matrix E_ij.
    actions = [{key: array(M) for key, M in ops.items()} for _, _, ops in objects]
    for a0, (source, srcweights, _) in enumerate(objects):
        for b0, (target, dstweights, _) in enumerate(objects):
            test = (label, source, target)
            columns = []
            for row, w0 in enumerate(dstweights):
                for col, w1 in enumerate(srcweights):
                    if w0 != w1:
                        continue
                    equations = defaultdict(lambda: zero)
                    for key in U:
                        for (i, j0), coeff in actions[b0][key].items():
                            if j0 == row:
                                equations[key, i, col] += coeff
                        for (i, j0), coeff in actions[a0][key].items():
                            if i == col:
                                equations[key, row, j0] -= coeff
                    columns.append(equations)
            dim = len(columns)-rank(columns, zero)
            candidates = [array(M) for M in paths[a0][b0]]
            require(dim == len(candidates) == rank(candidates, zero), ('Hom basis', test))

    xx, dd, yy, zz = (scalar(t) for t in (x, d, y, z))
    rankv = colrank(array(cv), 7)
    ranku = colrank(array(c), 14)
    require(rankv == 7-int(not xx), (label, 'rank of V Gram'))
    require(ranku == 14-7*int(not dd)-int(not yy), (label, 'rank of U Gram'))
    require(colrank(array(j), 8) == 8, (label, 'rank of j'))

    # Cut out the two highest indecomposables. Verify the dimensions and
    # each weight multiplicity, rather than just the two highest lines.
    oneH, oneX = array(eye(8)), array(eye(22))
    lower = array(iota*p)
    topH = add(oneH, lower, -(xx**(-1))) if xx else oneH
    topX = oneX.copy()
    if dd:
        # When x=0, ell=d*1_H since z also vanishes.
        require(xx or not zz, (label, 'x=0 implies z=0'))
        qtheta = mul(mul(array(j), topH), array(pi))
        topX = add(topX, qtheta, -(dd**(-1)))
    if xx and yy:
        topX = add(topX, array(j*iota*p*pi), (xx*yy)**(-1))
    require(mul(topH, topH) == topH, (label, 'theta projector'))
    require(mul(topX, topX) == topX, (label, 'gamma projector'))
    dimensions = colrank(topH, 8), colrank(topX, 22)
    require(dimensions == expected, (label, 'dimensions', dimensions, expected))

    def character(A, weights):
        result = Counter()
        for w0 in set(weights):
            piece = {pos: t for pos, t in A.items() if weights[pos[1]] == w0}
            result[w0] = colrank(piece, len(weights))
        return result

    targetH = Counter(VH[:7])
    if not xx:
        targetH[(0, 0)] += 1
    targetX = Counter(WU)
    if not dd:
        targetX.update(VH[:7])
    if not yy:
        targetX[(0, 0)] += 1
    require(character(topH, VH) == targetH, (label, 'character of theta'))
    require(character(topX, WX) == targetX, (label, 'character of gamma'))

    # Each corner has scalar quotient via the highest line. Check directly
    # that products of two lower maps vanish on the top summands.
    for proj, forms in [(topH, paths[1][1]), (topX, paths[2][2])]:
        radicals = [mul(mul(proj, array(form)), proj) for form in forms[1:]]
        for f in radicals:
            for g in radicals:
                require(not mul(f, g), (label, 'radical products'))

    if not xx:
        require(colrank(array(e1), 8) == 4, (label, 'acyclic H'))
        require(colrank(array(eu1), 14) < 7, (label, 'non-acyclic U'))
    print(f'ok   {label}: nine Hom bases, Gram ranks, top dimensions {dimensions}')


if __name__ == '__main__':
    generic = QQ.frac_field(v)
    check_fibre('generic', generic, generic.gens[0], (7, 14))
    for prime, expected in [(2, (8, 14)), (3, (7, 21)), (7, (7, 14))]:
        field = GF(prime)
        check_fibre(f'F{prime}, q=1', field, field.one, expected)
    for order, expected in [(4, (8, 14)), (6, (7, 21)), (24, (7, 15))]:
        field = FiniteExtension(Poly(cyclotomic_poly(order, v), v, domain=QQ))
        check_fibre(f'characteristic zero, order {order}', field, field.generator, expected)
    four = FiniteExtension(Poly(v**2+v+1, v, modulus=2))
    check_fibre('F4, order 3', four, four.generator, (7, 22))

# Explicitly verify the bilinear and trilinear entries in the chapter,
# reconstruct both integral extensions, and test a four-ended basis.
from itertools import combinations, product


def check_tensors():
    small_b = {(a, 6-a): val for a, val in enumerate(
        [1, -v, v**4, -v**4*x, v**6, -v**9, v**10])}
    entries = {
        '036': -1, '216': -v**5, '342': v**8, '504': v**10,
        '045': v**2, '234': v**6, '351': -v**11, '513': -v**11,
        '054': -v**5, '243': -v**8, '360': -v**10, '531': v**13,
        '063': v**6, '261': v**10, '405': -v**7, '540': -v**15,
        '126': v**2, '306': v**6, '423': v**8, '603': -v**10,
        '135': -v**3, '315': v**5, '432': -v**10, '612': v**12,
        '153': v**5, '324': -v**8, '450': v**12, '621': -v**15,
        '162': -v**7, '333': v**9-v**5, '630': v**16,
    }
    small_t = {tuple(map(int, word)): value for word, value in entries.items()}

    def pull(form, args):
        indices = tuple(3 if a == 7 else a for a in args)
        return form.get(indices, 0)/x**args.count(7)

    B = {}
    for a, b in product(range(8), repeat=2):
        extra = small_b[3, 3]/x**2 if a == b == 7 else 0
        B[a, b] = laurent(pull(small_b, (a, b))-extra)
    require(B[3, 7] == B[7, 3] == -v**4 and not B[7, 7], 'B normalization')
    T = {}
    for a, b, c0 in product(range(8), repeat=3):
        dots = [int(i == 7) for i in (a, b, c0)]
        extra = (v**6*dots[0]*B[b, c0] - dots[1]*B[a, c0]
                 + v**6*dots[2]*B[a, b])/x
        if a == b == c0 == 7:
            extra += small_t[3, 3, 3]/x**3
        T[a, b, c0] = laurent(pull(small_t, (a, b, c0))-extra)
    for pos in [(7, 0, 6), (0, 7, 6), (0, 6, 7), (7, 7, 7)]:
        require(not T[pos], ('T normalization', pos))

    def invariant(form, n, size):
        # Check E_i and F_i on every tuple, which suffices over Q(v)
        # and therefore for integral divided powers on the free lattice.
        for word in product(range(size), repeat=n):
            wt = tuple(map(sum, zip(*(VH[a] for a in word))))
            if wt != (0, 0):
                require(form.get(word, 0) == 0, ('wrong weight', word))
            for root in [1, 2]:
                q = v if root == 1 else v**3
                for op in ('E', 'F'):
                    M = H[op, root, 1]
                    val = 0
                    for k, a in enumerate(word):
                        exposed = word[:k] if op == 'E' else word[k+1:]
                        exponent = sum(coroot(root, VH[m]) for m in exposed)
                        if op == 'F':
                            exponent = -exponent
                        for i in range(size):
                            if M[i, a]:
                                target = word[:k]+(i,)+word[k+1:]
                                val += M[i, a]*q**exponent*form.get(target, 0)
                    require(expand(val) == 0, ('invariance', word, root, op, val))

    for form, arity, size in [(small_b, 2, 7), (small_t, 3, 7), (B, 2, 8), (T, 3, 8)]:
        invariant(form, arity, size)
    print('ok   bilinear and trilinear tables and their integral extensions')

    bmat = Matrix(8, 8, lambda i, j: B[int(i), int(j)])
    cup = integral(bmat.inv())
    equal(bmat*cup, eye(8), 'first snake')
    equal(cup*bmat, eye(8), 'second snake')
    nonzero = cup.todok()

    def row(word):
        a, b, c0, d0 = word
        values = [
            B[a, b]*B[c0, d0],
            B[a, d0]*B[b, c0],
            sum(T[a, b, i]*coeff*T[j, c0, d0] for (i, j), coeff in nonzero.items()),
            sum(T[b, c0, i]*coeff*T[a, j, d0] for (i, j), coeff in nonzero.items()),
        ]
        for arity, form in [(3, T), (2, B)]:
            for keep in combinations(range(4), arity):
                if all(z0 == 7 for r0, z0 in enumerate(word) if r0 not in keep):
                    values.append(form[tuple(word[i] for i in keep)])
                else:
                    values.append(0)
        values.append(int(word == (7,)*4))
        return values

    tests = [tuple(map(int, s0)) for s0 in ['0615', '0156', '2145', '5214']]
    for fixed in [(0, 3, 6), (0, 6)]:
        for keep in combinations(range(4), len(fixed)):
            columns = dict(zip(keep, fixed))
            tests.append(tuple(columns.get(i, 7) for i in range(4)))
    tests.append((7,)*4)
    M = Matrix([row(word) for word in tests]).applyfunc(expand)
    require(M.shape == (15, 15), 'number of four-ended tests')
    pivots = [-v, -v, -v**7, -v**15] + [-1]*4 + [1]*7
    require([M[i, i] for i in range(15)] == pivots, 'four-ended pivots')
    require(expand(M.det()-v**24) == 0, 'four-ended determinant')
    equal(M[:4, :4], Matrix([[-v, 0, -v**8, v**8],
                                [0, -v, 0, v**2],
                                [0, 0, -v**7, 0],
                                [0, 0, 0, -v**15]]), 'four-ended block')
    print('ok   four-ended basis on H, 15 by 15 test determinant v^24')

    # Five external legs. The merge is obtained by bending the third input
    # of the trilinear form with the inverse cup.
    @lru_cache(None)
    def merge(a, b):
        out = defaultdict(int)
        for (i, j0), val in nonzero.items():
            if T[a, b, i]:
                out[j0] += T[a, b, i]*val
        return {k: expand(entry) for k, entry in out.items() if expand(entry)}

    @lru_cache(None)
    def five(word):
        a, b, c0, d0, e = word
        ab, bc, cd, de = merge(a, b), merge(b, c0), merge(c0, d0), merge(d0, e)
        values = [
            B[a, b]*T[c0, d0, e], B[b, c0]*T[a, d0, e], B[c0, d0]*T[a, b, e],
            B[d0, e]*T[a, b, c0], B[a, e]*T[b, c0, d0],
            sum(t*u*T[i, c0, j0] for i, t in ab.items() for j0, u in de.items()),
            sum(t*u*T[i, j0, e] for i, t in ab.items() for j0, u in cd.items()),
            sum(t*u*T[a, i, j0] for i, t in bc.items() for j0, u in de.items()),
            sum(t*u*T[a, j0, e] for i, t in bc.items()
                for j0, u in merge(i, d0).items()),
            sum(t*u*T[a, j0, e] for i, t in cd.items()
                for j0, u in merge(b, i).items())]
        return list(map(expand, values))

    dotfree5 = [tuple(map(int, key)) for key in
                ['06432', '00645', '30066', '03642', '00366',
                 '04650', '04452', '01662', '00465', '01455']]
    dotfree_tests = [(5, dotfree5), (4, tests[:4]), (3, [(0, 3, 6)]),
                     (2, [(0, 6)]), (0, [()])]
    tests5 = []
    for arity, pool in dotfree_tests:
        for keep in combinations(range(5), arity):
            for indices in pool:
                cols = dict(zip(keep, indices))
                tests5.append(tuple(cols.get(i, 7) for i in range(5)))

    def large_row(word):
        forms = {5: five, 4: lambda key: row(key)[:4],
                 3: lambda key: [T[key]], 2: lambda key: [B[key]], 0: lambda key: [1]}
        values = []
        for arity, pool in dotfree_tests:
            for keep in combinations(range(5), arity):
                if all(z0 == 7 for r0, z0 in enumerate(word) if r0 not in keep):
                    values.extend(forms[arity](tuple(word[i] for i in keep)))
                else:
                    values.extend([0]*len(pool))
        return values

    M5 = Matrix([large_row(word) for word in tests5]).applyfunc(expand)
    require(M5.shape == (51, 51), 'number of five-ended tests')
    pivots5 = [-v**10, v**2, v**6, -v**6, -1, v**14, v**10, -v**9, v**4, -v**5]
    require(M5[:10, :10].is_upper, 'triangular five-ended block')
    require([M5[i, i] for i in range(10)] == pivots5, 'five-ended pivots')
    require(expand(M5.det()+v**186) == 0, 'five-ended determinant')
    print('ok   five-ended basis on H, 51 by 51 test determinant -v^186')




    # Dot-free six-ended certificate, in the generic integral lattice.
    # An element of H is a sparse tuple (index, coefficient) of basis terms.
    V0 = tuple(((i, 1),) for i in range(8))

    @lru_cache(None)
    def product6(u, w):
        out = defaultdict(int)
        for a, s in u:
            for b, t in w:
                for k, val in merge(a, b).items():
                    out[k] += s*t*val
        return tuple((i, expand(t)) for i, t in sorted(out.items()) if expand(t))

    @lru_cache(None)
    def cap6(u, w):
        return expand(sum(s*t*B[a, b] for a, s in u for b, t in w))

    @lru_cache(None)
    def trees6(word):
        # Binary bracketings with root split increasing, then left then right.
        if len(word) == 1:
            return word
        return tuple(product6(u, w) for i in range(1, len(word))
                     for u in trees6(word[:i]) for w in trees6(word[i:]))

    def tri6(a, b, c0):
        return cap6(product6(a, b), c0)

    def six6(word):
        a, b, c0, d0, e, f = word
        # Columns 0..4 are noncrossing matchings.
        values = [
            cap6(a, b)*cap6(c0, d0)*cap6(e, f),
            cap6(a, b)*cap6(c0, f)*cap6(d0, e),
            cap6(a, d0)*cap6(b, c0)*cap6(e, f),
            cap6(a, f)*cap6(b, c0)*cap6(d0, e),
            cap6(a, f)*cap6(b, e)*cap6(c0, d0),
        ]
        # Columns 5..16 are each adjacent pair times the two rooted trees.
        for k in range(6):
            i, j0 = sorted((k, (k+1) % 6))
            rest = tuple(word[h] for h in range(6) if h not in (i, j0))
            values.extend(cap6(word[i], word[j0])*cap6(u, rest[-1])
                          for u in trees6(rest[:-1]))
        # Columns 17..19 are noncrossing pairs of triples.
        for i in range(3):
            values.append(tri6(*word[i:i+3])*tri6(*(word[:i]+word[i+3:])))
        # Columns 20..33 are the 14 connected trees, rooted at the last leg.
        values.extend(cap6(u, word[-1]) for u in trees6(word[:-1]))
        # Column 34 closes L_a ... L_f on the right, L_a(b) = m(a,b).
        trace = 0
        for (i, j0), val in nonzero.items():
            u = V0[i]
            for a in reversed(word):
                u = product6(a, u)
            trace += val*cap6(u, V0[j0])
        values.append(trace)
        return list(map(expand, values))

    # Each pair gives a zero-based column index and the corresponding input.
    rows6 = [(4, '000666'), (15, '001566'), (23, '001656'), (16, '003366'),
             (24, '003456'), (18, '003636'), (22, '004266'), (30, '004536'),
             (3, '006066'), (7, '006156'), (8, '006336'), (2, '006606'),
             (21, '010566'), (9, '010656'), (20, '012366'), (34, '012456'),
             (29, '012636'), (11, '015066'), (27, '015156'), (32, '015336'),
             (13, '015606'), (19, '030366'), (26, '030456'), (10, '030636'),
             (25, '031266'), (31, '031536'), (12, '033066'), (28, '033156'),
             (33, '033336'), (14, '033606'), (17, '036036'), (1, '060066'),
             (5, '060156'), (6, '060336'), (0, '060606')]
    M6 = Matrix([six6(tuple(V0[int(a)] for a in word)) for _, word in rows6])
    M6 = M6.extract(range(35), [i for i, _ in rows6])
    require(M6.is_lower, 'six-ended triangularity after matching the columns')
    exponents = (0, 2, 4, 0, 3, 0, 4, 3, 0, 2, 0, 0, 4, 2, 3, 6, 3, 2,
                 4, 2, 2, 0, 3, 0, 3, 2, 0, 2, 0, 0, 0, 0, 2, 0, 0)
    require([M6[i, i] for i in range(35)] == [v**i for i in exponents],
            'six-ended pivots')
    require(expand(M6.det()-v**58) == 0, 'six-ended determinant')
    print('ok   six-ended test on V, 35 by 35 determinant v^58')

    # Order diagrams on H^6 by increasing numbers of dots. The corresponding
    # tests have a 7 in each dotted position. The matrix is block triangular
    # since external dots vanish on V, so determinants multiply.
    from math import comb
    blocks = {0: eye(1), 2: Matrix([[B[0, 6]]]), 3: Matrix([[T[0, 3, 6]]]),
              4: M[:4, :4], 5: M5[:10, :10], 6: M6}
    require(sum(comb(6, n)*block.rows for n, block in blocks.items()) == 191,
            'six-ended rank')
    det = 1
    for n, block in blocks.items():
        det *= block.det()**comb(6, n)
    require(expand(det-v**814) == 0, 'six-ended block determinant')
    print('ok   six-ended basis on H, 191 by 191 block determinant v^814')


if __name__ == '__main__':
    check_tensors()
    print('All checks passed')
