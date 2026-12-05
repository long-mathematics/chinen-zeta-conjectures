#!/usr/bin/env python3
"""Exact checks for the Chinen--Imamura parameter-family resolutions.

Requires SymPy. Run with ``uv run --with sympy==1.14.0 chinen-imamura/verify.py``.

These finite algebraic checks validate the displayed identities and the
independently implemented coefficient construction. The all-degree theorems
are proved in the accompanying note; this script is not a numerical RH test.
"""

from math import comb

if not __debug__:
    raise RuntimeError("Verification requires assertions; disable -O and PYTHONOPTIMIZE.")

import sympy as sp


T, X, q = sp.symbols("T X q")


def is_zero(expr):
    return sp.cancel(expr) == 0


def zeta_triangular(n, d, weights, parameter):
    """Solve the coefficient identity defining P, without using its inverse.

    If C=P/(1-qT), the equation at weight d+i is
      sum_j (-1)^(i-j) binom(d+i-1,i-j) C_j
        = A_(d+i)/((q-1)binom(n,d+i)).
    """
    c = []
    for i in range(n - d + 1):
        rhs = weights.get(d + i, 0) / (
            (parameter - 1) * sp.Integer(comb(n, d + i))
        )
        correction = sum(
            (-1) ** (i - j) * comb(d + i - 1, i - j) * c[j]
            for j in range(i)
        )
        c.append(sp.cancel(rhs - correction))
    return [sp.cancel(c[j] - (parameter * c[j - 1] if j else 0))
            for j in range(len(c))]


def family_zeta(m, parameter):
    weights = {2 * r: sp.Integer(comb(m, r)) * (parameter - 1) ** r
               for r in range(1, m + 1)}
    return zeta_triangular(2 * m, 2, weights, parameter)


def closed_coefficients(n, d, weights, parameter):
    """The claimed general inverse, independently evaluated as a finite sum."""
    return [sp.cancel(sum(
        weights.get(d + i, 0)
        * (comb(d + k - 1, k - i)
           - (parameter * comb(d + k - 2, k - i - 1) if i < k else 0))
        / ((parameter - 1) * sp.Integer(comb(n, d + i)))
        for i in range(k + 1)
    )) for k in range(n - d + 1)]


def check_general_inversion():
    # Deliberately use noninvariant weight polynomials as well.
    count = 0
    for n in range(5, 15):
        for d in range(2, min(n, 6)):
            weights = {w: sp.Integer((-1) ** w * (w * w + 3 * w + 1))
                       for w in range(d, n + 1)}
            direct = zeta_triangular(n, d, weights, sp.Rational(3, 2))
            inverse = closed_coefficients(n, d, weights, sp.Rational(3, 2))
            assert direct == inverse, (n, d)
            count += 1
    print(f"General coefficient inversion: {count} noninvariant exact cases.")


def check_symbolic_family():
    for m in range(2, 10):
        a = family_zeta(m, q)
        degree = 2 * m - 2
        assert len(a) == degree + 1
        assert is_zero(a[0] - sp.Rational(1, 2 * m - 1))
        assert is_zero(a[-1] - q ** (m - 1) / (2 * m - 1))
        # a_(2g-j)=q^(g-j) a_j is the polynomial functional equation.
        for j in range(degree + 1):
            assert is_zero(a[degree - j] - q ** (m - 1 - j) * a[j]), (m, j)
            # Cancellation is done before evaluation at the excluded q=1.
            assert is_zero(a[j].subs(q, 1) - sp.Rational(1, 2 * m - 1)), (m, j)
        assert is_zero(sum(a) - 1), m
    print("Symbolic q: functional equation, degree, P(1)=1, and q=1 limit, m=2,...,9.")


