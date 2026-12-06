# Fourth pass through the remaining partial conjectures

Research date: December 6, 2026 (America/New_York).
Baseline: repository commit `f56178b1192e250c7a522fa3baf13733044d4f36`.

## 1. Results and current status

**C04, the signed Type III Riemann hypothesis, is now completely proved
in every admissible degree.** An exact factorial-transform identity
expresses its trace as a positive weighted derivative of a comparison
polynomial with known interval support. This removes the nonreal quartet
left possible by the earlier reduction.

Three further theorems strengthen the other partial cases:

- A general dihedral kernel-product theorem proves reduced-zeta RH for
  arbitrary harmonic orders and a continuous family of product factors.
  It proves circle support for the separate kernel summands in C25--C27,
  while leaving their required linear combinations unresolved.
- The quartic local limit now applies to the **actual extremal pencils**
  in all eight $q=3/2$ degree/sign families. It proves simple critical-circle
  zeros in fixed scaled windows and, by a diagonal argument, unboundedly
  many such zeros in a shrinking neighborhood. It gives no full RH theorem.
- The union of the quadratic-power RH parameter sets over every $`m\ge2`$
  is exactly $`[2\sqrt5-4,4+2\sqrt3]\setminus\{1\}`$. The lower endpoint
  occurs only for $m=3$. The below-one classification in each arbitrary
  degree and the complete-width question remain open.

The inventory therefore changes from 31 solved and 8 partial groups to
**32 solved and 7 partially solved groups**, with no wholly unsolved group.
These are the 39 existing grouped entries, including previously known
results and questions broader than a single numbered conjecture. The
count does not mean that this pass proves 32 new conjectures or that all
assertions within the seven partial groups have been settled.

| Remaining entry | Result or strengthened understanding in this pass | Current gap |
|---|---|---|
| C20, conjugate-parameter comparison | The complete large-conjugate nonexistence results remain in force. The new kernel theorem clarifies part of the small-conjugate transform structure. | The all-degree negative-sign extremal RH assertions C25--C27 remain open. The nonexistence theorem does not address positive-sign elements of the larger rings. |
| C25, $`q=4-2\sqrt2`$ | Every separate kernel summand in the differential residual has a circle-supported coefficient transform. The previous bound of four possible exceptions remains. | Control the residual linear combination after removing its prescribed extra factor. |
| C26, $`q=2-2/\sqrt5`$ | The same summand theorem applies; the previous bound of six possible exceptions remains. | The required common interlacing or equivalent zero-count argument is not proved. |
| C27, $`q=8-4\sqrt3`$ | The same summand theorem applies; the previous bound of eight possible exceptions remains. | The residual combination still has no complete all-degree RH proof. |
| C31, invariant extremals at $q=3/2$ | The actual-pencil local-limit theorem applies in every invariant residue class. | Neither all-degree RH nor the auxiliary support and mixed-residue hypotheses are proved globally. |
| C32, anti-invariant extremals at $q=3/2$ | The same local theorem applies in every negative-sign residue class. | The growing local window does not control every remaining zero. |
| C39, quadratic-power parameter ranges | The sharp parameter union over all degrees is now classified, in addition to the previous complete $`q>1`$ classification in each degree. | Describe the below-one set for each arbitrary $m$, including interval structure, and settle complete-width monotonicity. |

C28, completed in the third pass, remains solved. None of the new partial
results reverses or weakens an earlier complete theorem.

## 2. C04: a positive weighted derivative closes signed Type III

Write

```math
G=x^4+8xy^3,\qquad C=x^6-20x^3y^3-8y^6.
```

The [completion theorem](signed-type-iii-completion.md) proves RH for
every normalized extremal in

```math
C\mathbb C[G,C^2],\qquad
n=12k+6+4\nu,\quad k\ge0,\quad\nu=0,1,2.
```

The key general lemma is elementary: if all roots of a real polynomial
$H$ lie in an interval $I$, $`a\in I`$, and $`\lambda>0`$, then

```math
(x-a)H'(x)+\lambda H(x)
```

has the same degree and all its roots in $I$. The proof counts the zeros
of a rational function with positive residues, including multiplicities
when $a$ is itself a root. No assumption of simple input roots is needed.

