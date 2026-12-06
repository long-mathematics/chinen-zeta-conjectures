# Signed Type III: exact reduction and a bounded exceptional set

**Status: partial, not an all-degree RH proof.** This note proves an exact
coefficient transform, isolates the remaining root-location question, and
proves an all-degree bound on the number and type of possible exceptions.
The accompanying rational-arithmetic verifier certifies the finite initial
range stated below. No counterexample has been found in that range.

**December 6 update:** the [real-zero completion](signed-type-iii-real-support.md)
now excludes every additional real zero in the remaining degree class as
well. In every class the forced real roots are simple and at most four
off-circle zeros can remain, forming a single nonreal quartet. The
all-degree RH assertion is still open.

## 1. The question and its published prerequisites

Write

```math
 G=x^4+8xy^3,\qquad C=x^6-20x^3y^3-8y^6.
```

The signed Type III family is

```math
 C\,\mathbb C[G,C^2],\qquad q=3.
```

Its normalized members have MacWilliams sign minus and weights divisible
by three. Chinen's final 2005 paper, Section 4, p. 172, defines this family
and reports that computer experiments support RH for its extremal members.
This is an **unnumbered numerical assertion**, not a numbered conjecture.
The paper lists the zeta polynomials at degrees 6, 10, 14, and 18. [1]

Chinen subsequently proved the sharp bound

```math
 d\le 3\left\lfloor\frac{n-6}{12}\right\rfloor+3
```

and the degree-lowering differential identity used in Section 4 below.
These are Theorems 1.1 and 1.2 of the 2021 paper. That paper proves the
bound and the transport identity; it does not prove the all-degree signed
Type III RH. [2]

Consequently the normalized extremal member in degree

```math
 n=12k+6+4\nu,\qquad k\ge0,\quad \nu\in\{0,1,2\},
```

has first nonzero weight $d=3k+3$. The relation

```math
 G^3-C^2=64\Delta,\qquad \Delta=y^3(x^3-y^3)^3
```

gives the triangular basis

```math
 C G^{3(k-j)+\nu}\Delta^j,\qquad 0\le j\le k.
```

After setting $x=1$, $Y=y^3$, its $j$-th element begins with
$Y^j$. Therefore successive cancellation determines one normalized
extremal member, with real rational coefficients. The sharp bound ensures
that its coefficient at weight $3k+3$ does not also vanish.

The zeta degree and functional equation are

```math
 \deg P=6k+4\nu+2=2g,
 \qquad
 P(T)=-3^gT^{2g}P(1/(3T)).
```

In particular $`1-3T^2\mid P(T)`$. The two forced real roots are on the
critical circle; they are not exceptional zeros.

## 2. Exact coefficient transform

For $`k\ge1`$, put

```math
 m=3k-1,\qquad N=2m+6+4\nu,
 \qquad
 \mathcal D_{m,N}\left(\sum_{j=0}^N f_jz^j\right)
 =\sum_{j=0}^N(m+j)!(m+N-j)!f_jz^j.
```

Define

```math
 U(z)=1+\sqrt3z+z^2,
 \quad
 B(z)=(1+z^2)(1+4z/\sqrt3+z^2),
```

```math
 C_*(z)=(1-z^2)(U(z)^2+z^2).
```

Then, up to one nonzero constant independent of $z$,

```math
 \boxed{\ (1+z^2)P(z/\sqrt3)
  \asymp\mathcal D_{m,N}\bigl[U(z)^m B(z)^\nu C_*(z)\bigr].\ }
 \tag{2.1}
```

### Proof

Use the differential symbol and covariant

```math
 L(X,Y)=Y(8X^3-Y^3),\qquad A(x,y)=y(x^3-y^3).
```

They have the same covariance properties as in the invariant ternary
coefficient transform in the Duursma reference paper. Since the enumerator
has MacWilliams sign minus, $`L(\partial_x,\partial_y)W`$ has that same
sign. Its first possible $y$-weight is $d-4=m$; covariance transfers
this multiplicity to every line in the orbit of $y=0$. Thus
$`A^m\mid L(\partial_x,\partial_y)W`$. This divisibility is also
Chinen's Proposition 4 in the 2021 paper. [2]

The quotient has degree

```math
 n-4-4m=6+4\nu.
```

