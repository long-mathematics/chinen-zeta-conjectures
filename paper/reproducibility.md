# Reproducing the three completed result groups

This document accompanies the unified submission manuscript. The complete
mathematical proofs are in the paper. The verification programs have different
roles: the signed-classical and Chinen--Imamura programs check algebra in
analytic proofs; the $q=4/3$ program supplies an essential finite part of its
all-degree theorem.

## Frozen code and recorded environment

Use the immutable repository revision
[02093e01bb1bbfb68b1f0000acf1f21cfe081136](https://github.com/long-mathematics/chinen-zeta-conjectures/tree/02093e01bb1bbfb68b1f0000acf1f21cfe081136).
The recorded runs used:

| Component | Version |
|---|---|
| Python | 3.12.16 |
| SymPy, for the signed and parameter-family checks | 1.14.0 |
| python-flint, for exact rational and Arb arithmetic | 0.9.0 |

The machine-readable [verification manifest](verification-manifest.json)
records SHA-256 hashes for the three verifiers, their proof-source snapshots,
and the two archived run records. Its hashes refer to the frozen code revision,
not to a moving branch.

The commands below use uv to select the recorded Python and package versions.
Run ordinary Python: all three programs reject optimized mode because their
assertions are required. The programs have no random inputs.

## Commands

Obtain a fresh checkout of the fixed revision:

    git clone https://github.com/long-mathematics/chinen-zeta-conjectures.git
    cd chinen-zeta-conjectures
    git checkout --detach 02093e01bb1bbfb68b1f0000acf1f21cfe081136

Run the three components from the repository root:

    uv run --python 3.12.16 --with sympy==1.14.0 python signed-classical/verify.py
    uv run --python 3.12.16 --with python-flint==0.9.0 python q-4-3/verify.py
    uv run --python 3.12.16 --with sympy==1.14.0 python chinen-imamura/verify.py

The default $q=4/3$ run uses maximum $k=129$. A short development run with a
smaller maximum does not supply the finite part of the all-degree proof.

## Expected checks and records

| Program | Checks performed | Archived record |
|---|---|---|
| Signed classical | Ten exact initial trace identities, full reciprocal reconstructions, squarefreeness and Sturm interval counts; thirty coefficient transforms; seven complete contour/Euler identities | [Follow-up complete output](https://github.com/long-mathematics/chinen-zeta-conjectures/blob/02093e01bb1bbfb68b1f0000acf1f21cfe081136/audit/submission-readiness-output.txt) |
| $q=4/3$ | Eighteen exact differential/coefficient-transform checks; exact polynomial and rational tail inequalities; all 779 initial extremal enumerators | [Original complete output](https://github.com/long-mathematics/chinen-zeta-conjectures/blob/02093e01bb1bbfb68b1f0000acf1f21cfe081136/audit/verification-output.txt) |
| Chinen--Imamura | General coefficient inversion in 39 non-invariant examples; checks with symbolic $q$ for $m=2,\ldots,9$; differential coefficient identity for $m=4,\ldots,20$; the four affirmative $q=2$ cases; exact uniform negative-center bounds | [Original complete output](https://github.com/long-mathematics/chinen-zeta-conjectures/blob/02093e01bb1bbfb68b1f0000acf1f21cfe081136/audit/verification-output.txt) |

The signed verifier was strengthened after the original run: the original
transcript printed the ten initial traces, whereas the frozen version asserts
their identities and certifies their intervals. Its full successful updated
run is in the follow-up record. The $q=4/3$ and Chinen--Imamura verifier hashes
are unchanged between the original and follow-up records.

The $q=4/3$ default run ends with:

    PASS: 779 polynomials; 404822 simple critical-circle zeros; maximum degree 1558.
    The finite remainder required by the all-degree proof is covered.

The Chinen--Imamura run ends with:

    All exact checks passed.

The signed run has ten initial-case success lines, thirty transform success
lines, and seven complete contour/Euler identity success lines; its process
must exit successfully.

## Why the $q=4/3$ finite certificate is a proof

### Exact construction

For

```math
n=12k+2r,\qquad d=2k+2,\qquad 0\le r\le5,
```

the extremal enumerator and its zeta polynomial are constructed over the
rational numbers. The program verifies the vanished initial weights,
positivity of the first surviving coefficient, the zeta degree and constant
coefficient, and every coefficient of the reciprocal functional equation.
For degrees at most 60, a separate triangular solution of the defining zeta
identity checks the full polynomial independently.

### Validated signs and degree exhaustion

Let the zeta polynomial have degree $2g$ and set

```math
F(\theta)=
\frac{e^{-ig\theta}}{P(0)}
P\!\left(\frac{e^{i\theta}}{\sqrt q}\right),
\qquad 0\le\theta\le\pi.
```

The exact reciprocal functional equation makes $F$ real. The program uses
Arb complex-ball arithmetic to evaluate its finite Fourier expansion on a
uniform grid. The number of grid points is a power of two strictly greater
than $12g$, and the precision is $150+2g$ bits.

Only a real interval strictly above or strictly below zero receives a sign.
An enclosure containing zero is left undecided and skipped. A sign change
between consecutive retained samples proves a zero in the open interval
between those two sample points. The resulting intervals are disjoint.
Consequently $g$ sign changes prove $g$ distinct zeros in the open upper
semicircle. Real coefficients give $g$ distinct conjugate zeros in the open
lower semicircle. These $2g$ distinct zeros exhaust the degree, proving that
all roots lie on the critical circle and are simple.

Skipping undecided samples does not weaken this implication: each accepted
interval still has two strictly signed endpoints. The program asserts that
exactly $g$ sign changes were found. If the precision or grid did not suffice,
the assertion would fail instead of accepting an approximate root location.
The degree-zero zeta polynomial at enumerator degree two is checked directly.

### Complete finite coverage

The finite certificate covers

```math
0\le k\le129,\qquad 0\le r\le5,\qquad (k,r)\ne(0,0).
```

These are exactly the 779 positive even degrees from 2 through 1558. For
$k=0$ there are five enumerators and twenty zeta zeros. For each $k\ge1$ the
six residue classes contribute $48k+18$ zeros. Thus the total is

```math
20+\sum_{k=1}^{129}(48k+18)=404822.
```

The largest zeta degree is 1040. The analytic part of the paper applies for
$k\ge130$, starting at degree 1560, in all six residue classes. The two ranges
meet without any missing positive even degree.

Simplicity is established by this certificate only in the finite range.
The analytic tail proves the circle property without a simplicity claim.

## Verification status and logical scope

The current hashes were compared with the archived successful runs. During
the pre-submission review, the complete strengthened signed verifier and the
unchanged Chinen--Imamura verifier passed. The unchanged full $q=4/3$ finite
range was not repeated: its certificate logic was reviewed, its archived
hash was confirmed, and the exact tail inequalities and uniform algebraic
identities received targeted checks.

The signed and Chinen--Imamura all-degree conclusions follow from the
mathematical arguments in the paper. Their finite algebra checks are not
substitutes for those arguments. The $q=4/3$ conclusion combines its analytic
tail with the complete finite certificate described above.

None of these three proofs uses the unproved auxiliary root-support or
mixed residue-sign hypotheses from the separate $q=3/2$ project. That
project's numerical evidence and failed weighted Euler sufficient condition
do not enter the completed results.

## Standalone submission source

The submission source archive contains one file, main.tex, with the complete
manuscript and bibliography embedded in it. It has no external document
inputs, figures, bibliography database, or executable verification code.
The compiled PDF is provided separately.

After extracting the source archive into a fresh directory, the source can
be compiled with:

    tectonic main.tex

The standard packages used by the manuscript are listed in its preamble.
Executable verification code and run records remain available at the fixed
repository links above.
