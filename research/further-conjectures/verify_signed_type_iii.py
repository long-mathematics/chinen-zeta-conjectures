"""Exact checks for the signed Type III research note.

Run from the repository root:
    python research/further-conjectures/verify_signed_type_iii.py

The default checks every admissible degree through 134. Increase --max-k
to extend the *finite* root certificate; this is not an all-degree proof.
Only Python's standard library and SymPy are required. All root counts
use rational Sturm arithmetic, not floating-point root approximations.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, prod

import sympy as s

if not __debug__:
    raise RuntimeError("Assertions are required; do not run with -O.")

T, X, x, y = s.symbols("T X x y")


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    c = [0] * max(len(a), len(b))
    for j, v in enumerate(a):
        c[j] += v
    for j, v in enumerate(b):
        c[j] += v
    return trim(c)


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i + j] += v * w
    return trim(c)


def power(a, n):
    c = [1]
    for _ in range(n):
        c = mul(c, a)
    return c


def scale(a, c):
    return [c * v for v in a]


def normal(a):
    assert a[0]
    return [Fraction(v, a[0]) for v in a]


def poly(a, variable=T):
    return s.Poly.from_list(list(reversed(a)), variable, domain=s.QQ)


@lru_cache(None)
def enumerator(k, nu):
    """Coefficients in Y=y^3, after x=1, by triangular elimination."""
    assert k >= 0 and 0 <= nu <= 2
    n = 12 * k + 6 + 4 * nu
    # G=x^4+8xy^3, C=x^6-20x^3y^3-8y^6,
    # Delta=y^3(x^3-y^3)^3=(G^3-C^2)/64.
    G, C, Delta = [1, 8], [1, -20, -8], [0, 1, -3, 3, -1]
    W = [0]
    for j in range(k + 1):
        basis = mul(mul(C, power(G, 3 * (k - j) + nu)), power(Delta, j))
        coefficient = 1 if j == 0 else -W[j]
        W = add(W, scale(basis, coefficient))
    assert W[0] == 1
    assert all(W[j] == 0 for j in range(1, k + 1))
    assert W[k + 1] != 0
    return n, 3 * k + 3, tuple(W)


@lru_cache(None)
def zeta(k, nu):
    """Construct P directly from its defining coefficient identity.

    If Z=P/((1-T)(1-3T)), then
      A_w/(2*binom(n,w)) = [T^(w-d)] Z(T)(1-T)^w.
    This triangular system is solved through n-d, including the tail
    beyond the predicted zeta degree, which must vanish exactly.
    """
    n, d, W = enumerator(k, nu)
    Z = []
    for j in range(n - d + 1):
        w = d + j
        Aw = W[w // 3] if w % 3 == 0 and w // 3 < len(W) else 0
        value = Fraction(Aw, 2 * comb(n, w))
        value -= sum((-1) ** (j - i) * comb(w, j - i) * Z[i]
                     for i in range(j))
        Z.append(value)
    P = trim([Z[j] - (4 * Z[j - 1] if j else 0)
              + (3 * Z[j - 2] if j >= 2 else 0)
              for j in range(len(Z))])
    M = n + 2 - 2 * d
    assert len(P) == M + 1
    assert sum(P) == 1, ("normalization P(1)", n)
    # The minus sign in the functional equation must not be lost.
    for j in range(M // 2 + 1):
        assert P[M - j] == -3 ** (M // 2 - j) * P[j]
    return tuple(P)


def check_transform(k, nu):
    assert k >= 1
    m = 3 * k - 1
    U = [1, 3, 3]
    B = mul([1, 0, 3], [1, 4, 3])
    C = mul([1, 0, -3], [1, 6, 18, 18, 9])
    F = mul(mul(power(U, m), power(B, nu)), C)
    N = 2 * m + 6 + 4 * nu
    assert len(F) == N + 1
    transformed = normal([factorial(m + j) * factorial(m + N - j) * F[j]
                          for j in range(N + 1)])
    target = normal(mul(zeta(k, nu), [1, 0, 3]))
    assert transformed == target, ("coefficient transform", k, nu)


@lru_cache(None)
def trace(k, nu):
    P = poly(normal(zeta(k, nu)))
    Q, remainder = s.div(P, poly([1, 0, -3]))
    assert remainder.is_zero
    h = Q.degree() // 2
    assert Q.degree() == 2 * h
    dickson = [s.Poly(2, X), s.Poly(X, X)]
    for j in range(2, h + 1):
        dickson.append(s.Poly(X, X) * dickson[-1] - 3 * dickson[-2])
    H = s.Poly(Q.nth(h), X, domain=s.QQ)
    for j in range(1, h + 1):
        H += Q.nth(h - j) * dickson[j]
    assert H.degree() == h
    # Reconstruct every coefficient, not just the trace degree.
    reconstructed = s.Poly(0, T, domain=s.QQ)
    for j in range(h + 1):
        for ell in range(j + 1):
            exponent = h + 2 * ell - j
            reconstructed += s.Poly(H.nth(j) * comb(j, ell) * 3 ** ell
                                    * T ** exponent, T, domain=s.QQ)
    assert reconstructed == Q, ("trace reconstruction", k, nu)
    return H


def check_roots(k, nu):
    H = trace(k, nu)
    h = H.degree()
    if h == 0:
        return 0
    # Strictly inside (-2sqrt(3),2sqrt(3)); all arithmetic is rational.
    bound = s.Rational(34641, 10000)
    assert bound ** 2 < 12
    assert H.eval(-bound) != 0 and H.eval(bound) != 0
    assert H.gcd(H.diff()).degree() == 0
    assert H.count_roots(-bound, bound) == h, ("Sturm count", k, nu)
    return h


def check_transport(k):
    """Chinen's transport from 12(k+1)+6 to 12k+14, in W and P."""
    ns, ds, Ws = enumerator(k + 1, 0)
    nt, dt, Wt = enumerator(k, 2)
    assert ns - 4 == nt and ds - 3 == dt
    denominator = prod(ns - j for j in range(4))
    for j, target in enumerate(Wt):
        w = 3 * j
        a = Ws[j] if j < len(Ws) else 0
        b = Ws[j + 1] if j + 1 < len(Ws) else 0
        value = (prod(ns - w - ell for ell in range(4)) * a
                 + (ns - w - 3) * (w + 1) * (w + 2) * (w + 3) * b)
        assert Fraction(value, denominator) == target
    assert list(zeta(k, 2)) == mul(zeta(k + 1, 0), [1, -3, 3])


