# The remaining q=3/2 Riemann hypotheses

**Status, December 6, 2026: both all-degree RH assertions remain unresolved.**
The new signed-classical, q=4/3, and Chinen–Imamura proofs do not settle either
MacWilliams sign here.

## What is proved

The [first note](chinen.pdf) proves sharp first-weight bounds and uniqueness of
the normalized extremal enumerator in every admissible degree. With
MacWilliams sign $(-1)^\epsilon$, the first weight is

```math
d_{\max}=3\left(1+\left\lfloor\frac{n-12\epsilon}{24}\right\rfloor\right),
\qquad \epsilon\in\{0,1\}.
```

The first surviving coefficient satisfies $`(-1)^\epsilon A_{d_{\max}}>0`$.
This resolves Chinen's Conjecture 5. The separate, unnumbered RH conjecture
immediately following it remains open.

The repository's certificate through degree 2400 contains 400 invariant and
399 anti-invariant polynomials and 721,592 simple critical-circle zeros. The
December 5 audit reran the initial range through degree 240, certifying 7,352
zeros. Neither finite range establishes the unbounded-degree statement.

The [all-family circle count](all-family-circle-count.md) now extends the
[original result](face-count.pdf) for degree $24k$ to both signs and every residue.
For $n=24k+6\nu+12\epsilon$, $k\ge2$, $0\le\nu\le3$, and sign
$(-1)^\epsilon$, at least $12k-4+4\nu+6\epsilon$ of the
$18k-4+6\nu+12\epsilon$ zeta zeros lie on the critical circle, counted
with multiplicity. The remaining upper bound is $6k+2\nu+6\epsilon$
off-circle zeros; it still grows with the degree and does not prove RH.

The fourth-pass [actual-pencil local-limit theorem](actual-pencil-local-limit.md)
also applies to all eight families. It verifies the coefficient hypotheses
needed for the quartic local model and proves that all actual zeta zeros
in every fixed scaled window are eventually simple and on the circle.
A diagonal argument gives an existential growing scaled window containing
unboundedly many such zeros. This remains a local theorem; the neighborhood
in the original variable shrinks, and the complementary zeros are not controlled.

The [structural progress note](structure.pdf) adds two theorems in unbounded
degree:

- For both signs and every $k\ge0$, the extremal at
  $n=24k+18+12\epsilon$ has the zeta factor
  $9T^4-18T^3+18T^2-12T+4$. Its four roots have critical-circle arguments
  $\pm\pi/12$ and $\pm5\pi/12$ after $`z=\sqrt{3/2}\,T`$.
- Write $\nu=2r+\delta$, and put $`U=\{x(x^3-y^3)\}^3`$ and
  $`V=\{2y(x^3+y^3/8)\}^3`$. Every extremal can be written
  $W=B^\epsilon G^\delta T(U,V)$, where $T$ is symmetric of degree $2k+r$
  with every coefficient strictly positive.

The first theorem leaves the remaining zeta factor to control. The second
must be combined with extremality: the note proves that small perturbations
inside the same positive cone can have off-circle zeta zeros.

## A precise uniform target

The octic transform in each residue and sign introduces

$$
E(T)=(3T^2-6T+4)(3T^2-3T+1).
$$

Its four zeros have moduli $2/\sqrt3$ and $1/\sqrt3$, whereas the critical
radius is $\sqrt{2/3}$. It suffices to prove that these four prescribed zeros
are the only off-circle zeros of $E(T)P(T)$, uniformly in $k$ and in all eight
families. The new uniform partial count covers all eight families but still
permits a number of exceptional zeros growing with $k$.

## Why the other proofs do not close this case

The [signed-classical proof](../signed-classical/signed-classical.pdf) reduces
to residual Euler polynomials of bounded degree whose shifts are all real and
inside the required decay interval. The [q=4/3 proof](../q-4-3/chinen.pdf) uses
a quadratic residual multiplier to leave at most one off-circle reciprocal
pair; two endpoint inequalities exclude that pair.

The available q=3/2 face-coordinate multiplier has degree growing with the
parameter and can have nonreal roots. **Growth alone is not the obstruction:**
the Euler preservation lemma can be iterated arbitrarily many times when
its real-shift and decay hypotheses hold. The nonreal residual roots prevent
that direct factorization, but are not counterexamples to RH for the zeta
polynomial. The existing note also proves that a proposed second-order
transform cannot have the required all-circle input in all degrees: the
corresponding variance would tend to $-1/54$.

The remaining need is therefore a uniform zero-count argument that controls
the combined operators or otherwise proves the four-exception bound. The
current work proves neither the all-degree assertion nor its negation.

## What the whole-block approach now proves

The expanded [structural note](structure.pdf) gives an exact decomposition of
the base residual into $m+1$ terms, each with an all-real output numerator of
degree $6m$. Adjacent terms admit explicit intervals of real-root-preserving
linear combinations. The required alternating binomial sum is not covered
by those pairwise intervals.

