#!/usr/bin/env python3
"""Exact checks for kernel-powers.md; these do not replace its uniform proof.

The checks independently reconstruct Chinen's original coefficient identity,
verify q-reciprocity, and use exact Sturm signs at +/-2*sqrt(q) to certify
circle roots. No floating-point roots or tolerance tests are used.
"""

from __future__ import annotations

from math import comb
import argparse
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")


y, t, s = sp.symbols("y t s")


def sign_rational(a: sp.Rational) -> int:
    return 1 if a > 0 else -1 if a < 0 else 0


def sign_quadratic(a: sp.Rational, b: sp.Rational, q: sp.Rational) -> int:
    """Sign of a + b*sqrt(q), with q positive rational, without approximation."""
    sa, sb = sign_rational(a), sign_rational(b)
    if not sb:
        return sa
    if not sa:
        return sb
    if sa == sb:
        return sa
    comparison = sign_rational(a * a - b * b * q)
    return sa if comparison > 0 else sb if comparison < 0 else 0


def sign_at_boundary(p: sp.Poly, side: int, q: sp.Rational) -> int:
    """Exact sign at side*2*sqrt(q), for a rational polynomial."""
    a = sp.S.Zero
    b = sp.S.Zero
    for (j,), coefficient in p.terms():
        if j % 2:
            b += side * 2 * coefficient * (4 * q) ** ((j - 1) // 2)
        else:
            a += coefficient * (4 * q) ** (j // 2)
    return sign_quadratic(a, b, q)


def variations(signs: list[int]) -> int:
    nonzero = [a for a in signs if a]
    return sum(a != b for a, b in zip(nonzero, nonzero[1:]))


def bounded_real_count(p: sp.Poly, q: sp.Rational) -> int:
    """Roots in [-2*sqrt(q),2*sqrt(q)], counted with multiplicity."""
    if p.degree() <= 0:
        return 0
    total = 0
    for factor, multiplicity in p.sqf_list()[1]:
        sturm = [sp.Poly(a, s, domain=sp.QQ) for a in sp.sturm(factor.as_expr(), s)]
        left = [sign_at_boundary(a, -1, q) for a in sturm]
        right = [sign_at_boundary(a, 1, q) for a in sturm]
        # Sturm's variation difference counts (left,right]; add a left root.
        count = variations(left) - variations(right) + (left[0] == 0)
        total += multiplicity * count
    return total


def reduced_zeta(weight: sp.Expr, n: int, m: int) -> sp.Poly:
    """Construct by the shifted-variable formula, then check the ORIGINAL identity."""
    # weight is W(1,y). Homogeneity gives W(1+t,t).
    original = sp.Poly(weight, y, domain=sp.QQ)
    shifted = sp.Poly(
        sum(a * (1 + t) ** (n - j) * t**j for (j,), a in original.terms()),
        t,
        domain=sp.QQ,
    )
    assert all(shifted.nth(j) == 0 for j in range(m))
    N = n - 2 * m
    assert shifted.degree() == m + N
    coefficients = [shifted.nth(m + j) / comb(n, m + j) for j in range(N + 1)]
    result = sp.Poly.from_list(list(reversed(coefficients)), t, domain=sp.QQ)

    # Check x^(n-j)y^j in [T^(n-m)] Z(T)(xT+y(1-T))^n = W(x,y).
    # This coefficient calculation uses W's original monomials, not its shift.
    for j in range(n + 1):
        value = sp.S.Zero
        if j >= m:
            for i in range(min(N, j - m) + 1):
                k = j - m - i
                value += coefficients[i] * (-1) ** k * comb(j, k)
            value *= comb(n, j)
        assert value == original.nth(j), ("defining identity", n, m, j, value)
    assert result.degree() + 2 <= n - m
    return result


def circle_certificate(zeta: sp.Poly, q: sp.Rational) -> None:
    """Reduce a reciprocal polynomial to the real variable s=T^-1+qT."""
    N = zeta.degree()
    assert N % 2 == 0
    g = N // 2
    assert zeta.nth(0) != 0
    for j in range(N + 1):
        assert zeta.nth(N - j) == q ** (g - j) * zeta.nth(j), ("reciprocity", N, j)

    # C_k(T^-1+qT)=T^-k+q^k*T^k.
    c_previous, c_current = sp.Poly(2, s), sp.Poly(s, s)
    real_poly = sp.Poly(zeta.nth(g), s, domain=sp.QQ)
    for k in range(1, g + 1):
        real_poly += zeta.nth(g - k) * c_current
        c_previous, c_current = c_current, sp.Poly(s, s) * c_current - q * c_previous
    assert real_poly.degree() == g
    assert bounded_real_count(real_poly, q) == g, ("circle certificate", q, N)


def check_case(family: str, m: int, v: int = 0, w: int = 0, q=2) -> None:
    q = sp.Rational(q)
    if family == "binary":
        weight = (y * (1 - y**2)) ** m * (1 + y**2) ** v * (1 + 14 * y**4 + y**8) ** w
        n = 4 * m + 2 * v + 8 * w
        q = sp.Rational(2)
    elif family == "ternary":
        weight = (y * (1 - y**3)) ** m
        n = 4 * m
        q = sp.Rational(3)
    elif family == "u_product":
        weight = (y * (1 - y)) ** m * (1 + (q - 1) * y**2) ** v
        n = 2 * m + 2 * v
    else:
        raise ValueError(family)
    circle_certificate(reduced_zeta(sp.expand(weight), n, m), q)


def mellin_polynomial(m: int, B: sp.Poly) -> sp.Poly:
    degree = B.degree()
    return sp.Poly(
        sum(B.nth(l) * sp.rf(y, l) * sp.rf(y + m + l + 1, degree - l) for l in range(degree + 1)),
        y,
        domain=sp.QQ,
    )


def audit_mellin_recurrence() -> int:
    count = 0
    # Rational parameters test the general lemma independently of the special pair.
    for m in (0, 2, 5):
        B = sp.Poly(1, t)
        old = sp.Poly(1, y)
        for alpha in (sp.Rational(1, 3), sp.Rational(2), sp.Rational(7, 2), sp.Rational(1)):
            degree = B.degree()
            B *= sp.Poly(1 + alpha * t, t)
            direct = mellin_polynomial(m, B)
            recurrence = sp.Poly((y + m + degree + 1) * old.as_expr() + alpha * y * old.as_expr().subs(y, y + 1), y, domain=sp.QQ)
            assert direct == recurrence
            assert direct.count_roots(-m - degree - 1, 0) == degree + 1
            assert sp.gcd(direct, direct.diff()).degree() == 0
            old = direct
            count += 1
    for m in (2, 3, 7):
        for w in range(1, 6):
            B = sp.Poly((1 + 14 * t + t**2) ** w, t)
            M = mellin_polynomial(m, B)
            assert M.count_roots(-m - 2 * w, 0) == 2 * w
            assert M.eval(-m - 2 * w) != 0 and M.eval(0) != 0
            assert sp.gcd(M, M.diff()).degree() == 0
            count += 1
    return count


def audit_euler_indices() -> int:
    count = 0
    for m in range(2, 15):
        for v in range(12):
            for w in range(8):
                L = 4 * m + 2 * v + 8 * w
                removed = {v + 1 + 4 * r for r in range(m + 2 * w + 1)}
                assert len(removed) == m + 2 * w + 1
                assert min(removed) >= 1 and max(removed) <= L + 1
                J = set(range(1, L + 2)) - removed
                assert len(J) + 2 * w == L - m
                used = set()
                for h in sorted(J):
                    for j in range(1, h):
                        assert j in used or (j - v - 1) % 4 == 0
                    used.add(h)
                for j in range(1, L + 2):
                    assert j in used or (j - v - 1) % 4 == 0
                assert 4 * m + v + 8 * w + 1 <= L + 1 < L + 2
                count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="add larger mixed-product certificates")
    args = parser.parse_args()

    # Sanity-check the exact endpoint and multiplicity conventions of our Sturm wrapper.
    assert bounded_real_count(sp.Poly((s**2 - 8) ** 2 * s, s), sp.Rational(2)) == 5
    assert bounded_real_count(sp.Poly(s**2 - 9, s), sp.Rational(2)) == 0
    assert bounded_real_count(sp.Poly((s - 4) ** 3 * (s + 4), s), sp.Rational(4)) == 4

    cases = 0
    for m in range(2, 10):
        check_case("binary", m)                 # f_m
        check_case("binary", m, v=m)            # g_m=f_m*Phi^m
        check_case("ternary", m)                # h_m
        cases += 3
    for m, v, w in ((2, 0, 1), (2, 1, 2), (3, 2, 1), (3, 3, 2), (4, 0, 3), (5, 4, 1), (2, 5, 3)):
        check_case("binary", m, v, w)
        cases += 1
    for q in (sp.Rational(5, 4), sp.Rational(2), sp.Rational(3), sp.Rational(4)):
        for m, v in ((2, 0), (2, 1), (3, 4), (5, 7)):
            check_case("u_product", m, v=v, q=q)
            cases += 1
    if args.extended:
        for m, v, w in ((2, 0, 5), (2, 4, 4), (3, 7, 3), (7, 2, 4)):
            check_case("binary", m, v, w)
            cases += 1
    print(f"Original-definition, reciprocity, and exact Sturm circle checks: {cases} passed", flush=True)
    print(f"Mellin recurrence and exact root-location checks: {audit_mellin_recurrence()} passed", flush=True)
    print(f"Euler index/decay bookkeeping cases: {audit_euler_indices()} passed", flush=True)
    print("All checks passed. Unbounded parameters are justified by the proof, not by this finite run.")


if __name__ == "__main__":
    main()
