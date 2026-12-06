# Further conjectures of Chinen: literature audit and research results

Research date: December 5, 2026 (America/New_York).
Updated December 6, 2026 to integrate the complete C17--C19 nonexistence proof
developed in a separate research context.

The [source-by-source inventory](literature-status.md) lists the conjectures,
problems, and explicit numerical predictions found in Chinen's formal-weight-
enumerator and code-zeta papers, including conference proceedings and joint
work. It separates the checked prior literature from the proofs developed
in this research pass. It also identifies inaccessible sources and questions
attributed to Duursma or Yamagishi rather than to Chinen.

The two divisible-by-three extremal RH assertions at `q=3/2` were excluded
from new proof attempts. Their existing partial status is retained in the
inventory. The quadratic-power family at the same numerical parameter is
a different question, explicitly distinguished below.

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
| Negative-sign `q=4/3` full bound and differential transport | Both proved in all indicated degrees; the transport multiplier is `4T^2-6T+3`. | [Same proof](dihedral-bounds.md) |
| Exact RH intervals for fifth and sixth quadratic powers | Both numerical interval predictions proved, with algebraic endpoints and exact inclusion of their boundaries. | [Interval proof](quadratic-power-intervals.md), [verifier](verify_quadratic_power_intervals.py) |
| Quadratic-power cutoffs at `q=3/2` and `q=11/10` | RH holds exactly for `2<=m<=8` and `2<=m<=36`, respectively. | [Recurrence and cutoff proof](quadratic-power-thresholds.md), [verifier](verify_quadratic_power_thresholds.py) |
| Quadratic-power cutoff at `q=21/20` | **The published numerical upper limit 71 is false. The exact limit is 70.** Every `m>=71` fails RH. | [Same proof](quadratic-power-thresholds.md) |
| Quadratic-power cutoff at `q=1/2` | **The published inclusion of `m=2` is false.** The complete correct range is `m=3,4,5`; every `m>=6` fails RH. | [Below-one proof](quadratic-power-small-q.md), [verifier](verify_quadratic_power_small_q.py) |
| Quadratic-power cutoff at `q=4/5` | RH holds exactly for `2<=m<=29`; every `m>=30` fails. | [Same proof](quadratic-power-small-q.md) |
| Asymptotic shrinkage of the quadratic-power RH parameters | Uniform concentration at one: for each `delta>0`, all sufficiently large degrees can satisfy RH only when `abs(q-1)<delta`. | [Concentration theorem](quadratic-power-thresholds.md), Section 5 |

The 2006 kernel assertions use the reduced zeta polynomial
`Z_W=(q-1)P_(W,q)/((1-T)(1-qT))`, not the usual unreduced `P`. The
proofs retain that distinction. The Hamming assertions concern invariant
symmetrizations, not the unsymmetrized code enumerators.

### Two concrete corrections to the numerical table

Chinen–Imamura, SUT J. Math. 57 (2021), p. 73, explicitly reports the
quadratic-power range through `m=71` at `q=21/20`. The new recurrence gives

$$
Y_m=\frac{m(1+q^{-1/2})}{2m-3}Y_{m-1}-\sqrt q,
\quad Y_1=1,\quad Y_m=(2m-1)P_{m,q}(q^{-1/2}).
$$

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

- [Signed Type III](signed-type-iii.md): an exact transform leaves at most
  four exceptional zeros in two degree classes and at most six in the
  third. In the first two classes no exceptional zero can be real, so the
  sole remaining possibility is one nonreal reciprocal-conjugate quartet.
  The [verifier](verify_signed_type_iii.py) supplies a finite initial
  certificate; the quartet has not been eliminated in unbounded degree.
- [Five small-parameter negative-sign RH families](small-parameter-rh-attempts.md):
  uniform exceptional-zero bounds of 2, 2, 4, 6, and 8 for the respective
  dihedral orders 5, 6, 8, 10, and 12. The missing endpoint or interlacing
  arguments are explicit. These are not all-degree RH proofs.
- The conjugate-parameter comparison C20 remains partial. The
  [December 6 proof](nonexistence/chinen_c17_c19.md) gives complete
  nonexistence on the large-conjugate negative side, while the corresponding
  small-conjugate all-degree RH assertions remain open. Positive-sign
  elements of the larger rings are outside the nonexistence theorem.
- The intended nonconstant-zeta existence question at `q=6+2sqrt(5)`
  remains open here. The new odd-degree extremal obstruction excludes an
  entire subfamily, without deciding all nonextremals or all even degrees.
- A complete description of the quadratic-power RH parameter set for each
  arbitrary `m` remains open here. The fixed-parameter cutoffs in Chinen–Imamura's
  numerical table are now all resolved, with two corrections. Uniform
  concentration at one is proved, while literal nesting is false.
- [General coefficient criteria](general-rh-criterion.md) give finite
  tests for RH and for the stronger positive-Weil-system condition.
  Structural classifications of invariant families and codes remain
  broader questions.

## Verification and provenance

The [audit record](audit.md) gives the scope of the independent checks,
commands, and archived outputs. Each verifier is a standalone Python script
using SymPy and the standard library; the fixed-parameter cutoff verifier
uses primitive integer Sturm chains and does not require FLINT or numerical
root approximations. Assertions in the original nine verifiers are essential
and must not be disabled. The two new nonexistence verifiers use only the
standard library and explicit checks that remain active under `python -O`.
Their proof, data, logs, and separate manifest are in [nonexistence/](nonexistence/README.md).

The [publication plan](publication-plan.md) recommends five additional papers,
including a standalone paper for the complete nonexistence theorem.

The submitted paper, its source ZIP, and its existing finite certificates
are unchanged. This directory is an additive research record for the
broader followup, with completed and incomplete results kept explicit.
