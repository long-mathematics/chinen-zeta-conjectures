"""Exact algebra checks for quadratic-power-upper-envelope.md.

The companion note proves the degree-uniform theorem. This script checks
its explicit formulas without approximating any root or scanning q.
"""

from math import comb, factorial, prod

import sympy as s


if not __debug__:
    raise RuntimeError("Assertions are required; do not run with -O.")


def main():
    c = s.symbols("c")
    j = s.symbols("j", integer=True, positive=True)
    # (2j-3)!! = (2j-2)! / (2^(j-1)(j-1)!).
    double_factorial_quotient = s.factorial(2 * j - 2) / (
        2 ** (j - 1) * s.factorial(j - 1) * s.factorial(j)
    )
    catalan_quotient = s.binomial(2 * j - 2, j - 1) / (j * 2 ** (j - 1))
    assert s.simplify(double_factorial_quotient - catalan_quotient) == 0

    z = c
    for m in range(2, 13):
        z = s.expand(s.Rational(m, 2 * m - 3) * (1 + c) * z - 1)
        t = 1 / (2 * (1 + c))
        catalans = [s.Rational(comb(2 * n, n), n + 1) for n in range(m)]
        h = 2 * t * sum(catalans[n] * t**n for n in range(m))
        denominator = prod(range(1, 2 * m - 2, 2))
        a = s.Rational(factorial(m), denominator) * (1 + c) ** (m - 1)
        assert s.cancel(z - a * (1 - h) / (2 * t)) == 0
        assert z.subs(c, 1) == 2 * m - 1
        assert z.subs(c, 0) < 0
        # This is an independent algebraic check of the single-sign-change
        # alternative proof; no root-count scan is performed.
        signs = [s.sign(coef) for coef in s.Poly(z, c).all_coeffs() if coef]
        assert sum(left != right for left, right in zip(signs, signs[1:])) == 1

    eta = (s.sqrt(3) - 1) / 2
    assert s.simplify(2 * eta**2 + 2 * eta - 1) == 0
    assert s.simplify(eta ** (-2) - (4 + 2 * s.sqrt(3))) == 0
    print("PASS: symbolic factorial/Catalan identity")
    print("PASS: exact polynomial recurrence and Catalan formula for m=2,...,12")
    print("PASS: endpoint normalizations and first bound beta_2=4+2sqrt(3)")
    print("Scope: strictly decreasing necessary endpoint bounds; RH sufficiency remains open.")


if __name__ == "__main__":
    main()
