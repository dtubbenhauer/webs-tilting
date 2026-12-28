"""Checks for Lecture 15 of Webs and tilting modules. Python 3.10+, standard library.

1. In ranks 2 through 6, compare every structure constant on every weight
   space in degrees 0,...,n. Work in Z[v,v^-1] and apply the column formulas
   directly. The singleton pattern affects only the number of active sites.
2. Over the prime fields of orders 2,3,5,7, for every nonzero parameter and
   ranks 2 through 10, compare the two summand tests, check the scalar
   characters, and construct and test the idempotents.

The assertions are finite checks supplementing the proofs in the book.
"""

from functools import cache
from itertools import combinations, product
from math import comb


# A Laurent polynomial is an ordered tuple of (exponent, coefficient) pairs.
ZERO = ()
ONE = ((0, 1),)


def add(*args):
    result = {}
    for poly in args:
        for i, a in poly:
            result[i] = result.get(i, 0)+a
    return tuple((i, a) for i, a in sorted(result.items()) if a)


def shift(poly, exponent, sign=1):
    return tuple((i+exponent, sign*a) for i, a in poly)


def multiply(*args):
    result = ONE
    for poly in args:
        result = add(*(shift(result, i, a) for i, a in poly))
    return result


@cache
def choose(n, k):
    if not 0 <= k <= n:
        return ZERO
    if k == 0:
        return ONE
    return add(shift(choose(n-1, k), -k), shift(choose(n-1, k-1), n-k))


def evaluate(poly, p, q):
    return sum(a*pow(q, i, p) for i, a in poly) % p


def indices(a, b):
    if (a-b) % 2:
        return ()
    return tuple(range(min(a, b) % 2, min(a, b)+1, 2))


@cache
def structure(n, a, b, c, j, k):
    """Coefficients of D_k^{cb} D_j^{ba}."""
    s, r, w, u = (a-j)//2, (b-j)//2, (b-k)//2, (c-k)//2
    out = {}
    for t in range(min(w, r)+1):
        i = j+k-b+2*t
        if i >= 0:
            assert i in indices(a, c)
            out[i] = multiply(choose(n-(j+k)//2, t),
                              choose(u+r-t, u), choose(w+s-t, s))
    return out


# A state records just the set of full active sites. Number sites from zero.
@cache
def box(m, state, r, fill):
    candidates = sorted(set(range(m))-state) if fill else sorted(state)
    result = {}
    for subset in combinations(candidates, r):
        sign = (-1)**sum(subset)
        exponent = comb(r, 2)
        for i in subset:
            before = sum(j < i for j in state)
            after = sum(j > i for j in state)
            exponent += 2*after-(m-i-1) if fill else i-2*before
        target = state.union(subset) if fill else state.difference(subset)
        result[target] = ((exponent, sign),)
    return result


def compose(terms, operator):
    result = {}
    for state, scalar in terms.items():
        for target, value in operator(state).items():
            result[target] = add(result.get(target, ZERO), multiply(scalar, value))
    return {s: c for s, c in result.items() if c}


@cache
def valley(n, a, b, j, state):
    singles = a-2*len(state)
    active = n-singles
    down = box(active, state, (a-j)//2, False)
    return compose(down, lambda s: box(active, s, (b-j)//2, True))


def check_laurent_products(limit=6):
    count = 0
    for n in range(2, limit+1):
        for a, b, c in product(range(n+1), repeat=3):
            for j, k in product(indices(a, b), indices(b, c)):
                coeff = structure(n, a, b, c, j, k)
                for singles in indices(a, a):
                    for positions in combinations(range(n-singles), (a-singles)//2):
                        state = frozenset(positions)
                        lhs = compose(valley(n, a, b, j, state),
                                      lambda s: valley(n, b, c, k, s))
                        rhs = compose(coeff, lambda i: valley(n, a, c, i, state))
                        assert lhs == rhs, (n, a, b, c, j, k, singles, state, lhs, rhs)
                        count += 1
    print(f"Passed {count} Laurent-polynomial column calculations.")


def check_field(n, a, p, q):
    labels = indices(a, a)
    m = len(labels)
    zero = (0,)*m

    def basis(i):
        return tuple(int(i == j) for j in labels)

    one = basis(a)
    constants = {}
    for i, j in product(labels, repeat=2):
        coeff = structure(n, a, a, a, j, i)
        constants[i, j] = tuple(evaluate(coeff.get(h, ZERO), p, q) for h in labels)

    def plus(x, y, scale=1):
        return tuple((u+scale*v) % p for u, v in zip(x, y))

    def times(x, y):
        z = zero
        for i, u in zip(labels, x):
            for j, v in zip(labels, y):
                if u and v:
                    z = plus(z, constants[i, j], u*v)
        return z

    def power(x, r):
        z = one
        for _ in range(r):
            z = times(z, x)
        return z

    def read(row, x):
        return sum(u*w for u, w in zip(row, x)) % p

    rows = {}
    for j in labels:
        t = (a-j)//2
        row = tuple(evaluate(multiply(choose(t, (a-i)//2),
                                      choose(n-(i+j)//2, (a-i)//2)), p, q)
                    for i in labels)
        for i, x in zip(labels, row):
            for k, y in zip(labels, row):
                assert read(row, constants[i, k]) == x*y % p
        rows[row] = j  # Largest label carrying this character.

    summands = {j for j in labels if evaluate(choose(n-j, (a-j)//2), p, q)}
    assert set(rows.values()) == summands, (n, a, p, q, rows, summands)

    idempotents = {}
    total = zero
    for row in rows:
        z = one
        for other in rows:
            if row == other:
                continue
            i = next(i for i in range(m) if row[i] != other[i])
            numerator = plus(basis(labels[i]), one, -other[i])
            inverse = pow(row[i]-other[i], -1, p)
            z = times(z, plus(zero, numerator, inverse))
        e = zero
        for r in range(m, 2*m):
            term = times(power(z, r), power(plus(one, z, -1), 2*m-1-r))
            e = plus(e, term, comb(2*m-1, r))
        assert times(e, e) == e
        assert read(row, e) == 1
        assert all(times(e, f) == zero for f in idempotents.values())
        idempotents[row] = e
        total = plus(total, e)
    assert total == one
    return len(rows)


def check_fields(limit=10):
    cases = projections = 0
    for p in (2, 3, 5, 7):
        for q in range(1, p):
            for n in range(2, limit+1):
                for a in range(n+1):
                    projections += check_field(n, a, p, q)
                    cases += 1
    print(f"Passed {cases} degree and field cases, with {projections} projectors.")


if __name__ == "__main__":
    check_laurent_products()
    check_fields()
