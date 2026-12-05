"""Verify the Cayley identities and a nonreal-shift certificate in degree 240.

Run with uv run --with sympy --with python-flint==0.9.0 verify_face.py.
"""

from math import comb, prod

from flint import acb, acb_poly, arb, arb_poly, ctx, fmpq
from sympy import QQ, Rational
from sympy.polys.rings import ring

from verify_chinen import extremal, falling, u, zeta_from_weights


def verify_chart():
    field = QQ.cyclotomic_field(24)
    zeta = field.unit
    sqrt3 = zeta**2+zeta**(-2)
    sqrt_q = (zeta**3+zeta**(-3))*sqrt3/2
    alpha, beta = zeta**5, zeta**(-1)
    h = (2-sqrt3)**2
    lam = h**2
    c = -field.one/(4*sqrt_q*(alpha-beta)*(1-lam))
    assert c**3 == -field.one/(192*sqrt3*(1-lam)**3)
    # Both sides have degree at most eight, so nine exact evaluations suffice.
    for i in range(9):
        v = field.convert(i)
        y = v/sqrt_q
        x = 1+y
        orbit = x*y*(x**3-y**3)*(x**3+y**3/8)
        sextic = x**6+5*x**3*y**3/2-y**6/8
        a, b = 1+alpha*v, 1+beta*v
        assert orbit == c*(b**4-a**4)*(b**4-lam*a**4)
        assert sextic == a*b*(b**4+h*a**4)/(1+h)


def pencil_parameter(k):
    n, d, m = 24*k, 3*k+3, 3*k-4
    w = extremal(k, 0, 0)
    # First two surviving coefficients of L(partial)W at x=1.
    lead = -8*(n-d)*falling(d, 7)*w[k+1]
    following = (-7*falling(n-d, 4)*falling(d, 4)*w[k+1]
                 -8*(n-d-3)*falling(d+3, 7)*w[k+2])
    return following/lead+fmpq(7, 8)*m-10


def residual_polynomial(k):
    m = 3*k-4
    h = (2-arb(3).sqrt())**2
    lam = h*h
    t = arb_poly([0, 1])
    c3 = -1/(192*arb(3).sqrt()*(1-lam)**3)
    v = (1-lam*t)**m * (t*(1+h*t)**4*(1+h)**(-4)
                         + arb(pencil_parameter(k))*c3*((1-t)*(1-lam*t))**3)
    b = m+6
    total, first = arb_poly([0]), arb_poly([1])
    for j in range(b+1):
        last = arb_poly([1])
        for r in range(j, b):
            last *= t+m+1+r
        total += v[j]*first*last
        first *= t+j
    return total


def verify_full_transform():
    # Degree 48 is the first case where the octic formula has m >= 0.
    field = QQ.cyclotomic_field(24)
    zeta = field.unit
    sqrt3, sqrt2 = zeta**2+zeta**(-2), zeta**3+zeta**(-3)
    alpha, beta, eta = zeta**5, zeta**(-1), zeta**3
    h = (2-sqrt3)**2
    lam = h**2
    c3 = -field.one/(192*sqrt3*(1-lam)**3)
    polynomials, x = ring("x", field)
    m, length, degree, pole_order = 2, 40, 36, 39
    parameter = field.convert(Rational(str(pencil_parameter(2))))
    v = (1-lam*x)**m * (x*(1+h*x)**4*(1+h)**(-4)
                         + parameter*c3*(1-x)**3*(1-lam*x)**3)
    sine = [1, sqrt2, 1, 0, -1, -sqrt2, -1, 0]
    coefficients = {}
    for j in range(degree+5):
        y = field.convert(QQ(j+1, 4))
        moment = sum((c/prod(y+ell+r for r in range(m+1))
                      for (ell,), c in v.items()), field.zero)
        coefficients[(j,)] = moment*sine[j % 8]*comb(length+1+j, j)
    lhs = polynomials.from_dict(coefficients)*(1-sqrt2*x+x**2)**pole_order

    qpoly = zeta_from_weights(48, 9, extremal(2, 0, 0))*(3*u**2-6*u+4)*(3*u**2-3*u+1)
    numerator = (polynomials.ground_new(eta)-x)*(sqrt3*sqrt2/2)**(-1)
    denominator = polynomials.ground_new(eta*beta)-alpha*x
    rhs = sum((field.convert(Rational(str(a)))*numerator**j*denominator**(degree-j)
               for j, a in enumerate(qpoly)), polynomials.zero)
    assert rhs[(0,)] and lhs[(0,)]
    for j in range(degree+5):
        assert lhs.get((j,), field.zero)*rhs[(0,)] == rhs.get((j,), field.zero)*lhs[(0,)]


def verify_disks():
    ctx.prec = 768
    p = acb_poly(residual_polynomial(10))
    t = acb_poly([0, 1])
    radius = arb("0.02")
    centers = [("-34.80", "0.37"), ("-33.35", "1.43"),
               ("-31.54", "2.66"), ("-32.15", "23.76")]
    for real, imag in centers:
        center = acb(arb(real), arb(imag))
        g = p(t+center)
        linear = abs(g[1])*radius
        rest = abs(g[0])+sum(abs(g[j])*radius**j for j in range(2, len(g)))
        assert 4*rest < linear
    print("Degree 240: four disjoint upper-half-plane Rouché disks and their conjugates.")


if __name__ == "__main__":
    verify_chart()
    print("Both chart identities hold in the 24th cyclotomic field.")
    verify_full_transform()
    print("The full degree-48 Cayley transform agrees exactly with the zeta definition.")
    verify_disks()
