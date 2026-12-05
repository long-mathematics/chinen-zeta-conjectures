"""Exact algebra checks for structure.tex; not an all-degree RH certificate.

Run from the repository root:
  uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 \
      q-3-2/verify_structure.py
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use optimized Python.")

from flint import fmpq, fmpq_poly
import sympy as sp


def load_chinen():
    spec = spec_from_file_location(
        "verify_chinen", Path(__file__).with_name("verify_chinen.py")
    )
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def symbolic_identities():
    x, y, u = sp.symbols("x y u")
    q = sp.Rational(3, 2)
    F = x*(x**3-y**3)
    H = 2*y*(x**3+y**3/8)
    G = x**6+sp.Rational(5, 2)*x**3*y**3-y**6/8
    B = x**12-11*x**9*y**3-sp.Rational(11, 8)*x**3*y**9-y**12/64
    A = x*y*(x**3-y**3)*(x**3+y**3/8)
    for expression in (G**2-F**3-H**3, B-F**3+H**3,
                       A-F*H/2, A**3-F**3*H**3/8):
        assert sp.expand(expression) == 0
    substitution = {x: (x+y/2)/sp.sqrt(q), y: (x-y)/sp.sqrt(q)}
    assert sp.expand(F.subs(substitution, simultaneous=True)-H) == 0
    assert sp.expand(H.subs(substitution, simultaneous=True)-F) == 0

    C = 1-sp.Rational(7, 8)*u-u**2/8
    g = 1+sp.Rational(5, 2)*u-u**2/8
    ell = sp.symbols("ell")
    N = (3*ell-sp.Rational(5, 2))*C+sp.Rational(81, 8)*ell*u \
        +sp.Rational(9, 16)*u*(1-u)
    assert sp.expand(N-3*ell*g+(1-u)*sp.diff(g, u)) == 0
    alpha = (3*sp.sqrt(3)-5)/4
    beta = (5+3*sp.sqrt(3))/4
    assert sp.expand(g-(1-alpha*u)*(1+beta*u)) == 0
    # beta < 21/8 is equivalent to 6*sqrt(3) < 11.
    assert 6**2*3 < 11**2

    # Exact rational form of the logarithmic derivative behind the recurrence.
    aa, bb, cc = sp.symbols("aa bb cc")
    assert sp.cancel((1-u)*(1+cc*u)*(aa/(1-u)-bb*cc/(1+cc*u))
                     -(aa-bb*cc+cc*(aa+bb)*u)) == 0

    t, Y = sp.symbols("t Y")
    K = 9*t**4-18*t**3+18*t**2-12*t+4
    assert sp.expand(2*t**2*(2*Y**2-6*Y+3).subs(Y, q*t+1/t)-K) == 0
    for angle in (sp.pi/12, 5*sp.pi/12):
        assert sp.simplify(2*(sp.sqrt(6)*sp.cos(angle))**2
                           -6*sp.sqrt(6)*sp.cos(angle)+3) == 0
    print("PASS: homogeneous tetrahedral, positivity, and quartic identities.")


def quartic_initial_cases(chinen):
    t = chinen.u
    K = 9*t**4-18*t**3+18*t*t-12*t+4
    explicit = {
        (0, 0): chinen.G**3,
        (0, 1): chinen.B*chinen.G**3,
        (1, 0): chinen.G**7-fmpq(35, 2)*chinen.G**3*chinen.D,
        (1, 1): chinen.B*(chinen.G**7-fmpq(13, 2)*chinen.G**3*chinen.D),
    }
    for k in (0, 1):
        for epsilon in (0, 1):
            n = 24*k+18+12*epsilon
            d = 3*k+3
            w = chinen.extremal(k, 3, epsilon)
            assert w == explicit[k, epsilon]
            p = chinen.zeta_from_definition(n, d, w)
            assert p == chinen.zeta_from_weights(n, d, w)
            quotient, remainder = divmod(p, K)
            assert not remainder and quotient*K == p
    print("PASS: four exact initial quartic divisions (n=18,30,42,54).")


def tetrahedral_examples(chinen):
    u = chinen.u
    U = (1-u)**3
    V = 8*u*(1+u/8)**3
    checks = 0
    for epsilon in (0, 1):
        for nu in range(4):
            r, delta = divmod(nu, 2)
            for k in range(13):
                if k == nu == epsilon == 0:
                    continue
                ell = 2*k+r+epsilon
                w = chinen.extremal(k, nu, epsilon)
                rem, remainder = divmod(w, chinen.G**delta)
                assert not remainder
                coefficients = []
                for j in range(ell+1):
                    basis = U**(ell-j)*V**j
                    coefficient = rem[j]/basis[j]
                    coefficients.append(coefficient)
                    rem -= coefficient*basis
                assert not rem and coefficients[0] == 1
                assert all(c > 0 for c in coefficients[:k+1])
                assert all(coefficients[ell-j] == (-1)**epsilon*coefficients[j]
                           for j in range(ell+1))
                if epsilon:
                    partial = fmpq(0)
                    result = []
                    for c in coefficients[:-1]:
                        partial += c
                        result.append(partial)
                    assert sum(coefficients, fmpq(0)) == 0
                else:
                    result = coefficients
                assert len(result) == 2*k+r+1
                assert result == result[::-1] and all(c > 0 for c in result)
                reconstructed = sum(
                    (c*U**(2*k+r-j)*V**j for j, c in enumerate(result)),
                    fmpq_poly([0]),
                )
                assert w == chinen.B**epsilon*chinen.G**delta*reconstructed
                checks += 1
    assert checks == 103
    print("PASS: 103 exact tetrahedral expansions, all eight families, k<=12.")


def saddle_identities():
    u, w, v, a, h = sp.symbols("u w v a h")
    lam = sp.symbols("lambda")
    A = (1-u**4)*(1-lam*u**4)
    derivative = sp.diff(A, u)
    saddle = u**3*(1+lam-2*lam*u**4)/(2-(1+lam)*u**4)
    assert sp.cancel(saddle+derivative/(8*A-u*derivative)) == 0
    # Write lambda=r^8, u=v/r, a=(r^4+r^-4)/2 to avoid fractional powers.
    r = sp.symbols("r", nonzero=True)
    transformed = saddle.subs({lam: r**8, u: v/r})/r
    F = v**3*(a-v**4)/(1-a*v**4)
    assert sp.cancel(transformed-F.subs(a, (r**4+r**-4)/2)) == 0
    assert sp.cancel(sp.diff(F.subs(a, 7), v)
                     -21*v**2*(1+v**4)**2/(1-7*v**4)**2) == 0
    angular = (7-a*a-3*a*(v**4+v**-4))/(a*a+1-a*(v**4+v**-4))
    assert sp.cancel(v*sp.diff(F, v)/F-angular) == 0
    assert sp.cancel(F*F.subs(v, 1/v)-1) == 0
    assert sp.expand(7-a*a+6*a-(7-a)*(a+1)) == 0
    critical_h = 7-4*sp.sqrt(3)
    assert sp.simplify((critical_h+1/critical_h)/2-7) == 0
    assert sp.expand(critical_h**2-(97-56*sp.sqrt(3))) == 0
    assert sp.expand((2-sp.sqrt(3))**4-(97-56*sp.sqrt(3))) == 0
    print("PASS: exact saddle map, circle phase, and critical-parameter identities.")


def main():
    symbolic_identities()
    chinen = load_chinen()
    quartic_initial_cases(chinen)
    tetrahedral_examples(chinen)
    saddle_identities()
    print("The all-degree q=3/2 RH assertions remain open for both signs.")


if __name__ == "__main__":
    main()
