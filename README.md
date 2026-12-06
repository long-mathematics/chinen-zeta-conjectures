# Chinen's zeta conjectures for weight enumerators

This repository studies conjectures about Duursma zeta polynomials, including
the original four groups of questions and a broader source-by-source survey.
For an enumerator with parameter $q$, the Riemann hypothesis (RH) means that every
zero of its zeta polynomial $P(T)$ lies on $|T|=1/\sqrt q$.

**Original submission results, December 5, 2026:** the manuscripts below give complete proofs for the
signed classical Types I, II, and IV; every extremal invariant at $q=4/3$; and
Chinen–Imamura Conjectures 6.1–6.3. **The all-degree $q=3/2$ RH assertions remain
open for both MacWilliams signs.** The $q=3/2$ first-weight bounds were already
proved in the original notes.

Start with the **[unified submission paper](paper/main.pdf)**,
*Riemann hypotheses for formal weight enumerators: conjectures of Chinen and
Chinen–Imamura*. The **[standalone LaTeX](paper/main.tex)** and
**[Hexagon source ZIP](paper/hexagon-source.zip)** contain the complete paper
and bibliography. See the **[final audit](paper/final-audit.md)**,
[reference checks](paper/reference-audit.md), and
[submission package guide](paper/README.md).

The earlier **[combined research report](audit/chinen-conjectures-audit.pdf)**
preserves the three component proofs and the precise remaining problem. The
[verification and scope record](audit/verification.md) distinguishes analytic
proofs, the essential finite certificate, and finite evidence for the open case.
The new manuscripts were developed with AI assistance under Christopher D.
Long's direction and received separate internal mathematical cross-checks;
they await independent external review.

The [pre-submission review](audit/submission-readiness.md) records the proof
checks and corrections made before consolidation. The unified paper now
includes the checked citations, shared preliminaries, complete proofs, and
reproducibility appendices. Hexagon received the paper as **hexagon:2612.00543**
on December 5, 2026, at 10:17 PM EST (December 6, 03:17 UTC). At receipt, the
submission was queued for processing; moderator approval and publication had
not yet been confirmed. See the [submission record](paper/submission-metadata.md)
for the license, disclosures, and receipt details.

## Broader literature survey and further results

The **[further-conjectures research record](research/further-conjectures/README.md)**
now includes a **[conjecture-by-conjecture status inventory](research/further-conjectures/literature-status.md)**,
complete new proofs, exact verifiers, and explicit accounts of the remaining
gaps. The complete results cover the three 2006 kernel-power RH assertions
and both product extensions, binary and ternary Hamming symmetrizations,
the determinant–Chebyshev identity, sharp dihedral first-weight bounds,
and further quadratic-power interval and cutoff questions.

The December 6 followup also gives **complete negative answers to C17--C19**:
no normalized anti-invariant in any admissible degree satisfies RH at
$q=4+2\sqrt2$, $2+2/\sqrt5$, or $8+4\sqrt3$.
The [nonexistence proof and exact certificates](research/further-conjectures/nonexistence/README.md)
cover arbitrary complex coefficients, all first weights, and nonextremal
forms. C18 combines a complete exact finite certificate with an analytic
tail; C17 and C19 have elementary all-degree moment obstructions.

A second pass closes two more substantive questions. The
[sharp parameter obstruction](research/further-conjectures/golden-invariant-nonexistence.md)
proves that at $q=6+2\sqrt5$ the only normalized RH member is the quadratic
generator with constant zeta polynomial; no nonconstant-zeta example exists
(C13). More generally, this holds for every even-in-$y$ MacWilliams
eigenpolynomial when $q>4+2\sqrt3$, with a sharp threshold. The
[negative-sign $q=4/3$ theorem](research/further-conjectures/negative-q43-rh.md)
proves RH for every extremal in that module (C24), by new endpoint-derivative
estimates and a certified finite completion.

The [general coefficient criterion](research/further-conjectures/general-rh-criterion.md)
also answers C14 in its stated equivalent-condition sense for all degrees
and all $q>0$, $q\ne1$. This is an application of classical Hermite theory,
with its full scope made explicit; it is not a new structural classification.

