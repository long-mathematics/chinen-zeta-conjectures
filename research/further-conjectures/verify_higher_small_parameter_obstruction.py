"""Exact obstruction to a proposed small-parameter RH shortcut, plus finite RH checks.

Run with Python 3.12 and python-flint 0.9.0:
  uv run --with python-flint==0.9.0 research/further-conjectures/verify_higher_small_parameter_obstruction.py --sturm-only
  uv run --with python-flint==0.9.0 research/further-conjectures/verify_higher_small_parameter_obstruction.py

Polynomial pairs represent Q(sqrt(D)) exactly. Sturm decisions use rational
comparisons only. Finite critical-circle checks use validated Arb signs.
Neither the obstruction nor any finite scan resolves C25, C26, or C27.
"""

if not __debug__:
    raise RuntimeError("Assertions are required; do not use -O.")

from math import comb, prod
from flint import fmpq as Q, fmpq_poly as Poly, arb, acb, ctx
import argparse

D = 2
T = Poly([0, 1])


def pair(a=0, b=0):
    return Poly(a) if isinstance(a, list) else Poly([a]), Poly(b) if isinstance(
        b, list
    ) else Poly([b])


def add(u, v):
    return u[0] + v[0], u[1] + v[1]


def neg(u):
    return -u[0], -u[1]


def sub(u, v):
    return add(u, neg(v))


def mul(u, v):
    return u[0] * v[0] + D * u[1] * v[1], u[0] * v[1] + u[1] * v[0]


def scale(u, a):
    return u[0] * a, u[1] * a


def power(u, n):
    out = pair(1)
    while n:
        if n % 2:
            out = mul(out, u)
        n //= 2
        if n:
            u = mul(u, u)
    return out


def divexact(u, v):
    den = v[0] * v[0] - D * v[1] * v[1]
    nums = (u[0] * v[0] - D * u[1] * v[1], u[1] * v[0] - u[0] * v[1])
    out = []
    for num in nums:
        z, r = divmod(num, den)
        assert not r
        out.append(z)
    return tuple(out)


def nth(u, j):
    return pair(u[0][j], u[1][j])


def zero(u):
    return not u[0] and not u[1]


def evalarb(u, j):
    return arb(u[0][j]) + arb(u[1][j]) * arb(D).sqrt()


def degree(u):
    return max(u[0].degree(), u[1].degree())


