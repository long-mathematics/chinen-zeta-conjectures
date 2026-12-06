# Audit and reproducibility record

Research date: December 5, 2026 (America/New_York).
Integration update: December 6, 2026, for the independently developed C17--C19
nonexistence proof and its exact certificate package.

This audit concerns the additive `research/further-conjectures/` notes.
The submitted paper, its source archive, and the original proof packages
were not changed. The mathematical reviews below were independent internal
AI-assisted checks. They are not described as human review, journal review,
or independent external validation.

## 1. Mathematical review

| Result | Independently checked points | Outcome |
|---|---|---|
| Kernel powers and both product families | Original reduced-zeta definition; factorial transform; circle insertion including endpoint multiplicities; beta integral and rational primitive; Möbius/projective identity; Mellin recurrence, strict root spacing and shift bounds; all Euler decay inequalities and persistence of poles. | Complete proof reviewed; no unresolved hypothesis found. |
| Binary and ternary Hamming RH | Simplex coefficient formula; duality exponents and common scalar; reversal coefficients and terminal indices; both uniform tail bounds and five rational small cases; finite Blaschke argument and simplicity; binary `r=3` boundary case. | Complete proof reviewed; no unresolved hypothesis found. |
| Dihedral sharp bounds and transport | Homogeneous basis; inverse variable; Jacobian cancellation; strictly positive coefficients; uniqueness and first-weight signs; Laplacian module identity; necessary MacWilliams hypothesis for the full zeta relation; odd-sector obstruction including `P(1)=1`. | Complete proofs reviewed. The distinction between parity of the primitive power and MacWilliams sign is retained. |
| Determinant–Chebyshev identity | Exact binomial matrix; harmonic projection; both coordinate determinants, including signs and powers of 2, `q`, and `q-1`; extension as a polynomial identity. | Complete all-degree proof reviewed. Publication priority remains qualified. |
| Fifth- and sixth-power parameter intervals | Independent zeta reconstruction; reflected trace sign; complete discriminant and endpoint events; exact cell counts; inclusion of the valid boundary points; exclusion of isolated admissible points at other critical events. | Complete classification reviewed. |
| Fixed quadratic-power cutoffs above one | Differential recurrence; independent derivation from normalized weights; formal-degree reciprocity; endpoint recurrence and permanent negativity; eventual failure for every fixed `q>1`; exact finite Sturm certificates. | Complete classifications reviewed, including the corrected cutoff 70 at `q=21/20`. |
| Fixed quadratic-power cutoffs below one | Generating function and square-root branches; pole coefficient and exact remainder; cancellation in its derivative; logarithmic-derivative obstruction; rational geometric tail bounds; Gaussian-integer witness recurrences and coverage; uniform estimates down to the compactness endpoint `q=0`. | Complete classifications reviewed at `q=1/2,4/5`, including all infinite negative tails. |
| Uniform concentration of all quadratic-power RH parameters | Uniform below-one estimates; exact large-parameter obstruction at `4+2sqrt(3)`; continuity, finite open subcover and persistence on the compact remaining upper interval; all quantifiers and fixed-degree near-one nonemptiness. | Complete asymptotic theorem independently reviewed. No nestedness or width monotonicity is inferred. |
| Complete negative answers to C17--C19 | The original separate-context audit checked the moment obstruction, differential descent, C18 tail inequalities, and finite-certificate logic. The integration pass read the full proof, independently rechecked the negative module, complex-to-real reduction, all first weights, and all-degree coverage, and reran both exact verifiers. | Complete nonexistence for every normalized anti-invariant. C18 is computer-assisted; C17 and C19 have elementary all-degree proofs. No external review is claimed. |
| Signed Type III partial theorem | Exact transformed residual; circle insertion count; reciprocal beta pairing; exclusion of other real roots and simplicity of forced endpoints; published degree transport. | Partial theorem reviewed. Elimination of a possible nonreal quartet remains unproved. |
| Five small-parameter negative-sign families | Differential divisibility and all degree counts; fixed extra factor and its circle roots; Mellin symmetry and central shift; ordered Euler preservation; projective exceptional-zero count; explicit cubic and long coefficient formula. | Partial theorem reviewed. Required endpoint/interlacing signs remain unproved. |
| General RH and positive-Weil criteria | Repeated-root interpolation argument; positive semidefinite rather than merely leading-principal-minor conditions; reciprocal-root integrality; even real-root multiplicities; Möbius inversion for Euler exponents; uniform positive tail. | Effective finite criteria reviewed. No structural classification is claimed. |

## 2. Archived exact runs

Run from the repository root, with Python assertions enabled. SymPy and
the Python standard library suffice for all commands in this table.

