# The five small-parameter anti-invariant RH observations

Research date: December 5, 2026 (America/New_York).

## Outcome and exact scope

This note establishes a uniform bound on possible exceptional zeros and an
exact, fixed-degree Mellin reduction. The exceptional-zero bound depends on
the ring, but **does not grow with the degree of the extremal enumerator**.
On December 6 the [negative q=4/3 completion](negative-q43-rh.md) closed the
order-six case in all degrees. The other four RH observations remain open.

| `ell` | `q=sec^2(pi/ell)` | Range of the new argument | Maximum number of off-circle zeta zeros, with multiplicity |
|---:|---|---|---:|
| 5 | `6-2 sqrt(5)` | `k>=2` | 2 |
| 6 | `4/3` | `k>=2` in this reduction; all `k>=0` in the completion | 2 from the reduction; **0 in the completed RH theorem** |
| 8 | `4-2 sqrt(2)` | `k>=3` | 4 |
| 10 | `2-2/sqrt(5)` | `k>=4` | 6 |
| 12 | `8-4 sqrt(3)` | `k>=5` | 8 |

Here the degree is `n=ell+2ell*k+2r`, `0<=r<ell`. These are the
MacWilliams-negative sectors. The positive `q=4/3` theorem in the submitted
paper is a different assertion. No assertion at `q=3/2` is treated here.

The observations are explicit in Chinen's RIMS Kokyuroku 2148 flash report,
§5, internal p. 9. The preceding page defines the relevant formal weight
enumerators by `W^(sigma_q)=-W`, so the signs are not inferred from the
phrase “extremal polynomial.” Primary source:
<https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf>.

Kaneko–Yamagishi's 2022 Theorem 1.1 settles RH of the primitive generators.
It does not settle the higher-degree extremals considered here. Its primary
PDF is <https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en>.

## 1. Forms, degrees, and the differential reduction

In fact the argument below works for every integer `ell>=3`. Put

```math
\theta=\frac\pi\ell,\qquad a=\tan^2\theta,\qquad q=1+a,
```

```math
G=x^2+ay^2,\qquad F=\mathrm{Re}(x+i\sqrt a\,y)^\ell,
\qquad A=\frac{\mathrm{Im}(x+i\sqrt a\,y)^\ell}{\ell\sqrt a}.
\tag{1}
```

Thus `F(1,0)=1`, `A=x^(ell-1)y+...`, and

```math
F^2+\ell^2aA^2=G^\ell.
```

Let `W` be the normalized extremal in

```math
F\mathbb R[G,A^2],\qquad
n=\ell+2\ell k+2r,\quad0\le r<\ell.
```

By the all-degree result in `dihedral-bounds.md`, its first positive weight is
`d=2k+2`, its first coefficient `A_d` is negative, and it is unique. Let

```math
h=2\left\lfloor\frac{\ell-1}{2}\right\rfloor+1,
\quad b=\ell-h\in\{0,1\},
\quad m=d-h=2k+2-h,
\quad s=\frac{h-3}{2}.
\tag{2}
```

Assume `m>=1`, equivalently `k>=(h-1)/2`. The integer `m` is odd. Use the
dual harmonic differential symbol

```math
p(X,Y)=A(X,Y/a),\qquad H=p(\partial_x,\partial_y)W,
\qquad L=n-\ell.
\tag{3}
```

The symbol is even under the dual MacWilliams reflection and odd under
`Y -> -Y`. Its largest `Y` exponent is `h`, with a nonzero coefficient of
`X^bY^h`. It annihilates `x^n`, and the coefficient at the lowest possible
`y` power in `H` is

```math
[X^bY^h]p\;(n-d)_b(d)_h A_d\ne0,
```

where the factorials are falling factorials. In particular `y^m` divides
`H`, and its multiplicity there is exactly `m`.

