# A whole-block rational preservation theorem

**Status.** The theorem below is proved in all degrees. It gives a rigorous
bridge from a weighted Euler numerator (equivalently, a generalized Laguerre
multiplier certificate) to the two-pole rational operator occurring in the
octic problem. The proposed cone condition for the base octic residual is
**false at base exponent 200**: its weighted Euler polynomial has a certified
nonreal pair. Thus this theorem does not currently prove the octic RH
assertions or the full operator claim for the fixed octic quadratic.

## 1. Statement

Write $t^{\underline j}=t(t-1)\cdots(t-j+1)$ and
$`(a)_j=a(a+1)\cdots(a+j-1)`$. For $`a>0`$, define the linear isomorphism

$$
 F(t)=\sum_{j=0}^m b_jt^{\underline j},\qquad
 \mathcal L_aF(y)=\sum_{j=0}^m b_j(a)_j y^j.
\tag{1}
$$

**Theorem.** Let $n\ge0$ be an integer, $`s>n/2`$, and

$$
 a=2s-n>0,\qquad D(x)=(x-c)^2+d^2,
 \quad c\in\mathbb R,\quad d>0.
$$

Let $F$ be a nonzero real polynomial of degree $m$. If every zero of
$\mathcal L_aF$ belongs to $`[-1,0]`$, then for every nonzero real-rooted
polynomial $p$ of degree at most $n$, the polynomial

```math
 \boxed{\quad
 \mathcal T_Fp(x)
 =D(x)^{s+m}F\!\left(x\frac d{dx}\right)
       \left[\frac{p(x)}{D(x)^s}\right]
 \quad}
\tag{2}
```

is nonzero and real-rooted. Although $s$ need not be an integer, (2) is a
polynomial: differentiating $j$ times creates denominator $D^{s+j}$,
which is canceled by the displayed factor.

If $p$ has degree exactly $n$, $n\ge m$, all its zeros are simple,
and every zero of $\mathcal L_aF$ belongs to $(-1,0)$, then
$\mathcal T_Fp$ has degree exactly $n+2m$ and all its zeros are simple.

The parameter $a$ uses the prescribed degree bound $n$, not the
possibly smaller degree of an individual input $p$.

## 2. One rational polar derivative preserves multivariate stability

Let $`\mathbb H=\{z:\mathrm{Im}\,z>0\}`$. A polynomial is stable if it
does not vanish when every variable belongs to $\mathbb H$.

Suppose that $P(x,\mathbf z)$ is stable and has degree at most $n$ in
$x$. Put $`a=2s-n>0`$, and introduce another variable $w$. Then

```math
 \boxed{\quad
 Q(x,w,\mathbf z)=
 \{s(x+w)D'(x)-aD(x)\}P(x,\mathbf z)
 -(x+w)D(x)\partial_xP(x,\mathbf z)
 \quad}
\tag{3}
```

is stable, and has degree at most $n+1$ in $x$.

To prove this, fix $x,w,\mathbf z\in\mathbb H$, and first assume
$D(x)\ne0$. For these fixed auxiliary variables, factor

```math
 P(x,\mathbf z)=C\prod_{j=1}^{r}(x+\zeta_j),
 \qquad r\le n,\qquad \mathrm{Im}\,\zeta_j\ge0.
```

If (3) were zero, division by $(x+w)D(x)P(x,\mathbf z)$ would give