It is a signed Type III member. Since $`4\nu<12`$, that homogeneous
space is spanned by $`CG^\nu`$. The lowest nonzero coefficient of the
differentiated enumerator comes from its first nonzero weight and cannot
cancel. Hence

```math
 L(\partial_x,\partial_y)W\asymp A^mCG^\nu.
```

Direct substitution gives

```math
 L(T,1-T)=-(1-T)(1-3T)(1+3T^2),
```

```math
 A(1+w,w)/w=1+3w+3w^2,
```

```math
 G(1+w,w)=(1+3w^2)(1+4w+3w^2),
```

```math
 C(1+w,w)=(1-3w^2)(1+6w+18w^2+18w^3+9w^4).
```

Applying the differential operator to the defining zeta identity, then
putting $(x,y)=(1+w,w)$, therefore yields

```math
 \sum_j\binom{n-4}{m+j}[T^j]\bigl((1+3T^2)P(T)\bigr)w^j
 \asymp (1+3w+3w^2)^mC(1+w,w)G(1+w,w)^\nu.
```

Here $n-4=2m+N$. Dividing the $j$-th coefficient by the binomial
coefficient is, up to a common scalar, precisely $`\mathcal D_{m,N}`$.
Setting $`w=z/\sqrt3`$ proves (2.1).

## 3. An all-degree exceptional-zero bound

**Proposition (with the December 6 completion).** In every admissible
degree, the extremal signed Type III zeta polynomial has at most four
zeros off its critical circle, counted with multiplicity. They must be
nonreal, so a failure of RH consists of exactly one nonreal
reciprocal-conjugate quartet. The forced real roots $`T=\pm1/\sqrt3`$
are simple.

The direct circle count below first gives four exceptions in the
$`6,2\pmod{12}`$ classes and six in the $`10\pmod{12}`$ class. The real-zero
argument here handles the first two classes. The
[new kernel-ratio proof](signed-type-iii-real-support.md) handles the third;
its exclusion of real exceptions reduces six to four, since any nonreal
off-circle root requires a quartet.

### Circle count

The circle-factor insertion lemma, rederived in full in
[kernel-powers.md, Section 2](kernel-powers.md), says the following: if
$`\mathcal D_{m,d}f`$ has $r$ unit-circle roots and $f$ is
self-inversive with nonzero constant term, then adjoining one
unit-circle linear factor gives at least $r+1$ such roots after the
corresponding factorial transform. The assertion includes multiplicities
and both reciprocal signs. Its proof is a direct Rolle count on the circle.

All roots of $U$, $1-z^2$, and $1+z^2$ lie on the unit circle.
The remaining quartic is

```math
 V_4(z)=U(z)^2+z^2
 =z^2\bigl((z+z^{-1})^2+2\sqrt3(z+z^{-1})+4\bigr).
```

Its trace roots are $`-\sqrt3\pm i`$, so all four of its roots are
off the unit circle. The remaining quadratic in $B$ has a negative
real reciprocal pair because $`4/\sqrt3>2`$.

For $`\nu=0`$, start with the self-reciprocal degree-four factor
$`V_4`$, then insert the $2m+2$ unit-circle factors of
$U^m(1-z^2)$. The output has at least $N-4$ unit-circle roots.
For $`\nu=1`$, start with
$`V_4(1+4z/\sqrt3+z^2)`$, of degree six, and insert the other
$2m+4$ factors. This gives at least $N-6$ circle roots.
The auxiliary factor $1+z^2$ on the left of (2.1) already has circle
roots, so these are the same exceptional-zero bounds for $P$.
The $`\nu=2`$ improvement from the naive bound of eight to four follows
from Section 4. The three $k=0$ cases follow from Section 5.

### Exclusion of additional real roots for $`\nu=0`$

This step is an exact integral argument, valid for **every** integer
$`m\ge0`$, not just $`m\equiv2\pmod3`$. Put

```math
 F(z)=U(z)^m(1-z^2)(U(z)^2+z^2),\qquad
 R=\mathcal D_{m,N}F,\quad N=2m+6,
```

and $p=2m+N+2$. For $`r>0`$, the beta integral and the substitution
$u=rt/(1-t)$ give

```math
 \frac{R(\pm r)}{(p-1)!\,r^{m+N+1}}
 =\int_0^\infty\frac{u^m F(\pm u)}{(u+r)^p}\,du.
```

