# All-degree RH for the negative `q=4/3` extremals (C24)

Research date: December 6, 2026 (America/New_York).

## Theorem and scope

Put

```math
q=\frac43,\qquad G=x^2+\frac{y^2}{3},\qquad
A=xy(x^2-y^2)(x^2-y^2/9),
```

```math
F_6=x^6-5x^4y^2+\frac53x^2y^4-\frac1{27}y^6.
```

**Theorem.** Every normalized extremal in

```math
F_6\mathbb R[G,A^2],\qquad n=6+12k+2r,
\qquad k\ge0,\quad 0\le r\le5,
```

satisfies the Riemann hypothesis: every zero of its zeta polynomial has
modulus `sqrt(3)/2`. The same assertion holds if the module is written over
`C`, since the unique normalized extremal has real coefficients.

This resolves C24, the negative-sign `q=4/3` observation in Chinen's RIMS
Kokyuroku 2148 report, §5, internal p. 9. The [primary report](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf)
defines the sign on its preceding page. This theorem concerns the
anti-invariant module. The positive invariant theorem in the already
submitted paper is a separate result, and that submitted source is unchanged.
No `q=3/2` assertion is used or treated here.

The earlier [small-parameter reduction](small-parameter-rh-attempts.md)
proves the sharp first weight `d=2k+2`, uniqueness, `A_d<0`, and at most
two off-circle zeta zeros for `k>=2`. The new step is an endpoint-derivative
beta identity. It permits an analytic proof for every `k>=160`; exact
finite certificates cover `k<160`.

## 1. The reduction and the two signs that suffice

Assume `k>=2` and put

```math
m=2k-3,\qquad L=n-6=12k+2r,\qquad
N=L-2m=8k+2r+6.
```

Let `P(T)` be the zeta polynomial and `z=sqrt(q)T`. Define

```math
U_1(z)=1+\frac7{2\sqrt3}z+z^2,\quad
U_2(z)=1+\frac4{\sqrt3}z+z^2,\quad
V(z)=1+\sqrt3z+z^2,
```

```math
C(z)=F_6(1+z/\sqrt q,z/\sqrt q),\qquad
E(z)=1-\frac4{\sqrt3}z+z^2.
```

The exact differential identity from the earlier reduction is

```math
p(\partial_x,\partial_y)W
=A^mF_6G^r(\alpha G^6+\beta A^2),\qquad
p(X,Y)=XY(X^2-Y^2)(X^2-9Y^2),
```

where

```math
\alpha=9(n-d)(d)_5 A_d<0,\qquad
\lambda=-\frac{\beta}{48\alpha}.
```

Here `(d)_5` is a falling factorial. Consequently, for

```math
\mathcal F(z)=(U_1(z)U_2(z))^mV(z)^rC(z)
 \{V(z)^6-36\lambda z^2(U_1(z)U_2(z))^2\},
```

```math
R(z)=\sum_{j=0}^N
\frac{[z^j]\mathcal F(z)}{\binom L{m+j}}z^j,
\tag{1}
```

we have `R(z)=c E(z)P(z/sqrt(q))` with a **negative** real scalar `c`.
Indeed, `R(0)>0`, `E(0)=1`, and `P(0)<0`.

The earlier proof shows that `R` has at most four off-circle zeros;
`E` supplies the two prescribed positive reciprocal zeros
`1/sqrt(3),sqrt(3)`. Thus `P` has at most two off-circle zeros. Its
negative functional equation forces zeros at `z=1,-1`; any remaining
nonreal off-circle zero would require a quartet. The only possible failure
is therefore one real reciprocal pair.

Since `E(1)<0<E(-1)` and `c<0`, the sufficient inequalities are simply

```math
R'(1)>0,\qquad R'(-1)>0. \tag{2}
```

