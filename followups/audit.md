# Final internal audit of the six follow-up papers

December 6, 2026. The [paper index](README.md) links the review PDFs, upload sources, draft metadata and individual audits. All six manuscripts were rebuilt successfully. No deposit or revision was sent to Hexagon. This was an AI-assisted internal mathematical and production review. It does not establish independent human understanding, external refereeing or priority.

## Scope and overlap

The [public first version](https://hexagonmath.org/2612.00543v1) covers seven resolved groups. Its title, contributor, version, Theorems A–C and Sections 2–3 were checked in the [public PDF](https://hexagonmath.org/pdf/2612.00543v1). The original paper directory, source ZIP and research notes are unchanged. The follow-ups cover the other 25 resolved groups exactly once as principal or supporting results. The [README](../README.md#conjecture-inventory) lists all 39 identifiers. C14 applies a classical criterion, C15 has a priority qualification, and C38 corrects two numerical observations.

The partial groups are C20, C25–C27, C31–C32 and C39. The first four require additional results on smaller conjugates. The harmonic product theorem does not prove a statement about a sum. The finite and partial counts at 3/2 do not imply global RH. The sharp union of quadratic parameters is an existence statement over exponents and does not determine every range below one.

## Editorial revision

All six titles identify the family to which the Riemann hypothesis applies. The introductions explain how $T=q^{-s}$ maps the classical critical line to the circle of radius $q^{-1/2}$. In the nonexistence paper the complex variable is $u$ because $s$ already denotes $\sqrt q$. The kernel paper distinguishes a common radius in Chinen’s Definition 2.4 from the specific radii in Conjecture 3.3 and identifies the two factors removed before testing zeros.

We compared the theorem statements and proofs with the [previous versions](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/60dedc33c7515fcf94f4ea042262d9aee142d2af/followups). The mathematical results and inventory classifications are unchanged. We checked the printed titles and keywords against the PDF properties and draft metadata, the abstracts against the sources, and the titles and page counts in the paper index against the rebuilt documents.

## Proof and computational checks

| Detailed review | Checks and their role |
|---|---|
| [Divisibility by three](divisible-three/audit.md) | Repaired the coefficient coverage argument using the signed degree formula. Checked the symbolic derivative identity. A full [degree-2400 rerun](checks/verify_chinen.txt) gave 721,592 simple zeros in 799 polynomials. |
| [Hamming](hamming/audit.md) | Compared preprint and journal numbering and credited the two prior binary cases. Recomputed the five finite sums, including the corrected third ceiling of 220. |
| [Kernels](kernels/audit.md) | Checked normalization, Mellin spacing, Euler decay, multiple roots and the point at infinity. The finite checks are illustrative. |
| [Existence](exclusion/audit.md) | Checked descent, complex coefficients, zero-genus exception and equality case. The analytic bound from degree 100 and 45 smaller exact separations are essential. The [second calculation](checks/verify_determinants.txt) checks 45 denominators and 125 Cramer ratios. |
| [Dihedral](dihedral/audit.md) | Essential checks include 12 initial forms and 948 endpoint pairs at order six, ten initial forms and 90 positive and 2,490 negative endpoint signs at order five. The integration-by-parts certificate also requires the exact polynomial signs. |
| [Quadratic powers](quadratic/audit.md) | Checked both table corrections and all six fixed-parameter ranges. The [sharp-union run](checks/verify_quadratic_power_global_envelope.txt) covers 136 exponents on 763 intervals. A [second algorithm](checks/audit_cover.txt) reproduced 56,894 strict signs and eight rational enclosures. |

All [32 invocations](checks/README.md) passed, including the extended kernel option, the lower-parameter Sturm option and supporting checks for partial groups. This count includes separate options and independent implementations. The [run manifest](checks/runs.json) records programs, arguments and hashes. The original proof inputs are pinned at [e1e09bd](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/e1e09bd704b4df31d8a007b358d588b48287a9a4). Two additional independent checkers are included here for [existence](exclusion/verify_determinants.py) and [quadratic powers](quadratic/audit_cover.py).

We reran all 32 commands for the editorial revision with assertions enabled, using CPython 3.12.16, SymPy 1.14.0 and python-flint 0.9.0. Thirty outputs matched the archived logs byte for byte. Only timing fields differed in the two quadratic threshold runs.

## References

The new citation in each paper is Iwan Duursma’s [*A Riemann hypothesis analogue for self-dual codes*](https://doi.org/10.1090/dimacs/056/09), *Codes and Association Schemes*, DIMACS 56 (2001), 115–124. We compared the [publisher’s bibliographic record](https://api.crossref.org/works/10.1090/dimacs/056/09) with the [author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). Definition 4.1 uses reciprocal roots. For the kernels we also checked [Chinen, pp. 236–238](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf#page=4), including the two unnumbered product observations.

The individual audits above map each bibliography to its sources. All 52 entries, counting repeated works across papers, are cited. We checked bibliographic records, version-specific conjecture numbering, attributions, the sign of the modules, and the distinction between printed conjectures and numerical observations. The final text of [Chinen’s Tokyo paper](https://doi.org/10.3836/tjm/1502179317) and the full text of [Yamagishi’s Chebyshev paper](https://doi.org/10.1007/s00200-020-00469-1) could not be inspected in full. The former is cited by verified [preprint](https://arxiv.org/abs/1709.03396v1) numbering. The latter is cited for its documented scope. No result depends on an uninspected theorem from either final article. Whether the same determinant recurrence or supporting bounds had already appeared there remains unconfirmed.

## Production

The six TeX-only archives were opened and checked byte for byte against their standalone sources. Each was compiled in a clean directory in three passes. The resulting 51 pages were rendered for visual inspection. Final logs contained no unresolved citations, cross-references, missing glyphs or bad boxes. Programs, logs, metadata and data are outside the source ZIPs. The [artifact manifest](manifest.json) records each PDF, ZIP and source hash, page count and number of bibliography entries. No account-level declarations were made on the contributor’s behalf.