Both $F(z)=-z^NF(1/z)$ and the evenness of $N$ hold. Pairing
$u$ with $1/u$ consequently gives

```math
 \frac{R(\pm r)}{(p-1)!\,r^{m+N+1}}
 =\int_0^1 u^m F(\pm u)
 \left\{\frac1{(u+r)^p}-\frac1{(1+ru)^p}\right\}\,du.
 \tag{3.1}
```

For $`0<r<1`$ and $`0<u<1`$, the expression in braces is positive.
Also

```math
 U(u)>0,\qquad U(-u)=u^2-\sqrt3u+1>0,
```

because the second quadratic has negative discriminant. Hence
$`F(u)>0`$ and $`F(-u)>0`$ on this interval. Equation (3.1) proves
$`R(r)>0`$ and $`R(-r)>0`$ for $`0<r<1`$. Anti-reciprocity excludes
real roots with absolute value greater than one. The constant term is
nonzero, so the only real roots of $R$ are $1$ and $-1$.

Differentiating the expression in braces at $r=1$ gives

```math
 -\frac{p(1-u)}{(1+u)^{p+1}}<0.
```

The other factors are positive, and the prefactor in (3.1) has no effect
on the derivative at a zero. Both endpoint roots are therefore simple.
Equation (2.1) transfers the same statements to $P$.

Real coefficients and reciprocity send every nonreal off-circle root
to its conjugate, its reciprocal-conjugate, and its reciprocal. These
four roots are distinct. Together with the bound of four, this proves
the asserted quartet alternative.

## 4. The third residue class is already reducible

Chinen's Theorem 1.2 gives, for the extremal enumerator of degree
$n=12k+6$, $`k\ge1`$,

```math
 W^*=\frac{(n-4)!}{n!}
 (\partial_x^4+\partial_x\partial_y^3)W,
```

where $`W^*`$ is extremal of degree $n-4$, and

```math
 \boxed{\ P_{n-4}(T)=(1-3T+3T^2)P_n(T).\ }
 \tag{4.1}
```

Both roots of the multiplier have modulus $`1/\sqrt3`$. Thus the
class $n=12k+14$, including degree 14, is equivalent for RH to
the next member of the class $n=12k+18$. This is a published reduction,
not a new resolution of the remaining classes. It also transfers the
four-exception bound and the real-root exclusion from Section 3.

## 5. Exact initial data and finite verification

Normalize $P$ to have constant term one. Removing its forced factor,
write

```math
 \frac{P(T)}{P(0)(1-3T^2)}
 =T^h H(3T+T^{-1}),\qquad h=3k+2\nu.
```

The first four traces are

| Degree $n$ | Trace $H(X)$ |
|---:|---|
| 6 | $1$ |
| 10 | $X^2-6$ |
| 14 | $(X^2-9)(X^2-3)$ |
| 18 | $(X+3)(X^2-3)$ |

Their roots lie strictly in $`(-2\sqrt3,2\sqrt3)`$. Each trace root
gives two critical-circle roots by solving $3T^2-XT+1=0$.

The accompanying `verify_signed_type_iii.py` independently performs:

1. Exact generator, covariance, differential-symbol, and residual
   factorization checks.
2. Triangular construction of the extremal enumerator from its invariant
   ring basis.
3. Direct solution of the defining zeta identity through coefficient
   $n-d$, including verification that the coefficients above the
   predicted zeta degree vanish.
4. Comparison of the resulting zeta polynomial with (2.1), coefficient
   by coefficient.
5. Exact reconstruction from the displayed trace substitution and
   rational Sturm counting in
   $(-34641/10000,34641/10000)$, a strict subinterval of the critical
   trace interval.
6. Verification of (4.1) both on the enumerators, using the actual
   differential operator, and on their unrescaled zeta polynomials.

The default run, completed on 2026-12-05, passed for all 33 admissible
degrees from 6 through 134. It certified 1,188 zeta roots, including the
forced endpoints, and checked 11 transport identities. This finite
certificate supports the assertion and catches sign, normalization,
and indexing errors. It does **not** settle unbounded degree.

## 6. The exact remaining obstruction

For a more direct real-polynomial formulation, put
$x=z+z^{-1}$, $`r=m+2+2\nu`$. Then

```math
 F(z)=(1-z^2)z^r h_\nu(x),
```