They imply `dP(z/sqrt(q))/dz>0` at `z=1` and `<0` at `z=-1`.
In particular both forced zeros are simple, and the reciprocal polynomial
`P(z/sqrt(q))/(z^2-1)` is positive at both endpoints. Its leading coefficient
is positive: the negative functional equation makes the leading coefficient
of `P(z/sqrt(q))` equal to `-P(0)>0`, and division by `z^2-1` preserves it. A positive real
reciprocal pair would give a negative value at `1`, and a negative real
reciprocal pair would give a negative value at `-1`. All other conjugate
circle factors give positive endpoint values. This proves RH from (2).
No assertion that all the other zeros are simple is needed.

## 2. The endpoint-derivative identity

For `0<=t<=1` put `u=t(1-t)` and, with the signs matching throughout, define

```math
b_\pm(u)=u\left(1-\left(2\mp\frac7{2\sqrt3}\right)u\right)
             \left(1-\left(2\mp\frac4{\sqrt3}\right)u\right),
```

```math
v_\pm(u)=1-(2\mp\sqrt3)u,
```

```math
c_\pm(u)=1+(-4\pm3\sqrt3)u+
              \left(\frac{21}{2}\mp6\sqrt3\right)u^2.
\tag{3}
```

Then

```math
\frac{\varepsilon R'(\varepsilon)}{L+1}
=-\frac{L+2}{2}I_\varepsilon,
\qquad \varepsilon\in\{1,-1\}, \tag{4}
```

where

```math
I_\pm=\int_0^1(1-4u)c_\pm(u)b_\pm(u)^m v_\pm(u)^r
 \{v_\pm(u)^6-36\lambda b_\pm(u)^2\}\,dt.
\tag{5}
```

In particular, (2) follows from `I_+<0<I_-`.

Here is a derivation that also fixes the signs in (4). Let `mathcal F_h(a,b)`
be the homogeneous degree-`N` version of `mathcal F`. The beta identity is

```math
\frac{R(z)}{L+1}=\int_0^1u^m\mathcal F_h(1-t,zt)\,dt.
```

At `z=epsilon` set `h(t)=mathcal F_h(1-t,epsilon t)`.
The homogeneous harmonic factor satisfies the exact polynomial identity

```math
F_6(1-t+\varepsilon t/\sqrt q,\varepsilon t/\sqrt q)
=(1-2t)c_\varepsilon(u). \tag{6}
```

All remaining homogeneous factors depend only on `u`. Thus `h(1-t)=-h(t)`
and `R(epsilon)=0`. Euler's identity for a homogeneous polynomial gives

```math
\left.z\partial_z\mathcal F_h(1-t,zt)\right|_{z=\varepsilon}
=t(1-t)h'(t)+Nt h(t).
```

Integration by parts, with the vanishing boundary term `u^(m+1)h(t)`, now gives

```math
\frac{\varepsilon R'(\varepsilon)}{L+1}
=\int_0^1\{(L+2)t-(m+1)\}u^m h(t)\,dt
=(L+2)\int_0^1t u^m h(t)\,dt.
```

Replace `t` by `(1-(1-2t))/2` in the last integral. Its first term vanishes
by antisymmetry. The remaining factor is `-(1-2t)^2/2=-(1-4u)/2` after
using (6). Homogenizing the two `U` factors, `V`, and the residual bracket
gives exactly (4)–(5). The derivative signs have therefore been derived
rather than inferred from the positive-sector endpoint values.

## 3. A uniform bound for the residual coefficient

We prove

```math
\frac12<\lambda<\frac65\qquad(k\ge20,\ 0\le r\le5). \tag{7}
```

Write, in this section only, `G(t)=1+t/3` and `B(t)=(1-t)(1-t/9)`. Put

```math
C_0(t)=G(t)^{5-r}B(t)^{-2k-3},\qquad
F_0(t)=G(t)^6 B(t)^{-2},\qquad
Q_{k,r}=\frac{[t^{k+2}]C_0(t)F_0(t)}{[t^{k+1}]C_0(t)}.
```

The exact residual formula in the earlier note is

