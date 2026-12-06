"""Exact identity audits for the all-family q=3/2 circle count.

The proof of the unbounded-degree count is in all-family-circle-count.md.
This program does not infer RH from a finite range of roots.

Run: uv run --with sympy==1.14.0 --with python-flint==0.9.0 python q-3-2/verify_all_family_circle_count.py
"""

from math import comb, factorial, prod

import sympy as sp
from flint import fmpq, fmpq_poly

if not __debug__:
    raise RuntimeError("Imported exact verifiers require assertions; do not use -O.")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


t, u, x = sp.symbols("t u x")
r2, r3 = sp.sqrt(2), sp.sqrt(3)
K = sp.QQ.algebraic_field(r3)
Kc = sp.QQ.algebraic_field(r2, r3, sp.I)
h = 7 - 4 * r3
lam = sp.expand(h**2)
c3 = K.from_sympy(-1 / (192 * r3 * (1 - lam)**3))


def poly(expr, variable=t, domain=K):
    return sp.Poly(expr, variable, domain=domain)


def face_identities():
    alpha = (sp.sqrt(6) - r2) / 4 + sp.I * (sp.sqrt(6) + r2) / 4
    beta = (sp.sqrt(6) + r2) / 4 - sp.I * (sp.sqrt(6) - r2) / 4
    sqrtq = sp.sqrt(6) / 2
    # Homogeneous coordinates divided by 1+beta*v; u=(1+alpha*v)/(1+beta*v).
    xx = ((alpha - 1 / sqrtq) + (1 / sqrtq - beta) * u) / (alpha - beta)
    yy = (u - 1) / (sqrtq * (alpha - beta))
    xx = poly(xx, u, Kc)
    yy = poly(yy, u, Kc)
    aa = xx * yy * (xx**3 - yy**3) * (xx**3 + sp.Rational(1, 8) * yy**3)
    gg = xx**6 + sp.Rational(5, 2) * xx**3 * yy**3 - sp.Rational(1, 8) * yy**6
    bb = xx**12 - 11 * xx**9 * yy**3 - sp.Rational(11, 8) * xx**3 * yy**9 - sp.Rational(1, 64) * yy**12
    cc = -1 / (4 * sqrtq * (alpha - beta) * (1 - lam))
    bcal = ((1 - h * u**4) * (1 + 34 * h * u**4 + lam * u**8)
            / ((1 - h) * (1 + 34 * h + lam)))
    require(aa == poly(cc * (1 - u**4) * (1 - lam * u**4), u, Kc), "A face identity")
    require(gg == poly(u * (1 + h * u**4) / (1 + h), u, Kc), "G face identity")
    require(bb == poly(bcal, u, Kc), "B face identity")
    require(Kc.from_sympy(cc**3) == Kc.from_sympy(K.to_sympy(c3)),
            "the cubic phase is incorrect")
    print("PASS: exact face identities for A, G, and B, including the cubic phase")


def sine_seeds():
    D = 1 - r2 * x + x*x
    for nu in range(4):
        seed = (sp.sin((nu + 1) * sp.pi / 4)
                - x * sp.sin(nu * sp.pi / 4))
        # The coefficient recurrence of D*series proves the rational identity.
        values = [sp.sin((j + nu + 1) * sp.pi / 4) for j in range(32)]
        require(sp.simplify(values[0] - seed.subs(x, 0)) == 0,
                "seed constant")
        require(sp.simplify(values[1] - r2 * values[0] + sp.sin(nu * sp.pi / 4)) == 0,
                "seed linear coefficient")
        for j in range(2, len(values)):
            require(sp.simplify(values[j] - r2 * values[j-1] + values[j-2]) == 0,
                    "sine recurrence")
        # Reversal gives the Laurent expansion at infinity exactly.
        reversed_seed = sp.cancel(seed.subs(x, 1/x) / D.subs(x, 1/x))
        target = x * (-sp.sin(nu * sp.pi / 4)
                      + x * sp.sin((nu + 1) * sp.pi / 4)) / D
        require(sp.cancel(reversed_seed - target) == 0, "Laurent seed")
        for j in range(1, 33):
            if (j - nu - 1) % 4 == 0:
                require(sp.sin((nu + 1 - j) * sp.pi / 4) == 0,
                        "deleted Laurent coefficient")
    print("PASS: all four shifted sine seeds and their Laurent zero progressions")


def rising(value, length):
    return prod(value + j for j in range(length))


def rational(value):
    if isinstance(value, fmpq):
        return value
    return fmpq(int(sp.numer(value)), int(sp.denom(value)))


