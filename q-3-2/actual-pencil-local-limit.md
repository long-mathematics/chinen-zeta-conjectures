# The quartic local limit for every actual extremal pencil

Research date: December 6, 2026 (America/New_York).

**Status.** This note proves the previously unchecked coefficient hypotheses
needed to apply the quartic local limit to the actual extremal zeta
polynomials, in all eight degree/sign families. It gives a new theorem in
unbounded degree, but it is local. Neither of the two complete `q=3/2` RH
assertions follows from it. The auxiliary support and mixed-residue
conditions remain open.

## 1. Statement

Write

```math
n=24k+6\nu+12\epsilon,\qquad
0\le\nu\le3,\quad\epsilon\in\{0,1\},\quad
m=3k-4,\qquad k\ge2.
```

Let `P(T)` be the corresponding normalized extremal zeta polynomial. Put

```math
q=\frac32,\qquad
\alpha=e^{5\pi i/12},\quad\beta=e^{-\pi i/12},\quad
\eta=e^{\pi i/4},\qquad
X=\eta\frac{1-\beta\sqrt q\,T}{1-\alpha\sqrt q\,T}.
\tag{1}
```

This Möbius transformation sends the critical circle to the real
projective line. The point `X=0` corresponds to

```math
T_0=\sqrt{\frac23}\,e^{\pi i/12}.
```

Define

```math
f(t)=\sum_{j\ge0}\frac{t^j}{j!\,\Gamma(3/4-j/4)},\qquad
h=7-4\sqrt3,\quad\lambda=h^2,\quad c=1+\lambda.
```

**Theorem.** For each fixed `nu, epsilon`, the actual transformed pencil,
after the explicit scalar normalization in Section 3, converges locally
uniformly under `X=t/(8m^(3/4))` to

$$
\boxed{\quad
c^{-(\nu+1)/4}f^{(\nu)}(c^{-1/4}t).
\quad}
\tag{2}
$$

For every `R>0` such that (2) has no zero on `|t|=R`, all sufficiently
large actual indices have exactly as many zeta zeros in `|t|<R` as (2)
has there. Every one of those zeta zeros is simple and lies on the
critical circle.

There are also radii `R_m` tending to infinity, with
`R_m=o(m^(3/4))`, such that, for all sufficiently large actual indices,
every zeta zero in

$$
|X|<\frac{R_m}{8m^{3/4}}
\tag{3}
$$

is simple and lies on the critical circle, and the number of such zeros
tends to infinity. The radii and thresholds can be chosen simultaneously
for the eight families. They are existential: this proof gives no
effective threshold, prescribed growth rate, or control outside (3).

The function `f` and all its derivatives have only simple real zeros and
have infinitely many zeros. These facts were proved in
[the quartic local model](structure.tex); Section 4 recalls precisely how
they are used. The new point here is the uniform control of the actual
varying extremal scalar and residual polynomial.

## 2. A uniform lower bound for the actual scalar

Use the notation of [the endpoint theorem](endpoint-signs.md):

$$
M=m+3=3k-1,\qquad L=n-8,
$$

$$
R_{k,\nu,\epsilon}
=\frac{\binom L{M-3}}{\binom LM}
=\frac{M(M-1)(M-2)}
 {(7M+6\nu+12\epsilon+1)(7M+6\nu+12\epsilon+2)
  (7M+6\nu+12\epsilon+3)}.
\tag{4}
$$

The pencil parameter is `mu=gamma R`. In particular,

$$
0<R<\frac1{343}.
\tag{5}
$$

The exact formula already proved in the endpoint theorem is

$$
\mu=U+V\tau,\qquad V>0,\quad\tau>0,
$$

where, with `d=3k+3`,

```math
\begin{aligned}
V&=\frac{(d+1)(d+2)(d+3)}{(n-d)(n-d-1)(n-d-2)},\\[0pt]
b_1&=-\frac{21}{8}k-\frac{101}{8}
       +\frac52\nu-11\epsilon,\\[0pt]
U&=\frac78+
R\left(\frac78(d-7)-\frac52(\nu+4)+11\epsilon\right)+Vb_1.
\end{aligned}
\tag{6}
```

For all eight choices and every `k>=2`,

