"""Lecture 16. Check (O2) and selected (O3) relations in an orthonormal basis.

Each key is a tuple of increasing tuples, one per exterior factor.
The coefficients are ordinary integers. We evaluate each side separately.
"""

from collections import defaultdict
from itertools import combinations, product
from math import comb


def sign(a, b):
    return (-1) ** sum(i > j for i in a for j in b)


def parts(a, r):
    for b in combinations(a, r):
        yield b, tuple(i for i in a if i not in b)


def apply(vector, op):
    out = defaultdict(int)
    for word, c in vector.items():
        for new_word, d in op(word):
            out[new_word] += c * d
    return {key: x for key, x in out.items() if x}


def step(n, kind, i, r):
    """Divided rung on the two adjacent slots i and i+1 (counting from zero)."""
    def rung(word):
        a, b = word[i:i + 2]

        def replace(x, y):
            return word[:i] + (x, y) + word[i + 2:]

        if kind == 'E':
            for m, p in parts(b, r):
                if not set(a).intersection(m):
                    yield replace(tuple(sorted(a + m)), p), sign(m, p) * sign(a, m)
        elif kind == 'F':
            for m, p in parts(a, r):
                if not set(b).intersection(m):
                    yield replace(p, tuple(sorted(m + b))), sign(p, m) * sign(m, b)
        elif kind == 'e':
            for m in combinations([j for j in range(n) if j not in a + b], r):
                u, v = tuple(sorted(a + m)), tuple(sorted(m + b))
                yield replace(u, v), (-1) ** comb(r, 2) * sign(a, m) * sign(m, b)
        elif kind == 'f':
            for m in combinations([j for j in a if j in b], r):
                x, y = (tuple(t for t in z if t not in m) for z in (a, b))
                yield replace(x, y), (-1) ** comb(r, 2) * sign(x, m) * sign(m, y)
        else:
            raise ValueError(kind)

    return rung


def total(terms):
    out = defaultdict(int)
    for d, vector in terms:
        for key, c in vector.items():
            out[key] += d * c
    return {key: x for key, x in out.items() if x}


def choose(t, r):
    return comb(t, r) if t >= 0 else (-1) ** r * comb(-t + r - 1, r)


def columns(n):
    return [s for r in range(n + 1) for s in combinations(range(n), r)]


def pairs(n):
    for word in product(columns(n), repeat=2):
        k, l = map(len, word)

        def two(first, a, second, b):
            x = apply({word: 1}, step(n, first, 0, a))
            return apply(x, step(n, second, 0, b))

        switch = total(
            ((-1) ** (k + k * l + r), two('F', r, 'E', r - k + l))
            for r in range(max(k - l, 0), k + 1)
        )
        assert switch == {word[::-1]: 1}, (word, switch)
        # Include powers > n. A vanishing left side can still impose a relation.
        for a, b in product(range(2 * n + 1), repeat=2):
            for u, w, h in [('e', 'f', k + l - n), ('E', 'F', k - l)]:
                left = two(u, a, w, b)
                right = total(
                    (choose(-h + b - a, t), two(w, b - t, u, a - t))
                    for t in range(min(a, b) + 1)
                )
                assert left == right, (word, u, w, a, b, left, right)
    print(f"N={n}: flip and both EF identities on {4**n} inputs, powers through {2*n}")


def triples(n):
    # Both directions at the branch, for positive and negative generators.
    for word in product(columns(n), repeat=3):
        for u, w, i, j in [('E', 'e', 0, 1), ('e', 'E', 1, 0),
                           ('F', 'f', 0, 1), ('f', 'F', 1, 0)]:
            for b in range(1, n + 1):
                for m in range(b + 1, 2 * n + 1):
                    terms = []
                    for r in range(max(0, m - n), min(m, n) + 1):
                        x = apply({word: 1}, step(n, u, i, m - r))
                        x = apply(x, step(n, w, j, b))
                        x = apply(x, step(n, u, i, r))
                        terms.append(((-1) ** r, x))
                    assert not total(terms), (word, u, w, b, m)
    print(f"N={n}: mixed Serre relations on {8**n} inputs")


if __name__ == "__main__":
    pairs(3)
    pairs(4)
    triples(3)
