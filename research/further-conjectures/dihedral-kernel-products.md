# A general dihedral kernel-product theorem

Research date: December 6, 2026 (America/New_York).

**Status.** The theorem below gives a new unbounded family of reduced-zeta
RH results and proves that every separate kernel summand in the C25--C27
differential reduction has its transformed zeros on the critical circle.
It does **not** prove RH for their residual linear combinations. C25--C27
remain partially resolved.

## 1. The theorem and its normalization

Let $`\ell\ge3`$ and let $j$ be an integer with $`1\le j<\ell/2`$. Put

```math
\theta=\frac{j\pi}{\ell},\qquad a=\tan^2\theta,\qquad
q=1+a,\qquad s=\sqrt q,
```

```math
G=x^2+ay^2,\qquad
F=\frac{(x+i\sqrt a\,y)^\ell+(x-i\sqrt a\,y)^\ell}{2},
```

```math
A=\frac{(x+i\sqrt a\,y)^\ell-(x-i\sqrt a\,y)^\ell}
         {2i\ell\sqrt a}.
```

Thus $`A=x^{\ell-1}y+\cdots`$, $`F=x^\ell+\cdots`$, and
$`F^2+\ell^2aA^2=G^\ell`$. For $`0\le c\le1`$ write

```math
K_c=G^\ell-c\ell^2aA^2=(1-c)G^\ell+cF^2.
```

**Theorem.** Choose integers $`m,h,v,w\ge0`$ and real numbers
$`c_1,\ldots,c_w\in[0,1]`$. Set

```math
W=A^mF^hG^v\prod_{i=1}^w K_{c_i},\qquad
n=\ell(m+h+2w)+2v,\qquad N=n-2m.
```

The substitution $`W(1+t,t)=t^m f_0(t)`$ has $`\deg f_0=N`$, with nonzero
constant and leading coefficients. Every zero of

```math
\mathcal Z_W(T)=\sum_{b=0}^N
 \frac{[t^b]f_0(t)}{\binom n{m+b}}T^b \tag{1}
```

has modulus $q^{-1/2}$.

For $`m\ge2`$, (1) uses Chinen's reduced-zeta normalization, extended here
from his integer parameter domain $`q\ge2`$ to the present real parameters
$`q>1`$:

```math
\mathcal Z_W(T)=(q-1)\frac{P_{W,q}(T)}{(1-T)(1-qT)}
```

The defining coefficient identity and degree bound in Section 2 justify
this extension for a kernel polynomial with no $x^n$ term. In particular,
the theorem is an RH assertion for that **reduced** object. The removed roots $1,1/q$
are not on the critical circle. It is not an RH assertion for the
unreduced $`P_{W,q}`$ or for a normalized extremal weight enumerator.

The coefficient-transform assertion (1) remains valid for $m=0,1$.
For these two values no identification with Chinen's reduced-zeta
definition is claimed. This distinction is useful for the first cases
of the differential reductions, where the extracted kernel exponent
can be one.

There is no parity restriction on $`\ell,m,h,v`$ and no coprimality
requirement on $`j,\ell`$. The case $N=0$ is a nonzero constant.

### Scope beyond the preceding kernel theorem

At $`(\ell,j)=(4,1)`$, $G=x^2+y^2$ and
$A=xy(x^2-y^2)$. Moreover

```math
K_{1/4}=\frac34G^4+\frac14F^2=x^8+14x^4y^4+y^8.
```

Thus the binary product family in
[kernel-powers.md](kernel-powers.md) is included. The present theorem
also permits arbitrary powers of $F$, every factor $`K_c`$ with
$`0\le c\le1`$, all other harmonic orders, and every higher-angle embedding
$`1\le j<\ell/2`$. These are genuine extensions of that repository theorem.
The separate ternary kernel $y(x^3-y^3)$ from the preceding note is not
being reclassified as one of these harmonic forms.

## 2. The coefficient transform is the reduced zeta object

The form $A$ has a simple factor $y$. It also has a simple factor $x-y$:
$`\ell\theta=j\pi`$, so $A(1,1)=0$, and its harmonic linear factors are
distinct. The forms $F$ and $G$ do not vanish at $(1,1)$. Neither does
$`K_c`$, since there $`K_c=G^\ell>0`$. Hence the stated degree and nonzero
end coefficients of $`f_0`$ follow.

For $`m\ge2`$, define
$`P_{W,q}=(1-T)(1-qT)\mathcal Z_W/(q-1)`$. Its degree is
$`N+2\le n-m`$. Substituting $(x,y)=(1+t,t)$ in the defining identity gives

```math
[T^{n-m}]\mathcal Z_W(T)(t+T)^n=t^m f_0(t)=W(1+t,t).
```

The coefficient of $t^{m+b}$ on the left is exactly
$`\binom n{m+b}[T^b]\mathcal Z_W`$. Homogeneity then gives the identity in
both original variables. This proves the claimed normalization.

