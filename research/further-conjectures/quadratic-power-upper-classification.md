# Complete RH classification of quadratic powers for every parameter above one

Research date: December 6, 2026 (America/New_York).

**Status: the entire `q>1` part of C39 is now proved.** The Catalan
endpoint bounds from [the preceding note](quadratic-power-upper-envelope.md)
are the exact RH endpoints, in every degree. The full question about
parameters below one, interval structure there, and widths of the complete
parameter sets remains separate; C39 as grouped in the inventory therefore
remains partially solved.

Let

```math
W_{m,q}=(x^2+(q-1)y^2)^m,
\qquad m\ge2,\quad q>1,
```

and let `P_(m,q)` be its zeta polynomial. Write

```math
C_j=\frac1{j+1}\binom{2j}{j},\qquad
2t_m\sum_{j=0}^{m-1}C_jt_m^j=1,
\qquad \frac14<t_m<\frac12,
```

```math
\beta_m=\left(\frac1{2t_m}-1\right)^{-2}.
```

The existence and uniqueness of `t_m` are proved in the preceding note.

## 1. The complete upper-side theorem

**Theorem 1.** For every integer `m>=2` and every real `q>1`,

```math
\boxed{\quad
W_{m,q}\text{ satisfies RH}
\quad\Longleftrightarrow\quad
P_{m,q}(q^{-1/2})\ge0
\quad\Longleftrightarrow\quad
1<q\le\beta_m.
\quad} \tag{1}
```

For every `q>1`, the polynomial has at least `2m-4` zeros on its critical
circle, counted with multiplicity. If `q>beta_m`, its only off-circle
zeros are two simple positive real roots, one on each side of `q^(-1/2)`.
In fact they both belong to `(1/q,1)`.

The exact upper endpoints satisfy

```math
\beta_2=4+2\sqrt3,\qquad
\beta_{m+1}<\beta_m,\qquad \beta_m\longrightarrow1.
```

Thus the admissible parameter intervals above one are strictly nested.
Equivalently, for every fixed `q>1`, the affirmative degrees `m>=2` form
an initial finite interval, possibly empty. No finite root computation
is needed for this theorem.

The new ingredient is an order-two invariant differential operator that
cancels both poles in the zeta identity. It expresses the zeta polynomial
as a circle-preserving coefficient transform applied to a product with
only one exceptional quadratic factor.

## 2. The exact coefficient transform

Put

```math
a=q-1,\qquad s=\sqrt q,\qquad c=s^{-1},\qquad
G=x^2+ay^2,\qquad N=2m-2.
```

Apply the operator

```math
\mathcal L=\partial_y(a\partial_x-\partial_y)
```

to the defining zeta identity. Its symbol satisfies

```math
L(T,1-T)=-(1-T)(1-qT), \tag{2}
```

and it annihilates `x^(2m)`. Direct differentiation gives

```math
\mathcal LG^m
=-2maG^{m-2}\{G-2(m-1)a y(x-y)\}. \tag{3}
```

The factor `(2m)(2m-1)` from differentiating the power of the linear
form, together with (2), therefore gives

```math
[T^N]P_{m,q}(T)(xT+y(1-T))^N
=\frac{G^{m-2}\{G-2(m-1)a y(x-y)\}}{2m-1}. \tag{4}
```

Set `(x,y)=(1+t,t)`. Then `xT+y(1-T)=t+T`,
`y(x-y)=t`, and `G(1+t,t)=1+2t+qt^2`. Comparing coefficients of `t`
in (4) proves the exact identity

```math
P_{m,q}(T)=\frac1{2m-1}
\sum_{j=0}^{N}
\frac{[t^j](1+2t+qt^2)^{m-2}
       \{1+2[m-(m-1)q]t+qt^2\}}
     {\binom Nj}T^j. \tag{5}
```

In particular, after setting `z=sT`, define

```math
V(z)=1+2cz+z^2,\qquad
B=\frac{2[m-(m-1)q]}{\sqrt q},\qquad
H(z)=1+Bz+z^2.
```

If

```math
\mathcal D_{0,N}\left(\sum_{j=0}^N f_jz^j\right)
=\sum_{j=0}^N j!(N-j)!f_jz^j,
```

