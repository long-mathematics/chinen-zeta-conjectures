#!/usr/bin/env python3
"""Exact checks of the general RH criterion, including its boundary cases.

The all-degree theorem is proved in general-rh-criterion.md. These checks
exercise coefficient inversion independently of that formula, both
MacWilliams signs and both zeta-degree parities, q below and above one,
nonreal input, repeated roots, and repeated critical endpoints.

Dependencies: SymPy and the standard library. No numerical roots are used.
All checks remain active under python -O.
"""

from itertools import combinations
from math import comb

import sympy as sp


T, z, X, x, y = sp.symbols("T z X x y")


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def choose(n, k):
    return sp.Integer(comb(n, k)) if 0 <= k <= n else sp.S.Zero


def direct_inverse(weights, n, d, q):
    """Solve the defining triangular coefficient equations, one at a time."""
    coeffs = []
    for j in range(n - d + 1):
        rhs = weights[d + j] / ((q - 1) * choose(n, d + j))
        for i, p_i in enumerate(coeffs):
            r = j - i
            rhs -= p_i * sum(
                (-1) ** ell * choose(d + j - 1, ell) * q ** (r - ell)
                for ell in range(r + 1)
            )
        coeffs.append(sp.expand(rhs))
    return coeffs


def closed_inverse(weights, n, d, q):
    return [
        sp.expand(sum(
            weights[i] / ((q - 1) * choose(n, i))
            * (choose(k + d - 1, i - 1) - q * choose(k + d - 2, i - 1))
            for i in range(d, min(n, d + k) + 1)
        ))
        for k in range(n - d + 1)
    ]


def moments(poly, order):
    """Newton identities, with multiplicity, through the required order."""
    poly = sp.Poly(poly, X).monic()
    g = poly.degree()
    coeffs = poly.all_coeffs()
    result = [sp.Integer(g)]
    for k in range(1, order + 1):
        value = sum(coeffs[j] * result[k - j] for j in range(1, min(g, k - 1) + 1))
        if k <= g:
            value += k * coeffs[k]
        result.append(sp.expand(-value))
    return result


def is_psd(matrix):
    """All principal minors, not just the leading principal minors."""
    for size in range(1, matrix.rows + 1):
        for indices in combinations(range(matrix.rows), size):
            value = sp.factor(matrix.extract(indices, indices).det())
            require(value.is_real is True, "A matrix minor is not real")
            if value < 0:
                return False
    return True