It remains to locate the zeros of (1). Define

```math
\mathcal D_{m,N}\left(\sum_b a_bz^b\right)
 =\sum_b(m+b)!(m+N-b)!a_bz^b,
\qquad f(z)=f_0(z/s).
```

Since $n=2m+N$,

```math
\mathcal Z_W(z/s)=\mathcal D_{m,N}f(z)/n!. \tag{2}
```

## 3. The Mellin residual has only negative roots

Factors with $`c_i=0`$ can first be absorbed into $G^v$. Assume the remaining
$`c_i`$ are positive, and write $d=h+2w$. Let $`\eta=e^{i\theta}`$ and
$`L_\pm(z)=1+\eta^{\pm1}z`$. At
$(x,y)=(1+z/s,z/s)$,

```math
G=L_+L_-,\qquad F=\frac{L_+^\ell+L_-^\ell}{2},\qquad
A=\frac{L_+^\ell-L_-^\ell}{2i\ell\sqrt a}.
```

On putting $`u=L_+/L_-`$, the numerator becomes, up to a nonzero constant,

```math
L_-^n H(u),\qquad
H(u)=u^v(1-u^\ell)^m B(u^\ell), \tag{3}
```

where

```math
B(t)=(1+t)^h\prod_{i=1}^w
 \left\{\frac{c_i}{4}+\left(1-\frac{c_i}{2}\right)t
                    +\frac{c_i}{4}t^2\right\}. \tag{4}
```

Every quadratic factor, after division by its positive constant, is
$`1+(4/c_i-2)t+t^2`$. Since $`4/c_i-2\ge2`$, its roots are negative real
numbers, with a possible repeated root at $-1$. Thus

```math
B(t)=b_0\prod_{i=1}^{d}(1+\alpha_i t),
\qquad b_0>0,\quad \alpha_i>0. \tag{5}
```

For $`B(t)=\sum_{b=0}^d b_bt^b`$, put

```math
M(y)=\sum_{b=0}^d b_b(y)_b(y+m+1+b)_{d-b}. \tag{6}
```

