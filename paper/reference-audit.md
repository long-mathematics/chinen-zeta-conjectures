# Reference and statement audit

Prepared 5 December 2026 (America/New_York) for the unified Hexagon manuscript. The mathematical baseline is repository commit `02093e01bb1bbfb68b1f0000acf1f21cfe081136`.

This audit distinguishes direct inspection of a paper from verification of its publication metadata. Page numbers below are printed page numbers, not zero-based PDF indices. A checked citation locates an assertion; it does not independently certify that assertion or the new manuscript's proof.

## Conclusions and required citation choices

1. The signed classical result addresses Chinen's 2005 **Problem 3.3** (Type II) and his 2017 **Conjecture 3.7** (Types I and IV). The latter numbering belongs to **arXiv:1709.03396v1**, not a verified copy of the 2020 journal version.
2. The invariant `q=4/3` result addresses **Conjecture 4.5** of that same arXiv version. It does not establish the separate anti-invariant extremal first-weight conjecture in that paper.
3. Chinen–Imamura **Conjectures 6.1 and 6.2 are on p. 73**, and **Conjecture 6.3 is on p. 74**. They form one closely related group of results, not one individually numbered conjecture.
4. Cite **Kaneko–Yamagishi, equation (2.1), p. 445**, for the common functional equation with either MacWilliams sign and real `q>0`, `q!=1`. Attribute the underlying theory to Duursma. For the normalized-weight identity, cite **Kaneko–Yamagishi, Proposition 2.2, p. 444**, which explicitly attributes it to Duursma.
5. Chinen's two `q=3/2` RH assertions occur in an **unnumbered conjecture immediately after Conjecture 5**, on p. 181. Conjecture 5 itself concerns first-weight bounds. The outlook must not present those RH assertions as solved.
6. The Long reference is an identified Hexagon **preprint, version 1**, with **no DOI assigned**. Its record describes Christopher D. Long as contributor; the bibliography can retain that designation.
7. Add the checked Arb, python-flint, and SymPy references below at their actual uses. Record software versions separately in the reproducibility appendix.

## Checked mathematical references

### Chinen 2005: original Type II problem

