#!/usr/bin/env python3
"""Independent exact check of Chinen's binomial-moment determinant.

The all-degree proof is in determinant-chebyshev.md. This check constructs
the matrix from its definition, independently of the harmonic-basis proof.
"""

import argparse

import sympy as sp


def verify(max_n: int) -> None:
    q = sp.symbols("q")
    # K_s(q) = q^(s/2) T_s(q^(-1/2)), represented without radicals.
    chebyshev = [sp.Poly(1, q), sp.Poly(1, q)]
    for n in range(2, max_n + 1):
        chebyshev.append(2 * chebyshev[-1] - sp.Poly(q, q) * chebyshev[-2])

    previous = None
    product = sp.Poly(1, q)
    for n in range(max_n + 1):
        matrix = sp.Matrix(
            n + 1,
            n + 1,
            lambda nu, i: sp.binomial(2 * n - 2 * i, nu)
            + q ** (n - nu) * sp.binomial(2 * n - 2 * i, 2 * n - nu),
        )
        actual = sp.Poly(matrix.det(method="domain-ge"), q)
        if n:
            product *= chebyshev[n]
        expected = 2 ** (n + 1) * (-1) ** (n * (n + 1) // 2) * product
        assert actual == expected, (n, actual, expected)
        if previous is not None:
            assert actual == 2 * (-1) ** n * chebyshev[n] * previous
        previous = actual
        print(f"n={n}: product and recurrence verified exactly over Q[q]")
    print(f"PASS: every n=0,...,{max_n}; the note proves the unrestricted identity.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=8)
    args = parser.parse_args()
    if args.max_n < 0:
        parser.error("--max-n must be nonnegative")
    verify(args.max_n)
