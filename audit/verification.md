# Verification and scope

Research audit: December 5, 2026. Original repository state:
[`a126cee841412c57d2333cad3a82f4998909dc9a`](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/a126cee841412c57d2333cad3a82f4998909dc9a).

## Mathematical status

The new manuscripts supply complete arguments for the signed classical Types I,
II, and IV, every extremal invariant at q=4/3, and Chinen–Imamura Conjectures
6.1–6.3. They were developed with AI assistance under Christopher D. Long's
direction and received separate internal mathematical cross-checks. They await
independent external review. These are mathematical manuscripts with executable
algebra and interval certificates, not formal proof-assistant verifications.

The all-degree q=3/2 RH assertions remain open for both signs. The existing
first-weight proofs and the existing finite certificate are separate results.

Chinen–Imamura Conjecture 6.2 follows from an explicit inversion of Duursma's
defining transform, and also from the standard normalized-weight identity
recorded in Kaneko–Yamagishi, Proposition 2.2. The manuscript does not claim a
new general transform.

## Checks performed

The [complete publication-run output](verification-output.txt) records the
successful results and the SHA-256 hashes of the three packaged verifiers.

| Program | Completed checks | Role in the proof |
|---|---|---|
| [`signed-classical/verify.py`](../signed-classical/verify.py) | Ten initial cases; thirty full coefficient transforms; seven complete contour/Euler identities over exact algebraic fields. | Checks algebra in the displayed analytic all-degree proof. |
| [`chinen-imamura/verify.py`](../chinen-imamura/verify.py) | General inverse in 39 non-invariant examples; symbolic-parameter identities for m=2,...,9; differential identity for m=4,...,20; the four affirmative q=2 cases; uniform negative-center bound. | Checks identities in the two analytic all-degree arguments. |
| [`q-4-3/verify.py`](../q-4-3/verify.py) | Eighteen exact differential, parameter, and zeta-transform checks; every rational tail inequality; all 779 initial polynomials, with 404,822 simple critical-circle zeros. | The validated finite range is an essential part of the all-degree proof. |
| Existing [`q-3-2/verify_chinen.py`](../q-3-2/verify_chinen.py) | Rerun through degree 240: 7,352 certified zeros. | A checked initial part of the repository's existing finite evidence. |

The original q=3/2 manuscript reports 721,592 zeros through degree 2400. That
full range was not independently rerun during this audit. It is finite evidence
and is not used as an all-degree proof.

