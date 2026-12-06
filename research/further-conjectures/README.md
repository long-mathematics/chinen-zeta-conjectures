# Further conjectures of Chinen: literature audit and research results

Research date: December 5, 2026 (America/New_York).
Updated December 6, 2026 to integrate the complete C17--C19 nonexistence proof,
the second-pass closures of C13, C14, and C24, the third-pass completion
of C28, and the fourth-pass completion of C04. The latest pass also proves
the sharp quadratic-power parameter union, a general dihedral-product RH
theorem, and a local-limit theorem for the actual `q=3/2` extremal pencils.

The [source-by-source inventory](literature-status.md) lists the conjectures,
problems, and explicit numerical predictions found in Chinen's formal-weight-
enumerator and code-zeta papers, including conference proceedings and joint
work. It separates the checked prior literature from the proofs developed
in this research pass. It also identifies inaccessible sources and questions
attributed to Duursma or Yamagishi rather than to Chinen.

The two divisible-by-three extremal RH assertions at `q=3/2` were resumed
in the third pass. Uniform partial circle counts and the fourth-pass local
theorem now apply to all eight degree/sign families; both RH assertions remain open. The
quadratic-power family at the same numerical parameter is a different
question, explicitly distinguished below. The [fourth-pass review](fourth-pass-review.md)
records the seven current partial entries and the precise new conclusions.

These notes contain complete proofs where a result is marked solved and
precise residual gaps where it is not. The complete proofs received
independent internal mathematical checks and exact computational checks.
They were developed with AI assistance under Christopher D. Long's
direction and await external review. A failed literature search is not a
proof of novelty. In particular, priority for the determinant identity and
some bounds remains qualified because relevant later final texts were not
available in full.

## Complete results from this pass

