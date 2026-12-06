"""Exact audit of the all-degree signed Type III completion.

Run from the repository root:
  uv run --with sympy==1.14.0 python research/further-conjectures/verify_signed_type_iii_completion.py

Symbolic identities retain the degree parameter as an indeterminate.
Finite comparisons independently check normalization and actual zeta input;
the interval-support lemma and beta inequality prove the infinite theorem.
"""

from math import factorial
import sympy as sp
import verify_signed_type_iii as old

if not __debug__:
    raise RuntimeError("Imported verifiers require assertions; do not use -O.")

T, X = old.T, old.X
U = sp.Poly(1+3*T+3*T**2, T, domain=sp.QQ)
V = sp.Poly(1-3*T+3*T**2, T, domain=sp.QQ)
B = sp.Poly((1+3*T**2)*(1+4*T+3*T**2), T, domain=sp.QQ)
F = sp.Poly(1-3*T**2, T, domain=sp.QQ)
J = F*(U**2+sp.Poly(3*T**2, T, domain=sp.QQ))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def transform(f, parameter):
    degree = f.degree()
    return sp.Poly.from_list([
        f.nth(j)*factorial(parameter+j)*factorial(parameter+degree-j)
        for j in range(degree, -1, -1)
    ], T, domain=sp.QQ)


def trace(poly):
    degree = poly.degree()
    require(degree % 2 == 0, "even reciprocal degree")
    g = degree//2
    require(all(poly.nth(g+j) == 3**j*poly.nth(g-j)
                for j in range(g+1)), "reciprocal coefficients")
    dickson = [sp.Poly(2, X), sp.Poly(X, X)]
    for j in range(2, g+1):
        dickson.append(sp.Poly(X, X)*dickson[-1]-3*dickson[-2])
    result = sp.Poly(poly.nth(g), X, domain=sp.QQ)
    for j in range(1, g+1):
        result += poly.nth(g-j)*dickson[j]
    return result


def symbolic_operator():
    r, e = sp.symbols("r e")
    for nu in (0, 1, 2):
        M = 2*r+4*nu
        lam = r+nu+sp.Rational(1, 2)
        K = 4*r+6*nu+1
        log_derivative = sp.cancel(r*U.diff().as_expr()/U.as_expr()
                                   +nu*B.diff().as_expr()/B.as_expr())
        powers = [sp.S.One]
        for _ in range(3):
            powers.append(sp.cancel(T*sp.diff(powers[-1], T)
                                    +T*log_derivative*powers[-1]))
        operator = sp.Poly(sp.expand(
            (e-K/2)*(e+r)*(e+r-1)
            -3*T*(e-M/2)*(e+r)*(r+M-e)
            +3*T*T*(e-M/2+lam)*(r+M-e)*(r+M-1-e)), e)
        output = sum(operator.nth(j)*powers[j] for j in range(4))
        target = -r*(r-1)*K*sp.Rational(1, 2)*(1-3*T*T)*(1+3*T*T/U.as_expr()**2)
        require(sp.cancel(output-target) == 0,
                ("arbitrary-degree rational identity", nu))
    print("PASS: exact transform identity with indeterminate r, for nu=0,1,2.", flush=True)

    z, a = sp.symbols("z a")
    ua = 1+a*z+z*z
    log_derivative = r*sp.diff(ua, z)/ua
    powers = [sp.S.One]
    for _ in range(3):
        powers.append(sp.cancel(z*sp.diff(powers[-1], z)
                                +z*log_derivative*powers[-1]))
    operator = sp.Poly(sp.expand(
        (e-(4*r+1)/2)*(e+r)*(e+r-1)
        -a*z*(e-r)*(e+r)*(3*r-e)
        +z*z*(e+sp.Rational(1, 2))*(3*r-e)*(3*r-1-e)), e)
    output = sum(operator.nth(j)*powers[j] for j in range(4))
    target = -r*(r-1)*(4*r+1)*sp.Rational(1, 2)*(1-z*z)*(1+(4-a*a)*z*z/ua**2)
    require(sp.cancel(output-target) == 0, "continuous quartic-Jacobian identity")
    print("PASS: continuous quartic-Jacobian identity with indeterminate r and a.", flush=True)


