# Quartic ladders and an exact positive source-space Gram identity

**Status.** The identities and positive inner products in Sections 1--5
are proved algebraically in every indicated degree. They apply to all
eight actual auxiliary source families. They do **not** yet prove the
mixed trace-residue inequality. Section 6 states the missing link exactly.

The symbolic verifier is [verify_quartic_gram.py](verify_quartic_gram.py); it uses SymPy only
and makes no numerical zero-location tests.

## 1. Forms and conventions

Use the original homogeneous coordinates of the repository and put

$$
F=x(x^3-y^3),\qquad H=2y(x^3+y^3/8),\qquad A=FH/2.
$$

Put $G=x^6+5x^3y^3/2-y^6/8$ and $B=F^3-H^3$. These satisfy

$$
G^2=F^3+H^3,\qquad B=F^3-H^3.
$$

For homogeneous forms define the unnormalized transvectant

$$
(P,W)_r=\sum_{j=0}^r(-1)^j\binom rj
 (\partial_x^{r-j}\partial_y^jP)
 (\partial_x^j\partial_y^{r-j}W).
$$

Direct identities are

```math
\mathrm{Hess}\,F=-36H,\quad
\mathrm{Hess}\,H=-36F,\quad
(F,H)_1=8G,
```

$$
(F,H)_2=(F,H)_3=0,\qquad (F,H)_4=432.
$$

On the binary forms of degree $L$ define

$$
U_L W=(F,W)_2,\quad V_LW=(H,W)_2,\quad
\mathcal J_{A,L}W=(A,W)_4.
$$

All three operators preserve homogeneous degree.

## 2. Exact anticommutator

For every integer degree $L\ge0$,

$$
\boxed{
\mathcal J_{A,L}
=\frac{35}{12}(U_LV_L+V_LU_L)
 -21L(L-1)(L+2)(L+3)I.}
\tag{1}
$$

One direct proof uses affine coordinates. For a quartic $f(t)$, the
second-transvectant operator on homogeneous weight $L$ is

$$
\mathcal U_{L,f}
=12f\partial_t^2-6(L-1)f'\partial_t+L(L-1)f''.
$$

Take $f=1-t^3$, $h=2t+t^4/4$, and $a=fh/2$. Compose the two
second-order operators and compare the five differential coefficients
with the displayed fourth-transvectant operator from the pencil note.
Every coefficient in (1) agrees as a polynomial in symbolic $L,t$.
The accompanying verifier performs precisely these five identities.

## 3. Positive Fischer form, with the normalization fixed

In the **original coordinates**, give binary forms of degree $L$ the
positive Hermitian inner product in which

$$
e_j=x^{L-j}y^j,\qquad
\langle e_i,e_j\rangle
=\delta_{ij}\frac{2^j}{\binom Lj}.
\tag{2}
$$

Then

```math
\boxed{U_L^*=V_L.}\tag{3}
```

For an elementary verification, with nonexistent indices omitted,

$$
U_Le_j=12j(j-1)e_{j-2}
 +6(L-j)(2j-L+1)e_{j+1},
$$

$$
V_Le_j=12j(2j-L-1)e_{j-1}
 +3(L-j)(L-j-1)e_{j+2}.
$$

The weight ratios in (2) give the adjoint equality term by term.
Consequently (1) gives the positive Gram identity

```math
\boxed{
\langle W,\mathcal J_{A,L}W\rangle
 +21L(L-1)(L+2)(L+3)\|W\|^2
=\frac{35}{12}(\|U_LW\|^2+\|V_LW\|^2)\ge0.}
\tag{4}
```

There is a useful normalization check. Under $y=\sqrt2Y$, the forms
become $\widetilde F=X^4-2\sqrt2XY^3$ and
$\widetilde H=2\sqrt2X^3Y+Y^4$, which are Hermitian star conjugates.
The standard Fischer weights are then $1/\binom Lj$. However the
transvectants also rescale: the original $U,V$ become one half of the
tilde operators, and the original $\mathcal J_A$ becomes one quarter
of the tilde operator. Thus the scalar in the entirely tilde-coordinate
version of (1) is $84L(L-1)(L+2)(L+3)$, not 21.

## 4. Quartic ladders, including the odd $G$ sector

Let $`\delta\in\{0,1\}`$, let $a,b$ be nonnegative integers, and put
$L=4(a+b)+6\delta$. Then

```math
\boxed{\begin{aligned}
U_L[G^\delta F^aH^b]
={}&-24a(2a+4b+1+6\delta)
 G^\delta F^{a-1}H^{b+1}\\[0pt]
&+48b(b-1)G^\delta F^{a+2}H^{b-2},
\end{aligned}}\tag{5}
```

and

```math
\boxed{\begin{aligned}
V_L[G^\delta F^aH^b]
={}&-24b(2b+4a+1+6\delta)
 G^\delta F^{a+1}H^{b-1}\\[0pt]
&+48a(a-1)G^\delta F^{a-2}H^{b+2}.
\end{aligned}}\tag{6}
```

A term whose coefficient vanishes is omitted; no negative power is then
present in the identity. The verifier proves both formulas for symbolic
$a,b$, separately for $\delta=0,1$, by using the logarithmic first
and second derivatives of $G^\delta F^aH^b$.

Fix $N=a+b$ and use the linearly independent basis

$$
v_b=G^\delta F^{N-b}H^b,\qquad 0\le b\le N.
$$