def criterion(P, q, epsilon):
    P = sp.Poly(P, T)
    if any(c.is_real is not True for c in P.all_coeffs()):
        return False
    M = P.degree()
    Q = sp.Poly(P.as_expr().subs(T, z / sp.sqrt(q)), z)
    require(Q.nth(0) != 0, "Unexpected zero constant coefficient")
    require(all(Q.nth(j) == epsilon * Q.nth(M - j) for j in range(M + 1)),
            "Functional equation failed")
    B = (z - 1) ** ((1 - epsilon) // 2) * (z + 1) ** ((1 - epsilon * (-1) ** M) // 2)
    R, remainder = sp.div(Q, sp.Poly(B, z))
    require(remainder.is_zero, "Forced endpoint factor missing")
    require(R.degree() % 2 == 0, "Trace degree is not integral")
    g = R.degree() // 2
    if g == 0:
        return True
    C = [sp.Integer(2), X]
    for j in range(2, g + 1):
        C.append(sp.expand(X * C[-1] - C[-2]))
    F = sp.expand(R.nth(g) + sum(R.nth(g + j) * C[j] for j in range(1, g + 1)))
    require(sp.expand(z ** g * F.subs(X, z + 1 / z) - R.as_expr()) == 0,
            "Trace reconstruction failed")
    sums = moments(F, 2 * g)
    H = sp.Matrix(g, g, lambda i, j: sums[i + j])
    K = sp.Matrix(g, g, lambda i, j: 4 * sums[i + j] - sums[i + j + 2])
    return is_psd(H) and is_psd(K)


def weight_from_zeta(P, q, n):
    """Recover the d=2 enumerator from the original coefficient identity."""
    polynomial = sp.Poly(P, T)
    W = x ** n
    for i in range(2, n + 1):
        coefficient = sum(
            polynomial.nth(j) * sum(
                (-1) ** ell * choose(i - 1, ell) * q ** (i - 2 - j - ell)
                for ell in range(i - 1 - j)
            )
            for j in range(min(polynomial.degree(), i - 2) + 1)
        )
        W += (q - 1) * choose(n, i) * coefficient * x ** (n - i) * y ** i
    return sp.expand(W)


def main():
    inversion_cases = 0
    for n in range(2, 11):
        for d in range(2, n + 1):
            for q in (sp.Rational(4, 9), sp.Rational(9, 4)):
                weights = {i: sp.Integer(i * i + n) + sp.I * (i - d) for i in range(d, n + 1)}
                require(direct_inverse(weights, n, d, q) == closed_inverse(weights, n, d, q),
                        f"Coefficient inversion failed at {(n, d, q)}")
                inversion_cases += 1
    print(f"PASS: {inversion_cases} independent exact coefficient-inversion comparisons.")

    # Each outcome follows directly from the displayed trace factors.
    trace_cases = [
        (sp.Integer(1), True, "constant trace"),
        (X, True, "one interior root"),
        ((X + 2) ** 2 * X * (X - 2) ** 2, True, "repeated interval endpoints"),
        ((X - 1) ** 3 * (X + 1), True, "repeated interior root"),
        ((X - 3) * (X + 1), False, "real root outside interval"),
        ((X ** 2 + 1) * (X - 1), False, "nonreal conjugate pair"),
        ((X ** 2 + 1) ** 2, False, "repeated nonreal pair"),
    ]
    endpoint_cases = [
        (sp.Integer(1), 1),
        (z + 1, 1),
        (z - 1, -1),
        (z ** 2 - 1, -1),
    ]
    criterion_cases = 0
    for F, expected, label in trace_cases:
        g = sp.degree(F, X)
        R = sp.expand(z ** g * F.subs(X, z + 1 / z))
        for B, epsilon in endpoint_cases:
            Q = sp.expand(B * R)
            for q in (sp.Rational(4, 9), sp.Rational(9, 4)):
                P = sp.expand(Q.subs(z, sp.sqrt(q) * T) / Q.subs(z, sp.sqrt(q)))
                require(criterion(P, q, epsilon) == expected, f"Criterion failed: {label}")
                criterion_cases += 1
    print(f"PASS: {criterion_cases} exact matrix tests cover both signs, both parities, both q ranges,")
    print("      repeated roots, extra forced endpoints, and independent known outcomes.")

    # This complex reciprocal polynomial satisfies normalization and duality,
    # but is correctly rejected by the necessary reality condition.
    for q in (sp.Rational(4, 9), sp.Rational(9, 4)):
        Q = z ** 2 + sp.I * z + 1
        P = sp.expand(Q.subs(z, sp.sqrt(q) * T) / Q.subs(z, sp.sqrt(q)))
        require(sp.simplify(P.subs(T, 1)) == 1, "P(1) normalization failed")
        require(not criterion(P, q, 1), "Nonreal input was accepted")
        W = weight_from_zeta(P, q, 4)
        transformed = W.subs({x: (x + (q - 1) * y) / sp.sqrt(q),
                              y: (x - y) / sp.sqrt(q)}, simultaneous=True)
        require(sp.simplify(transformed - W) == 0, "Complex example is not invariant")
    print("PASS: nonreal normalized invariant examples are rejected for q below and above one.")
    print("The proof in general-rh-criterion.md supplies the all-degree theorem.")


if __name__ == "__main__":
    main()
