#!/usr/bin/env python3
"""Exact audit of the sharp parameter union for quadratic-power RH.

All finite parameter intervals, including their endpoints, are certified
by exact Bernstein coefficients. No floating-point arithmetic or root
approximation is used. The accompanying analytic argument covers every
m >= 140 uniformly in the indicated interval of q.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as Qrat
from math import comb, lcm, prod
from pathlib import Path

from flint import fmpz_poly
import sympy as sp

from verify_quadratic_power_upper_classification import defining_zeta, q, T

if not __debug__:
    raise RuntimeError("Imported verification routines require assertions; do not use -O.")


def require(condition, label):
    if not condition:
        raise AssertionError(label)


Q = fmpz_poly([0, 1])
ONE = fmpz_poly([1])
ZERO = fmpz_poly([])


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def mul(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]


def scale(a, k):
    return a[0]*k, a[1]*k


def exact_gaussian_division(a, z):
    denominator = z[0]*z[0] + z[1]*z[1]
    require(denominator > 0, "nonzero Gaussian divisor")
    real = a[0]*z[0] + a[1]*z[1]
    imag = a[1]*z[0] - a[0]*z[1]

    def quotient(p):
        coefficients = [int(c) for c in p]
        require(all(c % denominator == 0 for c in coefficients),
                "exact Gaussian coefficient division")
        return fmpz_poly([c // denominator for c in coefficients])

    return quotient(real), quotient(imag)


class GaussianTraceFamily:
    """Polynomial-in-q recurrence at one rational Gaussian point Z/D.

    f=(2m-1)!! D^(m-1) F_m(Z/D,q),
    df=(2m-1)!! D^(m-2) F'_m(Z/D,q).
    Every component is an integer polynomial in q.
    """

    def __init__(self, point):
        self.a, self.b, self.d = point
        require(self.b > 0 and self.d > 0, "upper-half-plane point")
        self.z = (ONE*self.a, ONE*self.b)
        self.f = (ONE, ZERO)
        self.df = (ZERO, ZERO)
        self.cm, self.c = (2*ONE, ZERO), self.z
        self.dcm, self.dc = (ZERO, ZERO), (ONE, ZERO)
        self.factor, self.m = 1, 1

    def advance(self, target):
        require(target >= self.m, "recurrence moves forward")
        while self.m < target:
            m, d = self.m + 1, self.d
            cn = sub(mul(self.z, self.c), scale(self.cm, Q*d*d))
            dcn = sub(add(self.c, mul(self.z, self.dc)),
                      scale(self.dcm, Q*d*d))
            fn = exact_gaussian_division(
                add(scale(self.f, 2*m*(Q-ONE)*d*d),
                    scale(sub(cn, scale(self.c, Q*d)), self.factor)),
                (self.a-2*d, self.b))
            dfn = exact_gaussian_division(
                sub(add(scale(self.df, 2*m*(Q-ONE)*d*d),
                        scale(sub(dcn, scale(self.dc, Q*d)), self.factor)), fn),
                (self.a-2*d, self.b))
            self.cm, self.c = self.c, cn
            self.dcm, self.dc = self.dc, dcn
            self.f, self.df = fn, dfn
            self.factor *= 2*m-1
            self.m = m
        witness = self.df[1]*self.f[0] - self.df[0]*self.f[1]
        require(not witness.is_zero(), "nonzero witness polynomial")
        content = int(witness.content())
        require(content > 0, "positive content normalization")
        return witness // content


def positive_bernstein_certificate(poly, left, right):
    """Check all Bernstein coefficients on a closed rational interval.

    First form D^n p((L+(R-L)t)/D), which has integer power
    coefficients. A common positive multiple of binomial(n,j) then
    converts the Bernstein coefficients to integers without changing signs.
    """
    require(left < right, "nonempty parameter interval")
    n = poly.degree()
    denominator = lcm(left.denominator, right.denominator)
    lo = int(left*denominator)
    width = int((right-left)*denominator)
    rescaled = fmpz_poly([
        int(poly[j])*denominator**(n-j) for j in range(n+1)
    ])
    power = rescaled(fmpz_poly([lo, width]))
    common = lcm(*(comb(n, j) for j in range(n+1)))
    weights = [int(power[j])*(common//comb(n, j)) for j in range(n+1)]
    bernstein = [sum(weights[j]*comb(i, j) for j in range(i+1))
                 for i in range(n+1)]
    require(all(c > 0 for c in bernstein),
            ("strict Bernstein positivity", left, right, n))
    return len(bernstein)


def independent_normalization_checks():
    X = sp.symbols("X")
    points = [(-1, 2, 3), (7, 1, 10), (13, 1, 10)]
    families = {point: GaussianTraceFamily(point) for point in points}
    count = 0
    for m in range(2, 9):
        original = defining_zeta(m)
        g = m-1
        dickson = [sp.Integer(2), X]
        for j in range(2, g+1):
            dickson.append(sp.expand(X*dickson[-1]-q*dickson[-2]))
        trace = sp.expand(original.nth(g) + sum(
            original.nth(g-j)*dickson[j] for j in range(1, g+1)))
        require(sp.expand(T**g*trace.subs(X, q*T+1/T)-original.as_expr()) == 0,
                ("independent reciprocal trace", m))
        odd_factorial = prod(range(1, 2*m, 2))
        for point, family in families.items():
            family.advance(m)
            a, b, d = point
            z = sp.Rational(a, d) + sp.I*sp.Rational(b, d)

            def expression(pair):
                return sum((int(pair[0][j])+sp.I*int(pair[1][j]))*q**j
                           for j in range(max(len(pair[0]), len(pair[1]))))

            require(sp.expand(expression(family.f)
                              -odd_factorial*d**(m-1)*trace.subs(X,z)) == 0,
                    ("Gaussian recurrence normalization", m, point))
            require(sp.expand(expression(family.df)
                              -odd_factorial*d**(m-2)*sp.diff(trace,X).subs(X,z)) == 0,
                    ("Gaussian derivative normalization", m, point))
            count += 1
    print(f"PASS: {count} independent original-zeta/trace/Gaussian-derivative comparisons.")


def verify_finite_cover():
    path = Path(__file__).with_name("quadratic-power-lower-certificates.json")
    data = json.loads(path.read_text())
    rows = data["intervals"]
    require(len(rows) == 763, "complete certificate record count")
    grouped = defaultdict(list)
    for record in rows:
        require(len(record) == 8 and all(type(v) is int for v in record),
                "integer certificate schema")
        m, ln, ld, rn, rd, a, b, d = record
        require(ld > 0 and rd > 0 and d > 0 and b > 0,
                "positive certificate denominators and imaginary part")
        grouped[m].append((Qrat(ln,ld), Qrat(rn,rd), (a,b,d)))
    require(sorted(grouped) == list(range(4,140)), "all finite degree parameters")
    families = {}
    coefficient_count = 0
    for m in range(4,140):
        intervals = sorted(grouped[m])
        cursor = Qrat(0)
        current_polynomials = {}
        for left, right, point in intervals:
            require(left == cursor and left < right <= Qrat(473,1000),
                    ("exact gap-free parameter cover", m, cursor, left, right))
            cursor = right
            if point not in current_polynomials:
                if point not in families:
                    families[point] = GaussianTraceFamily(point)
                current_polynomials[point] = families[point].advance(m)
            coefficient_count += positive_bernstein_certificate(
                current_polynomials[point], left, right)
        require(cursor == Qrat(473,1000), ("closed upper endpoint covered", m))
    print(f"PASS: {len(rows)} exact closed-interval certificates, {coefficient_count} positive Bernstein coefficients, {len(families)} rational Gaussian points.")
    print("PASS: every 4<=m<140 and every 0<=q<=473/1000 is covered without gaps.")


def verify_uniform_tail():
    eps, smax = Qrat(1,10000), Qrat(7,10)
    require(eps/2+Qrat(179,20000) == Qrat(9,1000), "root-radius allowance")
    require(4*smax*eps+eps*eps < Qrat(179,10000)**2,
            "uniform quadratic-root bound")
    require((1+eps*eps/(4*(1-smax)**2))*Qrat(999,1000)**2 < 1,
            "uniform lower bound for b")
    require(Qrat(2000,999)*(smax+Qrat(9,1000))/(1+smax) < Qrat(17,20),
            "uniform root-to-pole ratio")
    require(smax+Qrat(9,1000)<1, "both quadratic roots below one")
    require(4+eps*eps < Qrat(201,100)**2 < 5, "uniform d bound")
    require(2*Qrat(9,100)/Qrat(201,100)>Qrat(2,25), "uniform pole coefficient")
    gamma, constant, m = Qrat(17,20), Qrat(5000,9), 140
    require(constant == 4/(Qrat(3,5)*Qrat(2,25)*(1-gamma)), "tail constant")
    e0 = constant*gamma**(m+1)/(2*m+1)
    e1 = constant*Qrat(30005,3)*gamma**(m+1)
    norm = Qrat(15*m+115,9)
    imaginary = Qrat(9*m-391,450000)
    require(gamma**141 < Qrat(1,8_000_000_000), "simple rational power bound")
    require(e0 < Qrat(1,1000), "nonvanishing denominator")
    require(e1+norm*e0 < imaginary*(1-e0), "uniform tail base inequality")
    # The only nonconstant rational prefactor in norm*e0 decreases:
    require(15-2*115 < 0, "decreasing prefactor for every later m")
    require(Qrat(473,1000)<Qrat(49,100), "finite interval lies in uniform tail domain")
    print("PASS: all rational uniform-tail bounds; every m>=140 and 0<q<=49/100 fails RH.")


def verify_small_degrees():
    s = sp.symbols("s")
    lower = 2*sp.sqrt(5)-4
    require(sp.Rational(20,9)**2<5<sp.Rational(4473,2000)**2,
            "4/9 < sharp lower endpoint < 473/1000")
    require(3<sp.Rational(3527,2000)**2,
            "473/1000 below the m=2 lower endpoint")
    negative_endpoint = 2*s**3+s*s-4*s+2
    require(sp.expand(sp.diff(negative_endpoint,s)-2*(s+1)*(3*s-2)) == 0,
            "m=3 negative endpoint monotonicity")
    require(negative_endpoint.subs(s,sp.Rational(2,3)) == sp.Rational(10,27),
            "m=3 strict negative-endpoint bound")
    require(sp.expand(lower**2+8*lower-4) == 0, "sharp m=3 discriminant")
    print("PASS: exact m=2 and m=3 boundary comparisons and the sharp lower parameter.")


if __name__ == "__main__":
    independent_normalization_checks()
    verify_finite_cover()
    verify_uniform_tail()
    verify_small_degrees()
    print("PASS: sharp union over all m>=2 is [2*sqrt(5)-4, 4+2*sqrt(3)] excluding q=1.")
    print("The arbitrary-degree below-one interval description and width monotonicity remain open.")