def check_differential_identity():
    x, y, w = sp.symbols("x y w")
    # Check the derivative itself in separate homogeneous variables first.
    for m in range(4, 9):
        W = (x * x + y * y) ** m
        differential = sp.diff(W, x, 3, y) - sp.diff(W, x, y, 3)
        predicted = (16 * m * (m - 1) * (m - 2) * (m - 3)
                     * x * y * (x * x - y * y) * (x * x + y * y) ** (m - 4))
        assert sp.expand(differential - predicted) == 0, m

    for m in range(4, 21):
        a = family_zeta(m, sp.Integer(2))
        H = sp.Poly(w * (1 + w) * (1 + 2 * w)
                    * (1 + 2 * w + 2 * w * w) ** (m - 4), w)
        kappa = sp.Rational(4 * (m - 2) * (m - 3), (2 * m - 1) * (2 * m - 3))
        for j in range(2 * m - 3):
            assert a[j + 1] * comb(2 * m - 4, j) == -kappa * H.nth(j), (m, j)
        assert a[1] == a[-2] == 0
        assert all(v < 0 for v in a[2:-2])
    print("Differential coefficient identity versus defining triangular solve: m=4,...,20.")


def check_initial_cases():
    expected_small = [(sp.Integer(1) + 2 * T**2) / 3,
                      (sp.Integer(1) + 4 * T**4) / 5]
    for m, expected in zip((2, 3), expected_small):
        a = family_zeta(m, sp.Integer(2))
        assert sp.expand(sum(c * T**j for j, c in enumerate(a)) - expected) == 0

    z = sp.symbols("z")
    F4 = 5 * X**3 - 16 * X - sp.sqrt(2)
    F5 = 7 * X**4 - 30 * X**2 - 2 * sp.sqrt(2) * X + 15
    for m, F, denominator in ((4, F4, 5), (5, F5, 7)):
        a = family_zeta(m, sp.Integer(2))
        Q = sum(c / a[0] * (z / sp.sqrt(2))**j for j, c in enumerate(a))
        expected = z ** (m - 1) * F.subs(X, z + 1/z) / denominator
        assert sp.expand(Q - expected) == 0
    assert [sp.sign(F4.subs(X, t)) for t in (-2, -1, 0, 2)] == [-1, 1, -1, 1]
    assert [sp.sign(F5.subs(X, t)) for t in (-2, -1, 0, 1, 2)] == [1, -1, 1, -1, 1]
    print("Initial RH cases: exact P2/P3 and trace-polynomial sign certificates F4/F5.")


def check_uniform_bounds():
    m = sp.symbols("m", integer=True, positive=True)
    c2 = (-1 + 3 / (2*m - 3)) / 2
    c3 = (-1 + 3 / (2*m - 3)) / sp.sqrt(2)
    c4 = (-3 + 6 / (2*m - 3) + 15 / ((2*m - 3)*(2*m - 5))) / 4
    formulas = {2: c2, 3: c3, 4: c4}
    for value in range(6, 21):
        a = family_zeta(value, sp.Integer(2))
        for j, formula in formulas.items():
            actual = a[j] / a[0] / 2 ** sp.Rational(j, 2)
            assert is_zero(actual - formula.subs(m, value)), (value, j)

    # These factorizations prove the bounds for all real m>=6, not just samples.
    upper = {2: -sp.Rational(1, 3), 3: -sp.sqrt(2)/3, 4: -sp.Rational(11, 21)}
    differences = {
        2: (m-6) / (3*(2*m-3)),
        3: sp.sqrt(2)*(m-6) / (3*(2*m-3)),
        4: (m-6)*(19*m-25) / (21*(2*m-5)*(2*m-3)),
    }
    for j in formulas:
        assert is_zero(upper[j] - formulas[j] - differences[j])
    t = sp.symbols("t", nonnegative=True)
    for expression in differences.values():
        numerator, denominator = sp.fraction(sp.factor(expression.subs(m, t+6)))
        assert all(c >= 0 for c in sp.Poly(numerator, t).all_coeffs())
        assert all(c > 0 for c in sp.Poly(denominator, t).all_coeffs())
    margin = sp.Rational(2, 7) - 2*sp.sqrt(2)/3
    assert is_zero(2 + 2*sum(upper.values()) - margin)
    assert margin < 0
    print("Uniform coefficient bounds: exact rational factorizations and negative center margin.")


def main():
    check_general_inversion()
    check_symbolic_family()
    check_differential_identity()
    check_initial_cases()
    check_uniform_bounds()
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