| Command | Result and scope | Archived output |
|---|---|---|
| `python research/further-conjectures/verify_kernel_powers.py --extended` | 51 original-definition/reciprocity/Sturm certificates; 27 Mellin cases; 1,248 Euler index and decay cases. | [kernel.txt](logs/kernel.txt) |
| `python research/further-conjectures/verify_hamming_rh.py` | Symbolic coefficient identity; five exact rational bounds; both analytic tail constants; four independently reconstructed code enumerator/zeta examples. | [hamming.txt](logs/hamming.txt) |
| `python research/further-conjectures/verify_dihedral_bounds.py` | Symbolic norm and Jacobian identities for orders 3–16; 281 independent extremal/residue comparisons; 20 differential/zeta comparisons. | [dihedral.txt](logs/dihedral.txt) |
| `python research/further-conjectures/verify_determinant_chebyshev.py` | Exact matrix determinants, product, and recurrence for `n=0,...,8` over `Q[q]`. | [determinant.txt](logs/determinant.txt) |
| `python research/further-conjectures/verify_quadratic_power_intervals.py` | Independent trace definitions, discriminants, resultants, all positive event isolations and exact cell counts for `m=5,6`. | [quadratic-intervals.txt](logs/quadratic-intervals.txt) |
| `python research/further-conjectures/verify_quadratic_power_thresholds.py --small-q` | Complete above-one finite affirmative ranges and first negative endpoints; independent rational-interval counterexample at `q=21/20,m=71`; exact `q=1/2,m=2` counterexample; explicitly bounded small-`q` scans. | [quadratic-thresholds.txt](logs/quadratic-thresholds.txt) |
| `python research/further-conjectures/verify_quadratic_power_small_q.py` | 514 exact Gaussian-integer exclusion certificates; every rational geometric bound and the two base inequalities for infinite tails beginning at `m=100,450`. Combined with the affirmative Sturm certificates, this proves the complete below-one cutoffs. | [quadratic-small-q.txt](logs/quadratic-small-q.txt) |
| `python research/further-conjectures/verify_signed_type_iii.py` | 33 admissible degrees through 134; 1,188 certified zeta zeros; full defining identities and 11 differential transports. This is a finite certificate for an open all-degree assertion. | [signed-type-iii.txt](logs/signed-type-iii.txt) |
| `python research/further-conjectures/verify_small_parameter_reduction.py` | Five exact fixed-factor counts; symbolic Mellin symmetry in degrees 1,3,5,7,9; 18 independent negative `q=4/3` differential constructions and residual-coefficient comparisons. | [small-parameter.txt](logs/small-parameter.txt) |
| `python research/further-conjectures/nonexistence/verify_c18_finite.py` | All 45 even degrees 10--98; 125 exact field identities on complete harmonic bases and 125 positive multiplier certificates; independent constant-coefficient comparisons. | [verification_finite.txt](nonexistence/verification_finite.txt) |
| `python research/further-conjectures/nonexistence/verify_c18_tail.py` | Exact rational certification of the logarithmic root-circle inequality and all constants excluding every first-weight-two C18 candidate in degree at least 100. | [verification_tail.txt](nonexistence/verification_tail.txt) |

All eleven archived commands exited successfully. The original nine were
run on December 5; both imported nonexistence verifiers were independently
rerun successfully during the December 6 integration. The proof notes, rather
than the finite examples, supply the unbounded quantifiers in the complete
algebraic theorems. The finite certificates are essential parts of the
fixed-parameter classifications and the exact interval decompositions.
The Hamming proof uses five finite rational inequalities together with
uniform estimates, not a finite scan presented as an infinite theorem.

The exploratory scripts in `probes/` are **not** verification scripts.
They require mpmath and NumPy and use floating-point root estimates.
Their failure to find candidates is not a nonexistence certificate.

## 3. Corrections caught in this pass

1. The final 2008 Hamming paper proves the binary `r=4` case in Appendix B;
   using only the preprint would have overstated the prior unresolved range.
2. The 2006 kernel conjecture uses a reduced zeta polynomial. Applying its
   circle assertion to the unreduced polynomial would incorrectly include
   the removed roots at 1 and `1/q`.
3. The fifth- and sixth-power trace formulas use a reflected trace
   variable. Independent reconstruction caught and corrected the sign
   convention before the interval proof was finalized.
4. The full Laplacian zeta identity requires the MacWilliams eigenpolynomial
   hypothesis. Without it, the calculation establishes only the appropriate
   truncated coefficient identity.
5. The negative small-parameter Mellin central shift is
   `ell*k+r+1`. It is the middle omitted Laurent index and is treated as a
   real admissible Euler shift, not as an arbitrary exceptional source.
6. The printed quadratic-power upper limit 71 at `q=21/20` is false.
   Exact Sturm counts and two independent endpoint calculations establish
   the corrected limit 70 and exclude every later degree.
7. The printed inclusion of `q=1/2,m=2` is false by the exact factorization
   `(T+1)(T+2)/6`. Literal nesting of all successive parameter sets is also
   false, because `q=1/2` satisfies RH at `m=3`.

## 4. Literature and scope limitations

The [inventory](literature-status.md) gives exact versions, page numbers,
primary links, and the search record. No new result is attributed to a
later publication solely from its abstract. In particular, the full final
Yamagishi 2022 article and the final Chinen 2020 Tokyo Journal of Mathematics
paper were not available in full. A few older expository proceedings also
remain uninspected. These gaps limit claims of exhaustive coverage or
priority; they do not serve as mathematical hypotheses in the new proofs.

The two original extremal `q=3/2` RH assertions were not resumed. The
quadratic-power result at `q=3/2` is explicitly identified as a separate
family throughout the research record. The final verifier sources and
archived outputs of the original nine verifiers are hashed in
[manifest.json](logs/manifest.json). The imported nonexistence package has
its own [manifest](nonexistence/manifest.json) and
[integration provenance](nonexistence/integration.md), including the original
source manifest. Its C18 finite checks certify entire homogeneous spaces,
not a finite collection of selected enumerators.