The dihedral covariance transfers this divisibility to all `ell` distinct
lines dividing `A`. Hence `A^m` divides `H`. The quotient is even in `y`
and has negative MacWilliams sign, so it belongs to `F R[G,A^2]`. Counting
degrees now gives the **exact identity**

```math
H=A^m F G^r J(G^\ell,A^2), \tag{4}
```

where `J(U,V)` is a homogeneous real polynomial of degree `s` and the
coefficient of `U^s` is nonzero. That nonzero coefficient is the displayed
lowest-weight coefficient, since all the normalized factors in (4) have
leading coefficient one after removing `y^m`.

This reduces an unbounded-degree extremal problem to `s+1` residual
coefficients: respectively 2, 2, 3, 4, and 5 in the five rows of the table.
It does not assume that those coefficients have a favorable sign.

## 2. A coefficient transform and its fixed extra factor

Set

```math
N=L-2m,
\qquad
\mathcal F(z)=\left.
\frac{H(1+w,w)}{w^m}\right|_{w=z/\sqrt q}.
```

The line `x=y` also divides `A`, so `mathcal F` has degree exactly `N`.
Its constant and leading coefficients are nonzero. Define

```math
R(z)=\sum_{j=0}^N
\frac{[z^j]\mathcal F(z)}{\binom L{m+j}}z^j.
\tag{5}
```

Let `P(T)` be the zeta polynomial of `W`. Then

```math
R(z)\ \propto\ E(z)P(z/\sqrt q),
\qquad
E(z)=\left.
\frac{p(T,1-T)}{T^b(1-T)(1-qT)}\right|_{T=z/\sqrt q}.
\tag{6}
```

All proportionality constants in this note are nonzero and independent of
the polynomial variable. To see (6) directly, apply `p(partial_x,partial_y)`
to the defining zeta coefficient identity and put `(x,y)=(1+w,w)`. The
coefficient of `w^(m+j)` is proportional to

```math
\binom L{m+j}
[T^{b+j}]\frac{p(T,1-T)P(T)}{(1-T)(1-qT)}.
```

The `T^b` factor removes the shift. The degree on the right of (6) equals
`N`, so this is a full polynomial identity, not just a truncation.

### Exact count of the fixed factor's off-circle zeros

The linear factors of `p` are real and distinct. The univariate polynomial
`p(T,1-T)` has degree `h`: for even `ell` its top coefficient vanishes
because `p(1,-1)=0`, whereas for odd `ell` it does not. The removed factors
in (6) are distinct. Consequently

```math
\deg E=h-b-2.
```

All its zeros are real and simple. It has no zero at `z=1`. It has a zero
at `z=-1` exactly when `ell` is odd; this zero is simple. Indeed, the
arguments of `T+i(1-T)/sqrt(a)` at `T=+-q^(-1/2)` show that its `ell`th
power has zero imaginary part at the negative endpoint precisely in the
odd case. These are the only real points of the unit circle. Thus the
number of its off-circle zeros is

```math
e_{\mathrm{off}}=h-b-2-\mathbf1_{\ell\text{ odd}}.
\tag{7}
```

## 3. The Mellin residual and a central factor

Let `eta=exp(i theta)` and `L_+(v)=1+eta v`, `L_-(v)=1+conjugate(eta)v`.
At `(x,y)=(1+v/sqrt(q),v/sqrt(q))`,

```math
G=L_+L_-,\qquad
F=\frac{L_+^\ell+L_-^\ell}{2},\qquad
A=\frac{L_+^\ell-L_-^\ell}{2i\ell\sqrt a}.
```

Use the beta integral for the inverse-binomial coefficient transform (5),
and set `u=L_+/L_-`. The homogeneous numerator becomes, up to a nonzero
constant,

```math
u^r(1-u^\ell)^m\mathcal B(u^\ell), \tag{8}
```

where

```math
\mathcal B(v)=(1+v)
\sum_{j=0}^{s}\gamma_jv^{s-j}(1-v)^{2j},
\qquad \gamma_0\ne0.
\tag{9}
```

