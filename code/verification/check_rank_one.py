"""Checks and small calculators for Lectures 7–9 of Webs and tilting modules.

Run with Python 3.9 or later. Only the standard library is needed.
The functions support(m, p, h) and carry(m, p, h) use shifted labels m = n+1.
tensor(i, j, p, h) takes and returns ordinary highest weights.
Use math.inf for an infinite characteristic or radix.
"""
from collections import Counter
from itertools import permutations
from math import inf


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def digits(m, p, h):
    """List of (place value, digit) pairs, least significant first."""
    if m < 0 or min(p, h) < 2:
        raise ValueError('Use nonnegative weights and radices at least two')
    result = []
    place = 1
    while m >= h:
        m, a = divmod(m, h)
        result.append((place, a))
        place, h = place*h, p
    return result + [(place, m)]


def support(m, p=7, h=3):
    """Weyl support of T(m-1), in shifted labels."""
    if m < 1:
        raise ValueError('A shifted label must be positive')
    ds = digits(m, p, h)
    place, a = ds.pop()
    values = [place*a]
    for place, a in reversed(ds):
        if a:
            values = [x + t for x in values for t in (place*a, -place*a)]
    return values


def simple_weights(n, p=7, h=3):
    """Weights of L(n), using the digits of n itself."""
    weights = [0]
    for place, a in digits(n, p, h):
        weights = [x + place*y for x in weights for y in range(-a, a+1, 2)]
    return Counter(weights)


def tensor(i, j, p=7, h=3):
    """Decompose T(i) tensor T(j). Keys and arguments are ordinary weights."""
    sections = Counter()
    for a in support(i+1, p, h):
        for b in support(j+1, p, h):
            sections.update(range(a+b-1, abs(a-b), -2))
    ans = Counter()
    for m in range(max(sections), 0, -1):
        d = sections[m]
        require(d >= 0, ('negative Weyl multiplicity', i, j, m, d))
        if d:
            ans[m-1] = d
            for r in support(m, p, h):
                sections[r] -= d
    require(not any(sections.values()), 'leftover Weyl multiplicities')
    return ans


def carry(m, p=7, h=3):
    """Decompose T(m-1) tensor V, returning the multiset of shifted labels."""
    if m < 1:
        raise ValueError('A shifted label must be positive')
    if m < h:
        return [m+1] + ([m-1] if m > 1 else [])
    u, a = divmod(m, h)
    if not a:
        return [m+1]
    lower = [m-1] * (1 + (a == 1))
    if a < h-1:
        return [m+1] + lower
    return [h*d for d in carry(u, p, p)] + lower


def check_characters():
    require(support(68) == [68, 64, 62, 58], 'support of T(67)')
    require(support(66) == [66, 60], 'support of T(65)')
    require(tensor(7, 4) == {11: 1, 9: 1, 7: 2, 5: 2, 3: 1}, 'T(7) tensor T(4)')
    factors = [simple_weights(i) for i in (67, 63, 57, 55)]
    require([sum(c.values()) for c in factors] == [16, 4, 18, 30], 'simple dimensions')
    require(sum(factors, Counter()) == Counter(range(-67, 68, 2)), 'Delta(67) factors')
    labels = list(range(0, 16, 2))
    print('Hom dimensions for p=7, h=3. Columns use weights', labels)
    for i in labels:
        row = [len(set(support(i+1)) & set(support(j+1))) for j in labels]
        print(f'{i:2d}', *row)
    print('Tensoring with V at p=7, h=3. Actual highest weights')
    for n in list(range(11)) + [19, 20, 21, 24, 67]:
        print(f'{n:2d}', sorted((d-1 for d in carry(n+1)), reverse=True))
    print('Checking the carry rule against Weyl subtraction')
    for p, h in ((2, 2), (2, 3), (3, 2), (3, 3), (5, 4), (7, 3), (7, 7),
                 (inf, 2), (inf, 3), (7, inf), (inf, inf)):
        for m in range(1, 513):
            terms = Counter(d-1 for d in carry(m, p, h))
            require(terms == tensor(m-1, 1, p, h), ('carry', m, p, h))
            require(max(terms.values()) <= 2, ('multiplicity', m, p, h))


