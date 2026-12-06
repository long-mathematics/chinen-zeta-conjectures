# An exact fourth-order relation and a conditional RH criterion

**Status.** This note gives an exact, bounded-order relation for all eight
actual octic residual pencils, and proves a sufficient interlacing criterion
that would settle their RH assertions. The auxiliary root-support and mixed
residue-sign conditions in that criterion are **not proved**. They must not
be presented as consequences of the transvectant identity or finite checks.
The two endpoint conditions are now proved in every actual degree by the
[uniform endpoint theorem](endpoint-signs.md). Thus only the auxiliary
root-support and mixed residue-sign hypotheses remain open in this criterion.
The [localized Bezoutian theorem](support-and-residues.md) gives an
unconditional equivalent positive-matrix target for these two hypotheses.

Use the forms and normalization from the repository:

$$
 A=xy(x^3-y^3)(x^3+y^3/8),\quad
 G=x^6+\tfrac52x^3y^3-\tfrac18y^6,
$$

$$
 B=x^{12}-11x^9y^3-\tfrac{11}{8}x^3y^9-\tfrac1{64}y^{12},
 \qquad B^2=G^4-32A^3.
$$

## 1. Exact trace normalization of the actual pencil

Fix $m\ge 2$, $`\nu\in \{0,1,2,3\}`$, $`\epsilon\in \{0,1\}`$, and put

$$
 M=m+3,\qquad L=8M+6\nu+12\epsilon.
$$

The auxiliary identities below are valid for arbitrary such $m$. The
**actual extremal families use only** $m=3k-4$, $k\ge 2$, hence
$m\equiv2\pmod3$. Divisibility by $e$ is asserted only for these actual
values. The initial cases $k=0,1$ are separate finite cases already
certified by the repository's defining-coefficient verifier.

Consider the two homogeneous forms of the same degree $L$:

$$
 W_A=A^M G^\nu B^\epsilon,
 \qquad
 W_H=A^{M-3}G^{\nu+4}B^\epsilon.
$$

For either form, remove its initial power $w^r$ from $W(1+w,w)$, divide
the coefficient of $w^j$ by $\binom L{r+j}$, and normalize the constant
coefficient to one. Here $r=M$ for $W_A$ and $r=M-3$ for $W_H$.
Write the normalized transforms as $p_A,p_H$, and put $q=3/2$.
After extracting the common signed factor $(1-qT^2)^\epsilon$, the
remaining reciprocal factors have unique monic trace polynomials:

$$
 p_A(T)=(1-qT^2)^\epsilon T^a\mathcal A(Y),\qquad
 p_H(T)=(1-qT^2)^\epsilon T^{a+3}\mathcal H(Y),
 \quad Y=qT+1/T,
$$

$$
 a=3M+3\nu+5\epsilon,
 \qquad \deg\mathcal A=a,\quad \deg\mathcal H=a+3.
$$

The actual octic transform in the original problem is proportional to
$A^m G^\nu B^\epsilon(G^4+\gamma A^3)$. With its initial power $w^m$
removed, its normalized polynomial is $p_H(T)+\mu T^3p_A(T)$: the
$A^{m+3}$ term has three additional initial powers. Its monic trace is therefore

$$
 \boxed{\mathcal H(Y)+\mu\mathcal A(Y),\qquad
 \mu=\gamma\frac{\binom L{M-3}}{\binom L M}.}
 \tag{1}
$$

For the actual extremal value of $\gamma$, the known extraneous factor is

$$
 e(Y)=Y^2-\tfrac92Y+\tfrac{21}4,
$$

so (1) equals $`e(Y)P_*(Y)`$, with $`P_*`$ monic of degree $a+1$. Notice that
$`e>0`$ on the real axis and its zeros are $9/4\pm i \sqrt{3}/4$.