The constants `gamma_j` absorb the powers of `-1/(4 ell^2 a)` arising
from `A^2`. The polynomial `mathcal B` is reciprocal of degree at most
`D=2s+1=h-2`, in the sense that its coefficients `rho_j` satisfy
`rho_j=rho_(D-j)`, allowing endpoint coefficients to vanish. Moreover
`mathcal B(1)=2 gamma_0 !=0`.

The Cayley coordinate

```math
x=\frac{\eta-z}{1-\eta z},\qquad
D_\theta(x)=1-2\cos\theta\,x+x^2
```

maps the unit circle to the real projective line. The beta integral is
proportional to

```math
S(x)=\int_1^{e^{2i\theta}}
\frac{u^r(1-u^\ell)^m\mathcal B(u^\ell)}
     {(1-\bar\eta xu)^{L+2}}\,du.
\tag{10}
```

The numerator degree is at most `L`; the only possible finite pole has
zero residue, so the integrand has a rational primitive. We may deform
the contour through zero where convergent and then continue rationally.
The coefficient of `x^j` is proportional to

```math
\sin((j+r+1)\theta)\binom{L+1+j}{j}
\int_0^1 t^{j+r}(1-t^\ell)^m\mathcal B(t^\ell)\,dt.
```

Put `y=(j+r+1)/ell`. The integral is

```math
\frac{m!}{\ell}\frac{M(y)}{(y)_{m+D+1}},
\qquad
M(y)=\sum_{j=0}^{D}\rho_j
 (y)_j(y+m+1+j)_{D-j}.
\tag{11}
```

Here all factorials are rising. Since `rho_j=rho_(D-j)`, direct reversal
of the factors proves

```math
M(-y-m-D)=(-1)^D M(y)=-M(y).
```

Thus `M` has the central factor `2y+m+D`. It has degree exactly `D`,
because its leading coefficient is `mathcal B(1) !=0`. Write

```math
M(y)=(2y+m+D)Q(y),\qquad \deg Q=2s. \tag{12}
```

The central root is real. Crucially, in the Euler variable it gives an
admissible positive shift:

```math
2\frac{\mathcal E+r+1}{\ell}+m+D
\ \propto\ \mathcal E+\ell k+r+1,
\qquad \mathcal E=x\frac d{dx},
\tag{13}
```

because `m+D=2k`. The shift is `ell*k+r+1`, not a generic unconstrained
root of a residual polynomial.

## 4. Uniform exceptional-zero bound

Cancelling the rising-factorial denominator in (11) against the binomial
numerator gives

```math
S(x)\propto
\prod_{h\in I}(\mathcal E+h)
M\!\left(\frac{\mathcal E+r+1}{\ell}\right)s_r(x),
\tag{14}
```

```math
I=\{1,\ldots,L+1\}
\setminus\{r+1+\ell j:0\le j\le m+D\},
```

```math
s_r(x)=\frac{\sin((r+1)\theta)-x\sin(r\theta)}{D_\theta(x)}.
```

The last omitted index is `2ell*k+r+1<=L+1`. Apply `Q` from (12) first.
Its numerator over `D_theta^(2s+1)` has degree at most `4s+1` and real
coefficients, so it has at most `4s` nonreal zeros, counted with
multiplicity. Its two nonreal poles persist because the leading
coefficient of `Q` is nonzero.

Next apply all factors with shifts in `I`, together with the central
shift in (13), in increasing order, retaining repetitions. The Laurent
coefficient of `x^(-j)` in `s_r` is `sin((j-r-1)theta)`. Every omitted
positive index is therefore already zero, and applying a polynomial in
`mathcal E` preserves those zero coefficients. Before a factor
`mathcal E+h` is applied, all earlier Laurent indices have either been
omitted or killed by an earlier factor. Its shift is consequently no
greater than the current decay order. Repeated shifts cause no problem.

