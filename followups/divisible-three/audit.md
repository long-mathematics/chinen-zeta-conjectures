# Divisibility by three

The [paper](main.pdf) proves all-degree signed Type III RH and both parts of the first-weight conjecture. It leaves both all-degree RH questions at the second parameter open. The additional local limit is documented in the [research record](../../q-3-2/actual-pencil-local-limit.md) and is not needed here.

## Proof and calculation

- The signed degree formula is necessary to ensure that the differential extractions account for the whole polynomial. The final proof invokes Kaneko–Yamagishi (2.1) for both transforms. The elementary bound from the definition alone would be insufficient.
- Checked the ternary triangular basis, sign, endpoint multiplicities, weighted derivative, integral constants, transport indices and degrees 6 and 10. The [symbolic run](../checks/verify_signed_type_iii_completion.txt) retains an indeterminate degree parameter. The circle theorem does not rely on a cutoff.
- Checked the two series extractions, octic covariance, all eight residual degrees, and the four prescribed off-circle zeros. The [coordinate run](../checks/verify_all_family_circle_count.txt) verifies the transformations. The limiting lower fraction is two thirds of the zeta degree.
- The [full degree-2400 rerun](../checks/verify_chinen.txt) passed for 400 positive and 399 negative forms. The precision, sign test, removal of the two negative-sign endpoints, and degree exhaustion are in Section 6. The computation proves the finite statement alone.

## References

1. Checked the final [2005 article](https://doi.org/10.3792/pjaa.81.168), Section 4 on p. 172, including the unnumbered question and the two initial polynomials.
2. Checked [Chinen's 2021 paper](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf), Theorems 1.1–1.2, Proposition 4, (1.4)–(1.8), Conjecture 5 and the separate RH observation on p. 181.
3. Checked the [Arb bibliographic record](https://api.crossref.org/works/10.1109/TC.2017.2690633).
4. Checked [Duursma's record](https://api.crossref.org/works/10.1016/S0166-218X(00)00344-9) and Chinen's use of the coefficient definition.
5. Checked [Kaneko–Yamagishi](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en), p. 445, for the degree and signed equation.
6. Checked the [classical preprint](https://hexagonmath.org/pdf/2612.00495v1), Sections 2 and 5, for the insertion count and ternary comparison.
7. Checked [2612.00543v1](https://hexagonmath.org/pdf/2612.00543v1), Theorem A and Lemmas 3.1 and 3.3. Its result covers the other three signed types.
8. Verified the three named programs at the [fixed Git revision](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/e1e09bd704b4df31d8a007b358d588b48287a9a4).
9. Checked [Duursma’s chapter](https://doi.org/10.1090/dimacs/056/09) and [Definition 4.1 in the author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). The reciprocal roots have modulus $\sqrt q$ exactly when the zeros have modulus $1/\sqrt q$.