The new programs were run with Python 3.12.16, SymPy 1.14.0, and python-flint
0.9.0 as applicable. All three refuse optimized Python because their assertions
are required for verification. Run the pinned commands in the main
[README](../README.md#reproduce-the-verification).

## The essential q=4/3 certificate

The analytic argument applies to n=12k+2r with k>=130 and 0<=r<=5, hence every
even degree n>=1560. The default verifier covers k=0,...,129 in all six residue
classes, omitting degree zero. This is exactly every positive even degree
through 1558: 779 enumerators and 404,822 zeta zeros. The largest zeta-polynomial
degree is 1040.

The program constructs the enumerators and zeta polynomials over the rationals,
checks the complete reciprocal functional equation, and independently solves
the defining triangular system in the small degrees. Rigorous Arb interval
signs of the associated real trigonometric polynomial certify half the degree
in distinct upper-semicircle zeros. Conjugation exhausts the degree and proves
simplicity in the finite range. The infinite-tail proof does not assert
simplicity.

## Publication preparation

Each of the three manuscripts received a separate final read-only publication
review. No blocking mathematical issue was found. The preparation added an
explicit initial real-domain qualification to the signed-family beta integral,
assertion guards to the verifiers, consistent repository paths, pinned run
commands, and regenerated PDFs.

The original six q=3/2 source, PDF, and verifier files are retained unchanged.
The combined report is generated from the three canonical LaTeX sources by
[`scripts/build_report.py`](../scripts/build_report.py); its generated LaTeX is
written to the ignored `build/` directory. This avoids maintaining a second
editable copy of the proofs. The published PDFs are checked for unresolved
references and text overflow.

## Follow-up: q=3/2 structural results

The later December 5 proof attempt produced the standalone
[`q-3-2/structure.tex`](../q-3-2/structure.tex) and
[PDF](../q-3-2/structure.pdf). It proves the fixed quartic circle factor in
both nu=3 families, positive tetrahedral coefficients for all eight extremal
families, and the sharp monotonicity boundary of the base saddle map.
Neither full RH assertion is claimed. The preceding combined research report
remains the report on the three resolved conjecture groups.

Independent internal reviews checked the all-degree quartic argument for
both signs, the two endpoint cancellations, the four initial coefficient
inversions, and the positivity proof including its small-index cases. No
blocking mathematical issue was found.

The new [`verify_structure.py`](../q-3-2/verify_structure.py), run with Python
3.12.16, python-flint 0.9.0, and SymPy 1.14.0, checks the homogeneous identities,
four exact initial quartic divisions, 103 complete tetrahedral expansions
through k=12, and the rational saddle-map identities. It refuses optimized
Python. The [recorded output](structure-verification-output.txt) includes its
SHA-256 hash. The finite expansions check the algebra; the all-degree
positivity conclusion comes from the displayed analytic proof.

## Follow-up: growing blocks and the quartic local model

The structural note now includes four further statements with explicit scope:
real-rooted atoms in an exact decomposition of the base residual; a
counterexample to an unrestricted positive-residual preservation claim; a
real and simple zero theorem for the quartic limiting function, with eventual
reality in each fixed scaled window and an unspecified growing window
obtained diagonally; and an equivalent weighted Hermite
matrix criterion for both signs, with one fixed rank-one correction.
The first, second, and local statements do not prove all-degree zeta RH.
The last is an exact reformulation whose uniform positivity remains unproved.

The new [`verify_block_criterion.py`](../q-3-2/verify_block_criterion.py)
uses rational arithmetic and exact Sturm counts. Its default run checks
the forced trace factor; twelve positive, negative, endpoint, multiplicity,
and common-factor examples; six explicit positive-residual counterexamples;
nine real-rooted atoms; six adjacent-pair bounds; nineteen triangular
identities; and all twenty-three extremal matrices through $k=2$, with
largest matrix size 32. It independently reconstructs each zeta polynomial
from its trace polynomial and checks the corrected quadratic-form identity.
The [recorded output](block-verification-output.txt) includes the verifier's
SHA-256 hash. The program refuses optimized Python.

The local theorem is analytic: an exact Euler identity at parameter zero
provides real-rooted rational approximants, a dominated-convergence argument
gives the quartic Wright limit, and Hadamard factorization and a differential
equation establish reality and simplicity. A separately checked diagonal
argument controls unboundedly many zeros in a shrinking original-coordinate
neighborhood, but provides no numerical degree threshold or effective
window-growth rate. Separate internal reviews checked
the block formulas, local proof, matrix criterion, and their stated limits.
The updated PDF was rebuilt and reviewed; both all-degree RH assertions
remain open.


## Follow-up: actual extremal pencil and Mellin localization

The [conditional closure note](../q-3-2/uniform-closure.md) gives the exact
fourth-order relation for all eight actual residual spaces, together with a
proved sufficient interlacing lemma. It explicitly restricts the actual
parameter to $m=3k-4$, $k\ge2$, and cancels the known common quadratic in
the two $\nu=3$ families. Its auxiliary support and mixed-residue
hypotheses remain unproved uniformly; the endpoint hypotheses were
subsequently proved as recorded below. The note also disproves the
stronger assertion that every intermediate Krawtchouk continuant preserves
real-rootedness: the first one fails on an explicit positive-rooted input
for every $m\ge25$. This does not disprove the completed operator or RH.

The [new verifier](../q-3-2/verify_uniform_closure.py) uses exact rational
arithmetic, symbolic identities, finite-field rank certificates, and optional
Arb diagnostics. Its recorded run checks:

- 48 source transvectant identities: six values $M=3,4,5,6,7,8$ in each of
  the eight classes. After division by the input form, the difference is a
  polynomial in $M$ of degree at most five over a rational function field.
  These six identities therefore certify the source relation for all
  $M\ge3$, by polynomial interpolation.
- Nine symbolic monomial certificates of the inverse-binomial duality,
  with both degree indices left symbolic. The actual sheared supports
  keep every shifted exponent inside the coefficient range; an unrestricted
  boundary identity is not assumed.
- 16 fourth-order shadow identities and 16 actual normalizations against
  independently constructed defining-equation zeta polynomials. The latter
  also recover the pencil coefficient independently by reduction modulo $e$.
- Four exact rank obstructions to an order-three polynomial-coefficient
  relation, each paired with its order-four check.
- The symbolic cubic counterexample to the first-continuant preservation
  claim, including its exact threshold $m=25$.
- 29 finite Arb checks of the proposed support, residue, and endpoint
  conditions. Disjoint ordered real sign-change intervals exhaust each
  auxiliary degree; interval arithmetic certifies all residue signs. The
  largest auxiliary degree is 170.

The [machine-readable report](uniform-closure-verification.json) records
these results. The program refuses optimized Python. The finite diagnostics
are evidence for the missing hypotheses, not an all-degree RH proof.

The [Mellin localization source](../q-3-2/mellin-localization.tex) and
[PDF](../q-3-2/mellin-localization.pdf) prove at least $4m$ positive sign
changes and at most $r$ distinct negative zeros for a residual of degree
$r\le m$. The proofs use exact Mellin identities, a Chebyshev argument, and
strict total positivity of three explicit logistic kernels. The note also
derives positive trace weights and a real-face Markov integral. It does
not identify the resulting system with a complete positive orthogonality
system or claim a complete root count.

Separate read-only mathematical reviews checked the conditional lemma,
source/trace normalization, symbolic duality, total-positivity argument,
Mellin phase and convergence strip, and trace Jacobian. The Mellin PDF was
rebuilt and checked. Both all-degree $q=3/2$ RH assertions remain open.

## Follow-up: endpoint conditions proved in unbounded degree

The [endpoint theorem](../q-3-2/endpoint-signs.md) proves condition (6) of
the conditional closure criterion in every actual degree and all eight
classes. It establishes $0<\mu<2$, the strict bound
$\mathcal H/\mathcal A(-\sqrt6)<-5/2$, and positivity of
$\mathcal H/\mathcal A(\rho_-)$ after common-factor cancellation.
The canceled denominator is proved nonzero at both endpoints.

The proof is independent of the remaining auxiliary-support and residue
conditions. Positive coefficient ratios bound the actual scalar; an
explicit real integral pairing and concentration estimate handle the left
endpoint for every $M\ge150$; a reversed radial integral and a signed-tail
bound handle the other endpoint, including the first nonzero coefficient
when $\nu=3$.

The [endpoint verifier](../q-3-2/verify_endpoints.py) checks every fixed
algebraic inequality and all 392 actual cases below the analytic threshold,
$2\le k\le50$. It uses rational arithmetic and exact signs in
$\mathbb Q(\sqrt3)$ and $\mathbb Q(\sqrt6)$; no floating point or numerical
root finding enters this proof certificate. The two constructions of
$\mu$ agree in all 392 cases. Sixteen parameter cases independently check
both integral normalizations, for 32 exact comparisons. The
[recorded JSON](endpoint-verification.json) includes the positive-coefficient
certificates, all finite records, and the verifier's SHA-256 hash.

Separate internal reviews rederived the scalar formula, checked the
reciprocal pairing and its signs, audited both uniform tail estimates,
and checked the reversed face integral and its $\nu=3$ cancellation.
An independent full execution passed all finite and algebraic checks.
One monotonicity wording error was corrected: the rational upper bounds
first decrease with $\nu$; after setting $\nu=0$, they decrease with $k$.
The estimates and numerical thresholds were unaffected.

The [quartic-operator note](../q-3-2/quartic-gram.md) also proves an exact
all-degree anticommutator and positive Fischer identity, including the
quartic ladders in both $G$ parity sectors. Its
[symbolic verifier](../q-3-2/verify_quartic_gram.py) checks the identities
with symbolic degree parameters, the adjoint weight ratios, the source
Jacobi coefficients, and the dual trace factors. The
[recorded output](quartic-gram-verification.txt) includes its hash.
An independent review checked the coordinate normalization, both parity
sectors, the positive Jacobi weight ratios, and the Bezoutian sign
convention; its symbolic verification also passed.
Source-space positivity has not been identified with the required trace
Bezoutian. Conditions (4) and (5), and therefore both full RH assertions,
remain open.
