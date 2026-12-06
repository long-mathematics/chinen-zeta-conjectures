#!/usr/bin/env python3
"""Exact checks for the third review of the remaining Chinen RH questions.

This certifies a limitation of the new order-two proof route for signed
Type III, and checks twelve actual higher-order small-parameter extremals
beyond the previous consecutive finite range. It does not prove an
unbounded-degree RH statement for any of those four families.

Run from the repository root:
  uv run --with sympy==1.14.0 --with python-flint==0.9.0 \
    python research/further-conjectures/verify_third_pass_review.py
"""

from math import comb
import sympy as sp

import verify_signed_type_iii as ternary
import verify_higher_small_parameter_obstruction as higher

if not __debug__:
    raise RuntimeError("The imported exact verifiers require assertions; do not use -O.")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def verify_ternary_operator_input():
    """The new quadratic-power input theorem cannot simply be reused."""
    n, d, weights = ternary.enumerator(1, 0)
    require((n, d) == (18, 6), "signed Type III example")
    coefficients = ternary.normal(ternary.zeta(1, 0))
    T, X = ternary.T, ternary.X
    N = len(coefficients) - 1
    weighted = ternary.normal([
        value * comb(n-2, d-2+j)
        for j, value in enumerate(coefficients)
    ])
    source = ternary.poly(weighted)

    # Independently obtain the same input by the actual differential operator.
    x, y, t = sp.symbols("x y t")
    W = sum(sp.Rational(value) * x**(n-3*j) * y**(3*j)
            for j, value in enumerate(weights) if value)
    differentiated = 2*sp.diff(W, x, y)-sp.diff(W, y, 2)
    substituted = sp.Poly(sp.expand(differentiated.subs(
        {x:1+t, y:t}, simultaneous=True)), t)
    quotient, remainder = substituted.div(sp.Poly(t**(d-2), t))
    require(remainder.is_zero and quotient.degree() == N,
            "order-two source division and degree")
    quotient = sp.Poly(quotient.as_expr()/quotient.nth(0), t)
    require(source.as_expr().subs(T,t) == quotient.as_expr(),
            "direct differentiation equals binomial-weighted zeta input")

    reciprocal, remainder = source.div(ternary.poly([1,0,-3]))
    require(remainder.is_zero, "forced signed endpoints")
    expected_trace = sp.Poly(X**3+sp.Rational(36,5)*X**2
                             +sp.Rational(36,5)*X-sp.Rational(108,5), X)
    reconstructed = sp.Poly(sp.expand(
        T**3*expected_trace.as_expr().subs(X,3*T+1/T)), T)
    require(reconstructed == reciprocal, "exact source trace")
    intervals = [(-5,-4), (-4,sp.Rational(-7,2)), (0,2)]
    for left,right in intervals:
        require(expected_trace.eval(left)*expected_trace.eval(right) < 0,
                ("strict source root signs",left,right))
    require(sp.Rational(7,2)**2 > 12 and 2**2 < 12,
            "two trace roots outside and one inside the critical interval")
    # These three disjoint sign changes exhaust a cubic's roots.
    require(ternary.trace(1,0) == sp.Poly((X+3)*(X**2-3), X, domain=sp.QQ),
            "the actual zeta trace still satisfies RH")
    print("PASS: signed Type III degree 18: direct order-two input has exactly "
          "four off-circle zeros; the actual zeta polynomial satisfies RH.", flush=True)


def verify_selected_higher_extremals():
    cases = roots = 0
    for k in (32,64):
        for ell, disc, qa, qb in (
            (8,2,4,-2), (10,5,2,higher.Q(-2,5)), (12,3,8,-4)
        ):
            higher.D = disc
            q = higher.pair(qa,qb)
            a = higher.sub(q,higher.pair(1))
            for r in (0,ell-1):
                n = ell+2*ell*k+2*r
                d = 2*k+2
                w = higher.extremal(ell,a,k,r)
                p = higher.zeta(n,d,w,q)
                require(p[0](1) == 1 and p[1](1) == 0,
                        ("zeta normalization",ell,k,r))
                reciprocal = higher.divexact(p,higher.sub(
                    higher.mul(q,(higher.T*higher.T,higher.Poly([]))),higher.pair(1)))
                wanted,found = higher.circle(reciprocal,q)
                require(wanted == found,("exhaustive validated circle count",ell,k,r,wanted,found))
                count = 2*wanted+2
                cases += 1
                roots += count
                print(f"PASS: ell={ell}, k={k}, r={r}, degree={n}: "
                      f"all {count} zeta zeros certified on the critical circle.", flush=True)
    require((cases,roots) == (12,9420), "selected finite certificate totals")
    print("PASS: 12 selected higher-degree extremals, 9420 circle zeros; "
          "C25-C27 remain open in unbounded degree.", flush=True)


if __name__ == "__main__":
    verify_ternary_operator_input()
    verify_selected_higher_extremals()
