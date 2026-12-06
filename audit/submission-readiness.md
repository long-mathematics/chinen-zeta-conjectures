# Pre-submission review of the three completed groups

Review date: December 5, 2026.
Starting revision:
[cd9cfb519728556616af08f4256be305510ad54b](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/cd9cfb519728556616af08f4256be305510ad54b).

**Outcome:** this focused internal mathematical review found no remaining
unproved hypothesis in the three completed groups. The corrections below
strengthen the written explanations and executable checks without changing
any theorem's scope. Preparing a unified submission manuscript remains
separate from this review. Both all-degree RH assertions at $q=3/2$ remain open.

## 1. Proof dependencies and original scope

| Completed group | Main dependencies checked | Outcome |
|---|---|---|
| Signed classical Types I, II, IV | Covariance and divisibility; residual-module dimension; beta/Cayley identities; Laurent decay; Euler boundary case; all residual shifts; ten initial cases | No missing all-degree lemma identified |
| Extremal invariants at $q=4/3$ | Differential transform; at most two exceptional zeros; coefficient-ratio bound; endpoint inequalities; analytic cutoff; exact finite certificate | Analytic tail and certified finite range cover every positive even degree |
| Chinen--Imamura family | General coefficient inversion; reciprocal-trace continuation; differential coefficient-sign identity; negative-center estimate; Descartes' rule; four affirmative cases | Both all-degree arguments and their stated strengthenings check out |

The original statements were checked against Chinen's 2005 Problem 3.3,
the 2017 arXiv Conjectures 3.7 and 4.5, and Chinen--Imamura's 2021
Conjectures 6.1--6.3. The quoted 2017 conjecture numbers refer to the arXiv
version. None of these original RH statements adds an unproved simplicity
or interlacing requirement to the conclusions in our manuscripts.

The completed arguments do not use the unresolved root-support or mixed
residue-sign hypotheses from the $q=3/2$ project.

## 2. Concrete loose ends closed

### Signed classical verifier and exposition

The old verifier printed the ten initial trace polynomials but did not assert
their agreement with the displayed table. Their explicit factorizations in
the manuscript were correct; this was a gap between the verifier's description
and what it enforced, rather than a gap in the mathematical proof.

The verifier now asserts:

- equality with every displayed initial trace polynomial;
- the complete reciprocal reconstruction $S(T)=T^hH(qT+1/T)$;
- squarefreeness of each trace polynomial;
- an exact Sturm count of all its roots in $(-11/4,11/4)$, including nonzero
  endpoint evaluations.

The rational interval lies strictly inside $(-2\sqrt q,2\sqrt q)$ for both
parameters $q=2,4$. The full updated verifier passed: ten initial cases,
thirty coefficient transforms, and seven complete contour/Euler identities.
Its output and hash are in
[submission-readiness-output.txt](submission-readiness-output.txt).

The three Type II residual identities were also independently checked
symbolically in the unbounded parameter $m$, starting with the finite
rising-factorial definition of $M$. Their discriminant signs and the
positive-coefficient translations of $Q_\nu$ give the claimed shift bounds
in all degrees. These checks were not finite sampling in $m$.

The manuscript now spells out the covariance characters and the dimension
argument for the residual anti-invariant module. Its theorem is unchanged.

### The $q=4/3$ argument

The rational Euler lemma now explicitly assumes a positive integer pole
exponent $s$. At either root $\xi$ of the positive quadratic $D$, the
transformed numerator equals

```math
-s\xi p(\xi)D'(\xi)\ne0.
```

This makes noncancellation and nonvanishing explicit, including the limiting
case where the shift equals the decay order. The adjacent-coefficient
argument now specifies that the backward ratio
$\ell/(a_0+\ell-1)$ increases with $\ell$. The author placeholder has been
replaced with Christopher D. Long.

The audit independently reconstructed the projective prefactor, checked
the identity $\lambda=\mathcal U-\mathcal VQ$ symbolically in $k,r,Q$,
matched all 48 entries of the printed positivity table, and reran the exact
rational tail inequalities. The theorem and cutoff are unchanged.

### The Chinen--Imamura argument

The alternative moment proof now states the ranges
$0\le j\le2m-2$ and $0\le r\le m-1$, and the convention $(-1)!!=1$.
Its coefficient/moment identity is explicitly restricted to $j\ge1$,
so it does not formally refer to an undefined $M_{-1}$.

The functional equation has an explicit citation. Descartes' rule is now
invoked before referring to the unique outer positive zero. The uniform
differential coefficient identity and negative-center argument were
independently derived, and the unchanged exact verifier passed a fresh run.

The attribution of Conjecture 6.2 was checked against
[Kaneko--Yamagishi, Proposition 2.2](https://doi.org/10.2206/kyushujm.76.441),
which explicitly attributes the normalized-weight identity to Duursma.
The manuscript does not claim a new general transform.

## 3. Essential finite verification

For $q=4/3$, the finite range is

```math
0\le k\le129,\qquad 0\le r\le5,\qquad (k,r)\ne(0,0).
```

This is exactly the 779 positive even degrees through 1558. The analytic
argument covers $k\ge130$, hence every even degree starting at 1560.
There is no gap between the two ranges.

The certificate's Arb sign-change logic was inspected, including skipped
undecided samples, conjugation, and exhaustion of the polynomial degree.
The 404,822 certified zeros are simple. Simplicity in the infinite tail
is not asserted.

The current $q=4/3$ verifier's SHA-256 agrees with the
[archived complete successful run](verification-output.txt). The unchanged
full finite range was not rerun during this follow-up; targeted exact
checks addressed the remaining audit questions. The Chinen--Imamura
verifier's hash also remains unchanged.

## 4. Remaining submission work

These are manuscript-preparation tasks, not missing mathematical hypotheses:

1. Replace the combined report's repository-audit framing with a unified
   research introduction, three main result groups, common notation and
   preliminaries, and one bibliography.
2. Preserve the exact scope: the near-one neighborhood depends on $m$ and
   excludes $q=1$; the $q=2$ classification is for $m\ge2$; the two positive
   off-circle zeros for $m\ge6$ do not classify all other zeros.
3. Identify the $q=4/3$ finite certificate as part of the proof in the abstract
   and reproducibility section, and cite a fixed code revision and its run
   record.
4. Retain the distinction between the earlier invariant-family Duursma paper
   and the new signed/nonclassical applications, as well as the attribution
   of the coefficient inversion.
5. Keep the two unresolved $q=3/2$ assertions in a short closing discussion.
   The growing collection of conditional results is not needed by the
   completed proofs.
6. Build and inspect the final consolidated TeX package after merging the
   common lemmas and updating all references.

The affected standalone PDFs and the existing combined research report were
rebuilt for this follow-up, with no unresolved references or text overflow.
The changed pages and combined bibliography were visually inspected.
The report is still a research report, not the newly consolidated submission.

The following would be optional new research, not prerequisites:
all-degree simplicity at $q=4/3$, a lower analytic cutoff, a wholly analytic
replacement of the finite certificate, a uniform near-one neighborhood
valid for every $m$, or a complete zero classification of the quadratic-power
family away from the proved cases.

This is an internal mathematical audit with exact algebra and interval
verification. It is not external peer review or proof-assistant formalization.
