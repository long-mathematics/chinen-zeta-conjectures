"""Exact checks for the whole-block criterion; these do not prove all-degree RH.

Run with python-flint==0.9.0. The finite family check defaults to k <= 2.
"""

import argparse
from math import comb

if not __debug__:
    raise SystemExit("Assertions are required; do not run with -O or PYTHONOPTIMIZE.")

from flint import fmpq, fmpq_poly

from verify_chinen import extremal, q, zeta_from_weights

x = fmpq_poly([0, 1])
e = x**2 - fmpq(9, 2)*x + fmpq(21, 4)


def power_sums(f, maximum):
    """Newton sums, counting roots with multiplicity, using only rationals."""
    n = f.degree()
    assert n >= 0 and f[n] == 1
    sums = [fmpq(n)]
    for k in range(1, maximum+1):
        value = -sum((f[n-j]*sums[k-j]
                      for j in range(1, min(k-1, n)+1)), fmpq(0))
        if k <= n:
            value -= k*f[n-k]
        sums.append(value)
    return sums


def corrected_matrix(h):
    """Return the corrected localizing Hermite matrix for F=e*h."""
    f = e*h
    size = f.degree()
    sums = power_sums(f, 2*size)
    remainders = []
    remainder = fmpq_poly([1])
    for _ in range(size):
        remainders.append((remainder[0], remainder[1]))
        remainder = (x*remainder) % e
    v = [b for _, b in remainders]
    a = [u+3*b for u, b in remainders]
    matrix = [[6*sums[i+j]-sums[i+j+2]+fmpq(27, 16)*v[i]*v[j]
               for j in range(size)] for i in range(size)]
    hs = power_sums(h, 2*size)
    assert all(matrix[i][j] == 6*hs[i+j]-hs[i+j+2]+fmpq(9, 4)*a[i]*a[j]
               for i in range(size) for j in range(size))
    return matrix


def psd_rank(matrix):
    """Exact symmetric elimination: return PSD rank, or None if indefinite."""
    a = [row[:] for row in matrix]
    n = len(a)
    rank = 0
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        pivot = a[k][k]
        if pivot < 0:
            return None
        if not pivot:
            if any(a[k][j] for j in range(k+1, n)):
                return None
            continue
        rank += 1
        for i in range(k+1, n):
            factor = a[i][k]/pivot
            for j in range(i, n):
                a[i][j] -= factor*a[k][j]
                a[j][i] = a[i][j]
    return rank


def trace_polynomial(p, sign_index):
    if sign_index:
        p, remainder = divmod(p, 1-q*x**2)
        assert not remainder
    p /= p[0]
    g = p.degree()//2
    assert p.degree() == 2*g
    assert all(p[g+j] == q**j*p[g-j] for j in range(g+1))
    h = fmpq_poly([p[g]])
    c0, c1 = fmpq_poly([2]), x
    if g:
        h += p[g-1]*c1
    for j in range(2, g+1):
        c2 = x*c1-q*c0
        h += p[g-j]*c2
        c0, c1 = c1, c2
    assert h.degree() == g and h[g] == 1
    # Independently reconstruct T^g H(qT+1/T).
    reconstructed = fmpq_poly([0])
    for j, coefficient in enumerate(h):
        for a in range(j+1):
            reconstructed += coefficient*comb(j, a)*q**a*x**(g-j+2*a)
    assert reconstructed == p
    return h


def check_general_criterion():
    # Repeated roots, endpoints, and a common factor with e are included.
    good = [fmpq_poly([1]), x, (x-1)**3, x**2-6,
            (x**2-6)**2*(x+1)**2]
    bad = [x-3, x+3, x**2+1, (x**2+1)**2, e, e**2, e*(x-1)]
    for h in good:
        assert psd_rank(corrected_matrix(h)) is not None
    for h in bad:
        assert psd_rank(corrected_matrix(h)) is None
    forced = (3*x**2-6*x+4)*(3*x**2-3*x+1)
    assert forced == 4*((q*x**2+1)**2
                        -fmpq(9, 2)*x*(q*x**2+1)+fmpq(21, 4)*x**2)
    print("PASS: the forced trace factor and 12 endpoint/multiplicity/negative examples.")


