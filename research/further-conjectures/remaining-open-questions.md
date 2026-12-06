# Remaining open questions and what the attempts establish

This record complements the [literature inventory](literature-status.md).
It distinguishes proved reductions, finite certificates, exploratory
computations, and missing universal statements. The third and fourth passes
include both extremal `q=3/2` RH assertions.

Updated December 6, 2026: after integrating C17--C19, the second pass
closes C13 and C24, and closes C14 in its stated equivalent-condition
sense. The third pass completes C28, classifies the entire `q>1` side of
C39, and proves a partial circle count in every `q=3/2` degree/sign class.
The fourth pass completes C04, proves the sharp global parameter union within
C39, and adds general dihedral products and actual `q=3/2` local limits.
The remaining unresolved entries are **C20, C25--C27, C31, C32, and C39**:
seven partial groups, with 32 solved groups in the inventory.

## 1. Closed on the fourth pass: signed Type III

The [complete C04 proof](signed-type-iii-completion.md) eliminates the
possible nonreal quartet left by the [earlier reduction](signed-type-iii.md)
and [real-zero theorem](signed-type-iii-real-support.md). Every normalized
signed Type III extremal of degree `12k+6+4nu`, `k>=0`, `nu=0,1,2`,
satisfies RH. Together with the submitted manuscript, this completes
all four signed classical types.

The new identity writes the residual trace as
`(x-sqrt(3))H'(x)+lambda H(x)`, with `lambda>0` and comparison trace
`H` supported on `[-2,2]`. Positive weighted differentiation preserves
that support, including multiple roots and an interior weight node.
A uniform positive beta-integral estimate proves the comparison support
for the only extra factor that is not initially circle-rooted.
Chinen's published transport and the two initial cases cover the remaining
degree class. The proof is analytic in unbounded degree; finite examples
are checks, not an essential finite completion.