```math
 h_\nu(x)=(x+\sqrt3)^m\bigl((x+\sqrt3)^2+1\bigr)
             \bigl(x(x+4/\sqrt3)\bigr)^\nu.
```

Let $`U_j`$ denote the Chebyshev polynomial of the second kind. In
the basis $`U_j(x/2)`$, the trace form of the factorial transform is
diagonal, with multipliers

```math
 \lambda_j=(m+r-j)!(m+r+j+2)!,\qquad 0\le j\le r.
 \tag{6.1}
```

Indeed

```math
 (1-z^2)z^r U_j((z+z^{-1})/2)
 =z^{r-j}-z^{r+j+2},
```

and both terms receive the same factorial multiplier. At
$m=3k-1$, the transformed trace has a forced factor $x$, coming
from $1+z^2$ in (2.1). The signed Type III RH is exactly the assertion
that, after this forced factor is removed, every trace root lies in
$`[-2,2]`$.

The obstacle is specific: the input quadratic
$`(x+\sqrt3)^2+1`$ has the nonreal roots $`-\sqrt3\pm i`$.
Ordinary real-rootedness preservation or insertion of circle factors
cannot itself eliminate the possible quartet. The negative-real-root
beta-multiplier lemma in `kernel-powers.md` does not apply directly to
this quadratic. The remaining $`\nu=1`$ class has, in addition, the
trace root $`-4/\sqrt3`$ outside the critical interval.

One useful algebraic identity, verified by the program, is that the
sextic residual is a Jacobian. For

```math
 A_a(x,y)=xy(x^2+a xy+y^2),\qquad
 \mathcal H_a=\det\mathrm{Hess}(A_a),
```

```math
 \frac1{36}\,\mathrm{Jac}(A_a,\mathcal H_a)
 =(x^2-y^2)\bigl((x^2+a xy+y^2)^2+(4-a^2)x^2y^2\bigr).
```

At $`a=\sqrt3`$, this is precisely the residual occurring in (2.1).
This suggests a differential or interlacing argument, but the identity
alone supplies no root-location theorem. It is recorded as a possible
route, not a proved missing lemma.

**What remains unproved:** elimination of the possible nonreal quartet
in degrees $12k+6$ and $12k+10$. The new
[real-zero argument](signed-type-iii-real-support.md) has removed the
additional real-pair possibility in the latter class. Eliminating the
quartet in both classes would, by (4.1), settle the entire signed Type III
assertion. Neither the submitted
Types I/II/IV theorem nor the invariant ternary theorem automatically
does this.

## References and literature check

1. K. Chinen, *Zeta functions for formal weight enumerators and the
   extremal property*, Proceedings of the Japan Academy, Series A
   **81** (2005), 168–173, especially Section 4, p. 172.
   DOI: [10.3792/pjaa.81.168](https://doi.org/10.3792/pjaa.81.168).
   [Publisher PDF](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-81/issue-10/Zeta-functions-for-formal-weight-enumerators-and-the-extremal-property/10.3792/pjaa.81.168.pdf).
   The final journal article's ternary Section 4 should not be confused
   with the different, longer arXiv text titled *Zeta functions for
   formal weight enumerators and an analogue of the Mallows–Sloane bound*.
2. K. Chinen, *On some families of invariant polynomials divisible by
   three and their zeta functions*, Mathematical Journal of Okayama
   University **63** (2021), 175–182. Theorem 1.1 gives the sharp Type III
   bound; Theorem 1.2 gives (4.1); Proposition 4 gives the needed
   divisibility.
   DOI: [10.18926/mjou/60873](https://doi.org/10.18926/mjou/60873).
   [Publisher PDF](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf).
3. N. Kaneko and M. Yamagishi, *On the Riemann hypothesis for a certain
   family of formal weight enumerators*, Kyushu Journal of Mathematics
   **76** (2022), 441–450.
   DOI: [10.2206/kyushujm.76.441](https://doi.org/10.2206/kyushujm.76.441).
   Its primitive-generator classification concerns a different,
   divisible-by-two family and does not establish the signed Type III
   all-degree assertion.

Targeted searches of both search engines, the 2021 paper, and the 2022
follow-up located no verified later all-degree resolution specific to
this signed Type III question. This is a report of the literature located,
not a claim that a negative search proves the absence of any later work.
