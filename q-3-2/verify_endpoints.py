"""Exact certificate for the uniform q=3/2 endpoint theorem.

Run with Python 3.11+:
  uv run --with python-flint==0.9.0 --with sympy==1.14.0 \
    python verify_endpoints.py --json endpoint-verification.json

The analytic proof handles M >= 150.  This program certifies the fixed
algebraic inequalities used there and every remaining actual case
k=2,...,50 (M=3k-1), in all eight classes.  All tests are exact rational,
quadratic-field, or polynomial-coefficient calculations; no floating
point approximations or root-finding enter the certificate.
"""

import argparse
import hashlib
import json
from math import comb
from pathlib import Path

import sympy as sp
from flint import fmpq as Q, fmpq_poly as Poly

if not __debug__:
    raise SystemExit("Assertions are required; do not use -O.")

t = Poly([0, 1])
q = Q(3, 2)
C = (1-t)*(1+t/8)
G = 1+5*t/2-t*t/8
B = 1-11*t-11*t**3/8-t**4/64
e = t*t-Q(9, 2)*t+Q(21, 4)
common_k = t*t-3*t+Q(3, 2)


class Quad:
    """Exact a+b*sqrt(d), used only with d=3 or d=6."""
    def __init__(self, a=0, b=0, d=6):
        self.a, self.b, self.d = Q(a), Q(b), d

    def coerce(self, z):
        if isinstance(z, Quad):
            assert z.d == self.d
            return z
        return Quad(z, d=self.d)

    def __add__(self, z):
        if isinstance(z, QPoly):
            return z+self
        z = self.coerce(z)
        return Quad(self.a+z.a, self.b+z.b, self.d)
    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b, self.d)

    def __sub__(self, z):
        return self + (-self.coerce(z))

    def __rsub__(self, z):
        return self.coerce(z) + (-self)

    def __mul__(self, z):
        if isinstance(z, QPoly):
            return z*self
        z = self.coerce(z)
        return Quad(self.a*z.a+self.d*self.b*z.b,
                    self.a*z.b+self.b*z.a, self.d)
    __rmul__ = __mul__

    def __truediv__(self, z):
        z = self.coerce(z)
        norm = z.a*z.a-self.d*z.b*z.b
        assert norm
        return self*Quad(z.a/norm, -z.b/norm, self.d)

    def __rtruediv__(self, z):
        return self.coerce(z)/self

    def __pow__(self, n):
        if n < 0:
            return (1/self)**(-n)
        ans, base = Quad(1, d=self.d), self
        while n:
            if n & 1:
                ans *= base
            base *= base
            n //= 2
        return ans

    def sign(self):
        sa = (self.a > 0)-(self.a < 0)
        sb = (self.b > 0)-(self.b < 0)
        if not sa:
            return sb
        if not sb or sa == sb:
            return sa
        norm = self.a*self.a-self.d*self.b*self.b
        assert norm  # d is not a rational square.
        return sa if norm > 0 else sb

    def __eq__(self, z):
        z = self.coerce(z)
        return self.a == z.a and self.b == z.b


class QPoly:
    """Polynomial over the same quadratic field, represented by two Q polynomials."""
    def __init__(self, a=0, b=0, d=6):
        self.a = a if isinstance(a, Poly) else Poly([Q(a)])
        self.b = b if isinstance(b, Poly) else Poly([Q(b)])
        self.d = d

    def coerce(self, z):
        if isinstance(z, QPoly):
            assert z.d == self.d
            return z
        if isinstance(z, Quad):
            assert z.d == self.d
            return QPoly(z.a, z.b, self.d)
        return QPoly(z, d=self.d)

    def __add__(self, z):
        z = self.coerce(z)
        return QPoly(self.a+z.a, self.b+z.b, self.d)
    __radd__ = __add__

    def __neg__(self):
        return QPoly(-self.a, -self.b, self.d)

    def __sub__(self, z):
        return self + (-self.coerce(z))

    def __rsub__(self, z):
        return self.coerce(z) + (-self)

    def __mul__(self, z):
        z = self.coerce(z)
        return QPoly(self.a*z.a+self.d*self.b*z.b,
                     self.a*z.b+self.b*z.a, self.d)
    __rmul__ = __mul__

    def __truediv__(self, z):
        if not isinstance(z, Quad):
            z = Quad(z, d=self.d)
        return self*(1/z)

    def __pow__(self, n):
        assert n >= 0
        ans, base = QPoly(1, d=self.d), self
        while n:
            if n & 1:
                ans *= base
            base *= base
            n //= 2
        return ans

    def value(self, x):
        return Quad(self.a(x), self.b(x), self.d)

    def integral(self):
        return Quad(sum((c/Q(j+1) for j,c in enumerate(self.a)), Q(0)),
                    sum((c/Q(j+1) for j,c in enumerate(self.b)), Q(0)), self.d)

    def derivative(self):
        return QPoly(self.a.derivative(), self.b.derivative(), self.d)

    def reciprocal(self, degree, scale):
        assert isinstance(scale, Quad) and scale.d == self.d
        ans = QPoly(0, d=self.d)
        for j in range(max(self.a.degree(), self.b.degree())+1):
            coeff = Quad(self.a[j], self.b[j], self.d)*scale**j
            ans += QPoly(t**(degree-j), d=self.d)*coeff
        return ans

    def __eq__(self, z):
        z = self.coerce(z)
        return self.a == z.a and self.b == z.b