$$
 \sum_{j=1}^{r}\frac1{x+\zeta_j}
       +\frac a{x+w}
   =s\frac{D'(x)}{D(x)}
   =2s\frac{x-c}{(x-c)^2+d^2}.
\tag{4}
$$

For $`v=\mathrm{Im}\,x>0`$, every number
$1/(x+\zeta)$, with $`\mathrm{Im}\,\zeta\ge0`$, lies in the closed
disk

$$
 \left|u+\frac{i}{2v}\right|\le\frac1{2v}.
\tag{5}
$$

The point $0$ lies on its boundary. The term $1/(x+w)$ lies strictly
inside the disk because $`\mathrm{Im}\,w>0`$. Pad the left side of (4)
with $n-r$ copies of zero, and divide by $2s=n+a$. This is a convex
average lying strictly inside (5), since the strictly interior term has
positive weight $a$. Therefore it equals $`1/(x+\zeta_*)`$ for some
$`\zeta_*\in\mathbb H`$.

Equation (4) would then force

```math
 \zeta_*=-c+\frac{d^2}{x-c},
```

whose imaginary part is strictly negative. This is a contradiction.

At the only zero of $D$ in $\mathbb H$, namely $x=c+id$, formula
(3) gives

$$
 Q=s(x+w)D'(x)P(x,\mathbf z)\ne0.
$$

This proves stability. If the degree of $P$ in $x$ is $n$, the
coefficient of $x^{n+2}$ in (3) is
$`(-n-a+2s)\,\mathrm{lc}_x\,P=0`$. If its degree is smaller, the degree
bound $n+1$ is immediate. This proves the asserted bookkeeping, including
specializations at which the degree drops.

## 3. Iteration in homogeneous coordinates

Homogenize $p$ to degree $n$, writing $P(X,Y)=Y^np(X/Y)$, and put

$$
 D_h(X,Y)=(X-cY)^2+d^2Y^2,\qquad
 R(X,Y)=\frac{P(X,Y)}{D_h(X,Y)^s}.
$$

This rational or locally analytic homogeneous function has degree $-a$.
For an independent parameter $w$, the directional derivative
$(-w\partial_X+\partial_Y)R$, evaluated at $(X,Y)=(x,1)$, is

```math
 -(x+w)\frac d{dx}\left(\frac p{D^s}\right)
 -a\frac p{D^s}=\frac{Q(x,w)}{D(x)^{s+1}}.
\tag{6}
```

Its numerator is homogeneous of degree $n+1$, and its denominator
exponent is $s+1$. Thus its negative homogeneous degree is $-a-1$.
Consequently (3) can be iterated: after $j$ derivatives,

$$
 (n,s,a)\longmapsto(n+j,s+j,a+j).
$$

The numerator of

$$
 \prod_{i=1}^{m}(-w_i\partial_X+\partial_Y)R(X,Y)
 \bigg|_{(X,Y)=(x,1)}
\tag{7}
$$

after multiplication by $D^{s+m}$, is jointly stable in
$x,w_1,\ldots,w_m$. Each $w_i$ is held constant while differentiating.

## 4. Exact identification with the entire residual block

First suppose that

$$
 g(y)=\mathcal L_aF(y)=\prod_{i=1}^m(y+\rho_i),
 \qquad 0<\rho_i<1.
$$

A nonzero leading scalar causes no change to the argument. Use the
directions

$$
 v_i=(-(1-\rho_i)x,\rho_i),
 \qquad
 w_i=\frac{1-\rho_i}{\rho_i}x.
$$

For $x\in\mathbb H$, all $w_i$ belong to $\mathbb H$, so the stable
polynomial in (7) remains nonzero upon this substitution. The differential
operators must be applied **before** making the substitution; their
coefficients use the external variable $x$, which is held fixed while
differentiating in $X,Y$.

For completeness, the exact operator identity is

```math
 \boxed{
 \prod_{i=1}^{m}
   \{\rho_i\partial_Y-(1-\rho_i)x\partial_X\}
 R(X,Y)\bigg|_{(X,Y)=(x,1)}
 =(-1)^m(a)_m F(E)\left[\frac p{D^s}\right],
 \qquad E=x\partial_x.}
\tag{8}
```

Here is an all-degree coefficient proof. Write
$f(x)=p(x)/D(x)^s$, $\tau=\sum t_i$, and $r=\sum\rho_it_i$.
The left side of (8) is the coefficient of $t_1\cdots t_m$ in

$$
 R(x(1-\tau+r),1+r)
 =(1+r)^{-a}
 f\left(x-\frac{x\tau}{1+r}\right).
$$

Expansion gives that coefficient as

```math
 (-1)^m\sum_{j=0}^m
 e_{m-j}(\rho_1,\ldots,\rho_m)
 (a+j)_{m-j}\,x^jf^{(j)}(x).
```

Since $`(a+j)_{m-j}=(a)_m/(a)_j`$ and
$E^{\underline j}f=x^jf^{(j)}$, this is exactly (8).

The preceding stability argument therefore proves (2) for interior roots
of $g$. Roots at either endpoint follow by coefficient limits of the
$\rho_i$. Stability is closed under such limits, except for the possible
zero polynomial, which is excluded next.

## 5. Nonvanishing, degree, and strictness

Let $\eta=c+id$, and let $b_m=\mathrm{lc}(F)\ne0$. Evaluating
the cleared expression (2) at $\eta$, all terms except the highest
derivative term vanish, leaving

$$
 \mathcal T_Fp(\eta)
 =b_m(-1)^m(s)_m\eta^m D'(\eta)^m p(\eta)\ne0.
\tag{9}
$$

This also excludes cancellation of the upper pole. Thus the limiting
polynomial is nonzero. Its coefficients are real, and it has no upper
half-plane zeros, so all of its zeros are real.

If $\deg p=n$, its leading coefficient after (2) is

$$
 \mathrm{lc}(p)F(-a)
 =\mathrm{lc}(p)g(-1).
\tag{10}
$$

The equality $F(-a)=g(-1)$ follows directly from (1). Interior roots of
$g$ imply $g(-1)\ne0$, proving degree $n+2m$.

To prove the simplicity assertion, suppose $p$ is simple-rooted of exact
degree $n$. Every sufficiently small real perturbation $p+tq$, with
$\deg q\le n$, remains real-rooted. If $\mathcal T_Fp$ had a multiple
real zero $\alpha$, real-rootedness for both signs of small $t$ would
force $\mathcal T_Fq(\alpha)=0$ for every such $q$. Otherwise the local
splitting of that multiple zero under one of the perturbations would
produce nonreal zeros.

No such common fixed zero exists. If $\alpha\ne0$, choose
$q(x)=(x-\alpha)^m$, permitted because $m\le n$. The coefficient of
$q^{(m)}$ in (2), evaluated at $\alpha$, gives

$$
 \mathcal T_Fq(\alpha)
 =b_m\alpha^mD(\alpha)^m m!\ne0.
$$

At $\alpha=0$, choose $q=1$. Then
$\mathcal T_F1(0)=F(0)D(0)^m=g(0)D(0)^m\ne0$.
This proves simplicity.

## 6. Exact application to the base octic operator

For the previously studied base block,

$$
 n=4m,\quad s=6m+1,\quad a=8m+2,
 \quad D=x^2-\sqrt2x+1,
$$

and

```math
 F_m(t)=M_m((t+1)/4),\qquad
 M_m(y)=(m+1)_m\,{}_2F_1(-m,y;-2m;1-\lambda),
 \quad \lambda=(2-\sqrt3)^4.
```

For an individual $m$, interval-rootedness of
$\mathcal L_{8m+2}F_m$ is therefore a sufficient certificate for the
**full** rational block, including simplicity for the actual simple
numerator produced by the integer Euler block. This condition cannot hold
in every degree. At $m=200$, the polynomial
$\mathcal L_{1602}F_{200}$ has a certified pair approximately

```math
 -0.3515141952844676694355459835857
 \mathbin{\pm}0.00107920271451873141646806684443\,i.
```

The [separate counterexample note](weighted-euler-obstruction.md) gives the
exact recurrence and normalization. Its certificate is constructed by
[verify_q32_weighted_euler_obstruction.py](verify_q32_weighted_euler_obstruction.py). This is an obstruction to the
specific sufficient cone, not a counterexample to the original RH
assertions, the auxiliary support/residue claims, or the full rational
preserver at the fixed quadratic $x^2-\sqrt2x+1$.

The weighted Euler framework is discussed in Y. Cheng and G. Xin,
*Weighted Euler transforms, real-rootedness, and gamma-positivity*,
[arXiv:2611.17839](https://borowiecki.dev/pdf/2611.17839) (2026). The proof in Sections 2--5 is self-contained and
does not assume a rational-function extension of their theorem.

## 7. A necessary condition for preservation uniformly over all quadratics

The condition that $g=\mathcal L_aF$ is real-rooted is necessary if one
wants preservation for **every** positive quadratic $D$, with fixed
$n,s,F$. This observation concerns a larger class than the fixed octic
quadratic.

In the limiting double-pole case $D_0=(x-1)^2$, use the real-rooted input
$p=(x-1)^n$. Directly from (1),

$$
 F(E)(1-x)^{-a}=(1-x)^{-a}g\left(\frac{x}{1-x}\right).
$$

Consequently the polynomial obtained by clearing the denominator is

$$
 \mathcal T_{F,0}p(x)
 =(x-1)^{n+2m}g\left(\frac{x}{1-x}\right).
\tag{11}
$$

For nonintegral $s$, the identity is understood on a real neighborhood
with a consistent branch, or equivalently through the polynomial
differentiation recurrence; the resulting polynomial identity is the same.
Every nonreal root $z$ of $g$ gives a nonreal root
$x=z/(1+z)$ of (11), away from the double pole. Since the cleared
polynomial coefficients depend continuously on $d^2$, such a nonreal
root persists for sufficiently small positive $d$ when
$D_d=(x-1)^2+d^2$. This proves the assertion.

This argument neither proves that all real roots of $g$ must belong to
$`[-1,0]`$ nor supplies a counterexample at the fixed octic pole angle.

### The condition is not necessary at a fixed quadratic

There is a small exact example showing why this distinction cannot be
discarded. Take $n=s=1$, $a=1$, $D=x^2+1$, and
$F(t)=t^2+t+3/4$. Then

$$
\mathcal L_1F(y)=2y^2+2y+3/4
$$

has nonreal roots. Nevertheless,

$$
4\mathcal T_F(1)=11x^4-18x^2+3,\qquad
4\mathcal T_F(x)=3x^5-18x^3+11x
$$

strictly interlace. Indeed, the squared positive roots of the first are
$t_1,t_2=(9\mp4\sqrt3)/11$; those of the second, besides its root at
zero, are $1/t_2,1/t_1$. The inequalities
$`0<t_1<1/t_2<t_2<1/t_1`$ follow from $t_1t_2=3/11$ and $`t_2>1`$.
The alternating signs at the four roots of the first polynomial, together
with the two unbounded intervals, show that every real linear combination
of these two polynomials is real-rooted. Thus this fixed-quadratic operator
preserves every real linear input despite the failed weighted Euler test.

## Reproduction

`python verify_rational_polar.py` checks the local algebra, all-degree scalar identities,
and the degree-two contraction symbolically. The general mixed-polar
coefficient identity is proved in Section 4. The disk argument and
stability iteration are mathematical proofs, not numerical root tests.
