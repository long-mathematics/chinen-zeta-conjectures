"""Second check of the quadratic lower cover, without trace divisions."""

import json
from fractions import Fraction
from math import lcm
from pathlib import Path

from flint import fmpz_poly as Poly

if not __debug__:
    raise RuntimeError("Assertions are essential. Run without -O.")
data = Path(__file__).resolve().parents[2] / (
    "research/further-conjectures/quadratic-power-lower-certificates.json"
)
records = json.loads(data.read_text())["intervals"]


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[1] * y[0] + x[0] * y[1]


def times(x, k):
    return x[0] * k, x[1] * k


q = Poly([0, 1])
one = Poly([1]), Poly([])
zero = Poly([]), Poly([])


def check_sign(p, left, right):
    # Test (1+t)^n p((left+right*t)/(1+t)) by two affine shifts and reversal.
    n = p.degree()
    common = lcm(left.denominator, right.denominator)
    a, b = int(left * common), int(right * common)
    scaled = Poly([p[i] * common ** (n - i) for i in range(n + 1)])
    v = scaled(Poly([b, a - b]))
    h = Poly([v[n - j] for j in range(n + 1)])(Poly([1, 1]))
    assert h.degree() == n and all(c > 0 for c in h)
    return n + 1


def witnesses(A, B, D, end):
    # S_m=L^(m-1)K_m and V_m=(L*d/dZ-(m-1))S_m=L^m J_m.
    Z, L = (A, B), (A - 2 * D, B)
    back, current = zero, one  # U_{-1}, U_0 for C'_m = m U_{m-1}
    cm1 = Z
    cold = times(one, 2)
    S, V, scale = one, zero, one
    for m in range(2, end + 1):
        cn = plus(mul(current, Z), times(back, -q * D * D))
        cm = plus(mul(cm1, Z), times(cold, -q * D * D))
        delta = plus(cm, times(cm1, -q * D))
        deriv = plus(times(cn, m), times(current, -q * D * (m - 1)))
        t = 2 * m * (q - 1) * D * D
        V = plus(
            times(plus(V, times(S, -1)), t),
            mul(scale, plus(mul(deriv, L), times(delta, -1))),
        )
        S = plus(times(S, t), mul(scale, delta))
        yield m, S, V
        scale = times(mul(scale, L), 2 * m - 1)
        cold, cm1 = cm1, cm
        back, current = current, cn


by_point = {}
cover = {m: [] for m in range(4, 140)}
for m, l, d, r, e, A, B, D in records:
    assert B > 0 and D > 0
    a, b = Fraction(l, d), Fraction(r, e)
    by_point.setdefault((A, B, D), {}).setdefault(m, []).append((a, b))
    cover[m].append((a, b))
for intervals in cover.values():
    x = Fraction(0)
    for a, b in sorted(intervals):
        assert a == x and b > a
        x = b
    assert x == Fraction(473, 1000)
count = 0
for (A, B, D), batch in by_point.items():
    for m, S, V in witnesses(A, B, D, max(batch)):
        if m in batch:
            W = mul(V, (A - 2 * D, -B))
            p = W[1] * S[0] - W[0] * S[1]
            assert p.content() > 0
            p = p // p.content()
            for a, b in batch[m]:
                count += check_sign(p, a, b)
assert (len(cover), len(by_point), len(records), count) == (136, 102, 763, 56894)
print(
    "PASS: division-free recurrence and two affine shifts verified 56,894 strict signs on 763 intervals."
)


# Check the four two-sided enclosures in Section 6.2 as rational surds.
def positive(a, b, q):
    if not a or not b or a * b > 0:
        return (a or b) > 0
    return a * a > b * b * q if a > 0 else b * b * q > a * a


for q0, M, lo, after in (
    (Fraction(2), 5, 191, -1196),
    (Fraction(3, 2), 8, 714, -447),
    (Fraction(11, 10), 36, 25, -1023),
    (Fraction(21, 20), 70, 200, -823),
):
    a, b = Fraction(1), Fraction(0)
    for j in range(2, M + 2):
        t = Fraction(j, 2 * j - 3)
        a, b = t * (a + b), t * (a / q0 + b) - 1
        if j >= M:
            c = lo if j == M else after
            assert positive(a - Fraction(c, 1000), b, q0)
            assert positive(Fraction(c + 1, 1000) - a, -b, q0)
print("PASS: all eight exact endpoint enclosures in Section 6.2.")