The [third-pass review](third-pass-review.md#2-c04-an-exact-obstruction-to-the-order-two-shortcut)
also checks the order-two construction that succeeds for quadratic powers.
At signed Type III degree 18 its source polynomial already has four
off-circle zeros, although the actual zeta polynomial satisfies RH. Thus
that source does not supply a two-exception improvement for C04. The new
weighted-derivative identity supplies a different comparison and closes C04.

## 2. Three remaining small-parameter negative-sign RH families

The [small-parameter note](small-parameter-rh-attempts.md) proves a uniform
reduction for `q=sec^2(pi/ell)` in the negative module `F C[G,A^2]`.
The residual Mellin polynomial has fixed degree `ell-2` or `ell-3`,
depending on parity, and a central real factor that produces an
admissible Euler shift. This proves exceptional-zero bounds of
2, 2, 4, 6, and 8 for `ell=5,6,8,10,12`, respectively, after the stated
finite initial degree ranges.

For `ell=5,6`, the reduction leaves only a possible real reciprocal pair.
The order-six case C24 is now completely proved in
[negative-q43-rh.md](negative-q43-rh.md). The missing inequalities were

```math
 \left.\frac d{dz}P(z/\sqrt q)\right|_{z=1}>0,
 \qquad
 \left.\frac d{dz}P(z/\sqrt q)\right|_{z=-1}<0.
```

The new endpoint-derivative beta identity proves them analytically for
every `k>=160`. Exact rational signs cover all 948 cases with
`2<=k<=159`, and validated circle counts cover the 12 cases `k=0,1`.
This closes every degree and residue class. The positive-sign theorem
in the submitted paper is distinct.

The [order-five completion](small-golden-rh-completion.md) now proves
the remaining negative-endpoint sign in every degree of C28. A positive
beta-moment bound controls the residual coefficient, and an exact
integration-by-parts certificate proves the endpoint inequality for every
`k>=500`. All 2,490 cases `2<=k<500` are checked exactly, and the ten
`k=0,1` polynomials have exact Sturm certificates. Together with the
previous positive endpoint, this proves RH in every admissible degree.

For the three larger orders C25--C27, multiple real pairs or nonreal
quartets may remain, so endpoint signs alone would not suffice. An
[exact second-pass obstruction](higher-small-parameter-obstruction.md)
shows that the initial residual numerator can attain the full nonreal-zero
bound: degrees 8, 12, and 16 with no real roots occur in the three respective
families. Any improvement in those cases must come during the later Euler
operations. This is a limitation of that proof route, not a counterexample
to RH. All 630 extremals with `0<=k<=20` have certified RH, but the
unbounded-degree step remains open. The third pass certifies 12 further
selected extremals at `k=32,64`, with 9,420 circle zeros, but leaves the
same universal obstruction. These are selected cases, not a consecutive
extension through `k=64`.

The fourth-pass [dihedral kernel-product theorem](dihedral-kernel-products.md)
proves RH for a much larger class of reduced zeta transforms, in every
harmonic order and allowed embedding. In particular, every separate
summand in the actual residual expansion has circle-supported transform
at its natural coefficient index. The full signed combination still
requires a common interlacing or another global support argument. Its
fixed off-circle factor prevents placing the whole residual in the new
admissible product class. This is progress on the kernels, not a proof
of C25--C27 or their negations.

## 3. Closed on December 6: the three large-conjugate existence questions

Chinen's Problem 6.2(ii) asks for an RH formal weight enumerator in each
of the rings at

```math
 4+2\sqrt2,\qquad 2+\frac2{\sqrt5},\qquad8+4\sqrt3.
```

In these cases write

```math
 q=\sec^2(j\pi/\ell),
 \quad (\ell,j)=(8,3),(10,3),(12,5),
```

with `G,F,A` as in [dihedral-bounds.md](dihedral-bounds.md). Every
normalized element of degree `ell+2N` in the negative module has the
explicit parameterization

```math
 W=F\sum_{h=0}^{\lfloor N/\ell\rfloor}
       c_hG^{N-\ell h}A^{2h},\qquad c_0=1. \tag{1}
```

The [complete nonexistence theorem](nonexistence/chinen_c17_c19.md) now
excludes every normalized member of these negative modules in every
admissible degree, including nonextremals, arbitrary complex coefficients,
and all first weights. The invariant Laplacian reduces a hypothetical RH
member with first weight greater than two to one with first weight two,
while preserving RH and the negative module.

For C17 and C19, odd logarithmic moments of the shifted reciprocal zeta
roots contradict critical-circle support in every degree. For C18, a
logarithmic root-circle inequality and a Cauchy estimate exclude every
degree at least 100, while exact positive linear certificates exclude
all 45 even degrees from 10 through 98 on their entire homogeneous spaces.
The [package](nonexistence/README.md) includes both exact verifiers, all
finite certificate data, successful logs, and provenance.

These are negative answers to existence questions. They concern the
anti-invariant component, not positive-sign elements of the larger ring.
The separate positive-sign existence problem at `q=6+2sqrt(5)` is now
settled by the additional sharp theorem below. C20 remains partial because the all-degree RH
assertions for the small conjugate parameters remain open.

The earlier scripts in `probes/` are retained as historical exploratory
work. Their finite floating-point scans are not premises of the complete
nonexistence proof. The new theorem is independent of the sharp extremal
bound and of the determinant identity.

## 4. Closed on the second pass: existence at `q=6+2sqrt(5)`

Here the ring is `C[G,F_5]`, with the primitive harmonic generator invariant.
The [new sharp parameter obstruction](golden-invariant-nonexistence.md)
proves that **the quadratic generator `G` is the only normalized
positive-degree member satisfying RH**. Its zeta polynomial is 1.
The nonconstant-zeta existence question therefore has a negative answer
with no restriction to extremality, real coefficients, parity, or first weight.

More generally, for every `q>4+2sqrt(3)`, the same classification holds
for all normalized even-in-`y` MacWilliams eigenpolynomials, of either
sign. Odd logarithmic moments now include the terminal odd-degree
moment, and Laplacian descent cannot reach the quadratic exception from
a higher first weight. At the boundary `q=4+2sqrt(3)`, `G^2` has zeta
polynomial `(sqrt(q)T-1)^2/3`, proving sharpness of the threshold.

This is a complete proof; the earlier exploratory scans are not its premises.

## 5. A general description of the quadratic-power parameter sets

All six fixed-parameter observations in Chinen–Imamura's numerical table
are now completely resolved by the [above-one](quadratic-power-thresholds.md)
and [below-one](quadratic-power-small-q.md) proofs. Two entries require
correction: the complete range at `q=21/20` ends at `m=70`, and the
complete range at `q=1/2` is `m=3,4,5`. The result at `q=4/5` is
`2<=m<=29`. These are unbounded-degree classifications, with analytic
tail proofs in addition to the exact finite certificates.

There is also a uniform concentration theorem: for each `delta>0`, all
sufficiently large `m` can satisfy RH only at parameters with
`abs(q-1)<delta`. The proof below one uses a dominant pole of the trace
generating function and a logarithmic-derivative obstruction to
real-rootedness. The upper side uses endpoint negativity and compactness.

The [third-pass classification](quadratic-power-upper-classification.md)
completes the entire `q>1` side for arbitrary `m>=2`:
if `t_m` is the unique root in `(1/4,1/2)` of
`2t sum_(j=0)^(m-1) Catalan_j t^j=1`, then RH holds exactly for
`1<q<=beta_m`, where
`beta_m=(1/(2t_m)-1)^(-2)`. These algebraic bounds strictly decrease to
one, and `m(beta_m-1)->4A`, where `A` is the unique positive solution of
`sum_(j>=1) A^j/(j!(2j-1))=1`. The constant is
`4A=3.416130626392787959...`. Beyond `beta_m`, exactly two zeros leave
the critical circle, as a simple positive real reciprocal pair.

What remains is an explicit description below one for every arbitrary
`m`, and monotonicity of the complete widths. The exact intervals for
`m=5,6`, and previously known low-degree cases, do not provide that
classification. Universal nested inclusion is false because `q=1/2`
fails at `m=2` and succeeds at `m=3`.

The fourth pass resolves the sharp union over all degrees:

```math
\{q>0:q\ne1,\ \exists m\ge2\text{ with RH}\}
=[2\sqrt5-4,\,4+2\sqrt3]\setminus\{1\}.
```

The [global union proof](quadratic-power-global-envelope.md) shows that
only `m=3` attains the lower endpoint, and excludes all `m>=4` for
`0<q<=473/1000`. There are 763 exact closed-interval Bernstein
certificates for `4<=m<140`, with 56,894 positive coefficients, and a
uniform analytic exclusion for `m>=140, 0<q<=49/100`. This settles the
optimal lower parameter but does not give the below-one set separately
in every degree or prove complete-width monotonicity. C39 remains partial.

The source's qualitative phrase that the range becomes smaller can
therefore be given a proved asymptotic meaning, while stronger finite-
degree interpretations require separate statements and proofs.

## 6. Equivalent conditions and broader structural questions

The [general trace/Hermite test](general-rh-criterion.md) now covers
the full scope of C14: all degrees, `q>0` with `q!=1`, initially complex
coefficients, and repeated roots. Thus it answers Chinen's stated request
for an equivalent RH condition. The previous inventory unnecessarily
attached a stronger structural-classification requirement. This closure
uses classical real algebra and is not a new classification theorem.

For a candidate
positive Weil system, algebraic integrality, the parity of real root
multiplicities, and a finite list of Euler-product inequalities suffice;
an explicit bound proves all later inequalities automatically.

The effective tests do not identify, in code-theoretic or
invariant-theoretic terms, every family that passes. Those broader
structural questions remain open, but are not additional conditions in
C14. No unrelated claimed proof of the classical Riemann
hypothesis is used as a premise anywhere in this research.

## 7. Both divisible-by-three RH assertions at $q=3/2$

C31 and C32 remain open. The new
[all-family circle-count theorem](../../q-3-2/all-family-circle-count.md)
applies to every degree/sign class
`n=24k+6nu+12epsilon`, `k>=2`, `0<=nu<=3`, `epsilon=0,1`.
At least `12k-4+4nu+6epsilon` zeta zeros lie on the critical circle;
at most `6k+2nu+6epsilon` may lie off it, counted with multiplicity.
Thus the asymptotic lower proportion is two thirds in all eight families.

The proof uses shifted sine seeds, the correct shifted deleted Laurent
indices, and the admissible Euler operations. It does not assume the
auxiliary root-support or mixed residue-sign hypotheses. Those hypotheses
have not been proved in unbounded degree. An exact dimension obstruction
also shows that one specific small positive Jacobi block cannot directly
realize the full auxiliary rational quotient. The detailed
[remaining problem](../../q-3-2/open-problem.md) and new theorem distinguish
this limitation from a counterexample to RH.

The fourth-pass [actual-pencil local-limit theorem](../../q-3-2/actual-pencil-local-limit.md)
closes the coefficient-control gap in applying the old quartic local model
to all eight actual extremal families. Exact positive-coefficient
certificates prove `mu>2/5` and `gamma>686/5`, giving uniformly bounded
normalized residual coefficients. The resulting scaled limits are
derivatives of the previously proved real-rooted Wright function.
Every fixed scaled window eventually contains only simple critical-circle
zeros. A simultaneous diagonal argument gives a growing scaled window
with unboundedly many such zeros, inside a shrinking neighborhood of
`T=sqrt(2/3) exp(pi i/12)`. Its growth and degree thresholds are
existential. Neither auxiliary global support nor mixed residue signs
are proved by this local result, so both full RH assertions remain open.

## Primary sources

- K. Chinen, *Construction of divisible formal weight enumerators and extremal polynomials
  not satisfying the Riemann hypothesis*, preprint version
  [arXiv:1709.03380v2](https://arxiv.org/pdf/1709.03380v2), Problem 6.2.
- K. Chinen, *Extremal invariant polynomials not satisfying the Riemann
  hypothesis*, [arXiv:1709.03389](https://arxiv.org/pdf/1709.03389),
  Problems 4.2–4.4.
- N. Kaneko and M. Yamagishi, *On the Riemann hypothesis for a certain
  family of formal weight enumerators*, Kyushu J. Math. 76 (2022),
  441–450, [publisher PDF](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en),
  Theorem 1.1.
- K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual weight
  enumerators of genera three and four*, SUT J. Math. 57 (2021), 55–75,
  [publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf),
  pp. 72–74.
- The signed Type III and small-parameter notes give the exact original
  source locations for those separate RH assertions.
