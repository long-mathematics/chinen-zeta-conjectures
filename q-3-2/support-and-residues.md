# Root support and mixed residues: an exact positive-matrix target

**Status, December 5, 2026.** The equivalence below is proved without assuming
real-rootedness. Positive definiteness of the two matrices for the actual
auxiliary family is **not proved in unbounded degree**. Consequently the
auxiliary support and mixed residue-sign hypotheses, and both all-degree
$q=3/2$ RH assertions, remain open. The endpoint hypotheses were already
proved by the [uniform endpoint theorem](endpoint-signs.md).

## 1. The actual auxiliary pair

Use the normalization of the [conditional closure note](uniform-closure.md).
For $k\ge2$, put $M=3k-1$, and let $`\nu\in\{0,1,2,3\}`$ and
$`\epsilon\in\{0,1\}`$. The source forms are

$$
W_A=A^M G^\nu B^\epsilon,\qquad
W_H=A^{M-3}G^{\nu+4}B^\epsilon.
$$

Their normalized trace polynomials are $\mathcal A,\mathcal H$.
When $\nu=3$, first cancel the common factor
$Y^2-3Y+3/2$ from both polynomials. This cancellation is essential before
discussing simple poles. In the rest of this note $\mathcal A,\mathcal H$
denote this canceled pair. Set

$$
\ell=-\sqrt6,\qquad r=\rho_+=\frac{3+\sqrt3}{2},\qquad
K_0(Y)=2Y^2-6Y+3,
$$

```math
R(Y)=\mathrm{rem}_{\mathcal A}[-K_0(Y)\mathcal H(Y)].
\tag{1}
```

The two missing hypotheses assert that $\mathcal A$ has distinct roots
$\alpha$ in $(\ell,r)$ and that

$$
\frac{R(\alpha)}{\mathcal A'(\alpha)}
=-K_0(\alpha)\frac{\mathcal H(\alpha)}{\mathcal A'(\alpha)}>0.
\tag{2}
$$

This strict inequality also excludes $\alpha=\rho_-$, since $K_0(\rho_-)=0$.

## 2. Two localized Bezoutians are sufficient and necessary

Let $A_0$ be any monic real polynomial of degree $d\ge1$, and let $R_0$
be real of degree less than $d$. For a polynomial $S$ of degree less than
$d$, define the symmetric coefficient matrix $\mathrm{Bez}(A_0,S)$
by

```math
v(X)^{\mathsf T}\,\mathrm{Bez}(A_0,S)v(Y)
=\frac{A_0(X)S(Y)-A_0(Y)S(X)}{X-Y},
\qquad v(Y)=(1,Y,\ldots,Y^{d-1})^{\mathsf T}.
\tag{3}
```

For real $`\ell<r`$, put

```math
\begin{aligned}
B_\ell&=\mathrm{Bez}\left(A_0,
  \mathrm{rem}_{A_0}[(Y-\ell)R_0]\right),\\[0pt]
B_r&=\mathrm{Bez}\left(A_0,
  \mathrm{rem}_{A_0}[(r-Y)R_0]\right).
\end{aligned}
\tag{4}
```

**Theorem.** The following statements are equivalent:

1. $A_0$ has $d$ distinct roots in $(\ell,r)$, and
   $`R_0(\alpha)/A_0'(\alpha)>0`$ at each root.
2. Both matrices in (4) are positive definite.

In particular, two positive Gram factorizations for (4), with
$A_0=\mathcal A$ and $R_0=R$ from (1), would prove both remaining
hypotheses at once. Real-rootedness is a conclusion of the matrix criterion.

**Proof.** Suppose first that $B_\ell$ and $B_r$ are positive definite.
Linearity of polynomial remainders gives

$$
B:=\mathrm{Bez}(A_0,R_0)
=\frac{B_\ell+B_r}{r-\ell}>0.
\tag{5}
$$

A nonreal root $z$ of $A_0$ would satisfy

```math
v(z)^*Bv(z)
=\frac{A_0(\bar z)R_0(z)-A_0(z)R_0(\bar z)}{\bar z-z}=0,
```

contradicting positive definiteness. A repeated real root $\alpha$ would
likewise give

$$
v(\alpha)^{\mathsf T}Bv(\alpha)=A_0'(\alpha)R_0(\alpha)=0.
$$

Thus all roots are real and simple. At each such root, the three diagonal
kernel values in (5) and (4) are respectively

$$
A_0'(\alpha)R_0(\alpha),\qquad
(\alpha-\ell)A_0'(\alpha)R_0(\alpha),\qquad
(r-\alpha)A_0'(\alpha)R_0(\alpha).
$$

They are all strictly positive. The first gives the residue sign, and
the other two place $\alpha$ strictly between $\ell$ and $r$.

Conversely, suppose statement 1 holds. Evaluate each kernel at all pairs
of distinct roots. Off-diagonal values vanish, and the diagonal values
of the two localized kernels have the strict positive signs above.
The Vandermonde evaluation matrix is invertible, so this diagonalization
by congruence proves that both matrices are positive definite. $\square$

Remainder reduction in (4) is part of the definition. An arbitrary
polynomial multiple of $A_0$ cannot simply be added to the second
argument of (3) while leaving the kernel unchanged.

## 3. What must still connect the source forms to these matrices

The [quartic-operator identity](quartic-gram.md) proves, in the positive
source Fischer space,

```math
U_L^*=V_L,\qquad
\mathcal J_{A,L}+21L(L-1)(L+2)(L+3)I
=\frac{35}{12}(U_L^*U_L+U_LU_L^*)\ge0.
```

This does not identify either matrix in (4) with a Gram matrix. A useful
completion would give explicit linear maps $C_\ell,C_r$ and positive
inner-product matrices $G_\ell,G_r$ such that

```math
B_\ell=C_\ell^*G_\ell C_\ell,
\qquad B_r=C_r^*G_r C_r,
```

with both $C_\ell$ and $C_r$ injective. No such factorization is established
here. The distinction matters because positivity on a source space does
not automatically survive the inverse-binomial transform as the particular
localized forms in (4).

## 4. Comparison with the recent RH arguments

The recent [Zhang exposition of the affine-line Weil II argument](https://arxiv.org/html/2611.30749v1)
uses a Fourier/Plancherel bound together with actual cohomological maps.
Künneth supplies tensor powers of an eigenvalue, and a geometric
injection into a space with a uniform weight estimate permits taking
arbitrarily high roots of the bound. A reciprocal functional equation
and a positive source norm alone do not supply those maps.

For example, the base source $A^M$ has a transformed polynomial of degree
$6M$. The tensor power of order $j$ of its companion space has dimension
$(6M)^j$,
whereas the transform of $A^{Mj}$ has degree $6Mj$. Thus ordinary source
powers cannot realize the tensor-power injection used in that argument.
A separate spectral construction would be necessary.

The [Rubinstein outline of the shortened classical RH proof](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf)
also motivates using positive Gram forms, but its theta constructions,
norm estimates, and arithmetic comparison do not identify the matrices
in (4). The two localized Bezoutians give a precise algebraic place where
an analogous positivity argument would have to act in this problem.

These comparisons do not prove either missing hypothesis. The additional
[rational polar preservation theorem](rational-polar-preserver.md) is a
valid all-degree theorem, but the proposed weighted Euler certificate
for applying it to the octic residual is false at $m=200$.