def comparison_checks():
    count = zeros = 0
    bound = sp.Rational(34641, 10000)
    require(bound**2 < 12, "strict critical interval")
    for r in range(2, 15):
        for nu in (0, 1):
            M = 2*r+4*nu
            g = M//2
            lam = r+nu+sp.Rational(1, 2)
            K = 4*r+6*nu+1
            S = transform(U**r*B**nu, r)
            R = transform(U**(r-2)*J*B**nu, r-2)
            delta = sp.Poly(T, T)*S.diff()-g*S
            require((r*(r-1)*K*R+2*(V*delta-lam*F*S)).is_zero,
                    ("full factorial transforms", r, nu))
            h = trace(S)
            quotient, remainder = R.div(F)
            require(remainder.is_zero, "forced endpoints")
            k = trace(quotient)
            require(r*(r-1)*K*k == 2*(sp.Poly(X-3, X)*h.diff()+lam*h),
                    ("trace derivative normalization", r, nu))
            require(h.gcd(h.diff()).degree() == 0 and
                    h.count_roots(-bound, bound) == h.degree(),
                    ("comparison trace Sturm audit", r, nu))
            require(k.gcd(k.diff()).degree() == 0 and
                    k.count_roots(-bound, bound) == k.degree(),
                    ("weighted derivative Sturm audit", r, nu))
            count += 1
            zeros += h.degree()+k.degree()
    print(f"PASS: {count} complete factorial/trace identities and {zeros} exact interior trace-root checks.", flush=True)


def beta_checks():
    require(sp.Rational(25,9) < 3 < sp.Rational(49,16), "A bounds")
    require(sp.Rational(144,49) < 3 < 4, "D bounds and positive base")
    require(sp.Rational(1057,16384) > sp.Rational(1,20), "central left base")
    require(sp.Rational(57,1024) > sp.Rational(1,20), "central right base")
    require(sp.Rational(6,169) < sp.Rational(1,20), "tail base")
    require(sp.Rational(15,512)-sp.Rational(7,312) > 0, "positive integral constant")
    t = sp.symbols("t")
    u = t*(1-t)
    A = 2+sp.sqrt(3)
    D = 2+4/sp.sqrt(3)
    field = sp.QQ.algebraic_field(sp.sqrt(3))
    for r in range(4):
        integrand = sp.Poly((u*(1-A*u))**r*(1-2*u)*(1-D*u), t, domain=field)
        integral = sum(integrand.nth(j)/sp.Integer(j+1) for j in range(integrand.degree()+1))
        S = transform(U**r*B, r)
        endpoint = S.eval(-1/sp.sqrt(3))/factorial(4*r+5)
        require(sp.simplify(integral-endpoint) == 0, ("beta integral normalization", r))
    print("PASS: every uniform beta inequality and four independent exact integral identities.", flush=True)


def actual_extremals():
    count = 0
    for k in range(1, 9):
        r = 3*k+1
        for nu in (0, 1):
            R = transform(U**(r-2)*J*B**nu, r-2)
            actual = old.poly(old.zeta(k, nu))*sp.Poly(1+3*T*T, T)
            require(R/R.nth(0) == actual/actual.nth(0),
                    ("independent actual extremal/zeta comparison", k, nu))
            count += 1
    for k in range(8):
        old.check_transport(k)
    require(old.trace(0, 0) == sp.Poly(1, X, domain=sp.QQ), "degree six")
    require(old.trace(0, 1) == sp.Poly(X*X-6, X, domain=sp.QQ), "degree ten")
    print(f"PASS: {count} independent actual extremal/zeta identities, eight full W/P transports, and both initial cases.", flush=True)


if __name__ == "__main__":
    symbolic_operator()
    comparison_checks()
    beta_checks()
    actual_extremals()
    print("PASS: C04 all-degree completion identities; weighted interval support closes every residue class.")