In finite calculations, the same $\mu$ can be constructed without the
octic derivative: write $\mathcal H\bmod e=h_0+h_1Y$, $\mathcal A\bmod e=a_0+a_1Y$, check
$h_0 a_1-h_1 a_0=0$ and $(a_0,a_1)\ne (0,0)$, and set $\mu=-h_j/a_j$
at a nonzero coordinate. This consistency need not hold at the auxiliary
values $m$ outside the actual congruence class.

When $\nu=3$, both auxiliary trace polynomials contain the known factor

$$
 k(Y)=Y^2-3Y+\tfrac32.
$$

One should cancel this common factor from $\mathcal A,\mathcal H$ before
using simple-pole residue formulas. It is also a factor of $`P_*`$, and its
two roots are already in the RH interval.

### Universal polynomial part

Write

$$
 K_0(Y)=2Y^2-6Y+3,
 \quad \rho_-=(3-\sqrt3)/2,\quad \rho_+=(3+\sqrt3)/2.
$$

The polynomial part of $\mathcal H/\mathcal A$ has the form

$$
 Y^3-3Y^2-\tfrac32Y+c_{M,\nu,\epsilon}.
 \tag{2}
$$

This assertion is exact and does not use RH. Indeed a source form with
first weight $r$ and all subsequent weights congruent to $r\pmod3$ gives
normalized inverse-binomial coefficients

$$
 p_0=1,\qquad p_1=r+1,\qquad p_2=(r+1)(r+2)/2.
$$

Converting these to trace coefficients and comparing $r=M-3$ with
$r=M$ proves (2). In particular the polynomial part of

$$
 \frac{\mathcal H+\mu\mathcal A}{K_0\mathcal A}
$$

is exactly $Y/2$, independently of $\mu$.

After the factor $e$ has been removed, one also has

```math
 \frac{P_*}{\mathcal A}=Y+\tfrac32+O(Y^{-2}).
 \tag{3}
```

The coefficient of $Y^{-1}$ is zero. This follows either by polynomial
division or from

$$
 (Y+\tfrac32)e(Y)=Y^3-3Y^2-\tfrac32Y+\tfrac{63}8.
$$

## 2. A complete conditional interlacing lemma

The following lemma isolates a relatively small set of concrete
inequalities that would imply the desired zero count.

**Lemma.** Let $`\ell<\rho<r`$, let $A_0$ be a monic real polynomial of degree
$d$, and let $H_0$ be monic of degree $d+3$. Suppose:

1. $A_0$ has $d$ distinct roots $\alpha_i$ in $(\ell,r)$, none equal to $\rho$.
2. A positive quadratic $e$ divides $H_0+\mu A_0$; set
   $P_0=(H_0+\mu A_0)/e$, of degree $d+1$.
