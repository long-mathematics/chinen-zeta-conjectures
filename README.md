# Chinen’s Zeta Conjectures and Duursma’s Analogue of the Riemann Hypothesis

**December 6, 2026 · 39 assertion groups · 32 resolved · 7 partial**

These papers study [Duursma’s analogue of the Riemann hypothesis](https://doi.org/10.1090/dimacs/056/09) for weight enumerators. The classical hypothesis places the nontrivial zeros of the Riemann zeta function on the line $`\mathrm{Re}\,s=1/2`$. Under $T=q^{-s}$ this line maps to the circle $|T|=1/\sqrt q$. Here **RH** asks whether every zero of the associated zeta polynomial lies on that circle. The kernel questions use [Chinen’s reduced polynomial](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf#page=4), which removes the factors $(1-T)(1-qT)$.

This inventory includes numbered conjectures, questions, numerical observations, corrections and applications of known results. The labels track proofs in this project and in the literature. They do not establish publication priority or external refereeing.

## Papers

[**Riemann hypotheses for formal weight enumerators: conjectures of Chinen and Chinen–Imamura**](https://hexagonmath.org/2612.00543v1) is public as Hexagon 2612.00543v1. It covers seven groups, C01–C03, C21 and C33–C35. The [PDF](paper/main.pdf), [source](paper/main.tex), [uploaded archive](paper/hexagon-source.zip), [receipt](paper/submission-metadata.md) and [original audit](paper/final-audit.md) are preserved.

The **[six follow-up papers](followups/README.md)** cover the other 25 resolved groups. Hexagon received all six on December 6, 2026. The links use the identifiers on the submission receipts. A record may be unavailable until Hexagon makes it public. The paper titles link to the review PDFs. See the [final internal audit](followups/audit.md) for proof dependencies, exact runs and literature limitations.

| Paper | Resolved groups | Additional scope | Hexagon |
|---|---|---|---|
| [The Riemann Hypothesis for Signed Type III Weight Enumerators and Sharp Extremal Bounds at q=3/2](followups/divisible-three/main.pdf) | C04, C29, C30 | Signed Type III RH and sharp bounds at $3/2$. Partial RH results for C31 and C32. | [2612.00571v1](https://hexagonmath.org/abs/2612.00571) |
| [The Riemann Hypothesis for Binary and Ternary Hamming Symmetrizations](followups/hamming/main.pdf) | C10, C11 | All binary and ternary redundancies $r\ge3$. | [2612.00572v1](https://hexagonmath.org/abs/2612.00572) |
| [An Analogue of the Riemann Hypothesis for Kernel Powers and Dihedral Products](followups/kernels/main.pdf) | C05–C09 | Both product observations and a general harmonic product theorem. | [2612.00573v1](https://hexagonmath.org/abs/2612.00573) |
| [Sharp Parameter Bounds and Nonexistence Results for the Riemann Hypothesis of Formal Weight Enumerators](followups/exclusion/main.pdf) | C13, C14, C17–C19 | Equality at the sharp threshold and a classical coefficient criterion. | [2612.00578v1](https://hexagonmath.org/abs/2612.00578) |
| [Extremality and the Riemann Hypothesis in Dihedral Modules of Formal Weight Enumerators](followups/dihedral/main.pdf) | C12, C15, C16, C22–C24, C28 | Two all-degree RH theorems. The determinant is an attributed appendix. | [2612.00575v1](https://hexagonmath.org/abs/2612.00575) |
| [The Riemann Hypothesis for Quadratic-Power Weight Enumerators: Sharp Parameter Bounds and Concentration](followups/quadratic/main.pdf) | C36–C38 | Also settles the upper side and the union over all exponents in C39. | [2612.00576v1](https://hexagonmath.org/abs/2612.00576) |

## Conjecture inventory

The [source-by-source inventory](research/further-conjectures/literature-status.md) gives original locations, hypotheses, prior work and proof notes. Identifiers are local to the project. Each row here counts once, including rows with several assertions.

| ID | Status | Question and result | Evidence |
|---|---|---|---|
| C01 | Resolved | Signed Type II extremal RH. | [First paper](paper/main.pdf) |
| C02 | Resolved | Signed Type I extremal RH. | [First paper](paper/main.pdf) |
| C03 | Resolved | Signed Type IV extremal RH. | [First paper](paper/main.pdf) |
| C04 | Resolved | Signed Type III extremal RH in all three residue classes. | [Divisibility by three](followups/divisible-three/main.pdf) |
| C05 | Resolved | Reduced RH for powers of $xy(x^2-y^2)$. | [Kernels](followups/kernels/main.pdf) |
| C06 | Resolved | Reduced RH for powers of $xy(x^4-y^4)$. | [Kernels](followups/kernels/main.pdf) |
| C07 | Resolved | Reduced RH for powers of $y(x^3-y^3)$. | [Kernels](followups/kernels/main.pdf) |
| C08 | Resolved | Binary products with arbitrary quadratic and octic exponents. | [Kernels](followups/kernels/main.pdf) |
| C09 | Resolved | Products of powers of $y(x-y)$ with quadratic powers for real $q>1$. | [Kernels](followups/kernels/main.pdf) |
| C10 | Resolved | Binary Hamming symmetrizations, including simplicity. | [Hamming](followups/hamming/main.pdf) |
| C11 | Resolved | Ternary Hamming symmetrizations, including simplicity. | [Hamming](followups/hamming/main.pdf) |
| C12 | Resolved | Sharp odd-degree weight bound at $6+2\sqrt5$. | [Dihedral](followups/dihedral/main.pdf) |
| C13 | Resolved | At $6+2\sqrt5$ only the normalized quadratic satisfies RH, vacuously. | [Existence](followups/exclusion/main.pdf) |
| C14 | Resolved | Equivalent coefficient test via classical Hermite–Sylvester theory. | [Existence](followups/exclusion/main.pdf) |
| C15 | Resolved | Chebyshev determinant recurrence attributed to Yamagishi. Priority undetermined. | [Dihedral](followups/dihedral/main.pdf) |
| C16 | Resolved | Sharp first-weight bounds in the six irrational negative sectors. | [Dihedral](followups/dihedral/main.pdf) |
| C17 | Resolved | No negative-sector RH member at $4+2\sqrt2$. | [Existence](followups/exclusion/main.pdf) |
| C18 | Resolved | No negative-sector RH member at $2+2/\sqrt5$. | [Existence](followups/exclusion/main.pdf) |
| C19 | Resolved | No negative-sector RH member at $8+4\sqrt3$. | [Existence](followups/exclusion/main.pdf) |
| C20 | **Partial** | Large conjugates excluded in the negative sectors. The small sides C25–C27 remain open. | [Comparison](research/further-conjectures/remaining-open-questions.md) |
| C21 | Resolved | Invariant extremal RH at $4/3$. | [First paper](paper/main.pdf) |
| C22 | Resolved | Sharp anti-invariant first-weight bound at $4/3$ in all six even residue classes. Chinen proved the class $6$ modulo $12$. | [Dihedral](followups/dihedral/main.pdf) |
| C23 | Resolved | Anti-invariant transport from $12k+6$ to $12k+4$ for $k\ge1$. Chinen reported a related RH equivalence. Priority for the exact formula remains open. | [Dihedral](followups/dihedral/main.pdf) |
| C24 | Resolved | Anti-invariant extremal RH at $4/3$. | [Dihedral](followups/dihedral/main.pdf) |
| C25 | **Partial** | At $4-2\sqrt2$, at most four exceptions for $k\ge3$. | [Bounds](research/further-conjectures/small-parameter-rh-attempts.md) |
| C26 | **Partial** | At $2-2/\sqrt5$, at most six exceptions for $k\ge4$. | [Bounds](research/further-conjectures/small-parameter-rh-attempts.md) |
| C27 | **Partial** | At $8-4\sqrt3$, at most eight exceptions for $k\ge5$. | [Bounds](research/further-conjectures/small-parameter-rh-attempts.md) |
| C28 | Resolved | Anti-invariant extremal RH at $6-2\sqrt5$. | [Dihedral](followups/dihedral/main.pdf) |
| C29 | Resolved | Sharp invariant first weight at $3/2$, with uniqueness. | [Divisibility by three](followups/divisible-three/main.pdf) |
| C30 | Resolved | Sharp anti-invariant first weight at $3/2$, with uniqueness. | [Divisibility by three](followups/divisible-three/main.pdf) |
| C31 | **Partial** | Invariant extremal RH at $3/2$. Uniform count and local limits. | [Divisibility by three](followups/divisible-three/main.pdf) · [Local proof](q-3-2/actual-pencil-local-limit.md) |
| C32 | **Partial** | Anti-invariant extremal RH at $3/2$. Same scope as C31. | [Divisibility by three](followups/divisible-three/main.pdf) · [Local proof](q-3-2/actual-pencil-local-limit.md) |
| C33 | Resolved | Punctured neighborhood of one for every fixed quadratic power. | [First paper](paper/main.pdf) |
| C34 | Resolved | Coefficients by inversion of the established Duursma transform. | [First paper](paper/main.pdf) |
| C35 | Resolved | At $q=2$, precisely $m=2,3,4,5$ satisfy RH among $m\ge2$. | [First paper](paper/main.pdf) |
| C36 | Resolved | Exact fifth-power parameter interval, excluding one. | [Quadratic powers](followups/quadratic/main.pdf) |
| C37 | Resolved | Exact sixth-power parameter interval, excluding one. | [Quadratic powers](followups/quadratic/main.pdf) |
| C38 | Resolved | Fixed-parameter cutoffs. At $21/20$ the maximum is 70, and at $1/2$ only $m=3,4,5$ work. | [Quadratic powers](followups/quadratic/main.pdf) |
| C39 | **Partial** | Sharp union, uniform concentration and complete $q>1$ classification. General ranges below one and width monotonicity remain open. | [Quadratic powers](followups/quadratic/main.pdf) |

For C25–C27 the degrees are $\ell+2\ell k+2r$ with $0\le r<\ell$ and $\ell=8,10,12$, respectively. For C05–C09 the kernel exponent is at least two. For C33–C39 the exponent is at least two and $q>0$, $q\ne1$.

## Research history and reproduction

The [research notes](research/further-conjectures/README.md), [fourth-pass review](research/further-conjectures/fourth-pass-review.md), [earlier combined report](audit/chinen-conjectures-audit.pdf), [pre-submission review](audit/submission-readiness.md) and [original verification record](audit/verification.md) document the work leading to the papers. Earlier proposals and status reports describe their own revisions. The [current grouping and build instructions](followups/README.md) supersede the [five-paper proposal](research/further-conjectures/publication-plan.md).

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
$`\epsilon\in\{0,1\}`$, there is a unique normalized extremal enumerator and its
first weight is $3(1+\lfloor(n-12\epsilon)/24\rfloor)$.
The accompanying certificate places all **721,592 zeros** from 400 invariant
and 399 anti-invariant extremal polynomials through degree 2400 on the circle
of radius $\sqrt{2/3}$ and certifies that each zero is simple.
[PDF](q-3-2/chinen.pdf) · [LaTeX](q-3-2/chinen.tex) · [Verifier](q-3-2/verify_chinen.py)

The second note proves that, for invariants of degree $24k$ with $k\ge2$, at
least $12k-4$ of the $18k-4$ zeta zeros lie on the circle, counted with
multiplicity. In this class, it suffices to show that the four zeros of

```math
E(T)=(3T^2-6T+4)(3T^2-3T+1)
```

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

```math
9T^4-18T^3+18T^2-12T+4,
```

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
$`T_0=\sqrt{2/3}\,e^{\pi i/12}`$ containing unboundedly many simple circle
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

```math
R_{4/3}=\mathbb C\left[x^2+y^2/3,
\{xy(x^2-y^2)(x^2-y^2/9)\}^2\right].
```

The new proof covers every positive even degree $n=12k+2r$, $0\le r\le5$.
A sixth-order differential transform and an Euler zero count leave at most
one off-circle reciprocal pair of zeta zeros. Two endpoint inequalities
exclude that pair for all $k\ge130$, hence every even degree $n\ge1560$.

The essential finite certificate covers all **779** initial polynomials through
degree **1558**, certifying **404,822 simple critical-circle zeros**. It uses exact
rational constructions and rigorous Arb interval signs. The infinite-tail proof
establishes the circle property without asserting simplicity.

Chinen's Theorem 4.6 already gives

```math
P_{12k-2}(T)=(4T^2-6T+3)P_{12k}(T),\qquad k\ge1.
```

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
The December 6 follow-up audit reran the full range through degree 2400 and reproduced both totals. See the [complete run](followups/checks/verify_chinen.txt).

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