def check_positive_residual_obstruction():
    # For D=1+x^2 and Z=(E+1)/4, Z^b(1/D)=p_b/D^(b+1).
    # Delta=1/(1+||p_b||_1) makes D^b+delta*p_b positive on R.
    # These exact checks support the general proof in structure.tex.
    d = 1+x**2
    p = fmpq_poly([1])
    cases = 0
    for b in range(1, 13):
        p = ((x*p.derivative()+p)*d-b*x*d.derivative()*p)/4
        assert p.degree() == 2*b
        assert p % d
        if b % 2 == 0:
            delta = 1/(1+sum((abs(c) for c in p), fmpq(0)))
            numerator = d**b+delta*p
            assert numerator.degree() == 2*b
            assert numerator.gcd(d).degree() == 0
            assert delta*sum((abs(c) for c in p), fmpq(0)) < 1
            # Check positivity independently by a rational Sturm root count.
            assert real_root_count(numerator) == 0
            cases += 1
    print(f"PASS: {cases} positive residual examples, with 2b nonreal output zeros.")


def real_root_count(p):
    sequence = [p, p.derivative()]
    while sequence[-1]:
        remainder = -(sequence[-2] % sequence[-1])
        if not remainder:
            break
        sequence.append(remainder)
    def variations(at_negative_infinity):
        signs = []
        for f in sequence:
            sign = 1 if f[f.degree()] > 0 else -1
            if at_negative_infinity and f.degree() % 2:
                sign = -sign
            signs.append(sign)
        return sum(a != b for a, b in zip(signs, signs[1:]))
    return variations(True)-variations(False)


def rising(p, length):
    result = fmpq_poly([1])
    for j in range(length):
        result *= p+j
    return result


def check_real_atoms():
    # x in this calculation is the face coordinate divided by sqrt(2).
    # This keeps every coefficient rational without changing real-root counts.
    d = 2*x**2-2*x+1
    cases = pairs = identities = 0
    lam = fmpq(1, 200)
    for m in range(1, 4):
        j_indices = {a for a in range(1, 8*m+2) if a % 4 != 1}
        atoms = []
        multipliers = []
        for ell in range(m+1):
            indices = j_indices | {1+4*r for r in range(ell)}
            indices |= {1+4*r for r in range(m+1+ell, 2*m+1)}
            assert len(indices) == 7*m
            p = fmpq_poly([1])
            s = 1
            for a in sorted(indices):
                p = (x*p.derivative()+a*p)*d-s*x*d.derivative()*p
                s += 1
            assert p.degree() == 6*m and p.gcd(d).degree() == 0
            assert real_root_count(p) == 6*m
            atoms.append(p)
            multipliers.append(rising(x, ell)*rising(x+m+1+ell, m-ell))
            cases += 1
        for ell in range(m):
            t = fmpq(4*m-4*ell-3, 8*m+1-4*ell)
            difference = atoms[ell]-t*atoms[ell+1]
            assert real_root_count(difference) == difference.degree()
            positive_sum = atoms[ell]+atoms[ell+1]
            assert real_root_count(positive_sum) == positive_sum.degree()
            pairs += 1
        for r in range(m+1):
            for ell in range(m-r+1):
                left = sum((comb(r, j)*(-lam)**j*multipliers[ell+j]
                            for j in range(r+1)), fmpq_poly([0]))
                y = x+ell
                f = sum((comb(r, j)*(1-lam)**j*rising(y, j)
                         *rising(fmpq_poly([m+1]), r-j)
                         for j in range(r+1)), fmpq_poly([0]))
                right = rising(x, ell)*rising(x+m+1+ell+r, m-ell-r)*f
                assert left == right
                identities += 1
    print(f"PASS: {cases} real-rooted atoms, {pairs} adjacent-pair bounds, "
          f"and {identities} triangular identities.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximum-k", type=int, default=2)
    maximum = parser.parse_args().maximum_k
    if maximum < 0:
        parser.error("--maximum-k must be nonnegative")
    check_general_criterion()
    check_positive_residual_obstruction()
    check_real_atoms()
    cases = largest = 0
    for k in range(maximum+1):
        for nu in range(4):
            for eps in range(2):
                n = 24*k+6*nu+12*eps
                if not n:
                    continue
                p = zeta_from_weights(n, 3*k+3, extremal(k, nu, eps))
                h = trace_polynomial(p, eps)
                matrix = corrected_matrix(h)
                assert psd_rank(matrix) == h.degree()+1, (k, nu, eps)
                cases += 1
                largest = max(largest, len(matrix))
    print(f"PASS: {cases} extremal matrices through k={maximum}; largest size {largest}.")
    print("These finite checks do not establish either all-degree q=3/2 RH assertion.")


if __name__ == "__main__":
    main()
