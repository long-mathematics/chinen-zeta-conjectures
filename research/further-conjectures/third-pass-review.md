# Third pass through the partial conjectures, including $q=3/2$

Research date: December 6, 2026 (America/New_York).
Baseline: repository commit `0cb127ab4b288d84d80b7b5bde03dc65eeedcab9`.

## 1. Results and scope

**C28 is now completely proved.** Every normalized negative-sign extremal
at $`q=6-2\sqrt5`$ satisfies RH in every admissible degree. The pass also
proves the complete $`q>1`$ classification for the quadratic-power family
in C39, including a sharp asymptotic for its endpoint. C39 remains partial
as a whole because its below-one classification and full-width question
are not settled. Both divisible-by-three $q=3/2$ RH assertions remain
open, with a stronger theorem in all eight degree/sign classes.

| Entry | Result of this pass | Current status |
|---|---|---|
| C04, signed Type III | Exact obstruction to a direct order-two source argument; the previous bound of one possible nonreal quartet remains. | Partially solved |
| C20, conjugate-parameter comparison | The large-conjugate nonexistence side remains complete. C25--C27 are still the unproved small-conjugate extremal side. | Partially solved |
| C25, $`q=4-2\sqrt2`$ | Four selected higher-degree extremals certified; no improvement to the all-degree four-exception bound. | Partially solved |
| C26, $`q=2-2/\sqrt5`$ | Four selected higher-degree extremals certified; no improvement to the six-exception bound. | Partially solved |
| C27, $`q=8-4\sqrt3`$ | Four selected higher-degree extremals certified; no improvement to the eight-exception bound. | Partially solved |
| C28, $`q=6-2\sqrt5`$ | Complete negative-endpoint theorem, exact finite completion, and hence RH in every degree. | **Solved** |
| C31, invariant $q=3/2$ | Uniform partial circle count in all four residues. | Partially solved |
| C32, anti-invariant $q=3/2$ | Uniform partial circle count in all four residues. | Partially solved |
| C39, quadratic-power parameter ranges | Complete classification for every $`q>1`$, exact exceptional-zero configuration, and sharp shrinking rate. | Partially solved as a whole |

The inventory consequently changes from 30 solved and 9 partial groups
to **31 solved and 8 partial groups**. These are the 39 existing grouped
entries, including previously known results and questions broader than
a single numbered conjecture. The count is not a claim of 31 new proofs
in this pass. All new complete results have received internal mathematical
cross-audits; external review and publication priority are separate matters.

### C28: the last endpoint is proved

With $a=q-1$, write

```math
G=x^2+ay^2,\qquad
F_5=x^5-10ax^3y^2+5a^2xy^4,\qquad
A_5=x^4y-2ax^2y^3+\frac{a^2}{5}y^5.
```

The [new theorem](small-golden-rh-completion.md) covers the unique
normalized extremal in

```math
F_5\mathbb C[G,A_5^2],\qquad
n=5+10k+2r,\quad k\ge0,\quad 0\le r\le4.
```

The established reduction left at most two off-circle zeros for $`k\ge2`$,
and the preceding endpoint theorem had already excluded a positive real
pair. The new proof excludes the remaining negative real reciprocal pair.

The coefficient sequence
$`h_j=[t^j](1-2t+t^2/5)^{-2k-3}`$ becomes the moment sequence of a positive
beta distribution after an explicit factorial rescaling. Log-convexity
then gives a sharp coefficient-ratio bound. Five increasing Möbius
expressions convert it into a uniform upper bound for the residual scalar
$`\lambda_{k,r}`$, centered at $`1+\sqrt2/2`$ with an explicit $1/(k-2)$
correction. Exact positivity of 75 polynomial coefficients proves this
bound for every $`k\ge500`$.

An explicit integration-by-parts identity handles the endpoint integral.
Positivity on a fixed interval is certified by 1,800 exact Bernstein
coefficient signs. The dependence on $k-500$ is a nonnegative square,
so the certificate applies to every later degree. The rest of the integral
is exponentially smaller: the relevant comparison has ratio $20/33$.
The earlier positive-measure theorem justifies replacing $`\lambda`$ by its
upper bound globally, even though the original integrand changes sign.

All 2,490 cases $`2\le k<500`$, across all five residues, are certified
exactly by a short signed beta-moment recurrence. The ten cases $k=0,1$
are covered by exact Sturm counts. Thus there is no gap between the finite
prefix and the uniform tail. The finite certificate is an essential part
of the proof, not numerical evidence for the later cases.

