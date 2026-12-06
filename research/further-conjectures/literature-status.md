# Chinen's zeta and formal-weight-enumerator questions: literature inventory

Baseline research date: December 5, 2026 (America/New_York).
Updated December 6, 2026 — C17–C19 integration, second-pass closures of C13,
C14, and C24, the third-pass completion of C28, and the fourth-pass completion
of C04, with stronger partial results for C25--C27, C31, C32, and C39.

## Scope and meaning of the status labels

This inventory concerns Chinen's conjectures, problems, and explicit conjectural
observations about code zeta functions and formal weight enumerators. It includes
coauthored work, conference proceedings, assertions already treated in this
repository, and questions attributed to other authors that Chinen restates. It
does not purport to catalogue conjectures in his unrelated work on residual
orders, hyperbolic Laplacians, or coding constructions.

**SOLVED** means that a proof or counterexample addressing the stated assertion is
identified. **PARTIALLY SOLVED** means that an identified result addresses a proper
part of the assertion, or that a literal question and its intended nontrivial
version must be distinguished. **UNSOLVED** means that this audit has not identified
a complete solution. In particular, an unsuccessful literature search is not a
proof that a problem remains open worldwide.

The two status columns preserve the position before the December 5 research
pass and record the current position, including the December 6 integration.
A result marked **new internal proof**
is a repository research result, not a claim of publication, peer review, or
priority. The complete new proof notes and the stated partial-result theorems
have received an independent internal mathematical audit; external review is
still pending. The published text of Yamagishi's 2022 paper and the final Tokyo Journal of Mathematics
2020 paper could not be read in full. Those access gaps prevent an unqualified
novelty claim for some of the new results.

Numbering from the 2017/2018 arXiv papers refers to the stated preprint versions,
not to an unverified numbering in their final journal versions. The two
divisible-by-three extremal RH assertions at `q=3/2` were excluded from the
first two further-conjecture passes and resumed in the third and fourth passes.

### December 6 integration and provenance

