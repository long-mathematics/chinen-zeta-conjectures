#!/usr/bin/env python3
"""Exact algebraic checks for small-parameter-rh-attempts.md.

These checks validate identities and the long lambda formula. They do not
claim a full RH proof for any of the five families.
"""

from math import comb, prod

import sympy as sp

from verify_dihedral_bounds import extremal


if not __debug__:
    raise RuntimeError("Assertions are essential; do not run Python with -O.")


def variations(signs):
    signs = [sign for sign in signs if sign]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def exact_sign(value):
    sign = sp.sign(sp.simplify(value))
    assert sign in (-1, 0, 1), value
    return int(sign)


def check_fixed_factors():
    T = sp.symbols("T")
    parameters = (
        (5, 6 - 2 * sp.sqrt(5), sp.sqrt(5)),
        (6, sp.Rational(4, 3), None),
        (8, 4 - 2 * sp.sqrt(2), sp.sqrt(2)),
        (10, 2 - 2 / sp.sqrt(5), sp.sqrt(5)),
        (12, 8 - 4 * sp.sqrt(3), sp.sqrt(3)),
    )
    for ell, q, radical in parameters:
        a = q - 1
        h = 2 * ((ell - 1) // 2) + 1
        b = ell - h
        options = {"extension": radical} if radical is not None else {"domain": sp.QQ}
        p = sp.Poly(
            sum(
                sp.Rational((-1) ** j * comb(ell, 2 * j + 1), ell)
                * a ** (-j - 1)
                * T ** (ell - 2 * j - 1)
                * (1 - T) ** (2 * j + 1)
                for j in range((ell - 1) // 2 + 1)
            ),
            T,
            **options,
        )
        denominator = sp.Poly(T**b * (1 - T) * (1 - q * T), T, **options)
        E, remainder = p.div(denominator)
        assert remainder.is_zero
        assert p.degree() == h
        assert E.degree() == h - b - 2
        assert E.gcd(E.diff()).degree() == 0
        assert E.gcd(sp.Poly(q * T**2 - 1, T, **options)).degree() == ell % 2

        # Sturm at +/- infinity is exact over the real quadratic field.
        sequence = E.sturm()
        plus = [exact_sign(poly.LC()) for poly in sequence]
        minus = [sign * (-1) ** poly.degree() for sign, poly in zip(plus, sequence)]
        assert variations(minus) - variations(plus) == E.degree()
        if ell == 5:
            c = 1 / (sp.sqrt(5) - 1)
            assert sp.simplify(E.eval(-c)) == 0
            assert sp.simplify(E.eval(c)) != 0
        print(f"ell={ell}: fixed factor degree, simplicity, real roots and circle gcd verified")


def check_mellin_symmetry():
    y, m, lam = sp.symbols("y m lambda")
    for degree in (1, 3, 5, 7, 9):
        for j in range((degree + 1) // 2):
            def term(index):
                return sp.rf(y, index) * sp.rf(y + m + 1 + index, degree - index)

            pair = sp.Poly(sp.expand(term(j) + term(degree - j)), y, m)
            reflected = sp.Poly(
                sp.expand(pair.as_expr().subs(y, -y - m - degree)), y, m
            )
            assert reflected == -pair
            assert sp.cancel(pair.as_expr().subs(y, -(m + degree) / 2)) == 0
    cubic = (
        lam * (y + m + 1) * (y + m + 2) * (y + m + 3)
        + (1 - lam) * y * (y + m + 2) * (y + m + 3)
        + (1 - lam) * y * (y + 1) * (y + m + 3)
        + lam * y * (y + 1) * (y + 2)
    )
    expected = (2 * y + m + 3) * (y * (y + m + 3) + lam * (m + 1) * (m + 2))
    assert sp.expand(cubic - expected) == 0
    print("Mellin reflection and central factor: symbolic degrees 1,3,5,7,9; cubic exact")


def fall(n, j):
    return prod(range(n - j + 1, n + 1)) if n >= j else 0


def residue_coefficient(index, g_power, pole_power):
    """Coefficient of (1+t/3)^g (1-t)^(-p) (1-t/9)^(-p)."""
    return sum(
        sp.Rational(comb(g_power, i), 3**i)
        * comb(pole_power + j - 1, j)
        * sp.Rational(comb(pole_power + index - i - j - 1, index - i - j),
                      9 ** (index - i - j))
        for i in range(min(g_power, index) + 1)
        for j in range(index - i + 1)
    )


def check_q43_extremals():
    y = sp.symbols("y")
    G = sp.Poly(1 + y**2 / 3, y)
    A = sp.Poly(y * (1 - y**2) * (1 - y**2 / 9), y)
    F = sp.Poly(1 - 5 * y**2 + sp.Rational(5, 3) * y**4 - y**6 / 27, y)
    count = 0
    for k in (2, 3, 4):
        for r in range(6):
            n, d, m = 6 + 12 * k + 2 * r, 2 * k + 2, 2 * k - 3
            W, _ = extremal(6, sp.Rational(1, 3), 1, k, r)
            coefficients = {}
            for i in range(W.degree() + 1):
                for dx, dy, scalar in ((5, 1, 1), (3, 3, -10), (1, 5, 9)):
                    if 2 * i >= dy and n - 2 * i >= dx:
                        exponent = 2 * i - dy
                        coefficients[exponent] = coefficients.get(exponent, 0) + (
                            scalar * fall(n - 2 * i, dx) * fall(2 * i, dy) * W.nth(i)
                        )
            H = sp.Poly.from_dict({(i,): c for i, c in coefficients.items()}, y)
            alpha = H.nth(m)
            assert alpha == 9 * (n - d) * fall(d, 5) * W.nth(k + 1) != 0
            prefactor = A**m * F * G**r
            base = prefactor * G**6
            beta = H.nth(m + 2) - alpha * base.nth(m + 2)
            assert H == base.mul_ground(alpha) + (prefactor * A**2).mul_ground(beta)
            actual_lambda = -beta / (48 * alpha)
            Q = residue_coefficient(k + 2, 11 - r, 2 * k + 5) / residue_coefficient(
                k + 1, 5 - r, 2 * k + 3
            )
            assert W.nth(k + 2) / W.nth(k + 1) == Q - 7 + sp.Rational(r, 3) - sp.Rational(20 * (k + 1), 9)
            U = sp.Rational(
                4320 * k**3 + 1728 * k**2 * r + 6048 * k**2 + 270 * k * r**2
                + 1458 * k * r + 3798 * k + 20 * r**3 + 75 * r**2 + 619 * r + 564,
                432 * (k - 1) * (2 * k - 1) * (5 * k + r + 2),
            )
            V = sp.Rational(
                (k + 2) * (2 * k + 3) * (5 * k + r + 1),
                48 * (k - 1) * (2 * k - 1) * (5 * k + r + 2),
            )
            assert actual_lambda == U - V * Q, (k, r)
            count += 1
    print(f"q=4/3: {count} independent extremals verify full differential identity and lambda (18)")


if __name__ == "__main__":
    check_fixed_factors()
    check_mellin_symmetry()
    check_q43_extremals()
    print("PASS: exact algebraic reductions; the remaining RH sign conditions are unproved.")