def trace_from_p(p, ep):
    if ep:
        p, rem = divmod(p, 1-q*t*t)
        assert not rem
    p /= p[0]
    g = p.degree()//2
    assert p.degree() == 2*g
    assert all(p[g+j] == q**j*p[g-j] for j in range(g+1))
    coeff = [Q(0)]*(g+1)
    for j in range(g+1):
        coeff[g-j] = p[j]-sum(coeff[g-j+2*r]*comb(g-j+2*r,r)*q**r
                                for r in range(1,j//2+1))
    return Poly(coeff)


def auxiliary_trace(M, nu, ep):
    L = 8*M+6*nu+12*ep
    W = C**M*G**nu*B**ep
    coeff = [Q(0)]*(L+1)
    for j, v in enumerate(W):
        coeff[M+3*j] = v
    shifted = Poly(coeff[::-1])(1+t)
    p = Poly([shifted[L-M-j]/comb(L,M+j) for j in range(L-2*M+1)])
    return trace_from_p(p, ep)


def binomial_ratio(M, nu, ep):
    L = 8*M+6*nu+12*ep
    return Q(M*(M-1)*(M-2), (L-M+1)*(L-M+2)*(L-M+3))


def at_left(p):
    rem = p % (t*t-6)
    return Quad(rem[0], -rem[1], 6)


def at_rho(p):
    rem = p % common_k
    return Quad(rem[0]+Q(3,2)*rem[1], -rem[1]/2, 3)


def mu_remainder(A, H):
    ar, hr = A % e, H % e
    assert ar and hr[0]*ar[1] == hr[1]*ar[0]
    j = 0 if ar[0] else 1
    mu = -hr[j]/ar[j]
    assert not ((H+mu*A) % e)
    return mu


def coeff_quotient(numerator, denominator_power, order):
    a = denominator_power
    inverse = [Q(1)]
    for j in range(order):
        inverse.append((Q(7,8)*(a+j)*inverse[j]
             +(Q(1,8)*(2*a+j-1)*inverse[j-1] if j else 0))/Q(j+1))
    return sum((numerator[j]*inverse[order-j]
                for j in range(min(order,numerator.degree())+1)),Q(0))


def mu_coefficients(k, nu, ep):
    n, d = 24*k+6*nu+12*ep, 3*k+3
    R = Q((d-6)*(d-5)*(d-4), (n-d-1)*(n-d-2)*(n-d-3))
    V = Q((d+1)*(d+2)*(d+3), (n-d)*(n-d-1)*(n-d-2))
    b = -Q(21,8)*k-Q(101,8)+Q(5,2)*nu-11*ep
    U = Q(7,8)+R*(Q(7,8)*(d-7)-Q(5,2)*(nu+4)+11*ep)+V*b
    if not ep:
        den = coeff_quotient(G**(3-nu)*G.derivative(), 3*k+3, k)
        num = coeff_quotient(G**(7-nu)*G.derivative(), 3*k+6, k+1)
        tail = Q(k+1,k+2)*num/den
    else:
        den = coeff_quotient(G**(3-nu), 3*k+4, k+1)
        num = coeff_quotient(G**(7-nu), 3*k+7, k+2)
        tail = num/den
    assert den > 0 and num > 0
    return U+V*tail


def check_mu_bounds():
    k, z = sp.symbols('k z')
    certificates = []
    for nu in range(4):
        for ep in range(2):
            n, d = 24*k+6*nu+12*ep, 3*k+3
            R = (d-6)*(d-5)*(d-4)/((n-d-1)*(n-d-2)*(n-d-3))
            V = (d+1)*(d+2)*(d+3)/((n-d)*(n-d-1)*(n-d-2))
            b = -sp.Rational(21,8)*k-sp.Rational(101,8)+sp.Rational(5,2)*nu-11*ep
            U = sp.factor(sp.Rational(7,8)+R*(sp.Rational(7,8)*(d-7)
                    -sp.Rational(5,2)*(nu+4)+11*ep)+V*b)
            rows = []
            for f in [U, 1-U]:
                num, den = sp.fraction(sp.factor(f.subs(k,z+2)))
                nc, dc = sp.Poly(num,z).all_coeffs(), sp.Poly(den,z).all_coeffs()
                assert all(c > 0 for c in nc) and all(c > 0 for c in dc)
                rows.append(dict(numerator=[str(c) for c in nc],
                                 denominator=[str(c) for c in dc]))
            certificates.append(dict(nu=nu, epsilon=ep, positive_coefficients=rows))
    # Bounds used for the coefficient-ratio argument, k >= 10.
    assert Q(7,8)*(1+Q(27,11)) > 3
    assert Q(7,8)*(1+Q(30,12)) > 3
    assert Q(7,8)*Q(40,8)+Q(2,7) < 6
    assert Q(7,8)*Q(38,6)+Q(2,7) < 6
    assert Q(7,8)*Q(42,9)+Q(2,7) < 6
    assert 6+3*(G(Q(1,3))**4/C(Q(1,3))**3-1) < 102
    assert Q(34*35*36,207*206*205) < Q(1,200)
    assert 1+Q(102,200) < 2
    return certificates


def line_forms():
    x = QPoly(-1-t, (1-t)/2, 6)
    y = QPoly(-1-t, d=6)
    aa = x*y*(x**3-y**3)*(x**3+y**3/8)
    gg = x**6+5*x**3*y**3/2-y**6/8
    bb = x**12-11*x**9*y**3-11*x**3*y**9/8-y**12/64
    return aa, gg, bb


def check_left_constants():
    aa, gg, bb = line_forms()
    alpha = Quad(5,-2,6)
    assert alpha.sign() > 0 and (Q(1,8)-alpha).sign() > 0
    # Reciprocal identities needed to pair the G-negative portion.
    assert aa.reciprocal(8,alpha) == aa*alpha**4
    assert gg.reciprocal(6,alpha) == -gg*alpha**3
    assert bb.reciprocal(12,alpha) == bb*alpha**6
    assert 4*aa*gg.derivative()-3*aa.derivative()*gg == bb*Quad(0,3,6)
    # The three factorizations establish every interval monotonicity used.
    tt = QPoly(t,d=6)
    af = (tt*tt-1)*(tt*tt-alpha**2)*(tt**4+Q(2,3)*alpha*tt*tt+alpha**2)
    gf = (tt*tt-alpha)*(tt**4+6*alpha*tt*tt+alpha**2)
    bf = tt*(tt*tt+alpha)*(tt**4-2*alpha*tt*tt+9*alpha**2) \
           *(tt**4-Q(2,9)*alpha*tt*tt+alpha**2/9)
    ac = Quad(aa.a[8],aa.b[8],6)
    gc = Quad(gg.a[6],gg.b[6],6)
    bc = Quad(bb.a[11],bb.b[11],6)
    assert aa == af*ac and ac.sign() > 0
    assert gg == gf*gc and gc.sign() > 0
    assert bb == bf*bc and bc.sign() < 0
    s, lo, hi = Q(41,50), Q(171,200), Q(87,100)
    assert aa.derivative().value(s).sign() < 0
    assert (aa.value(s)+Q(684,25)).sign() > 0
    for x in [lo,hi]:
        assert (-aa.value(x)-Q(57,2)).sign() > 0
    assert (74-gg.value(s)).sign() > 0
    assert (gg.value(lo)-90).sign() > 0
    assert (4600+s*bb.value(s)).sign() > 0
    assert (-lo*bb.value(lo)-7000).sign() > 0
    assert (gg.value(s)**4-1400*(-aa.value(s))**3).sign() > 0
    # Bounds on the tiny interval [0,alpha], using |x| <= 1/4, |y| <= 9/8.
    x, y = Q(1,4), Q(9,8)
    assert x*y*(x**3+y**3)*(x**3+y**3/8) < 1
    assert x**6+Q(5,2)*x**3*y**3+y**6/8 < 1
    assert (x**12+11*x**9*y**3+Q(11,8)*x**3*y**9+y**12/64)/8 < 1
    assert Q(1,8)/s**2 < Q(1,5)
    assert Q(1,5)**3 < Q(1,100)
    # Exact uniform numerical margins; these are fixed integer inequalities.
    assert 400*24**150 < 25**150
    assert Q(32800,297)/400 < Q(1,3)
    assert Q(297,20000)*Q(57,2)**3 > 125
    assert Q(1400_000-1,1000)/(Q(4,3)+Q(1,1000)) > 1000
    assert Q(148,1083)**3 > Q(1,400)
    return aa, gg, bb


def dual_forms():
    h = Quad(7,-4,3)
    tt = QPoly(t,d=3)
    aa = (tt**4-1)*(tt**4-h*h)
    gg = tt*(tt**4+h)
    bb = (tt**4-h)*(tt**8+34*h*tt**4+h*h)
    return h, aa, gg, bb


def check_rho_constants():
    h, _, _, _ = dual_forms()
    assert (h-Q(7,100)).sign() > 0 and (Q(8,100)-h).sign() > 0
    # On u <= 3/5, |a_*| < 13/100, including its small positive part.
    assert Q(3,5)**4 < Q(13,100)
    assert Q(8,100)**2 < Q(13,100)
    # On [41/50,43/50], -a_* > 1/5 and b_* > 1/20.
    lo, hi = Q(41,50), Q(43,50)
    assert (1-hi**4)*(lo**4-Q(8,100)**2) > Q(1,5)
    assert (lo**4-Q(8,100))*lo**8 > Q(1,20)
    assert lo**4+Q(7,100) > Q(1,2)
    assert Q(4,5)**8 > Q(1,6)
    assert Q(1,6)*Q(1,2)**7*Q(1,20) > Q(1,20000)
    assert Q(108,100)**7 < 2
    assert (1+Q(8,100))*(1+34*Q(8,100)+Q(8,100)**2) < 5
    assert 3_000_000*13**147 < 20**147


def check_integral_normalizations():
    line_a, line_g, line_b = line_forms()
    h, dual_a, dual_g, dual_b = dual_forms()
    constant = 192*Quad(0,1,3)*(1-h*h)**3/(1+h)**4
    count = 0
    for M in [5,8]:
        for nu in range(4):
            for ep in range(2):
                A = auxiliary_trace(M,nu,ep)
                H = auxiliary_trace(M-3,nu+4,ep)
                R = binomial_ratio(M,nu,ep)
                ja = (QPoly(t**ep,d=6)*line_a**M*line_g**nu*line_b**ep).integral()
                jh = (QPoly(t**ep,d=6)*line_a**(M-3)*line_g**(nu+4)*line_b**ep).integral()
                assert at_left(H)/at_left(A) == R*jh/ja
                if nu == 3:
                    A, ra = divmod(A,common_k)
                    H, rh = divmod(H,common_k)
                    assert not ra and not rh
                delta = int(nu == 3)
                ja = (QPoly(t**delta,d=3)*dual_a**M*dual_g**nu*dual_b**ep).integral()
                jh = (QPoly(t**delta,d=3)*dual_a**(M-3)*dual_g**(nu+4)*dual_b**ep).integral()
                assert at_rho(H)/at_rho(A) == -R*constant*jh/ja
                count += 1
    return count


def finite_certificates():
    records = []
    for k in range(2,51):
        M = 3*k-1
        for ep in range(2):
            for nu in range(4):
                A = auxiliary_trace(M,nu,ep)
                H = auxiliary_trace(M-3,nu+4,ep)
                mu = mu_remainder(A,H)
                assert mu == mu_coefficients(k,nu,ep)
                assert 0 < mu < 2
                if nu == 3:
                    A, ra = divmod(A,common_k)
                    H, rh = divmod(H,common_k)
                    assert not ra and not rh
                left_sign = at_left(H+Q(5,2)*A).sign()*at_left(A).sign()
                rho_sign = at_rho(H).sign()*at_rho(A).sign()
                assert left_sign == -1 and rho_sign == 1, (k,nu,ep)
                records.append(dict(k=k,M=M,nu=nu,epsilon=ep,
                                    mu_numerator=str(mu.numerator),
                                    mu_denominator=str(mu.denominator),
                                    left_ratio_below_minus_five_halves=True,
                                    rho_ratio_positive=True))
        print(f"Certified all eight classes at k={k}, M={M}", flush=True)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', type=Path)
    parser.add_argument('--constants-only', action='store_true')
    args = parser.parse_args()
    mu_certificate = check_mu_bounds()
    check_left_constants()
    check_rho_constants()
    normalizations = check_integral_normalizations()
    records = [] if args.constants_only else finite_certificates()
    report = dict(scope="Exact finite certificate completing the analytic M>=150 endpoint proof; not a proof of auxiliary support or residue signs.",
                  analytic_threshold_M=150,
                  mu_positive_coefficient_certificates=mu_certificate,
                  exact_integral_normalizations=normalizations,
                  finite_cases=records,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if args.json:
        args.json.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(exact_integral_normalizations=normalizations,
                          finite_cases=len(records), analytic_threshold_M=150),indent=2))


if __name__ == '__main__':
    main()
