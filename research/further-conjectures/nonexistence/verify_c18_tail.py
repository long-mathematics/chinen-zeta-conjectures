"""Exact rational certificates for the C18 logarithmic bound and RH tail.

No floating point is used in the assertions.  The decimal output is explanatory.
This verifies the fixed logarithmic inequality and the analytic all-degree tail constants.
"""

from fractions import Fraction as F


def check(condition, message="Exact rational certificate check failed"):
    if not condition:
        raise ValueError(message)


def iv(x, y=None):
    return (F(x), F(x if y is None else y))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[1], -x[0])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    z = [a * b for a in x for b in y]
    return (min(z), max(z))


def inv(x):
    check(x[0] > 0 or x[1] < 0)
    return (1 / x[1], 1 / x[0])


def div(x, y):
    return mul(x, inv(y))


def scale(x, c):
    return mul(x, iv(c))


def power(x, n):
    z = iv(1)
    for _ in range(n):
        z = mul(z, x)
    return z


def log_point(x, terms=120):
    check(x > 0)
    if x < 1:
        return neg(log_point(1 / x, terms))
    z = (x - 1) / (x + 1)
    z2 = z * z
    zk = z
    ans = F(0)
    for k in range(terms):
        ans += 2 * zk / (2 * k + 1)
        zk *= z2
    tail = 2 * zk / ((2 * terms + 1) * (1 - z2))
    return (ans, ans + tail)


def log_iv(x):
    return (log_point(x[0])[0], log_point(x[1])[1])


def exp_point(x, terms=100):
    if x < 0:
        return inv(exp_point(-x, terms))
    check(x < terms + 2)
    term = F(1)
    ans = term
    for k in range(1, terms + 1):
        term *= x / k
        ans += term
    omitted = term * x / (terms + 1)
    tail = omitted / (1 - x / (terms + 2))
    return (ans, ans + tail)


def exp_iv(x):
    return (exp_point(x[0])[0], exp_point(x[1])[1])


den = 10**15
a = iv(F(1894427190999915, den), F(1894427190999916, den))
s = iv(F(1701301616704079, den), F(1701301616704080, den))
# a = 1 + 2/sqrt(5), s = sqrt(a+1).
check(a[0] > 1)
check((a[0] - 1)**2 < F(4, 5) < (a[1] - 1)**2)
q = add(a, iv(1))
check(s[0] > 0)
check(s[0]**2 < q[0] and q[1] < s[1]**2)


def derivative_numerator(x):
    # 288(a-2x) F'(x).
    out = scale(power(x, 3), 72)
    out = add(out, mul(sub(iv(72), scale(a, 36)), power(x, 2)))
    out = sub(out, mul(add(iv(256), scale(a, 54)), x))
    out = add(out, sub(add(scale(a, 128), scale(power(a, 2), 9)), iv(288)))
    return out


def log_gap(x):
    # F(x)=log|lambda|+1/20+(4/9)Re(lambda)-(1/96)Re(lambda^3).
    out = scale(log_iv(sub(a, scale(x, 2))), F(1, 2))
    out = add(out, iv(F(1, 20)))
    out = add(out, mul(add(iv(F(4, 9)), scale(a, F(1, 32))), x))
    out = sub(out, scale(power(x, 2), F(1, 16)))
    out = sub(out, scale(power(x, 3), F(1, 24)))
    return out


root_intervals = [
    iv(F(-2238881, 10**6), F(-2238880, 10**6)),
    iv(F(-36875, 10**6), F(-36874, 10**6)),
    iv(F(2222968, 10**6), F(2222970, 10**6)),
]
for j, r in enumerate(root_intervals):
    left = derivative_numerator(iv(r[0]))
    right = derivative_numerator(iv(r[1]))
    if j % 2 == 0:
        check(left[1] < 0 < right[0])
    else:
        check(right[1] < 0 < left[0])
# These disjoint sign changes isolate all roots of a cubic.  The third is
# outside [-s-1,s-1], so the possible minima are the two endpoints and root 1.
check(root_intervals[2][0] > s[1] - 1)
check(-s[0] - 1 < root_intervals[0][0])
check(root_intervals[0][1] < root_intervals[1][0])
check(root_intervals[1][1] < s[0] - 1)
checks = [sub(neg(s), iv(1)), root_intervals[0], sub(s, iv(1))]
for name, x in zip(["left endpoint", "interior minimum", "right endpoint"], checks):
    gap = log_gap(x)
    check(gap[0] > F(1, 400))
    print(name, "gap lower bound:", float(gap[0]))

# Constants in the d=2 tail bound.  L and C0 arise by summing the logarithmic
# inequality and using the first and third odd reciprocal-root moments.
L = F(553, 1440)
C0 = add(iv(F(125, 288)), add(scale(a, F(-4, 9)), scale(power(a, 3), F(1, 96))))
rho = F(1, 3)
A = add(iv(1), scale(q, rho*rho))
H2 = mul(A, exp_iv(iv(-2*L)))
check(H2[1] < F(7831, 10000)**2)

# t*=tan(pi/20)/sqrt(a) < 29/250, using pi<22/7,
# sin(x)<x, cos(x)>1-x^2/2 and sqrt(a)>11/8.
check(a[0] > F(121, 64))
check(F(1120, 9679) < F(29, 250))
check(F(7831, 10000) * (1 + 2*F(29, 250)) < F(193, 200))

denominator = mul(iv(1-rho), sub(iv(1), scale(q, rho)))
exponent = add(sub(iv(2*L), C0), div(scale(sub(q, iv(2)), rho), A))
C = mul(div(scale(a, rho*rho), mul(denominator, A)), exp_iv(exponent))
check(C[1] < 34)
check(34 * F(193, 200)**100 < 1)
print("C upper bound:", float(C[1]))
print("H^2 upper bound:", float(H2[1]))
print("34*(193/200)^100:", float(34 * F(193, 200)**100))
print("All exact rational certificates passed.")