We now use the Euler zero-counting lemma proved in the submitted
`paper/main.tex`, Lemma `lem:euler`: if a real rational function has poles
only at the two nonreal roots of a positive quadratic and decays to order
`delta>0` at infinity, then `mathcal E+h`, for `0<h<=delta`, does not
increase its number of finite nonreal zeros. The lemma follows by
Rolle's theorem on the real line, including the decay at infinity;
its boundary case follows by a limit. Its pole-persistence condition is
met here. Hence `S` has at most `4s` finite nonreal zeros.

The projective identity from the beta change of variables is

```math
D_\theta(x)^{L+1-m}S(x)
\propto
(1-\eta x)^N R\!\left(\frac{\eta-x}{1-\eta x}\right).
\tag{15}
```

The two nonreal roots of `D_theta` do not introduce zeros on the right:
this follows from the nonzero constant and leading coefficients of `R`.
The point at infinity corresponds to a point on the unit circle.
Therefore `R` has at most `4s` off-circle zeros. Removing the fixed factor
`E` in (6), whose off-circle zeros are counted exactly by (7), yields

```math
\#\{\text{off-circle zeros of }P\}
\le 4s-e_{\mathrm{off}}
=\begin{cases}
\ell-4,&\ell\text{ even},\\[0pt]
\ell-3,&\ell\text{ odd}.
\end{cases} \tag{16}
```

This proves the table at the start of the note. As consistency checks,
`ell=3` and `ell=4` give zero exceptional zeros in their applicable range,
matching the signed Types IV and I mechanism.

## 5. The `q=4/3` residual is explicitly cubic

Here `ell=6`, `m=2k-3`, `0<=r<=5`, and (4) reads

```math
H=A^mFG^r(\alpha G^6+\beta A^2),\qquad\alpha\ne0.
```

Normalize by `alpha` and put `lambda=-beta/(48 alpha)`. Then

```math
\mathcal B(v)=(1+v)\{v+\lambda(1-v)^2\}.
```

The Mellin numerator in (11) factors exactly as

```math
M(y)=(2y+m+3)
\{y(y+m+3)+\lambda(m+1)(m+2)\}. \tag{17}
```

After centering at `y=-(m+3)/2`, the remaining quadratic is

```math
w^2+\lambda(m+1)(m+2)-\frac{(m+3)^2}{4}.
```

Thus one must not count all three residual roots as arbitrary exceptional
sources. The central factor is a real Euler factor with shift `6k+r+1`
and can be inserted in the ordered preservation argument. The resulting
bound is two possible off-circle zeros of `P`, rather than four.

For a fully explicit algebraic description of `lambda`, set

```math
B(t)=(1-t)(1-t/9),\qquad G(t)=1+t/3,
```

```math
Q_{k,r}=\frac{[t^{k+2}]G(t)^{11-r}B(t)^{-2k-5}}
                  {[t^{k+1}]G(t)^{5-r}B(t)^{-2k-3}}.
```

The denominator is strictly positive. The residue construction of the
extremal gives

```math
\frac{A_{d+2}}{A_d}=Q_{k,r}-7+\frac r3-\frac{20(k+1)}9.
```

Comparison of the next coefficient in (4), using
`p=XY(X^2-Y^2)(X^2-9Y^2)` up to an irrelevant scalar, gives

```math
\lambda=U_{k,r}-V_{k,r}Q_{k,r},
```

```math
V_{k,r}=\frac{(k+2)(2k+3)(5k+r+1)}
 {48(k-1)(2k-1)(5k+r+2)},
```

```math
U_{k,r}=\frac{4320k^3+1728k^2r+6048k^2+270kr^2+1458kr+3798k
 +20r^3+75r^2+619r+564}
 {432(k-1)(2k-1)(5k+r+2)}.
\tag{18}
```

Equations (17)–(18) are exact in every applicable degree. No numerical
root-location hypothesis is used in obtaining them.

## 6. Endpoint conditions and remaining gaps