| Question | Result | Proof and verifier |
|---|---|---|
| Chinen 2006, Conjecture 3.3: three kernel-power families | All three reduced-zeta RH assertions proved for every integer `m>=2`, with no parity restriction. | [Kernel proofs](kernel-powers.md), [verifier](verify_kernel_powers.py) |
| Both unnumbered product families, same paper p. 238 | Proved for unbounded nonnegative product exponents; the second family extends from integer `q>=2` to real `q>1`. | [Same proof](kernel-powers.md) |
| Binary and ternary Hamming symmetrizations | Every degree satisfies RH; all the zeta roots in these two families are simple. | [Hamming proof](hamming-rh.md), [verifier](verify_hamming_rh.py) |
| Determinant–Chebyshev recurrence, Conjecture 6.1 attributed to Yamagishi | Exact product and recurrence proved for every `n`; prior publication status still qualified. | [Determinant proof](determinant-chebyshev.md), [verifier](verify_determinant_chebyshev.py) |
| Six irrational-parameter first-weight bounds, Problem 6.2(i) | Sharp bounds, uniqueness, and first-coefficient signs in every admissible degree. | [Dihedral proof](dihedral-bounds.md), [verifier](verify_dihedral_bounds.py) |
| Odd-degree bound at `q=6+2sqrt(5)`, Problem 4.2 | Sharp bound and uniqueness; additionally every odd-degree extremal fails RH with a positive real reciprocal pair. | [Same proof](dihedral-bounds.md) |
| Existence at `q=4+2sqrt(2), 2+2/sqrt(5), 8+4sqrt(3)`, Problem 6.2(ii), C17--C19 | **All three questions answered negatively:** no normalized negative-sign member satisfies RH, in any admissible degree, for any first weight or complex coefficients. | [Complete proof and certificates](nonexistence/README.md) |
| Nonconstant-zeta existence at `q=6+2sqrt(5)`, Problem 4.3, C13 | **Complete negative answer:** the quadratic generator with constant zeta polynomial is the only normalized RH member. A stronger theorem gives the sharp universal obstruction `q>4+2sqrt(3)`. | [Proof](golden-invariant-nonexistence.md), [verifier](verify_golden_invariant_nonexistence.py) |
| Negative-sign `q=4/3` full bound and differential transport | Both proved in all indicated degrees; the transport multiplier is `4T^2-6T+3`. | [Same proof](dihedral-bounds.md) |
| Negative-sign `q=4/3` extremal RH, C24 | **RH in every degree:** a new endpoint-derivative beta identity, uniform tail estimates, and a certified finite completion cover every residue class. | [Proof](negative-q43-rh.md), [verifier](verify_negative_q43_rh.py) |
| General equivalent RH condition, Problem 4.4, C14 | Complete coefficient criterion for all `q>0`, `q!=1`, including complex input and repeated roots. An application of classical Hermite–Sylvester theory, with no claim of a new structural classification. | [Criterion](general-rh-criterion.md), [verifier](verify_general_rh_criterion.py) |
| Exact RH intervals for fifth and sixth quadratic powers | Both numerical interval predictions proved, with algebraic endpoints and exact inclusion of their boundaries. | [Interval proof](quadratic-power-intervals.md), [verifier](verify_quadratic_power_intervals.py) |
| Quadratic-power cutoffs at `q=3/2` and `q=11/10` | RH holds exactly for `2<=m<=8` and `2<=m<=36`, respectively. | [Recurrence and cutoff proof](quadratic-power-thresholds.md), [verifier](verify_quadratic_power_thresholds.py) |
| Quadratic-power cutoff at `q=21/20` | **The published numerical upper limit 71 is false. The exact limit is 70.** Every `m>=71` fails RH. | [Same proof](quadratic-power-thresholds.md) |
| Quadratic-power cutoff at `q=1/2` | **The published inclusion of `m=2` is false.** The complete correct range is `m=3,4,5`; every `m>=6` fails RH. | [Below-one proof](quadratic-power-small-q.md), [verifier](verify_quadratic_power_small_q.py) |
| Quadratic-power cutoff at `q=4/5` | RH holds exactly for `2<=m<=29`; every `m>=30` fails. | [Same proof](quadratic-power-small-q.md) |
| Asymptotic shrinkage of the quadratic-power RH parameters | Uniform concentration at one: for each `delta>0`, all sufficiently large degrees can satisfy RH only when `abs(q-1)<delta`. | [Concentration theorem](quadratic-power-thresholds.md), Section 5 |
| Negative-sign RH at `q=6-2sqrt(5)`, C28 | Every normalized extremal in every admissible degree satisfies RH. A uniform endpoint certificate and exact finite completion exclude the last possible reciprocal pair. | [Complete proof](small-golden-rh-completion.md), [verifier](verify_small_golden_rh_completion.py), [exact data](small-golden-rh-certificates.json) |
| Quadratic powers for every `q>1`, the upper side of C39 | RH holds exactly for `1<q<=beta_m`; above `beta_m` exactly two simple positive real zeros lie off the circle. The exact Catalan endpoints satisfy `m(beta_m-1)->3.416130626392787959...`. | [Classification and asymptotic](quadratic-power-upper-classification.md), [verifier](verify_quadratic_power_upper_classification.py) |
| Signed Type III extremal RH, C04 | **RH in every admissible degree:** an exact positive weighted derivative of an interval-supported comparison trace removes the last possible nonreal quartet. The comparison endpoint estimate is uniform in the degree. | [Complete proof](signed-type-iii-completion.md), [verifier](verify_signed_type_iii_completion.py) |
| General dihedral kernel products | All harmonic orders and allowed angle embeddings, all nonnegative powers, and products of `(1-c)G^ell+cF^2` with `0<=c<=1` have circle-supported coefficient transforms. For kernel exponent `m>=2`, these are the reduced zeta polynomials. | [Proof](dihedral-kernel-products.md), [verifier](verify_dihedral_kernel_products.py) |
| Sharp union of quadratic-power RH parameters over all degrees | Some `m>=2` satisfies RH exactly for `2sqrt(5)-4<=q<=4+2sqrt(3)`, excluding `q=1`. The lower endpoint occurs only at `m=3`. Every `m>=4, 0<q<=473/1000` fails RH. | [Global union proof](quadratic-power-global-envelope.md), [verifier](verify_quadratic_power_global_envelope.py), [exact certificates](quadratic-power-lower-certificates.json) |

The 2006 kernel assertions use the reduced zeta polynomial
`Z_W=(q-1)P_(W,q)/((1-T)(1-qT))`, not the usual unreduced `P`. The
proofs retain that distinction. The Hamming assertions concern invariant
symmetrizations, not the unsymmetrized code enumerators.

### Two concrete corrections to the numerical table

Chinen–Imamura, SUT J. Math. 57 (2021), p. 73, explicitly reports the
quadratic-power range through `m=71` at `q=21/20`. The new recurrence gives

```math
Y_m=\frac{m(1+q^{-1/2})}{2m-3}Y_{m-1}-\sqrt q,
\quad Y_1=1,\quad Y_m=(2m-1)P_{m,q}(q^{-1/2}).
```

At `q=21/20`, two independent exact-arithmetic calculations prove
`-823/1000<Y_71<-822/1000`. Negative values persist, proving the entire
negative tail. Exact Sturm certificates establish every affirmative case
through 70. At `q=1/2,m=2`, the explicit roots `-1,-2` are off the
critical circle of radius `sqrt(2)`. The corrected complete range at that
parameter is `m=3,4,5`, proved using an additional generating-function
argument and exact upper-half-plane witnesses.

The source labels the table as numerical evidence. These corrections do
not contradict its numbered conjectures, which are separate statements.

## Partial results and the remaining open questions

The inventory contains **32 solved and 7 partially solved groups**. C04 is
the one additional complete resolution in the fourth pass. The proof notes
and logs from earlier passes retain their historical statements; the
current statuses are given here and in [the inventory](literature-status.md).