The discrete root-location lemma in
[kernel-powers.md, §5](kernel-powers.md#5-the-residual-mellin-polynomial-has-simple-real-roots)
shows that all $d$ roots of $M$ are simple and belong to $(-m-d,0)$.
The lemma applies to repeated factors in (5) as well. Its proof uses the
exact recurrence, on adjoining a factor $`1+\alpha t`$,

```math
M_{\mathrm{new}}(y)=(y+m+d+1)M(y)+\alpha yM(y+1).
```

The signs at the old roots and their translates by $-1$ give strict
interlacing and spacing greater than one. This establishes the root
location in every degree $d$; no finite root scan is used.

## 4. All Euler factors are admissible

For completeness, the coefficient transform and the decay bookkeeping
are given for general $`\ell,j`$.
The beta integral for (2), followed by $`u=L_+/L_-`$, gives a rational
function proportional to

```math
S(x)=\int_1^{e^{2i\theta}}
 \frac{H(u)}{(1-\bar\eta xu)^{n+2}}\,du,
\qquad x=\frac{\eta-z}{1-\eta z}. \tag{7}
```

The numerator degree is $`v+\ell(m+d)\le n`$. Therefore this rational
differential has zero residue at its only possible finite pole and has
a rational primitive. The contour may be deformed through zero in the
convergence region and then continued rationally. Because
$`e^{2i\ell\theta}=1`$, the Taylor coefficient of $x^b$ is proportional to

```math
\sin((v+b+1)\theta)\binom{n+1+b}{b}
\int_0^1 t^{v+b}(1-t^\ell)^mB(t^\ell)\,dt.
```

With $`y=(v+b+1)/\ell`$, the last integral equals

```math
\frac{m!}{\ell}\frac{M(y)}{(y)_{m+d+1}}.
```

The denominator cancels the distinct factors indexed by

```math
\mathcal A=\{v+1+\ell b:0\le b\le m+d\}
\subseteq\{1,\ldots,n+1\}.
```

Their maximum is $n+1-v$. If $`E=x\,d/dx`$ and
$`J=\{1,\ldots,n+1\}\setminus\mathcal A`$, we obtain

```math
S(x)\propto
M\left(\frac{E+v+1}{\ell}\right)
\prod_{t\in J}(E+t)s_v(x), \tag{8}
```

```math
s_v(x)=\frac{\sin((v+1)\theta)-x\sin(v\theta)}{D_\theta(x)},
\qquad D_\theta(x)=1-2\cos\theta\,x+x^2>0\quad(x\in\mathbb R).
```

The seed has a real linear or nonzero constant numerator. Its two poles
are nonreal and do not cancel. Its Laurent expansion is

```math
s_v(x)=\sum_{b\ge1}\sin((b-v-1)\theta)x^{-b}. \tag{9}
```

Apply the integer factors in increasing order. Before $E+t$ is applied,
every Laurent coefficient of index below $t$ has vanished. A previous
factor killed it, or its index is in $`\mathcal A`$ and the sine in (9) is
$`\sin(b\ell\theta)=\sin(bj\pi)=0`$. Thus the current decay order is at
least $t$.

The real Euler lemma states that, for $`0<t`$ at most the current decay
order, $(E+t)$ preserves real-rootedness of the numerator of a rational
function whose only poles are the two roots of a positive quadratic.
It follows by Rolle's theorem on the two real half-lines, with the
boundary case obtained by a limit. The proof in
[kernel-powers.md, §3](kernel-powers.md#3-a-real-rootedness-lemma-for-euler-differentiation)
uses only positivity of the quadratic and therefore applies to
$`D_\theta`$ without change. Pole persistence follows from evaluation of
the numerator at either simple root of $`D_\theta`$.

After all integer factors, the decay order is at least $n+2$.
Every root $`\rho`$ of (6) contributes an Euler shift

```math
v+1-\ell\rho\in(v+1,n+1-v)\subset(0,n+2).
```

These remaining factors are all strictly below the current decay order,
so they preserve that order and the real-rooted numerator. Consequently
all finite zeros of $S$ are real.

Finally the exact projective identity is

```math
D_\theta(x)^{n-m+1}S(x)
\propto(1-\eta x)^N
 \mathcal D_{m,N}f\left(\frac{\eta-x}{1-\eta x}\right). \tag{10}
```

The two nonreal roots of $`D_\theta`$ do not introduce zeros on the right,
because the constant and leading coefficients of the transformed
polynomial are nonzero. The real projective line maps onto $`|z|=1`$;
the point at infinity maps to a point of that circle. Equation (10)
therefore proves the theorem, including possible degree loss at infinity.

## 5. Consequence for the remaining extremal families

For the negative extremals in C25--C27, the established differential
identity is

```math
H=A^mFG^rJ(G^\ell,A^2),\qquad
J(U,V)=\sum_{i=0}^{s}\gamma_i U^{s-i}V^i,
\qquad s=\frac{\ell-4}{2}.
```

Every separate summand is

```math
\gamma_i A^{m+2i}F G^{r+\ell(s-i)}.
```

The theorem proves full circle support for its own coefficient transform.
When the common first-weight index $m$ is used instead, its contribution
to the common transform has a factor $T^{2i}$; its remaining zeros are
on the critical circle. The central support interval of its coefficients
has shrunk by $2i$ at each end.

This does not prove circle support for the sum. The coefficients
$`\gamma_i`$ are not restricted to a common positive sign, and no common
interlacing theorem for these differently indexed transforms is proved
here. The full transform must in fact contain the fixed off-circle
factor $E$ from
[small-parameter-rh-attempts.md](small-parameter-rh-attempts.md), so it
cannot itself be circle-rooted. The desired conclusion would be circle
support after precisely that fixed factor is removed.

There is a useful exact limitation of the product approach. The actual
residual $J$ cannot factor, up to a nonzero scalar, entirely into factors

```math
G^\ell-c_i\ell^2aA^2\qquad(0\le c_i\le1).
```

Otherwise the theorem would force its full transform to have only circle
zeros, contradicting the prescribed off-circle roots of $E$. This is an
all-degree obstruction to placing the residual in this product class.
It is not a counterexample to RH of the original extremals.

The first residual range has $m=1$, where the coefficient-transform part
of the theorem applies directly. For all later cases $`m\ge3`$, the reduced
zeta interpretation applies as well. Thus no initial-degree exception is
hidden in this application.

## Verification and references

The independent checks in
[verify_dihedral_kernel_products.py](verify_dihedral_kernel_products.py)
construct the original harmonic forms, expand their products, construct
(1), and verify the defining coefficient identity in the original weight
coefficients. They then check functional equations and exhaust the degree
by rigorous circle sign counts. The cases include both degree parities,
$m=0,1,2$, arbitrary-sign MacWilliams behavior at higher-angle embeddings,
and mixed product factors, in particular orders 8, 10, and 12.
The [run log](logs/dihedral-kernel-products.txt) records the finite checks;
the proof above supplies every unbounded quantifier.

1. K. Chinen, *Formal weight enumerator のゼータ関数とその Riemann 予想*,
   RIMS Kôkyûroku **1476** (2006), 233--239, especially the reduced
   normalization on p. 236 and the kernel/product assertions on pp. 237--238.
   [Publisher PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf).
2. This project, [*Chinen's 2006 kernel-power conjecture and the two product
   families*](kernel-powers.md), the discrete Mellin root-location lemma,
   real Euler lemma, and beta-transform framework.
3. This project, [*The five small-parameter anti-invariant RH
   observations*](small-parameter-rh-attempts.md), the exact residual
   differential identity and its fixed extra factor.

The novelty asserted here is the stated extension of this repository's
previous theorem. No claim of an exhaustive literature-priority search
for the generalized product family is made.
