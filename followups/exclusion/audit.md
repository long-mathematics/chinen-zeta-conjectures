# Internal audit of the four existence questions

Reviewed December 6, 2026. The nine-page manuscript is self-contained. The order-ten proof is computer-assisted. No claim of external review, publication priority or submission is made.

## Scope and mathematics

- Theorem A covers normalized forms even in the second variable, both MacWilliams signs, both degree parities and arbitrary complex coefficients. The quadratic has constant zeta polynomial. The equality case strengthens the [archived strict inequality](../../research/further-conjectures/golden-invariant-nonexistence.md). At the threshold the moment bound is still strict from degree five on. In degree four both reciprocal roots must equal the positive radius of the reciprocal circle. The factor acquired by descent has a nonreal pair, excluding a higher first weight.
- Theorem B concerns exactly the negative homogeneous parts in Chinen's three larger conjugate parameters. The proof checks the harmonic basis, stability of the module under descent, the first surviving coefficient, odd moments and the degree threshold. It makes no claim about the smaller conjugates. Appendix A applies Hermite–Sylvester with a second interval form, including complex input, odd degree, extra endpoint factors and multiple roots.
- The signed degree and normalization are proved directly by residues. Comparing the coefficients of weights one and zero before applying triangular injectivity avoids assuming the degree of the reciprocal polynomial.

## Exact checks

Run these commands at the repository root with standard Python 3.

```sh
python3 followups/exclusion/verify_determinants.py
python3 research/further-conjectures/nonexistence/verify_c18_finite.py
python3 research/further-conjectures/nonexistence/verify_c18_tail.py
```

The new [independent checker](verify_determinants.py) reconstructs the zeta coefficients from the defining triangular system and the derivatives by the Chebyshev recurrence. It uses the derivative indices alone. All 45 determinants and 125 replacement determinants were strictly positive under exact rational interval evaluation at the specified real embedding. The program and Table 1 were compared directly with all 45 archived support lists and matched. The [archived verification](../../research/further-conjectures/nonexistence/) separately passed all 125 exact basis identities, all 125 multiplier signs, and the logarithmic and analytic bounds. The finite data have SHA-256 `a40f1c7f7355111666a4964a91f73e88c60bb1aa17a75e01c8121338bbdfe1f3`. Neither check needs floating-point root finding.

## References

All six journal records were checked for author, title, journal, year, volume, issue, pages or article identifier and DOI against publisher or DOI metadata. Entry 6 gives the proof and certificate directory at the pinned Git revision. Entry 8 is a book chapter. Citation numbering in the Chinen papers follows the specified public versions.

1. [Chinen, arXiv:1709.03389v1](https://arxiv.org/pdf/1709.03389v1). Checked Definition 1.1, Theorem 2.2, Problem 4.3 on p. 8 and Problem 4.4 on p. 9. The [author's university record](https://www.kindai.ac.jp/science-engineering/english/education/teachers/detail/01_chinen_koji.html) and [Crossref](https://api.crossref.org/works/10.1007/s00200-018-0372-0) verify the publication particulars.
2. [Chinen, arXiv:1709.03380v2](https://arxiv.org/pdf/1709.03380v2). Definition 1.2 imposes the negative sign. Problem 6.2(ii) on p. 16 lists exactly the three parameters. The [published title](https://www.sciencedirect.com/science/article/pii/S0012365X19302638) differs from the preprint title.
3. [Chinen and Imamura](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf). Checked the low-genus scope and the quadratic-square range in Section 5. The sharp universal bound does not assert priority for that square.
4. [Duursma](https://www.sciencedirect.com/science/article/pii/S0166218X00003449). The publisher record and abstract support the historical attribution. The weight identity is also printed in reference 5 and is derived in the manuscript.
5. [Kaneko and Yamagishi](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en). Checked Table 1, Theorem 1.1, Propositions 2.1 and 2.2, and (2.1), pp. 442–445. The generator result is distinguished from the module statement.
6. [Long, exact verification archive](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/e1e09bd704b4df31d8a007b358d588b48287a9a4/research/further-conjectures/nonexistence). Checked the revision, relative targets, proof title, programs and data locally from git.
7. [Nathanson](https://doi.org/10.1017/mag.2021.19). Checked the classical criterion and interpolation argument in [arXiv:1911.01745v2](https://arxiv.org/pdf/1911.01745v2) and the [Cambridge record](https://www.cambridge.org/core/journals/mathematical-gazette/article/abs/10506-the-hermitesylvester-criterion-for-realrooted-polynomials/7F5C5395F235F18A21A6816C0A78799C).
8. Checked [Duursma’s chapter](https://doi.org/10.1090/dimacs/056/09) and [Definition 4.1 in the author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). The reciprocal roots have modulus $\sqrt q$ exactly when the zeros have modulus $1/\sqrt q$.

## Build and visual review

Three pdfLaTeX passes completed with no warnings, unresolved references or bad boxes. All nine pages were rendered with Poppler and inspected. The PDF contains seven DOI links, both versioned preprints and the pinned GitHub link. The bibliography is embedded and no external input is required to compile the TeX.