[Complete proof](small-golden-rh-completion.md) ·
[Verifier](verify_small_golden_rh_completion.py) ·
[Exact polynomial data](small-golden-rh-certificates.json) ·
[Run log](logs/small-golden-rh-completion.txt)

### C39: the entire upper side and its sharp rate

For $`m\ge2`$, let $`C_j=\binom{2j}{j}/(j+1)`$, and let $`t_m`$ be the unique
root in $(1/4,1/2)$ of

```math
2t_m\sum_{j=0}^{m-1}C_jt_m^j=1,
\qquad
\beta_m=\left(\frac1{2t_m}-1\right)^{-2}.
```

The [new classification](quadratic-power-upper-classification.md) proves

```math
(x^2+(q-1)y^2)^m\text{ satisfies RH}
\quad\Longleftrightarrow\quad 1<q\le\beta_m
\qquad(q>1).
```

The previous Catalan endpoint condition is now both necessary and
sufficient. The order-two operator
$`\partial_y((q-1)\partial_x-\partial_y)`$ produces a source consisting
of $m-2$ quadratic circle factors and one residual quadratic. Circle
insertion therefore leaves at most two exceptions. A strictly positive
beta integral excludes a negative pair, and the positive endpoint decides
whether a positive pair exists. Equality at $`q=\beta_m`$ follows by
continuity from the strict interior.

For $`q>\beta_m`$, exactly two simple positive real zeros are off the circle,
with

```math
\frac1q<T_-<\frac1{\sqrt q}<T_+<1.
```

All the other $2m-4$ zeros are on the critical circle, counting
multiplicity. In addition,

```math
\beta_{m+1}<\beta_m,\qquad
m(\beta_m-1)\longrightarrow4A
=3.416130626392787959\ldots,
```

where $A$ is the unique positive solution of

```math
\sum_{j\ge1}\frac{A^j}{j!(2j-1)}=1.
```

This follows from an exact Catalan tail identity and an integrable
Riemann-sum limit, with an explicit estimate at the singular endpoint.
The result does not classify $`0<q<1`$ for arbitrary $m$ or prove
monotonicity of complete interval widths. Literal nesting of the full
parameter sets was already disproved by $q=1/2$ at $m=2,3$.

[Complete upper-side proof](quadratic-power-upper-classification.md) ·
[Verifier](verify_quadratic_power_upper_classification.py) ·
[Run log](logs/quadratic-power-upper-classification.txt)

### C31 and C32: all-eight-family partial count

For

```math
n=24k+6\nu+12\epsilon,\quad k\ge2,\quad
0\le\nu\le3,\quad\epsilon\in\{0,1\},
```

the MacWilliams sign is $`(-1)^\epsilon`$, and the zeta degree is
$`18k-4+6\nu+12\epsilon`$. The new theorem proves at least

```math
12k-4+4\nu+6\epsilon
```

critical-circle zeros, counted with multiplicity. Equivalently, at most
$`6k+2\nu+6\epsilon`$ zeros may lie off the circle. The old theorem treated
only $`\nu=\epsilon=0`$. The lower circle proportion now tends to $2/3$
in all eight classes.

The argument uses shifted sine seeds and identifies the shifted omitted
Laurent coefficients before applying the admissible Euler factors.
It does not assume the unresolved auxiliary root-support or mixed
residue-sign conditions. The exceptional count still grows with $k$;
neither RH assertion is proved or disproved by this result.

An additional exact check limits one proposed spectral interpretation:
at $M=5$, $`\nu=\epsilon=0`$, the particular positive source block has
dimension three, while the auxiliary quotient has reduced denominator
degree 15. It cannot literally be a scalar resolvent of that $`3\times3`$
block with a linear spectral parameter, even after a polynomial part is
added. This does not exclude larger realizations or nonlinear parameters.

[All-family proof](../../q-3-2/all-family-circle-count.md) ·
[Verifier](../../q-3-2/verify_all_family_circle_count.py) ·
[Run log](../../q-3-2/all-family-circle-count-verification.txt)

The quadratic-power classification includes the numerical parameter
$q=3/2$, but concerns a different family. It supplies no resolution of
C31 or C32.

## 2. C04: an exact obstruction to the order-two shortcut

The order-two operator used for quadratic powers also makes sense for
signed Type III at $q=3$. At its extremal degree $n=18$, first weight
$d=6$, apply

```math
\mathcal L=\partial_y(2\partial_x-\partial_y).
```