Two numerical entries in Chinen–Imamura's 2021 table are corrected:
at $q=21/20$ the exact quadratic-power cutoff is **$m=70$, not 71**;
at $q=1/2,m=2$, the polynomial $(T+1)(T+2)/6$ fails RH, and the complete
corrected range at that parameter is $m=3,4,5$. All six fixed-parameter
rows are now classified in unbounded degree. The admissible parameters
also concentrate uniformly at $q=1$ as the degree grows.
The [cutoff proof](research/further-conjectures/quadratic-power-thresholds.md)
contains the exact counterexamples and infinite-tail argument.

The third pass completes **C28: every negative-sign extremal at
$q=6-2\sqrt5$ satisfies RH in every admissible degree**. The
[proof and exact certificates](research/further-conjectures/small-golden-rh-completion.md)
combine a positive beta-moment bound, an integration-by-parts certificate
valid in unbounded degree, and an exact finite completion. This closes
the last endpoint inequality left by the earlier order-five reduction.

The same pass gives a [complete quadratic-power classification for every
$q>1$](research/further-conjectures/quadratic-power-upper-classification.md).
For each $m\ge2$, RH holds exactly for $1<q\le\beta_m$, where the explicit
Catalan endpoints strictly decrease to one. For $q>\beta_m$ there are exactly
two simple positive real off-circle zeros, with every other zero on the
critical circle. The exact asymptotic is
$m(\beta_m-1)\to3.416130626392787959\ldots$. The full parameter-set
classification below one remains open.

The fourth pass completes **C04: every signed Type III extremal satisfies
RH in every admissible degree**. The
[all-degree proof](research/further-conjectures/signed-type-iii-completion.md)
expresses its transformed trace as a positive weighted derivative of a
comparison trace supported on the critical interval. A uniform beta-integral
estimate supplies the needed comparison support. This eliminates the last
possible nonreal quartet and completes **all four signed classical types**.
The exact verifier checks the identities with indeterminate degree; no
essential finite-degree completion is needed for this theorem.

The [sharp quadratic-power parameter union](research/further-conjectures/quadratic-power-global-envelope.md)
also proves that some power $m\ge2$ satisfies RH exactly when
$2\sqrt5-4\le q\le4+2\sqrt3$, excluding $q=1$. The lower endpoint
occurs only at $m=3$. Exact Bernstein certificates exclude every
$4\le m<140$ on $0<q\le473/1000$, and uniform analytic estimates
exclude every $m\ge140$ on the larger interval $0<q\le49/100$.
The classification below one for each arbitrary degree and full-width
monotonicity remain open parts of C39.

The order-eight, order-ten, and order-twelve negative-sign families retain
exceptional-zero bounds of four, six, and eight. A new
[general dihedral kernel-product theorem](research/further-conjectures/dihedral-kernel-products.md)
proves circle support for every separate kernel summand of their residual
transforms, for all harmonic orders and allowed angle embeddings. Their
required linear combinations remain uncontrolled.

Both divisible-by-three extremal RH assertions at $q=3/2$ remain open.
The [all-family partial circle count](q-3-2/all-family-circle-count.md) is
now supplemented by an [actual-pencil local-limit theorem](q-3-2/actual-pencil-local-limit.md):
all eight extremal families have eventual simple critical-circle zeros
in every fixed quartic scaling window, and in an existentially growing
scaled window containing unboundedly many zeros. The complementary zeros
are not located by that theorem.

The [fourth-pass review](research/further-conjectures/fourth-pass-review.md)
records the complete results and the seven remaining partial groups.
These new research notes received independent internal checks and await
external review; literature-priority qualifications are recorded explicitly.
The submitted paper and source archive remain unchanged.
The [publication plan](research/further-conjectures/publication-plan.md)
groups the completed followup results into five proposed papers.
The inventory now has **32 solved and 7 partially solved groups**, with no
wholly unsolved group; the seven partial groups still contain open assertions.

## Status of the original four groups

