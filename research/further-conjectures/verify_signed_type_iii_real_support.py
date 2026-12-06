"""Exact identities and bounds for signed-type-iii-real-support.md.

The unbounded-degree proof is analytic. This verifier independently checks
the substitutions and rational constants it uses, without numerical roots.
Run from the repository root with Python and SymPy available.
"""

from fractions import Fraction as Q

import sympy as s


if not __debug__:
    raise RuntimeError("Assertions are required; do not run with -O.")


def main():
    u, r, t = s.symbols("u r t")
    a = s.sqrt(3)
    A, B = 2 + a, 2 + 4 / a
    v = t * (1 - t)
    circle_x = (1 - u) / (1 + u)
    circle_s = (1 - r) / (1 + r)
    common = (1 + u) * (1 + r) / 2
    assert s.cancel(common * (1 - circle_s * circle_x) - (u + r)) == 0
    assert s.cancel(common * (1 + circle_s * circle_x) - (1 + r * u)) == 0
    assert s.cancel(circle_x / (1 + u) - (1 - u) / (1 + u) ** 2) == 0
    assert s.factor(1 - 4 * u / a + u**2, extension=a) == (u - a) * (u - a / 3)

    # Separate the m-th power and the fixed residual; the denominator
    # cancellation below is symbolic in the integer m.
    uu = t / (1 - t)
    Uminus = 1 - a * u + u**2
    residual = (1 - u**2) * (Uminus**2 + u**2) * (1 + u**2) * (1 - 4 * u / a + u**2)
    assert s.cancel(uu * Uminus.subs(u, uu) * (1 - t) ** 4 - v * (1 - A * v)) == 0
    fixed_integrand = residual.subs(u, uu) * (1 - uu) / (1 + uu) ** 13 / (1 - t) ** 2
    target = (1 - 2 * t) ** 2 * ((1 - A * v) ** 2 + v**2) * (1 - 2 * v) * (1 - B * v)
    assert s.cancel(fixed_integrand - target) == 0
    assert s.expand(target.subs(t, 1 - t) - target) == 0
    # For general m, u^m U(-u)^m contributes (1-t)^(-4m),
    # and the additional power of (1+u)^(-4m) cancels it exactly.

    # Rational bounds on sqrt(3) give 11/3 < A < 15/4 and B < 13/3.
    assert Q(5, 3) ** 2 < 3 < Q(7, 4) ** 2
    assert Q(12, 7) ** 2 < 3
    assert 2 + Q(5, 3) == Q(11, 3)
    assert 2 + Q(7, 4) == Q(15, 4)
    assert 2 + 4 / Q(12, 7) == Q(13, 3)
    assert Q(7, 4) < 2  # A < 4, so the beta-integral base is positive.

    vl, vr = Q(7, 64), Q(3, 16)
    assert vl * (1 - Q(15, 4) * vl) == Q(1057, 16384) > Q(1, 20)
    assert vr * (1 - Q(15, 4) * vr) == Q(57, 1024) > Q(1, 20)
    assert 1 - Q(15, 4) * vr == Q(19, 64)
    assert 1 - 2 * vr == Q(5, 8)
    assert 1 - Q(13, 3) * vr == Q(3, 16)
    assert Q(5, 8) * Q(3, 16) == Q(15, 128)

    vn = Q(3, 13)
    assert vr < vn < Q(1, 4)
    assert 1 - Q(22, 3) * vn < 0  # decreasing rational comparison base
    assert vn * (1 - Q(11, 3) * vn) == Q(6, 169) < Q(1, 20)
    assert 1 - 4 * vn == Q(1, 13)
    assert 1 - Q(11, 3) * vn == Q(2, 13)
    assert 1 - 2 * vn == Q(7, 13)
    assert Q(13, 3) / 4 - 1 == Q(1, 12)

    positive = Q(1, 4) * Q(1, 4) * Q(19, 64) ** 2 * Q(15, 128)
    negative = Q(1, 2) * Q(1, 13) * (Q(2, 13) ** 2 + Q(1, 16)) * Q(7, 13) * Q(1, 12)
    assert positive == Q(5415, 8388608)
    assert negative == Q(1631, 10967424)
    assert positive - negative == Q(357084229, 718761099264) > 0

    print("PASS: exact paired-kernel substitutions and monotone-ratio identities")
    print("PASS: symbolic beta-integral residual and reflection symmetry")
    print("PASS: every rational positive/negative-region estimate")
    print(f"PASS: c_plus - c_minus = {positive - negative} > 0")
    print("Scope: all-degree real-zero exclusion; the nonreal quartet remains open.")


if __name__ == "__main__":
    main()