Equations (1), (5), and (6) imply that $\mathcal J_{A,L}$ preserves
each subspace with $b$ in one residue class modulo 3 and is tridiagonal
there. Writing $a=N-b$, its off-diagonal coefficients are

$$
\boxed{
v_b\longmapsto
-6720a(a-1)(a-2)(2a+4b+3+6\delta)v_{b+3},}
\tag{7}
$$

$$
\boxed{
v_b\longmapsto
-6720b(b-1)(b-2)(2b+4a+3+6\delta)v_{b-3}.}
\tag{8}
$$

Every interior pair of opposite off-diagonal coefficients has positive
product. In fact, a positive diagonal inner product making the block
self-adjoint has weights

```math
\boxed{
w_b=\frac{1}{\displaystyle
\binom Nb\,
\Gamma\!\left(\frac{2N-b+3/2+3\delta}{3}\right)
\Gamma\!\left(\frac{N+b+3/2+3\delta}{3}\right)}.}
\tag{9}
```

Multiplying all weights in a block by the same positive constant is
immaterial. The required ratio is

$$
\frac{w_{b+3}}{w_b}
=\frac{(b+1)(b+2)(b+3)(4a+2b-3+6\delta)}
 {a(a-1)(a-2)(2a+4b+3+6\delta)}.
$$

This follows from $\Gamma(z+1)=z\Gamma(z)$, and equals the reverse
matrix coefficient divided by the forward one. All gamma arguments in
(9) are positive. Thus these are genuine real symmetric Jacobi blocks
after diagonal rescaling. Their spectra, after adding the scalar in
(4), are nonnegative by the original positive Fischer form.

Every one of the eight actual source families is covered. Write
$\nu=2r+\delta$, $`r,\delta\in\{0,1\}`$. Then

$$
A^MG^\nu B^\epsilon
=2^{-M}G^\delta F^MH^M
 (F^3+H^3)^r(F^3-H^3)^\epsilon.
\tag{10}
$$

Here $N=2M+3r+3\epsilon$, and the vector is supported on at most
three consecutive positions of the relevant modulo-3 lattice.
The other member of the actual pencil is

$$
A^{M-3}G^{\nu+4}B^\epsilon
=2^{3-M}G^\delta F^{M-3}H^{M-3}
 (F^3+H^3)^{r+2}(F^3-H^3)^\epsilon.
$$

It has the same $N$, lies in the same block $b\equiv M\pmod3$, and
is supported on at most five consecutive lattice positions. This places
both actual sources in the positive source-space setting, without
identifying their trace quotient with a spectral quotient of that block.

## 5. Dual quartics in the trace chart

Let $q=3/2$, $Y=qT+1/T$, $Z=qT-1/T$, so that
$Z^2=Y^2-6$. Write $F_d(T)=F(1-T,-T)$, and similarly for the
other forms. Direct substitution gives

```math
T^{-2}F_d=\tfrac12[(Y-3)^2-(Y-2)Z],\qquad
T^{-2}H_d=\tfrac12[(Y-3)^2+(Y-2)Z].
\tag{11}
```

On the RH interval, take $Z=i\sqrt{6-Y^2}$; the two expressions are
complex conjugates. With $e(Y)=Y^2-9Y/2+21/4$ and
$Q=(Y-5/2)e(Y)$, one obtains

$$
T^{-4}A_d=-Q(Y)=\tfrac12|T^{-2}F_d|^2>0,
$$

$$
T^{-3}G_d=\tfrac12(Y-3)K_0(Y),\qquad
T^{-6}B_d=-\tfrac14(Y-2)Z R_4(Y),
\tag{12}
$$

$$
K_0=2Y^2-6Y+3,\qquad
R_4=4(Y-5/2)^4+10(Y-5/2)^2+1/4>0.
$$

These give an additional exact explanation of the sign-change factor
$K_0$. They do not identify a positive trace-residue measure.

## 6. The remaining Gram target

Cancel the known common quadratic when $\nu=3$, and let
$\mathcal A$ be monic of degree $d$. Conditional on its roots being
distinct and real, put

```math
R(Y)=\mathrm{rem}_{\mathcal A}[-K_0(Y)\mathcal H(Y)].
```

The desired mixed residue law is exactly positive definiteness of the
$d\times d$ Bezoutian whose polynomial kernel is

$$
\boxed{
\mathcal B(X,Y)
=\frac{\mathcal A(X)R(Y)-\mathcal A(Y)R(X)}{X-Y}.}
\tag{13}
$$

Indeed, evaluation at the distinct roots $\alpha_i$ diagonalizes the
kernel by an invertible Vandermonde congruence. Its diagonal values are

$$
\mathcal A'(\alpha_i)R(\alpha_i)
=-K_0(\alpha_i)\mathcal H(\alpha_i)\mathcal A'(\alpha_i).
$$

They are positive precisely when
$`K_0(\alpha_i)\mathcal H(\alpha_i)/\mathcal A'(\alpha_i)<0`$.

What is not proved is an identity expressing (13) as a positive Gram
form built from (4), the Jacobi blocks, or the common gamma kernel.
Positive definiteness of an operator on the source coefficient space
does not, without such an identification, give pointwise signs for the
inverse-binomial trace residues. No inference of that kind is made here.

## Reproduction

From the repository root:

```sh
uv run --python 3.12 --with sympy==1.14.0 q-3-2/verify_quartic_gram.py
```

The [recorded output](../audit/quartic-gram-verification.txt) contains the
result and the verifier's SHA-256 hash. All identities are checked with
symbolic degree parameters; the program refuses optimized Python.