$$
U>\frac25.
\tag{7}
$$

Here is an exact finite algebraic certificate for this uniform inequality.
Set `z=k-2`. Write `U-2/5=N(z)/D(z)` with the numerator and denominator
coefficient vectors below in descending powers `z^4,...,1`. Direct
substitution in (6) gives these equalities. Every listed coefficient is
positive, so (7) holds for every real `z>=0`.

| `(nu,epsilon)` | Coefficients of `N` | Coefficients of `D` |
|---|---|---|
| `(0,0)` | `37422, 241380, 528510, 407520, 38298` | `108045, 771750, 2066575, 2458750, 1096680` |
| `(0,1)` | `37422, 326916, 1024878, 1331244, 570975` | `108045, 1018710, 3601255, 5657190, 3332000` |
| `(1,0)` | `37422, 301428, 877062, 1074688, 453960` | `108045, 895230, 2780995, 3838730, 1986600` |
| `(1,1)` | `37422, 386964, 1470198, 2424796, 1457755` | `108045, 1142190, 4527355, 7974610, 5266800` |
| `(2,0)` | `37422, 361476, 1279038, 1965884, 1106975` | `108045, 1018710, 3601255, 5657190, 3332000` |
| `(2,1)` | `37422, 447012, 1968942, 3799832, 2717320` | `108045, 1265670, 5559295, 10851470, 7942200` |
| `(3,0)` | `37422, 421524, 1734438, 3109836, 2060955` | `108045, 1142190, 4527355, 7974610, 5266800` |
| `(3,1)` | `37422, 507060, 2521110, 5485080, 4429698` | `108045, 1389150, 6697075, 14348250, 11526680` |

Combining (5)--(7), rather than relying on a positive value at each
individual index, proves the genuinely uniform bounds

$$
\boxed{\quad
\mu>\frac25,\qquad
\gamma=\frac\mu R>\frac{686}{5},\qquad
0<\frac1\gamma<\frac5{686}.
\quad}
\tag{8}
$$

No convergence assertion for `gamma` is required.

## 3. Normalizing the actual residual polynomial

The exact face identities and full beta/Cayley transform are proved and
audited in [the all-family count](all-family-circle-count.md). They give,
up to a nonzero scalar, the period

```math
S_m(X)=\int_1^i
\frac{u^\nu(1-u^4)^m(1-\lambda u^4)^m
             Q_m(u^4)}
     {(1-\bar\eta Xu)^{8m+2+\ell}}\,du,
\qquad \ell=24+6\nu+12\epsilon,
\tag{9}
```

where the path is `1 -> 0 -> i` and the residual has been normalized to
have constant term one:

```math
\begin{aligned}
Q_m(v)={}&(1+hv)^\nu
\bigl((1-hv)(1+34hv+\lambda v^2)\bigr)^\epsilon\\[0pt]
&\times\left\{
(1-v)^3(1-\lambda v)^3+
\frac{v(1+hv)^4}{(1+h)^4\gamma c_3}
\right\},\\[0pt]
c_3={}&-\frac1{192\sqrt3(1-\lambda)^3}.
\end{aligned}
\tag{10}
```

More explicitly, the unnormalized residual in equation (6) of the
all-family count is

```math
(1-\lambda v)^m\,
\frac{\gamma c_3}{(1+h)^\nu}
\left(\frac1{(1-h)(1+34h+\lambda)}\right)^\epsilon Q_m(v).
\tag{11}
```

Thus the normalization is always legitimate by (8), and does not change
any zero. The degree of `Q_m` is at most `6+nu+3epsilon`, independent of
`m`. Its only varying coefficient parameter is `1/gamma`, which is
bounded by (8). All coefficients are therefore uniformly bounded, and

$$
Q_m(0)=1.
\tag{12}
$$

In particular, for every fixed `r`,

$$
Q_m(r^4/m)\longrightarrow1,
\tag{13}
$$

uniformly on bounded `r`-sets. There is also a constant `C`, independent
of `m` and of the eight families, such that

$$
|Q_m(v)|\le C\qquad(0\le v\le1).
\tag{14}
$$

This establishes the coefficient hypotheses left explicitly open in the
earlier local-model note.

## 4. The local limit and actual zeta zeros