For `ell=6`, the zeta polynomial in `z=sqrt(q)T` is real and
anti-reciprocal of even degree, with negative constant coefficient.
It has forced zeros at `z=1,-1`. Dividing by `z^2-1` gives a real
reciprocal polynomial with positive leading coefficient. Bound (16)
leaves at most one real reciprocal pair off the circle; a nonreal
off-circle root would require a quartet. Consequently the strict signs

```math
\frac d{dz}P(z/\sqrt q)\bigg|_{z=1}>0,
\qquad
\frac d{dz}P(z/\sqrt q)\bigg|_{z=-1}<0
\tag{19}
```

exclude the remaining pair and prove RH in this range. They are now
established for every degree in [negative-q43-rh.md](negative-q43-rh.md),
using a new derivative beta identity, an analytic tail, and certified
finite completion. The positive-sign `q=4/3` endpoint-value inequalities
alone would not imply the derivative signs in (19).

For `ell=5`, the odd-degree anti-reciprocal zeta polynomial has the
forced zero `z=1`. Bound (16) again leaves at most one real reciprocal
pair. After dividing by `z-1`, sufficient endpoint signs become

```math
\frac d{dz}P(z/\sqrt q)\bigg|_{z=1}>0,
\qquad P(-1/\sqrt q)<0.
```

The first sign is now proved in every degree by
[small-golden-endpoint.md](small-golden-endpoint.md), including its finite
prefix. Thus only a negative real reciprocal pair could fail RH; the
second sign is reduced there to an unproved positive-measure moment
comparison. For `ell=8,10,12`, the
uniform bounds permit several reciprocal pairs and, in particular, may
permit nonreal quartets. Endpoint signs alone would then be insufficient;
one needs a stronger real-root count or an interlacing/positivity argument
for the remaining residual factor.

The [second pass on these three orders](higher-small-parameter-obstruction.md)
gives exact examples attaining the initial residual's full nonreal-zero
bound and certifies RH in every residue class through `k=20`. It identifies
the need for strict zero loss during the later Euler operations; those
finite examples do not settle the required all-degree statement.

All finite initial cases below the table's thresholds are now covered
by the [order-five Sturm certificates](small-golden-endpoint.md) and
[higher-order finite certificates](higher-small-parameter-obstruction.md).
Kaneko–Yamagishi covers the primitive generator `k=r=0`; the additional
low-degree products use these separate certificates. The remaining gaps
are the stated unbounded-degree endpoint or Euler-count arguments.

The achieved result of this note is a rigorous uniform reduction and
exceptional-zero count; the separate order-six note completes C24.
Neither a successful finite computation nor the
sharp first-weight bounds are being substituted for the missing
all-degree endpoint and interlacing arguments.

## 7. Exact verification and audit

The derivation above, including the central Euler shift and the projective
root count, has received an independent internal mathematical review. External
review remains pending. The accompanying
[verify_small_parameter_reduction.py](verify_small_parameter_reduction.py)
provides three complementary exact algebraic checks:

- For all five algebraic values of `q`, it constructs the fixed differential
  symbol and checks the degree of `E`, squarefreeness, the exact number of real
  roots by Sturm's theorem, and the greatest common divisor with the circle
  equation `q*T^2-1`.
- For reciprocal residual degrees `1,3,5,7,9`, it verifies the symbolic Mellin
  reflection identity and central factor. It checks (17) identically with
  symbolic `m` and `lambda`.
- It constructs 18 `q=4/3` anti-invariant extremals independently by triangular
  cancellation, for `k=2,3,4` and every `r=0,...,5`. In each case it applies the
  differential operator directly, verifies the whole identity (4), and checks
  both the first-coefficient ratio and the explicit formula (18) for `lambda`.

The script completed successfully using exact rational and quadratic-field
arithmetic. These finite checks support the symbolic derivation; they do not
establish the signs in (19) or constitute an all-degree RH proof by themselves.
The new completion and its verifier supply those signs, all finite base
cases, and the infinite tail for C24.