def extremal(ell, a, k, r):
    G = add(pair(1), mul(a, (T, Poly([]))))
    F = pair(0)
    A = pair(0)
    for j in range(ell // 2 + 1):
        F = add(
            F, scale(mul(power(a, j), (T**j, Poly([]))), (-1) ** j * comb(ell, 2 * j))
        )
    for j in range((ell - 1) // 2 + 1):
        A = add(
            A,
            scale(
                mul(power(a, j), (T**j, Poly([]))),
                Q((-1) ** j * comb(ell, 2 * j + 1), ell),
            ),
        )
    B = mul(mul(A, A), (T, Poly([])))
    Gell = power(G, ell)
    basis = mul(F, power(G, ell * k + r))
    w = basis
    for j in range(1, k + 1):
        basis = mul(divexact(basis, Gell), B)
        assert nth(basis, j) == pair(1)
        w = sub(w, mul(nth(w, j), basis))
    assert nth(w, 0) == pair(1)
    assert all(zero(nth(w, j)) for j in range(1, k + 1))
    assert sgn(nth(w, k + 1)) < 0
    return w


def zeta(n, d, w, q):
    derivative = [[Q(0)] * n for _ in range(2)]
    for weight in range(d, n + 1, 2):
        for h in range(2):
            derivative[h][n - weight] = weight * w[h][weight // 2]
    shifted = tuple(Poly(v)(1 + T) for v in derivative)
    denominator = comb(n - 1, d - 1)
    values = [[], []]
    for i in range(n - d + 1):
        for h in range(2):
            values[h].append(shifted[h][n - d - i] / denominator)
        denominator = denominator * (n - d - i) // (d + i)
    vals = tuple(Poly(v) for v in values)
    p = mul(vals, sub(pair(1), mul(q, (T, Poly([])))))
    p = tuple(v.truncate(n - d + 1) for v in p)
    p = divexact(p, scale(sub(q, pair(1)), n))
    assert degree(p) == n + 2 - 2 * d
    g = degree(p) // 2
    qi = pair(1)
    for i in range(g + 1):
        assert zero(add(nth(p, g + i), mul(qi, nth(p, g - i))))
        qi = mul(qi, q)
    return p


def circle(p, q):
    degree_p = degree(p)
    g = degree_p // 2
    assert degree_p == 2 * g
    if g == 0:
        return (0, 0)
    qi = pair(1)
    for i in range(g + 1):
        assert zero(sub(nth(p, g + i), mul(qi, nth(p, g - i))))
        qi = mul(qi, q)
    ctx.prec = 250 + 10 * degree_p
    qq = evalarb(q, 0)
    assert qq > 1
    root = qq.sqrt()
    den = evalarb(p, 0)
    mesh = 1 << (16 * g).bit_length()
    sc = root ** (-g)
    values = [acb(0)] * mesh
    for i in range(g, -1, -1):
        values[(i - g) % mesh] = values[g - i] = acb(evalarb(p, i) * sc / den)
        sc *= root
    prev = changes = 0
    for value in acb.dft(values)[: mesh // 2 + 1]:
        assert value.imag.contains(0)
        sign = int(value.real > 0) - int(value.real < 0)
        if sign:
            changes += int(bool(prev) and prev != sign)
            prev = sign
    return g, changes


def falling(n, r):
    return prod(range(n - r + 1, n + 1)) if n >= r else 0


def forms(ell, a):
    G = add(pair(1), mul(a, (T, Poly([]))))
    F = pair(0)
    B = pair(0)
    for j in range(ell // 2 + 1):
        F = add(
            F, scale(mul(power(a, j), (T**j, Poly([]))), (-1) ** j * comb(ell, 2 * j))
        )
    for j in range((ell - 1) // 2 + 1):
        B = add(
            B,
            scale(
                mul(power(a, j), (T**j, Poly([]))),
                Q((-1) ** j * comb(ell, 2 * j + 1), ell),
            ),
        )
    return G, F, B


def residual(ell, k, r, a, full_check=False):
    n = ell + 2 * ell * k + 2 * r
    d = 2 * k + 2
    m = d - ell + 1
    s = (ell - 4) // 2
    assert m >= 1
    G, F, B = forms(ell, a)
    BB = mul(mul(B, B), (T, Poly([])))
    W = extremal(ell, a, k, r)
    hs = []
    for j in range(s + 1):
        exponent = m + 2 * j
        value = pair(0)
        for i in range(ell // 2):
            dy = 2 * i + 1
            dx = ell - dy
            wt = exponent + dy
            symbol = scale(
                divexact(pair(1), power(a, i + 1)), Q((-1) ** i * comb(ell, dy), ell)
            )
            value = add(
                value,
                scale(
                    mul(nth(W, wt // 2), symbol), falling(wt, dy) * falling(n - wt, dx)
                ),
            )
        hs.append(value)
    base = mul(mul(power(B, m), F), power(G, r))
    accumulated = pair(0)
    gamma = []
    for j in range(s + 1):
        basis = mul(base, mul(power(G, ell * (s - j)), power(BB, j)))
        coefficient = sub(hs[j], nth(accumulated, j))
        gamma.append(coefficient)
        accumulated = add(accumulated, mul(coefficient, basis))
    assert all(zero(sub(nth(accumulated, j), hs[j])) for j in range(s + 1))
    if full_check:
        full = [pair(0) for _ in range(n - ell + 1)]
        for wt in range(0, n + 1, 2):
            for i in range(ell // 2):
                dy = 2 * i + 1
                dx = ell - dy
                if wt < dy or n - wt < dx:
                    continue
                symbol = scale(
                    divexact(pair(1), power(a, i + 1)),
                    Q((-1) ** i * comb(ell, dy), ell),
                )
                term = scale(
                    mul(nth(W, wt // 2), symbol), falling(wt, dy) * falling(n - wt, dx)
                )
                full[wt - dy] = add(full[wt - dy], term)
        for exponent, coefficient in enumerate(full):
            expected = (
                nth(accumulated, (exponent - m) // 2)
                if exponent >= m and (exponent - m) % 2 == 0
                else pair(0)
            )
            assert zero(sub(expected, coefficient))
    gamma = [divexact(g, gamma[0]) for g in gamma]
    C = pair(0)
    const = scale(divexact(pair(1), a), Q(-1, 4 * ell * ell))
    for j, g in enumerate(gamma):
        C = add(
            C,
            mul(
                mul(g, power(const, j)),
                (T ** (s - j) * (1 - T) ** (2 * j) * (1 + T), Poly([])),
            ),
        )
    deg = 2 * s + 1
    M = pair(0)
    for j in range(deg + 1):
        term = Poly([1])
        for i in range(j):
            term *= T + i
        for i in range(deg - j):
            term *= T + m + 1 + j + i
        M = add(M, mul(nth(C, j), (term, Poly([]))))
    MR = divexact(M, (2 * T + m + deg, Poly([])))
    centered = tuple(v(T - Q(m + deg, 2)) for v in MR)
    assert all(zero(nth(centered, j)) for j in range(1, 2 * s + 1, 2))
    return m, MR, centered


def deriv(u):
    return tuple(v.derivative() for v in u)


def sgn(u):
    a = u[0][0]
    b = u[1][0]
    assert degree(u) <= 0
    if not b:
        return int(a > 0) - int(a < 0)
    if not a:
        return int(b > 0) - int(b < 0)
    if (a > 0) == (b > 0):
        return int(a > 0) - int(a < 0)
    c = a * a - D * b * b
    assert c
    return (int(a > 0) - int(a < 0)) * (int(c > 0) - int(c < 0))


def monic_pos(u):
    lc = nth(u, degree(u))
    if sgn(lc) < 0:
        lc = neg(lc)
    return divexact(u, lc)


def divrem(u, v):
    dv = degree(v)
    lc = nth(v, dv)
    quo = pair(0)
    while not zero(u) and degree(u) >= dv:
        du = degree(u)
        coef = divexact(nth(u, du), lc)
        term = mul(coef, (T ** (du - dv), Poly([])))
        quo = add(quo, term)
        u = sub(u, mul(term, v))
    return quo, u


def sturm(u):
    seq = [monic_pos(u), monic_pos(deriv(u))]
    while degree(seq[-1]) > 0:
        rem = divrem(seq[-2], seq[-1])[1]
        if zero(rem):
            break
        seq.append(monic_pos(neg(rem)))
    signs = [sgn(nth(v, degree(v))) for v in seq]
    minus = [s * (-1) ** degree(v) for s, v in zip(signs, seq)]

    def count(v):
        return sum(a != b for a, b in zip(v, v[1:]))

    return count(minus) - count(signs), [degree(v) for v in seq], minus, signs


def initial(ell, k, a):
    m, qp, _ = residual(ell, k, 0, a, full_check=True)
    qp = tuple(v((T + 1) / ell) for v in qp)
    h = degree(qp)
    ca = divexact(pair(1), add(a, pair(1)))
    DD = add(pair(1), mul(ca, (T * T - 2 * T, Poly([]))))
    num = pair(1)
    out = mul(nth(qp, 0), power(DD, h))
    for j in range(1, h + 1):
        num = mul(
            (T, Poly([])), sub(mul(deriv(num), DD), scale(mul(num, deriv(DD)), j))
        )
        out = add(out, mul(nth(qp, j), mul(num, power(DD, h - j))))
    # The numerator must not acquire cancelled pole factors.
    aa, bb = out, DD
    while not zero(bb):
        aa, bb = bb, divrem(aa, bb)[1]
    assert degree(aa) == 0
    return out


def main():
    global D
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sturm-only",
        action="store_true",
        help="Run only the three exact residual obstructions.",
    )
    parser.add_argument(
        "--maximum-k",
        type=int,
        default=20,
        help="Finite verification limit; no all-degree inference is made.",
    )
    args = parser.parse_args()
    if args.maximum_k < 0:
        parser.error("--maximum-k must be nonnegative")
    families = [(8, 2, 4, -2, 3), (10, 5, 2, Q(-2, 5), 4), (12, 3, 8, -4, 5)]
    for ell, disc, qa, qb, k in families:
        D = disc
        a = sub(pair(qa, qb), pair(1))
        numerator = initial(ell, k, a)
        real, degrees, minus, plus = sturm(numerator)
        assert degree(numerator) == 2 * (ell - 4)
        assert real == 0 and degrees[-1] == 0
        variation = lambda signs: sum(x != y for x, y in zip(signs, signs[1:]))
        print(
            f"PASS ell={ell}, k={k}, r=0: full differential identity; uncancelled numerator "
            f"degree {degree(numerator)}; V(-infinity)={variation(minus)}, "
            f"V(+infinity)={variation(plus)}; no real zeros.",
            flush=True,
        )
    if args.sturm_only:
        return
    total_cases = total_roots = 0
    for ell, disc, qa, qb, _ in families:
        D = disc
        q = pair(qa, qb)
        a = sub(q, pair(1))
        cases = roots = 0
        for k in range(args.maximum_k + 1):
            for r in range(ell):
                n = ell + 2 * ell * k + 2 * r
                d = 2 * k + 2
                w = extremal(ell, a, k, r)
                p = zeta(n, d, w, q)
                assert p[0](1) == 1 and p[1](1) == 0
                reciprocal = divexact(p, sub(mul(q, (T * T, Poly([]))), pair(1)))
                wanted, found = circle(reciprocal, q)
                assert wanted == found, (ell, k, r, wanted, found)
                cases += 1
                roots += 2 * wanted + 2
            if k % 5 == 0:
                print(
                    f"Certified ell={ell} through k={k}: {cases} extremals, {roots} circle zeros.",
                    flush=True,
                )
        assert cases == ell * (args.maximum_k + 1)
        assert roots == ell * (args.maximum_k + 1) * (
            2 * ell - 3 + (ell - 2) * args.maximum_k
        )
        print(
            f"PASS ell={ell}: {cases} extremals, {roots} circle zeros; maximum degree {n}.",
            flush=True,
        )
        total_cases += cases
        total_roots += roots
    print(
        f"PASS: {total_cases} finite extremals, {total_roots} circle zeros. "
        "The three all-degree RH assertions remain open.",
        flush=True,
    )


if __name__ == "__main__":
    main()
