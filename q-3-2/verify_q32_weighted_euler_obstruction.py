"""Rigorous counterexample to one auxiliary weighted-Euler hypothesis.

Run:
  uv run --with python-flint==0.9.0 python \
    verify_q32_weighted_euler_obstruction.py --json weighted-euler-obstruction.json

The exact residual is constructed over Q(sqrt(3)). Arb isolates a nonreal
pair of L_(1602)[F_200]. This is NOT a counterexample to the Chinen RH
assertions. By default, a separate check certifies the auxiliary support
and mixed residue conditions at the same actual index M=200 (k=67).
No claim for unbounded degree is made.
"""

import argparse
import hashlib
import json
from math import comb, factorial
from pathlib import Path
from time import monotonic

from flint import acb_poly, arb, arb_poly, ctx, fmpq as Q, fmpq_poly as Poly

if not __debug__:
    raise SystemExit("Assertions are required; do not use -O or PYTHONOPTIMIZE.")

x = Poly([0, 1])
q = Q(3, 2)


def exact_continuant(M, weighted):
    """Return real and sqrt(3) components; all arithmetic here is exact."""
    old0, old1 = Poly(), Poly()
    p0, p1 = Poly([1]), Poly()
    a = 8*M+2
    for j in range(M):
        b = Q(j*(2*M-j+1), 12)
        c = Q(7*(M-j), 3)
        if weighted:
            d0 = x*(1+x)*p0.derivative() + (a*x+4*M+1)*p0
            d1 = x*(1+x)*p1.derivative() + (a*x+4*M+1)*p1
        else:
            d0, d1 = (x+4*M+1)*p0, (x+4*M+1)*p1
        n0 = d0+3*c*p1+b*old0
        n1 = d1+c*p0+b*old1
        old0, old1, p0, p1 = p0, p1, n0, n1
    return p0, p1


def weighted_euler(F, a):
    """Independent finite-difference definition of L_a."""
    values = [F(j) for j in range(F.degree()+1)]
    answer = []
    rising = Q(1)
    for j in range(F.degree()+1):
        answer.append(values[0]*rising/factorial(j))
        values = [values[k+1]-values[k] for k in range(len(values)-1)]
        rising *= a+j
    return Poly(answer)


def check_intertwining():
    for M in (1, 2, 5):
        f0, f1 = exact_continuant(M, False)
        p0, p1 = exact_continuant(M, True)
        assert weighted_euler(f0, 8*M+2) == p0
        assert weighted_euler(f1, 8*M+2) == p1


def polynomial_hash(*polys):
    data = [[str(c) for c in p] for p in polys]
    return hashlib.sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()