```math
\lambda=\frac{\mathcal N}{432\mathfrak d}
 -\frac{\mathcal A}{48\mathfrak d}Q_{k,r}, \tag{8}
```

where

```math
\mathfrak d=(k-1)(2k-1)(5k+r+2),\qquad
\mathcal A=(k+2)(2k+3)(5k+r+1),
```

```math
\mathcal N=4320k^3+1728k^2r+6048k^2+270kr^2+1458kr+3798k
 +20r^3+75r^2+619r+564.
```

For completeness, `0<Q_(k,r)<20` follows from positive coefficient ratios.
Let `a_0=2k+3` and `c_j=[t^j]C_0`. Convolution with `(1-t)^(-a_0)` gives

```math
\frac{c_{j-1}}{c_j}\le\frac{j}{a_0+j-1},\qquad
\frac{c_{k+2-j}}{c_{k+2}}\le\rho^j,\quad
\rho=\frac{k+2}{3k+4}<\frac7{20}\quad(k\ge20).
```

For `h_j=[t^j](1-t)^(-a_0)(1-t/9)^(-a_0)`, complete homogeneous symmetric
polynomials give `(j+1)h_(j+1)<=(j+10a_0/9)h_j`. Convolve with the
nonnegative coefficients of `G^(5-r)`, whose degree is at most five. Since
this forward-ratio bound decreases with `j`,

```math
\frac{c_{k+2}}{c_{k+1}}
\le\frac{29k-6}{9(k-3)}<4\qquad(k\ge20).
```

Consequently `Q_(k,r)<=4 F_0(7/20)<20`.

It remains to check
`mathcal N-180 mathcal A-216 mathfrak d>0` and
`2592 mathfrak d-5 mathcal N>0`. Put `x=k-20`. Their coefficient lists in
ascending powers `1,x,x^2,x^3` are respectively:

| `r` | First polynomial | Second polynomial |
|---:|---|---|
| 0 | `(3531732,499914,23364,360)` | `(10629924,2812338,200448,4320)` |
| 1 | `(3927870,538470,24300,360)` | `(8918226,2657682,196992,4320)` |
| 2 | `(4335078,577566,25236,360)` | `(7151178,2500326,193536,4320)` |
| 3 | `(4753476,617202,26172,360)` | `(5328180,2340270,190080,4320)` |
| 4 | `(5183184,657378,27108,360)` | `(3448632,2177514,186624,4320)` |
| 5 | `(5624322,698094,28044,360)` | `(1511934,2012058,183168,4320)` |

Every entry is positive. Formula (8), `mathfrak d>0`, `mathcal A>0`, and
`0<Q_(k,r)<20` prove (7).

## 4. The analytic tail: every `k>=160`

We now have `m=2k-3>=317`. The following estimates are all strict, and all
numerical comparisons are certified over the rationals in the accompanying
verifier. The bounds for `b_±`, `v_±` and the residual bracket are the same
ones used in the positive-sector proof, [paper/main.tex](../../paper/main.tex),
section “Endpoint signs in the infinite tail”; the additional factor in
(5) is controlled explicitly below.

### 4.1 The positive endpoint

The coefficients of `c_+` after the constant term are positive. On
`0<=u<=1/4`,

```math
1\le c_+(u)\le c_+(1/4)
=\frac{21}{32}+\frac{3\sqrt3}{8}<\frac43.
```

The rational bounds

```math
\frac1{50}<\frac7{2\sqrt3}-2<\frac{21}{1000},\qquad
\frac3{10}<\frac4{\sqrt3}-2<\frac{31}{100}
```

imply

```math
\begin{aligned}
u\le23/100&\Longrightarrow b_+(u)<1/4,\\[0pt]
u\ge23/100&\Longrightarrow18b_+(u)^2>1,\\[0pt]
u\ge6/25&\Longrightarrow b_+(u)>129/500,
\quad18b_+(u)^2-1>1/10.
\end{aligned}
```