| Question | Result | Proof and verification |
|---|---|---|
| $q=3/2$ first-weight bounds, Chinen Conjecture 5 | Proved, including sharpness and uniqueness. | [Original note](q-3-2/chinen.pdf) |
| $q=3/2$ invariant and anti-invariant RH | **Both remain open in unbounded degree.** Fixed-factor, positivity, partial circle-count, and actual local-window theorems cover all eight families. | [Remaining problem](q-3-2/open-problem.md) · [All-family partial count](q-3-2/all-family-circle-count.md) · [Actual local limit](q-3-2/actual-pencil-local-limit.md) |
| Signed Type II RH, Chinen Problem 3.3 | Proved in every admissible degree. | [PDF](signed-classical/signed-classical.pdf) · [LaTeX](signed-classical/signed-classical.tex) · [Verifier](signed-classical/verify.py) |
| Signed Types I and IV RH, Chinen Conjecture 3.7 | Both proved in every admissible degree. | [Same signed-classical proof](signed-classical/signed-classical.pdf) |
| $q=4/3$ extremal invariant RH, Chinen Conjecture 4.5 | Proved in every positive even degree. | [PDF](q-4-3/chinen.pdf) · [LaTeX](q-4-3/chinen.tex) · [Verifier](q-4-3/verify.py) |
| Chinen–Imamura Conjecture 6.1 | For each $m$, every $q\ne1$ in a sufficiently small neighborhood of $1$ works, with simple zeros. | [PDF](chinen-imamura/chinen-imamura.pdf) · [LaTeX](chinen-imamura/chinen-imamura.tex) · [Verifier](chinen-imamura/verify.py) |
| Chinen–Imamura Conjecture 6.3 | At $q=2$, RH holds exactly for $m=2,3,4,5$. | [Same parameter-family proof](chinen-imamura/chinen-imamura.pdf) |
| Chinen–Imamura Conjecture 6.2 | Explicit coefficient formula, valid for every coefficient without invariance. | [Same parameter-family proof](chinen-imamura/chinen-imamura.pdf); consequence of the established Duursma transform. |

## 1. Extremal invariants and anti-invariants at q=3/2

