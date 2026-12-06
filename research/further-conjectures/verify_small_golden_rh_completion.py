"""Exact all-degree completion of C28's remaining negative endpoint.

Run: uv run --with python-flint==0.9.0 --with sympy==1.14.0 \
  research/further-conjectures/verify_small_golden_rh_completion.py

The analytic tail uses polynomial certificates in Q(sqrt(2),sqrt(5));
2490 finite endpoint cases use exact Q(sqrt(5)) beta-moment recurrences.
No floating-point root computation or numerical quadrature is used.
"""
from math import comb, isqrt
from pathlib import Path
import argparse
import json
import sympy as sp
from flint import fmpq
import verify_small_golden_endpoint as old

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")

K, P = old.K, old.P
x, k, rho = sp.symbols("x k rho")
s2, s5 = sp.sqrt(2), sp.sqrt(5)
FIELD = sp.QQ.algebraic_field(s2, s5)
CERTIFICATES = {}

# FIELD's primitive element is theta=sqrt(2)+sqrt(5). Isolate it by
# integer square roots, rather than a floating-point approximation.
SCALE = 10**30
THETA_LO = sum(sp.Rational(isqrt(d*SCALE*SCALE), SCALE) for d in (2, 5))
THETA_HI = THETA_LO + sp.Rational(2, SCALE)
assert FIELD.ext.as_expr() == s2+s5


def algebraic_sign(value):
    """Certified rational interval evaluation in the primitive element."""
    value = FIELD.convert(value)
    lo = hi = sp.Rational(0)
    for coefficient in value.to_list():
        products = [lo*THETA_LO, lo*THETA_HI,
                    hi*THETA_LO, hi*THETA_HI]
        lo = min(products)+sp.Rational(coefficient)
        hi = max(products)+sp.Rational(coefficient)
    assert lo > 0 or hi < 0 or lo == hi == 0, (lo, hi)
    return 1 if lo > 0 else -1 if hi < 0 else 0


def encoded_coefficients(poly):
    """Ascending polynomial powers, descending powers of theta."""
    return [[str(a) for a in FIELD.convert(poly.nth(j)).to_list()]
            for j in range(poly.degree()+1)]


def lambda_formulas(variable, parameter):
    z, h = variable, parameter
    D = (h-1)*(2*h-1)
    return [
        (z*(500*h**3+500*h*h+155*h+29)
         -(3500*h**3+3800*h*h+1275*h+225))
        /(50*D*((20*h+13)*z-120*h-81)),
        -2*((50*h*h+45*h+7)*z+500*h**3+600*h*h+265*h+69)
        /(25*D*((10*h+7)*z-70*h-51)),
        ((100*h*h+160*h+63)*z+100*h*h+40*h+27)/(200*D),
        2*((50*h*h+95*h+51)*z-10*h-4)/(25*(z+1)*D),
        ((350*h*h+805*h+539)*z-50*h*h-125*h-78)/(100*z*D),
    ]