- [Three remaining small-parameter negative-sign RH families](small-parameter-rh-attempts.md):
  uniform exceptional-zero bounds of 4, 6, and 8 for dihedral orders
  8, 10, and 12. Orders 6 and 5 are now completely settled by the
  [negative q=4/3 proof](negative-q43-rh.md) and the
  [small-golden completion](small-golden-rh-completion.md), respectively.
  For the three larger orders, an [exact obstruction to an attempted shortcut](higher-small-parameter-obstruction.md)
  identifies where a sharper Euler argument is needed. All 630 cases
  through `k=20` are certified. The third pass adds 12 selected cases at
  `k=32,64`, certifying 9,420 further circle zeros; it does not claim a
  consecutive finite range through `k=64` or an all-degree proof. The fourth-pass
  [dihedral-product theorem](dihedral-kernel-products.md) proves circle support
  for every separate summand in the residual kernel expansion; it does not
  establish the required support of their linear combination.
- The conjugate-parameter comparison C20 remains partial. The
  [December 6 proof](nonexistence/chinen_c17_c19.md) gives complete
  nonexistence on the large-conjugate negative side, while the corresponding
  small-conjugate all-degree RH assertions remain open. Positive-sign
  elements of the larger rings are outside the nonexistence theorem.
- A complete description of the quadratic-power RH parameter set for each
  arbitrary `m` remains open here. The fixed-parameter cutoffs in Chinen–Imamura's
  numerical table are now all resolved, with two corrections. Uniform
  concentration at one is proved, while literal nesting is false. The new
  [upper-side classification](quadratic-power-upper-classification.md)
  proves that RH holds exactly for `1<q<=beta_m`, with explicit strictly
  decreasing Catalan endpoints and sharp rate
  `m(beta_m-1)->3.416130626392787959...`. The below-one classification
  and full-width monotonicity remain open. The fourth pass gives the sharp
  [union over all degrees](quadratic-power-global-envelope.md), with lower
  endpoint `2sqrt(5)-4` attained only in degree six (`m=3`).
- [Both divisible-by-three RH assertions at q=3/2](../../q-3-2/open-problem.md):
  the new [all-family theorem](../../q-3-2/all-family-circle-count.md)
  proves at least `12k-4+4nu+6epsilon` circle zeros at degree
  `24k+6nu+12epsilon`, for `k>=2`. The remaining bound
  `6k+2nu+6epsilon` grows with the degree. Auxiliary root support and
  mixed residue signs are still unproved uniformly. The new
  [actual-pencil local limit](../../q-3-2/actual-pencil-local-limit.md) proves
  eventual simple circle zeros in every fixed quartic scaling window and
  in an existential growing scaled window containing unboundedly many zeros.
  It verifies the needed coefficient hypotheses in all eight actual families;
  the complementary zeros remain uncontrolled.
- [General coefficient criteria](general-rh-criterion.md) close C14 as
  stated and give a finite test for the stronger positive-Weil-system
  condition. Structural classifications of invariant families and codes
  remain separate, broader questions.

## Verification and provenance

The [audit record](audit.md) gives the scope of the independent checks,
commands, and archived outputs. Each verifier is a standalone Python script
using SymPy and the standard library, except that the new negative `q=4/3`
and higher small-parameter verifiers use python-flint 0.9.0 for exact
polynomials and validated Arb signs, as does the general dihedral-product
verifier. The order-five endpoint verifier uses it for exact quadratic-field
polynomial arithmetic, and the sharp-union verifier uses it for exact integer
polynomials and Bernstein certificates. The fixed-parameter cutoff verifier
uses primitive integer Sturm chains and does not require FLINT or numerical
root approximations. Assertions in the original nine verifiers are essential
and must not be disabled. The two new nonexistence verifiers use only the
standard library and explicit checks that remain active under `python -O`.
Their proof, data, logs, and separate manifest are in [nonexistence/](nonexistence/README.md).
The seven second-pass proof and partial-result packages have a separate
[manifest](logs/second-pass-manifest.json). The new golden, signed Type III,
negative `q=4/3`, small-parameter, and quadratic endpoint verifiers require
assertions; the general-criterion
verifier uses explicit checks that remain active under `python -O`.
The third-pass proof notes, exact certificates, verifier sources, and logs
are recorded in [their own manifest](logs/third-pass-manifest.json). The
new verifiers use SymPy 1.14.0 and, where indicated, python-flint 0.9.0;
their assertions must remain enabled. The fourth-pass packages and current
indices are recorded in [fourth-pass-manifest.json](logs/fourth-pass-manifest.json).
All four new default verifiers passed in the root session and received
independent internal proof checks. The sharp global parameter union uses an
essential exact finite certificate; the C04 completion has an analytic
all-degree proof, with no finite-degree gap to fill.

The [publication plan](publication-plan.md) recommends five additional papers,
including a standalone paper for the complete nonexistence theorem.

The submitted paper, its source ZIP, and its existing finite certificates
are unchanged. This directory is an additive research record for the
broader followup, with completed and incomplete results kept explicit.
