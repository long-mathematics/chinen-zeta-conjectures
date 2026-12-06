# C04: completion of the signed Type III Riemann hypothesis

Research date: December 6, 2026 (America/New_York), fourth pass.

## Theorem and scope

Put

```math
G=x^4+8xy^3,\qquad C=x^6-20x^3y^3-8y^6.
```

**Theorem.** Every normalized extremal in the negative MacWilliams module
$`C\mathbb C[G,C^2]`$ satisfies the Riemann hypothesis at $q=3$.
This covers every degree

```math
n=12k+6+4\nu,\qquad k\ge0,\qquad\nu=0,1,2.
```

This completes C04. The original assertion is Chinen's unnumbered
extremal RH observation in Section 4, p. 172, of his final 2005 paper
[1]. The sharp first-weight bound and the degree transport are published
in [2]. The result is distinct from the positive-sign Type III theorem.

The previous [signed Type III reduction](signed-type-iii.md) left one
possible nonreal reciprocal-conjugate quartet. The new argument identifies
the transformed trace as a positive weighted derivative of a comparison
polynomial whose roots are all in the critical interval. It therefore
eliminates that quartet in every degree, without a finite cutoff or an
unproved interlacing hypothesis.

## 1. A weighted derivative preserves interval support

**Lemma 1.** Let $H$ be a nonzero real polynomial, with all its roots in
a real interval $I$. Let $`a\in I`$ and $`\lambda>0`$. Then

```math
K(x)=(x-a)H'(x)+\lambda H(x) \tag{1}
```

has the same degree as $H$ and all its roots in $I$, with multiplicity.

*Proof.* A constant $H$ is immediate. For nonconstant $H$, let its
distinct roots be $`t_1,\ldots,t_s`$, with multiplicities $`\mu_j`$.
Away from these roots and $a$, the equation $K(x)=0$ is

```math
\sum_{j=1}^s\frac{\mu_j}{x-t_j}+\frac{\lambda}{x-a}=0. \tag{2}
```

If $a$ coincides with a root, combine its two positive residues.
The left side is strictly decreasing between consecutive distinct poles,
goes from $`+\infty`$ to $`-\infty`$ in each such gap, and has no zero outside
their convex hull. Thus it has exactly one simple zero in each gap.
A root $`t_j\ne a`$ of multiplicity $`\mu_j`$ contributes multiplicity
$`\mu_j-1`$ to $K$, while a root at $a$ retains its multiplicity because
its first coefficient is multiplied by $`\mu_j+\lambda>0`$.
These roots account for the full degree, since the leading coefficient
is multiplied by $`\deg H+\lambda>0`$. All poles and all gaps lie in $I$.
$`\square`$

No assumption of simple input roots is needed. In particular, adding
the node $a$ inside the support interval causes no difficulty.

## 2. The exact factorial-transform identity

For integers $`p\ge0`$ and $`N\ge0`$, write

```math
\mathcal D_{p,N}\left(\sum_{j=0}^N f_jz^j\right)
=\sum_{j=0}^N(p+j)!(p+N-j)!f_jz^j,
\qquad E=z\frac d{dz}.
```

Set

```math
a=\sqrt3,\quad
U=1+az+z^2,\quad V=1-az+z^2,
```

```math
B=(1+z^2)(1+4z/\sqrt3+z^2),\qquad
J=(1-z^2)(U^2+z^2).
```

For an integer $`r\ge2`$ and $`\nu\in\{0,1\}`$, put

```math
M=2r+4\nu,\quad g=M/2=r+2\nu,\quad
\lambda=r+\nu+\tfrac12,\quad K_0=4r+6\nu+1,
```

```math
S=\mathcal D_{r,M}(U^rB^\nu),\qquad
R=\mathcal D_{r-2,M+2}(U^{r-2}JB^\nu).
```

**Lemma 2.** The following identity holds exactly, including its scalar:

```math
R=-\frac{2}{r(r-1)K_0}
\left\{V(E-g)S-\lambda(1-z^2)S\right\}. \tag{3}
```

*Proof.* Here is a coefficient derivation that keeps the unbounded
parameter $r$ symbolic. Put $`f=U^rB^\nu`$. The coefficient weights of
$S$ are
$`w_j=(r+j)!(r+M-j)!`$, and those of the right-hand transform defining
$R$ are
$`v_j=(r-2+j)!(r+M-j)!`$.
Dividing the coefficient of the braces in (3) by $`v_j`$ gives

```math
\begin{aligned}
&(j-K_0/2)(r+j)(r+j-1)f_j\\[0pt]
&\quad-a(j-1-g)(r+j-1)(r+M-j+1)f_{j-1}\\[0pt]
&\quad+(j-2-g+\lambda)(r+M-j+2)(r+M-j+1)f_{j-2}.
\end{aligned} \tag{4}
```