Set $`a=\sqrt3`$, $U=1+az+z^2$, and

```math
B=(1+z^2)(1+4z/\sqrt3+z^2),\qquad
J=(1-z^2)(U^2+z^2).
```

For $`r\ge2`$ and $`\nu=0,1`$, define the comparison polynomial

```math
S=\mathcal D_{r,2r+4\nu}(U^rB^\nu)=z^gH(z+z^{-1}),
\qquad g=r+2\nu.
```

The new identity expresses the signed transform
$`\mathcal D_{r-2,2r+4\nu+2}(U^{r-2}JB^\nu)`$ as a nonzero scalar
times

```math
(1-z^2)z^g\bigl((x-\sqrt3)H'(x)
                       +(r+\nu+\tfrac12)H(x)\bigr),
\qquad x=z+z^{-1}.
```

The comparison $S$ has all its zeros on the unit circle. Circle insertion
proves this directly for $`\nu=0`$. For $`\nu=1`$ it leaves at most one
negative reciprocal pair; a simple beta-integral estimate excludes that
pair in every degree. Thus $H$ has all roots in $`[-2,2]`$, and the weighted
derivative lemma locates all roots of the signed transform there as well.

The established extremal reduction uses $r=3k+1$. Removing its known
unit-circle factor proves the $`\nu=0,1`$ classes for $`k\ge1`$.
Chinen's published transport from degree $12k+18$ to $12k+14$ supplies
the $`\nu=2`$ class. Degrees 6 and 10 are checked directly; degree 14 is
already included by the transport.

This is an analytic all-degree proof. The verifier checks its central
identity with **indeterminate $r$**, and the note gives the coefficient
derivation and a rational identity whose denominators can be cleared.
The finite examples are independent normalization and consistency checks;
there is no essential large finite completion.

The same calculation also proves the continuous quartic-Jacobian
corollary for every $`a\in[-2,2]`$, including the endpoint multiplicities.
Its scope and the required factor $4-a^2$ are stated in the proof note.

[Complete proof](signed-type-iii-completion.md) ·
[Verifier](verify_signed_type_iii_completion.py) ·
[Run log](logs/signed-type-iii-completion.txt)

## 3. Dihedral products: a complete theorem with a precise limitation

For integers $`\ell\ge3`$ and $`1\le j<\ell/2`$, put

```math
a=\tan^2(j\pi/\ell),\qquad q=1+a,
```

and let $G=x^2+ay^2$. Let $F$ and $A$ be the normalized harmonic forms
of degree $`\ell`$ defined in the proof, with

```math
F^2+\ell^2aA^2=G^\ell.
```

The [product theorem](dihedral-kernel-products.md) treats every

```math
A^mF^hG^v\prod_i\bigl(G^\ell-c_i\ell^2aA^2\bigr),
\qquad m,h,v\ge0,\quad 0\le c_i\le1.
```

There is no coprimality requirement on $`j,\ell`$ and no parity restriction
on the exponents. For $`m\ge2`$, its **reduced zeta polynomial** has all
zeros on $`|T|=q^{-1/2}`$. The same coefficient-transform theorem holds
for $m=0,1$, without identifying those two cases with the reduced-zeta
definition. In particular, the theorem does not assert circle support
for the removed roots $1,1/q$ of the unreduced object.

The Mellin residual factors into positive linear terms before the
discrete transform. Its transformed roots are real and negative, with
strict spacing; every ensuing Euler shift satisfies the required decay
bound. The proof works in all harmonic orders and for higher-angle
embeddings. It includes the previous binary product family, since
$`\ell=4`$, $j=1$, and $c=1/4$ give $x^8+14x^4y^4+y^8$.

For C25--C27 this locates the zeros of every **separate** summand in the
actual differential residual. When expressed at the common first-weight
index, a summand has an additional power of $T$ and otherwise circle
zeros. The residual coefficients need not have a common sign, and no
common interlacing theorem for their sum has been proved. Moreover the
full transform is known to contain a prescribed off-circle factor $E$;
it is circle support **after removal of $E$** that would prove the
remaining extremal RH assertions.

