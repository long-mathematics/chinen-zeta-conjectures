# Exact RH intervals for the fifth and sixth quadratic powers

Research date: December 5, 2026 (America/New_York).

Chinen and Imamura, *On the Riemann hypothesis for self-dual weight
enumerators of genera three and four*, SUT Journal of Mathematics 57
(2021), 55–75, report two additional numerical expectations outside
Conjectures 6.1–6.3: the RH parameter intervals for
`W_(5,q)=(x^2+(q-1)y^2)^5` (p. 72) and `W_(6,q)` (p. 74).
This note gives their exact algebraic endpoints and a finite exact proof.

Throughout `q>0` and `q!=1`. The formulas extend continuously to `q=1`,
but the original zeta definition excludes that value.

## 1. Complete classifications

Define

```math
 D_5(q)=224q^6-51q^5+3132q^4-3940q^3
       +2400q^2-864q+128,
```

```math
 E_5(q)=-400q^5+929q^4-472q^3+640q^2-320q+64.
```

Let `alpha_5` be the larger of the two positive roots of `D_5`, and let
`beta_5` be the unique positive root of `E_5`. Then

```math
 W_{5,q}\text{ satisfies RH}
 \quad\Longleftrightarrow\quad
 q\in[\alpha_5,\beta_5]\setminus\{1\}. \tag{1}
```

The endpoint values are

```math
 \alpha_5=0.4929401803478209\ldots,
 \qquad \beta_5=2.0436412833281206\ldots.
```

Next define

```math
\begin{aligned}
D_6(q)={}&11861136q^{14}+23058420q^{13}+71350153q^{12}
 +175248696q^{11}+458188256q^{10}\\[0pt]
&-2175698752q^9+3500665920q^8-3524685312q^7
 +2559083520q^6\\[0pt]
&-1396039680q^5+571662336q^4-170917888q^3
 +35192832q^2-4456448q+262144,
\end{aligned}
```

```math
 E_6(q)=3721q^6-5232q^5-780q^4-5120q^3
       +3840q^2-1536q+256.
```

Let `alpha_6` be the larger of the two positive roots of `D_6`, and let
`beta_6` be the larger of the two positive roots of `E_6`. Then

```math
 W_{6,q}\text{ satisfies RH}
 \quad\Longleftrightarrow\quad
 q\in[\alpha_6,\beta_6]\setminus\{1\}. \tag{2}
```

Here

```math
 \alpha_6=0.5157671115341760\ldots,
 \qquad \beta_6=1.8045093790219593\ldots.
```

The endpoints are included. At a lower endpoint two real trace roots
coalesce in the interior; at an upper endpoint a trace root reaches an
endpoint of the permitted interval.

## 2. Exact proof by real-root counting

The reciprocal trace reduction, also used in the original paper, says
that RH holds precisely when every root of the following degree `m-1`
polynomial lies in `[-2 sqrt(q),2 sqrt(q)]`:

```math
\begin{aligned}
F_5(X,q)={}&7X^4+7(q-2)X^3+3(6-13q)X^2\\[0pt]
 &-(18q^2-48q+16)X+27q^2-28q+8,
\end{aligned}
```

```math
\begin{aligned}
F_6(X,q)={}&21X^5+21(q-2)X^4-7(20q-8)X^3\\[0pt]
 &-7(11q^2-28q+8)X^2
 +(187q^2-164q+40)X\\[0pt]
 &+33q^3-110q^2+72q-16.
\end{aligned}
```

The companion verifier independently reconstructs the original zeta
polynomial from the coefficients of `W_(m,q)` and checks these trace
formulas over the rational function field in `q`.
The exact convention for the displayed `F_m` is the reflected trace:

```math
 P_{5,q}(T)=\frac{T^4}{63}F_5(-qT-T^{-1},q),\qquad
 P_{6,q}(T)=-\frac{T^5}{231}F_6(-qT-T^{-1},q).
```

This sign convention matters when comparing coefficients. Reflection does
not change the condition that every trace root belongs to the symmetric
interval `[-2 sqrt(q),2 sqrt(q)]`.

The number of roots in the interval can change only when the discriminant
or the endpoint resultant vanishes. Direct exact calculation gives

```math
 \mathrm{disc}_X\,F_5
 =1701(21q^3+72q^2-60q+16)D_5(q),
```

```math
 \mathrm{disc}_X\,F_6=4108797D_6(q),
 \qquad
 \mathrm{Res}_X(F_m,X^2-4q)=E_m(q).
```

All positive zeros of these discriminants and resultants are simple and
mutually disjoint within each family. Exact Sturm isolation gives the
following complete ordered lists. Each interval has rational endpoints
and contains exactly one root; there are no other positive roots.

| Family | Source of critical value | Rational isolating interval |
|---|---|---|
| `m=5` | `D_5`, smaller root | `(0.3289,0.3290)` |
| `m=5` | `D_5`, larger root `alpha_5` | `(0.4929,0.4930)` |
| `m=5` | `E_5`, root `beta_5` | `(2.0436,2.0437)` |
| `m=6` | `E_6`, smaller root | `(0.2832,0.2833)` |
| `m=6` | `D_6`, smaller root | `(0.3272,0.3273)` |
| `m=6` | `D_6`, larger root `alpha_6` | `(0.5157,0.5158)` |
| `m=6` | `E_6`, larger root `beta_6` | `(1.8045,1.8046)` |

The cubic factor in `disc F_5` has no positive root. In increasing order
of the parameter cells, exact Sturm counts at the following rational-square
sample points give:

| Family | Sample `q` | All real roots | Roots in `[-2 sqrt(q),2 sqrt(q)]` |
|---|---|---:|---:|
| `m=5` | `1/4` | 0 | 0 |
| `m=5` | `9/25` | 2 | 2 |
| `m=5` | `9/16` | 4 | 4 |
| `m=5` | `9/4` | 4 | 3 |
| `m=6` | `1/4` | 1 | 0 |
| `m=6` | `121/400` | 1 | 1 |
| `m=6` | `9/25` | 3 | 3 |
| `m=6` | `9/16` | 5 | 5 |
| `m=6` | `9/4` | 5 | 4 |

Roots depend continuously on the coefficients. On each open cell none can
collide or pass through an interval endpoint, so these counts hold
throughout the cell. The admissible open cell in each family is precisely
`(alpha_m,beta_m)`.

Its endpoints are admissible by continuity of the full multiset of roots.
No other critical value is an isolated admissible point. At a simple
discriminant zero there is exactly one double root; all remaining roots
are simple, and any nonreal simple root persists off the real line. At
the smaller discriminant zero the adjacent counts leave such a nonreal
pair in both families. At the smaller endpoint zero for `m=6`, the
discriminant is nonzero and four roots are nonreal, so that point is
also inadmissible. This proves (1) and (2), including every boundary.

The finite Sturm computations are part of the proof, not numerical
evidence. They use rational arithmetic, isolate all parameter events,
and cover the entire half-line `q>0`.

## Source

K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual weight
enumerators of genera three and four*, SUT J. Math. **57** (2021), 55–75,
pp. 72 and 74. Primary PDF:
<https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf>.

The all-`m` shrinking-range observation is a separate statement and is
not established by these two finite-degree classifications.