3. At every root $\alpha$ of $A_0$,
   $\mathrm{sgn}(H_0(\alpha)/A_0'(\alpha))=\mathrm{sgn}(\alpha-\rho)$.
4. $(H_0+\mu A_0)/A_0$ is negative at $\ell$ and positive at $\rho$.

Then all $d+1$ roots of $P_0$ are distinct and lie in $(\ell,r)$.

**Proof.** Order the roots $`\alpha_1<...<\alpha_d`$, and insert $\rho$ in
their ordered list. Since $e$ is positive, condition 3 gives

```math
 \mathrm{sgn}\,P_0(\alpha_i)
 =\begin{cases}
   (-1)^{d-i+1},&\alpha_i<\rho,\\[0pt]
   (-1)^{d-i},&\alpha_i>\rho.
  \end{cases}
```

If $j$ of the roots lie below $\rho$, condition 4 gives

```math
 \mathrm{sgn}\,P_0(\ell)=(-1)^{d+1},\qquad
 \mathrm{sgn}\,P_0(\rho)=(-1)^{d-j}.
```

Consequently the signs alternate at every consecutive pair in the list
$\ell, \alpha_1,...,\alpha_j,\rho,\alpha_{j+1},...,\alpha_d$. The list has
$d+2$ points, so it supplies $d+1$ distinct roots inside $(\ell,r)$.
The degree is exactly $d+1$, which also proves simplicity. This includes
the cases $j=0$ and $j=d$.

### Specialization to all eight degree/sign families

Use

$$
 \ell=-\sqrt6,\quad \rho=\rho_-,\quad r=\rho_+.
$$

For a moving root in $(\ell,r)$,
$`\mathrm{sgn}(\alpha-\rho_-)=-\mathrm{sgn}\,K_0(\alpha)`$. Therefore it would suffice to prove,
for the actual auxiliary polynomials, all of the following:

$$
 \boxed{\text{The roots of }\mathcal A\text{ are simple in }
 (-\sqrt6,\rho_+),}
 \tag{4}
$$

$$
 \boxed{
 K_0(\alpha)\frac{\mathcal H(\alpha)}{\mathcal A'(\alpha)}<0
 \quad(\mathcal A(\alpha)=0),}
 \tag{5}
$$

$$
 \boxed{
 \frac{\mathcal H+\mu\mathcal A}{\mathcal A}(-\sqrt6)<0,
 \qquad
 \frac{\mathcal H+\mu\mathcal A}{\mathcal A}(\rho_-)>0.}
 \tag{6}
$$

For $\nu=3$, cancel $k$ first in every occurrence of the two auxiliary
polynomials; restore the already known real roots of $k$ afterward.
Conditions (4)--(6) are a **sufficient criterion**. The
[endpoint theorem](endpoint-signs.md) proves (6) for every actual parameter,
including nonvanishing of the canceled denominator at both evaluation
points. Conditions (4) and (5) remain unproved. In particular, the mixed
sign law (5) is still an outstanding claim in this route.

For the two original assertions, these conditions are needed only for
$m=3k-4$, $k\ge 2$, in the eight choices of $\nu,\epsilon$.

### Equivalent positive-residue form

Under (4), (5), and the exact factorization by $e$, the partial fractions
of $`P_*/\mathcal A`$ have residues $d_\alpha$ with
$`\mathrm{sgn}\,d_\alpha=\mathrm{sgn}(\alpha-\rho_-)`$. Put
$`v_\alpha=d_\alpha/(\alpha-\rho_-)>0`$. Equation (3) gives
$\sum d_\alpha=0$. Hence

```math
 \frac{P_*}{(Y-\rho_-)\mathcal A}
 =1+\frac{\rho_-+3/2-\sum v_\alpha}{Y-\rho_-}
       +\sum_\alpha\frac{v_\alpha}{Y-\alpha}.
 \tag{7}
```

The second inequality in (6) is exactly positivity of the remaining
residue at $\rho_-$. Thus (7) would be a constant plus a Cauchy transform
of a finite positive measure. Its zeros interlace all its poles. The
first inequality in (6) places the one leftmost zero above $-\sqrt6$.
This explains why real trace zeros alone do not finish RH: their interval
location is also necessary.

## 3. The index-one version, with its exact limitation

Suppose a real rational function has simple real poles and expansion

$$
 R(Y)=aY+b+\sum_j\frac{c_j}{Y-t_j},\qquad a>0,
$$

with at most one positive residue $c_j$. Then it has at most one
conjugate pair of nonreal zeros, counted with multiplicity.

Here is a finite-dimensional proof. Write $c_j/a=-\epsilon_j u_j^2$, with
$`u_j>0`$ and $`\epsilon_j\in \{1,-1\}`$. The real arrowhead matrix

```math
 M=\begin{pmatrix}
 -b/a&u_1&\cdots&u_N\\[0pt]
 \epsilon_1u_1&t_1&&0\\[0pt]
 \vdots&&\ddots&\\[0pt]
 \epsilon_Nu_N&0&&t_N
 \end{pmatrix}
```

satisfies $J M=M^T J$ for
$J=\mathrm{diag}(1,\epsilon_1,...,\epsilon_N)$, whose negative index is at most one.
Its characteristic polynomial is
$\prod_j(Y-t_j) R(Y)/a$. The generalized eigenspaces for eigenvalues in the
upper half-plane form a totally isotropic subspace for the Hermitian
form $J$: the identity $`M^*J=JM`$ and the disjoint upper/lower spectra give
this by the usual Sylvester equation, or by induction along generalized
eigenvector chains. Such a subspace has dimension at most the negative
index, namely one. Conjugation supplies the claim in the lower half-plane.

Applied to $(\mathcal H+\mu \mathcal A)/(K_0 \mathcal A)$, condition (5) makes
all moving-pole residues negative. If the fixed $K_0$ residues have signs
negative at $\rho_-$ and positive at $\rho_+$, this is an index-one rational
function. The known nonreal pair from $e$ then exhausts its nonreal zero
budget. This proves real-rootedness after removing $e$, **but not by itself
the interval bound**. The elementary criterion in Section 2 handles that
additional requirement explicitly.

## 4. The exact fourth-transvectant relation

For binary forms define

$$
 (F,W)_4=\sum_{j=0}^4(-1)^j\binom4j
  (\partial_x^{4-j}\partial_y^jF)
  (\partial_x^j\partial_y^{4-j}W).
$$

There are explicit real constants $a_0,b_0$ such that

$$
 \boxed{
 (A,A^M G^\nu B^\epsilon)_4
 =a_0 A^{M-3}G^{\nu+4}B^\epsilon
       +b_0 A^M G^\nu B^\epsilon,}
 \tag{8}
$$

$$
 \boxed{a_0=840(M)_3(2M-L-3)\ne0.}
 \tag{9}
$$

Here $`(M)_3=M(M-1)(M-2)`$ is a falling factorial. In the formulas below
write $`x_{[r]}=x(x-1)...(x-r+1)`$ to avoid confusion with rising factorials.
Put

$$
 c_1=-\tfrac78M+\tfrac52\nu-11\epsilon.
$$

Then one explicit formula for the other coefficient is

```math
\begin{aligned}
 b_0={}&-\frac78\sum_{j=0}^4(-1)^j\binom4j
 4_{[4-j]}4_{[j]}(L-M)_{[j]}M_{[4-j]}\\[0pt]
 &+840c_1(M+3)_{[3]}(2M-L+3)
       -a_0(c_1+101/8).
\end{aligned}
```

For example, when $\nu=\epsilon=0$,

$$
 a_0=-2520M(M-1)(M-2)(2M+1),\qquad
 b_0=1008M(2M+1)(64M^2-80M+51).
$$

To see (8), covariance gives the same relative character as the input,
and differentiation lowers its vanishing order at each root of $A$ by at
most three. The remaining covariant is therefore in the two-dimensional
span displayed in (8), by the same invariant-ring degree argument used
for the octic residual in the repository. Alternatively (8) is a direct
polynomial identity, verifiable by differentiating the displayed forms.
The coefficient of weight $M-3$ is (9). The next possible weight, $M$,
gives the formula for $b_0$.

There is also a finite exact certificate of (8) for all $M\ge3$, which
avoids relying on numerical extrapolation. Divide (8) by
$W=A^M G^\nu B^\epsilon$ and work over the rational function field in
an affine coordinate. For fixed $\nu,\epsilon$, each $W^{(j)}/W$ is a
polynomial in $M$ of degree at most $j$. In the affine fourth-transvectant,
the coefficient of the derivative of order $j$ has degree at most $4-j$ in
$L$, hence in $M$. The left-hand quotient therefore has degree at most
four in $M$. The displayed right-hand quotient
$a_0G^4/A^3+b_0$ has degree at most five before cancellations.
Checking the identity at the six distinct values $M=3,4,5,6,7,8$
therefore proves it identically in $M$. The verifier performs all 48
binary polynomial checks over the rationals. This certifies the source
identity; it makes no zero-location claim.


This is a bounded-order relation for the **actual** residual spaces in
all eight classes; it does not involve arbitrary positive residuals.

## 5. Explicit fourth-order shadow on trace polynomials

For a degree-eight affine polynomial $a$ and a homogeneous weight $n$,
write $\partial=d/dx$. The fourth-transvectant operator in affine coordinates is

```math
\begin{aligned}
 \mathcal J_{n,a}={}&1680a\partial^4-840(n-3)a'\partial^3
 +180(n-2)(n-3)a''\partial^2\\[0pt]
 &-20(n-1)(n-2)(n-3)a'''\partial
 +n(n-1)(n-2)(n-3)a''''.
\end{aligned}
```

The precise coefficient duality is as follows. For a polynomial
$w(t)=\sum_{i=0}^Lw_it^i$, put

$$
 \Phi_Lw(T)=\sum_{i=0}^L\frac{w_i}{\binom Li}T^i.
$$

Suppose that $a(t)$ is supported in degrees $1,\ldots,7$ and that
$w(t)$ is supported in degrees $M,\ldots,L-M$, with $M\ge3$.
These are precisely the support properties of the sheared octic
$A(1+t,t)$ and $W_A(1+t,t)$ used here. Under these hypotheses,

```math
 \mathcal J_{-L-2,a(-T)}
   [T^{-L-1}\Phi_Lw(T)]
 =T^{-L-1}\Phi_L[\mathcal J_{L,a}w](T).
```

This identity follows term by term on $a(t)=t^l$, $w(t)=t^i$.
The verifier checks the resulting rational polynomial identity with
symbolic $L,i$ for each $l=0,\ldots,8$. In the actual supported inputs,
every shifted index $i+l-4$ lies in $`[0,L]`$, and the binomial ratios are
well-defined. Without a support restriction the unprojected identity can
have additional Laurent boundary terms and is not asserted.
Thus the duality sends the weight $L$ to $-L-2$ and reflects the octic;
the reflection is essential because $\Phi_L$ has no alternating signs. For the sheared octic,

$$
 A(1-T,-T)=-T^4 Q(Y),\qquad
 Q(Y)=(Y-5/2)e(Y),\qquad Y=qT+1/T.
 \tag{10}
$$

One obtains a completely explicit differential operator
$\mathscr D_{L,\epsilon}$ on trace polynomials. A compact exact specification
is as follows. Work with symbols $Y,Z$ satisfying $Z^2=Y^2-6$; set

$$
 \Theta=Z\partial_Y+Y\partial_Z,\qquad \sigma=-L/2-1.
$$

Define

```math
 A_r=\prod_{i=0}^{r-1}(\Theta+4-i)Q(Y),\qquad
 F_s[P]=\prod_{i=0}^{s-1}(\Theta+\sigma-i)(Z^\epsilon P(Y)),
```

and

$$
 (c_0,c_1,c_2,c_3,c_4)=
 (1680,840(L+5),180(L+4)(L+5),
 20(L+3)(L+4)(L+5),(L+2)(L+3)(L+4)(L+5)).
$$

Then

```math
 \boxed{
 \mathscr D_{L,\epsilon}P
   =-Z^{-\epsilon}\sum_{r=0}^4 c_r A_r F_{4-r}[P].}
 \tag{11}
```

The right side reduces to a polynomial in $Y$, of the form
$\sum_{j=0}^4 D_j(Y)P^{(j)}(Y)$, with $\deg D_j\le j+3$.
For the normalization, take $Z=qT-1/T$, so that
$`T\,d/dT=\Theta`$ on $Y,Z$ and $1-qT^2=-TZ$.
Since $M+a=L/2-\epsilon$,

```math
 T^{-L-1}\Phi_L[W_A(1+t,t)](T)
 =\frac{(-1)^\epsilon}{\binom LM}
 T^{-L/2-1}Z^\epsilon\mathcal A(Y).
```

The same power of $T$ occurs for $W_H$, with $M$ replaced by $M-3$
in the binomial normalization. Substituting the source identity (8) into
the duality therefore gives

$$
 \mathscr D_{L,\epsilon}\mathcal A
 =b_0\mathcal A+a_0\frac{\binom LM}{\binom L{M-3}}\mathcal H
 =b_0\mathcal A-C\mathcal H.
$$

The exact contiguous identity is

$$
 \boxed{
 \mathcal H
 =\frac{b_0\mathcal A-\mathscr D_{L,\epsilon}\mathcal A}{C},
 \qquad
 C=840(L-M+1)(L-M+2)(L-M+3)(L-2M+3)>0.}
 \tag{12}
$$

In particular its fourth-derivative coefficient is

$$
 \boxed{
 \frac{210}{C}(2Y-5)(Y^2-6)^2(4Y^2-18Y+21).}
 \tag{13}
$$

It is negative on the interior of the prospective support
$(-\sqrt6,\rho_+)$. This coefficient vanishes at the critical-interval endpoints
$\pm\sqrt6$ and contains the extraneous quadratic $e$.

The self-contained verifier [verify_uniform_closure.py](verify_uniform_closure.py) checks (8), expands
(11), and verifies (12) against an independent inverse-binomial trace
construction in all eight classes. It also checks the exact $T^3$ shift
and normalization (1) against independently constructed extremal zeta
polynomials, and records the rank obstruction below. The optional
`--diagnostics` flag certifies the finite support, residue, and endpoint
checks using Arb real sign-change intervals.

An order-three identity of the tempting form
$H=\sum_{j=0}^3 p_j A^{(j)}$, with $\deg p_j\le j+3$, does **not** exist in
general. For $m=8,\nu=\epsilon=0$, its coefficient matrix has rank 22 but
the augmented matrix has rank 23 modulo $1,000,000,007$. The order-four
ansatz has rank 30 and augmented rank 30. The same distinction occurs at
$m=14$ in several residue classes. Thus dropping the fourth derivative
requires an additional, different identity; reciprocal symmetry alone
does not justify doing so.

## 6. Face geometry behind the fixed sign factor

Put $h=7-4\sqrt{3}$, $\lambda=h^2$, and use the real face coordinate $x$
from the repository. The dual octic is proportional to

$$
 a_d(x)=x^8+14hx^4+h^2=(x^4+1)(x^4+h^2)>0.
$$

Its affine Hessian expression is

```math
 8a_d a_d''-7(a_d')^2
 =1344h\,x^2(x^4-h)^2.
```

The trace and face coordinates satisfy

$$
 \boxed{
 K_0(Y)=3(\sqrt2+\sqrt6)
 \frac{x(x^2-(2-\sqrt3))}{(x^2-\sqrt2x+1)^2}.}
$$

Thus $K_0(Y)$ has the same sign as $x(x^4-h)$, the real factor in that
Hessian square. This is an exact geometric explanation for the form of
the proposed sign law (5), but it does not prove the law.

## 7. What has been checked and what remains

The source identity (8) is checked exactly in all eight
classes at $M=3,4,5,6,7,8$. The targeted interval, moving-pole, and endpoint checks agree with (4)--(6)
at $m=2,5,8$ in all eight classes, and at
$(m,\nu,\epsilon)=(20,0,0),(20,3,0),(20,3,1),(50,0,0),(50,2,1)$.
The last two have 159 and 170 moving poles, respectively. The
[recorded diagnostic report](../audit/uniform-closure-verification.json)
contains all 29 cases. Arb evaluation
with refined root enclosures verifies each sign; the known common
quadratic is canceled in the $\nu=3$ cases.

These are diagnostics, not an all-degree zero-location proof. A separate
[endpoint proof](endpoint-signs.md) now establishes (6) uniformly, with
$`0<\mu<2`$, $`\mathcal H/\mathcal A(-\sqrt6)<-5/2`$, and
$`\mathcal H/\mathcal A(\rho_-)>0`$. It combines explicit estimates for
$M\ge150$ with the exact finite certificate for $2\le k\le50$.

The outstanding work is to establish the auxiliary support (4) and mixed
residue law (5). The [quartic-operator note](quartic-gram.md) factors the
fourth transvectant into two adjoint second-order operators and proves a
positive Fischer Gram identity. It does not identify that form with the
trace Bezoutian needed for (5); that positivity implication remains open.


## 8. An exact obstruction to a universal stage-by-stage proof

This obstruction concerns a stronger proposed preservation argument. It is
not a counterexample to either RH assertion or to preservation by the
completed residual operator.

Let $D(x)=x^2-\sqrt2x+1$, $E=x\partial_x$, $n=4m$, and $s=6m+1$.
The first intermediate Krawtchouk operator, after clearing its denominator,
is

```math
 \mathcal L_m[p]=D(E+a)p-sxD'p,
 \qquad a=\left(4+\frac7{\sqrt3}\right)m+1.
```

Set

$$
 \delta=a+n-2s=\left(\frac7{\sqrt3}-4\right)m-1,
 \qquad r=\frac{\sqrt2(s+\delta)}{2s-a}.
$$

For every integer $m\ge25$, one has $`\delta>0`$, $`2s-a>0`$, $`a-s>0`$,
and $`r>0`$: the exact threshold is $`m>12+7\sqrt3`$, which lies strictly
between 24 and 25. Although $p(x)=(x-r)^n$ has only positive real roots,
direct expansion gives

```math
 \mathcal L_m[p]=(x-r)^{n-1}(\delta x^3+C x-ar),
 \qquad C=n+a+\sqrt2r(a-s)>0.
```

The coefficient of $x^2$ is zero by the choice of $r$. The derivative of
the cubic is $`3\delta x^2+C>0`$, so the cubic has exactly one real zero and
two nonreal conjugate zeros. At $x=r$ its value is $`nrD(r)>0`$; at either
root of $D$ the original expression is nonzero. Thus the pair is genuine,
with no cancellation.

The full residual is

```math
 M_m(y)=(m+1)_m\,{}_2F_1(-m,y;-2m;1-\lambda),
 \qquad\lambda=(2-\sqrt3)^4,
```

and the candidate full preserver is

```math
 \mathcal T_m[p]=D^{7m+1}M_m((E+1)/4)[p/D^{6m+1}],
 \qquad\deg p\le4m.
```

Its monic Krawtchouk continuants have first factor $E+a$ as above.
Consequently, an induction requiring every intermediate operator to preserve
real-rootedness for all such inputs fails. This does not settle the full
operator: later factors can restore real zeros. Nor does the example rule
out an argument restricted to the particular numerator produced by the
integer Euler block. The verifier checks the cubic identity and threshold
symbolically.

## A whole-block preservation theorem and its application limit

The [rational polar theorem](rational-polar-preserver.md) supplies a valid
sufficient criterion for the completed operator: the weighted Euler
polynomial $`\mathcal L_{8m+2}[M_m((t+1)/4)]`$ must have its roots in
$`[-1,0]`$. The theorem is proved by simultaneous polar differentiation and
does not assume that the intermediate Krawtchouk continuants preserve
real-rootedness.

This particular sufficient condition is false at $m=200$, as shown by the
[exact-coefficient, Arb-certified counterexample](../audit/weighted-euler-obstruction.json).
It therefore cannot be used to close the argument in every degree.
This is not a counterexample to the auxiliary hypotheses (4)--(5), the
completed operator at its fixed quadratic, or either RH assertion.

## Reproduction and scope

From the repository root:

```sh
uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 \
  q-3-2/verify_uniform_closure.py --diagnostics \
  --json audit/uniform-closure-verification.json
```

The exact checks include the all-degree source and symbolic duality
certificates, as well as the stated obstruction. The Arb
checks certify the hypotheses of the conditional lemma only in the listed
finite cases. The separate [endpoint theorem](endpoint-signs.md) proves
(6) in unbounded degree; the two zero-location conditions (4)--(5) remain
unproved. Both $q=3/2$ RH assertions remain open.