This gives an exact limitation as well: the actual residual cannot
factor entirely into the product class above, since that would force
the full transform, including the known off-circle roots of $E$, to be
circle-rooted. This is an obstruction to a proposed proof route, not a
counterexample to C25, C26, or C27.

[Complete product theorem](dihedral-kernel-products.md) ·
[Verifier](verify_dihedral_kernel_products.py) ·
[Run log](logs/dihedral-kernel-products.txt)

## 4. C31 and C32: the local model now applies to the actual families

The [new local theorem](../../q-3-2/actual-pencil-local-limit.md) treats

```math
n=24k+6\nu+12\epsilon,\qquad
0\le\nu\le3,\quad\epsilon\in\{0,1\},\quad k\ge2,
\qquad m=3k-4.
```

The earlier quartic local model required bounded residual coefficients
and a nonzero limiting constant term. Those conditions had not been
established for the varying scalar of the actual extremal pencil.
The new proof closes this gap: the endpoint coefficient formula and
eight exact positive-coefficient identities give

```math
\mu>\frac25,\qquad\gamma>\frac{686}{5}.
```

Dividing the residual by its nonzero constant coefficient gives a
polynomial $`Q_m`$ of degree at most $`6+\nu+3\epsilon`$, with
$`Q_m(0)=1`$ and every coefficient bounded uniformly in $m$ and in all
eight families. Convergence of $`\gamma`$ is not assumed or needed.

Let $X$ be the face coordinate mapping the critical circle to the real
projective line, with $X=0$ at
$`T_0=\sqrt{2/3}\,e^{\pi i/12}`$. Under
$X=t/(8m^{3/4})$, the explicitly normalized actual transform converges
locally uniformly to

```math
c^{-(\nu+1)/4}f^{(\nu)}(c^{-1/4}t),\qquad
c=1+(7-4\sqrt3)^2,
```

```math
f(t)=\sum_{j\ge0}\frac{t^j}{j!\,\Gamma(3/4-j/4)}.
```

The previous local-model theorem proves that these limiting functions
have infinitely many simple real zeros. Dominated convergence, Rouché's
theorem, and the real coefficient phase therefore give the exact number
of simple real transformed zeros in every fixed scaled disk whose
boundary avoids limiting zeros. The known extra factor has no zeros on
the critical circle, so these are zeros of the **actual zeta polynomial**.

A simultaneous diagonal argument supplies radii $`R_m\to\infty`$ with
$`R_m=o(m^{3/4})`$ such that all actual zeta zeros in

```math
|X|<\frac{R_m}{8m^{3/4}}
```

are simple and lie on the circle, and their number tends to infinity in
each family. The radii and thresholds are existential. The proof gives
no prescribed growth rate, effective threshold, or control outside this
shrinking neighborhood. The all-family partial count from the preceding
pass remains available, but neither theorem exhausts all zeros.

Thus C31 and C32 remain open, as do the uniform auxiliary root-support
and mixed residue-sign hypotheses. An unbounded number of proved circle
zeros is not a proof that every zero lies there.

[Actual-pencil local theorem](../../q-3-2/actual-pencil-local-limit.md) ·
[Verifier](../../q-3-2/verify_actual_pencil_local_limit.py) ·
[Run log](../../q-3-2/actual-pencil-local-limit-verification.txt)

## 5. C39: the sharp union over all degrees

For $`W_{m,q}=(x^2+(q-1)y^2)^m`$ with $`m\ge2`$, write
$`\mathcal A_m`$ for its RH parameter set, excluding $q=1$.
The [new theorem](quadratic-power-global-envelope.md) proves

```math
\boxed{\qquad
\bigcup_{m\ge2}\mathcal A_m
=[2\sqrt5-4,\,4+2\sqrt3]\setminus\{1\}.
\qquad}
```

The lower endpoint is attained only at $m=3$. In fact every $`m\ge4`$
fails RH throughout $`0<q\le473/1000`$. The exact low-degree traces

```math
F_{2,q}(X)=\frac{X+2-q}{3},\qquad
F_{3,q}(X)=\frac{X^2+(2-q)X+2-3q}{5}
```

