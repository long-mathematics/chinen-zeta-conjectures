"""Exact certificates for the two quadratic-power cutoffs below q=1.

Run from the repository root:
    python research/further-conjectures/verify_quadratic_power_small_q.py

The finite negative cases use Gaussian-integer evaluations of F and F'.
Positive Im(F'(z) conjugate(F(z))) at Im(z)>0 is impossible for a
real-rooted polynomial. The infinite tails are certified by the rational
geometric bounds proved in quadratic-power-small-q.md.
No floating-point arithmetic or approximate roots enter this certificate.
"""

from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Assertions are required; do not run with -O.")


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def scale(z, a):
    return a * z[0], a * z[1]


def mul(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def exact_div(z, w):
    denominator = w[0] ** 2 + w[1] ** 2
    real = z[0] * w[0] + z[1] * w[1]
    imag = z[1] * w[0] - z[0] * w[1]
    assert real % denominator == 0 and imag % denominator == 0
    return real // denominator, imag // denominator


WITNESSES = {
    Q(1, 2): (1000, [
        ((500, 20), ((6, 6),)),
        ((854, 40), ((7, 9),)),
        ((926, 40), ((10, 10),)),
        ((1164, 80), ((11, 16),)),
        ((1304, 20), ((17, 99),)),
    ]),
    Q(4, 5): (10000, [
        ((17385, 5), ((30, 34),)),
        ((17555, 5), ((35, 48),)),
        ((17715, 20), ((49, 71), (95, 118))),
        ((17790, 20), ((72, 94), (128, 449))),
        ((17720, 60), ((119, 127),)),
    ]),
}


def finite_witness(q, denominator, Z, ranges):
    """Evaluate a complete range using only Gaussian integers.

    C_m = Dickson trace polynomial, K_m=(2m-1)!! d^(m-1) F_m(Z/d),
    J_m=(2m-1)!! d^(m-2) F'_m(Z/d). The divisions below are exact
    because the trace recurrence is a polynomial identity.
    """
    requested = {m for lo, hi in ranges for m in range(lo, hi + 1)}
    assert requested and Z[1] > 0
    qd = q * denominator
    qd2 = q * denominator ** 2
    ad2 = (q - 1) * denominator ** 2
    assert qd.denominator == qd2.denominator == ad2.denominator == 1
    qd, qd2, ad2 = int(qd), int(qd2), int(ad2)
    divisor = Z[0] - 2 * denominator, Z[1]
    C0, C1 = (2, 0), Z
    Cp0, Cp1 = (0, 0), (1, 0)
    K, J, odd_factor = (1, 0), (0, 0), 1
    checked = set()
    for m in range(2, max(requested) + 1):
        C = add(mul(Z, C1), scale(C0, -qd2))
        Cp = add(add(C1, mul(Z, Cp1)), scale(Cp0, -qd2))
        source = scale(add(C, scale(C1, -qd)), odd_factor)
        Knew = exact_div(add(scale(K, 2 * m * ad2), source), divisor)
        source_prime = scale(add(Cp, scale(Cp1, -qd)), odd_factor)
        Jnew = exact_div(add(add(scale(J, 2 * m * ad2), source_prime),
                             scale(Knew, -1)), divisor)
        K, J = Knew, Jnew
        if m == 2:
            assert K == add(Z, (int((2 - q) * denominator), 0))
            assert J == (1, 0)
        if m in requested:
            # Im(J * conjugate(K)), with a positive omitted scale factor.
            numerator = J[1] * K[0] - J[0] * K[1]
            assert numerator > 0, (q, m, Z)
            checked.add(m)
        C0, C1, Cp0, Cp1 = C1, C, Cp1, Cp
        odd_factor *= 2 * m - 1
    assert checked == requested
    print(f"q={q}: exact upper-half-plane witness {Z}/{denominator} "
          f"certifies {ranges}")
    return checked


def certify_tail(q):
    if q == Q(1, 2):
        x, y = Q(1414213, 10 ** 6), Q(1, 10000)
        modulus_X_upper, discriminant_sqrt_upper = Q(283, 200), Q(17, 1000)
        dlow, dup, clow = Q(1, 2), Q(3, 5), Q(1, 12)
        rbound, blower, deltalow, Alow = Q(18, 25), Q(17, 20), Q(1, 60), Q(2, 5)
        lam, M = Q(72, 85), 100
        e0_coefficient, e1_coefficient = Q(1700, 13), Q(105400, 13)
        Lslope, Lconstant = 2, 14
        imaginary_lower = Q(25 * M - 1271, 90000)
    elif q == Q(4, 5):
        x, y = Q(1788854, 10 ** 6), Q(1, 100000)
        modulus_X_upper, discriminant_sqrt_upper = Q(179, 100), Q(1, 100)
        dlow, dup, clow = Q(1, 5), Q(11, 50), Q(11, 1000)
        rbound, blower, deltalow, Alow = Q(9, 10), Q(47, 50), Q(1, 200), Q(1, 5)
        lam, M = Q(45, 47), 450
        e0_coefficient, e1_coefficient = Q(2350), Q(481750)
        Lslope, Lconstant = 5, 105
        imaginary_lower = Q(M - 399, 4840)
    else:
        raise ValueError(q)
    a = 1 - q
    d2 = (2 - x) ** 2 + y ** 2
    c2 = (1 + q - x) ** 2 + y ** 2
    discriminant_real = x * x - y * y - 4 * q
    discriminant_imag = 2 * x * y
    assert x * x + y * y <= modulus_X_upper ** 2
    # |X^2-4q| <= |Re|+|Im|, so its square root has the indicated bound.
    assert abs(discriminant_real) + abs(discriminant_imag) <= discriminant_sqrt_upper ** 2
    assert (modulus_X_upper + discriminant_sqrt_upper) / 2 <= rbound < 1
    assert dlow ** 2 <= d2 <= dup ** 2
    assert c2 >= clow ** 2
    assert a * a >= blower ** 2 * d2
    assert abs(discriminant_imag) >= deltalow ** 2
    assert 4 * c2 >= Alow ** 2 * a * d2
    assert lam == rbound / blower < 1
    assert e0_coefficient == 4 / (dlow * Alow * (1 - lam))
    assert e1_coefficient == e0_coefficient * (1 / dlow + 1 / deltalow)
    assert Lslope >= 1 / dlow
    assert Lconstant >= 1 / dlow + 1 / clow
    assert imaginary_lower == y * ((M + 1) / dup ** 2 - 1 / clow ** 2)
    e0 = e0_coefficient * lam ** (M + 1) / (2 * M + 1)
    e1 = e1_coefficient * lam ** (M + 1)
    Lbound = Lslope * M + Lconstant
    assert 0 < e0 < Q(1, 2)
    assert e1 + Lbound * e0 < imaginary_lower * (1 - e0)
    # This proves that (Lslope*m+Lconstant)/(2m+1) decreases in m.
    # Hence the logarithmic error bound decreases after M, while the
    # displayed positive imaginary lower bound strictly increases.
    assert Lslope - 2 * Lconstant < 0
    print(f"q={q}: all rational tail inequalities passed at m={M}; "
          "monotonicity proves every larger degree.")
    return M


def main():
    for q, (denominator, points) in WITNESSES.items():
        covered = set()
        for Z, ranges in points:
            checked = finite_witness(q, denominator, Z, ranges)
            assert not (covered & checked)
            covered |= checked
        threshold = certify_tail(q)
        first = 6 if q == Q(1, 2) else 30
        assert covered == set(range(first, threshold))
        print(f"PASS: q={q}, every m>={first} has a nonreal trace root.")
    print("The affirmative finite ranges are certified separately by the trace Sturm verifier.")


if __name__ == "__main__":
    main()
