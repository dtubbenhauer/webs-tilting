"""Lecture 16. Check the two straightening formulas and permutations on pairs of subsets."""

from collections import defaultdict
from math import comb
from functools import lru_cache

def choose(b, t):
    return comb(b, t) if b >= 0 else (-1) ** t * comb(t - 1 - b, t)

def eps(I, J):
    return (-1) ** sum(((J & (1 << i) - 1).bit_count() for i in range(n) if I & 1 << i))

@lru_cache(None)
def rung(c, a, I, J):
    W = {}
    for X, Y in pairs.get(a, []):
        if c == 'E' and X | J == J and (X & I == 0):
            W[I | X, J ^ X] = eps(X, J ^ X) * eps(I, X)
        if c == 'F' and X | I == I and (X & J == 0):
            W[I ^ X, J | X] = eps(I ^ X, X) * eps(X, J)
        if c == 'e' and I & X == 0 and (J & Y == 0):
            W[I | X, J | Y] = eps(I, X) * eps(Y, J)
        if c == 'f' and I | X == I and (J | Y == J):
            W[I ^ X, J ^ Y] = eps(I ^ X, X) * eps(Y, J ^ Y)
    return W

def calc(c, a, d, b, I, J, ans, sgn=1):
    for (k, l), num in rung(d, b, I, J).items():
        for (i, j), val in rung(c, a, k, l).items():
            ans[i, j] += val * num * sgn

def confirm():
    assert not any(ans.values()), (n, I, J, a, b, ans)
for n in range(3, 7):
    R = range(1 << n)
    pairs = defaultdict(list)
    for w in R:
        pairs[w.bit_count()].append((w, int(format(w, '0' + str(n) + 'b')[::-1], 2)))
    rung.cache_clear()
    count = 0
    for I in R:
        for J in R:
            a, b = (I.bit_count(), J.bit_count())
            ans = defaultdict(int)
            for r in range(a + 1):
                calc('E', r - a + b, 'F', r, I, J, ans, (-1) ** (a + a * b + r))
            ans[J, I] -= 1
            confirm()
            for c, d, h in [('E', 'F', a - b), ('e', 'f', a + b - n)]:
                for p in range(2 * n + 1):
                    for q in range(max(0, p - a), min(2 * n, p + n - a) + 1):
                        if not 0 <= b + (q - p if c == 'e' else p - q) <= n:
                            continue
                        ans = defaultdict(int)
                        calc(d, p, c, q, I, J, ans)
                        for t in range(min(p, q) + 1):
                            y = choose(p - q - h, t)
                            if y:
                                calc(c, q - t, d, p - t, I, J, ans, -y)
                        count += 1
                        confirm()
    print(n, 'crossings', len(R) ** 2, 'straightening cases', count)