A general extension based only on positivity of the residual is false.
For every positive even $b$, the note constructs $`M(y)=1+\delta y^b>0`$ on
the real axis such that

```math
M\!\left(\frac{X\,d/dX+1}{4}\right)\frac1{1+X^2}
```

has exactly $2b$ nonreal numerator zeros. A Rouché argument retains these
growing clusters after any fixed admissible integer Euler block. This
counterexample concerns a broad preservation claim, not the actual extremal
residual or either RH assertion.

There is also a rigorous local result at the quartic degeneracy. The function

```math
f(t)=\sum_{j\ge0}\frac{t^j}{j!\,\Gamma(3/4-j/4)}
```

and all its derivatives have only simple real zeros. A locally uniform limit
then proves eventual real and simple zeros of the base face transforms in
every fixed bounded window of the variable $t=8m^{3/4}X$. The proof uses the
exactly real-rooted deformation at $\lambda=0$, the Euler lemma, and Hurwitz's
theorem. A diagonal argument further gives radii $R_m\to\infty$ with
$R_m=o(m^{3/4})$ such that the scaled disk contains unboundedly many zeros,
all real and simple. The corresponding neighborhood in the original face
coordinate shrinks to zero. These radii and thresholds are existential;
there is no effective or prescribed rate and no global zero count.
The fourth-pass [actual-pencil theorem](actual-pencil-local-limit.md)
now checks those coefficient hypotheses for all eight actual extremal
residuals. Exact positive-coefficient identities in the indeterminate
`k-2` give

$$
\mu>\frac25,\qquad \gamma>\frac{686}{5},
$$

so the normalized residual has constant coefficient one and uniformly
bounded remaining coefficients. The actual scaled limits are the
corresponding derivatives $f^{(\nu)}$ with the explicit constants in
that theorem. Their simple real zeros transfer to simple critical-circle
zeros of the actual zeta polynomials near
$`T_0=\sqrt{2/3}\,e^{\pi i/12}`$. The same existential growing-window
conclusion holds simultaneously in all eight families. No effective
growth rate, global zero count improvement, or solution of the auxiliary
support and mixed residue-sign hypotheses follows from this local theorem.
[Exact verifier](verify_actual_pencil_local_limit.py) ·
[Archived verification](actual-pencil-local-limit-verification.txt)

## An equivalent matrix target for both signs

Remove the forced signed endpoints and write

```math
\frac{P(T)}{P(0)(1-\frac32T^2)^\epsilon}
=T^gH\!\left(\frac32T+\frac1T\right),
\qquad
e(X)=X^2-\frac92X+\frac{21}4.
```

Here $H$ is monic. The extraneous quartic satisfies
$E(T)=4T^2e(\frac32T+1/T)$. Let $N=g+2$, let $s_j$ be the root power sums
of $eH$ (with multiplicity), and define

$$
v_0=0,\qquad v_1=1,\qquad
v_{j+2}=\frac92v_{j+1}-\frac{21}4v_j.
$$

The note proves the exact equivalence

```math
\boxed{\quad
\text{RH for }P
\quad\Longleftrightarrow\quad
\left[6s_{i+j}-s_{i+j+2}+\frac{27}{16}v_i v_j\right]_{0\le i,j<N}
\succeq0.
\quad}
```

This weighted Hermite criterion accounts for the four forced off-circle
zeros by a fixed rank-one correction, while allowing the matrix dimension
to grow. It includes repeated roots and endpoints. The criterion is proved;
positivity for every actual extremal matrix is not. The new
[`verify_block_criterion.py`](verify_block_criterion.py) checks the formulas,
counterexamples, and all 23 extremal matrices through $k=2$ exactly.

## A sharp geometric feature of the transform

For the base face integral, set $\lambda=(2-\sqrt3)^4$ and
$a=(\sqrt\lambda+1/\sqrt\lambda)/2$. The rescaled stationary-point map is

$$
\mathcal F_a(v)=\frac{v^3(a-v^4)}{1-av^4}.
$$

Its argument is nonincreasing around $|v|=1$ exactly when $a\ge7$, or
$`0<\lambda\le97-56\sqrt3`$. The actual parameter has $a=7$, exactly the
boundary, where

$$
\mathcal F_7'(v)=\frac{21v^2(1+v^4)^2}{(1-7v^4)^2}.
$$

This identity explains the degeneracy of the leading saddle equation.
It supplies no finite-degree zero-location theorem on its own. A proof based
on this geometry must control the integral and its degenerate stationary
points, rather than assuming that monotone saddle geometry implies RH.

The exact supporting checks for the new structural results are in
[`verify_structure.py`](verify_structure.py). Both full RH assertions remain
open after these additions.


## Exact interlacing reduction and a failed universal induction

The [conditional closure note](uniform-closure.md) isolates the actual
pencil uniformly in the eight degree/sign families. For $m=3k-4$, $k\ge2$,
its trace is