def check_lambda_certificates():
    nu = 2*k+3
    H = {0: sp.Integer(1), 1: rho}
    cc = sp.cancel
    # The coefficient recurrence extends backwards here; k>=500 ensures
    # every actual index used is nonnegative.
    for j in range(0, -7, -1):
        H[j-1] = cc(5*(2*(k+j+nu)*H[j]-(k+j+1)*H[j+1])
                    /(k+j+2*nu-1))
    for j in range(1, 4):
        H[j+1] = cc((2*(k+j+nu)*H[j]
                    -(k+j+2*nu-1)*H[j-1]/5)/(k+j+1))

    def plus_one(j):
        return cc((5*(k+j+1)*H[j+1]-(k+j+2*nu)*H[j])/(8*nu))

    def plus_two(j):
        return cc((5*(k+j+1)*plus_one(j+1)
                   -(k+j+2*nu+2)*plus_one(j))/(8*(nu+1)))

    J = {j: plus_two(j) for j in range(-7, 3)}
    U = 3+2*s2+(2+3*s2/2)/k+s2/(16*k*k)
    upper_rho = cc(6-1/U)
    lc = 1+s2/2
    sqrt_majorant = 2*s2*k+3*s2/2+s2/(16*k)
    assert sp.cancel(sqrt_majorant**2-(8*k*k+12*k+5)
                     -sp.Rational(3,8)/k-sp.Rational(1,128)/k**2) == 0
    records = []
    count = 0
    for r, formula in enumerate(lambda_formulas(rho, k)):
        p = 4-r
        den = cc(sum(comb(p, i)*H[1-i] for i in range(p+1)))
        num = cc(sum(comb(p+5, i)*J[2-i] for i in range(p+6)))
        D, A = (k-1)*(2*k-1), (k+2)*(2*k+3)
        N = 400*k*k+150*k*r+350*k+20*r*r+45*r+145
        assert cc(formula-(N-A*num/den)/(100*D)) == 0
        fn, fd = sp.fraction(cc(formula))
        pn, pd = sp.Poly(fn, rho), sp.Poly(fd, rho)
        determinant = sp.factor(pn.nth(1)*pd.nth(0)-pn.nth(0)*pd.nth(1))
        det_shift = sp.Poly(determinant.subs(k, k+2).expand(), k)
        assert all(c > 0 for c in det_shift.all_coeffs())
        # All five denominators are nonzero on 0<rho<6, k>1:
        # r=0,1 negative (even at rho=6), r=2,3,4 positive.
        if r < 2:
            assert all(c < 0 for c in sp.Poly(fd.subs(rho, 6).subs(k, k+2).expand(), k).all_coeffs())
            assert all(c > 0 for c in sp.Poly(pd.nth(1).subs(k, k+2).expand(), k).all_coeffs())
        else:
            for j in (0, 1):
                coeff = pd.nth(j)
                if coeff != 0:
                    assert all(c > 0 for c in sp.Poly(coeff.subs(k, k+2).expand(), k).all_coeffs())
        a_r = (33+17*s2+r*(6+4*s2))/16+sp.Rational(1, 10)
        target = lc+a_r/(k-2)
        gap_num, gap_den = sp.fraction(cc(target-formula.subs(rho, upper_rho)))
        qn = sp.Poly(gap_num.subs(k, k+500).expand(), k, domain=FIELD)
        qd = sp.Poly(gap_den.subs(k, k+500).expand(), k, domain=FIELD)
        assert all(algebraic_sign(c) > 0 for c in qn.all_coeffs()+qd.all_coeffs())
        count += qn.degree()+qd.degree()+2
        records.append({"r": r, "numerator": encoded_coefficients(qn),
                        "denominator": encoded_coefficients(qd)})
    CERTIFICATES["lambda_positive_coefficients_in_k_minus_500"] = records
    print(f"PASS: five exact Mobius identities, monotonicity, and {count} positive tail coefficients.", flush=True)


def bernstein_coefficients(poly, left, right):
    n = poly.degree()
    coeff = [FIELD.convert(poly.nth(j)) for j in range(n+1)]
    l, d = FIELD.convert(left), FIELD.convert(right-left)
    powers = [sum((coeff[j]*comb(j, i)*l**(j-i)*d**i
                   for j in range(i, n+1)), FIELD.zero) for i in range(n+1)]
    return [sum((powers[j]*FIELD.convert(sp.Rational(comb(i, j), comb(n, j)))
                 for j in range(i+1)), FIELD.zero) for i in range(n+1)]