C17–C19 were unresolved at the end of the December 5 pass. The complete proof
[Negative answers to Chinen's three irrational-parameter existence questions](nonexistence/chinen_c17_c19.md)
was subsequently retrieved from a separate research context and integrated with
its exact certificate package. This was research developed with ChatGPT under
Christopher D. Long's direction, not a newly identified publication by another
author. The proof record reports independent internal mathematical and
computational checks; the repository integration does not convert those checks
into external review or establish publication priority. See [L26c] below.

The new theorem excludes every normalized homogeneous anti-invariant in each
of the three rings, including nonextremal forms, every possible first weight,
all admissible even degrees, and arbitrary complex coefficients. It does not
assert nonexistence in the positive-sign sectors of the larger algebras.

The second pass closes C13 by a sharp all-degree parameter obstruction, C24
by endpoint-derivative estimates and certified finite completion, and C14 in
its stated equivalent-condition sense by classical Hermite machinery. C14 is
not counted as a new structural classification. At that stage signed Type III
was reduced to at most one possible nonreal quartet in every degree class.

The third pass closes C28 by a uniform endpoint certificate and exact finite
completion. It classifies the entire `q>1` side of C39, including a sharp
asymptotic endpoint, and extends the partial circle count for C31 and C32
to all eight degree/sign families. Those three grouped questions remain
partial. See the [third-pass review](third-pass-review.md).

The fourth pass closes C04 with an all-degree weighted-derivative identity
and a uniform comparison-support theorem, completing all four signed classical
types. It also proves the sharp union of quadratic-power RH parameters over
all degrees, a general dihedral kernel-product theorem, and a quartic local
limit for the actual extremal pencils in all eight `q=3/2` families. Those
local conclusions do not establish global RH. See the
[fourth-pass review](fourth-pass-review.md) and the source record [L26e].

The current tally of the 39 grouped entries is **32 SOLVED, 7 PARTIALLY SOLVED,
and 0 UNSOLVED**. The seven partial entries are C20, C25--C27, C31, C32, and
C39. They still contain unresolved assertions; the tally does not mean that
all 39 groups have been completely resolved.

## 1. Inventory of original assertions

### 1.1 Classical signed families and the 2006 zero-leading-term families

For signed families, RH means that every zero of the Duursma zeta polynomial has
modulus `q^(-1/2)`. For the 2006 families, the polynomial under study is instead
the reduced polynomial `Z_f=(q-1)P_(f,q)/((1-T)(1-qT))`; these are different
assertions and should not be merged merely because the same kernels occur.

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C01 | Extremal signed Type II enumerators satisfy RH. [C05], p. 170; repeated in [C06a] and [C06b]. | **SOLVED** in the existing repository manuscript, now submitted as [L26b]. | **SOLVED**; no new proof needed here. |
| C02 | Extremal signed Type I enumerators satisfy RH. [C17b], Conjecture 3.7. | **SOLVED** in [L26b]. | **SOLVED**. |
| C03 | Extremal signed Type IV enumerators satisfy RH. [C17b], Conjecture 3.7. | **SOLVED** in [L26b]. | **SOLVED**. |
| C04 | Extremal signed Type III enumerators satisfy RH. [C05], §4, p. 172, unnumbered numerical assertion immediately after Definition 4.1; later developed in [C21a]. | **PARTIALLY SOLVED**: first-weight bounds and differential transport are published in [C21a]; these do not prove RH. | **SOLVED by the fourth-pass all-degree proof**: [the weighted-derivative completion](signed-type-iii-completion.md) proves RH for every degree `12k+6+4nu`, `k>=0`, `nu=0,1,2`. An exact factorial-transform identity, a positive weighted derivative, a uniform beta-integral estimate, published transport, and two initial cases cover all degrees. No essential finite-degree completion is needed. |
| C05 | For every `m>=2`, `f_m={xy(x^2-y^2)}^m` has all reduced-zeta zeros on radius `1/sqrt(2)`. [C06b], Conjecture 3.3, p. 237. | **UNSOLVED** in the checked literature; original numerical conjecture verified. | **SOLVED by new internally audited proof** in `kernel-powers.md`. |
| C06 | For every `m>=2`, `g_m={xy(x^4-y^4)}^m` has all reduced-zeta zeros on radius `1/sqrt(2)`. Same conjecture. | **UNSOLVED** in the checked literature. | **SOLVED by new internally audited proof** in `kernel-powers.md`. |
| C07 | For every `m>=2`, `h_m={y(x^3-y^3)}^m` has all reduced-zeta zeros on radius `1/sqrt(3)`. Same conjecture. | **UNSOLVED** in the checked literature. | **SOLVED by new internally audited proof** in `kernel-powers.md`. |
| C08 | The products `f_m(x^2+y^2)^v(x^8+14x^4y^4+y^8)^w`, `v,w>=0`, have reduced-zeta RH. [C06b], unnumbered numerical observation, p. 238. | **UNSOLVED** in the checked literature; this is a stronger observation than C05. | **SOLVED by new internally audited proof** in `kernel-powers.md`. |
| C09 | The products `{y(x-y)}^m(x^2+(q-1)y^2)^v`, `m>=2,v>=0`, have reduced-zeta RH at radius `q^(-1/2)`. [C06b], unnumbered numerical observation, p. 238, originally integer `q>=2`. | **UNSOLVED** in the checked literature. | **SOLVED by new internally audited proof** in `kernel-powers.md`; the argument covers real `q>1`. |

In [C06b], the family `{y(x^2-y^2)}^m` at radius `1/2` is already **proved** in
Theorem 3.2, while `{y(x-y)}^m` alone has constant reduced zeta polynomial by
Proposition 3.1. Neither should be counted as an additional open conjecture.

### 1.2 Hamming-code symmetrizations

These concern the invariant obtained by averaging the weight enumerator of a
Hamming code with the appropriately scaled enumerator of its dual. They do not
assert RH for the unsymmetrized Hamming weight enumerator.

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C10 | Binary Hamming symmetrizations satisfy RH for every Hamming parameter `r>=3`. [C08], discussion of the remaining `q=2` cases; [C09], remark after Theorem 4.1. | **PARTIALLY SOLVED**: `r=3` is explicitly treated, and the **final 2008 journal article also proves `r=4` in Appendix B**. The residual range is `r>=5`, not `r>=4`. No later complete result was located. | **SOLVED by new internally audited proof** in `hamming-rh.md`. |
| C11 | Ternary Hamming symmetrizations satisfy RH for every `r>=3`. Same sources, remaining `q=3` case. | **UNSOLVED** in the checked literature for the full sequence. The `r=2` MDS case is already known and is outside this residual range. | **SOLVED by new internally audited proof** in `hamming-rh.md`. |

Chinen already proved the general Hamming case `q>=4,r>=3`, the MDS cases,
and the two non-self-dual Golay cases in [C08]. The 2009 and 2010 proceedings are
followups to this work, not independent new conjectures for those solved families.

### 1.3 The 2017/2019 irrational-parameter questions

Write `R_q^-` for Chinen's ring generated by the quadratic invariant and a
primitive even-in-`y` anti-invariant. Only its anti-invariant homogeneous sector
is a formal-weight-enumerator family in the terminology of [C17a].

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C12 | Odd-degree first-weight bound `d<=2 floor((n-5)/10)+2` in the invariant ring at `q=6+2 sqrt(5)`. [C17c], Problem 4.2; repeated in [C18], p. 7. | **UNSOLVED** in the checked source; the even-degree analogue is already Theorem 2.4 of [C17c]. Later full-text coverage is incomplete. | **SOLVED by new internal proof**, `dihedral-bounds.md`, Theorem 1, `ell=5,j=2`; sharpness and uniqueness included. |
| C13 | Is there a normalized polynomial satisfying RH in that `q=6+2 sqrt(5)` invariant ring? [C17c], Problem 4.3. | **PARTIALLY SOLVED as literally phrased**: the quadratic generator has constant zeta polynomial, hence vacuous RH. The meaningful positive-genus/nonconstant-zeta version was not resolved by the checked sources. | **SOLVED, December 6**: [the sharp parameter obstruction](golden-invariant-nonexistence.md) proves that the only normalized positive-degree RH member is `G=x^2+(q-1)y^2`, with constant zeta polynomial 1. Thus the nonconstant-zeta existence question has a negative answer, including all degrees, first weights, nonextremals, and complex coefficients. |
| C14 | Find an equivalent condition for a `sigma_q`-invariant polynomial to satisfy RH. [C17c], Problem 4.4. | **PARTIALLY SOLVED**: general trace reduction is classical; explicit low-genus coefficient criteria are given by Nishimura and [C21b]. A structural characterization remains a broader question. | **SOLVED as the stated equivalent-condition problem**: [the complete coefficient criterion](general-rh-criterion.md) handles all `q>0`, `q!=1`, initially complex coefficients, both signs and degree parities, and repeated roots. This applies classical Hermite–Sylvester theory; no new structural classification or priority is claimed. The original question does not require that stronger classification. |
| C15 | Determinant recurrence `det A(n,q)=2(-1)^n q^(n/2) T_n(q^(-1/2)) det A(n-1,q)`. [C17a], Conjecture 6.1, attributed there to **Masakazu Yamagishi**. | **Priority unverified.** [Y22] gives an existence criterion. The available sources do not identify its binomial-moment conjecture with this recurrence. | **SOLVED by the complete elementary proof in `determinant-chebyshev.md`**. Whether this duplicates a result of [Y22] remains unverified; no priority claim. |
| C16 | Mallows–Sloane analogues for all six rings `q=4+-2 sqrt(2), 2+-2/sqrt(5), 8+-4 sqrt(3)`. [C17a], Problem 6.2(i). | **UNSOLVED** in the checked original source; later full-text status not fully verified. | **SOLVED by new internal proof**, `dihedral-bounds.md`, Theorem 1: respectively `d<=2 floor((n-8)/16)+2`, `d<=2 floor((n-10)/20)+2`, `d<=2 floor((n-12)/24)+2` for the anti-invariant sector, sharply. |
| C17 | Existence of an RH formal weight enumerator, possibly extremal, in `R^-_(4+2 sqrt(2))`. [C17a], Problem 6.2(ii). | **UNSOLVED** in the checked literature. The primitive generator is known to fail RH, which does not decide the existence question. | **SOLVED NEGATIVELY**, December 6: [the complete nonexistence proof](nonexistence/chinen_c17_c19.md), Sections 3–5, reduces every first weight by the invariant Laplacian and then gives an all-degree odd-moment contradiction. It covers all normalized anti-invariants, including arbitrary complex coefficients and nonextremal forms. |
| C18 | The same existence question in `R^-_(2+2/sqrt(5))`. Same problem. | **UNSOLVED** in the checked literature. | **SOLVED NEGATIVELY**, December 6: [the complete nonexistence proof](nonexistence/chinen_c17_c19.md), Sections 3 and 6–8, uses the same first-weight reduction, exact certificates for all 45 even degrees `10<=n<=98`, and an analytic exclusion for every `n>=100`. The finite certificates are essential; every normalized anti-invariant is covered. |
| C19 | The same existence question in `R^-_(8+4 sqrt(3))`. Same problem. | **UNSOLVED** in the checked literature. | **SOLVED NEGATIVELY**, December 6: [the complete nonexistence proof](nonexistence/chinen_c17_c19.md), Sections 3–5, gives the all-degree Laplacian reduction and odd-moment obstruction, with the same full scope as C17. |
| C20 | Explain the RH difference between the three pairs of conjugate irrational parameters. [C17a], Problem 6.2(iii). | **PARTIALLY SOLVED** by [KY22], Theorem 1.1, which gives a complete criterion for the primitive generators. | **PARTIALLY SOLVED**: [L26c] now proves complete nonexistence in all three large-conjugate negative sectors, strengthening the primitive classification. The small-conjugate all-degree extremal RH assertions C25–C27 remain unproved. |

For completeness, the binary moment matrix in C15 is

```math
A(n,q)_{\nu i}=\binom{2n-2i}{\nu}
 +q^{n-\nu}\binom{2n-2i}{2n-\nu},\qquad 0\leq\nu,i\leq n,
```

with out-of-range binomial coefficients interpreted as zero. The bars in
Chinen's notation denote determinants, not absolute values.

### 1.4 The `q=4/3` assertions and further small-parameter RH observations

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C21 | All extremal **invariants** at `q=4/3` satisfy RH. [C17b], Conjecture 4.5. | **SOLVED** in [L26b], with the finite certificate an essential part of the proof. | **SOLVED**. |
| C22 | Anti-invariant first-weight bound `d<=2 floor((n-6)/12)+2` in all degrees. [C17b], remark after Example 4.3, p. 18. | **PARTIALLY SOLVED** in [C17b], Theorem 4.2(ii), for degrees congruent to 6 modulo 12. [Chinen’s 2024 JSPS report, §4, PDF p. 3](https://kaken.nii.ac.jp/ja/file/KAKENHI-PROJECT-20K03524/20K03524seika.pdf#page=3) confirms the restriction. | **SOLVED by new internal proof**, `dihedral-bounds.md`, Theorem 1 with `ell=6,j=1`. |
| C23 | The anti-invariant extremal transport `12k+6 -> 12k+4`, with zeta multiplier `4T^2-6T+3`. [C17b], remark after Example 4.7, p. 19. | **Exact prior scope unverified.** [C17b] proposes this case. [Chinen’s 2024 JSPS report, §4, PDF p. 3](https://kaken.nii.ac.jp/ja/file/KAKENHI-PROJECT-20K03524/20K03524seika.pdf#page=3) describes an equivalence without degrees or multiplier. | **SOLVED** in `dihedral-bounds.md`, Theorem 2. No priority claim. |
| C24 | All extremal **anti-invariants** at `q=4/3` satisfy RH. [C18], unnumbered observation in §5, p. 9. | **PARTIALLY SOLVED**: primitive generator RH is known, including [KY22]. This is distinct from C21. | **SOLVED, December 6**: [the negative q=4/3 RH proof](negative-q43-rh.md) establishes RH in every degree. A new endpoint-derivative identity and uniform estimates prove the tail `k>=160`; certified finite checks cover every `k<160`, all six residue classes. |
| C25 | All extremal anti-invariants at `q=4-2 sqrt(2)` satisfy RH. [C18], same observation. | **PARTIALLY SOLVED**: primitive generator is covered by [KY22]; no all-degree proof located. | **PARTIALLY SOLVED**: at most four off-circle zeros for every `k>=3`. Exact certificates cover all residues through `k=20` and selected later cases. The fourth-pass [dihedral-product theorem](dihedral-kernel-products.md) proves circle support for every separate residual kernel summand; the required linear combination remains uncontrolled. |
| C26 | All extremal anti-invariants at `q=2-2/sqrt(5)` satisfy RH. Same observation. | **PARTIALLY SOLVED**, for the same reason. | **PARTIALLY SOLVED**: at most six off-circle zeros for every `k>=4`. Exact certificates cover all residues through `k=20` and selected later cases. The fourth-pass [dihedral-product theorem](dihedral-kernel-products.md) proves circle support for every separate residual kernel summand; the required linear combination remains uncontrolled. |
| C27 | All extremal anti-invariants at `q=8-4 sqrt(3)` satisfy RH. Same observation. | **PARTIALLY SOLVED**, for the same reason. | **PARTIALLY SOLVED**: at most eight off-circle zeros for every `k>=5`. Exact certificates cover all residues through `k=20` and selected later cases. The fourth-pass [dihedral-product theorem](dihedral-kernel-products.md) proves circle support for every separate residual kernel summand; the required linear combination remains uncontrolled. |
| C28 | All extremal anti-invariants at `q=6-2 sqrt(5)` satisfy RH. Same observation. | **PARTIALLY SOLVED**: the primitive degree-five generator is covered by [KY22]. | **SOLVED by the third-pass all-degree proof**: [the completed endpoint argument](small-golden-rh-completion.md) excludes the last negative real reciprocal pair. A positive beta-moment bound and exact integration-by-parts certificate cover every `k>=500`; 2,490 exact endpoint signs cover `2<=k<500`, and exact Sturm counts cover the ten `k=0,1` cases. Every residue is included. |

The new bounds in C24–C28 are proved in
[small-parameter-rh-attempts.md](small-parameter-rh-attempts.md), where
`n=ell+2ell*k+2r`, `0<=r<ell`, and `ell=6,8,10,12,5`, respectively. They count
multiplicity and are uniform in `k`. The note gives the exact residual transform
and the precise missing conditions. The second pass supplies separate finite
certificates for every initial degree below those thresholds, completes C24,
and narrows C28 to the negative real pair. Its algebraic reductions and the explicit `q=4/3` residual formula
are checked by [verify_small_parameter_reduction.py](verify_small_parameter_reduction.py).
The third pass closes the last C28 pair in every degree. For C25--C27 it
adds 12 selected certificates at `k=32,64`, covering 9,420 circle zeros,
without claiming a consecutive extension through `k=64`. The
[third-pass review](third-pass-review.md) gives the exact indices. The
fourth-pass [general kernel-product theorem](dihedral-kernel-products.md)
controls every separate transformed kernel summand for all harmonic orders
and allowed embeddings, but does not prove the support of the complete
linear combination in C25--C27.

The sign qualification in C24–C28 is verified from the actual scanned pages of
[C18]. Section 5 begins by defining its formal weight enumerators through
`W^(sigma_q)=-W`; it then lists the generators and makes the observation. The
passage is not evidence for an assertion about both signs in every ring. It
also expresses an expectation of failure for the three large conjugate
parameters; this overlaps C17–C20 and is not itself a proof of nonexistence.
The later proof [L26c] supplies the complete negative answers to C17–C19.

### 1.5 Divisibility by three at `q=3/2`

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C29 | Invariant first-weight bound `d<=3 floor(n/24)+3`. [C21a], Conjecture 5(i). | **SOLVED** in the existing repository's `q-3-2/chinen.tex`, with sharpness and uniqueness. | **SOLVED**; no new work attempted. |
| C30 | Anti-invariant bound `d<=3 floor((n-12)/24)+3`. [C21a], Conjecture 5(ii). | **SOLVED** in the same existing note. | **SOLVED**; no new work attempted. |
| C31 | All extremal invariants satisfy RH. [C21a], unnumbered assertion immediately after Conjecture 5. | **PARTIALLY SOLVED** in the repository: verified finite degrees and all-degree partial root-count results, with full RH still open. | **PARTIALLY SOLVED, strengthened in the fourth pass**: the [all-family count](../../q-3-2/all-family-circle-count.md) gives at least `12k-4+4nu` circle zeros in every invariant class `n=24k+6nu`, `k>=2`. The [actual-pencil local theorem](../../q-3-2/actual-pencil-local-limit.md) proves eventual simple circle zeros in fixed and existentially growing quartic scaling windows. Auxiliary global support and mixed residues remain unproved. |
| C32 | All extremal anti-invariants satisfy RH. Same assertion, second sign. | **PARTIALLY SOLVED**, with full RH still open. | **PARTIALLY SOLVED, strengthened in the fourth pass**: the [all-family count](../../q-3-2/all-family-circle-count.md) gives at least `12k+2+4nu` circle zeros in every negative-sign class `n=24k+6nu+12`, `k>=2`. The [actual-pencil local theorem](../../q-3-2/actual-pencil-local-limit.md) supplies the same local conclusion for this sign. The complementary zeros remain uncontrolled in unbounded degree. |

### 1.6 Chinen–Imamura quadratic powers and coefficient formulas

Let `W_(m,q)=(x^2+(q-1)y^2)^m`, with `m>=2`, `q>0`, `q!=1`.

| ID | Original assertion and primary location | Status before this turn | Status after present work / evidence |
|---|---|---|---|
| C33 | For each `m`, some `q` close to 1 gives RH. [C21b], Conjecture 6.1, p. 73. | **SOLVED**, strengthened in [L26b] to a punctured neighborhood of 1 with simple zeros for each fixed `m`. | **SOLVED**. |
| C34 | Explicit coefficients of the zeta polynomial in terms of the enumerator coefficients. [C21b], Conjecture 6.2, p. 73. | **SOLVED** in [L26b] as an explicit consequence of the established Duursma coefficient transform, with a larger index range. | **SOLVED**; retain the earlier transform's attribution. |
| C35 | At `q=2`, RH holds exactly for `m=2,3,4,5`. [C21b], Conjecture 6.3, p. 74; earlier numerical observation traced there to [C05s]. | **SOLVED** in [L26b]; for `m>=6` exactly two positive simple real zeros are off the circle. | **SOLVED**. |
| C36 | For `m=5`, RH holds precisely on an interval whose endpoints are approximately `0.4929` and `2.0436`. [C21b], unnumbered observation, p. 72. | **PARTIALLY SOLVED**: the paper gives an equivalent quartic criterion; the complete parameter interval is conjectural numerical evidence. | **SOLVED by new internal exact root-count proof** in `quadratic-power-intervals.md`, including algebraic endpoints and their inclusion. |
| C37 | For `m=6`, RH holds precisely between a lower endpoint in `(0.515,0.516)` and an upper endpoint approximately `1.8045`. [C21b], unnumbered observation, p. 74. | **PARTIALLY SOLVED**: the suggested quintic criterion depends in that paper on Conjecture 6.2; the interval is numerical. | **SOLVED by new internal exact root-count proof** in `quadratic-power-intervals.md`. |
| C38 | The five remaining fixed-parameter threshold observations listed below. [C21b], numerical table, p. 73. | **UNSOLVED** as complete assertions for all `m`, apart from the separately solved `q=2` row. | **SOLVED**, with two corrections: the exact ranges are `2<=m<=8` at `q=3/2`, `2<=m<=36` at `q=11/10`, `2<=m<=70` at `q=21/20`, `2<=m<=29` at `q=4/5`, and `3<=m<=5` at `q=1/2`. The last two all-degree exclusions are proved in `quadratic-power-small-q.md`. |
| C39 | As `m` increases, the RH range in `q` becomes smaller. [C21b], qualitative observation introducing the table, p. 73. | **PARTIALLY SOLVED**: explicit low-degree ranges and the fixed-`m` neighborhood of 1 are known. The paper does not give a precise universal monotonicity theorem. | **PARTIALLY SOLVED, with the entire upper side and sharp global union complete**: for every `m>=2` and `q>1`, [RH holds exactly when `q<=beta_m`](quadratic-power-upper-classification.md), with strictly decreasing Catalan endpoints and rate `m(beta_m-1)->3.41613062639...`. The fourth-pass [union theorem](quadratic-power-global-envelope.md) proves that some `m>=2` satisfies RH exactly for `2sqrt(5)-4<=q<=4+2sqrt(3)`, excluding `q=1`; only `m=3` attains the lower endpoint. Uniform concentration on both sides is proved, and literal nesting is disproved. The full below-one classification and complete-width monotonicity remain open. |

The C38 table is:

| `q` | Chinen–Imamura's printed numerical range | Current result |
|---|---|---|
| `3/2` | `2<=m<=8` | **SOLVED affirmatively** by exact finite RH checks and an all-degree recurrence tail. |
| `11/10` | `2<=m<=36` | **SOLVED affirmatively** by the same method. |
| `21/20` | `2<=m<=71` | **SOLVED by correction**: `m=71` is an exact counterexample; the complete range is `2<=m<=70`. |
| `4/5` | `2<=m<=29` | **SOLVED affirmatively**: the complete range is `2<=m<=29`, with exact finite certificates and an analytic exclusion of every larger `m`. |
| `1/2` | `2<=m<=5` | **SOLVED by correction**: the complete range is `3<=m<=5`. At `m=2`, `P(T)=(T+1)(T+2)/6`, so RH fails; every `m>=6` is now excluded. |

The new results and exact certificates are documented in
[quadratic-power-thresholds.md](quadratic-power-thresholds.md) and
[quadratic-power-small-q.md](quadratic-power-small-q.md). The small-parameter
proof uses a generating-function pole and a logarithmic-derivative obstruction
in the upper half-plane. Exact Gaussian-integer certificates handle 514 finite
negative cases; analytic estimates exclude every `m>=100` at `q=1/2` and every
`m>=450` at `q=4/5`. Thus the finite certificates leave no unproved tail.
The same pole argument proves uniform failure for `0<q<=1-delta` in sufficiently
large degree; the uniform endpoint recurrence above 1 supplies the other side
of the concentration assertion in C39.

The fourth pass determines the [sharp union over all degrees](quadratic-power-global-envelope.md).
Its lower-side exclusion has 763 exact closed-interval certificates for
`4<=m<140` and a uniform analytic tail for `m>=140`; the finite parameter
coverage is continuous, not sampled. The only power attaining the global
lower endpoint `2sqrt(5)-4` is the third power.

These are quadratic-power questions, including its `q=3/2` specialization;
they are not the two divisible-by-three extremal assertions C31–C32.

## 2. Questions repeated from other authors, and statements already proved

| Item | Attribution and status |
|---|---|
| RH for all extremal self-dual code weight enumerators / classical Gleason rings | Explicitly attributed to **Duursma** in [C04r], Problem 4.4, and repeatedly thereafter. Chinen's exotic-parameter counterexamples do not disprove the classical statement. [L26a] is the user's separate 2026 preprint claiming all four classical families; it must be described as a preprint rather than a peer-reviewed consensus. |
| Characterize self-dual codes satisfying RH | [C04r], Problem 4.3, is posed in a survey of Duursma's work. Low-genus criteria and algebraic tests do not automatically give a structural code-theoretic characterization. **PARTIALLY SOLVED** in that broad sense. |
| Characterize codes whose reciprocal zeta roots form a positive Weil system | [C04r], Problem 6.3, p. 100. This asks for positivity in addition to RH, in the exposition of Duursma's asymptotic bounds. **PARTIALLY SOLVED**: the internally audited appendix to `general-rh-criterion.md` gives an effective coefficient test, including a proved finite cutoff for the Euler-exponent positivity conditions. A structural classification of the codes remains open; the question is stronger than RH alone. |
| Signed Type II first-weight bound | Already proved in [C05] and [C06a]; it is not an open conjecture in those papers. |
| Signed Type III first-weight bound and degree transport | Already proved in [C21a], Theorems 1.1–1.2: `d<=3 floor((n-6)/12)+3` and extremal transport `12k+6 -> 12k+2` with multiplier `3T^2-3T+1`. These do not by themselves prove C04. |
| General primitive even-in-`y` generator RH classification | Already proved by **Kaneko–Yamagishi** [KY22], Theorem 1.1. This is a theorem used to qualify C20 and C24–C28, not a new open conjecture. |
| Existence/classification of prescribed `(n,epsilon,q)` formal enumerators | [Y22] proves Chebyshev/Dickson descriptions. Its separate binomial-moment conjecture cannot safely be inventoried verbatim without the full text. Do not attribute it to Chinen solely because the paper cites him. |

### The exact scope of Kaneko–Yamagishi's theorem

For the primitive normalized generator `phi_(n,q)`, write

```math
q^{-1/2}=\cos(j\pi/n),\qquad 0<j<n/2,\quad \gcd(n,j)=1.
```

Let `C_j>=2j` be determined by

```math
1-\cos(j\pi/C_j)=2/C_j.
```

[KY22], Theorem 1.1, proves that the zeta polynomial has at most one exceptional
pair of distinct positive real zeros, with product `1/q`; RH holds exactly when
`j` is odd and `n>=C_j`. This explains the primitive minus/plus examples in
Chinen's tables. It is not a theorem for every homogeneous extremal in the ring
generated by `phi_(n,q)` and the quadratic invariant. In particular, it neither
settles C17–C19 nor the all-degree assertions C24–C28. The complete resolutions
of C17–C19 now recorded above come from the separate argument [L26c], not from
an extension of [KY22]'s theorem to arbitrary members of the rings.
The complete C24 theorem likewise comes from the new endpoint proof [L26d].

## 3. Source-by-source bibliography and what was actually checked

The following list is built from Chinen's own
[homepage bibliography](https://www.math.kindai.ac.jp/laboratory/chinen/), the
[Kindai researcher directory](https://research.kindai.ac.jp/search/detail.html?lang=en&systemId=8cd8332de132aa24),
the references of the papers, RIMS contents pages, arXiv versions, and publisher
records. The directory was marked updated October 23, 2026 when accessed.
Uninspected items are retained to make the remaining coverage gaps visible.

### Chinen and coauthored sources

- **[C04h]** K. Chinen and T. Hiramatsu, *Zeta functions for self-dual codes and a
  Riemann hypothesis analogue*, Bulletin of the Technical College of Hosei
  University **40** (2004), 21–26. Bibliography verified against Kindai; full
  text not obtained. No assertion unique to this paper is claimed here.
- **[C04r]** K. Chinen and T. Hiramatsu, *線形符号のゼータ関数とリーマン予想の類似
  (Iwan Duursma の仕事の紹介)* [Zeta functions for linear codes and an analogue
  of the Riemann hypothesis: a survey of Iwan Duursma's work], RIMS Kokyuroku
  **1361** (2004), 91–101. [Primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1361-11.pdf).
  Full text inspected; Problems 4.3, 4.4, 6.3 are recorded above with attribution.
- **[C04m]** T. Hiramatsu and K. Chinen, *線形符号のゼータ関数とそのリーマン予想*,
  Mathematical Sciences / 数理科学, no. **497**, November 2004, 42–47. Author
  bibliography checked; full text not obtained. This is an expository article;
  no independent conjecture is inferred from its title.
- **[C05s]** K. Chinen, *Zeta functions for linear codes and an analogue of the
  Riemann hypothesis — a survey of Iwan Duursma's work and a generalization*
  (Japanese), Proceedings of Sendai Mini Symposium on Number Theory and
  Combinatorial Theory 2004 (published March 2005), 31–44. Bibliography and the
  early quadratic-power observation are explicitly cited in [C21b]. The
  [original conference link](http://staff.miyakyo-u.ac.jp/~taya/sendaiNC/2004/program.html)
  was inaccessible. Coverage of conjectures unique to this source is incomplete.
- **[C05]** K. Chinen, *Zeta functions for formal weight enumerators and the
  extremal property*, Proc. Japan Acad. Ser. A Math. Sci. **81** (10) (2005),
  168–173, [doi:10.3792/pjaa.81.168](https://doi.org/10.3792/pjaa.81.168).
  [Primary journal PDF](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-81/issue-10/Zeta-functions-for-formal-weight-enumerators-and-the-extremal-property/10.3792/pjaa.81.168.pdf).
  The [arXiv preprint](https://arxiv.org/abs/math/0510182) has the different
  title *Zeta functions for formal weight enumerators and an analogue of the
  Mallows–Sloane bound*. The final signed Type III observation should be cited
  to the journal text, not silently assumed present in every preprint version.
- **[C06a]** K. Chinen, *Formal weight enumerator のゼータ関数と Mallows-Sloane
  bound の類似*, RIMS Kokyuroku **1465** (2006), 17–23.
  [Primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1465-3.pdf).
  Full text inspected. Repeats signed Type II RH and proves the sharp bound;
  no new conjectural kernel product assertion occurs here.
- **[C06b]** K. Chinen, *Formal weight enumerator のゼータ関数とその Riemann 予想*,
  RIMS Kokyuroku **1476** (2006), 233–239.
  [Primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf).
  Full text inspected, especially Conjecture 3.3 and the product observations.
- **[C08]** K. Chinen, *An abundance of invariant polynomials satisfying the
  Riemann hypothesis*, Discrete Math. **308** (24) (2008), 6426–6440,
  [doi:10.1016/j.disc.2007.12.022](https://doi.org/10.1016/j.disc.2007.12.022).
  [Publisher record](https://www.sciencedirect.com/science/article/pii/S0012365X07010072);
  [author preprint](https://arxiv.org/abs/0704.3903). The final publisher-indexed
  text explicitly adds the binary `r=4` verification in Appendix B. This final
  version correction matters when reporting the remaining range.
- **[C09]** K. Chinen, *Distribution of the zeros of certain self-reciprocal
  polynomials*, RIMS Kokyuroku **1665** (2009), 9–16.
  [Primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1665-03.pdf).
  Full text inspected. Repeats the remaining Hamming RH observation and the
  Duursma problem; proves the self-reciprocal root-location criterion.
- **[C10]** K. Chinen, *一般 Hamming 符号から作られる不変式の Riemann 予想について*
  [On the Riemann hypothesis for invariants constructed from general Hamming
  codes], Eighth Algebra and Computation Workshop proceedings (2010), electronic
  publication for the December 2009 meeting. The university bibliography and
  [author's research report](https://kindai.repo.nii.ac.jp/record/3130/files/KAKEN_20540032seika.pdf)
  verify the item and say that some Hamming sequences remain conjectural. The
  old FTP proceedings were not retrieved; no new theorem is inferred.
- **[C17a]** K. Chinen, *Construction of divisible formal weight enumerators and
  extremal polynomials not satisfying the Riemann hypothesis*,
  [arXiv:1709.03380v2](https://arxiv.org/pdf/1709.03380v2), May 21, 2018.
  Final title: *Divisible formal weight enumerators and extremal polynomials not
  satisfying the Riemann hypothesis*, Discrete Math. **342** (12) (2019),
  article 111601, [doi:10.1016/j.disc.2019.111601](https://doi.org/10.1016/j.disc.2019.111601).
  Full preprint inspected; Conjecture 6.1 and Problem 6.2 are on printed p. 16.
- **[C17b]** K. Chinen, *On some families of divisible formal weight enumerators
  and their zeta functions*, [arXiv:1709.03396v1](https://arxiv.org/pdf/1709.03396v1)
  (2017). Final title: *On Some Families of Certain Divisible Polynomials and
  Their Zeta Functions*, Tokyo J. Math. **43** (1) (2020), 1–23.
  [Official final-paper locator](https://projecteuclid.org/euclid.tjm/1592445611).
  Full preprint inspected; final bibliography is verified against the author's
  university records, but final full text was inaccessible. Do not silently
  assign the arXiv conjecture numbers to the journal version.
- **[C17c]** K. Chinen, *Extremal invariant polynomials not satisfying the
  Riemann hypothesis*, [arXiv:1709.03389v1](https://arxiv.org/pdf/1709.03389v1)
  (2017); Appl. Algebra Engrg. Comm. Comput. **30** (4) (2019), 275–284.
  Full preprint inspected. Problems 4.2–4.4 are on pp. 8–9. Its counterexamples
  concern the nonclassical ring at `q=6+2 sqrt(5)`.
- **[C18]** K. Chinen, *Riemann 予想を満たさない extremal な不変式の構成*
  [Construction of extremal invariant polynomials not satisfying the Riemann
  hypothesis], RIMS Kokyuroku **2148**, paper 13, flash report for the December
  10–13, 2018 meeting. [Official contents](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/2148.html);
  [primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf).
  The image-only PDF has internal pp. 1–11. Pages 7–10 were visually inspected.
  It repeats the odd bound and states the small-parameter anti-invariant RH
  observations. The meeting date is verified; a separate final issue publication
  date was not established and is not guessed here.
- **[C21a]** K. Chinen, *On some families of invariant polynomials divisible by
  three and their zeta functions*, Math. J. Okayama Univ. **63** (2021), 175–182.
  [Primary PDF](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf);
  [arXiv:1709.03403](https://arxiv.org/abs/1709.03403).
  Full text inspected. The numbered Conjecture 5 concerns bounds; the following
  unnumbered paragraph contains the two RH assertions.
- **[C21b]** K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
  weight enumerators of genera three and four*, SUT J. Math. **57** (1) (2021),
  55–75. [Primary final PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf).
  The [arXiv version 1811.08246](https://arxiv.org/abs/1811.08246) originally
  referred only to genus three in its title. The inventory uses the full final
  paper, including the numerical observations on pp. 72–74.

### Subsequent research and present project

- **[Y22]** M. Yamagishi, *Formal weight enumerators and Chebyshev polynomials*,
  Appl. Algebra Engrg. Comm. Comput. **33** (5) (2022), 551–568,
  [doi:10.1007/s00200-020-00469-1](https://doi.org/10.1007/s00200-020-00469-1).
  Published online November 19, 2020; issue November 2022.
  [Publisher preview](https://link.springer.com/article/10.1007/s00200-020-00469-1)
  and [author's institutional record](https://pure.nitech.ac.jp/en/publications/formal-weight-enumerators-and-chebyshev-polynomials/)
  inspected. They establish the paper's scope, not every theorem. The abstract
  says a binomial-moment conjecture is stated and only partially supported.
  The full article is subscription content; no accessible author manuscript was
  found in targeted searches. Exact determinant priority/status therefore stays
  qualified. [Kaneko and Yamagishi, pp. 442–444](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en#page=2) identify [Y22] as the source of the Dickson formulas and give the two-power expression in Proposition 2.1. Their p. 449 attributes an even-degree, positive-sign existence criterion to [Y22, Theorem 2]. The determinant derivation in [Appendix A](../../followups/dihedral/main.pdf) concerns the negative sign.
- **[KY22]** N. Kaneko and M. Yamagishi, *On the Riemann hypothesis for a certain
  family of formal weight enumerators*, Kyushu J. Math. **76** (2) (2022), 441–450,
  [doi:10.2206/kyushujm.76.441](https://doi.org/10.2206/kyushujm.76.441).
  [Primary final PDF](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en).
  Full text inspected, particularly Theorem 1.1 and Table 1.
- **[L26a]** C. D. Long, *Duursma's Riemann hypothesis for extremal weight
  enumerators in the four classical Gleason rings*,
  [Hexagon 2612.00495v1](https://hexagonmath.org/2612.00495v1) (2026), preprint.
  This is the user's separate submitted work and is not independent confirmation
  of the present project.
- **[L26b]** C. D. Long, *Riemann hypotheses for formal weight enumerators:
  conjectures of Chinen and Chinen–Imamura*,
  [Hexagon 2612.00543v1](https://hexagonmath.org/2612.00543v1) (2026), preprint;
  [repository manuscript](../../paper/main.tex). The repository and Hexagon
  catalog explicitly exclude both all-degree `q=3/2` RH assertions. Submission
  does not establish peer review or independent acceptance of the proofs.
- **[L26c]** *Negative answers to Chinen's three irrational-parameter existence
  questions*, complete proof and exact certificate package, December 6, 2026.
  [Repository proof](nonexistence/chinen_c17_c19.md). Research developed with
  ChatGPT under Christopher D. Long's direction in a separate research context,
  then retrieved and integrated into this repository. The proof records
  independent internal mathematical and computational checks. It is not an
  external publication or external review, and no priority claim is made.
- **[N21]** M. B. Nathanson, *The Hermite-Sylvester criterion for real-rooted
  polynomials*, Math. Gazette **105** (2021), 122–125;
  [arXiv:1911.01745v2](https://arxiv.org/abs/1911.01745v2).
  The full proof by interpolation was checked. This supplies classical
  machinery used in the C14 coefficient criterion; it is not presented
  as a publication addressing Chinen's problem specifically.
- **[L26d]** Second-pass repository research, December 6, 2026:
  [sharp parameter obstruction and C13](golden-invariant-nonexistence.md),
  [negative q=4/3 RH and C24](negative-q43-rh.md), and the
  [full-scope classical coefficient criterion for C14](general-rh-criterion.md),
  together with the partial results and exact certificates recorded in
  [the audit](audit.md). Developed with ChatGPT under Christopher D. Long's
  direction and independently checked internally. These are repository
  research results, not external publications, and no priority claim is made.
- **[L26e]** Fourth-pass repository research, December 6, 2026:
  [signed Type III completion](signed-type-iii-completion.md),
  [general dihedral kernel products](dihedral-kernel-products.md),
  [sharp quadratic-power parameter union](quadratic-power-global-envelope.md),
  and [actual q=3/2 pencil local limits](../../q-3-2/actual-pencil-local-limit.md).
  The [fourth-pass review](fourth-pass-review.md) and [audit](audit.md) record
  exact verification and independent internal proof checks. These are
  internally checked research results, not external review or a priority claim.

## 4. Search provenance, limits, and unresolved bibliography checks

The search used exact titles, author pairs, the terms `conjecture`, `binomial
moments`, `determinant`, `Chebyshev`, `Hamming`, and Japanese title variants.
It followed references backward from [C21b], [C17a–c], [KY22], and [Y22], and
searched forward through publisher records, arXiv, institutional author pages,
and Hexagon. Recent-result searches used a date filter; broad and targeted
queries were checked with both available search engines. Only original papers,
publisher metadata, and author/institutional records support technical or status
claims above. Secondary bibliographic indexes were used only to discover leads.

Concrete query families included:

- `"Chinen" "Conjecture 6.1" determinant`;
- `"Formal weight enumerators and Chebyshev polynomials" conjecture pdf`;
- `"Chinen" "Yamagishi" "binomial moments"`;
- `"An abundance of invariant polynomials" "Appendix B"`;
- `"Chinen" "Hamming" "Riemann"` and the Japanese Hamming proceedings title;
- `"On Some Families of Certain Divisible Polynomials"` plus the official
  Euclid locator and the author bibliography;
- `site:arxiv.org Chinen formal weight enumerator conjecture`;
- `site:hexagonmath.org Chinen conjectures`;
- the RIMS numbers 1361, 1465, 1476, 1665, and 2148 and their official contents.

No additional clearly relevant 2023–2026 third-party resolution was identified
in those searches. This is a search result, not a universal nonexistence claim.
The current Hexagon catalog exposes the user's two relevant submissions.

The main remaining literature gaps are: the complete final text of [C17b]; the
full determinant/binomial-moment discussion in [Y22]; and possible assertions
unique to [C04h], [C04m], [C05s], or the old [C10] proceedings. Consequently the
honest claim is **a source-audited inventory of all assertions found in the
checked corpus**, not a guarantee that no additional Chinen remark exists in an
unretrieved source.

## Appendix A. Complete determinant proof

The complete all-degree proof is in [determinant-chebyshev.md](determinant-chebyshev.md),
with the independent exact matrix check in
[verify_determinant_chebyshev.py](verify_determinant_chebyshev.py). It proves C15;
publication priority relative to [Y22] remains unverified.

## Appendix B. Independent check of the new dihedral bound argument

The proof in `dihedral-bounds.md` was read independently during this audit.
Its key cancellation is valid: with `G=1+at`, `F=Re(1+i sqrt(at))^ell`,
`A(1,y)=yB(t)`, and `z=tB^2/G^ell`, one indeed has

```math
z'=BF/G^{\ell+1}.
```

For the odd-power module, the residue transformation of
`C(z)=1/(F G^N)` therefore removes `F` rather than leaving an uncontrolled
factor. At `j=k+1`, the remaining exponent `ell-r-1` is nonnegative, and
`B^(-2k-3)` has strictly positive coefficients because the roots of `B` are
positive and `ell>=3`. This proves the needed nonvanishing uniformly in
degree. The even-power calculation likewise follows from Lagrange inversion.

The homogeneous basis, uniqueness argument, and first-weight signs are
consistent. The Laplacian product formula and target degree in the transport
theorem also check out. The note correctly keeps the MacWilliams hypothesis
for its full zeta-multiplier identity and does not infer RH in the irrational
rings solely from the sharp bound. The special `ell=5,j=2` case is an
invariant odd-degree sector, so the distinction between the parity parameter
and the MacWilliams sign is essential and is correctly made there.
