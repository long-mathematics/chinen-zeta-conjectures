#!/usr/bin/env python3
"""Exact audit of the all-degree q>1 quadratic-power RH classification.

The accompanying proof supplies all unbounded quantifiers. This program
audits the new order-two differential identity and inverse-binomial
transform against the defining zeta equations, then checks representative
root configurations and all four formerly tabulated q>1 cutoffs.
"""

from math import comb, factorial
from fractions import Fraction
import sympy as sp

if not __debug__:
    raise RuntimeError("Imported exact verifiers require assertions; do not use -O.")

from verify_quadratic_power_thresholds import (
    exact_circle_count, endpoint_pair, primitive_sturm,
    quadratic_sign, variations,
)

x, y, t, T, z, X, q, s = sp.symbols("x y t T z X q s")


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def defining_zeta(m):
    """Solve the original coefficient equations, without the new operator."""
    n = 2 * m
    coefficients = []
    for k in range(n - 1):
        i = k + 2
        normalized = (
            sp.Rational(comb(m, i // 2), comb(n, i)) * (q - 1) ** (i // 2 - 1)
            if i % 2 == 0 else 0
        )
        known = sum(
            coefficients[j] * sum(
                (-1) ** r * comb(i - 1, r) * q ** (k - j - r)
                for r in range(k - j + 1)
            )
            for j in range(k)
        )
        coefficients.append(sp.expand(normalized - known))
    return sp.Poly(sum(a * T**j for j, a in enumerate(coefficients)), T)


def transformed_zeta(m):
    n = 2 * m - 2
    input_poly = sp.Poly(
        (1 + 2*t + q*t*t) ** (m-2)
        * (1 + 2*(m-(m-1)*q)*t + q*t*t), t,
    )
    return sp.Poly(sum(
        input_poly.nth(j) * T**j / ((2*m-1)*comb(n, j))
        for j in range(n+1)
    ), T)


def verify_identities():
    identity_cases = 0
    for m in range(2, 11):
        G = x*x + (q-1)*y*y
        W = G**m
        differentiated = (q-1)*sp.diff(W,x,y) - sp.diff(W,y,2)
        expected = -2*m*(q-1)*G**(m-2)*(G-2*(m-1)*(q-1)*y*(x-y))
        require(sp.expand(differentiated-expected) == 0, ("differential",m))
        original, transformed = defining_zeta(m), transformed_zeta(m)
        require(original == transformed, ("independent zeta comparison",m))
        require(original.degree() == 2*m-2, ("degree",m))
        require(original.nth(0) == sp.Rational(1,2*m-1), ("constant",m))
        require(sp.expand(original.eval(1)-1) == 0, ("normalization",m))
        reciprocal = sp.expand(q**(m-1)*T**(2*m-2)*original.as_expr().subs(T,1/(q*T)))
        require(sp.expand(original.as_expr()-reciprocal) == 0, ("functional equation",m))
        identity_cases += 1

    require(sp.expand((1-T)*((q-1)*T-(1-T))+(1-T)*(1-q*T)) == 0,
            "operator symbol cancels both zeta poles")

    beta_cases = 0
    for m in range(2,6):
        Vh = (1-t)**2 + 2*z*t*(1-t)/s + z*z*t*t
        B = 2*(m-(m-1)*s*s)/s
        Hh = (1-t)**2 + B*z*t*(1-t) + z*z*t*t
        integrand = sp.Poly(sp.expand(Vh**(m-2)*Hh),t)
        integrated = sum(a/sp.Integer(j+1) for (j,),a in integrand.terms())
        target = transformed_zeta(m).as_expr().subs({q:s*s,T:z/s}, simultaneous=True)
        require(sp.expand(integrated-target) == 0, ("independent beta integration",m))
        beta_cases += 1

    q0 = 4+2*sp.sqrt(3)
    p2 = transformed_zeta(2).as_expr().subs(q,q0)
    require(sp.simplify(p2-((1+sp.sqrt(3))*T-1)**2/3) == 0,
            "exact first upper boundary")
    print(f"PASS: {identity_cases} symbolic differential/defining-zeta/transform comparisons.")
    print(f"PASS: {beta_cases} independent symbolic beta integrals and exact m=2 boundary.")


def trace_sequence(parameter, last):
    F = sp.Poly(1,X,domain=sp.QQ)
    Cprev, C = sp.Poly(2,X), sp.Poly(X,X)
    for m in range(2,last+1):
        Cnext = sp.Poly(X,X)*C-parameter*Cprev
        numerator = 2*m*(parameter-1)*F+Cnext-parameter*C
        quotient,remainder = numerator.div(sp.Poly(X-2,X))
        require(remainder.is_zero, ("exact trace division",parameter,m))
        F = quotient.mul_ground(sp.Rational(1,2*m-1)).set_domain(sp.QQ)
        Cprev,C = C,Cnext
        yield m,F


def verify_root_configurations():
    count = 0
    for parameter in map(sp.Rational, ("5/4","3/2","2","3","8","10")):
        for m,F in trace_sequence(parameter,12):
            chain = primitive_sturm(F)
            require(chain[-1].degree() == 0, ("representative squarefreeness",parameter,m))
            signs_left = [quadratic_sign(*endpoint_pair(p,-1,parameter),parameter) for p in chain]
            signs_right = [quadratic_sign(*endpoint_pair(p,1,parameter),parameter) for p in chain]
            require(signs_left[0] != 0 and signs_right[0] != 0,
                    ("representative avoids boundary",parameter,m))
            minus_infinity = [(-1)**p.degree() * sp.sign(p.LC()) for p in chain]
            plus_infinity = [sp.sign(p.LC()) for p in chain]
            all_real = variations(minus_infinity)-variations(plus_infinity)
            left_out = variations(minus_infinity)-variations(signs_left)
            right_out = variations(signs_right)-variations(plus_infinity)
            circle_count = exact_circle_count(F,parameter)
            require(all_real == m-1, ("all trace roots real",parameter,m))
            require(left_out == 0, ("no negative exceptional pair",parameter,m))
            require(right_out in (0,1), ("at most one positive exceptional pair",parameter,m))
            require(circle_count == m-1-right_out, ("exhaustive trace count",parameter,m))
            require((signs_right[0] > 0) == (right_out == 0),
                    ("endpoint equivalence",parameter,m))
            count += 1
    print(f"PASS: {count} exact Sturm audits of the complete root configuration, on both sides of the endpoint.")


def sign_pair(a,b,parameter):
    """Independent Fraction sign for a+b*sqrt(parameter)."""
    if b == 0:
        return (a>0)-(a<0)
    if a == 0:
        return (b>0)-(b<0)
    if (a>0) == (b>0):
        return (a>0)-(a<0)
    difference = a*a-b*b*parameter
    return ((a>0)-(a<0))*((difference>0)-(difference<0))


def verify_cutoffs():
    for parameter,last_good in ((Fraction(2),5),(Fraction(3,2),8),
                                (Fraction(11,10),36),(Fraction(21,20),70)):
        a,b = Fraction(1),Fraction(0)
        for m in range(2,last_good+2):
            factor = Fraction(m,2*m-3)
            a,b = factor*(a+b),factor*(b+a/parameter)-1
            require(sign_pair(a,b,parameter) == (1 if m<=last_good else -1),
                    ("exact endpoint cutoff",parameter,m))
        print(f"PASS: q={parameter}: RH exactly for 2<=m<={last_good}; endpoint is negative at m={last_good+1}.")


def verify_asymptotic_constant():
    for j in range(100):
        cj = Fraction(comb(2*j,j), (j+1)*4**j)
        cnext = Fraction(comb(2*j+2,j+1), (j+2)*4**(j+1))
        require(cj == 2*(j+1)*cj-2*(j+2)*cnext,
                ("Catalan telescoping",j))
    lo = Fraction(85403265659819698978463,10**23)
    hi = Fraction(85403265659819698978465,10**23)
    cutoff = 40
    lower_sum = sum(lo**k/Fraction(factorial(k)*(2*k-1)) for k in range(1,cutoff+1))
    upper_sum = sum(hi**k/Fraction(factorial(k)*(2*k-1)) for k in range(1,cutoff+1))
    # For 0<a<1, successive tail terms have ratio <1/(cutoff+2).
    first_tail = lo**(cutoff+1)/Fraction(factorial(cutoff+1)*(2*cutoff+1))
    tail_bound = first_tail*Fraction(cutoff+2,cutoff+1)
    require(lower_sum+tail_bound < 1 < upper_sum,
            "strict rational enclosure of the limiting constant")
    print("PASS: Catalan telescoping and exact enclosure 0.85403265659819698978463 < A < 0.85403265659819698978465.")


def main():
    verify_identities()
    verify_root_configurations()
    verify_cutoffs()
    verify_asymptotic_constant()
    print("All upper-side classification audits passed. Infinite degree and real-parameter coverage are supplied by the proof.")


if __name__ == "__main__":
    main()