Coefficients outside the degree range of $f$ are zero. Consequently
the polynomial represented by (4) is $`\mathscr L f`$, where

```math
\begin{aligned}
\mathscr L={}&(E-K_0/2)(E+r)(E+r-1)\\[0pt]
&-az(E-g)(E+r)(r+M-E)\\[0pt]
&+z^2(E-g+\lambda)(r+M-E)(r+M-1-E).
\end{aligned} \tag{5}
```

Direct differentiation gives, for $`\nu=0,1`$,

```math
\mathscr L(U^rB^\nu)
=-\frac{r(r-1)K_0}{2}
 (1-z^2)U^{r-2}(U^2+z^2)B^\nu. \tag{6}
```

For an explicit way to check this short rational identity without
expanding a power of degree depending on $r$, set

```math
\ell(z)=r\frac{U'}U+\nu\frac{B'}B,\qquad
p_0=1,\qquad p_{j+1}=z p_j'+z\ell p_j\quad(j=0,1,2).
```

Then $`E^jf=f p_j`$. Substitution of $`p_0,p_1,p_2,p_3`$ in (5) reduces
(6) to

```math
\frac{\mathscr L f}{f}
=-\frac{r(r-1)K_0}{2}(1-z^2)
  \left(1+\frac{z^2}{U^2}\right).
```

Only the displayed quadratics and quartic enter this calculation.
It is a rational identity in $z$ and the indeterminate $r$; clearing
denominators proves it for every integer $`r\ge2`$. The verifier checks
both cases symbolically over the rational field after $`z=\sqrt3T`$.
Applying the coefficient multiplier with weights $`v_j`$ to (6) proves
(3). At the constant coefficient, (3) gives
$S(0)/(r(r-1))=(r-2)!(r+M)!$, confirming the scalar. $`\square`$

The same identity also holds at $`\nu=2`$, but its extension to arbitrary
$`\nu`$ is false. No unrestricted-product claim is used here.

### 2.1 Trace form

The polynomial $S$ is real reciprocal of even degree $2g$. Write

```math
S(z)=z^g H(z+z^{-1}).
```

Since

```math
(E-g)S=(z^2-1)z^{g-1}H'(z+z^{-1}),\qquad
V=z(z+z^{-1}-a),
```

equation (3) becomes

```math
\boxed{
R(z)=\frac{2(1-z^2)z^g}{r(r-1)K_0}
\bigl((x-a)H'(x)+\lambda H(x)\bigr),
\qquad x=z+z^{-1}.
} \tag{7}
```

This is the needed weighted-derivative relation. Once $S$ has all its
roots on the unit circle, $H$ has all its roots in $`[-2,2]`$.
Because $`a=\sqrt3\in[-2,2]`$ and $`\lambda>0`$, Lemma 1 then proves that
$R$ also has all its roots on the unit circle.

## 3. The comparison polynomial S satisfies RH