def check_dyck():
    words = ['xxxyyy', 'xxyxyy', 'xxyyxy', 'xyxxyy', 'xyxyxy']
    def column(w):
        stack, pairs = [], []
        for j, c in enumerate(w):
            if c == 'x':
                stack.append(j)
            else:
                pairs.append((stack.pop(), j))
        # Store an entry (-v)^a by its exponent a, and zero by None.
        return [sum(u[i] == 'y' for i, j in pairs)
                if all(u[i] != u[j] for i, j in pairs) else None for u in words]
    require(list(zip(*(column(w) for w in words))) == [
        (0, None, None, None, None),
        (1, 0, None, None, None),
        (None, 1, 0, None, None),
        (None, 1, None, 0, None),
        (1, 2, 1, 1, 0)], 'six-end Dyck coordinates')

    # At q=1, a permutation specifies all partners across the middle cut.
    for n in range(1, 8):
        allowed = []
        for mask in range(1 << n):
            signs = [1-2*((mask >> j) & 1) for j in range(n)]
            if all(sum(signs[:j]) >= 0 for j in range(1, n+1)):
                allowed.append(tuple(signs))
        allowed = set(allowed)
        for perm in permutations(range(n)):
            count = sum(tuple(x[j] for j in perm) in allowed for x in allowed)
            require(count >= 2**((n-1)//2), ('Dyck support bound', n, perm, count))
    print('Dyck coordinates and the support bound through 14 ends passed')


# Tiny matrix arithmetic for exact tests over prime fields. Matrices are
# row-major. Python int keeps all intermediate products exact.
class Mat:
    def __init__(self, rows, p):
        self.p = p
        self.rows = tuple(tuple(x % p for x in row) for row in rows)
        self.shape = len(self.rows), len(self.rows[0])

    def __eq__(self, other):
        return self.p == other.p and self.rows == other.rows

    def __add__(self, other):
        require(self.shape == other.shape and self.p == other.p, 'addition')
        return Mat(([x+y for x, y in zip(a, b)]
                    for a, b in zip(self.rows, other.rows)), self.p)

    def __sub__(self, other):
        return self + (-1)*other

    def __rmul__(self, s):
        return Mat(([s*x for x in row] for row in self.rows), self.p)

    def __matmul__(self, other):
        require(self.shape[1] == other.shape[0] and self.p == other.p, 'product')
        cols = tuple(zip(*other.rows))
        return Mat(([sum(x*y for x, y in zip(row, col)) for col in cols]
                    for row in self.rows), self.p)

    def kron(self, other):
        require(self.p == other.p, 'tensor')
        return Mat(([x*y for x in a for y in b]
                    for a in self.rows for b in other.rows), self.p)

    def rank(self):
        a = [list(row) for row in self.rows]
        rank = 0
        for j in range(self.shape[1]):
            t = next((i for i in range(rank, len(a)) if a[i][j]), None)
            if t is None:
                continue
            a[t], a[rank] = a[rank], a[t]
            scale = pow(a[rank][j], -1, self.p)
            for i in range(rank+1, len(a)):
                z = a[i][j] * scale
                a[i] = [(x-z*y) % self.p for x, y in zip(a[i], a[rank])]
            rank += 1
        return rank


def check_projectors(p, q):
    """Verify every splitting and the final ordinary projector on 32 words."""
    def inv(x):
        return pow(x, -1, p)

    def one(n):
        return Mat(([int(i == j) for j in range(2**n)] for i in range(2**n)), p)

    def cup(i, n):
        c = Mat([[0], [1], [-q], [0]], p)
        return one(i-1).kron(c).kron(one(n-i-1))

    def cap(i, n):
        b = Mat([[0, -inv(q), 1, 0]], p)
        return one(i-1).kron(b).kron(one(n-i-1))

    d = (-q-inv(q)) % p
    D = (d*d-2) % p
    alpha = (d-inv(d)) % p
    A = (d-alpha*inv(D)) % p
    B = ((3-d*d)*inv(D)) % p
    g = one(2)-inv(d)*(cup(1, 2) @ cap(1, 2))
    f = g.kron(one(1))
    u = f @ cup(2, 3) @ cap(2, 3) @ f
    require(u @ u == alpha*u and u.rank() > 0, 'three-string relation')
    H = f.kron(one(1))
    i2, i3 = (H @ cup(j, 4) @ g for j in (2, 3))
    p2, p3 = (g @ cap(j, 4) @ H for j in (2, 3))
    require(p2 @ i2 == alpha*g and p2 @ i3 == g, 'Gram row 1')
    require(p3 @ i2 == g and p3 @ i3 == d*g, 'Gram row 2')
    e4 = H-inv(D)*(d*(i2 @ p2) - i2 @ p3 - i3 @ p2 + alpha*(i3 @ p3))
    require(e4 @ e4 == e4 and e4.rank() == 6, 'four-string box')
    Y = e4.kron(one(1))
    closure = cap(4, 5) @ Y @ cup(4, 5)
    require(closure == A*f + B*u, 'partial trace')
    I, P = Y @ cup(4, 5) @ f, f @ cap(4, 5) @ Y
    F = inv(A)*(f-d*B*u)
    require(F @ closure == f and closure @ F == f, 'corner inverse')
    if d == 1:
        X, Z = I @ P, I @ u @ P
        require(X @ X == X-2*Z and Z.rank() > 0, 'nilpotent correction')
        require(Z @ Z == 0*Z and X @ Z == Z and Z @ X == Z, 'correction products')
        require(I @ F @ P == X+2*Z, 'corrected idempotent')
    e5 = Y-I @ F @ P
    require(e5 @ e5 == e5 and e5.rank() == 6, 'five-string box')
    require(e5.rows[0][0] == 1, 'normalisation')
    for a in range(1, 5):
        require((cap(a, 5) @ e5).rank() == 0, ('cap', a))
        require((e5 @ cup(a, 5)).rank() == 0, ('cup', a))
    print(f'Five-string check passed over F_{p} at q={q}, delta={d}')


if __name__ == '__main__':
    check_characters()
    check_dyck()
    for field, parameter in [(7, 2), (3, 1), (7, 3), (7, 1), (101, 3)]:
        check_projectors(field, parameter)
    print('All checks passed')
