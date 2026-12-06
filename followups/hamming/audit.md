# Hamming symmetrizations

The [manuscript](main.pdf) treats the invariant average for redundancy at least three. The Blaschke product argument proves simplicity as well as location. No claim is made for the unsymmetrized code or for simplicity in other field sizes.

## Proof and calculation

Checked the simplex weight, vanishing last coefficient, relative scalar in the reciprocal split, degree and nonzero end coefficients. The exceptional binary redundancy-three polynomial factors directly. We checked both tail inequalities and their starting values at 62 and 39. Recomputing the five ceilings from the exact fractions gave 681, 379, 220, 673 and 284. The middle binary ceiling was corrected during preparation. The [exact run](../checks/verify_hamming_rh.txt) also checks the original code enumerators in four cases. The proof is uniform outside the five short sums and the one explicit factorization.

## References

1. The [journal text](https://doi.org/10.1016/j.disc.2007.12.022) confirms the bibliographic record, Theorems 4 and 5, the remaining field sizes and the binary redundancy-four calculation in (6.5) and Appendix B. The [preprint](https://arxiv.org/pdf/0704.3903) was checked separately for Proposition 4.4, (4.5), the discussion after Theorem 1.6 and Example 6.3(i). The paper distinguishes their numbering.
2. Checked title, author, year, volume, pages and the discussion following Theorem 4.1 in the [Kyoto proceedings](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1665-03.pdf).
3. Checked Duursma's [publication record](https://api.crossref.org/works/10.1016/S0166-218X(00)00344-9) and the definition as used by Chinen.
4. Checked the [archived program](https://github.com/long-mathematics/chinen-zeta-conjectures/blob/e1e09bd704b4df31d8a007b358d588b48287a9a4/research/further-conjectures/verify_hamming_rh.py) at the cited revision.
5. Checked [Duursma’s chapter](https://doi.org/10.1090/dimacs/056/09) and [Definition 4.1 in the author’s text](https://web.archive.org/web/20030512013241id_/http://www.math.uiuc.edu/~duursma/pub/dimacs.ps). The reciprocal roots have modulus $\sqrt q$ exactly when the zeros have modulus $1/\sqrt q$.
