"""Exact and validated checks for Chinen's q=4/3 extremal zeta conjecture.

Run:
  uv run --with python-flint==0.9.0 q-4-3/verify.py
  uv run --with python-flint==0.9.0 q-4-3/verify.py --maximum-k 5

The default certifies all 779 extremal polynomials in even degrees 2..1558,
with 404822 simple critical-circle zeros. The accompanying analytic proof
handles every k>=130. Algebra and tail inequalities are checked over Q.
"""

import argparse
from math import comb, prod

if not __debug__:
    raise RuntimeError("Verification requires assertions; disable -O and PYTHONOPTIMIZE.")

from flint import acb, arb, ctx, fmpq, fmpq_poly

q = fmpq(4, 3)
t = fmpq_poly([0, 1])
G = 1 + t / 3
B = t * (1-t)**2 * (1-t/9)**2


def extremal(k, residue):
    """W(1,y), stored as a polynomial in t=y^2."""
    basis = G**(6*k + residue)
    w = basis
    for j in range(1, k+1):
        basis, remainder = divmod(basis, G**6)
        assert not remainder
        basis *= B
        assert basis[j] == 1
        w -= w[j] * basis
    assert w[0] == 1 and all(w[j] == 0 for j in range(1, k+1))
    assert w[k+1] > 0
    return w


