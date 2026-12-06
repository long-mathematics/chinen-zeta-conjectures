#!/usr/bin/env python3
"""Exact fixed-q RH cutoffs for the quadratic powers (x^2+(q-1)y^2)^m.

These are quadratic powers, not Chinen's unresolved extremal q=3/2 rings.
All root certificates use integer primitive Sturm sequences and exact signs
in Q(sqrt(q)); no floating-point root approximations are used. The proof
of persistence after the first negative endpoint is in the companion note.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, isqrt
from time import perf_counter
import sympy as sp


if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")

X, T = sp.symbols("X T")
# The proposed/numerically reported value 71 at q=21/20 is one too large:
# the exact endpoint is already negative at m=71. The correct cutoff is 70.
TARGETS = {"2": 5, "3/2": 8, "11/10": 36, "21/20": 70}


def integer_sign(value) -> int:
    return 1 if value > 0 else -1 if value < 0 else 0


def quadratic_sign(a, b, q) -> int:
    """Exact sign of a+b*sqrt(q), q positive rational."""
    sa, sb = integer_sign(a), integer_sign(b)
    if not sb:
        return sa
    if not sa:
        return sb
    if sa == sb:
        return sa
    comparison = integer_sign(a * a - b * b * q)
    return sa if comparison > 0 else sb if comparison < 0 else 0


def endpoint_pair(poly: sp.Poly, side: int, q: sp.Rational):
    """Represent poly(side*2*sqrt(q)) as a+b*sqrt(q)."""
    even = sp.S.Zero
    odd = sp.S.Zero
    for (j,), coefficient in poly.terms():
        if j % 2:
            odd += side * 2 * coefficient * (4 * q) ** ((j - 1) // 2)
        else:
            even += coefficient * (4 * q) ** (j // 2)
    return even, odd


def primitive_integer(poly: sp.Poly) -> sp.Poly:
    """Multiply by a positive rational scalar, then remove positive content."""
    denominator, integral = poly.clear_denoms(convert=True)
    assert denominator > 0
    content, primitive = integral.primitive()
    assert content > 0
    return primitive.set_domain(sp.ZZ)


def primitive_sturm(poly: sp.Poly) -> list[sp.Poly]:
    """A Sturm sequence whose terms have only been rescaled positively.

    prem(A,B)=lc(B)^(deg(A)-deg(B)+1)*rem(A,B).
    Correcting the sign of this factor recovers -rem up to a positive
    multiplier. Positive contents may therefore be removed at every step.
    """
    if poly.degree() == 0:
        return [primitive_integer(poly)]
    first = primitive_integer(poly)
    second = primitive_integer(first.diff())
    sequence = [first, second]
    while second.degree() > 0:
        exponent = first.degree() - second.degree() + 1
        remainder = first.prem(second)
        if remainder.is_zero:
            break
        multiplier_sign = integer_sign(second.LC()) ** exponent
        third = primitive_integer(-multiplier_sign * remainder)
        sequence.append(third)
        first, second = second, third
    return sequence


def variations(signs: list[int]) -> int:
    filtered = [value for value in signs if value]
    return sum(a != b for a, b in zip(filtered, filtered[1:]))


def exact_circle_count(trace: sp.Poly, q: sp.Rational) -> int:
    sequence = primitive_sturm(trace)
    # All the particular positive certificates in this script are squarefree.
    assert sequence[-1].degree() == 0, ("repeated trace root", q, trace.degree())
    left = [quadratic_sign(*endpoint_pair(poly, -1, q), q) for poly in sequence]
    right = [quadratic_sign(*endpoint_pair(poly, 1, q), q) for poly in sequence]
    closed_count = variations(left) - variations(right) + (left[0] == 0)
    return closed_count


def exact_circle_certificate(trace: sp.Poly, q: sp.Rational) -> None:
    closed_count = exact_circle_count(trace, q)
    assert closed_count == trace.degree(), ("circle root count", q, trace.degree(), closed_count)


def direct_zeta(m: int, q: sp.Rational) -> sp.Poly:
    """Independent construction from the original normalized weights."""
    normalized = {
        j: sp.Rational(comb(m, j), comb(2 * m, 2 * j)) * (q - 1) ** (j - 1)
        for j in range(1, m + 1)
    }
    C = []
    for i in range(2 * m - 1):
        C.append(sum(normalized[j] * comb(i + 1, 2 * j - 1)
                     for j in range(1, min(m, (i + 2) // 2) + 1)))
    return sp.Poly(sum((C[i] - (q * C[i - 1] if i else 0)) * T**i
                       for i in range(len(C))), T, domain=sp.QQ)


def trace_to_zeta(trace: sp.Poly, m: int, q: sp.Rational) -> sp.Poly:
    return sp.Poly(sp.expand(T ** (m - 1) * trace.as_expr().subs(X, q * T + 1 / T)),
                   T, domain=sp.QQ)


def endpoint_from_trace(trace: sp.Poly, m: int, q: sp.Rational):
    """Y_m=(2m-1)q^(-(m-1)/2)F_m(2*sqrt(q)), as an exact pair."""
    a, b = endpoint_pair(trace, 1, q)
    g = m - 1
    if g % 2:
        scale = (2 * m - 1) * q ** (-(g + 1) // 2)
        return scale * b * q, scale * a
    scale = (2 * m - 1) * q ** (-g // 2)
    return scale * a, scale * b


def audit_sturm_implementation() -> None:
    # Compare every term's sign normalization with SymPy's ordinary Sturm
    # sequence for unrelated rational polynomials, including negative lc.
    examples = [X**5 - 3 * X**3 + X + 1,
                -3 * X**6 + X**5 + 7 * X**2 - 9,
                sp.Rational(2, 7) * X**4 - sp.Rational(3, 5) * X + 11]
    for expression in examples:
        custom = primitive_sturm(sp.Poly(expression, X, domain=sp.QQ))
        # Build the ordinary rational remainder chain explicitly. SymPy's
        # sturm(expression) first makes the input monic, which globally flips
        # all signs for a polynomial with negative leading coefficient.
        initial = sp.Poly(expression, X, domain=sp.QQ)
        standard = [initial, initial.diff()]
        while standard[-1].degree() > 0:
            remainder = -standard[-2].rem(standard[-1])
            if remainder.is_zero:
                break
            standard.append(remainder)
        assert len(custom) == len(standard)
        for a, b in zip(custom, standard):
            ratio = sp.Rational(a.LC(), b.LC())
            assert ratio > 0 and a.set_domain(sp.QQ) == b * ratio
    # Endpoint roots are counted with the correct closed-interval convention.
    exact_circle_certificate(sp.Poly((X**2 - 8) * X, X), sp.Rational(2))


def verify_target(q_text: str, last_good: int) -> dict:
    start = perf_counter()
    q = sp.Rational(q_text)
    assert q > 1
    trace = sp.Poly(1, X, domain=sp.QQ)  # F_1
    C_previous = sp.Poly(2, X, domain=sp.QQ)
    C_current = sp.Poly(X, X, domain=sp.QQ)
    endpoint = (sp.S.One, sp.S.Zero)  # Y_1=1
    direct_checks = 0
    for m in range(2, last_good + 2):
        C_next = sp.Poly(X, X) * C_current - q * C_previous
        numerator = 2 * m * (q - 1) * trace + C_next - q * C_current
        quotient, remainder = numerator.div(sp.Poly(X - 2, X))
        assert remainder.is_zero, ("trace division", q, m)
        trace = quotient.mul_ground(sp.Rational(1, 2 * m - 1)).set_domain(sp.QQ)
        C_previous, C_current = C_current, C_next
        assert trace.degree() == m - 1
        assert trace.LC() == sp.Rational(1, 2 * m - 1)

        a, b = endpoint
        factor = sp.Rational(m, 2 * m - 3)
        endpoint = (factor * (a + b), factor * (b + a / q) - 1)
        assert endpoint == endpoint_from_trace(trace, m, q), ("endpoint recurrence", q, m)

        if m <= 7:
            assert trace_to_zeta(trace, m, q) == direct_zeta(m, q)
            direct_checks += 1
        if m <= last_good:
            exact_circle_certificate(trace, q)
        else:
            assert quadratic_sign(*endpoint, q) == -1, ("negative endpoint", q, m)
        if m % 10 == 0 or m == last_good + 1:
            print(f"q={q}: through m={m}, elapsed {perf_counter()-start:.2f}s", flush=True)

    # Positive endpoint-recursion coefficient and negative forcing imply
    # every subsequent Y_m stays negative; that is the all-degree argument.
    result = {"q": str(q), "rh_m": f"1..{last_good}",
              "first_negative_endpoint_m": last_good + 1,
              "independent_definition_checks": direct_checks,
              "seconds": round(perf_counter() - start, 3)}
    print(result, flush=True)
    return result


def independent_endpoint_interval() -> None:
    """A second certificate for Y_71<0 using only Fraction and integer isqrt.

    No SymPy expressions, trace polynomials, or quadratic-field sign routine
    occur in this calculation. Every rounding step is outward to 40 decimals.
    """
    scale = 10**40
    q = Fraction(21, 20)
    square_root_floor = isqrt(21 * scale * scale // 20)
    sqrt_lo = Fraction(square_root_floor, scale)
    sqrt_hi = Fraction(square_root_floor + 1, scale)
    assert sqrt_lo * sqrt_lo < q < sqrt_hi * sqrt_hi
    c_lo, c_hi = 1 / sqrt_hi, 1 / sqrt_lo
    lo = hi = Fraction(1)
    for m in range(2, 72):
        factor = Fraction(m, 2 * m - 3)
        a_lo, a_hi = factor * (1 + c_lo), factor * (1 + c_hi)
        products = (a_lo * lo, a_lo * hi, a_hi * lo, a_hi * hi)
        raw_lo, raw_hi = min(products) - sqrt_hi, max(products) - sqrt_lo
        # Exact outward rounding; this bounds denominator growth as well.
        lo = Fraction((raw_lo.numerator * scale) // raw_lo.denominator, scale)
        hi = Fraction(-((-raw_hi.numerator * scale) // raw_hi.denominator), scale)
        assert lo <= hi
        if m == 70:
            assert lo > 0
    assert Fraction(-823, 1000) < lo <= hi < Fraction(-822, 1000)
    print("Independent Fraction/isqrt interval: -823/1000 < Y_71 < -822/1000 at q=21/20.")


def verify_small_q_tables() -> None:
    """Finite certificates only; no infinite-tail assertion for q<1."""
    assert direct_zeta(2, sp.Rational(1, 2)) == sp.Poly((T + 1) * (T + 2) / 6, T)
    print("Independent q=1/2,m=2 counterexample: P=(T+1)(T+2)/6; roots -1,-2.")
    for q, last_tested, expected_passes in (
        (sp.Rational(1, 2), 30, [3, 4, 5]),
        (sp.Rational(4, 5), 40, list(range(2, 30))),
    ):
        trace = sp.Poly(1, X, domain=sp.QQ)
        C_previous, C_current = sp.Poly(2, X), sp.Poly(X, X)
        passed, failed = [], []
        for m in range(2, last_tested + 1):
            C_next = sp.Poly(X, X) * C_current - q * C_previous
            numerator = 2 * m * (q - 1) * trace + C_next - q * C_current
            quotient, remainder = numerator.div(sp.Poly(X - 2, X))
            assert remainder.is_zero
            trace = quotient.mul_ground(sp.Rational(1, 2 * m - 1)).set_domain(sp.QQ)
            C_previous, C_current = C_current, C_next
            assert trace.degree() == m - 1
            if m <= 7:
                assert trace_to_zeta(trace, m, q) == direct_zeta(m, q)
            count = exact_circle_count(trace, q)
            (passed if count == m - 1 else failed).append(m)
        assert passed == expected_passes
        print({"q": str(q), "tested_m": f"2..{last_tested}",
               "RH_passes": passed, "RH_failures": failed,
               "claim_beyond_tested_range": "none"}, flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(TARGETS), help="run one fixed-q cutoff")
    parser.add_argument("--small-q", action="store_true",
                        help="also certify finite q=1/2 and q=4/5 tables, without infinite tails")
    args = parser.parse_args()
    audit_sturm_implementation()
    chosen = {args.case: TARGETS[args.case]} if args.case else TARGETS
    for q_text, last_good in chosen.items():
        verify_target(q_text, last_good)
    independent_endpoint_interval()
    if args.small_q:
        verify_small_q_tables()
    print("All fixed-q cutoff certificates passed. Infinite exclusion uses the proved endpoint recurrence.")


if __name__ == "__main__":
    main()