def check_symbolic_identities():
    G = x ** 4 + 8 * x * y ** 3
    C = x ** 6 - 20 * x ** 3 * y ** 3 - 8 * y ** 6
    A = y * (x ** 3 - y ** 3)
    L = y * (8 * x ** 3 - y ** 3)
    assert s.expand(G ** 3 - C ** 2 - 64 * A ** 3) == 0
    assert s.expand(G.subs({x: x + 2 * y, y: x - y}, simultaneous=True) / 9 - G) == 0
    assert s.expand(C.subs({x: x + 2 * y, y: x - y}, simultaneous=True) / 27 + C) == 0
    assert s.expand(A.subs({x: x + 2 * y, y: x - y}, simultaneous=True) / 9 - A) == 0
    assert s.expand(L.subs({x: x + y, y: 2 * x - y}, simultaneous=True) / 9 - L) == 0
    assert s.expand(L.subs({x: T, y: 1 - T})
                    + (1 - T) * (1 - 3 * T) * (1 + 3 * T ** 2)) == 0
    assert s.expand(G.subs({x: 1 + T, y: T})
                    - (1 + 3 * T ** 2) * (1 + 4 * T + 3 * T ** 2)) == 0
    assert s.expand(C.subs({x: 1 + T, y: T})
                    - (1 - 3 * T ** 2) * (1 + 6 * T + 18 * T ** 2
                                           + 18 * T ** 3 + 9 * T ** 4)) == 0
    # The residual sextic is a Jacobian; this identity alone is not an RH proof.
    a = s.symbols("a")
    quartic = x * y * (x ** 2 + a * x * y + y ** 2)
    hessian = s.det(s.hessian(quartic, (x, y)))
    jacobian = s.diff(quartic, x) * s.diff(hessian, y) - s.diff(quartic, y) * s.diff(hessian, x)
    sextic = (x ** 2 - y ** 2) * ((x ** 2 + a * x * y + y ** 2) ** 2
                                  + (4 - a ** 2) * x ** 2 * y ** 2)
    assert s.expand(jacobian - 36 * sextic) == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=10)
    args = parser.parse_args()
    assert args.max_k >= 0
    check_symbolic_identities()
    expected = {(0, 0): 1, (0, 1): X ** 2 - 6,
                (0, 2): (X ** 2 - 9) * (X ** 2 - 3),
                (1, 0): (X + 3) * (X ** 2 - 3)}
    for pair, value in expected.items():
        assert trace(*pair) == s.Poly(value, X, domain=s.QQ)
    total_roots = 0
    cases = 0
    for k in range(args.max_k + 1):
        for nu in range(3):
            if k:
                check_transform(k, nu)
            h = check_roots(k, nu)
            total_roots += 2 * h + 2
            cases += 1
            print(f"n={12*k+6+4*nu}: defining identity, trace reconstruction, "
                  f"and {h} interior trace roots certified", flush=True)
        check_transport(k)
    print(f"PASS: symbolic identities; {cases} exact RH cases; "
          f"{total_roots} zeta roots including forced endpoints; "
          f"{args.max_k + 1} W/P transport identities.")
    print("Finite verification only: the all-degree signed Type III RH remains unresolved here.")


if __name__ == "__main__":
    main()