def zeta_from_weights(n, d, w):
    """Taylor-shift inversion of the defining triangular coefficient system."""
    derivative = [0] * n
    for weight in range(d, n+1, 2):
        derivative[n-weight] = weight*w[weight//2]
    shifted = fmpq_poly(derivative)(1+t)
    denominator = comb(n-1, d-1)
    values = []
    for i in range(n-d+1):
        values.append(shifted[n-d-i] / denominator)
        denominator = denominator*(n-d-i)//(d+i)
    p = (fmpq_poly(values)*(1-q*t)).truncate(n-d+1)/(n*(q-1))
    assert p.degree() == n+2-2*d
    assert p[0] == w[d//2]/((q-1)*comb(n, d))
    g = p.degree()//2
    assert all(p[g+i] == q**i*p[g-i] for i in range(g+1))
    return p


def zeta_from_definition(n, d, w):
    """Independent triangular solution in the small degrees."""
    values = []
    for i in range(n-d+1):
        weight = d+i
        rhs = w[weight//2]/((q-1)*comb(n, weight)) if weight % 2 == 0 else 0
        values.append(rhs-sum((-1)**(i-j)*comb(weight-1, i-j)*a
                              for j, a in enumerate(values)))
    return (fmpq_poly(values)*(1-q*t)).truncate(n-d+1)


def falling(n, r):
    return prod(range(n-r+1, n+1)) if n >= r else 0


def differential_lambda(k, residue, w):
    """Construct H in full and check H=A^m G^r(aG^6+bA^2)."""
    n = 12*k + 2*residue
    d = 2*k+2
    m = d-5
    h = [fmpq(0)]*(n-5)
    for j, coefficient in enumerate(w):
        weight = 2*j
        for x_order, y_order, scalar in ((5, 1, 1), (3, 3, -10), (1, 5, 9)):
            if weight >= y_order and n-weight >= x_order:
                h[weight-y_order] += (scalar*coefficient*falling(n-weight, x_order)
                                     *falling(weight, y_order))
    base = ((1-t)*(1-t/9))**m * G**residue
    a = h[m]
    b = h[m+2] - a*(base*G**6)[1]
    assert a == 9*(n-d)*falling(d, 5)*w[d//2] > 0
    expected = base*(a*G**6+b*B)
    assert all(c == (expected[(j-m)//2] if j >= m and (j-m) % 2 == 0 else 0)
               for j, c in enumerate(h))
    return -b/(48*a)


def positive_inverse_power(exponent, denominator, order):
    return fmpq_poly([fmpq(comb(exponent+j-1, j), denominator**j)
                      for j in range(order)])


def lagrange_lambda(k, residue):
    """Check the independent coefficient-ratio expression U-VQ."""
    order = k+2
    C = (G**(5-residue)
         * positive_inverse_power(2*k+2, 1, order)
         * positive_inverse_power(2*k+2, 9, order)).truncate(order)
    F = (G**6 * positive_inverse_power(2, 1, order)
         * positive_inverse_power(2, 9, order)).truncate(order)
    ratio = (C*F)[k+1]/C[k]
    D = (k-1)*(2*k-1)*(5*k+residue-1)
    N = (4320*k**3 + 1728*k*k*residue - 1728*k*k + 270*k*residue**2
         - 702*k*residue + 1422*k + 20*residue**3 - 105*residue**2
         + 439*residue - 564)
    U = fmpq(N, 432*D)
    V = fmpq((k+1)*(2*k+3)*(5*k+residue-2), 48*D)
    return U-V*ratio


def check_transform(k, residue):
    n = 12*k+2*residue
    d = 2*k+2
    m = d-5
    L = n-6
    N = L-2*m
    w = extremal(k, residue)
    p = zeta_from_weights(n, d, w)
    lam = differential_lambda(k, residue, w)
    assert lam == lagrange_lambda(k, residue)
    U = (1+t)*(1+2*t)*(1+2*t/3)*(1+4*t/3)
    V = 1+2*t+q*t*t
    F = U**m*V**residue*(V**6-48*lam*t*t*U**2)
    R = fmpq_poly([F[j]/comb(L, m+j) for j in range(N+1)])
    EP = (1-fmpq(8, 3)*t+q*t*t)*p
    assert R/R[0] == EP/EP[0]


def check_uniform_lambda_bounds():
    """Finite polynomial certificates for inequalities valid for every k>=20."""
    K = t+20
    for r in range(6):
        D = (K-1)*(2*K-1)*(5*K+r-1)
        A = (K+1)*(2*K+3)*(5*K+r-2)
        N = (4320*K**3 + 1728*K*K*r - 1728*K*K + 270*K*r*r
             - 702*K*r + 1422*K + 20*r**3 - 105*r*r + 439*r - 564)
        assert all(c > 0 for c in N-180*A-216*D)
        assert all(c > 0 for c in 2592*D-5*N)
    x = fmpq(7, 20)
    assert (1+x/3)**6/((1-x)**2*(1-x/9)**2) < 5
    assert fmpq(29*20-25, 9*(20-4)) < 4
    assert fmpq(20+1, 3*20+2) < fmpq(7, 20)


def check_endpoint_inequalities():
    Q = fmpq
    # Exact comparisons used to bracket sqrt(3), and hence A_i,B_i,C_i.
    for upper in (Q(175, 101), Q(40, 23), Q(4000, 2309), Q(7, 4)):
        assert upper > 0 and upper**2 > 3
    for lower in (Q(3500, 2021), Q(400, 231), Q(350, 203), Q(17, 10)):
        assert lower > 0 and lower**2 < 3
    # Positive endpoint: support split and an interval with a negative bracket.
    b23lower = Q(23,100)*(1+Q(23,5000))*(1+Q(69,1000))
    b23upper = Q(23,100)*(1+Q(483,100000))*(1+Q(713,10000))
    b24lower = Q(6,25)*(1+Q(3,625))*(1+Q(9,125))
    assert 18*b23lower**2 > 1
    assert b23upper < Q(1,4)
    assert b24lower > Q(129,500)
    assert 18*Q(129,500)**2-1 > Q(1,10)
    assert Q(9,10)**5 > Q(1,2)
    assert Q(125,129)**257 < Q(1,100)
    # Negative endpoint: f decreases on [0,1/10] and stays positive.
    f = (1-Q(15,4)*t)**3-Q(20,3)*t*(1-4*t)**2
    assert f(Q(1,10)) == Q(53,12800) > 0
    assert f.derivative()(Q(1,10)) == -Q(4601,1280) < 0
    assert f.derivative().derivative()(Q(1,10)) == Q(18317,192) > 0
    assert f.derivative().derivative().derivative()[0] < 0
    assert Q(20,3)**2 > Q(216,5)
    b_lower = t*(1-Q(403,100)*t)*(1-Q(431,100)*t)
    assert b_lower(Q(3,40)) > Q(351,10000)
    assert b_lower(Q(9,100)) > Q(351,10000)
    assert b_lower.derivative().derivative()(Q(9,100)) < 0
    assert Q(53,80)**5 > Q(1,8)
    assert Q(53,80)**6-Q(216,5)/27**2 > Q(1,40)
    assert Q(83,100)**2 < Q(7,10)  # interval length exceeds 3/100
    assert Q(3,100)*Q(1,8)*Q(1,40) > Q(1,12000)
    g = t*(1-Q(201,50)*t)*(1-Q(4309,1000)*t)
    assert g(Q(1,10)) < Q(341,10000)
    assert g.derivative()(Q(1,10)) < 0
    assert g.derivative()(Q(1000,4309)) < 0
    assert g.derivative()[2] > 0  # convex derivative below endpoint chord
    assert Q(201,50)/Q(431,100) > Q(9,10)
    assert Q(431,100)/4-1 < Q(1,10)
    assert Q(1,400) < Q(341,10000)
    assert Q(63,100)**6+Q(216,5)*Q(341,10000)**2 < Q(1,8)
    assert Q(341,351)**257 < Q(1,1500)


def certify_circle(p):
    """Use rigorous Arb signs to force all roots onto the critical circle."""
    degree = p.degree()
    g = degree//2
    if g == 0:
        return 0
    p = p/p[0]
    assert degree == 2*g
    assert all(p[g+i] == q**i*p[g-i] for i in range(g+1))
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
    # Each change gives a different root in (0,pi); conjugation supplies g more.
    # The degree is 2g, so all roots are distinct and on the circle.
    return degree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--maximum-k', type=int, default=129)
    args = parser.parse_args()
    if args.maximum_k < 0:
        parser.error('--maximum-k must be nonnegative')
    for k in (2, 3, 5):
        for residue in range(6):
            check_transform(k, residue)
    check_uniform_lambda_bounds()
    check_endpoint_inequalities()
    print('18 exact differential, lambda, and zeta-transform checks passed.', flush=True)
    print('Uniform lambda bounds and every tail inequality passed over Q.', flush=True)
    cases = zeros = 0
    for k in range(args.maximum_k+1):
        for residue in range(6):
            n = 12*k+2*residue
            if n == 0:
                continue
            d = 2*k+2
            w = extremal(k, residue)
            p = zeta_from_weights(n, d, w)
            if n <= 60:
                assert p == zeta_from_definition(n, d, w)
            zeros += certify_circle(p)
            cases += 1
        if k and k % 25 == 0:
            print(f'Certified through k={k}: {cases} polynomials, {zeros} zeros.', flush=True)
    assert cases == 6*(args.maximum_k+1)-1
    assert zeros == 24*args.maximum_k**2+42*args.maximum_k+20
    print(f'PASS: {cases} polynomials; {zeros} simple critical-circle zeros; '
          f'maximum degree {12*args.maximum_k+10}.', flush=True)
    if args.maximum_k >= 129:
        print('The finite remainder required by the all-degree proof is covered.', flush=True)


if __name__ == '__main__':
    main()