```math
 \mathcal H(Y)+\mu\mathcal A(Y)=e(Y)P_*(Y),
 \qquad e(Y)=Y^2-\frac92Y+\frac{21}4.
```

It proves an exact fourth-transvectant relation between the two auxiliary
polynomials. The note also proves that auxiliary roots in
$(-\sqrt6,\rho_+)$, the strict sign law

$$
 (2\alpha^2-6\alpha+3)
 \frac{\mathcal H(\alpha)}{\mathcal A'(\alpha)}<0
 \quad\text{at every root }\alpha\text{ of }\mathcal A,
$$

and two explicit endpoint inequalities would imply RH for $`P_*`$.
Here $\rho_\pm=(3\pm\sqrt3)/2$; the known common quadratic is first
canceled when $\nu=3$. The implication is proved. The
[uniform endpoint theorem](endpoint-signs.md) now proves the endpoint
hypotheses in every actual degree, while auxiliary support and the strict
residue law remain unproved uniformly. The original 29 finite diagnostics
satisfy all of them, with largest auxiliary degree 170. The later
[weighted Euler audit](../audit/weighted-euler-obstruction.json) records a
separate control at auxiliary degree 600.

The endpoint theorem establishes the stronger inequalities

$$
0<\mu<2,\qquad
\frac{\mathcal H}{\mathcal A}(-\sqrt6)<-\frac52,\qquad
\frac{\mathcal H}{\mathcal A}(\rho_-)>0,
$$

and proves nonvanishing of the canceled auxiliary denominator at both
points. Real integral comparisons apply for every $M=3k-1\ge150$;
the [exact certificate](../audit/endpoint-verification.json) completes all
392 cases with $2\le k\le50$. Neither the estimates nor their finite
completion assumes the two remaining zero-location hypotheses.

The [quartic-operator note](quartic-gram.md) gives a further exact
factorization of the fourth transvectant and a positive Fischer Gram
identity in all degrees. It covers the odd and even $G$ sectors and
gives positive diagonal metrics on the associated source Jacobi blocks.
An identification with the trace Bezoutian would be needed to deduce the
mixed residue law; that identification is not proved.

A universal induction through the intermediate Krawtchouk continuants
cannot justify the missing step: the first intermediate operator has an
explicit positive-rooted input whose output has a nonreal pair for every
$m\ge25$. This counterexample does not apply to the completed operator or
to either zeta RH assertion.

The [Mellin localization note](mellin-localization.pdf) gives further exact
information: every nonzero residual of degree $r\le m$ produces at least
$4m$ positive sign changes and at most $r$ distinct negative zeros. For
the base trace, it constructs $4m$ explicit positive orthogonality weights.
A reduction to a sufficient Chebyshev or multiple-orthogonality system
remains unproved. The count is not a complete zero count.

The [unified verifier](verify_uniform_closure.py) distinguishes its exact
algebraic certificates from its finite Arb diagnostics. The
[recorded results](../audit/uniform-closure-verification.json) include the
48 rational source checks that, with the degree bound in the note, certify
the source identity for every $M\ge3$. They do not prove the uniform
zero-location inequalities. Both RH assertions remain unresolved.

## A positive-matrix target and a failed weighted Euler certificate

The [support-and-residues note](support-and-residues.md) replaces the two
remaining hypotheses by an equivalent pair of positive definite localized
Bezoutians. The equivalence proves real-rootedness as a conclusion; it does
not assume it before using the matrices. Positive factorizations of these
specific matrices are still missing from the source Fischer argument.
The same note explains the additional spectral construction required by
the recent finite-field tensor-power method.

The [rational polar theorem](rational-polar-preserver.md) proves a general
all-degree preservation result. If $`a=2s-n>0`$ and
$`\mathcal L_aF(y)=\sum_j b_j(a)_jy^j`$ has its roots in $`[-1,0]`$, where
$F(t)=\sum_j b_jt^{\underline j}$, then

```math
D^{s+\deg F}F(x\partial_x)[p/D^s]
```

is real-rooted whenever $p$ is real-rooted of degree at most $n$ and $D$
is a positive quadratic. The proof acts on the whole polynomial $F$ and
allows $F$ itself to have nonreal roots.

For the octic residual, the resulting sufficient hypothesis would be
that $`\mathcal L_{8m+2}[M_m((t+1)/4)]`$ has all roots in $`[-1,0]`$.
This hypothesis is false. At $m=200$, its nonreal pair is approximately

```math
-0.3515141952844676694\ \pm\ 0.0010792027145187314\,i.
```

The [verifier](verify_q32_weighted_euler_obstruction.py) constructs its
coefficients exactly over $\mathbb Q(\sqrt3)$ and uses rigorous Arb root
enclosures. It separately checks the actual auxiliary pair at $M=200$,
$k=67$, $\nu=\epsilon=0$, so that the failed certificate is not confused
with a failure of the original support or residue conditions.
The counterexample also does not settle preservation for the fixed octic
quadratic; the theorem's cone is a sufficient condition.