def check_stein_certificates():
    A, B = 2+s5, (5+s5)/2
    kap, lc = 25*(5-s5)/2, 1+s2/2
    b = x*(1-A*x)
    F = b*b*(1-4*x)
    v = 1-B*x
    c = (1-5*x)*(1-5*(1+s5)*x/4)
    u0 = (5+s5-sp.sqrt(10))/(10*A)
    u1 = (5+s5+sp.sqrt(10))/(10*A)
    D = u1-x
    U = 1-(6+2*A)*x+10*A*x*x
    C = lambda y: sp.Poly(y, x, domain=FIELD)
    BM, FF, V, CC, DD, UU = [C(y) for y in (b, F, v, c, D, U)]
    assert FF.diff() == 2*BM*UU
    assert UU == C(10*A*(x-u0)*(x-u1))
    factor, remainder = C(v**5-kap*lc*F).div(C(x-u0))
    assert remainder.is_zero
    assert algebraic_sign(u0) > 0
    assert algebraic_sign(sp.Rational(3, 20)-u0) > 0
    assert algebraic_sign(u1-sp.Rational(3, 20)) > 0
    assert algebraic_sign(1-A*sp.Rational(3,20)) > 0
    taus = [sp.Rational(j, 10**6) for j in (15235, 9934, 6477, 4223, 2754)]
    records, count = [], 0
    for r, tau in enumerate(taus):
        a_r = (33+17*s2+r*(6+4*s2))/16+sp.Rational(1, 10)
        # h=J/(u1-u), with the removable dominant saddle already canceled.
        J = -(CC*V**r*factor).mul_ground(1/(20*A))+C(tau*(x-u0))
        num = (-2*UU*J*DD-BM*C(1-4*x)*(J.diff()*DD+J)+2*BM*J*DD
               -(BM**2*C(1-4*x)*CC*V**r*DD**2).mul_ground(kap*a_r))
        num += (C((x-u0)**2)*DD**2).mul_ground(498*20*A*tau)
        num -= (DD**2).mul_ground(sp.Rational(1, 10000))
        assert algebraic_sign(J.eval(sp.Rational(3, 20))) > 0
        for j in range(30):
            bs = bernstein_coefficients(num, sp.Rational(j, 200), sp.Rational(j+1, 200))
            assert all(algebraic_sign(a) > 0 for a in bs), (r, j)
            count += len(bs)
        records.append({"r": r, "tau": str(tau), "polynomial": encoded_coefficients(num)})
    CERTIFICATES["stein_polynomials"] = records
    print(f"PASS: {count} strictly positive Bernstein coefficients on 150 subinterval certificates.", flush=True)
    # Rational tail and central-interval comparisons; all are closed
    # intervals, with strictly positive polynomial differences.
    comparisons = [
        (C(sp.Rational(3, 2500)-F), sp.Rational(3, 20), sp.Rational(1, 4), 20),
        (C(F-sp.Rational(99, 50000)), sp.Rational(9, 100), sp.Rational(1, 10), 2),
        (C(b-sp.Rational(1, 20)), sp.Rational(9, 100), sp.Rational(1, 10), 2),
        (C(sp.Rational(1, 16)-b), 0, sp.Rational(1, 4), 10),
        (C(sp.Rational(1, 16)+b), 0, sp.Rational(1, 4), 10),
    ]
    for poly, l, h, pieces in comparisons:
        for j in range(pieces):
            aa = l+(h-l)*sp.Rational(j, pieces)
            bb = l+(h-l)*sp.Rational(j+1, pieces)
            assert all(algebraic_sign(z) > 0 for z in bernstein_coefficients(poly, aa, bb))
    assert algebraic_sign(4-B) > 0
    assert algebraic_sign(8-sp.Rational(5, 4)*(1+s5)) > 0
    assert algebraic_sign(60-kap*lc) > 0
    assert algebraic_sign(250-kap*((33+17*s2+4*(6+4*s2))/16+sp.Rational(1,10))) > 0
    assert sp.Rational(3, 5) > sp.Rational(3, 4)**2
    assert sp.Rational(67,1000)*498+sp.Rational(3,160) < 50
    assert sp.Rational(67,1000) < sp.Rational(1,10)
    assert sp.Rational(500,100)*sp.Rational(20,33)**498 < sp.Rational(3,80000000)
    assert sp.Rational(501,500)*sp.Rational(20,33) < 1
    print("PASS: central mass, full tail, boundary signs, and k>=500 exponential comparison.", flush=True)


def exact_lambdas(parameter):
    nu = 2*parameter+3
    previous, current = fmpq(1), fmpq(2*nu)
    for j in range(1, parameter+1):
        previous, current = current, (2*(j+nu)*current-fmpq(j+2*nu-1,5)*previous)/(j+1)
    return lambda_formulas(current/previous, parameter)


