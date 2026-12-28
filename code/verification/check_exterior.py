"""Lectures 10, 11, 16. A key (word, k) records a coefficient of v^k in the indicated tensor. All Laurent coefficients are integers."""

from itertools import permutations, product
from collections import Counter


def add(*terms):
    z = Counter()
    for d, c, e in terms:
        for (x, k), a in d.items():
            z[x, k + e] += a * c
    return {key: c for key, c in z.items() if c}


def moves(d, i):
    # The two-strand map s m acts in places i, i+1 (one-based).
    ans = Counter()
    for (x, k), c in d.items():
        a, b = x[i - 1 : i + 1]
        if a == b:
            continue
        ans[x, k + (1 if a > b else -1)] += c
        ans[x[: i - 1] + (b, a) + x[i + 1 :], k] -= c
    return {key: c for key, c in ans.items() if c}


def rot(d):
    # Right rotation in SL3 uses the pivotal factor v^(2*i-4) on the letter i.
    return {((x[-1],) + x[:-1], k + 2 * x[-1] - 4): c for (x, k), c in d.items()}


def switch(d, i):
    return add((moves(d, i), 1, 0), (d, -1, -1))


def inv(x):
    return sum(a > b for j, a in enumerate(x) for b in x[j + 1 :])


def main():
    f = {}
    for x, y in product(permutations((1, 2, 3)), repeat=2):
        n = inv(x) + inv(y)
        f[x + y, n - 2] = (-1) ** n
    f1 = rot(f)
    f2 = rot(f1)
    a = moves(f, 3)
    b = rot(a)
    assert rot(f2) == f
    assert moves(a, 2) == add((f, 1, 0), (f1, 1, 0))
    assert moves(a, 4) == add((f, 1, 0), (f2, 1, 0))
    assert moves(f2, 2) == moves(f1, 4) == b
    for path, swaps, target in [
        ("123123", (), f),
        ("121323", (3,), add((a, 1, 0), (f, -1, -1))),
        ("121233", (3, 4), add((f2, 1, 0), (a, -1, -1))),
        ("112323", (3, 2), add((f1, 1, 0), (a, -1, -1))),
        (
            "112233",
            (3, 4, 2),
            add((b, 1, 0), (f, -1, -1), (f1, -1, -1), (f2, -1, -1), (a, 1, -2)),
        ),
    ]:
        actual = f
        for i in swaps:
            actual = switch(actual, i)
        assert actual == target
        print(
            path,
            "matches on all 729 words,",
            len({x for x, k in target}),
            "nonzero coordinates",
        )


def thin_test():
    # A thin negative crossing is v^-1 minus the thin fork pair.
    for x in product(range(1, 4), repeat=3):
        d = {(x, 0): 1}
        first = moves(d, 1)
        lhs = add((moves(moves(first, 2), 1), 1, 0), (first, -1, 0))
        target = {}
        if len(set(x)) == 3:
            for y in permutations(x):
                n = inv(x) + inv(y)
                target[y, n - 3] = (-1) ** n
        assert lhs == target
    print("U1 U2 U1 - U1 is the full three-fold split after merge on all 27 words")


def double_crossing_test():
    # Work directly with thin representatives for (1,3); merge the
    # last three factors only after the full pure braid has acted.
    from itertools import combinations

    for i in range(1, 5):
        for j in combinations(range(1, 5), 3):
            word = (i,) + j
            d = {(word, 0): 1}
            for position in (1, 2, 3, 3, 2, 1):
                d = add((d, 1, -1), (moves(d, position), -1, 0))
            reduced = Counter()
            for (x, k), c in d.items():
                if len(set(x[1:])) < 3:
                    continue
                r = inv(x[1:])
                reduced[(x[0],) + tuple(sorted(x[1:])), k + r] += c * (-1) ** r
            e = {}
            if i not in j:
                for a in sorted(word):
                    x = (a,) + tuple(sorted(set(word) - {a}))
                    n = inv(word) + inv(x)
                    e[x, n - 3] = (-1) ** n
            target = add(({(word, 0): 1}, 1, -2), (e, 1, 3), (e, -1, 1))
            assert add((reduced, 1, 0)) == target
    print("Double negative crossing on (1,3) verified on all 16 inputs")


def orthogonal_test():
    # Pairing of the three matchings and the alternating volume tensor.
    gram = [[0] * 4 for _ in range(4)]
    for x in product(range(1, 5), repeat=4):
        a, b, c, d = x
        row = [
            int(a == b and c == d),
            int(a == c and b == d),
            int(a == d and b == c),
            (-1) ** inv(x) if len(set(x)) == 4 else 0,
        ]
        for i, j in product(range(4), repeat=2):
            gram[i][j] += row[i] * row[j]
    assert gram == [[16, 4, 4, 0], [4, 16, 4, 0], [4, 4, 16, 0], [0, 0, 0, 24]]
    print("SO4 pairing verified by summing over all 256 assignments")


if __name__ == "__main__":
    thin_test()
    main()
    orthogonal_test()
    double_crossing_test()