For $`\nu=0`$, every root of $U^r$ is on the unit circle. The
[circle-insertion lemma](kernel-powers.md#2-the-circle-preserving-coefficient-multiplier)
therefore proves the assertion for $S$ immediately.

For $`\nu=1`$, all input factors except
$`1+4z/\sqrt3+z^2`$ have their roots on the circle. The same lemma gives
at most two off-circle roots of $S$. The coefficients are positive and
the polynomial is real reciprocal. A nonreal exception would require a
quartet, and a positive real zero is impossible. Thus a failure of RH
could only consist of a negative real reciprocal pair.

We exclude it by proving $`S(-1)>0`$. The beta integral gives

```math
\frac{S(-1)}{(4r+5)!}
=\int_0^1 [u(1-Au)]^r(1-2u)(1-Du)\,dt,
\quad u=t(1-t), \tag{8}
```

where $`A=2+\sqrt3`$ and $`D=2+4/\sqrt3`$.
The base $u(1-Au)$ is nonnegative on the entire interval.
On

```math
[1/8,1/4]\cup[3/4,7/8],
```

one has $`7/64\le u\le3/16`$. Since $`A<15/4`$, concavity and the two
endpoint values show $`u(1-Au)>1/20`$ there. Also $`D<13/3`$, so

```math
(1-2u)(1-Du)>\frac58\frac3{16}=\frac{15}{128}.
```

The total length of these intervals is $1/4$. Their positive contribution
to (8) is greater than $(15/512)20^{-r}$.

The integrand can be negative only if $`u>1/D>3/13`$. This region lies
in $`1/4<t<3/4`$ and has length less than $1/2$. Since $`A>11/3`$ and
$u(1-11u/3)$ decreases for $`u\ge3/13`$,

```math
0\le u(1-Au)<\frac6{169}<\frac1{20},\qquad
(1-2u)(Du-1)<\frac7{13}\frac1{12}.
```

The absolute value of the negative contribution is less than
$(7/312)20^{-r}$. Hence

```math
\frac{S(-1)}{(4r+5)!}
>\left(\frac{15}{512}-\frac7{312}\right)20^{-r}>0. \tag{9}
```

A negative reciprocal pair contributes a negative factor to the value
at $-1$, whereas the remaining circle conjugate pairs contribute positive
factors. The leading coefficient is positive. Equation (9) therefore
excludes the pair and proves RH for $S$. This argument is valid for every
integer $`r\ge0`$; the identity (3) only needs $`r\ge2`$.

The comparison argument is the positive ternary kernel proof from the
Duursma research manuscript [3], reproduced here so that the present
theorem does not depend on its unexpanded main statement.

## 4. Completion in every signed degree

For an extremal in degree $`12k+6+4\nu`$, with $`k\ge1`$ and $`\nu=0,1`$,
the established [coefficient identity](signed-type-iii.md#2-exact-coefficient-transform)
is

```math
(1+z^2)P(z/\sqrt3)
\asymp\mathcal D_{m,2m+6+4\nu}(U^mJB^\nu),
\qquad m=3k-1.
```

Choose $r=m+2=3k+1$. The right side is exactly the $R$ in (3).
Section 3 proves that $S$ has all its roots on the unit circle; Lemma 1
and (7) give the same conclusion for $R$. Dividing by the known circle
factor $1+z^2$ proves RH for $P$.

Chinen's published degree transport [2, Theorem 1.2] gives

```math
P_{12k+14}(T)=(1-3T+3T^2)P_{12k+18}(T),\qquad k\ge0.
```

The multiplier has both roots on $`|T|=1/\sqrt3`$, so the proved
$`\nu=0`$ class supplies every $`\nu=2`$ case, including degree 14.
The remaining initial degrees 6 and 10 have, after normalization and
removal of $1-3T^2$, trace polynomials $1$ and $X^2-6$ in
$X=3T+T^{-1}$. They satisfy RH directly.

This proves the theorem in all three residue classes and in every
admissible degree. The earlier first-weight bound gives uniqueness and
real coefficients, so the statement covers the module over $`\mathbb C`$.
The proof contains no essential large finite certificate.

## 5. A general quartic-Jacobian corollary

The $`\nu=0`$ identity has a useful continuous version. For any real
$`a\in[-2,2]`$, put $`U_a=1+az+z^2`$. For every integer $`m\ge0`$,

```math
\mathcal D_{m,2m+6}
\left[U_a^m(1-z^2)
       \{U_a^2+(4-a^2)z^2\}\right] \tag{10}
```

has all its roots on the unit circle. To prove this, take $r=m+2$ and
$`S=\mathcal D_{r,2r}(U_a^r)`$ in the same calculation. Equation (7)
holds with $`\lambda=r+1/2`$ and this arbitrary $a$. Circle insertion and
Lemma 1 apply also at $`a=\pm2`$, with multiplicities.

The residual in (10) is the quartic-Jacobian expression already recorded
in the earlier note. The new identity supplies the missing root-location
theorem for that expression, rather than treating its nonreal input
quartic as an arbitrary exception.

## Verification and references

Run from the repository root with assertions enabled:

```sh
uv run --with sympy==1.14.0 python research/further-conjectures/verify_signed_type_iii_completion.py
```

The [verifier](verify_signed_type_iii_completion.py) checks (6) with
indeterminate $r$, checks the continuous $a$ identity symbolically,
compares the complete factorial transforms and trace derivative,
reconstructs actual signed extremals independently from their defining
zeta identity, and verifies the positive-integral constants. Its finite
root counts are consistency checks; Lemmas 1--2 and (9) provide the
unbounded-degree proof. The run is archived in
[signed-type-iii-completion.txt](logs/signed-type-iii-completion.txt).

1. K. Chinen, *Zeta functions for formal weight enumerators and the
   extremal property*, Proc. Japan Acad. Ser. A **81** (2005), 168--173,
   Section 4, p. 172. [DOI](https://doi.org/10.3792/pjaa.81.168).
2. K. Chinen, *On some families of invariant polynomials divisible by
   three and their zeta functions*, Math. J. Okayama Univ. **63** (2021),
   175--182, Theorems 1.1--1.2 and Proposition 4.
   [Publisher PDF](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf).
3. C. D. Long, *Duursma's Riemann hypothesis for extremal weight enumerators
   in the four classical Gleason rings*,
   Hexagon preprint **2612.00495v1** (2026), Section 5 (the ternary family).
   [Versioned preprint](https://hexagonmath.org/2612.00495v1).

The new transform identity and weighted-derivative application were
developed in this fourth pass. The older partial notes and their logs
are retained as historical records; the present theorem supersedes
their unresolved C04 status. Internal audits do not constitute external
refereeing or a claim of publication priority.