Chinen's **Conjecture 5** bounds the first nonzero weight $d$. The **unnumbered
conjecture immediately following it** asks whether all extremal enumerators of
both MacWilliams signs satisfy RH.
[Chinen, §3, p. 181](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf#page=7)

The first note proves both weight bounds are sharp in every admissible positive
degree. In degree $n$, with MacWilliams sign $(-1)^\epsilon$ for
$\epsilon\in\{0,1\}$, there is a unique normalized extremal enumerator and its
first weight is $3(1+\lfloor(n-12\epsilon)/24\rfloor)$.
The accompanying certificate places all **721,592 zeros** from 400 invariant
and 399 anti-invariant extremal polynomials through degree 2400 on the circle
of radius $\sqrt{2/3}$ and certifies that each zero is simple.
[PDF](q-3-2/chinen.pdf) · [LaTeX](q-3-2/chinen.tex) · [Verifier](q-3-2/verify_chinen.py)

The second note proves that, for invariants of degree $24k$ with $k\ge2$, at
least $12k-4$ of the $18k-4$ zeta zeros lie on the circle, counted with
multiplicity. In this class, it suffices to show that the four zeros of

$$
E(T)=(3T^2-6T+4)(3T^2-3T+1)
$$

are the only off-circle zeros of $E(T)P_k(T)$, uniformly in $k$.
[PDF](q-3-2/face-count.pdf) · [LaTeX](q-3-2/face-count.tex) · [Verifier](q-3-2/verify_face.py)

The third pass extends the partial count to every degree and sign class.
At $n=24k+6\nu+12\epsilon$, $k\ge2$, it proves at least
$12k-4+4\nu+6\epsilon$ circle zeros and at most
$6k+2\nu+6\epsilon$ off-circle zeros, with multiplicities. The lower
circle proportion tends to $2/3$ in all eight families. The proof uses
shifted sine seeds and admissible Euler shifts, without assuming the
unproved auxiliary support or residue signs.
[All-family proof](q-3-2/all-family-circle-count.md) ·
[Exact verifier](q-3-2/verify_all_family_circle_count.py)

The third note proves two further statements in unbounded degree. In both
signs, every extremal at degree $n=24k+18+12\epsilon$ has the fixed zeta factor

$$
9T^4-18T^3+18T^2-12T+4,
$$

whose four roots lie on the critical circle. In all eight families, the
extremal enumerator has strictly positive coefficients in a symmetric
tetrahedral basis after its forced factors are removed. The note also proves
the exact monotonicity boundary of a saddle map for the octic transform.
These structural theorems do not locate all the remaining zeta zeros.
[PDF](q-3-2/structure.pdf) · [LaTeX](q-3-2/structure.tex) · [Exact verifier](q-3-2/verify_structure.py)

The same note now treats growing residual blocks. It proves that each atom
in an exact decomposition has only real zeros, establishes real and simple
zeros for the quartic local limiting function and eventual reality in every
fixed scaled window, and gives an equivalent positive-semidefinite matrix
criterion with a fixed rank-one correction. A diagonal argument also gives
an unspecified growing window containing unboundedly many real zeros.
The alternating sum, effective window growth, global count, and all-degree
matrix positivity remain uncontrolled. The fourth pass proves the missing
coefficient hypotheses for the **actual extremal pencils in all eight
families**, so the local conclusion now applies to their actual zeta zeros.
It gives a shrinking neighborhood of
$T_0=\sqrt{2/3}\,e^{\pi i/12}$ containing unboundedly many simple circle
zeros, with existential radii and degree thresholds. It does not improve
the global exceptional-zero bound by itself.
[Actual-pencil theorem and verifier](q-3-2/actual-pencil-local-limit.md).
A separate
counterexample shows that positivity of an arbitrary residual multiplier is
insufficient; it is not a counterexample to either zeta RH assertion.
[Block checks](q-3-2/verify_block_criterion.py)

A further [conditional closure criterion](q-3-2/uniform-closure.md) treats the
actual extremal pencil in all eight degree/sign families. It gives an exact
fourth-order relation, a complete interlacing implication, and an explicit
first-step obstruction to a universal continuant induction for every
$m\ge25$. The needed auxiliary root-support and residue-sign conditions
are still unproved in unbounded degree.
[Exact identities and finite diagnostics](q-3-2/verify_uniform_closure.py)

The [uniform endpoint theorem](q-3-2/endpoint-signs.md) now proves both
endpoint conditions in all eight classes. More precisely, it establishes
$0<\mu<2$, $\mathcal H/\mathcal A(-\sqrt6)<-5/2$, and
$\mathcal H/\mathcal A((3-\sqrt3)/2)>0$, after the required common-factor
cancellation. Explicit integral estimates cover $M\ge150$; an essential
exact certificate covers the remaining 392 cases. A separate
[quartic-operator note](q-3-2/quartic-gram.md) proves an all-degree positive
Fischer Gram identity. Its connection to the required trace-residue
positivity remains unproved.
[Endpoint verifier](q-3-2/verify_endpoints.py) ·
[Exact certificate](audit/endpoint-verification.json)

The [Mellin localization note](q-3-2/mellin-localization.pdf) proves at least
$4m$ positive sign changes for the octic face transform with any nonzero
residual of degree $r\le m$, and at most $r$ distinct negative zeros. It
also gives explicit positive weights orthogonal to the base trace polynomial.
These results do not exhaust its zeros or prove the missing interlacing law.
[LaTeX](q-3-2/mellin-localization.tex)

The [support-and-residues note](q-3-2/support-and-residues.md) gives an exact
equivalence between the two remaining hypotheses and positive definiteness
of two localized Bezoutians. It also identifies the missing spectral and
Gram constructions needed to transfer the recent RH methods. A new
[rational polar preservation theorem](q-3-2/rational-polar-preserver.md)
is proved in all degrees. Its proposed weighted Euler certificate for the
base octic residual, however, is **false at exponent 200**: the certificate
polynomial has a rigorously isolated nonreal pair. This is an auxiliary
obstruction, not a counterexample to either Chinen RH assertion.
At the same base exponent, a separate finite control certifies all 600
auxiliary roots and mixed residue signs for $\nu=\epsilon=0$.
[Reproducible certificate](q-3-2/verify_q32_weighted_euler_obstruction.py) ·
[Recorded result](audit/weighted-euler-obstruction.json)

**Open:** prove the circle property for every zero in unbounded degree for each
sign. See the [precise remaining problem and method obstructions](q-3-2/open-problem.md).
The new results below do not close this case.

## 2. Sign-changing analogues of Duursma's conjecture

Here the MacWilliams transform sends $W$ to $-W$. The signed-classical manuscript
proves RH for every extremal member of Types I, II, and IV. The fourth-pass
[Type III completion](research/further-conjectures/signed-type-iii-completion.md)
adds the remaining classical family:

| Type | Admissible degree | First weight | Critical radius |
|---|---|---|---|
| I | $n=8k+4+2\nu$, $0\le\nu\le3$ | $2k+2$ | $1/\sqrt2$ |
| II | $n=24k+12+8\nu$, $0\le\nu\le2$ | $4k+4$ | $1/\sqrt2$ |
| III | $n=12k+6+4\nu$, $0\le\nu\le2$ | $3k+3$ | $1/\sqrt3$ |
| IV | $n=6k+3+2\nu$, $0\le\nu\le2$ | $2k+2$ | $1/2$ |

Here $k\ge0$. For Types I, II, and IV, coefficient transforms and a Cayley substitution reduce the proof
to real-zero preservation by Euler operators. Explicit residual polynomials
and inequalities place every shift within the required decay bound. The ten
initial cases are evaluated exactly. Both critical endpoints are forced in
the signed binary cases; in odd-degree Type IV, only $+1/2$ is forced.

This resolves [Chinen's Problem 3.3](https://doi.org/10.3792/pjaa.81.168) and
[Conjecture 3.7](https://arxiv.org/pdf/1709.03396).
The Type III result resolves the separate unnumbered numerical assertion
in Section 4 of the final 2005 paper. Its proof uses an exact
weighted-derivative identity, a uniform positive beta integral, and
Chinen's published degree transport. It is recorded separately from the
submitted manuscript so that the original submission remains reproducible.
The related [Duursma manuscript](https://github.com/long-mathematics/duursma-extremal-enumerators)
treats the invariant classical families. The preservation lemmas used here
are proved in the signed manuscript itself.

## 3. Extremal invariants at q=4/3

Chinen's **Conjecture 4.5** predicts RH for every extremal invariant in

$$
R_{4/3}=\mathbb C\left[x^2+y^2/3,
\{xy(x^2-y^2)(x^2-y^2/9)\}^2\right].
$$

The new proof covers every positive even degree $n=12k+2r$, $0\le r\le5$.
A sixth-order differential transform and an Euler zero count leave at most
one off-circle reciprocal pair of zeta zeros. Two endpoint inequalities
exclude that pair for all $k\ge130$, hence every even degree $n\ge1560$.

The essential finite certificate covers all **779** initial polynomials through
degree **1558**, certifying **404,822 simple critical-circle zeros**. It uses exact
rational constructions and rigorous Arb interval signs. The infinite-tail proof
establishes the circle property without asserting simplicity.

Chinen's Theorem 4.6 already gives

$$
P_{12k-2}(T)=(4T^2-6T+3)P_{12k}(T),\qquad k\ge1.
$$

The new proof treats all six residue classes, including those not coupled by
this relation. [Original conjecture and reduction](https://arxiv.org/pdf/1709.03396#page=19)

## 4. The Chinen–Imamura parameter family

For $W_{m,q}(x,y)=(x^2+(q-1)y^2)^m$, the submitted manuscript proves:

- **Conjecture 6.1, strengthened:** for each integer $m\ge2$, there is
  $\delta_m\in(0,1)$ such that every real $q$ with $0<|q-1|<\delta_m$ satisfies
  RH with simple zeros. The neighborhood may depend on $m$; $q=1$ is used only
  for coefficient continuation.
- **Conjecture 6.3:** at $q=2$, RH holds exactly for $m=2,3,4,5$. For every
  $m\ge6$, there are exactly two positive real zeros, both simple and off the
  critical circle. The later [upper-side classification](research/further-conjectures/quadratic-power-upper-classification.md)
  also places every other zero on the critical circle and classifies every $q>1$.
- **Conjecture 6.2, additionally:** an explicit binomial inverse gives every
  zeta coefficient without requiring invariance. This also follows from
  Duursma's standard normalized-weight identity, recorded in
  [Kaneko–Yamagishi, Proposition 2.2](https://doi.org/10.2206/kyushujm.76.441).
  It is not claimed as a new general transform.

The near-one argument uses simple roots of the reciprocal trace polynomial.
The exclusion at $q=2$ follows from a coefficient-sign identity and a uniform
negative value at the positive critical point. Two independent proofs of the
sign identity are included.
[Original conjectures, §§5–6](https://doi.org/10.55937/sut/1622825731)

## Reproduce the verification

Run from the repository root with [uv](https://docs.astral.sh/uv/). The new
verification programs were checked with Python 3.12.16 and the pinned packages
below. Do not use optimized Python: assertions are essential, and the new
programs refuse `-O` or `PYTHONOPTIMIZE`.

```sh
uv run --python 3.12 --with sympy==1.14.0 signed-classical/verify.py
uv run --python 3.12 --with python-flint==0.9.0 q-4-3/verify.py
uv run --python 3.12 --with sympy==1.14.0 chinen-imamura/verify.py
uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 q-3-2/verify_structure.py
uv run --python 3.12 --with python-flint==0.9.0 q-3-2/verify_block_criterion.py
uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 q-3-2/verify_uniform_closure.py --diagnostics
uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 q-3-2/verify_endpoints.py --json audit/endpoint-verification.json
uv run --python 3.12 --with sympy==1.14.0 q-3-2/verify_quartic_gram.py
```

The default q=4/3 command supplies the complete finite part of its theorem.
Expected final output:

```text
PASS: 779 polynomials; 404822 simple critical-circle zeros; maximum degree 1558.
The finite remainder required by the all-degree proof is covered.
```

A shorter development run, such as `q-4-3/verify.py --maximum-k 5`, does not
replace the full certificate. The signed-classical and parameter-family
programs check algebra in their analytic proofs. See the
[verification record](audit/verification.md) for the exact checks and their roles.

The original q=3/2 commands remain:

```sh
uv run --python 3.13 --with python-flint==0.9.0 q-3-2/verify_chinen.py 2400
uv run --python 3.13 --with python-flint==0.9.0 --with sympy==1.14.0 q-3-2/verify_face.py
```

Expected totals for the first are **360,200** zeros for sign $+1$ and **361,392**
for sign $-1$. The second checks two coordinate identities, the full degree-48
transform, and a Rouché certificate for the auxiliary polynomial in degree 240.
The December 5 audit independently reran the first command only through degree
240, obtaining **7,352** certified zeros; it did not rerun the whole reported
range through degree 2400.

## Build the PDFs

The component LaTeX files and the editorial templates in `paper/` are the
canonical sources for the unified submission paper. With
[Tectonic](https://tectonic-typesetting.github.io/) installed:

```sh
python scripts/build_submission.py
tectonic --outdir paper paper/main.tex
tectonic --outdir signed-classical signed-classical/signed-classical.tex
tectonic --outdir q-4-3 q-4-3/chinen.tex
tectonic --outdir chinen-imamura chinen-imamura/chinen-imamura.tex
tectonic --outdir q-3-2 q-3-2/structure.tex
tectonic --outdir q-3-2 q-3-2/mellin-localization.tex
python scripts/build_report.py
tectonic --outdir audit build/chinen-conjectures-audit.tex
```

The unified source `paper/main.tex` is complete and compiles independently
of the repository. The TeX-only upload archive contains that file alone.
The older combined research-report source is generated in the ignored `build/` directory from the
manuscripts for the three resolved groups, with separate labels and a shared
bibliography. Its PDF is
published in `audit/`. The original q=3/2 PDFs and their LaTeX sources remain in
`q-3-2/`.
