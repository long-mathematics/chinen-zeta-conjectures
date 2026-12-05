"""Check the weight identities and certify zeta zeros through a given degree.

Run with uv run --with python-flint==0.9.0 verify_chinen.py [maximum_degree].
The default degree is 2400.
"""

import argparse
from math import comb, prod

from flint import acb, arb, ctx, fmpq, fmpq_poly

q = fmpq(3, 2)
u = fmpq_poly([0, 1])
C = (1-u)*(1+u/8)
G = 1+5*u/2-u**2/8
B = 1-11*u-11*u**3/8-u**4/64
D = u*C**3


def extremal(k, residue, sign_index):
    basis = B**sign_index * G**(4*k+residue)
    w = basis
    for j in range(1, k+1):
        basis, remainder = divmod(basis, G**4)
        assert not remainder
        basis *= D
        assert basis[j] == 1
        w -= w[j] * basis
    assert w[0] == 1 and all(w[j] == 0 for j in range(1, k+1))
    assert (-1)**sign_index * w[k+1] > 0
    return w


def zeta_from_weights(n, d, w):
    # Taylor shift W_y(1+s,1). Its coefficients invert the defining
    # triangular system for P/(1-qT) up to the scalar n(q-1).
    derivative = [0]*n
    for weight in range(d, n+1, 3):
        derivative[n-weight] = weight*w[weight//3]
    shifted = fmpq_poly(derivative)(1+u)
    denominator = comb(n-1, d-1)
    values = []
    for i in range(n-d+1):
        values.append(shifted[n-d-i]/denominator)
        denominator = denominator*(n-d-i)//(d+i)
    p = (fmpq_poly(values)*(1-q*u)).truncate(n-d+1)/(n*(q-1))
    assert p.degree() == n+2-2*d
    assert p[0] == w[d//3]/((q-1)*comb(n, d))
    return p


def zeta_from_definition(n, d, w):
    # Independent triangular solve for the small cases.
    values = []
    for i in range(n-d+1):
        weight = d+i
        rhs = w[weight//3]/((q-1)*comb(n, weight)) if weight % 3 == 0 else 0
        values.append(rhs-sum((-1)**(i-j)*comb(weight-1, i-j)*a
                              for j, a in enumerate(values)))
    return (fmpq_poly(values)*(1-q*u)).truncate(n-d+1)


def falling(n, r):
    return prod(range(n-r+1, n+1)) if n >= r else 0


def check_octic_transform(n, d, residue, sign_index, w, p):
    m = d-7
    h = [fmpq(0)]*(n-7)
    for j, a in enumerate(w):
        weight = 3*j
        for x_order, y_order, scalar in ((7, 1, 1), (4, 4, -7), (1, 7, -8)):
            if weight >= y_order and n-weight >= x_order:
                h[weight-y_order] += scalar*a*falling(n-weight, x_order)*falling(weight, y_order)
    base = C**m * B**sign_index * G**residue
    a = h[m]
    b = h[m+3] - a*(base*G**4)[1]
    reduced = base*(a*G**4+b*D)
    assert a and all(c == (reduced[(j-m)//3] if j >= m and (j-m)%3 == 0 else 0)
                     for j, c in enumerate(h))
    # Substitute (x,y)=(1+w,w), then remove w^m and divide by the binomials.
    shifted = fmpq_poly(list(reversed(h)))(1+u)
    degree = n-8-2*m
    output = fmpq_poly([shifted[n-8-m-j]/comb(n-8, m+j) for j in range(degree+1)])
    forced = (3*u**2-6*u+4)*(3*u**2-3*u+1)
    assert output/output[0] == (forced*p)/(forced[0]*p[0])


def certify(p, sign_index):
    degree = p.degree()
    if sign_index:
        p, remainder = divmod(p, 1-q*u**2)
        assert not remainder
    p = p/p[0]
    g = p.degree()//2
    assert p.degree() == 2*g and all(p[g+i] == q**i*p[g-i] for i in range(g+1))
    if g == 0:
        return degree
    ctx.prec = 150+2*g
    mesh = 1 << (12*g).bit_length()
    root = arb(q).sqrt()
    scale = (1/root)**g
    coefficients = [acb(0)]*mesh
    for i in range(g, -1, -1):
        coefficients[(i-g) % mesh] = coefficients[g-i] = acb(arb(p[i])*scale)
        scale *= root
    previous = changes = 0
    for value in acb.dft(coefficients)[:mesh//2+1]:
        assert value.imag.contains(0)
        sign = int(value.real > 0)-int(value.real < 0)
        if sign:
            changes += int(previous != 0 and previous != sign)
            previous = sign
    assert changes == g, (g, changes)
    return degree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("maximum_degree", type=int, nargs="?", default=2400)
    maximum = parser.parse_args().maximum_degree
    eta24 = fmpq_poly([1, 0, fmpq(253, 4), fmpq(1265, 32), fmpq(7659, 256),
                       -fmpq(1265, 256), fmpq(253, 256), 0, fmpq(1, 4096)])
    assert G**4-B**2 == 32*D and G**4-eta24 == 10*D
    assert G*D.derivative()-4*D*G.derivative() == B*C**2
    for sign_index in (0, 1):
        counts = [[0, 0] for _ in range(4)]
        for n in range(12 if sign_index else 6, maximum+1, 6):
            k, residue = divmod((n-12*sign_index)//6, 4)
            d = 3*(k+1)
            w = extremal(k, residue, sign_index)
            p = zeta_from_weights(n, d, w)
            if n <= 120:
                assert p == zeta_from_definition(n, d, w)
            if 2 <= k <= 5:
                check_octic_transform(n, d, residue, sign_index, w, p)
            zeros = certify(p, sign_index)
            count = counts[(n % 24)//6]
            count[0] += 1
            count[1] += zeros
        print("sign", (-1)**sign_index, "maximum degree", maximum, flush=True)
        for r, (cases, zeros) in enumerate(counts):
            print(f"  n = {6*r:2d} mod 24: {cases} polynomials, {zeros} simple zeros")
        print("  total", sum(a for a, _ in counts), sum(b for _, b in counts), flush=True)


if __name__ == "__main__":
    main()
