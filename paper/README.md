# Hexagon submission manuscript

## Riemann hypotheses for formal weight enumerators: conjectures of Chinen and Chinen–Imamura

**Christopher D. Long — December 5, 2026**

This is the unified paper for the three completed result groups. It contains
the full proofs, shared preliminaries, an explicit map to the original
conjectures, an eleven-item bibliography, and reproducibility appendices.

| File | Purpose |
|---|---|
| [main.pdf](main.pdf) | Compiled manuscript |
| [main.tex](main.tex) | Complete standalone LaTeX, including the bibliography |
| [hexagon-source.zip](hexagon-source.zip) | Upload archive containing main.tex alone |
| [submission-metadata.md](submission-metadata.md) | Title, contributor, abstract, keywords, and AI-assistance statement |
| [final-audit.md](final-audit.md) | Final mathematical, citation, source-package, and PDF audit |
| [reference-audit.md](reference-audit.md) | Primary-source checks and precise retrieval limits |
| [reproducibility.md](reproducibility.md) | Verification commands, coverage, and interpretation |
| [verification-manifest.json](verification-manifest.json) | Immutable verification-source identities |
| [artifact-manifest.json](artifact-manifest.json) | SHA-256 identities of the final submission artifacts |
| [build-audit.txt](build-audit.txt) | Recorded assembly and isolated compilation checks |

## Results and scope

1. Every extremal signed classical formal weight enumerator of Type I, II, or
   IV satisfies RH in every admissible degree.
2. Every normalized extremal invariant in Chinen's ring at q = 4/3 satisfies
   RH in every positive even degree. The proof combines an analytic argument
   for every even degree at least 1560 with a rigorous finite certificate
   for the 779 polynomials of degrees 2 through 1558. Simplicity is proved
   only in that finite range.
3. For each fixed integer m at least 2, every real q other than 1 in a
   sufficiently small neighborhood of 1 gives the quadratic-power family
   simple critical-circle zeros. At q = 2, RH holds exactly for m = 2, 3, 4,
   5. For every m at least 6, there are exactly two positive simple real
   zeros off the circle. The coefficient formula also establishes
   Chinen–Imamura Conjecture 6.2 and is credited to the established Duursma
   transform.

The two q = 3/2 RH assertions remain open. None of their unproved auxiliary
hypotheses is used by this paper.

## Rebuild the manuscript

From the repository root, with Python and Tectonic installed:

~~~sh
python scripts/build_submission.py
tectonic --keep-logs --outdir paper paper/main.tex
~~~

The generator draws the audited proofs from the three existing component
manuscripts, consolidates common definitions and lemmas, and adds the editorial
templates in this directory. It checks label and citation completeness.
Edit the component proof sources, the four editorial templates, or the
generator, and regenerate; editing generated main.tex alone will be overwritten.

The upload source is self-contained. It has no local input files, external
bibliography database, figures, executable code, or dependence on the generator.
The archive can be extracted into an empty directory and compiled there.

The verification programs are frozen at revision
[02093e01bb1bbfb68b1f0000acf1f21cfe081136](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/02093e01bb1bbfb68b1f0000acf1f21cfe081136).
That revision identifies the code and archived runs; the unified paper was
prepared afterward. The paper and the manifests preserve this distinction.

## Deposit

Use [hexagon-source.zip](hexagon-source.zip) and the accompanying
[submission metadata](submission-metadata.md). The PDF is supplied separately
for review. Verification code and records are linked from the paper at the
immutable revision above, in accordance with
[Hexagon's source-upload guidance](https://hexagonmath.org/about).

Hexagon received the paper as **hexagon:2612.00543** on December 5, 2026, at
10:17 PM EST (December 6, 03:17 UTC). The receipt confirmed a completed
submission, queued for processing. Moderator approval and publication had not
yet been confirmed.

The submission uses **CC BY 4.0**, names **Christopher D. Long** as contributor,
and declares **Primarily AI-generated** text and **None of this contribution
has been checked and understood by any human.** The contributor explicitly
approved the intellectual-responsibility declarations, license, and submission
terms. Full submitted metadata and the distinct receipt and upload hashes are
recorded in [submission-metadata.md](submission-metadata.md).

Hexagon's private preview compiled successfully to 23 pages. Its bookmark tree
matched the local PDF, and the extracted manuscript content matched after
normalizing font ligatures, whitespace, page numbers, and line-wrap hyphenation.
The rendered catalog abstract and the first and last preview pages were also
inspected. The original manuscript, local review PDF, and uploaded ZIP retain
their recorded hashes.
