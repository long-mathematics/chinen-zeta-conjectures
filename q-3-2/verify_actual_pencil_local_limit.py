"""Exact algebra for the actual-pencil quartic local limit.

This does not certify global RH. The local convergence proof is in
actual-pencil-local-limit.md. Run with sympy==1.14.0.
"""

import sympy as sp


def require(condition, message):
    if not condition:
        raise AssertionError(message)


TABLE = {
    (0, 0): ([37422, 241380, 528510, 407520, 38298],
             [108045, 771750, 2066575, 2458750, 1096680]),
    (0, 1): ([37422, 326916, 1024878, 1331244, 570975],
             [108045, 1018710, 3601255, 5657190, 3332000]),
    (1, 0): ([37422, 301428, 877062, 1074688, 453960],
             [108045, 895230, 2780995, 3838730, 1986600]),
    (1, 1): ([37422, 386964, 1470198, 2424796, 1457755],
             [108045, 1142190, 4527355, 7974610, 5266800]),
    (2, 0): ([37422, 361476, 1279038, 1965884, 1106975],
             [108045, 1018710, 3601255, 5657190, 3332000]),
    (2, 1): ([37422, 447012, 1968942, 3799832, 2717320],
             [108045, 1265670, 5559295, 10851470, 7942200]),
    (3, 0): ([37422, 421524, 1734438, 3109836, 2060955],
             [108045, 1142190, 4527355, 7974610, 5266800]),
    (3, 1): ([37422, 507060, 2521110, 5485080, 4429698],
             [108045, 1389150, 6697075, 14348250, 11526680]),
}


def scalar_bounds():
    k, z = sp.symbols("k z")
    for (nu, ep), (num, den) in TABLE.items():
        n, d = 24*k + 6*nu + 12*ep, 3*k + 3
        M = 3*k - 1
        R = M*(M-1)*(M-2) / (
            (7*M + 6*nu + 12*ep + 1)
            * (7*M + 6*nu + 12*ep + 2)
            * (7*M + 6*nu + 12*ep + 3))
        V = (d+1)*(d+2)*(d+3) / (
            (n-d)*(n-d-1)*(n-d-2))
        b = -sp.Rational(21, 8)*k - sp.Rational(101, 8) + sp.Rational(5, 2)*nu - 11*ep
        U = sp.Rational(7, 8) + R*(sp.Rational(7, 8)*(d-7)
              - sp.Rational(5, 2)*(nu+4) + 11*ep) + V*b
        expected = sp.Poly.from_list(num, z).as_expr() / sp.Poly.from_list(den, z).as_expr()
        require(sp.cancel((U-sp.Rational(2, 5)).subs(k, z+2) - expected) == 0,
                f"scalar lower-bound identity at {(nu, ep)}")
        require(all(v > 0 for v in num+den), "strict coefficient positivity")
        # Independently verify R<1/343 by an all-degree polynomial certificate.
        rn, rd = sp.fraction(sp.cancel((sp.Rational(1, 343)-R).subs(k, z+2)))
        require(all(v > 0 for v in sp.Poly(rn, z).all_coeffs()), "R upper numerator")
        require(all(v > 0 for v in sp.Poly(rd, z).all_coeffs()), "R upper denominator")
    print("PASS: eight exact positive-coefficient certificates give mu>2/5 and gamma>686/5")


def residual_normalization():
    v, gamma = sp.symbols("v gamma", nonzero=True)
    r3 = sp.sqrt(3)
    h = 7-4*r3
    lam = sp.expand(h*h)
    c3 = -1/(192*r3*(1-lam)**3)
    domain = sp.QQ.algebraic_field(r3).frac_field(gamma)
    def p(expr):
        return sp.Poly(expr, v, domain=domain)
    one = p(1)
    hp, lp = p(1+h*v), p(1-lam*v)
    b = p((1-h*v)*(1+34*h*v+lam*v*v))
    b0den = (1-h)*(1+34*h+lam)
    first = p(v)*hp**4*p(1/(1+h)**4)
    second = p(gamma*c3)*p(1-v)**3*lp**3
    for nu in range(4):
        for ep in range(2):
            raw = hp**nu * p(1/(1+h)**nu) * b**ep * p(1/b0den**ep) * (first+second)
            normalized = hp**nu * b**ep * (p(1-v)**3*lp**3 + first*p(1/(gamma*c3)))
            scalar = p(gamma*c3/(1+h)**nu/b0den**ep)
            require(raw == scalar*normalized, f"exact residual normalization {(nu, ep)}")
            require(normalized.eval(0) == 1, "nonzero constant term")
            require(normalized.degree() <= 6+nu+3*ep, "uniform residual degree")
            # Every coefficient is affine in 1/gamma, so (8) bounds all of them.
            for value in normalized.all_coeffs():
                require(sp.cancel(sp.diff(value, gamma, 2)*gamma + 2*sp.diff(value, gamma)) == 0,
                        "coefficient must be constant plus constant/gamma")
    print("PASS: normalized actual residuals have constant 1 and uniformly bounded coefficient parameters")


def phases_and_coordinates():
    eta = sp.exp(sp.I*sp.pi/4)
    for nu in range(4):
        # Both sides repeat after j increases by 8.
        for j in range(8):
            phase = sp.expand_complex(eta**(-j)*(sp.I**(j+nu+1)-1))
            target = sp.expand_complex(2*sp.I*eta**(nu+1)*sp.sin((j+nu+1)*sp.pi/4))
            require(sp.simplify(phase-target) == 0, "conjugation phase")
        require(sp.simplify(eta**(-8)-1) == 0, "phase periodicity")
    alpha, beta = sp.exp(5*sp.I*sp.pi/12), sp.exp(-sp.I*sp.pi/12)
    zz = sp.symbols("zz")
    cayley = eta*(1-beta*zz)/(1-alpha*zz)
    require(sp.simplify(cayley.subs(zz, 1/beta)) == 0, "local circle center")
    require(sp.simplify((24*sp.symbols('k')+6*sp.symbols('nu')+12*sp.symbols('ep')-6)
            -(8*(3*sp.symbols('k')-4)+2+24+6*sp.symbols('nu')+12*sp.symbols('ep'))) == 0,
            "fixed denominator shift")
    print("PASS: all conjugation phases, local circle center, and denominator shifts")


def main():
    scalar_bounds()
    residual_normalization()
    phases_and_coordinates()
    print("PASS: actual-family local-limit algebra; no global RH claim")


if __name__ == "__main__":
    main()