Substitute `u=m^(-1/4)v` and `X=t/(8m^(3/4))` in (9). On each radial
segment, `v=r` or `v=ir`, with `0<=r<=m^(1/4)`. For `|t|<=R` and all
sufficiently large `m`, the absolute value of the scaled integrand is
bounded by

```math
C r^\nu\exp\{-c r^4+3Rr\}.
\tag{15}
```

Indeed, `(1-r^4/m)^m(1-lambda r^4/m)^m<=exp(-c r^4)`;
the logarithm bound `-log|1-z|<=2|z|` controls the denominator; and (14)
controls the residual. The fixed exponent shift `ell` only changes the
threshold on `m`. The majorant is integrable. Equations (13)--(15) and
dominated convergence, uniformly on compact complex `t`-sets, yield

```math
\frac{2m^{(\nu+1)/4}}{\pi i\eta^{\nu+1}}
S_m\!\left(\frac{t}{8m^{3/4}}\right)
\longrightarrow
c^{-(\nu+1)/4}f^{(\nu)}(c^{-1/4}t).
\tag{16}
```

The constant follows by differentiating the radial-contour identity

```math
\int_{\infty}^{i\infty}e^{-v^4+\bar\eta tv}\,dv
=\frac{\pi i\eta}{2}f(t).
```

The finite transforms preserve conjugation after this fixed phase is
removed. To see this directly, expand their denominator at `X=0`.
Each coefficient is a real radial integral times

$$
\bar\eta^j(i^{j+\nu+1}-1)
=2i\eta^{\nu+1}\sin((j+\nu+1)\pi/4).
\tag{17}
$$

The local-model theorem proves that `f` and its derivatives are real
Laguerre--Pólya functions with only simple real zeros. They have
infinitely many zeros: they have order `4/3`, whereas a finite-zero
Laguerre--Pólya function of order less than two has order at most one.
For a fixed disk whose boundary avoids the limiting zeros, enclose each
limiting zero in a disjoint small disk centered on the real line.
Rouché's theorem and (16) give exactly one zero, counted with multiplicity,
in each such disk, and no others in the original disk. Equation (17)
forces the unique zero in each small disk to be real. Multiplicity one
also proves simplicity.

For completeness, these are zeros of the actual zeta polynomial, not
just of an auxiliary transform. Equation (9) of the all-family count
identifies the cleared numerator of `S_m` with the Möbius transform of

$$
E(T)P(T),\qquad
E(T)=(3T^2-6T+4)(3T^2-3T+1).
$$

The only poles of `S_m` are the two fixed nonreal zeros of
`X^2-sqrt(2)X+1`, outside every fixed scaled disk for large `m`.
Every zero of `E` is off the critical circle, so none of the real zeros
just established comes from `E`. The Möbius map has nonzero derivative
near `X=0`, so it preserves their multiplicities. This proves the fixed
disk assertion for `P` itself, for both signs and every residue class.

Finally choose radii `r_j` tending to infinity whose boundaries avoid the
zeros of all four limits, with each disk containing at least `j` zeros of
each limit. Choose increasing actual-index thresholds `N_j` for all eight
fixed-disk conclusions, and enlarge them to ensure
`r_j/N_j^(3/4)<=1/j`. On `N_j<=m<N_(j+1)` set `R_m=r_j`. This proves
(3), including its simultaneous version and the unbounded zero count.

## 5. Verification and remaining scope

[verify_actual_pencil_local_limit.py](verify_actual_pencil_local_limit.py)
checks all eight identities in the coefficient table, positivity of every
coefficient, the exact normalization (11), the fixed residual degrees and
constant terms, and the conjugation phases. Its checks are exact algebra,
not numerical sampling of large degrees. Run from the repository root:

    uv run --with sympy==1.14.0 python q-3-2/verify_actual_pencil_local_limit.py

The completed run is archived in
[actual-pencil-local-limit-verification.txt](actual-pencil-local-limit-verification.txt).

The convergence, simplicity, and growing-window arguments are proved
above, using the earlier local-model theorem. The result closes a real
gap in applying that theorem to the actual families. It supplies no
bound on the number of exceptional zeros outside the shrinking
neighborhood, and does not close either global RH assertion.
