"""Exact checks of the partial C28 endpoint reduction (not a full RH proof).

Run with python-flint 0.9.0, for example:
  uv run --with python-flint==0.9.0 research/further-conjectures/verify_small_golden_endpoint.py

All computations use Q(sqrt(5)), represented by pairs of rational numbers
or rational polynomials. The negative-endpoint moment comparison remains open.
"""

from math import comb, prod
from flint import fmpq, fmpq_poly

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")


class K:
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = fmpq(a), fmpq(b)
    def __add__(self, other):
        other = K(other)
        return K(self.a+other.a, self.b+other.b)
    __radd__ = __add__
    def __neg__(self):
        return K(-self.a, -self.b)
    def __sub__(self, other):
        return self+-K(other)
    def __rsub__(self, other):
        return K(other)+-self
    def __mul__(self, other):
        other = K(other)
        return K(self.a*other.a+5*self.b*other.b,
                 self.a*other.b+self.b*other.a)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = K(other)
        norm = other.a**2-5*other.b**2
        assert norm
        return self*K(other.a/norm, -other.b/norm)
    def __pow__(self, n):
        if n < 0:
            return (K(1)/self)**(-n)
        out, value = K(1), self
        while n:
            if n % 2:
                out = out*value
            value = value*value
            n //= 2
        return out
    def __eq__(self, other):
        other = K(other)
        return self.a == other.a and self.b == other.b
    def __bool__(self):
        return bool(self.a or self.b)
    def sign(self):
        if not self.b:
            return int(self.a > 0)-int(self.a < 0)
        if not self.a:
            return int(self.b > 0)-int(self.b < 0)
        if self.a > 0 and self.b > 0:
            return 1
        if self.a < 0 and self.b < 0:
            return -1
        difference = self.a**2-5*self.b**2
        return ((int(difference > 0)-int(difference < 0))
                * (1 if self.a > 0 else -1))


class P:
    def __init__(self, coefficients=()):
        coefficients = [K(c) for c in coefficients]
        self.a = fmpq_poly([c.a for c in coefficients])
        self.b = fmpq_poly([c.b for c in coefficients])
    @classmethod
    def pair(cls, a, b):
        out = cls()
        out.a, out.b = a, b
        return out
    def degree(self):
        return max(self.a.degree(), self.b.degree())
    def __getitem__(self, i):
        return K(self.a[i], self.b[i])
    def __add__(self, other):
        if not isinstance(other, P):
            other = P([other])
        return P.pair(self.a+other.a, self.b+other.b)
    __radd__ = __add__
    def __neg__(self):
        return P.pair(-self.a, -self.b)
    def __sub__(self, other):
        return self+-other
    def __rsub__(self, other):
        return -self+other
    def __mul__(self, other):
        if not isinstance(other, P):
            other = P([other])
        return P.pair(self.a*other.a+5*self.b*other.b,
                      self.a*other.b+self.b*other.a)
    __rmul__ = __mul__
    def __truediv__(self, other):
        return self*(K(1)/K(other))
    def __pow__(self, n):
        out, value = P([1]), self
        while n:
            if n % 2:
                out = out*value
            value = value*value
            n //= 2
        return out
    def __eq__(self, other):
        if not isinstance(other, P):
            other = P([other])
        return self.a == other.a and self.b == other.b
    def __bool__(self):
        return bool(self.a or self.b)
    def derivative(self):
        return P.pair(self.a.derivative(), self.b.derivative())
    def __call__(self, value):
        if isinstance(value, P):
            out = P()
        else:
            value, out = K(value), K()
        for j in range(self.degree(), -1, -1):
            out = out*value+self[j]
        return out


def divide(left, right):
    assert right
    remainder, quotient = left, P()
    while remainder and remainder.degree() >= right.degree():
        j = remainder.degree()-right.degree()
        term = P([0]*j+[remainder[remainder.degree()]/right[right.degree()]])
        quotient += term
        remainder -= term*right
    return quotient, remainder


