# Six follow-up papers on Chinen’s conjectures

Prepared December 6, 2026 for later submission to Hexagon. **No follow-up has been submitted.** Christopher D. Long is the contributor, consistent with the [first preprint](https://hexagonmath.org/2612.00543v1). Its deposited files are unchanged.

| Review PDF | Pages | Source | Preparation records |
|---|---:|---|---|
| [Extremal weight enumerators divisible by three at parameters 3 and 3/2](divisible-three/main.pdf) | 8 | [TeX](divisible-three/main.tex) · [ZIP](divisible-three/hexagon-source.zip) | [Metadata](divisible-three/metadata.md) · [Audit](divisible-three/audit.md) |
| [Simple zeta zeros for binary and ternary Hamming symmetrizations](hamming/main.pdf) | 3 | [TeX](hamming/main.tex) · [ZIP](hamming/hexagon-source.zip) | [Metadata](hamming/metadata.md) · [Audit](hamming/audit.md) |
| [Critical-circle zeros for kernel powers and dihedral products](kernels/main.pdf) | 5 | [TeX](kernels/main.tex) · [ZIP](kernels/hexagon-source.zip) | [Metadata](kernels/metadata.md) · [Audit](kernels/audit.md) |
| [A sharp parameter bound and four existence questions for zeta polynomials of weight enumerators](exclusion/main.pdf) | 9 | [TeX](exclusion/main.tex) · [ZIP](exclusion/hexagon-source.zip) | [Metadata](exclusion/metadata.md) · [Audit](exclusion/audit.md) |
| [Sharp weights and critical-circle zeros in dihedral modules of formal weight enumerators](dihedral/main.pdf) | 13 | [TeX](dihedral/main.tex) · [ZIP](dihedral/hexagon-source.zip) | [Metadata](dihedral/metadata.md) · [Audit](dihedral/audit.md) |
| [Zeta polynomials of quadratic powers: sharp parameter bounds and concentration](quadratic/main.pdf) | 11 | [TeX](quadratic/main.tex) · [ZIP](quadratic/hexagon-source.zip) | [Metadata](quadratic/metadata.md) · [Audit](quadratic/audit.md) |

## Why six papers

The [earlier plan](../research/further-conjectures/publication-plan.md) grouped five distinct arguments. We retain those groups and add one companion. The [repository inventory](../README.md#conjecture-inventory) assigns all 25 resolved groups outside the first preprint to these papers. The [final audit](audit.md) explains the seven partial groups and the limits of the review.

1. **Divisibility by three.** Signed Type III completes the family studied in Theorem A of the first preprint. Chinen’s [2021 paper](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf) treats precisely the ternary prerequisites and the two weight bounds at the second parameter. Presenting these together gives the shared differential method a clear purpose and allows a direct comparison of the complete and partial circle counts. The companion adds the two previously separate first-weight proofs without duplicating the first preprint. We recommend keeping version 1 intact.
2. **Hamming codes.** The simplex reversal and disk estimate form a short independent argument, including simplicity. The object here is the invariant average of two code enumerators.
3. **Kernels.** The 2006 conjecture, both product extensions and the general harmonic theorem use the same reduced polynomial. The two factors removed in this normalization matter.
4. **Existence.** Differential descent and odd moments unify the four existence questions, including the constant-polynomial exception. The classical criterion is an appendix.
5. **Dihedral modules.** Sharp weights and transport feed the two endpoint arguments. The determinant is supporting material, with explicit attribution to Yamagishi.
6. **Quadratic powers.** One parameter space includes the sharp union, decreasing upper endpoints, finite intervals and numerical corrections. This paper cites the earlier near-one and binary results and states the remaining below-one problem.

## Preparing a deposit

Each ZIP contains only a top-level main.tex with an embedded bibliography. Select the ZIP for the intended paper. The PDF is a review copy. Verification code and data remain on GitHub. The [metadata files](divisible-three/metadata.md) follow the same layout in each directory and contain draft abstracts, classifications, comments and provenance. The [Hexagon guidance](https://hexagonmath.org/about) describes the source, contributor, license and disclosure process. The human-understanding disclosure and submission declarations must reflect the contributor’s assessment at the time of deposit.

## Reproduction

Run the following from the repository root with Python 3, pdfLaTeX, standard TeX Live packages and Poppler installed.

~~~sh
python3 followups/package.py
~~~

The [build script](package.py) creates each ZIP, tests its contents, runs three isolated pdfLaTeX passes with shell escape disabled, checks the final logs, citations and extracted text, then updates the PDFs and [SHA-256 manifest](manifest.json). PDF bytes can differ across TeX installations. The [verification commands and run logs](checks/README.md) are separate from typesetting.