class Q3:
    """A polynomial a(x)+sqrt(3)b(x), with exact rational polynomial parts."""

    def __init__(self, a=0, b=0):
        self.a = a if isinstance(a, fmpq_poly) else fmpq_poly(
            [rational(v) for v in (a if isinstance(a, list) else [a])])
        self.b = b if isinstance(b, fmpq_poly) else fmpq_poly(
            [rational(v) for v in (b if isinstance(b, list) else [b])])

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Q3) else Q3(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Q3(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __mul__(self, other):
        other = self.coerce(other)
        return Q3(self.a*other.a+3*self.b*other.b,
                  self.a*other.b+self.b*other.a)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result, current = Q3(1), self
        while exponent:
            if exponent % 2:
                result *= current
            current *= current
            exponent //= 2
        return result

    def diff(self):
        return Q3(self.a.derivative(), self.b.derivative())

    def degree(self):
        return max(self.a.degree(), self.b.degree())

    def LC(self):
        degree = self.degree()
        return Q3(self.a[degree], self.b[degree])

    def __eq__(self, other):
        other = self.coerce(other)
        return self.a == other.a and self.b == other.b


def q3_element(value):
    coefficients = K.from_sympy(value).to_list()
    coefficients = [sp.QQ.to_sympy(v) for v in coefficients]
    return Q3(coefficients[-1] if coefficients else 0,
              coefficients[-2] if len(coefficients) > 1 else 0)


def family_coefficient_checks():
    p = poly(1 - lam*t)
    g = poly((1 + h*t) / (1 + h))
    bcal = poly((1 - h*t) * (1 + 34*h*t + lam*t*t)
                / ((1-h) * (1 + 34*h + lam)))
    first = poly(t*(1 + h*t)**4 / (1 + h)**4)
    second = poly(K.to_sympy(c3) * (1-t)**3 * (1-lam*t)**3)
    total = 0
    # Two distinct gamma values check both members of the pencil.
    for m in (2, 5):
        k = (m + 4) // 3
        for nu in range(4):
            for ep in range(2):
                L = 8*m + 24 + 6*nu + 12*ep
                b = m + 6 + nu + 3*ep
                removed = [nu + 1 + 4*j for j in range(m + b + 1)]
                require(removed[0] >= 1 and removed[-1] == L-nu+1 <= L+1,
                        "removed progression endpoints")
                J = [a for a in range(1, L+2) if a not in set(removed)]
                require(len(J) + b == L-m, "total operator degree")
                require((L - 2*m) - 2*b == 12*k-4+4*nu+6*ep,
                        "circle count")
                for gamma in (0, 1):
                    V = p**m * g**nu * bcal**ep * (first + gamma*second)
                    require(V.degree() <= b, "residual degree")
                    # Domain elements keep all operations exact in Q(sqrt(3)).
                    coeffs = [V.rep.nth(j) for j in range(b+1)]
                    for j in range(0, 24):
                        y = sp.Rational(j+nu+1, 4)
                        integral = K.zero
                        moment = K.zero
                        for ell, value in enumerate(coeffs):
                            if not value:
                                continue
                            radial = sum(sp.Rational((-1)**i * comb(m, i),
                                          j+nu+4*(ell+i)+1)
                                         for i in range(m+1))
                            integral += value * K.convert(radial)
                            factor = rising(y, ell) * rising(y+m+1+ell, b-ell)
                            moment += value * K.convert(factor)
                        left = integral * comb(L+1+j, j)
                        scalar = sp.Rational(factorial(m) * 4**(m+b), factorial(L+1))
                        right = moment * K.convert(scalar * prod(j+a for a in J))
                        require(left == right,
                                f"coefficient identity: m={m},nu={nu},epsilon={ep},gamma={gamma},j={j}")
                        total += 1
    print(f"PASS: {total} exact radial/Euler coefficient comparisons across all eight families")


def full_cayley_checks():
    """Compare entire polynomials, without approximating any root."""
    m = 2
    q = sp.Rational(3, 2)
    C = poly((1-t)*(1+t/8), domain=sp.QQ)
    G = poly(1+sp.Rational(5, 2)*t-t*t/8, domain=sp.QQ)
    B = poly(1-11*t-sp.Rational(11, 8)*t**3-t**4/64, domain=sp.QQ)
    old_A3 = poly(t, domain=sp.QQ) * C**3
    # Rescale the face coordinate by sqrt(2); Euler x*d/dx is unchanged.
    # This keeps the entire full-identity comparison in Q(sqrt(3)).
    D = Q3([1, -2, 2])
    xx = Q3([0, 1])
    trace_numerator = Q3([sp.Rational(3, 2), -6, 3],
                         [sp.Rational(1, 2), 0, -1])
    forced = trace_numerator.diff()*D-trace_numerator*D.diff()
    for nu in range(4):
        for ep in range(2):
            L = 8*m+24+6*nu+12*ep
            N = L-2*m
            b = m+6+nu+3*ep
            # Independent construction in the original x,y coordinates, gamma=1.
            W = C**m*G**nu*B**ep*(G**4+old_A3)
            coefficients = [W.nth(j) for j in range(W.degree()+1)]
            pc = [sp.Rational(comb(L, m), comb(L, m+j))
                  * sum(coefficients[ell]*comb(L-m-3*ell, j-3*ell)
                        for ell in range(min(j//3, W.degree())+1))
                  for j in range(N+1)]
            p = poly(sum(value*t**j for j, value in enumerate(pc)), domain=sp.QQ)
            if ep:
                p, rem = divmod(p, poly(1-q*t*t, domain=sp.QQ))
                require(rem.is_zero, "forced negative-sign factor")
            degree = p.degree()//2
            require(p.degree() == 2*degree, "trace parity")
            require(all(p.nth(degree+j) == q**j*p.nth(degree-j)
                        for j in range(degree+1)), "functional symmetry")
            hc = [sp.Rational(0)]*(degree+1)
            for j in range(degree+1):
                hc[degree-j] = p.nth(j)-sum(
                    hc[degree-j+2*r]*comb(degree-j+2*r, r)*q**r
                    for r in range(1, j//2+1))
            # D^degree H(trace_numerator/D), times the signed endpoint factor.
            pullback = Q3(hc[-1])
            denominator_power = Q3(1)
            for j in range(degree-1, -1, -1):
                denominator_power *= D
                pullback = pullback*trace_numerator+hc[j]*denominator_power
            pullback *= forced**ep
            # Independent Euler construction from the face polynomial V.
            V = (poly(1-lam*t)**m * poly((1+h*t)/(1+h))**nu
                 * poly((1-h*t)*(1+34*h*t+lam*t*t)
                        / ((1-h)*(1+34*h+lam)))**ep
                 * (poly(t*(1+h*t)**4/(1+h)**4)
                    +poly(K.to_sympy(c3)*(1-t)**3*(1-lam*t)**3)))
            moment = poly(0, t)
            for ell in range(b+1):
                factor = poly(1, t)
                for a in range(ell):
                    factor *= poly(t+a, t)
                for a in range(b-ell):
                    factor *= poly(t+m+1+ell+a, t)
                moment += V.nth(ell)*factor
            require(moment.degree() == b, "nonzero leading moment coefficient")
            seed = Q3([[1], [1, -1], [1, -2], [0, -1]][nu])
            numerator = q3_element(moment.nth(b))*seed
            exponent = 1
            for j in range(b-1, -1, -1):
                numerator = (D*xx*numerator.diff()+(nu+1)*D*numerator
                             -exponent*xx*D.diff()*numerator)*sp.Rational(1, 4)
                numerator += q3_element(moment.nth(j))*seed*D**exponent
                exponent += 1
            removed = {nu+1+4*j for j in range(m+b+1)}
            for a in range(1, L+2):
                if a not in removed:
                    numerator = D*xx*numerator.diff()+a*D*numerator-exponent*xx*D.diff()*numerator
                    exponent += 1
            require(exponent == L+1-m, "final denominator exponent")
            require(numerator.degree() == pullback.degree(), "Cayley degree")
            require(numerator*pullback.LC() == pullback*numerator.LC(),
                    f"full Cayley identity nu={nu},epsilon={ep}")
            print(f"  complete polynomial identity: nu={nu}, epsilon={ep}", flush=True)
    print("PASS: eight complete source/trace/Cayley/Euler polynomial identities")


def source_block_dimension_check():
    from verify_uniform_closure import auxiliary_trace
    aa = auxiliary_trace(5, 0, 0)
    hh = auxiliary_trace(2, 4, 0)
    require(aa.degree() == 15 and hh.degree() == 18, "auxiliary degrees")
    require(aa.gcd(hh) == fmpq_poly([1]), "auxiliary coprimality")
    block = [b for b in range(11) if b % 3 == 5 % 3]
    require(block == [2, 5, 8], "source Jacobi block dimension")
    print("PASS: M=5 reduced trace denominator degree 15 versus source block dimension 3")


if __name__ == "__main__":
    face_identities()
    sine_seeds()
    family_coefficient_checks()
    full_cayley_checks()
    source_block_dimension_check()
    print("PASS: all-family uniform partial circle-count identities; no full RH claim")