Here `b_+` is increasing. Since `lambda>1/2`, the bracket in (5) is
negative on `u>=23/100` and less than `-1/10` on `u>=6/25`. Also
`v_+^r>(9/10)^5>1/2`. The central interval has the exact weighted length

```math
\int_{t(1-t)\ge6/25}(1-4t(1-t))\,dt
=\int_{2/5}^{3/5}(1-2t)^2\,dt=\frac1{375}.
```

Bounding the possible positive contribution on the full unit interval,

```math
I_+<\frac43\left(\frac14\right)^m
-\frac1{7500}\left(\frac{129}{500}\right)^m<0, \tag{9}
```

because `(125/129)^317<1/10000`. The same inequality holds for every
larger `m`.

### 4.2 The negative endpoint

On `0<=u<=1/10`, `c_-` is decreasing and positive:

```math
c_-(1/10)=\frac{141}{200}-\frac{6\sqrt3}{25}>0.
```

On the smaller interval `3/40<=u<=9/100`,

```math
c_-(u)\ge c_-(9/100)
=\frac{14501}{20000}-\frac{1107\sqrt3}{5000}>\frac13,
\qquad1-4u\ge\frac{16}{25}. \tag{10}
```

Furthermore `|c_-(u)|<=1` throughout `0<=u<=1/4`. Indeed, its maximum
on that interval is `c_-(0)=1`; its value at the other endpoint is
`21/32-3sqrt(3)/8` in `(0,1)`. The minimum of the quadratic on the whole
real line is exactly `-1/(42+24sqrt(3))`, which exceeds `-1`.

For clarity, the needed estimates for the remaining factors are recorded
explicitly. Put

```math
A_1=2+\frac7{2\sqrt3},\quad A_2=2+\frac4{\sqrt3},
\quad C_1=2+\sqrt3.
```

Then

```math
\frac{201}{50}<A_1<\frac{403}{100},\qquad
\frac{4309}{1000}<A_2<\frac{431}{100},\qquad
\frac{37}{10}<C_1<\frac{15}{4}.
```

For `u<=1/10`,

```math
b_-(u)\le u(1-4u)^2,\qquad v_-(u)\ge1-15u/4.
```

The polynomial

```math
f(u)=(1-15u/4)^3-\frac{20}{3}u(1-4u)^2
```

is positive there. Its value, first derivative, and second derivative at
`1/10` are `53/12800`, `-4601/1280`, and `18317/192`; its second derivative
is decreasing. Thus `f''>0`, `f'<0`, and `f>0` on the interval.
Since `(20/3)^2>216/5>36lambda`, the bracket in (5) is positive there.

On `3/40<=u<=9/100` the following lower bounds hold:

```math
b_-(u)>351/10000,\quad
v_-(u)^r\ge(53/80)^5>1/8,\quad
v_-(u)^6-36\lambda b_-(u)^2>1/40.
```

The first follows from the concavity of
`u(1-403u/100)(1-431u/100)` and its endpoint values. For the bracket use
`b_-(u)<=1/27` and
`(53/80)^6-(216/5)/27^2>1/40`. This interval has total `t`-length
`sqrt(7/10)-4/5>3/100`. Combining these inequalities with (10), its
positive contribution to `I_-` exceeds

```math
\frac1{60000}\left(\frac{351}{10000}\right)^m.
```

For `u>=1/10` we have

```math
|b_-(u)|<341/10000,\qquad
\left|v_-^r(v_-^6-36\lambda b_-^2)\right|<1/8.
```

Before `u=1/A_2`, bound `b_-` by
`g(u)=u(1-201u/50)(1-4309u/1000)`. Its derivative is a convex quadratic,
negative at both endpoints `1/10` and `1000/4309`, so `g` decreases there;
`g(1/10)=0.03403218<341/10000`. After `1/A_2` each of the two linear
factors in `b_-` has absolute value less than `1/10`, hence
`|b_-|<1/400`. Also `0<v_-<63/100`, and
`(63/100)^6+(216/5)(341/10000)^2<1/8`.

