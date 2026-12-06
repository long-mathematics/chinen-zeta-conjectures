# Proposed followup papers

Updated December 6, 2026 after integration of C17--C19, the second-pass
closures of C13, C14, and C24, the third-pass completion of C28, and the
fourth-pass completion of C04 and sharp global union within C39.
This is a publication plan, not a record of submissions.

The completed followup results naturally form **five additional papers**
beyond the existing Hexagon manuscript 2612.00543. The previous four-paper
recommendation was made before the nonexistence proof was available.

| Proposed paper | Material | Principal contribution |
|---|---|---|
| The Riemann hypothesis for binary and ternary Hamming symmetrizations | C10--C11; [proof](hamming-rh.md) | Both complete families, simplicity, and completion of Chinen's Hamming construction when combined with his published cases. |
| Critical-circle zeros for Chinen's kernel powers and their products | C05--C09; [original proof](kernel-powers.md), [general dihedral products](dihedral-kernel-products.md) | Three kernel assertions, both unrestricted products, a Mellin root-spacing theorem, and a general product theorem for all harmonic orders and allowed angle embeddings. |
| Zeta polynomials of quadratic powers: exact RH ranges and parameter concentration | C36--C38 and the precise theorems associated with C39; [upper-side classification](quadratic-power-upper-classification.md), [sharp global union](quadratic-power-global-envelope.md), [cutoffs](quadratic-power-thresholds.md), [below-one proof](quadratic-power-small-q.md), [intervals](quadratic-power-intervals.md) | Complete classification for every `q>1`, the sharp union over all degrees with unique lower-endpoint degree, exact Catalan endpoints and their shrinking rate, uniform concentration, fixed-parameter classifications, fifth- and sixth-power intervals, and two corrected numerical observations. |
| Sharp parameter obstructions and four RH existence questions | C13 and C17--C19; [sharp obstruction](golden-invariant-nonexistence.md), [three negative-sector proofs](nonexistence/README.md) | The sharp universal obstruction `q>4+2sqrt(3)`, the quadratic-only classification in the golden invariant ring, and complete nonexistence in the three large-conjugate negative modules. |
| Extremality and RH in dihedral invariant modules | C12, C16, C22--C24, C28; [bounds](dihedral-bounds.md), [negative q=4/3 RH](negative-q43-rh.md), [small-golden RH](small-golden-rh-completion.md), [determinant](determinant-chebyshev.md) | Sharp extremality, uniqueness and coefficient signs, followed by all-degree RH in the negative `q=4/3` and `q=6-2sqrt(5)` modules. The determinant identity may be supporting material after the priority comparison. |

## Why the nonexistence theorem is a separate paper

The new proof has a coherent method independent of the sharp extremal
bound and the determinant identity. Differential descent reduces any first
weight to two; odd logarithmic root moments exclude C17 and C19 in every
degree. C18 uses a root-circle logarithmic inequality, a Cauchy estimate,
and positive linear certificates on complete finite homogeneous spaces.
The nonexistence paper therefore does not need the older extremal residue
argument, uniqueness theorem, or determinant computation as premises.

All three negative answers should remain together: they are the three
cases of Chinen's Problem 6.2(ii). The statement concerns the negative
homogeneous components, not every member of the larger generated rings.
C18 has an essential exact computer-assisted finite component; C17 and
C19 have elementary all-degree moment arguments.

The new C13 theorem belongs in this same paper: it extends the moment
method to odd degree and both signs, and gives the sharp universal
parameter threshold. Its statement must retain the constant-zeta
quadratic exception. Thus the combined paper answers four existence
questions, with three complete negative-sector exclusions and one
quadratic-only classification.

The nonexistence paper deserves an early place in the preparation order,
alongside Hamming, kernels, and quadratic concentration. It has no
dependency on the unresolved determinant-priority comparison.

## The signed Type III completion

C04 is now completely proved in [signed-type-iii-completion.md](signed-type-iii-completion.md).
Its positive weighted-derivative identity completes the fourth signed classical
family and includes a general quartic-Jacobian circle theorem. The natural
placement is a carefully prepared revision or companion to the signed-classical
part of the existing Hexagon manuscript, rather than grouping it with the
three still-open higher dihedral RH families. The proof has no essential
finite-degree completion, and its comparison integral is reproduced in full.

This repository update records the new proof separately. It does not modify
or resubmit the existing PDF, standalone source, or source ZIP. Preparing a
new manuscript version would require integrating the new statement,
dependencies, and citations consistently throughout that manuscript.

## Prior work and scope

- The Hamming introduction must credit the already treated binary `r=4`
  case in the final 2008 paper; simplicity here concerns the binary and
  ternary families.
- The kernel paper must retain the reduced-zeta normalization and cite the
  provenance of the preservation tools. The new general dihedral theorem
  concerns reduced zeta polynomials when the kernel exponent is at least two;
  exponents zero and one give a coefficient-transform theorem only.
- The quadratic paper should cite the existing manuscript for the fixed-degree
  near-one theorem, the `q=2` classification, and coefficient inversion.
  Its new sharp lower endpoint requires the 763 exact interval certificates
  and the uniform analytic tail; those are essential proof components.
- The structural dihedral paper must compare its statements with Yamagishi's
  full 2022 paper and Chinen's final 2020 text before making priority claims.
  The determinant can be a supporting alternative proof if it is already known.
- C20 remains partial: the large-conjugate nonexistence side is now complete,
  while the corresponding small-conjugate all-degree RH statements remain open.
- The negative `q=4/3` and `q=6-2sqrt(5)` RH theorems are now complete
  and should be main results of the dihedral paper, with their derivative
  identities, uniform endpoint estimates, and essential exact finite
  completions made explicit. The positive-sign `q=4/3` theorem
  in the submitted manuscript is prior related work, not a new claim here.
- C14 is answered by a full-scope application of the classical
  Hermite–Sylvester criterion. It is suitable as an effective-criteria
  section or appendix, not as a separate paper or a new classification
  theorem.
- Both extremal `q=3/2` RH assertions remain open after renewed attempts.
  The all-eight-family partial count and actual-pencil local-window theorem
  are proved partial results. Their local windows do not establish full RH.

The bounded-exception theorems for the three remaining small negative-sign
families could support a later paper centered on uniform exceptional-zero
bounds, with the general kernel theorem as related work. Their full RH
assertions remain open. Signed Type III is now a completed theorem and
should be presented with that stronger conclusion.

The inventory now contains 32 solved and 7 partially solved assertion
groups, with no wholly unsolved group. These are bookkeeping groups, not
a count of 32 new conjectures, and the partial groups still contain open
mathematical assertions. The proof notes record internal audit rather than
external review. No new manuscript has been submitted under this plan.
