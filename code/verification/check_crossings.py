"""Lecture 11. Compute the whole double ladder test matrix with independent boxes.

Keep verify_typea.py in the same directory. We borrow the wedge vertices and
the Pieri path enumeration from that file, but implement the two-rung switch,
the routing and the double diagrams here. All calculations are symbolic.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product, count
from sympy import expand, prod, Symbol
from verify_typea import v, split, merge, ROWS, path, heights, exponent


@lru_cache(None)
def two_rungs(left, right, t):
    """First move h-t entries to the right, then k-t entries to the left."""
    h, k = len(left), len(right)
    out = defaultdict(int)
    for (stays, across), a in split(left, (t, h-t)):
        for joined, b in merge(across, right):
            for (back, newright), c in split(joined, (k-t, h)):
                for newleft, d in merge(stays, back):
                    out[newleft, newright] += a*b*c*d
    return tuple((ij, expand(z)) for ij, z in out.items() if expand(z))


def routes(tensor, counter):
    instructions = []
    cols = []
    for sizes in path(tensor):
        moves = []
        for dest, k in enumerate(sizes):
            if not k:
                continue
            boxes = []
            for j in range(len(cols)-1, dest, -1):
                h = cols[j]
                assert h+k <= len(ROWS)
                i = next(counter)
                coeff = tuple(Symbol(f'c_{i}_{t}') for t in range(min(h,k)+1))
                boxes.append((j, coeff))
            moves.append((dest, k, boxes))
            if dest == len(cols):
                cols.append(k)
            else:
                cols[dest] += k
        instructions.append(moves)
    return instructions


def carry(state, piece, dest, boxes):
    if dest == len(state):
        yield state+(piece,), 1
        return
    layer = {state + (piece,): 1}
    for j, coeff in boxes:
        nxt = defaultdict(int)
        for x, scalar in layer.items():
            for t, a in enumerate(coeff):
                for pair, b in two_rungs(x[j], x[j+1], t):
                    nxt[x[:j]+pair+x[j+2:]] += scalar*a*b
        layer = nxt
    for x, scalar in layer.items():
        for joined, d in merge(x[dest], x[dest+1]):
            yield x[:dest]+(joined,)+x[dest+2:], d*scalar


def evaluate(tensor, directions):
    layer = {(): 1}
    for entries, moves in zip(tensor, directions):
        nxt = defaultdict(int)
        for pieces, coeff in split(entries, tuple(k for _, k, _ in moves)):
            partial = layer
            for piece, (dest, _, boxes) in zip(pieces, moves):
                step = defaultdict(int)
                for x, a in partial.items():
                    for y, b in carry(x, piece, dest, boxes):
                        step[y] += a*b
                partial = step
            for y, b in partial.items():
                nxt[y] += coeff*b
        layer = {x: expand(a) for x, a in nxt.items() if expand(a)}
    return layer


def key(tensor):
    """Lexicographic order refines dominance at all prefix cuts."""
    return tuple(tuple(sum(r in s for s in tensor[:j]) for r in ROWS)
                 for j in range(1, len(tensor)+1))


def test(word, expected):
    inputs = [x for x in product(*(combinations(ROWS, a) for a in word)) if path(x)]
    labels = sorted(((key(p)[-1], p, q) for p in inputs for q in inputs
                     if key(p)[-1] == key(q)[-1]),
                    key=lambda row: (row[0], key(row[1]), key(row[2])))
    counter = count(1)
    diagonal = []
    nonzero = 0
    for col, (shape, p, q) in enumerate(labels):
        # New variables on each half, even if the same path occurs again.
        low, high = routes(p, counter), routes(q, counter)
        below = {x: evaluate(x, low) for x in inputs}
        above = {x: evaluate(x, high) for x in inputs}
        scalar = v**(exponent(word) - exponent(heights(shape)))
        for row, (_, x, y) in enumerate(labels):
            # Full contraction at the cut. No dominance or leading-term test.
            a, b = below[x], above[y]
            z = expand(scalar * sum(a[t]*b[t] for t in a.keys() & b.keys()))
            nonzero += int(z != 0)
            if row > col:
                assert z == 0, (word, row, col, z)
            if row == col:
                diagonal.append(z)
    switches = next(counter)-1
    size, number, power = expected
    assert (len(labels), switches) == (size, number)
    determinant = prod(diagonal)
    target = v**power * prod(Symbol(f'c_{i}_0') for i in range(1, number+1))
    assert expand(determinant-target) == 0, (word, determinant)
    print(''.join(map(str, word)), f'{size} x {size}, {nonzero} nonzero entries,',
          f'det = v^({power}) times the product of {switches} leading coefficients')


if __name__ == '__main__':
    test((1,1,1), (6,4,-7))
    test((2,2,2), (16,18,-46))
    test((2,1,2,1), (48,102,-166))