t = P([0, 1])
rad = K(0, 1)
s = rad-1
q = s*s
a = q-1
gamma = K(9, -4)
phi = (1+rad)/2
kappa = 100*a/q
G = 1+t*a
B = (1-t)*(1-t*gamma)
F = 1-t*(10*a)+t*t*(5*a*a)
U = 1+t*rad+t*t
V = 1+t*phi+t*t
C = (1+t/s)**5-(1+t/s)**3*(t/s)**2*(10*a)+(1+t/s)*(t/s)**4*(5*a*a)
E = (1+t)*(t*t-3*t+1)


def inv(exponent, factor, order):
    return P([K(comb(exponent+j-1, j))*factor**j for j in range(order)])


def residual_lambda(k, r):
    denominator = (G**(4-r)*inv(2*k+3, K(1), k+3)
                   *inv(2*k+3, gamma, k+3))[k+1]
    numerator = (G**(9-r)*inv(2*k+5, K(1), k+3)
                 *inv(2*k+5, gamma, k+3))[k+2]
    ratio = numerator/denominator
    D = (k-1)*(2*k-1)
    A = (k+2)*(2*k+3)
    N = 400*k*k+150*k*r+350*k+20*r*r+45*r+145
    return K(N)/(100*D)-K(A)*ratio/(100*a*D)


def transformed(k, r):
    m, L = 2*k-3, 10*k+2*r
    lam = residual_lambda(k, r)
    f = ((1+t)*U)**m*V**r*C*(V**5-t*t*(1+t)**2*U**2*(kappa*lam))
    assert f.degree() == 6*k+2*r+6
    return P([f[j]/comb(L, m+j) for j in range(f.degree()+1)])


def extremal(k, r):
    w = F*G**(5*k+r)
    for j in range(1, k+1):
        basis = F*G**(5*k+r-5*j)*(t*B*B)**j
        assert basis[j] == 1
        w -= basis*w[j]
    assert w[0] == 1 and all(not w[j] for j in range(1, k+1))
    assert w[k+1].sign() < 0
    return w