then (5) says

```math
\boxed{\quad
P_{m,q}(z/s)=\frac{\mathcal D_{0,N}(V^{m-2}H)(z)}{(2m-1)N!}.
\quad} \tag{6}
```

This derivation applies directly in every degree, including `m=2`.
Its normalization gives `P(0)=1/(2m-1)` and leading coefficient
`q^(m-1)/(2m-1)`, in agreement with the defining identity and functional
equation.

## 3. At most two exceptional zeros

We use the circle-insertion lemma proved in
[kernel-powers.md, Section 2](kernel-powers.md#2-the-circle-preserving-coefficient-multiplier).
For completeness, its needed specialization is stated and justified here.

**Lemma 2.** Suppose `f` is self-inversive of degree `d` with nonzero
constant coefficient. If `D_(0,d) f` has at least `r` unit-circle zeros,
counted with multiplicity, and `|u|=1`, then
`D_(0,d+1)((1+uz)f)` has at least `r+1` such zeros.

Indeed, if `R=D_(0,d)f` and `E=z d/dz`, coefficient comparison gives

```math
\mathcal D_{0,d+1}((1+uz)f)
=(d+1-E)R+uz(1+E)R. \tag{7}
```

Write `z=exp(2it)`, `u=exp(-2i alpha)`, and
`R(exp(2it))=kappa exp(idt)h(t)`, choosing `kappa` so `h` is real.
Up to a nonzero phase, (7) becomes

```math
(d+2)\cos(t-\alpha)h(t)+\sin(t-\alpha)h'(t)
=\frac{\{\sin^{d+2}(t-\alpha)h(t)\}'}{
        \sin^{d+1}(t-\alpha)}.
```

On `(alpha,alpha+pi)`, Rolle's theorem, including the zero boundary
values of the numerator before differentiation, adds one zero to the
interior zero count. Interior multiplicities decrease by one under
differentiation and are restored by the intervening critical points.
An endpoint zero of multiplicity `b` retains multiplicity `b` in the
displayed expression, since its first nonzero coefficient is multiplied
by `d+2+b>0`. The two endpoints represent one circle point. This gives
the claimed count, with multiplicity. Both end coefficients in (7) are
nonzero, so the degree is `d+1`.

Now `q>1` gives `0<c<1`, so both roots of `V` are on the unit circle.
Start with the self-reciprocal quadratic `H`, for which the trivial
lower bound on the circle count is zero. Insert the `2m-4` linear
unit-circle factors of `V^(m-2)` one at a time. Lemma 2 gives at least
`2m-4` circle zeros of (6). Its total degree is `2m-2`, so at most two
zeros are off the circle.

The polynomial in (6) is real and reciprocal. Every nonreal off-circle
zero would require the four distinct zeros
`z, conjugate(z), 1/z, 1/conjugate(z)`. Thus any exceptional zeros must
form one real reciprocal pair, counted with multiplicity.

## 4. The negative endpoint is always strictly positive

The beta-integral identity

```math
\binom Nj^{-1}=(N+1)\int_0^1t^j(1-t)^{N-j}\,dt
```

and `N+1=2m-1` turn (5) into the especially simple formula

```math
\begin{aligned}
P_{m,q}(z/s)=\int_0^1
&\{(1-t)^2+2cz t(1-t)+z^2t^2\}^{m-2}\\[0pt]
&\cdot\{(1-t)^2+Bz t(1-t)+z^2t^2\}\,dt.
\end{aligned} \tag{8}
```

At `z=-1`, put `u=t(1-t)`, so `0<=u<=1/4`. The factors in the
integrand are

```math
1-(2+2c)u>0,\qquad 1-(2+B)u>0. \tag{9}
```

The first is positive because `c<1`. For the second,

```math
B=2c-\frac{2(m-1)(q-1)}{\sqrt q}<2c<2;
```

if `2+B>=0`, its minimum is `(2-B)/4>0`, and if `2+B<0`, its
minimum is one. Therefore

```math
\boxed{P_{m,q}(-q^{-1/2})>0\qquad(q>1).} \tag{10}
```

A negative real reciprocal pair would make the value at `z=-1`
negative: its monic quadratic factor has negative value there, while
every conjugate unit-circle pair has a positive value there. The leading
coefficient of (6) is positive, and (10) rules out a zero at `-1`.
The bound of two exceptional zeros therefore excludes every negative
real off-circle pair.

## 5. The positive endpoint completes the proof

If `P(q^(-1/2))>0`, a positive reciprocal pair is likewise impossible:
its monic quadratic has negative value at `z=1`, whereas all circle
factors give positive values there. The only possible exceptional pair
was real, and the negative pair has already been excluded. Thus strict
positivity implies RH.

The preceding [Catalan theorem](quadratic-power-upper-envelope.md)
proves

```math
P_{m,q}(q^{-1/2})>0\quad(1<q<\beta_m),
```

```math
P_{m,\beta_m}(\beta_m^{-1/2})=0,
\qquad
P_{m,q}(q^{-1/2})<0\quad(q>\beta_m). \tag{11}
```

This proves RH throughout the open interval `(1,beta_m)`. At its upper
boundary, take parameters increasing to `beta_m`. The scaled zeta
polynomials have fixed degree, nonzero fixed constant and leading
coefficients, and coefficients continuous in `q`. All their roots are
on the compact unit circle. Their limiting polynomial consequently has
all its roots there as well. This proves RH at equality; an endpoint
sign alone would not justify that boundary case.

For `q>beta_m`, (11) and `P(0)>0` give a zero in
`(0,q^(-1/2))`. The functional equation gives its positive reciprocal
partner beyond `q^(-1/2)`. The two-exception bound shows that these are
the only off-circle zeros and both are simple. All other zeros are on
the critical circle. Finally `P(1)=1`, as follows from the standard zeta
normalization, and positivity outside this sole positive pair implies
that its outer zero is less than one. Reciprocity places the inner one
above `1/q`.

Together with the endpoint theorem, this proves all of Theorem 1.

## 6. The sharp first-order shrinking rate

The explicit endpoint description also gives a quantitative limit.

**Theorem 3.** Let `A` be the unique positive solution of

```math
\sum_{k=1}^{\infty}\frac{A^k}{k!(2k-1)}=1. \tag{12}
```

Then

```math
\boxed{\quad
m(\beta_m-1)\longrightarrow4A
=3.416130626392787959\ldots.
\quad} \tag{13}
```

If `M(q)` is the largest affirmative degree parameter `m` for a fixed
`q>1` sufficiently close to one, then

```math
(q-1)M(q)\longrightarrow4A\qquad(q\downarrow1). \tag{14}
```

### Proof

Put `c_j=C_j/4^j` and `H_m(t)=2t sum_(j=0)^(m-1) C_j t^j` as in
the preceding endpoint theorem. The Catalan coefficient ratio gives the
exact telescoping identity

```math
c_j=2(j+1)c_j-2(j+2)c_{j+1},\qquad
\sum_{j=m}^{\infty}c_j=2(m+1)c_m. \tag{15}
```

Stirling's formula gives `c_j ~ 1/(sqrt(pi) j^(3/2))`. In particular
the tail in (15), multiplied by `sqrt(m)`, tends to `2/sqrt(pi)`.
For any fixed `a>=0`, set `t=(1+a/m)/4`. Using `sum_(j>=0)c_j=2`,

```math
\begin{aligned}
2\sqrt m\{H_m(t)-1\}
={}&\sqrt m\sum_{j=0}^{m-1}c_j
       \{(1+a/m)^{j+1}-1\}\\[0pt]
&-\sqrt m\sum_{j=m}^{\infty}c_j.
\end{aligned} \tag{16}
```

The first sum converges to the improper Riemann integral

```math
\frac1{\sqrt\pi}\int_0^1
       \frac{e^{ax}-1}{x^{3/2}}\,dx.
```

Here is a bound at the endpoint that justifies that passage. For `a`
in a fixed compact interval and `0<=j<m`,
`(1+a/m)^(j+1)-1 <= C(j+1)/m`, while
`c_j <= C'(j+1)^(-3/2)`. The contribution of `j<delta m` to the first
term of (16) is consequently at most `C'' sqrt(delta)+O(m^(-1/2))`.
On `delta<=j/m<=1`, Stirling's asymptotic and the ordinary Riemann-sum
limit apply uniformly. Letting `delta` decrease to zero proves the
assertion. Thus

```math
2\sqrt m\{H_m((1+a/m)/4)-1\}
\longrightarrow
\frac1{\sqrt\pi}\left\{
\int_0^1\frac{e^{ax}-1}{x^{3/2}}\,dx-2\right\}. \tag{17}
```

The integral is continuous and strictly increasing in `a>=0`, begins
at zero, and tends to infinity. Its unique value equal to two is `A`
from (12), because termwise integration of the positive exponential
series gives

```math
\int_0^1\frac{e^{ax}-1}{x^{3/2}}\,dx
=2\sum_{k=1}^{\infty}\frac{a^k}{k!(2k-1)}.
```

Since `H_m` is strictly increasing, the sign limit (17), applied to any
fixed numbers on either side of `A`, gives

```math
a_m:=m(4t_m-1)\longrightarrow A.
```

The endpoint transformation is exactly

```math
\beta_m=\left(\frac{1+a_m/m}{1-a_m/m}\right)^2,
\qquad
m(\beta_m-1)=\frac{4a_m}{(1-a_m/m)^2}.
```

This proves (13). Strict decrease of the exact endpoints gives
`beta_(M(q))>=q>beta_(M(q)+1)`. As `q` decreases to one, `M(q)` tends
to infinity, and (13) on either side of these inequalities proves (14).

The displayed decimal in (13) is only illustrative. The verifier
certifies rational bounds on `A` from the positive series (12), bounding
the remaining tail by a geometric series. No approximate root is a
premise of either limit theorem.

## 7. Relation to the source question and remaining scope

Chinen and Imamura, SUT Journal of Mathematics **57** (2021), 55--75,
printed p. 73, observe that the RH parameter range becomes smaller as
the degree grows and give six fixed-parameter numerical ranges. They do
not state a formal all-degree interval theorem there. Their fifth- and
sixth-power interval expectations appear on pp. 72 and 74.

Theorem 1 gives a full uniform answer for every `q>1`, beyond those
fixed parameters: there is exactly one transition in each degree, its
algebraic endpoint is explicit, and the entire zero configuration after
failure is controlled. It also supplies all affirmative upper-side
fixed-parameter ranges once the exact Catalan endpoint sign is checked;
individual root-count certificates are no longer needed for them.

For `0<q<1`, the quadratic `V` in (6) has two real reciprocal roots
outside the unit circle. Repeated insertion therefore does not supply
the two-exception bound. The new argument proves no full interval
description below one and no monotonicity of the widths of the complete
parameter sets. The earlier counterexample to universal nestedness,
`q=1/2` failing at `m=2` and succeeding at `m=3`, still applies.

The two divisible-by-three extremal `q=3/2` RH conjectures concern
different families and are not consequences of Theorem 1.

## Verification and references

[verify_quadratic_power_upper_classification.py](verify_quadratic_power_upper_classification.py)
checks (3)--(6) against independent constructions from normalized weights
over the rational function field in `q`, checks the beta-integral
coefficients, verifies representative exact root counts on both sides
of the endpoint, and checks the complete four fixed-parameter cutoffs
using endpoint signs alone. It also checks the Catalan telescoping
identity and exact rational enclosures of the limiting constant.
The uniform proof above, not the finite
checks, supplies the unbounded-degree conclusion.

1. K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
   weight enumerators of genera three and four*, SUT J. Math. **57**
   (2021), 55--75, especially pp. 72--74.
   [Publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf),
   [DOI:10.55937/sut/1622825731](https://doi.org/10.55937/sut/1622825731).
2. This project, [*Chinen's 2006 kernel-power conjecture and the two product families*](kernel-powers.md),
   Section 2, circle-insertion lemma.
3. This project, [*Strictly decreasing endpoint bounds for quadratic powers*](quadratic-power-upper-envelope.md),
   the exact Catalan endpoint theorem and strict monotonicity.
