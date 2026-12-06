"""Check the derivative supports in the paper by Cramer's rule.

Run with Python 3. No external libraries, JSON, multipliers, or other
repository files are required. Arithmetic is exact. A residue class
is represented by the low-to-high coefficients of a cubic in s.
"""

from fractions import Fraction as Q
from math import comb
from itertools import permutations

# In order n = 10,12,...,98, in blocks of ten consecutive degrees.
SUPPORTS = (
    [(0,)] * 10
    + [(2, 3), (1, 3), (2, 3), (2, 3), (3, 4),
       (2, 4), (3, 4), (3, 4), (4, 5), (0, 5)]
    + [(0, 5, 6), (0, 5, 6), (0, 5, 6), (0, 4, 6), (0, 1, 6),
       (0, 6, 7), (3, 5, 7), (0, 4, 7), (0, 3, 7), (0, 7, 8)]
    + [(4, 5, 8, 9), (5, 6, 9, 10), (5, 6, 9, 10), (5, 6, 9, 10), (5, 6, 9, 10),
       (5, 6, 10, 11), (6, 7, 10, 11), (6, 7, 10, 11), (6, 7, 10, 11), (6, 7, 11, 12)]
    + [(0, 7, 8, 11, 12), (0, 7, 8, 12, 13), (0, 7, 8, 12, 13), (0, 8, 9, 12, 13), (0, 8, 9, 13, 14)]
)


def require(ok):
    if not ok:
        raise ArithmeticError("failed certificate check")


ZERO, ONE = (0, 0, 0, 0), (1, 0, 0, 0)
A, q = (-1, 0, 1, 0), (0, 0, 1, 0)
INV = (0, Q(5, 4), 0, -Q(5, 16))


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(x, c):
    return tuple(a * c for a in x)


def mul(x, y):
    z = [0] * 7
    for j, a in enumerate(x):
        for k, b in enumerate(y):
            z[j+k] += a*b
    for j in range(6, 3, -1):
        z[j-2] += 4*z[j]
        z[j-4] -= Q(16, 5)*z[j]
    return tuple(z[:4])


def det(rows):
    n = len(rows)
    out = ZERO
    for perm in permutations(range(n)):
        term = ONE
        for j, k in enumerate(perm):
            term = mul(term, rows[j][k])
        inversions = sum(k > l for j, k in enumerate(perm) for l in perm[j+1:])
        out = plus(out, scale(term, (-1)**inversions))
    return out


def isolate():
    f = lambda x: 5*x**4 - 20*x*x + 16
    lo, hi = Q(17, 10), Q(171, 100)
    require(f(lo) < 0 < f(hi))
    for _ in range(512):
        mid = (lo + hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    require(f(lo) < 0 < f(hi))
    return lo, hi


def sign(poly, interval):
    lo, hi = interval
    low = high = 0
    for v in reversed(poly):
        lower = min(low*lo, low*hi)
        upper = max(high*lo, high*hi)
        low, high = lower + v, upper + v
    require(low > 0 or high < 0)
    return 1 if low > 0 else -1


def row(n, ell, support):
    # Solve the triangular coefficient equations in the original definition.
    # R_k are the coefficients of P/(1-qT), needed up to h only.
    h, radial = n//2 - 2, (n-ell)//2
    R, p_scaled = [], []
    a_power = scale(ONE, 1)
    inverse_power = ONE
    for k in range(h+1):
        i = k+2
        b = ZERO
        if i % 2 == 0:
            coef = sum((-1)**j * comb(ell, 2*j)*comb(radial, i//2-j)
                       for j in range(i//2+1))
            b = scale(a_power, Q(coef, comb(n, i)))
            a_power = mul(a_power, A)
        # b = [T^k] (1-T)^(k+1) R(T).
        for j in range(k):
            b = plus(b, scale(R[j], (-1)**(k-j+1)*comb(k+1, k-j)))
        R.append(b)
        p = b if k == 0 else plus(b, scale(mul(q, R[k-1]), -1))
        p_scaled.append(mul(p, inverse_power))
        inverse_power = mul(inverse_power, INV)
    require(p_scaled[0] == scale(ONE, Q(n-ell**2, n*(n-1))))
    # U_l(1+v/2) = (2+v)U_(l-1)(1+v/2) - U_(l-2)(1+v/2).
    prev, curr = [], [1]
    values = [ZERO for _ in support]
    for j in range(h+1):
        for col, r in enumerate(support):
            if r <= j:
                values[col] = plus(values[col], scale(p_scaled[h-j], curr[r]))
        new = [2*t for t in curr] + [0]
        for k, t in enumerate(curr):
            new[k+1] += t
        for k, t in enumerate(prev):
            new[k] -= t
        prev, curr = curr, new
    return values, scale(p_scaled[0], -1)


def main():
    interval = isolate()
    require(len(SUPPORTS) == 45)
    total = 0
    for n, support in zip(range(10, 100, 2), SUPPORTS):
        basis = range(10, n+1, 20)
        require(len(basis) == len(set(support)) == len(support))
        require(all(0 <= r <= n//2-2 for r in support))
        rows, target = zip(*(row(n, ell, support) for ell in basis))
        d = sign(det(rows), interval)
        require(d == 1)
        for k in range(len(support)):
            replaced = [v[:k] + [b] + v[k+1:] for v, b in zip(rows, target)]
            require(sign(det(replaced), interval) == d)
            total += 1
        print(n, support, d)
    require(total == 125)
    print("PASS: 45 nonzero denominators and 125 positive Cramer ratios.")


if __name__ == "__main__":
    main()
