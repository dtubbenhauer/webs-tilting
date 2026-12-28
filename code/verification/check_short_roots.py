"""Exact checks for the short-root matrix and the tensors in Lecture 17.
Run with Python 3 and SymPy. No network or input files are required.
"""
from itertools import product
import sympy as s
v, X = s.symbols("v X")
x = v + 1/v


def graph(n, branch=None):
    a = s.zeros(n)
    for i in range(1, n if branch is None else n-1):
        a[i, i-1] = a[i-1, i] = 1
    if branch is not None:
        a[n-1, branch] = a[branch, n-1] = 1
    return a + X*s.eye(n)


def p(n):
    f, g = s.Integer(1), X
    for _ in range(n):
        f, g = g, s.expand(X*g - f)
    return f


def test_graph():
    for n in range(1, 13):
        assert s.expand(graph(n).det() - p(n)) == 0
        if n >= 4:
            m = graph(n, n-3)
            assert s.expand(m.det()-X*(p(n-1)-p(n-3))) == 0
            assert n - m.subs(X,0).rank() == (2 if n % 2 == 0 else 1)
    for n in (6, 7, 8):
        m = graph(n, 2)
        det = s.expand(m.det())
        assert s.expand(det-X*p(n-1)+p(2)*p(n-4)) == 0
        print(f"E{n} characteristic polynomial", det, "at v=1:", det.subs(X,2))
    assert s.expand(det.subs(X,x)*v**8 - s.cyclotomic_poly(60,v)) == 0
    print("E8: v^8 det D = Phi_60(v) verified.")


# The seven weights are indexed from the top of the string diagram.
w = [(2,1), (1,1), (1,0), (0,0), (-1,0), (-1,-1), (-2,-1)]
wt = lambda a: tuple(map(sum, zip(*(w[i] for i in a))))
h = [lambda a,b: 2*a-3*b, lambda a,b: -3*a+6*b]


def tensor_rows(n, enlarged=False):
    basis = range(7 + int(enlarged))
    ws = w + ([(0,0)] if enlarged else [])
    wt2 = lambda a: tuple(map(sum, zip(*(ws[i] for i in a))))
    tensor = list(product(basis, repeat=n))
    zero = [a for a in tensor if wt2(a) == (0,0)]
    idx = {a:i for i,a in enumerate(zero)}
    mat = []
    for i in range(2):
        for shift in [-1,1]:  # E and F
            for a in tensor:
                target = [-int(i==0)*(-shift),-int(i==1)*(-shift)]
                if wt2(a)!=tuple(target):
                    continue
                r = [0]*len(zero)
                for j,t in enumerate(a):
                    if t==7:
                        if i==1: continue
                        out = 3+shift
                    else:
                        out = t+shift
                        if out<0 or out>=7 or [0,1,0,0,1,0][min(t,out)]!=i: continue
                    b = a[:j]+(out,)+a[j+1:]
                    exponent = sum(h[i](*ws[u]) for u in a[:j]) if shift==-1 else -sum(h[i](*ws[u]) for u in a[j+1:])
                    r[idx[b]] += v**exponent * (x if t==3 else 1)
                mat.append(r)
    return zero,s.Matrix(mat)


def show_table(n):
    zero,A = tensor_rows(n)
    col, = A.nullspace()
    polys = [s.factor(t) for t in col]
    den = s.lcm([s.denom(t) for t in polys])
    numer = [s.cancel(t*den) for t in polys]
    common = s.gcd(numer)
    ans = s.Matrix([s.factor(t/common) for t in numer])
    assert all(s.cancel(y)==0 for y in A*ans)
    assert any(s.expand(t)==1 or s.expand(t)==-1 for t in ans)
    print(n, "legs, string labels from 0 to 6")
    for a,t in zip(zero,ans):
        print("".join(map(str,a)), t)
    return zero,ans


if __name__=="__main__":
    test_graph()
    for n in (2,3):
        show_table(n)