These absolute estimates cover both signs of `b_-` and `c_-`. Using
`|(1-4u)c_-|<=1` gives

```math
I_->\frac1{60000}\left(\frac{351}{10000}\right)^m
-\frac18\left(\frac{341}{10000}\right)^m>0, \tag{11}
```

because `(341/351)^317<1/7500`. Equations (4), (9), and (11) prove the
required derivative signs, and hence RH, for every `k>=160`.

## 5. The finite completion and verification

The standalone verifier is
[verify_negative_q43_rh.py](verify_negative_q43_rh.py). Run

```sh
uv run --with python-flint==0.9.0 research/further-conjectures/verify_negative_q43_rh.py
```

The computations have three logically distinct roles:

1. All uniform residual and tail inequalities above are checked over `Q`.
   The six polynomial coefficient certificates in §3 are checked as
   polynomial identities, not as a finite range of values of `k`.
2. In 18 cases `k=2,3,4`, `r=0,...,5`, the program independently constructs
   the normalized extremal by triangular cancellation, applies the full
   differential operator, verifies the residual formula (8), and compares
   the full coefficient transform (1) with its zeta polynomial. Zeta
   polynomials are constructed in two independent ways. These are
   consistency checks of the displayed identities.
3. Every case `k<160` is certified. For `k=0,1`, direct rational zeta
   construction and rigorous Arb sign changes certify all 156 zeta zeros
   of the 12 polynomials. For `2<=k<=159`, the proved two-exception bound
   applies. The program computes the exact residual and coefficient
   transform, checks the functional equation and both forced factors, and
   certifies both derivative signs over `Q` in all 948 cases.

For the last computation use the rational coordinate `T=z/sqrt(q)`.
Writing the derivative of `R(sqrt(q)T)` at `T=±sqrt(3)/2` as
`a±b sqrt(3)/2`, both values are positive exactly when

```math
a>0,\qquad a^2>\frac34b^2.
```

The verifier checks these strict rational inequalities. It does not use
floating-point approximations to decide endpoint signs. The 12 small
cases use validated interval arithmetic: after dividing the forced factor
`qT^2-1`, each certified sign change supplies a distinct zero on the open
upper semicircle, and conjugation supplies the lower half. The number of
zeros equals the degree, so the count is exhaustive.

The interval semantics used here are documented in python-flint's
[general concepts](https://python-flint.readthedocs.io/en/stable/general.html)
and [complex DFT interface](https://python-flint.readthedocs.io/en/latest/acb.html).
Arb encloses each exact value with a rigorous error bound; a sign is used
only when the real interval excludes zero. For the underlying arithmetic,
see F. Johansson, *Arb: Efficient Arbitrary-Precision Midpoint-Radius
Interval Arithmetic*, IEEE Trans. Comput. **66** (8) (2017), 1281–1292,
[DOI:10.1109/TC.2017.2690633](https://doi.org/10.1109/TC.2017.2690633),
[author's preprint](https://arxiv.org/abs/1611.02831).

Together the finite certificate and the analytic tail cover every
`k>=0` and every `r=0,...,5`. The complete run is recorded in
[logs/negative-q43-rh.txt](logs/negative-q43-rh.txt).

## Dependencies and limits

The proof depends on the all-degree first-weight and two-exception
results in [small-parameter-rh-attempts.md](small-parameter-rh-attempts.md),
including the corrected central Euler shift `6k+r+1`. The generic
Euler zero-counting lemma is in the submitted paper. The derivation above
supplies the previously missing derivative signs; it does not presume them.

The same endpoint argument does not settle the other four small-parameter
families. The `ell=5` case has a different harmonic degree and endpoint
structure; `ell=8,10,12` may still have nonreal exceptional quartets.
Those separate assertions retain their prior scope unless proved elsewhere.
