# Quadratic powers • manuscript audit

Reviewed December 6, 2026. This is an internal mathematical, computational and bibliographic review. It does not certify publication priority or human review.

## Scope and proof checks

- Theorem A concerns every real parameter above one. The sign argument first bounds the number of exceptional zeros, then excludes a negative pair. The proof uses continuity at the transition, where an endpoint sign by itself would be inconclusive. The Catalan equation, strict decrease and first-order limit require no finite root calculation.
- Theorem B changes the quantifier to existence of an exponent. Its sharp lower bound uses the complete finite certificate and an explicit analytic tail. The proof of concentration is uniform even as the parameter approaches zero. A formula in each degree below one and monotonicity of the full widths are left open.
- For Theorem C the trace convention is unreflected. The printed quartic and quintic are obtained by reflection and multiplication by 63 and −231, respectively. The Sturm counts cover open cells. The separate argument at a simple discriminant zero excludes isolated admissible parameters. The two corrected table entries are numerical observations on printed p. 73, distinct from the numbered conjectures.
- The six original verification programs and JSON input exist at [the cited revision](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/e1e09bd704b4df31d8a007b358d588b48287a9a4/research/further-conjectures). Section 7 gives the filenames and the required `--small-q` option for the affirmative ranges below one. The JSON SHA-256 is `afbe680ae6995779276bd5ec18c9e06b8b33c4a84978809051688f485acae62d`.

## Additional independent implementation

Run the following command from the repository root.

~~~sh
uv run --with python-flint==0.9.0 python followups/quadratic/audit_cover.py
~~~

The [second checker](audit_cover.py) reads only the same interval data. It imports no research verifier. With the notation of Section 5 and $L=Z-2D$, it iterates $S_m=L^{m-1}K_m$ and $V_m=L^m J_m$ without Gaussian division. For the trace power sums it computes derivatives as $m U_{m-1}$, where $U_{-1}=0$, $U_0=1$, and $U_j=Z U_{j-1}-qD^2 U_{j-2}$. This identity follows by differentiating the two characteristic powers. The imaginary part of $V_m\overline{L S_m}$ multiplies the required witness by $|L|^{2m}>0$.

For a witness $p$ of degree $n$ on $[l,r]$, the checker forms $(1+t)^n p((l+rt)/(1+t))$ by two affine shifts and reversal. Its coefficients are positive multiples of the Bernstein coefficients. The run passed all 56,894 strict signs on 763 intervals for the 136 exponents, including the coverage checks. It also reproduced all eight rational enclosures of the four pairs of endpoint values in Section 6.2 by exact quadratic-field arithmetic. This check shares the stated recurrence and the FLINT integer polynomial library with the main calculation.

## References

| Entry | Verification |
|---|---|
| 1 | [Chinen, arXiv v1](https://arxiv.org/abs/1709.03396v1), p. 3 and Section 2, credits the differential method to Duursma and Okuda. The preprint version is explicit. |
| 2 | [Publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf), title page and pp. 55–56, 58, 69–74. Checked the zeta convention, (1.7), powers five and six, all six table rows and Conjectures 6.1–6.3. The citation links directly to the inspected text. |
| 3 | [Duursma's institutional publication record](https://experts.illinois.edu/en/publications/from-weight-enumerators-to-zeta-functions/) confirms the title, author, volume, issue, pages, year and DOI. The attribution is also confirmed by entry 2. No uninspected formula from the 2001 article is used. |
| 4 | [Kaneko and Yamagishi, journal record](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_article/-char/en) and [full text](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en), Proposition 2.2 on p. 444 and (2.1) on p. 445. |
| 5 | [Hexagon 2612.00495v1](https://hexagonmath.org/2612.00495v1) and [archived Section 2](https://github.com/long-mathematics/duursma-extremal-enumerators/blob/64f007eb03f690efcf92ec2607ffbd539d2c47f7/duursma-extremal.tex). The factorial multiplier is specialized at shift zero and its proof is included. |
| 6 | [Hexagon 2612.00543v1](https://hexagonmath.org/2612.00543v1) and [frozen manuscript](https://github.com/long-mathematics/chinen-zeta-conjectures/blob/8bf50547ab9a3c6c04ed61fd04965fbdd7f02a14/paper/main.pdf). Checked Theorem C and Proposition 2.1. The fixed-degree neighborhood and the classification at two are credited to this earlier preprint. |
| 7 | Checked the exact Git tree, six scripts, certificate file and archived calculations described above. |
| 8 | [SymPy citation instructions](https://docs.sympy.org/latest/citing.html) confirm the article and DOI. |
| 9 | [Versioned python-flint release](https://pypi.org/project/python-flint/0.9.0/) confirms the package version and year. |
| 10 | Checked [Duursma’s chapter](https://doi.org/10.1090/dimacs/056/09) and [Definition 4.1 in the author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). The reciprocal roots have modulus $\sqrt q$ exactly when the zeros have modulus $1/\sqrt q$. |

## Typesetting

The standalone source compiled with pdfLaTeX in three passes. All ten bibliography entries were cited and resolved. The final build had no overfull boxes or undefined references. All eleven rendered pages were visually checked, including the three-column tail bounds, rational event intervals and command-line option.