def obstruction():
    M = 200
    ctx.prec = 2200
    p0, p1 = exact_continuant(M, True)
    assert max(p0.degree(), p1.degree()) == M
    sqrt3 = arb(3).sqrt()
    constant = arb(p0[0])+sqrt3*arb(p1[0])
    assert constant > 0
    coeff = [(arb(p0[j])+sqrt3*arb(p1[j]))/constant for j in range(M+1)]
    roots = acb_poly(coeff).roots(tol=arb("1e-60"), maxprec=12000)
    assert len(roots) == M
    nonreal = [z for z in roots if not z.imag.contains(0)]
    assert len(nonreal) == 2
    assert sum(z.imag > 0 for z in nonreal) == 1
    assert sum(z.imag < 0 for z in nonreal) == 1
    real_candidates = [z for z in roots if z.imag.contains(0)]
    assert len(real_candidates) == 198
    assert all(z.real > -1 and z.real < 0 for z in real_candidates)
    # Certify the 198 real candidates independently by disjoint real
    # sign-change intervals, rather than treating imag.contains(0) as proof.
    ap = arb_poly(coeff)
    centers = sorted(z.real.mid() for z in real_candidates)
    intervals = []
    for j, center in enumerate(centers):
        neighbor_left = centers[j-1] if j else arb(-1)
        neighbor_right = centers[j+1] if j+1 < len(centers) else arb(0)
        left = (3*center+neighbor_left)/4
        right = (3*center+neighbor_right)/4
        assert left > -1 and right < 0
        assert ap(left)*ap(right) < 0
        intervals.append((left, right))
    intervals.sort(key=lambda interval: interval[0])
    assert all(intervals[j][1] < intervals[j+1][0] for j in range(197))
    for z in nonreal:
        assert z.real > arb("-0.352") and z.real < arb("-0.351")
        assert abs(z.imag) > arb("0.001079")
        assert abs(z.imag) < arb("0.001080")
    print("Certified: weighted-Euler P_200 has a nonreal conjugate pair.", flush=True)
    return {
        "M": M, "weighted_parameter": 1602,
        "exact_coefficient_field": "Q(sqrt(3))",
        "exact_coefficient_sha256": polynomial_hash(p0, p1),
        "degree": M, "isolated_nonreal_roots": 2,
        "isolated_real_roots_in_minus_one_zero": 198,
        "disjoint_real_sign_change_intervals": 198,
        "coefficient_precision_bits": 2200,
        "nonreal_root_enclosures": [
            {"real": z.real.str(55), "imaginary": z.imag.str(55)}
            for z in nonreal
        ],
    }


