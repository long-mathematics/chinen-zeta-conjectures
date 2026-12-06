# Complete negative resolution of Chinen C17, C18 and C19

Prepared December 6, 2026. Read `chinen_c17_c19.md` for the complete
mathematical statement, proof, references, scope, and provenance.
The [integration record](integration.md) identifies the imported source and
the checks performed when adding this package to the repository.

There is no normalized RH formal weight enumerator in any of the three
required negative-sign modules. Arbitrary complex coefficients, all degrees,
and all first weights are covered; no extremality assumption is imposed.

## Proof coverage

| Case | Complete argument |
|---|---|
| C17, $`q=4+2\sqrt{2}`$ | First-weight-two reduction and an all-degree odd-moment contradiction |
| C19, $`q=8+4\sqrt{3}`$ | The same analytic contradiction in every admissible degree |
| C18, $`q=2+2/\sqrt{5}`$, first weight two, $`n\ge100`$ | Logarithmic root-circle inequality and a Cauchy estimate contradict the forced primitive root |
| C18, first weight two, $`n=10,12,\ldots,98`$ | Exact finite certificates cover every homogeneous negative space |
| C18, higher first weight | Invariant Laplacian descent reaches a first-weight-two case |

## Reproduce the essential certificates

Python 3's standard library is sufficient. From this directory run:

```bash
python verify_c18_finite.py
python verify_c18_tail.py
```

The finite verifier reads the adjacent exact JSON data. An alternative data
path can be supplied as its single argument. It enforces the complete list
of 45 even degrees, verifies 125 exact field identities, proves positivity
of all 125 multipliers with rational intervals, and independently checks
each harmonic basis vector's constant coefficient.

The tail verifier proves the logarithmic inequality on the whole required
circle by isolating a cubic's roots and rigorously bounding its possible
minima. It then proves every constant needed for the infinite tail.

Both verifiers use rational arithmetic and explicit validation checks that
remain active with `python -O`. Floating-point values printed in their logs
are explanatory approximations only. Neither verifier uses an optimizer,
numerical root finder, symbolic algebra package, or stored success flag.

The successful independent runs are recorded in `verification_finite.txt`
and `verification_tail.txt`. The exact supports are listed in
`certificate_supports.md`; `manifest.json` hashes the final packaged files.

The earlier analytic exclusions through degrees 40, 50, and 60 are not
required as premises: the complete C18 finite prefix is verified directly.

This is a completed internally audited argument with a computer-assisted
component for C18. It has not undergone external mathematical review, and
the package makes no claim of publication priority.