def beta_moments(parameter):
    """Signed moments normalized by positive beta_m, for j=0,...,11."""
    m, A = 2*parameter-3, 2+old.rad
    term, m0, m1 = K(1), K(), K()
    for ell in range(m+1):
        ratio = fmpq(m+ell+1, 2*(2*(m+ell+parameter)+1))
        m0 += term
        m1 += term*ratio
        if ell < m:
            term = term*(-A)*fmpq(m-ell, ell+1)*ratio
    values = [m0, m1]
    for j in range(10):
        values.append((((A+4)*j+4*A*(parameter-1)+12*parameter-10)*values[-1]
                       -(j+2*parameter-2)*values[-2])/(A*(4*j+20*parameter-18)))
    return values


def check_finite_prefix():
    u = old.t
    b = u*(1-u*(2+old.rad))
    v = 1-u*(2+old.phi)
    c = (1-5*u)*(1-u*(5*(1+old.rad)/4))
    pairs = [(c*v**(r+5), c*b*b*(1-4*u)*v**r) for r in range(5)]
    count = 0
    for parameter in range(2, 500):
        moments, lambdas = beta_moments(parameter), exact_lambdas(parameter)
        for r, (p0, p1) in enumerate(pairs):
            M0 = sum((p0[j]*moments[j] for j in range(p0.degree()+1)), K())
            M1 = sum((p1[j]*moments[j] for j in range(p1.degree()+1)), K())
            assert M1.sign() > 0
            difference = M0-old.kappa*lambdas[r]*M1
            assert difference.sign() > 0, (parameter, r)
            if parameter < 10:
                assert K(lambdas[r]) == old.residual_lambda(parameter, r)
            if parameter in (2, 3):
                m, L = 2*parameter-3, 10*parameter+2*r
                beta = fmpq(1, 4*parameter-2)
                for j in range(m):
                    beta *= fmpq(j+1, 2*(2*(j+parameter)+1))
                derivative = old.transformed(parameter, r).derivative()(-1)
                assert derivative == difference*beta*(L+1)*(L+2)
            count += 1
    zeros = sum(old.certify_circle(old.zeta(5+10*j+2*r, 2*j+2, old.extremal(j,r)))
                for j in (0,1) for r in range(5))
    print("PASS: 10 independent full-transform versus beta-derivative identities.", flush=True)
    print(f"PASS: all {count} exact negative-endpoint signs for 2<=k<500, every r.", flush=True)
    print(f"PASS: all {zeros} zeta zeros in the 10 k=0,1 cases by exact Sturm counts.", flush=True)


def check_moment_recurrence():
    A = 2+s5
    m = 2*k-3
    sigma = x*(1-A*x)*(1-4*x)
    tau = sp.expand(sp.diff(sigma,x)+m*(1-A*x)*(1-4*x)
                    -m*A*x*(1-4*x)-4*(k-sp.Rational(3,2))*x*(1-A*x))
    expected = (2*k-2)-(4*A*(k-1)+12*k-10)*x+A*(20*k-18)*x*x
    assert sp.expand(tau-expected) == 0
    CERTIFICATES["field"] = {
        "primitive_element": "sqrt(2)+sqrt(5)",
        "minimal_polynomial_descending": [1,0,-14,0,9],
        "isolating_interval": [str(THETA_LO),str(THETA_HI)],
        "coefficient_convention": "outer: ascending polynomial powers; inner: descending powers of primitive element",
        "bernstein_intervals": ["j/200", "(j+1)/200", "0<=j<30"],
    }
    print("PASS: exact beta-moment integration-by-parts recurrence.", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-certificates", type=Path)
    args = parser.parse_args()
    check_moment_recurrence()
    check_lambda_certificates()
    check_stein_certificates()
    check_finite_prefix()
    if args.write_certificates:
        args.write_certificates.write_text(json.dumps(CERTIFICATES, indent=2)+"\n")
    else:
        path = Path(__file__).with_name("small-golden-rh-certificates.json")
        if path.exists():
            assert json.loads(path.read_text()) == CERTIFICATES
    print("PASS: C28's remaining negative endpoint is positive in every degree.", flush=True)
    print("Together with the established +1 endpoint and two-exception theorem, C28 satisfies RH.", flush=True)


if __name__ == '__main__':
    main()