Substitute $(x,y)=(1+T,T)$, divide by $T^{d-2}$, and normalize the
constant coefficient to one. The result agrees exactly with the
binomial-weighted zeta source. After removing $1-3T^2$ and writing
$X=3T+T^{-1}$, its trace polynomial is

```math
H_{\mathrm{source}}(X)=X^3+\frac{36}{5}X^2
                       +\frac{36}{5}X-\frac{108}{5}.
```

It has one root in each of the three disjoint rational intervals

```math
(-5,-4),\qquad(-4,-7/2),\qquad(0,2).
```

Strict sign changes exhaust the cubic degree. The first two intervals
are outside $`[-2\sqrt3,2\sqrt3]`$, while the third is inside. The source
therefore has exactly four off-circle zeros. It does not satisfy the
two-exception input bound that closes the $`q>1`$ side of C39.

The actual zeta trace at this degree is

```math
H_{\mathrm{zeta}}(X)=(X+3)(X^2-3),
```

whose three roots are all in the critical interval. This is a
counterexample to a proposed shortcut, not to signed Type III RH. The
previous all-degree theorem still leaves at most one nonreal
reciprocal-conjugate quartet in each admissible degree class.

## 3. C25--C27: selected higher-degree certificates

For each $`\ell=8,10,12`$, the pass checks $k=32,64$ at the two residues
$`r=0,\ell-1`$ in degree $`n=\ell+2\ell k+2r`$.

| $`\ell`$ / entry | $k$ | Enumerator degrees | Certified zeta zeros |
|---|---:|---|---|
| 8 / C25 | 32 | 520, 534 | 390, 404 |
| 8 / C25 | 64 | 1032, 1046 | 774, 788 |
| 10 / C26 | 32 | 650, 668 | 520, 538 |
| 10 / C26 | 64 | 1290, 1308 | 1032, 1050 |
| 12 / C27 | 32 | 780, 802 | 650, 672 |
| 12 / C27 | 64 | 1548, 1570 | 1290, 1312 |

All **9,420 zeros** of these twelve polynomials are rigorously certified
on their critical circles. Exact quadratic-field arithmetic constructs
the enumerators and zeta polynomials; validated Arb sign changes on the
circle exhaust the degree. The earlier 630 consecutive cases through
$k=20$ remain available. This new selection does not certify all
intermediate degrees through $k=64$.

The existing uniform bounds remain four, six, and eight possible
off-circle zeros, respectively. Multiple pairs or a nonreal quartet
can remain, so the endpoint strategy that closes C28 does not by itself
settle these higher orders. The exact initial-residual obstructions from
the second pass are unchanged. A proof of further zero loss under the
later Euler operations, or another argument, is still needed.

[Review verifier](verify_third_pass_review.py) ·
[Run log](logs/third-pass-review.txt)

## 4. Verification, provenance, and references

All four new verifiers were run successfully in full. The C28 argument
received separate reviews of its coefficient-ratio bound, integration by
parts, tail bounds, finite recurrence, and normalization; the root session
also read the complete proof and reran the entire certificate. The C39
proof was independently reviewed by three readers in addition to its
author, and its verifier was rerun. The $q=3/2$ all-family proof received
a separate mathematical audit and exact complete polynomial checks in
all eight classes. These are internal AI-assisted reviews, not human
refereeing or external validation.

Reproduction commands, dependency versions, checksums, and file-scope
checks are in [the audit](audit.md), the
[manifest](logs/third-pass-manifest.json), and the
[repository check log](logs/third-pass-repository-audit.txt).
Older proof packages and their archived logs are retained with their
original hashes. Their unresolved-status sentences record their earlier
stage and are superseded by the current inventory and completion notes.
The submitted manuscript and source archive are unchanged.

The original assertions were checked against the following primary sources:

1. K. Chinen, RIMS Kokyuroku **2148**, report 13, §5, internal p. 9:
   the negative-sign small-parameter RH observations, including C28.
   [Scanned report](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf).
2. K. Chinen, *On some families of invariant polynomials divisible by
   three and their zeta functions*, Math. J. Okayama Univ. **63** (2021), 175--182,
   §3, p. 181: the two divisible-by-three RH assertions after Conjecture 5.
   [Publisher PDF](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf).
3. K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
   weight enumerators of genera three and four*, SUT J. Math. **57**
   (2021), 55--75, pp. 72--74: the quadratic-power interval and shrinking
   observations. [Publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf).

The broader source and literature qualifications are retained in the
[inventory](literature-status.md). A search that does not locate a later
proof does not establish worldwide novelty; no priority or external
acceptance is inferred from the internal audits.
