# Remaining open questions and what the attempts establish

This record complements the [literature inventory](literature-status.md).
It distinguishes proved reductions, finite certificates, exploratory
computations, and missing universal statements. The two extremal `q=3/2`
RH assertions are outside the new attempts.

Updated December 6, 2026: C17--C19 have now been resolved negatively in
a separate research context. Section 3 records that closure; the other
remaining gaps retain their stated status.

## 1. Signed Type III

The exact reduction and all-degree partial results are in
[signed-type-iii.md](signed-type-iii.md). For degrees `12k+6` and `12k+2`,
every possible failure of RH has been reduced to one nonreal
reciprocal-conjugate quartet. There are no additional real zeros, and
the two forced real critical-circle zeros are simple. In degrees
`12k+10`, the proved bound allows at most six exceptional zeros.

The trace input contains `(x+sqrt(3))^2+1`, whose roots are nonreal.
The factorial coefficient transform is diagonal in a Chebyshev basis,
but its known circle-preservation property does not eliminate these
particular exceptions. The new kernel Mellin lemma requires real negative
input roots and therefore does not apply to this quadratic. A Jacobian
identity for the residual suggests an interlacing argument; such an
argument has not been proved. Exact finite checks are evidence, not a
resolution of that obstruction.

## 2. Five small-parameter negative-sign RH families

The [small-parameter note](small-parameter-rh-attempts.md) proves a uniform
reduction for `q=sec^2(pi/ell)` in the negative module `F C[G,A^2]`.
The residual Mellin polynomial has fixed degree `ell-2` or `ell-3`,
depending on parity, and a central real factor that produces an
admissible Euler shift. This proves exceptional-zero bounds of
2, 2, 4, 6, and 8 for `ell=5,6,8,10,12`, respectively, after the stated
finite initial degree ranges.

For `ell=5,6`, only a real reciprocal pair could remain off the circle.
For `ell=6`, sufficient missing inequalities are

$$
 \left.\frac d{dz}P(z/\sqrt q)\right|_{z=1}>0,
 \qquad
 \left.\frac d{dz}P(z/\sqrt q)\right|_{z=-1}<0.
$$

These are derivative signs because the negative-sign functional equation
already forces zeros at the endpoints. The previously submitted
positive-sign `q=4/3` theorem controls endpoint values instead. Its
estimates cannot be substituted for the missing derivative inequalities.
For the larger three orders, multiple real pairs or nonreal quartets
may remain, so endpoint signs alone would not suffice.

## 3. Closed on December 6: the three large-conjugate existence questions

Chinen's Problem 6.2(ii) asks for an RH formal weight enumerator in each
of the rings at

$$
 4+2\sqrt2,\qquad 2+\frac2{\sqrt5},\qquad8+4\sqrt3.
$$

In these cases write

$$
 q=\sec^2(j\pi/\ell),
 \quad (\ell,j)=(8,3),(10,3),(12,5),
$$

with `G,F,A` as in [dihedral-bounds.md](dihedral-bounds.md). Every
normalized element of degree `ell+2N` in the negative module has the
explicit parameterization

$$
 W=F\sum_{h=0}^{\lfloor N/\ell\rfloor}
       c_hG^{N-\ell h}A^{2h},\qquad c_0=1. \tag{1}
$$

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
The separate positive-sign existence problem at `q=6+2sqrt(5)` below
does not follow. C20 also remains partial because the all-degree RH
assertions for the small conjugate parameters remain open.

The earlier scripts in `probes/` are retained as historical exploratory
work. Their finite floating-point scans are not premises of the complete
nonexistence proof. The new theorem is independent of the sharp extremal
bound and of the determinant identity.

## 4. Nonconstant-zeta existence at `q=6+2sqrt(5)`

Here the ring is `C[G,F_5]`, with the primitive harmonic generator invariant
rather than anti-invariant. The [new odd-degree theorem](dihedral-bounds.md)
proves the sharp first-weight bound, and its corollary proves that every
odd-degree extremal fails RH. The proof uses `A_d<0`, the positive
MacWilliams sign, and `P(1)=1` to force a positive real reciprocal pair
strictly off the critical circle.

This rules out the full odd-degree extremal subfamily. It does not rule
out every nonextremal odd-degree polynomial or every even-degree member.
The same finite-dimensional parameterization and feasibility approach
applies to those remaining sectors. The exploratory scans included the
first one-parameter pencils in both parities, with no candidate found;
again that is not a nonexistence certificate.

There is a literal edge case in the original question: the quadratic
generator `G` has constant zeta polynomial 1, and hence vacuous RH. The
mathematically substantive interpretation asks for nonconstant zeta
polynomials. We record this distinction rather than claiming that the
constant example answers the intended research question.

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

What remains here is an explicit description of the admissible parameter
set for each arbitrary `m`. The exact intervals for `m=5,6`, and the
previously known low-degree intervals, do not prove that every such set
is an interval or give all its algebraic endpoints. Monotonicity of the
widths of those sets is not proved. Universal nested inclusion is false
because `q=1/2` fails at `m=2` and succeeds at `m=3`.

The source's qualitative phrase that the range becomes smaller can
therefore be given a proved asymptotic meaning, while stronger finite-
degree interpretations require separate statements and proofs.

## 6. General structural characterizations

The general trace/Hermite test decides RH from finitely many exact
coefficient conditions, including repeated roots. For a candidate
positive Weil system, algebraic integrality, the parity of real root
multiplicities, and a finite list of Euler-product inequalities suffice;
an explicit bound proves all later inequalities automatically.

These effective tests are established in
[general-rh-criterion.md](general-rh-criterion.md). They do not identify,
in code-theoretic or invariant-theoretic terms, every family that passes.
Accordingly the broad characterization problems remain partially solved
in the inventory. No unrelated claimed proof of the classical Riemann
hypothesis is used as a premise anywhere in this research.

## Primary sources

- K. Chinen, *Divisible formal weight enumerators and extremal polynomials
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
