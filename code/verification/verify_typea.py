#!/usr/bin/env python3
"""Recompute the degree-six examples of Lecture 13 with Python and SymPy.

Run python verify_typea.py. All matrices are evaluated over Z[v,v^(-1)].
No web library, numerical approximation or divided quantum factorial is used.
The first part uses only the two vertices of Lecture 10. Each switch is the
merge followed by the split in reversed sizes. The second part compares the
result with the matrices printed in the lecture.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import sympy as sp


v, d = sp.symbols("v d")
N = 4
ROWS = tuple(range(1, N + 1))
ONE = sp.Integer(1)


def inv(left, right):
    return sum(i > j for i in left for j in right)


def merge(left, right):
    """A generator with no output if the wedge has a repeated index."""
    if set(left).isdisjoint(right):
        yield tuple(sorted(left + right)), (-v) ** inv(left, right)


def split(entries, sizes):
    """Coassociative multi-split, in the order specified by sizes."""
    if not sizes:
        assert not entries
        yield (), ONE
        return
    for left in combinations(entries, sizes[0]):
        right = tuple(i for i in entries if i not in left)
        scalar = (-v) ** inv(left, right) * v ** (-len(left) * len(right))
        for rest, factor in split(right, sizes[1:]):
            yield (left,) + rest, scalar * factor


def switch(old, moving):
    for joined, scalar in merge(old, moving):
        for pieces, factor in split(joined, (len(moving), len(old))):
            yield pieces, scalar * factor


def route(state, piece, destination):
    """Carry one piece left and merge into the destination column."""
    if destination == len(state):
        yield state + (piece,), ONE
        return
    todo = {state + (piece,): ONE}
    for j in range(len(state) - 1, destination, -1):
        next_states = defaultdict(int)
        for columns, factor in todo.items():
            for pair, scalar in switch(columns[j], columns[j + 1]):
                changed = columns[:j] + pair + columns[j + 2:]
                next_states[changed] += scalar * factor
        todo = next_states
    j = destination
    for columns, factor in todo.items():
        for new, scalar in merge(columns[j], columns[j + 1]):
            yield columns[:j] + (new,) + columns[j + 2:], scalar * factor


@lru_cache(maxsize=None)
def strip(state, new_input, sizes):
    """Return immutable tuples so the cached output cannot be modified."""
    targets = tuple(j for j, size in enumerate(sizes) if size)
    result = defaultdict(int)
    for pieces, scalar in split(new_input, tuple(sizes[j] for j in targets)):
        layer = {state: scalar}
        for piece, target in zip(pieces, targets):
            next_layer = defaultdict(int)
            for columns, coeff in layer.items():
                for updated, factor in route(columns, piece, target):
                    next_layer[updated] += coeff * factor
            layer = next_layer
        for columns, coeff in layer.items():
            result[columns] += coeff
    return tuple(result.items())


def path(tensor):
    """For a dominant path return the list of column increments."""
    shape = [0] * N
    steps = []
    for subset in tensor:
        sizes = [0] * (shape[0] + 1)
        for i in subset:
            sizes[shape[i - 1]] += 1
            shape[i - 1] += 1
        if shape != sorted(shape, reverse=True):
            return None
        steps.append(tuple(sizes))
    return tuple(steps)


def heights(partition):
    return tuple(sum(r > j for r in partition) for j in range(partition[0]))


def top_entry(tensor, steps, target):
    layer = {(): ONE}
    for subset, sizes in zip(tensor, steps):
        next_layer = defaultdict(int)
        for state, coeff in layer.items():
            for updated, factor in strip(state, subset, sizes):
                next_layer[updated] += coeff * factor
        layer = next_layer
    return sp.expand(layer.get(target, 0))


def exponent(word):
    return sum(a * (a - 1) // 2 for a in word)


def as_polynomial(entry):
    """Express a symmetric Laurent polynomial in d=v+v^(-1)."""
    result = sp.Integer(0)
    rest = sp.expand(entry)
    while rest != 0:
        power = rest.as_leading_term(v).as_powers_dict()[v]
        assert power <= 0, (entry, rest)
        coeff = rest.coeff(v, power)
        result += coeff * d ** (-power)
        rest = sp.expand(rest - coeff * (v + v**-1) ** (-power))
    return sp.factor(result)


def forms(word):
    """Return Gram matrices indexed by endpoint with no trailing zeroes."""
    states = defaultdict(list)
    paths = defaultdict(list)
    for tensor in product(*(combinations(ROWS, a) for a in word)):
        counts = Counter(i for subset in tensor for i in subset)
        weight = tuple(counts[i] for i in ROWS)
        if tuple(sorted(weight, reverse=True)) != weight:
            continue
        shape = tuple(x for x in weight if x > 0)
        states[shape].append(tensor)
        steps = path(tensor)
        if steps is not None:
            paths[shape].append(steps)
    answer = {}
    for shape, steps_list in paths.items():
        h = heights(shape)
        top = tuple(ROWS[:a] for a in h)
        rows = sp.Matrix([[top_entry(x, steps, top) for x in states[shape]]
                          for steps in steps_list])
        gram = rows * rows.T * v ** (exponent(word) - exponent(h))
        answer[shape] = gram.applyfunc(as_polynomial)
    return answer


def check_equal(actual, expected):
    assert actual.shape == expected.shape
    assert (actual - expected).applyfunc(sp.expand).is_zero_matrix, (actual, expected)


def constant_crossing_test():
    """Independent check at v=1 with genuine C^- crossings.

    Use the matrix-diagram factorisation of Lecture 11. For each input block
    split letters simultaneously by final destination, then count switches
    between blocks and merge in chronological order.
    """
    word = (2, 1, 2, 1)
    target = ((1, 2, 3, 4), (1, 2))
    states, plans = [], []
    for x in product(*(combinations(ROWS, a) for a in word)):
        if Counter(i for col in x for i in col) != Counter((1, 1, 2, 2, 3, 4)):
            continue
        states.append(x)
        increments = path(x)
        if increments:
            plans.append(tuple((k[0], sum(k[1:])) for k in increments))

    def entry(x, plan):
        crossings = sum(plan[i][1] * plan[j][0] for i in range(4) for j in range(i+1, 4))
        total = 0
        for routes in product(*(split(col, sizes) for col, sizes in zip(x, plan))):
            left = tuple(i for (a, b), c in routes for i in a)
            right = tuple(i for (a, b), c in routes for i in b)
            if tuple(sorted(left)) != target[0] or tuple(sorted(right)) != target[1]:
                continue
            parity = crossings
            for letters in (left, right):
                parity += sum(i > j for i, j in combinations(letters, 2))
            total += (-1)**parity * sp.prod(c for pieces, c in routes).subs(v, 1)
        return total

    rows = sp.Matrix([[entry(x, plan) for x in states] for plan in plans])
    check_equal(rows * rows.T, sp.Matrix([[18,-6,-6,-2], [-6,12,2,-6],
                                         [-6,2,12,-6], [-2,-6,-6,18]]))


def check_character_samples(actual, sections):
    """Test one finite-field representative of every row of the character table.

    The proof covering all fields is the minor calculation in the book.
    Here 240 is divisible by all of 4, 6, 8, 10, 12, so F_241 suffices
    for ordinary examples. For the mixed case evaluate d=0 over F_3.
    This is unchanged by extending to F_9 to realise q itself.
    """
    extra = {
        2: {1: [2,3,5,6,7], 2: [5,6,7], 3: [5,6,7], 5: [7], 6: [7]},
        3: {2: [4,5], 3: [4], 4: [5,6]},
        4: {1: [6], 3: [7]},
        5: {1: [4], 4: [7]},
        6: {2: [5]},
        241: {},
    }

    def field_rank(mat, prime):
        entries = [[int(x) % prime for x in row] for row in mat.tolist()]
        rank = 0
        for j in range(mat.cols):
            pivot = next((i for i in range(rank, mat.rows) if entries[i][j]), None)
            if pivot is None:
                continue
            entries[rank], entries[pivot] = entries[pivot], entries[rank]
            inverse = pow(entries[rank][j], -1, prime)
            for i in range(rank+1, mat.rows):
                a = entries[i][j] * inverse
                entries[i] = [(x - a*y) % prime for x,y in zip(entries[i], entries[rank])]
            rank += 1
        return rank

    primitive = int(sp.primitive_root(241))
    for ell, p in [(2, 3)] + [(ell, 241) for ell in extra]:
        if p == 3:
            value = 0
        else:
            q = 1 if ell == 241 else pow(primitive, 240 // (2*ell), p)
            value = (q + pow(q, -1, p)) % p
        R = sp.zeros(7)
        for (i, j), mat in actual.items():
            R[i-1, j-1] = field_rank(mat.subs(d, value), p)
        H = sp.eye(7)
        for i, js in extra[ell].items():
            for j in js:
                H[i-1, j-1] += 1
        if p == 3:
            H[2, 6] += 1
        check_equal(R * H, sections)
        print("Character check passed for ell=%d, char=%d" % (ell, p))


def main():
    t, g, h = d**2, d**2 - 1, d**2 - 2
    f = t**2 - 3*t + 1
    mat = sp.Matrix
    bottom = (2, 2, 1, 1)
    gram = forms((2, 1, 2, 1))[bottom]
    check_equal(gram, d * mat([[3*t**2-t, t**2, t**2, d*(2*t-1)],
                              [t**2, g**2, t, d*g],
                              [t**2, t, g**2, d*g],
                              [d*(2*t-1), d*g, d*g, g**2]]))
    assert sp.expand(gram.det() - d**6*h*f**3) == 0
    print("Bottom Gram matrix on the word (2,1,2,1)")
    print(gram)
    print("At v=1")
    print(gram.subs(d, 2))

    # Rows and columns below use the one-based indexing of the book.
    labels = [(4, 2), (4, 1, 1), (3, 3), (3, 2, 1),
              (3, 1, 1, 1), (2, 2, 2), bottom]
    table = [forms(heights(lam)) for lam in labels]
    expected = {(i, i): sp.eye(1) for i in range(1, 8)}
    for ij, scalar in [(12,d), (13,d), (26,d*g), (35,d*g), (36,d*g),
                       (45,g), (46,g), (57,d), (67,d)]:
        expected[divmod(ij, 10)] = mat([[scalar]])
    expected[1, 6] = g*mat([[g,d], [d,t]])
    expected[2, 4] = expected[3, 4] = mat([[d,1], [1,d]])
    expected[4, 7] = d*mat([[g,d], [d,g]])
    expected[1, 4] = mat([[t,d,d,1], [d,g,1,d], [d,1,t,d], [1,d,d,t]])
    expected[1, 5] = g*mat([[t,d,0], [d,2*t-1,g], [0,g,h]])
    expected[2, 5] = mat([[d*g,g,0], [g,d*g,g], [0,g,d*h]])
    expected[2, 7] = mat([[t*g,d**3,t], [d**3,t*g,d*g], [t,d*g,t*h]])
    expected[3, 7] = mat([[g*h,d**3,1], [d**3,d**6,d*g**2], [1,d*g**2,g*h]])
    actual = {(i, labels.index(lam) + 1): G
              for i, row in enumerate(table, 1) for lam, G in row.items()}
    # The first word of the interval is (2,2,1,1), a permutation of (2,1,2,1).
    # Its last form has the same determinant. The individual entries can differ.
    assert sp.expand(actual[1, 7].det() - gram.det()) == 0
    assert set(actual) == set(expected) | {(1, 7)}
    for ij, value in expected.items():
        check_equal(actual[ij], value)
    B = mat(7, 7, lambda i, j: actual.get((i + 1, j + 1), sp.zeros(0)).rows)
    print("Weyl multiplicities B")
    print(B)
    print("G37 at d=0")
    print(actual[3, 7].subs(d, 0))
    constant_crossing_test()
    check_character_samples(actual, B)
    print("All degree-six Gram matrices verified.")


if __name__ == "__main__":
    main()
