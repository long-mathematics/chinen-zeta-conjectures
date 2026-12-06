#!/usr/bin/env python3
"""Exact audits for golden-invariant-nonexistence.md.

The all-degree proof is analytic and does not depend on this finite audit.
Arithmetic below is in QQ(sqrt(5)); no roots are approximated.  The zeta
polynomial is reconstructed from its defining triangular coefficient
equations, independently of the root-moment and differential formulas.
"""

from math import comb

import sympy as sp


if not __debug__:
    raise RuntimeError("Assertions are essential; do not run Python with -O.")

K = sp.QQ.algebraic_field(sp.sqrt(5))
ZERO, ONE = K.zero, K.one
S = K.from_sympy(1 + sp.sqrt(5))
Q = S**2
A = Q - ONE


def trim(poly):
    out = list(poly)
    while len(out) > 1 and out[-1] == ZERO:
        out.pop()
    return out


def coeff(poly, index):
    return poly[index] if 0 <= index < len(poly) else ZERO


def add(left, right):
    return trim([coeff(left, i) + coeff(right, i)
                 for i in range(max(len(left), len(right)))])


def scale(poly, factor):
    return trim([factor * value for value in poly])


def mul(left, right):
    out = [ZERO] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i+j] += x*y
    return trim(out)


def power(poly, exponent):
    out = [ONE]
    for _ in range(exponent):
        out = mul(out, poly)
    return out


G = [ONE, A]                         # t = y^2 after x = 1
F = [ONE, -10*A, 5*A*A]