provide the affirmative examples: $m=3$ covers
$`2\sqrt5-4\le q<1`$, and $m=2$ covers $`1<q\le4+2\sqrt3`$.
The previous upper-side classification excludes all degrees beyond the
latter endpoint.

The new lower exclusion uses the real-rootedness obstruction

```math
\mathrm{Im}\bigl(F'_{m,q}(X)\overline{F_{m,q}(X)}\bigr)>0,
\qquad \mathrm{Im}\,X>0.
```

For every $`4\le m<140`$, exact Gaussian-integer polynomial recurrences
and positive Bernstein coefficients certify this inequality on a full
partition of $`[0,473/1000]`$. There are **763 closed intervals,
56,894 positive coefficient signs, and 102 rational Gaussian witness
points**. The certificate includes interval endpoints and checks that
each degree's partition has no gaps. It is an essential finite part of
the proof, not a finite parameter scan.

For every $`m\ge140`$, an explicit dominant-pole estimate gives the same
obstruction uniformly throughout the larger interval $`0<q\le49/100`$.
Every constant is rationally bounded, and the geometric error decreases
after an exactly checked base inequality. This closes the entire tail.

The result classifies the **union over degrees**. It does not provide the
below-one set $`\mathcal A_m`$ for each arbitrary $m$, its interval
structure, or complete-width monotonicity. Those questions keep C39
partial. Also, quadratic powers at the numerical parameter $q=3/2$
are different polynomials from the divisible-by-three extremals in
C31/C32; the present classification does not resolve those conjectures.

[Sharp union theorem](quadratic-power-global-envelope.md) ·
[Verifier](verify_quadratic_power_global_envelope.py) ·
[Exact interval data](quadratic-power-lower-certificates.json) ·
[Run log](logs/quadratic-power-global-envelope.txt)

## 6. Verification, provenance, and unchanged packages

All four new verifiers have successful complete archived runs. Their
roles differ:

| Package | Exact checks recorded in its log | What supplies the unbounded conclusion |
|---|---|---|
| Signed Type III completion | Transform identity with indeterminate $r$ for three residues; continuous identity with indeterminate $r,a$; 26 complete factorial/trace identities and 468 interior trace-root checks; four beta-integral identities; 16 independent extremal/zeta reconstructions; eight full transports; two initial cases. | The symbolic identity, weighted interval-support lemma, uniform beta inequality, and published transport. There is no essential large finite certificate. |
| Dihedral kernel products | 88 independent construction/normalization checks and 3,144 rigorously certified circle zeros, across eleven order/angle pairs; exact recovery of the binary degree-eight generator. | The all-degree Mellin root-location theorem and admissible Euler shifts. Finite root counts check the constructions. |
| Actual q32 local limit | Eight exact scalar lower-bound certificates; exact residual normalization and bounded coefficient dependence in every family; conjugation phases, coordinate center, and denominator shifts. | Uniform residual bounds, the prior quartic local-model theorem, dominated convergence, Rouché transfer, and the diagonal growing-window construction. No global RH conclusion is inferred. |
| Quadratic-power sharp union | 21 independent original-zeta/trace/derivative comparisons; all 763 parameter intervals and 56,894 positive Bernstein coefficients; every rational uniform-tail estimate and low-degree endpoint comparison. | The essential finite interval certificate together with the uniform $`m\ge140`$ exclusion and exact low-degree examples. |

The new complete and partial results received internal mathematical and
computational cross-checks. These are AI-assisted internal reviews, not
human refereeing or external acceptance. The proof notes give exact
normalizations, dependency links, and reproducibility commands; the
[audit record](audit.md) records their integration and file scope.

The earlier proof packages and archived logs are retained with their
historical statements and hashes. In particular, old references to C04
as open describe the earlier stage and are superseded by the completion
note and current inventory. The submitted manuscript, source archive,
and earlier submission materials remain unchanged.

The original assertions and product normalization are referenced to the
primary Chinen and Chinen--Imamura papers in the individual proof notes.
The [literature inventory](literature-status.md) retains its qualifications
about inaccessible final texts, exhaustive coverage, and publication
priority. Internal proof audits do not settle those separate questions.
