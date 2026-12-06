# A further pass on the three higher small-parameter families

Research date: December 6, 2026 (America/New_York).

**C25, C26, and C27 remain partially solved.** This pass supplies an exact
obstruction to one proposed strengthening of the Mellin argument, together
with finite RH certificates. The obstruction concerns an intermediate
rational function; it is not a counterexample to any RH assertion.

## 1. What the new endpoint proof does and does not supply

The [negative `q=4/3` proof](negative-q43-rh.md) derives an endpoint-derivative
identity from the beta integral and antisymmetry. The integration-by-parts
identity itself applies more generally: if

```math
R(z)=(L+1)\int_0^1[t(1-t)]^m H(1-t,zt)\,dt,
```

where `H` is homogeneous of degree `N=L-2m`, and
`h_epsilon(t)=H(1-t,epsilon t)` is antisymmetric under `t -> 1-t`, then

```math
\frac{\varepsilon R'(\varepsilon)}{L+1}
=(L+2)\int_0^1t[t(1-t)]^m h_\varepsilon(t)\,dt.
```

If `h_epsilon(t)=(1-2t)K_epsilon(t(1-t))`, this equals

```math
-\frac{L+2}{2}\int_0^1(1-4u)u^mK_\varepsilon(u)\,dt,
\qquad u=t(1-t).
```

For even `ell=8,10,12`, the harmonic factor has precisely this
antisymmetry at both endpoints. However, the residual polynomial now has
2, 3, or 4 additional coefficients after its normalization, and its signs have
not been bounded uniformly. Even successful endpoint signs would not by
themselves imply RH: the existing bounds leave 4, 6, or 8 off-circle zeros.
For `ell=8`, for example, positive endpoint values after removing the
forced factor still permit a nonreal quartet or two real reciprocal pairs
of the same sign. No new all-degree endpoint inequalities are claimed here.

## 2. An exact obstruction to the initial residual shortcut

Use the notation of [small-parameter-rh-attempts.md](small-parameter-rh-attempts.md):

```math
q=\sec^2(\pi/\ell),\quad n=\ell+2\ell k+2r,\quad
m=2k+3-\ell,\quad s=\frac{\ell-4}{2},
```

```math
M(y)=(2y+2k)Q(y),\qquad \deg Q=2s=\ell-4.
```

The central factor and the remaining admissible Euler factors are applied
after the initial rational function

```math
Q\!\left(\frac{\mathcal E+r+1}{\ell}\right)s_r(x),
\qquad \mathcal E=x\frac d{dx}.
```

One possible shortcut would be to improve its initial nonreal-zero bound
from `4s` to the number of off-circle zeros supplied by the fixed factor
`E`. The following exact cases rule out that universal shortcut.

Take `r=0` and rescale the Cayley coordinate by
`x=cos(pi/ell)v`. Euler's operator is unchanged; after removing a nonzero
constant the starting function is

```math
\frac1{D_q(v)},\qquad D_q(v)=1-\frac{2v}{q}+\frac{v^2}{q}.
```

Define the actual intermediate numerator by

```math
N_{\ell,k}(v)=D_q(v)^{\ell-3}
 Q\!\left(\frac{v\,d/dv+1}{\ell}\right)\frac1{D_q(v)}.
```

| `ell` | `k` | Extremal degree `n` | Degree of `N` | Sturm variations at `-infinity` | At `+infinity` | Real zeros of `N` | Fixed-factor off-circle zeros |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3 | 56 | 8 | 4 | 4 | 0 | 4 |
| 10 | 4 | 90 | 12 | 6 | 6 | 0 | 6 |
| 12 | 5 | 132 | 16 | 8 | 8 | 0 | 8 |

These are exact quadratic-field computations. The verifier independently
constructs each extremal, checks the entire harmonic differential identity,
constructs `M` and `Q`, and checks `gcd(N,D_q)=1`. Its Sturm sequences end
in nonzero constants, so all numerator zeros are simple as well as nonreal.
Thus the initial `4s` bound is attained in each family. In these cases,
the improvement must occur during the later Euler operations. The examples
exclude a universal sharper initial bound; they do not exclude a separate
estimate valid only beyond a further degree threshold. The ordinary Euler
lemma, which only says that the nonreal-zero count does not increase,
supplies no strict decrease.

This pinpoints a limitation of the proposed proof route. All three
extremals in the table do satisfy RH, as included in the separate finite
certificates below; the later operations do remove the excess nonreal
zeros in these examples.

## 3. Separate finite evidence about RH

A fresh exact construction and validated sign-count certificate verifies
all residues and all `0<=k<=20` in the three families:

| Assertion | `ell` | Parameter `q` | Extremals certified | Zeta zeros certified | Maximum degree |
|---|---:|---|---:|---:|---:|
| C25 | 8 | `4-2sqrt(2)` | 168 | 22,344 | 342 |
| C26 | 10 | `2-2/sqrt(5)` | 210 | 37,170 | 428 |
| C27 | 12 | `8-4sqrt(3)` | 252 | 55,692 | 514 |
| Total | | | 630 | 115,206 | |

The weight and zeta coefficients are computed exactly in the indicated
real quadratic fields. The verifier checks the degree, functional equation,
normalization, and forced factor. After removing `qT^2-1`, a rigorous Arb
Fourier sign count supplies as many distinct circle zeros as the remaining
polynomial's degree. The count is exhaustive; it is not a floating-point
root-location estimate. These finite results do not imply an all-degree
statement and do not change the three inventory statuses.

## Reproduction

The standalone script is
[verify_higher_small_parameter_obstruction.py](verify_higher_small_parameter_obstruction.py).
To reproduce only the three exact obstruction certificates:

```sh
uv run --with python-flint==0.9.0 research/further-conjectures/verify_higher_small_parameter_obstruction.py --sturm-only
```

Omit `--sturm-only` to reproduce the full finite verification. The default
limit is `--maximum-k 20`. The successful full output is in
[logs/higher-small-parameter-obstruction.txt](logs/higher-small-parameter-obstruction.txt).
