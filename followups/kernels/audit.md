# Kernel powers and dihedral products

The [paper](main.pdf) reduces all three named powers and both product observations to two arguments. The harmonic theorem subsumes the binary product. The ternary and arbitrary-parameter products follow from inserting unit-circle factors.

## Proof and calculation

Checked the identification with the reduced polynomial for kernel exponent at least two. Exponents zero and one have only the coefficient interpretation. The proof accounts for the two removed factors, degree and leading coefficient, repeated input factors, a constant Mellin polynomial, the gaps between consecutive roots, and all deleted integer shifts. The change of variable includes both complex poles and the real projective point at infinity. The theorem concerns products and does not locate the zeros of arbitrary sums.

The [extended run](../checks/verify_kernel_powers-extra.txt) passed 51 original-definition and Sturm checks, 27 Mellin checks and 1,248 shift checks. The [general product run](../checks/verify_dihedral_kernel_products.txt) passed 88 construction checks and certified 3,144 circle zeros. These checks support analytic proofs with unbounded exponents.

## References

1. Checked the [Kyoto proceedings](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf), pp. 233 and 236–238. The bibliography translates the Japanese title. Definitions 2.1 and 2.4 and Theorem 2.3 fix the normalization. Proposition 3.1 and Theorem 3.2 are prior results. Conjecture 3.3 and the two product observations have different status in the source.
2. Checked Duursma's [zeta paper](https://api.crossref.org/works/10.1016/S0166-218X(00)00344-9) against DOI metadata.
3. Checked the [ultraspherical paper](https://api.crossref.org/works/10.1016/S0012-365X(02)00683-0) against DOI metadata. Its use is historical.
4. Checked the [classical preprint](https://hexagonmath.org/pdf/2612.00495v1), Sections 2–4.
5. Checked the [earlier Chinen preprint](https://hexagonmath.org/pdf/2612.00543v1), Section 3, especially Lemmas 3.1 and 3.3.
6. Confirmed both programs at the [fixed Git revision](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/e1e09bd704b4df31d8a007b358d588b48287a9a4/research/further-conjectures).
7. Checked [Duursma’s chapter](https://doi.org/10.1090/dimacs/056/09) and [Definition 4.1 in the author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). The reciprocal roots have modulus $\sqrt q$ exactly when the zeros have modulus $1/\sqrt q$.
8. [Kaneko and Yamagishi, pp. 442–444](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en#page=2) give the two-power formula in Proposition 2.1 for coprime indices. The product theorem allows noncoprime indices and uses a different coefficient map.
9. Checked the [publisher record](https://link.springer.com/article/10.1007/s00200-020-00469-1) for the Chebyshev and Dickson results. The attribution in item 8 is explicit. The full text of item 9 was unavailable.
