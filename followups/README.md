# Six follow-up papers on Chinen’s conjectures

Christopher D. Long submitted all six papers to Hexagon on December 6, 2026. The [first preprint](https://hexagonmath.org/2612.00543v1) remains at version 1. The links use the identifiers on the submission receipts. A record may be unavailable until Hexagon makes it public.

Each paper studies a finite polynomial analogue of the Riemann hypothesis. Under $T=q^{-s}$ the critical line $`\mathrm{Re}\,s=1/2`$ becomes the circle $|T|=q^{-1/2}$. The kernel paper uses Chinen’s reduced zeta polynomial. The other five use the zeta polynomial of a normalized weight enumerator.

| Review PDF | Pages | Source | Submission records | Hexagon |
|---|---:|---|---|---|
| [The Riemann Hypothesis for Signed Type III Weight Enumerators and Sharp Extremal Bounds at q=3/2](divisible-three/main.pdf) | 8 | [TeX](divisible-three/main.tex) · [ZIP](divisible-three/hexagon-source.zip) | [Receipt and metadata](divisible-three/metadata.md) · [Audit](divisible-three/audit.md) | [2612.00571v1](https://hexagonmath.org/abs/2612.00571) |
| [The Riemann Hypothesis for Binary and Ternary Hamming Symmetrizations](hamming/main.pdf) | 4 | [TeX](hamming/main.tex) · [ZIP](hamming/hexagon-source.zip) | [Receipt and metadata](hamming/metadata.md) · [Audit](hamming/audit.md) | [2612.00572v1](https://hexagonmath.org/abs/2612.00572) |
| [An Analogue of the Riemann Hypothesis for Kernel Powers and Dihedral Products](kernels/main.pdf) | 6 | [TeX](kernels/main.tex) · [ZIP](kernels/hexagon-source.zip) | [Receipt and metadata](kernels/metadata.md) · [Audit](kernels/audit.md) | [2612.00573v1](https://hexagonmath.org/abs/2612.00573) |
| [Sharp Parameter Bounds and Nonexistence Results for the Riemann Hypothesis of Formal Weight Enumerators](exclusion/main.pdf) | 9 | [TeX](exclusion/main.tex) · [ZIP](exclusion/hexagon-source.zip) | [Receipt and metadata](exclusion/metadata.md) · [Audit](exclusion/audit.md) | [2612.00578v1](https://hexagonmath.org/abs/2612.00578) |
| [Extremality and the Riemann Hypothesis in Dihedral Modules of Formal Weight Enumerators](dihedral/main.pdf) | 13 | [TeX](dihedral/main.tex) · [ZIP](dihedral/hexagon-source.zip) | [Receipt and metadata](dihedral/metadata.md) · [Audit](dihedral/audit.md) | [2612.00575v1](https://hexagonmath.org/abs/2612.00575) |
| [The Riemann Hypothesis for Quadratic-Power Weight Enumerators: Sharp Parameter Bounds and Concentration](quadratic/main.pdf) | 11 | [TeX](quadratic/main.tex) · [ZIP](quadratic/hexagon-source.zip) | [Receipt and metadata](quadratic/metadata.md) · [Audit](quadratic/audit.md) | [2612.00576v1](https://hexagonmath.org/abs/2612.00576) |

## Why six papers

The [earlier plan](../research/further-conjectures/publication-plan.md) grouped five distinct arguments. We retain those groups and add one companion. The [repository inventory](../README.md#conjecture-inventory) assigns all 25 resolved groups outside the first preprint to these papers. The [final audit](audit.md) explains the seven partial groups and the limits of the review.

1. **Divisibility by three.** Signed Type III completes the family studied in Theorem A of the first preprint. Chinen’s [2021 paper](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf) establishes the ternary prerequisites and proposes two first-weight bounds at the second parameter. Presenting these together gives the shared differential method a clear purpose and allows a direct comparison of the complete and partial circle counts. This lets the first preprint stand as deposited.
2. **Hamming codes.** The simplex reversal and disk estimate form a short independent argument, including simplicity. The object here is the invariant average of two code enumerators.
3. **Kernels.** The 2006 conjecture, both product extensions and the general harmonic theorem use the same reduced polynomial. The two factors removed in this normalization matter.
4. **Existence.** Differential descent and odd moments unify the four existence questions, including the constant-polynomial exception. The classical criterion is an appendix.
5. **Dihedral modules.** Sharp weights and transport feed the two endpoint arguments. The determinant is supporting material, with explicit attribution to Yamagishi.
6. **Quadratic powers.** One parameter space includes the sharp union, decreasing upper endpoints, finite intervals and numerical corrections. This paper cites the earlier near-one and binary results and states the remaining below-one problem.

## Submission details

Each submitted ZIP contains one top-level `main.tex` with an embedded bibliography. The [submission revision](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/daea309a9a776a33271a9a88ee8452a808e413ea/followups) preserves the reviewed files. The PDFs are local review copies. Each receipt summary records the identifier, time, metadata, disclosures and separate hashes for the ZIP and the Hexagon source tree.

All six submissions use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and follow the [first paper’s disclosure conventions](../paper/submission-metadata.md). The text was primarily AI-generated. No human authorship or human checking and understanding was claimed.

## Reproduction

Run the following from the repository root with Python 3, pdfLaTeX, standard TeX Live packages and Poppler installed.

~~~sh
python3 followups/package.py
~~~

The [build script](package.py) creates each ZIP, tests its contents, runs three isolated pdfLaTeX passes with shell escape disabled, checks the final logs, citations and extracted text, then updates the PDFs and [SHA-256 manifest](manifest.json). PDF bytes can differ across TeX installations. The [verification commands and run logs](checks/README.md) are separate from typesetting.