def zeta(n, d, w):
    values = []
    for j in range(n-d+1):
        i = d+j
        rhs = w[i//2]/(a*comb(n, i)) if i % 2 == 0 else K()
        values.append(rhs-sum((v*((-1)**(j-h)*comb(i-1, j-h))
                               for h, v in enumerate(values)), K()))
    p = P([values[j]-(q*values[j-1] if j else K())
           for j in range(len(values))])
    assert p.degree() == n+2-2*d
    assert p(1) == 1
    return p


def variations(sequence, value):
    signs = [poly(value).sign() for poly in sequence]
    signs = [x for x in signs if x]
    return sum(x != y for x, y in zip(signs, signs[1:]))


def certify_circle(p):
    Q = P([p[j]/s**j for j in range(p.degree()+1)])
    D = Q.degree()
    assert D % 2 and all(Q[j] == -Q[D-j] for j in range(D+1))
    R, remainder = divide(Q, t-1)
    assert not remainder
    g = R.degree()//2
    cheb = [P([2]), t]
    for j in range(2, g+1):
        cheb.append(t*cheb[-1]-cheb[-2])
    trace = P([R[g]])
    for j in range(1, g+1):
        trace += cheb[j]*R[g+j]
    assert trace.degree() == g and trace(-2) and trace(2)
    sequence = [trace, trace.derivative()]
    while sequence[-1].degree() > 0:
        _, remainder = divide(sequence[-2], sequence[-1])
        assert remainder
        sequence.append(-remainder)
    assert variations(sequence, K(-2))-variations(sequence, K(2)) == g
    return D


def check_symbolic_identities():
    u = t*(1-t)
    cp = 1+u*((5*rad-7)/4)+u*u*((5*rad-11)/4)
    cm = (1-5*u)*(1-u*(5*(1+rad)/4))
    for eps in (1, -1):
        X, Y = 1-t+t*(K(eps)/s), t*(K(eps)/s)
        H = X**5-X**3*Y**2*(10*a)+X*Y**4*(5*a*a)
        assert H == ((1-2*t)*cp if eps == 1 else cm)
    # This independent variable is u, rather than the beta variable t.
    uu = t
    bm = uu*(1-uu*(2+rad))
    vm = 1-uu*(2+phi)
    cmu = (1-5*uu)*(1-uu*(5*(1+rad)/4))
    square = bm*bm*(1-4*uu)
    assert square.derivative()*vm-5*square*vm.derivative() == 2*bm*cmu
    assert cmu*cmu+square*(kappa/4) == vm**5
    print("PASS: both harmonic endpoint identities, moment Jacobian, and norm identity.")


def check_bounds():
    Q = fmpq
    assert Q(447,200)**2 < 5 < Q(56,25)**2
    assert Q(1,2) < a.a+a.b*Q(56,25)  # b<0: lower embedding bound
    rho = Q(7,20)
    assert (1+Q(53,100)*rho)**5/((1-rho)**2*(1-Q(3,50)*rho)**2) < 6
    assert Q(156*20+9,50*(20-2)) < 4
    assert Q(22,64) < rho
    assert 104+314-243 > 0
    assert 5605 > 0 and 2300 > 0 and 100 > 0
    assert Q(9,50)*(1+Q(6,25)*Q(9,50)) < Q(19,100)
    assert Q(9,50)*(1+Q(23,100)*Q(9,50)) > Q(187,1000)
    assert 34*Q(187,1000)**2 > 1
    assert Q(6,25)*(1+Q(23,100)*Q(6,25)) > Q(253,1000)
    assert 34*Q(253,1000)**2-1 > 1
    assert Q(9,10)**4 > Q(1,2)
    assert Q(81,64) < Q(4,3)
    assert Q(190,253)**37 < Q(1,1000)
    print("PASS: all rational inequalities for the uniform +1 endpoint tail k>=20.")


def check_residual(k, r):
    n, d, m = 5+10*k+2*r, 2*k+2, 2*k-3
    w = extremal(k, r)
    h = [K()]*(n-4)
    for j in range(w.degree()+1):
        weight = 2*j
        for xo, yo, scalar in ((4, 1, 5*a*a), (2, 3, -10*a), (0, 5, K(1))):
            if n-weight >= xo and weight >= yo:
                h[weight-yo] += w[j]*scalar*prod(range(n-weight-xo+1, n-weight+1))*prod(range(weight-yo+1, weight+1))
    alpha = h[m]
    base = B**m*F*G**r
    beta = h[m+2]-alpha*(base*G**5)[1]
    expected = base*(G**5*alpha+t*B*B*beta)
    assert all(v == (expected[(j-m)//2] if j >= m and (j-m) % 2 == 0 else K())
               for j, v in enumerate(h))
    assert -beta/(100*a*alpha) == residual_lambda(k, r)
    R = transformed(k, r)
    p = zeta(n, d, w)
    Qz = P([p[j]/s**j for j in range(p.degree()+1)])
    assert R/R[0] == (E*Qz)/(E*Qz)[0]


def main():
    check_symbolic_identities()
    check_bounds()
    for k in (2, 3):
        for r in range(5):
            check_residual(k, r)
    print("PASS: 10 independent differential residual and zeta-transform checks.")
    zeros = 0
    for k in (0, 1):
        for r in range(5):
            zeros += certify_circle(zeta(5+10*k+2*r, 2*k+2, extremal(k, r)))
    print(f"PASS: all {zeros} zeros in the 10 low-k cases satisfy RH by exact Sturm counts.")
    cases = 0
    for k in range(2, 20):
        for r in range(5):
            R = transformed(k, r)
            assert all(R[j] == -R[R.degree()-j] for j in range(R.degree()+1))
            _, remainder = divide(R, E)
            assert not remainder
            assert R.derivative()(1).sign() > 0
            cases += 1
    print(f"PASS: {cases} exact +1 derivative signs for 2<=k<20.")
    print("The positive real reciprocal-pair exclusion is complete in every degree.")
    print("C28 remains unresolved: the all-degree negative-endpoint moment comparison is not proved.")


if __name__ == '__main__':
    main()