def basis(n):
    """All homogeneous monomials G^r F^p of degree n, as polynomials in t."""
    return [mul(power(G, (n-5*p)//2), power(F, p))
            for p in range(n//5 + 1) if (n-5*p) % 2 == 0]


def first_weight(W):
    assert W[0] == ONE
    return 2 * next(j for j in range(1, len(W)) if W[j] != ZERO)


def zeta(n, W):
    """Invert the original defining coefficient equations, including odd i."""
    d = first_weight(W)
    c = []                           # coefficients of P(T)/(1-qT)
    for j in range(n-d+1):
        i = d+j
        weight = coeff(W, i//2) if i % 2 == 0 else ZERO
        rhs = weight / (A*comb(n, i))
        correction = sum(
            ((-1)**(j-h)*comb(i-1, j-h)*c[h] for h in range(j)), ZERO)
        c.append(rhs-correction)
    return trim([c[j] - (Q*c[j-1] if j else ZERO)
                 for j in range(len(c))])


def eval_poly(poly, x):
    out = ZERO
    for value in reversed(poly):
        out = out*x+value
    return out


def beta_moments(P):
    """Newton sums of beta=alpha^{-1}-1, from a monic polynomial."""
    D = len(P)-1
    # B(z)=(z+1)^D P(1/(z+1))/P(0), with roots beta.
    B = [sum((P[j]*comb(D-j, h) for j in range(D-h+1)), ZERO)/P[0]
         for h in range(D+1)]
    assert B[D] == ONE
    moments = [K.convert(D)]
    for k in range(1, D+1):
        value = -k*B[D-k]
        value -= sum((B[D-j]*moments[k-j] for j in range(1, k)), ZERO)
        moments.append(value)
    return moments


def normalized_laplacian(n, W):
    assert first_weight(W) >= 4
    return trim([
        (coeff(W, j)*(n-2*j)*(n-2*j-1)
         + coeff(W, j+1)*(2*j+2)*(2*j+1)/A)/(n*(n-1))
        for j in range((n-2)//2+1)])


def solve(matrix, rhs):
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    size = len(rows)
    for col in range(size):
        pivot = next(j for j in range(col, size) if rows[j][col] != ZERO)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        factor = rows[col][col]
        rows[col] = [x/factor for x in rows[col]]
        for j in range(size):
            if j != col:
                factor = rows[j][col]
                rows[j] = [x-factor*y for x, y in zip(rows[j], rows[col])]
    return [rows[j][-1] for j in range(size)]


def extremal(n):
    B = basis(n)
    size = len(B)
    matrix = [[coeff(W, j) for W in B] for j in range(size)]
    weights = solve(matrix, [ONE] + [ZERO]*(size-1))
    W = [ZERO]
    for weight, monomial in zip(weights, B):
        W = add(W, scale(monomial, weight))
    assert first_weight(W) == 2*size
    return W


def run():
    assert Q == K.from_sympy(6+2*sp.sqrt(5))
    x, y, a, T, q, h = sp.symbols("x y a T q h")
    formal_G = x*x+a*y*y
    formal_F = x**5-10*a*x**3*y*y+5*a*a*x*y**4
    lap = sp.diff(formal_F, x, 2)+sp.diff(formal_F, y, 2)/a
    norm = sp.diff(formal_F, x)**2+sp.diff(formal_F, y)**2/a
    assert sp.expand(lap) == 0
    assert sp.expand(norm-25*formal_G**4) == 0
    print("Harmonic-generator identities checked symbolically in a.")

    forms_checked = moments_checked = odd_top_moments = 0
    for n in range(2, 26):
        for W in basis(n):
            d = first_weight(W)
            P = zeta(n, W)
            D = n+2-2*d
            assert len(P)-1 == D
            assert P[0] == coeff(W, d//2)/(A*comb(n, d))
            assert eval_poly(P, ONE) == ONE
            for j in range(D//2+1):
                assert P[D-j] == S**(D-2*j)*P[j]
            forms_checked += 1
            if d == 2 and n >= 3:
                moments = beta_moments(P)
                for k in range(1, n-1, 2):
                    assert moments[k] == A**k-K.convert(n-1), (n, k)
                    moments_checked += 1
                    if n % 2 and k == n-2:
                        odd_top_moments += 1
    print(f"Defining zeta identity, degree, normalization, and positive functional "
          f"equation: {forms_checked} homogeneous basis elements, n=2,...,25.")
    print(f"Independent Newton sums: {moments_checked} odd-moment identities, "
          f"including {odd_top_moments} odd-degree final moments k=n-2.")

    transports = 0
    multiplier = [ONE/A, -2*ONE/A, Q/A]
    for initial_n in (10, 15, 20, 25):
        W = extremal(initial_n)
        n = initial_n
        while first_weight(W) >= 4:
            d = first_weight(W)
            P = zeta(n, W)
            Wstar = normalized_laplacian(n, W)
            assert Wstar[0] == ONE
            assert first_weight(Wstar) == d-2
            assert zeta(n-2, Wstar) == mul(multiplier, P)
            W, n = Wstar, n-2
            transports += 1
        assert n >= 4
    print(f"Differential zeta transport: {transports} exact steps, both parities "
          "and initial first weights four and six.")

    P2 = zeta(2, G)
    P4 = zeta(4, power(G, 2))
    assert P2 == [ONE]
    assert P4 == [ONE/3, (2*ONE-Q)/3, Q/3]
    assert eval_poly(P4, ONE/S) == -2*ONE/(3*S)
    general_P4 = (1+(2-q)*T+q*T*T)/3
    s0 = 1+sp.sqrt(3)
    assert sp.simplify(general_P4.subs(q, s0*s0)-(s0*T-1)**2/3) == 0
    # Exact checks supporting the induction for every integer n >= 6.
    assert 27 > 25
    assert sp.expand(3*(h+5)**2-(h+6)**2) == 2*h*h+18*h+39
    assert all(c > 0 for c in sp.Poly(2*h*h+18*h+39, h).all_coeffs())
    print("Quadratic exception, degree-four obstruction, sharp threshold, "
          "and all-degree induction comparisons checked exactly.")
    print("PASS: every exact check succeeded. The universal theorem is proved "
          "in the accompanying note; no finite computation substitutes for it.")


if __name__ == "__main__":
    run()