def trace_from_p(p):
    p /= p[0]
    degree = p.degree()//2
    assert p.degree() == 2*degree
    assert all(p[degree+j] == q**j*p[degree-j] for j in range(degree+1))
    coeff = [Q(0)]*(degree+1)
    for j in range(degree+1):
        coeff[degree-j] = p[j]-sum(
            coeff[degree-j+2*r]*comb(degree-j+2*r, r)*q**r
            for r in range(1, j//2+1)
        )
    return Poly(coeff)


def auxiliary_trace(M, nu):
    """Independent exact construction, sufficient for epsilon=0 control."""
    C = (1-x)*(1+x/8)
    G = 1+5*x/2-x*x/8
    L = 8*M+6*nu
    W = C**M*G**nu
    coeff = [Q(0)]*(L+1)
    for j, c in enumerate(W):
        coeff[M+3*j] = c
    shifted = Poly(coeff[::-1])(1+x)
    p = Poly([shifted[L-M-j]/comb(L, M+j) for j in range(L-2*M+1)])
    return trace_from_p(p)


def taylor_data(poly, order=8):
    derivatives = [poly]
    for j in range(order):
        derivatives.append(derivatives[-1].derivative()/Q(j+1))
    return (
        [arb_poly([arb(c) for c in f]) for f in derivatives],
        arb_poly([arb(abs(c)) for c in derivatives[-1]]),
    )


def taylor_ball(data, center, radius):
    """Taylor enclosure with a rigorous absolute-coefficient remainder."""
    derivatives, absolute_last = data
    order = len(derivatives)-1
    h = arb(0, radius)
    value = arb(0)
    for j in range(order-1, -1, -1):
        value = value*h+derivatives[j](center)
    bound = radius**order*absolute_last(abs(center)+radius)
    assert bound >= 0
    return value+arb(0, bound.upper())


def actual_control(center_path=None):
    """Finite support/residue check for the corresponding actual pencil."""
    M = 200
    A = auxiliary_trace(M, 0)
    H = auxiliary_trace(M-3, 4)
    assert A.degree() == 600 and H.degree() == 603
    quotient, remainder = divmod(H, A)
    assert quotient[3] == 1 and quotient[2] == -3 and quotient[1] == -Q(3,2)
    if center_path and center_path.exists():
        witness = json.loads(center_path.read_text())
        assert witness["M"] == 200 and witness["center_bits"] == 600
        numerators = [int(v) for v in witness["center_numerators"]]
        assert len(numerators) == 600
        print("Loaded 600 untrusted dyadic candidates; checking all real signs.", flush=True)
    else:
        ctx.prec = 3000
        seed_poly = acb_poly([arb(c) for c in A])
        print("Isolating the 600 actual auxiliary roots for a finite control.", flush=True)
        roots = seed_poly.roots(tol=arb(2)**(-120), maxprec=10000)
        assert len(roots) == 600 and all(z.imag.contains(0) for z in roots)
        ctx.prec = 5200
        ap = arb_poly([arb(c) for c in A])
        dp = ap.derivative()
        numerators = []
        for root in roots:
            center = root.real.mid()
            # Newton steps generate candidate midpoints only. The proof
            # below uses independent strict endpoint signs and intervals.
            for _ in range(5):
                derivative = dp(center)
                assert not derivative.contains(0)
                center = (center-ap(center)/derivative).mid()
            scaled = center.fmpq()*Q(2**600)+Q(1,2)
            numerators.append(int(scaled.numerator)//int(scaled.denominator))
        if center_path:
            center_path.write_text(json.dumps({
                "M": 200, "center_bits": 600,
                "scope": "Untrusted dyadic candidates; every interval and sign is rechecked.",
                "center_numerators": [str(v) for v in numerators],
            }, indent=2)+"\n")
            print("Saved 600 dyadic candidates before checking all real intervals.", flush=True)
    ctx.prec = 5200
    ap = arb_poly([arb(c) for c in A])
    derivative_data = taylor_data(A.derivative())
    remainder_data = taylor_data(remainder)
    lower = -arb(6).sqrt()
    upper = (3+arb(3).sqrt())/2
    radius = arb(2)**(-500)
    intervals = []
    for numerator in numerators:
        center = arb(numerator)/arb(2)**600
        left, right = center-radius, center+radius
        assert left > lower and right < upper
        # 600 disjoint sign-change intervals for a degree-600 polynomial
        # certify all roots as real and simple, without a floating zero test.
        assert ap(left)*ap(right) < 0
        ball = arb(center, radius)
        k0 = 2*ball*ball-6*ball+3
        derivative = taylor_ball(derivative_data, center, radius)
        assert not derivative.contains(0)
        mixed = -k0*taylor_ball(remainder_data, center, radius)/derivative
        assert mixed > 0
        intervals.append((left, right))
    intervals.sort(key=lambda interval: interval[0])
    assert all(intervals[j][1] < intervals[j+1][0] for j in range(599))
    print("Certified: actual A_200 has 600 simple supported roots and 600 positive mixed signs.", flush=True)
    return {
        "M": M, "k": 67, "nu": 0, "epsilon": 0,
        "A_degree": 600, "H_degree": 603,
        "exact_A_sha256": polynomial_hash(A),
        "exact_H_sha256": polynomial_hash(H),
        "disjoint_real_sign_change_intervals": 600,
        "support": "(-sqrt(6), (3+sqrt(3))/2)",
        "positive_values_of_minus_K0_H_over_Aprime": 600,
        "coefficient_precision_bits": 5200,
        "candidate_center_bits": 600,
        "interval_halfwidth": "2^-500",
        "interval_evaluation": "Taylor degree7 with a rigorous absolute-coefficient eighth-derivative remainder",
        "scope": "This actual-index control is finite, not an all-degree proof.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--skip-control", action="store_true")
    parser.add_argument("--control-centers", type=Path,
                        help="Optional dyadic witness: reuse if present, otherwise generate. All signs are still rechecked.")
    args = parser.parse_args()
    start = monotonic()
    check_intertwining()
    report = {
        "scope": "Counterexample to an auxiliary weighted-Euler hypothesis only; not a counterexample to Chinen RH.",
        "exact_intertwining_checks": [1, 2, 5],
        "weighted_euler_counterexample": obstruction(),
    }
    if not args.skip_control:
        report["actual_auxiliary_control"] = actual_control(args.control_centers)
    report["elapsed_seconds"] = monotonic()-start
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if args.json:
        args.json.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
