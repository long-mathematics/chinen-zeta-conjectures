# Final audit of the unified submission paper

**Review date:** December 5, 2026 (America/New_York)

**Paper:** *Riemann hypotheses for formal weight enumerators: conjectures of Chinen and Chinen–Imamura*

**Contributor:** Christopher D. Long

## Disposition

**The final internal audit found no remaining mathematical, citation, or
submission-package blocker.** The package contains a complete 23-page
manuscript, its standalone LaTeX source, and a TeX-only upload archive.
The exact final artifact hashes are recorded in
[artifact-manifest.json](artifact-manifest.json).

This is an AI-assisted internal audit of the actual consolidated source,
its mathematical dependencies, its cited sources, and its verification
materials. It is not an external referee report or a machine-checked formal
proof. The manuscript acknowledges the use of AI.

## 1. The theorem statements match the proofs

| Result | Audited conclusion | Boundary retained |
|---|---|---|
| Theorem A: signed classical families | RH for every extremal signed Type I, II, and IV enumerator in every admissible degree | Type IV has odd zeta degree and only its positive critical endpoint is forced |
| Theorem B: q = 4/3 | RH for every normalized extremal invariant in every positive even degree | Simplicity is asserted only in the finite certified range through degree 1558 |
| Theorem C(i): quadratic-power family near q = 1 | For each fixed integer m ≥ 2, a punctured neighborhood of 1 gives 2m − 2 simple critical-circle zeros | The neighborhood may depend on m; q = 1 is coefficient continuation, not the original definition |
| Theorem C(ii): quadratic-power family at q = 2 | RH holds exactly for m = 2, 3, 4, 5; for every m ≥ 6 there are exactly two positive simple real zeros, one below 1/√2 and one between 1/√2 and 1 | The locations of all the other zeros for m ≥ 6 are not classified |
| Proposition 2.1: coefficient inversion | The full coefficient formula holds without an invariance assumption | The established Duursma transform is credited; no new general transform is claimed |

The introduction maps these results to Chinen's Problem 3.3 and Conjectures
3.7 and 4.5, and Chinen–Imamura Conjectures 6.1–6.3. Thus “three” refers to
three completed groups of results, not three individually numbered statements.

Both q = 3/2 RH assertions remain open. The paper does not assume their
unproved root-support or mixed residue-sign hypotheses.

## 2. Mathematical integration and dependency audit

The assembled manuscript was read against all three canonical component
proofs. The generator was also inspected to ensure that consolidation did
not discard necessary hypotheses, equations, or initial cases.

### Common definitions and tools

- The zeta definition permits real q > 0 with q ≠ 1. The functional equation
  uses the integer degree M = n + 2 − 2d and both MacWilliams signs. It
  accommodates q < 1 and odd-degree signed Type IV.
- The two transform normalizations are explicit:
  `B_(m,N) = D_(m,N)/(2m+N)!`. The positive factorial scalar is retained,
  including in the q = 4/3 endpoint-sign calculation.
- The beta identity on the finite interval [0,1] is stated for every complex
  argument. Its improper-integral form is stated initially for a positive
  real argument. The use at the negative endpoint is therefore explicit.
- The Euler lemma requires a nonzero real rational function in lowest terms,
  a positive quadratic denominator, positive decay, and a shift within that
  decay. Its proof counts multiplicities, excludes pole cancellation, and
  handles the boundary shift by a limiting argument.
- Circle insertion allows complex self-inversive inputs, as required when
  individual unit-circle factors are inserted. It retains the multiplicity
  calculation at the common endpoint.

### Signed classical proof

The covariance, transferred divisibility, residual-module argument, and
nonzero lowest-weight coefficient survive consolidation. The three
coefficient transforms retain their prescribed factors.

The integer Euler factors are applied before the bounded residual shifts.
The exact decay bounds, Type II discriminants, translated positive-coefficient
polynomials, and shift inequalities are present. The Cayley-map identities
handle both exceptional denominator roots and the point at infinity.
All ten initial cases remain explicit and close the degrees excluded from
the positive-parameter argument.