**Metadata:** Koji Chinen, *Zeta functions for formal weight enumerators and the extremal property*, Proceedings of the Japan Academy, Series A, Mathematical Sciences **81**, no. 10 (2005), 168–173. DOI: [10.3792/pjaa.81.168](https://doi.org/10.3792/pjaa.81.168).

**Primary full text:** [publisher PDF](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-81/issue-10/Zeta-functions-for-formal-weight-enumerators-and-the-extremal-property/10.3792/pjaa.81.168.pdf).

**Checked support:** Definition 1.4 specifies the signed Type II formal weight enumerators. Theorem 2.1 gives their negative functional equation. **Problem 3.3, p. 170**, asks whether all extremal formal weight enumerators satisfy RH. This is the Type II target in the manuscript; it does not additionally demand simplicity or interlacing. Publication metadata is also confirmed by the author's [institutional bibliography](https://www.math.kindai.ac.jp/laboratory/chinen/).

**Status:** full primary text inspected. Existing title, journal, year, pages and DOI are correct.

### Chinen 2017 / 2020: Types I and IV, and `q=4/3`

**Version used for statements:** Koji Chinen, *On some families of divisible formal weight enumerators and their zeta functions*, [arXiv:1709.03396v1](https://arxiv.org/abs/1709.03396v1), 11 September 2017; [PDF](https://arxiv.org/pdf/1709.03396). The inspected PDF explicitly identifies itself as v1.

**Checked locators:** **Conjecture 3.7, p. 11:** signed Types I and IV RH. **Theorem 3.9, pp. 11–12:** homogeneous coefficient transforms for those families. **Conjecture 4.5, p. 19:** extremal invariant `q=4/3` RH. **Theorem 4.6, p. 19:** degree `12k` to `12k-2` construction and zeta factor `4T^2-6T+3`. In extracted text, the number 18 immediately before Conjecture 4.5 is the previous page's footer.

**Published counterpart:** *On some families of certain divisible polynomials and their zeta functions*, Tokyo Journal of Mathematics **43**, no. 1 (2020), 1–23. Metadata is verified on the author's [institutional bibliography](https://www.math.kindai.ac.jp/laboratory/chinen/) and [university research profile](https://www.kindai.ac.jp/english/research/researchers/introduce/chinen-koji-8cd.html).

**Limit:** the publisher served a service notice; journal statement numbering was not checked. A secondary index suggests DOI `10.3836/TJM/1502179317`, but this audit did not verify it against accessible primary metadata. Omit that DOI. Retain an explicit note that theorem/conjecture numbering refers to arXiv v1.

### Chinen–Imamura 2021: three elementary-family conjectures

**Metadata:** Koji Chinen and Yuki Imamura, *On the Riemann hypothesis for self-dual weight enumerators of genera three and four*, SUT Journal of Mathematics **57**, no. 1 (2021), 55–75. The final bibliography links the directly inspected publisher PDF.

**Primary sources:** [journal issue contents](https://www.rs.tus.ac.jp/sutjmath/pg157.html), [full publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf). Authors, title, volume, issue, year and page range were inspected directly. The candidate DOI `10.55937/sut/1622825731` could not be independently verified: exact-DOI searches, Crossref, the DOI resolver and Project Euclid did not return accessible primary metadata. The positive exact-DOI hit was the earlier Long preprint's bibliography, which is not independent verification. The candidate DOI was therefore **omitted**, using the checked publisher PDF instead.

| Locator | Original assertion and scope |
| --- | --- |
| Conjecture 6.1, p. 73 | For each `m>=2`, existence of `q` close to 1 for which `W_(m,q)` satisfies RH. A punctured neighborhood result is stronger. |
| Conjecture 6.2, p. 73 | Coefficient formula for invariant `W`, initially for `1<=k<=g-1`, with the constant coefficient specified separately. A proof without invariance and over the full coefficient range is stronger. |
| Conjecture 6.3, p. 74 | In the established domain `m>=2`, `(x^2+y^2)^m` satisfies RH exactly for `m=2,3,4,5`. |

**Status:** primary statement text inspected; no mismatch in the targeted claims.

### Duursma 2001: origin of the zeta formalism

**Metadata:** Iwan Duursma, *From weight enumerators to zeta functions*, Discrete Applied Mathematics **111**, nos. 1–2 (2001), 55–73. DOI: [10.1016/S0166-218X(00)00344-9](https://doi.org/10.1016/S0166-218X(00)00344-9).

**Primary metadata:** [publisher record](https://www.sciencedirect.com/science/article/pii/S0166218X00003449), [author's institutional publication record](https://experts.illinois.edu/en/publications/from-weight-enumerators-to-zeta-functions/). Both confirm the title, author, volume, year, page range and DOI; the publisher specifies 15 July 2001.

**Verified use and limitation:** cite for the zeta-polynomial framework and its relationship to weight enumerators. The full article was not retrieved in this audit. The locator **equation (8), p. 59** is explicitly corroborated by Kaneko–Yamagishi's discussion preceding their equation (2.1); it has not been represented as independently inspected here. The new paper should cite the directly inspected Kaneko–Yamagishi equation for its general signed real-parameter formulation. Do not confuse this paper with Duursma's 1999 paper or the 2003 ultraspherical-polynomial paper.

### Kaneko–Yamagishi 2022: precise checked identity references

**Metadata:** Naoya Kaneko and Masakazu Yamagishi, *On the Riemann hypothesis for a certain family of formal weight enumerators*, Kyushu Journal of Mathematics **76**, no. 2 (2022), 441–450. DOI: [10.2206/kyushujm.76.441](https://doi.org/10.2206/kyushujm.76.441).

**Primary full text:** [J-STAGE PDF](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en); [publisher record](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_article/-char/en).

**Checked support:** **Proposition 2.2, p. 444** gives the normalized-weight identity and credits Duursma. **Equation (2.1), p. 445** states

`P(t) = epsilon P(1/(q t)) (sqrt(q) t)^(n+2-2d)`

for `A^sigma=epsilon A`, `epsilon=+/-1`, and `d>1`, including exact degree `n+2-2d`. Its surrounding text connects the proof to Duursma 2001, equation (8), p. 59. These are checked and suitably scoped citations for the common setup. Cite the source even if the new manuscript supplies its own derivation.

**Status:** full primary text and DOI inspected; existing metadata is correct.

### Chinen 2021: remaining `q=3/2` assertions

**Metadata:** Koji Chinen, *On some families of invariant polynomials divisible by three and their zeta functions*, Mathematical Journal of Okayama University **63** (2021), 175–182.

**Primary full text:** [publisher PDF](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf). The [author's institutional bibliography](https://www.math.kindai.ac.jp/laboratory/chinen/) also confirms publication metadata.

**Checked support:** **Section 3, p. 181**, contains Conjecture 5(i),(ii) on extremal first-weight bounds. The following **unnumbered conjecture** proposes RH for the extremal invariant and anti-invariant families. Cite that unnumbered conjecture in the outlook. The two RH assertions remain outside the submitted theorems; the citation does not support a claim that auxiliary root-support or residue-sign hypotheses have been proved.

**Status:** full primary text inspected. No DOI is needed or claimed here.

### Long 2026: related method and precise preprint identity

**Record:** Christopher D. Long (contributor), *Duursma's Riemann hypothesis for extremal weight enumerators in the four classical Gleason rings*, Hexagon preprint **2612.00495v1**, **version 1, 5 December 2026**.

**Primary source:** [Hexagon record](https://hexagonmath.org/2612.00495v1). Its source link pins [commit 64f007eb03f690efcf92ec2607ffbd539d2c47f7](https://github.com/long-mathematics/duursma-extremal-enumerators/tree/64f007eb03f690efcf92ec2607ffbd539d2c47f7).

**Checked metadata:** exact title, contributor, version and date are shown by the record; DOI is explicitly not assigned. The supplied citation format lists Long as contributor rather than an ordinary author field. The record also states its AI provenance and absence of human checking. It should therefore be described as a preprint, without implying journal review or human certification.

**Permitted use:** acknowledge adaptation of the beta-integral/Euler-operator and circle-zero-count approaches. Prove the requisite lemmas in the new paper, or identify precise dependencies explicitly; a metadata audit of the earlier preprint is not an independent audit of all its proofs.

## Computational references

### Arb

**Verified citation:** Fredrik Johansson, *Arb: Efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Transactions on Computers **66**, no. 8 (2017), 1281–1292. DOI: [10.1109/TC.2017.2690633](https://doi.org/10.1109/TC.2017.2690633).

**Primary sources:** [author's full paper](https://fredrikj.net/math/arbpaper.pdf), [author's bibliography](https://fredrikj.net/calcium/bibliography.html). The paper describes real and complex ball arithmetic with propagated rigorous error bounds; the bibliography verifies the final publication metadata and DOI.

**Use:** cite for the interval-arithmetic implementation used to enclose arithmetic and polynomial values. This citation does not substitute for proving that a particular program's intervals imply the claimed root count.

### python-flint, version 0.9.0

**Verified software reference:** The python-flint developers, *python-flint*, version **0.9.0** (2026), [versioned official package record](https://pypi.org/project/python-flint/0.9.0/).

**Primary evidence:** the project-maintained PyPI record states the release date **3 July 2026**, links the [official repository](https://github.com/flintlib/python-flint/), describes the FLINT/Arb interface, and supplies the versioned source distribution. Its source distribution is `python_flint-0.9.0.tar.gz`, SHA-256 `686b2907eedaf0c0842caefab29a5775d2e633fd5815b81e13b81ca2c6ad0a36`. PyPI records trusted publishing from source commit `572c8a213a88c0f92feb1bdb938ce4622f4517fa`.

**Use:** supports the package identification, version and backend description. Use the versioned package URL rather than an unverified guessed GitHub release-tag URL. The reproducibility manifest, not the citation, records the actual installed environment used in verification.

### SymPy

**Verified recommended citation:** Aaron Meurer et al., *SymPy: symbolic computing in Python*, PeerJ Computer Science **3** (2017), e103. DOI: [10.7717/peerj-cs.103](https://doi.org/10.7717/peerj-cs.103).

**Primary sources:** the project's [official citation instructions, headed SymPy 1.14.0 documentation](https://docs.sympy.org/latest/citing.html), and [official paper repository](https://github.com/sympy/sympy-paper). Both provide the recommended citation and full author-list BibTeX. The publisher page itself did not load in this audit; the project's own citation instructions were inspected directly.

**Use:** cite for symbolic algebra and exact polynomial computations. State **SymPy 1.14.0** in the computational appendix; the cited 2017 paper describes the software, not that specific later release.

## Suggested new or clarified bibliography items

The existing mathematical entries are substantively correct subject to the version and attribution choices above. These concise LaTeX items can supplement them:

```tex
\bibitem{arb}
F. Johansson,
\emph{Arb: Efficient arbitrary-precision midpoint-radius interval arithmetic},
IEEE Trans. Comput. \textbf{66} (2017), no.~8, 1281--1292.
\url{https://doi.org/10.1109/TC.2017.2690633}.

\bibitem{pythonflint}
The python-flint developers,
\emph{python-flint}, version~0.9.0 (2026).
\url{https://pypi.org/project/python-flint/0.9.0/}.

\bibitem{sympy}
A. Meurer et al.,
\emph{SymPy: symbolic computing in Python},
PeerJ Comput. Sci. \textbf{3} (2017), e103.
\url{https://doi.org/10.7717/peerj-cs.103}.

\bibitem{long}
C. D. Long (contributor),
\emph{Duursma's Riemann hypothesis for extremal weight enumerators
in the four classical Gleason rings},
Hexagon preprint 2612.00495v1 (2026).
\url{https://hexagonmath.org/2612.00495v1}.
```

For `chinen17`, retain both titles and add: “Statement numbering refers to arXiv:1709.03396v1.” A journal DOI should be added only after independent primary verification. Do not silently change a citation of Conjecture 4.5 into a citation of a different journal numbering.

## Scope of this audit

All claimed original problem/conjecture locators and the Kaneko–Yamagishi identities were checked in accessible primary text. The two explicit retrieval limitations are Duursma's full 2001 article and Chinen's 2020 journal-version text; both have independently verified primary metadata, and precise accessible substitutes are identified above. Service-blocked DOI pages do not imply incorrect citations, but their failures have not been concealed.

The final source archive should identify its own frozen source/version. The baseline commit at the top of this file identifies the mathematics examined at the start of this audit; it is not a claim that later manuscript files already existed at that commit. The repository citation and verification manifest should agree with the final package.

## Audit of the generated submission

The generated `paper/main.tex` and its bibliography template `paper/references.tex` were subsequently inspected together. The bibliography contains **11 distinct items**. All 11 are cited, no citation key is undefined or duplicated, and the final manuscript contains **25 citation commands**. The initial assembled bibliography matched its template exactly. The final source-integrity correction replaces the CI candidate DOI with its checked publisher PDF in the template; the build regenerates that bibliography into `main.tex` before freezing the submission.

| Key | Use in the submission | Audit result |
| --- | --- | --- |
| `chinen05` | Type II target, signed setup and extremal degrees | Correct Problem 3.3 locator; metadata and primary text checked. |
| `chinen17` | Types I/IV and `q=4/3` targets, ring conventions, coefficient transforms | Correct arXiv v1 numbering and page locators; Theorem 3.9 supports the cited first and third coefficient transforms. |
| `chinen32` | Unresolved `q=3/2` outlook | Correct p. 181 distinction between Conjecture 5 and the following unnumbered RH conjecture. |
| `ci` | Conjectures 6.1–6.3 | Correct original domains and pp. 73–74; stronger conclusions are identified as stronger; checked publisher PDF replaces the unverified candidate DOI. |
| `duursma` | Zeta framework and historical attribution | Correct publication metadata; general signed formula is precisely supported by the separate KY citation. |
| `ky` | Functional equation and established normalized-weight transform | Correct equation (2.1), p. 445, and Proposition 2.2, p. 444. |
| `long` | Euler/circle-insertion method lineage | Correct preprint identity and contributor designation; new paper re-proves its preservation tools. |
| `software` | Fixed verification programs, archived output and separate open-problem notes | Correct immutable Git revision; described files exist at that revision. |
| `arb` | Rigorous ball arithmetic | Correct article metadata and appropriate computational attribution. |
| `pythonflint` | Python interface, exact rational arithmetic and Arb access | Correct official versioned 0.9.0 record. |
| `sympy` | Symbolic and exact polynomial computations | Correct recommended software article; implementation version is stated separately. |

### Fixed repository citation

The cited repository title is consistent with its README: *Chinen's zeta conjectures for weight enumerators*. The subtitle in the bibliography describes the cited verification material. At the cited Git object `02093e01bb1bbfb68b1f0000acf1f21cfe081136`, direct tree inspection confirms all three `verify.py` programs, `audit/verification-output.txt`, `audit/submission-readiness-output.txt`, and the separate `q-3-2` research notes. The original proof headers and README identify Christopher D. Long. This checks the bibliographic object and file presence, not a new execution of every certificate.

### Attribution and notation decisions

The manuscript correctly identifies three **groups** of questions rather than claiming that there are only three individually numbered conjectures. Its coefficient-inversion discussion explicitly acknowledges the established Duursma transform. The `q=3/2` assertions are kept separate from the proved results, and finite zero certificates are distinguished from analytic all-degree proofs.

The Methods section now explicitly credits the Duursma–Okuda–Chinen differential-operator lineage before describing Long's preservation framework. Chinen's arXiv v1, **p. 3 and Section 2**, attributes the theory to Duursma and its generalization to Okuda; Chinen then develops the formal-weight-enumerator version in Theorem 2.3. The implemented citation to that section suffices for this historical description because the new manuscript derives every differential identity it uses. No extra indispensable external theorem is being silently assumed. The older Duursma work meant in this history is his **2003 ultraspherical-polynomial paper**, not the separately cited 2001 zeta-framework article.

For completeness, Okuda's [original RIMS PDF](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B20/pdf/B20_005.pdf) was opened: Takayuki Okuda, *Relation between zeta polynomials and differential operators on some invariant rings* (in Japanese), RIMS Kôkyûroku Bessatsu **B20** (2010), 57–69. Adding it is optional when the history is expressly cited through Chinen; it is not needed as an unproved dependency.

The final manuscript implements both pinpoint-citation refinements: p. 444 is included with Proposition 2.2, and the p. 73 CI citation appears at the identification of Conjecture 6.2. The generic matrix is now denoted by `gamma`, so `M` consistently denotes zeta degree. The `q=4/3` calculation uses the already defined MacWilliams matrix `sigma_q` and locally defines its column vectors. The use of an integer zeta degree rather than an integer genus in the common signed setup is correct and avoids the odd-degree Type IV pitfall.

The final AI acknowledgment names OpenAI ChatGPT and accurately describes assistance in argument development, drafting and audit; it does not imply independent human review. It does not copy the previous Long preprint's separate human-understanding declaration. That earlier record's contributor/version metadata does not establish the extent of human checking for the present work.

**Final citation finding:** no incorrect bibliography item, wrong conjecture number, unsupported page locator, or missing indispensable cited dependency was found among the 11 final items. The primary-source access limits recorded above remain: Duursma 2001 full text and Chinen 2020 journal-version text were unavailable. Both the unverified Tokyo DOI and the independently unverified CI candidate DOI are omitted. The CI entry instead contains its directly inspected publisher PDF, alongside checked journal metadata and statement locators.