### q = 4/3 proof

Here the quadratic residual Euler operator is applied first. Its numerator
has at most four nonreal zeros; subsequent integer factors cannot increase
that count. Removing the two prescribed off-circle factors leaves at most
one possible off-circle reciprocal pair of zeta zeros. The two strict
endpoint signs exclude that pair.

The Lagrange-inversion coefficient identities are explicitly valid in every
admissible degree; the subsequent residual-coefficient estimates require
k ≥ 20, and the endpoint estimates require k ≥ 130. These ranges are
distinguished in the text.

All 32 displayed formulas in the imported uniform-bound, endpoint, and finite
completion sections match the canonical proof after ignoring labels and
whitespace. Both imported tables also match, including every positivity entry
and the verification totals.

### Quadratic-power family

All 17 displayed formulas in the imported near-one, q = 2, and moment
arguments match the canonical proof after ignoring labels and whitespace.

The continuation at q = 1 has fixed degree and simple trace roots strictly
inside (−2,2). Persistence of interval signs proves the claimed neighborhood
for each fixed m. At q = 2, the coefficient-sign identity, six distinct
selected reciprocal indices for m ≥ 6, negative-center bound, Descartes
argument, and P_m(1) = 1 establish exactly the stated two positive simple
roots. The four affirmative cases are handled explicitly.

Appendix B states m ≥ 4 and recalls its coefficient context before using
the moment identity. The moment range, integration-by-parts boundary terms,
strict inequalities, and final use of reciprocity were checked.

## 3. Computational proof and reproducibility

The q = 4/3 finite computation is an essential part of Theorem B:

| Item | Verified coverage |
|---|---|
| Finite parameter range | 0 ≤ k ≤ 129, all residues 0 ≤ r ≤ 5, excluding (0,0) |
| Weight-enumerator degrees | Every positive even degree 2 through 1558 |
| Enumerators | 779 |
| Simple critical-circle zeros | 404,822 |
| Largest zeta degree | 1,040 |
| Analytic tail | k ≥ 130, beginning at degree 1560 |

The two ranges meet without a missing positive even degree.

The certificate constructs exact rational polynomials and verifies reciprocity
before evaluating the real circle function with Arb ball arithmetic. Only
intervals excluding zero receive a sign. Undecided samples are skipped, and
opposite signs at consecutive retained samples define disjoint open intervals.
The resulting g upper-semicircle zeros and their g distinct conjugates exhaust
degree 2g. This proves the finite circle property and simplicity, rather than
merely locating approximate roots near the circle.

The signed and Chinen–Imamura verification programs check exact algebra in
analytic proofs. Their finite checks are not used in place of all-degree
arguments.

The code and archived outputs are frozen at
[02093e01bb1bbfb68b1f0000acf1f21cfe081136](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/02093e01bb1bbfb68b1f0000acf1f21cfe081136).
All eight files listed in [verification-manifest.json](verification-manifest.json)
were checked against their recorded SHA-256 values and byte counts: three
verifiers, three canonical proof sources, and two execution records.

The earlier pre-submission review reran the strengthened signed verifier and
the unchanged Chinen–Imamura verifier and performed targeted exact q = 4/3
checks. **The unchanged full 779-polynomial q = 4/3 run was not repeated during
final manuscript assembly.** Its complete archived run, source identity, and
certificate logic were checked. The paper and reproducibility guide disclose
this explicitly.

## 4. Citation and attribution audit

The bibliography contains **11 entries**, all cited. The final source has
**25 citation commands**. Each original problem/conjecture locator and each
precisely cited external identity was checked against accessible primary text.
Publication metadata and software versions were checked against publishers,
authors' institutional records, or official project records.

The detailed [reference audit](reference-audit.md) records the supporting
sources and limitations. In particular:

- The statement numbers for Chinen's 2017 paper are tied explicitly to
  arXiv:1709.03396v1. Its published counterpart has a different title; the
  journal metadata is recorded without pretending that its numbering was
  inspected.
- Chinen–Imamura Conjectures 6.1 and 6.2 are on p. 73, and Conjecture 6.3
  is on p. 74. The submitted statements preserve or strengthen the original
  quantifiers.
- The normalized-weight transform is credited to Duursma through the
  directly inspected Kaneko–Yamagishi Proposition 2.2, p. 444. Their equation
  (2.1), p. 445, supplies the checked signed real-parameter functional equation.
- The differential-operator lineage is credited to Duursma and Okuda through
  Chinen's Section 2. The earlier Long work is identified as a versioned
  Hexagon preprint and is credited for the preservation framework.
- The new paper proves all preservation lemmas it needs. It does not assume
  the RH conclusion of that earlier preprint.
- Duursma's 2001 full text and Chinen's 2020 journal-version full text were
  unavailable in this audit. Their publication metadata was verified, and
  the precise dependencies use accessible primary sources. Optional DOI
  links that could not be independently confirmed were omitted in favor of
  checked versioned or publisher links.

No incorrect bibliographic item, wrong conjecture number, unsupported pinpoint
locator, or missing indispensable cited dependency remained in the final
reference review.

## 5. Source-package and PDF audit

The source has **51 unique labels** and **105 resolved internal references**.
The audit found no duplicate labels, unresolved references, unused bibliography
entries, or undefined citation keys.

The main source compiles with **Tectonic 0.17.0** to **23 pages**. Both the
repository build and the isolated source-archive build have:

- zero LaTeX warnings;
- zero overfull or underfull box warnings;
- zero undefined references or citation warnings.

The archive contains **main.tex only**, including its bibliography. It has
no external document inputs, figure files, bibliography database, executable
verification code, or dependency on the assembly script.

The archive was extracted into a fresh directory and compiled successfully.
Its TeX bytes match the repository source. The independently compiled PDF
has the same page count, extracted text on every page, and bookmark tree as
the supplied PDF.

Every page of the final PDF was rendered and visually inspected for clipping,
overlap, broken formulas, table overflow, and unreadable references. The dense
theorem, lemma, initial-case, coefficient-table, and bibliography pages were
also inspected at larger scale. No layout defect remained.

See [build-audit.txt](build-audit.txt) for the recorded package checks and
[artifact-manifest.json](artifact-manifest.json) for exact file identities.

## 6. Submission state

The complete paper, upload archive, submission metadata, and audit materials
are prepared. The package follows
[Hexagon's published source-upload guidance](https://hexagonmath.org/about):
verification code is linked at an immutable external revision.

### Submission update: December 5, 2026, 10:17 PM EST

Hexagon confirmed receipt of the paper as **hexagon:2612.00543**, with received
time December 6, 2026, 03:17 UTC (the receipt displays minute precision).
Its status at receipt was **Submitted — processing**, queued for processing.
This confirms submission; moderator approval and publication had not yet been
confirmed.

The contributor explicitly approved the three intellectual-responsibility
declarations, CC BY 4.0, and Hexagon's submission terms. The submitted human
understanding declaration is **None of this contribution has been checked and
understood by any human.** The text is declared **Primarily AI-generated**.

Before submission, Hexagon compiled the source successfully with its TeX Live
2025 toolchain. The private preview has 23 pages and the same bookmark tree as
the audited local PDF. Its extracted content matches after normalization of
font ligatures, whitespace, page numbers, and line-wrap hyphenation. The
rendered catalog abstract and first and last preview pages were inspected.
These checks do not constitute human mathematical review, and the unchanged
full finite-range certificate was not rerun.

The received source-package SHA-256 and original uploaded ZIP SHA-256 are
recorded separately in [submission-metadata.md](submission-metadata.md) and
[artifact-manifest.json](artifact-manifest.json). The TeX, local PDF, upload
archive, proof sources, verification programs, and archived runs are unchanged
by this submission-status update.
