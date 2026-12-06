# An exact obstruction to the weighted-Euler sufficient condition

**Status.** A rigorous finite certificate shows that the proposed
weighted-Euler interval hypothesis fails at base exponent
$m=200$. This is a counterexample to that sufficient hypothesis, not to
either Chinen RH assertion, and not to the auxiliary support or residue
conditions.

## 1. Exact definition of the polynomial

Let

$$
\lambda=(2-\sqrt3)^4,\qquad a=8m+2,
$$

and use the monic normalization of the octic residual

```math
F_m(t)=\frac{4^m}{(1-\lambda)^m}
 (m+1)_m\,{}_2F_1\left(-m,\frac{t+1}{4};-2m;1-\lambda\right).
```

The scalar normalization does not change any zeros of its weighted-Euler
transform. Define

$$
F(t)=\sum_j b_jt^{\underline j},
\qquad
\mathcal L_aF(y)=\sum_j b_j(a)_j y^j.
$$

Equivalently,

$$
\mathcal L_aF(y)
=\sum_{j=0}^{\deg F}\frac{\Delta^jF(0)}{j!}(a)_j y^j.
$$

For a fixed $m$, construct the monic residual by

$$
F_0(t)=1,\qquad F_{-1}(t)=0,
$$

$$
F_{j+1}(t)=(t+a_j)F_j(t)+\beta_jF_{j-1}(t),
$$

$$
a_j=4m+1+\frac7{\sqrt3}(m-j),\qquad
\beta_j=\frac{j(2m-j+1)}{12},
\quad 0\le j<m.
\tag{1}
$$

Thus all coefficients belong to $\mathbb Q(\sqrt3)$ and can be
constructed exactly.

To fix the recurrence's normalization, its intermediate polynomial is

$$
F_j(t)=\frac{4^j(2m)^{\underline j}}{(1-\lambda)^j}
 {}_2F_1\left(-j,\frac{t+1}{4};-2m;1-\lambda\right).
$$

In the monic Krawtchouk recurrence with $p=1/(1-\lambda)$ and $N=2m$,
the substitution of the spectral variable $-(t+1)/4$ gives diagonal
coefficient $`1+4[p(2m-j)+(1-p)j]`$ and coefficient of $F_{j-1}$
$-16p(1-p)j(2m-j+1)$. The exact identities

$$
4(2p-1)=\frac7{\sqrt3},\qquad -16p(1-p)=\frac1{12}
$$

give (1). The same recurrence can be checked directly by comparing the
coefficients in the finite hypergeometric sums above.

The identity

```math
\mathcal L_a[tF]
=y(1+y)(\mathcal L_aF)' +ay\,\mathcal L_aF
```

gives an independent recurrence for $P_j=\mathcal L_aF_j$:

$$
P_{-1}=0,\quad P_0=1,\qquad
P_{j+1}=y(1+y)P_j'+(ay+a_j)P_j+\beta_jP_{j-1}.
\tag{2}
$$

The certificate checks (2) against the finite-difference definition
exactly at $m=1,2,5$, then constructs $P_{200}$ using exact
$\mathbb Q(\sqrt3)$ arithmetic.

## 2. Certified nonreal roots

For $m=200$, $a=1602$, the polynomial $P_{200}$ has a nonreal conjugate
pair with approximate values

```math
\boxed{
-0.35151419528446766943554598358572518
\pm
0.00107920271451873141646806684442932\,i.}
\tag{3}
```

The actual certificate uses isolating complex balls, not the displayed
decimal approximations. Both imaginary intervals exclude zero. In
particular, it verifies the much coarser strict bounds

```math
-0.352<\mathrm{Re}\,z<-0.351,\qquad
0.001079<|\mathrm{Im}\,z|<0.001080.
```

The other 198 roots are separately certified as real by 198 disjoint
real intervals in $(-1,0)$ on which the polynomial has opposite strict
endpoint signs. Together with the isolated conjugate pair and the exact
degree 200, this accounts for every root.

Consequently the assertion

```math
\text{“all zeros of }\mathcal L_{8m+2}F_m
\text{ lie in }[-1,0]\text{ for every }m\text{”}
```

is false. Any valid general theorem using that assertion as a sufficient
hypothesis therefore cannot be applied to these residuals in all degrees.
The conclusion concerns the hypothesis; it does not invalidate a
conditional preservation theorem.

## 3. Reproduction and an actual-family control

The standalone verifier is
[verify_q32_weighted_euler_obstruction.py](verify_q32_weighted_euler_obstruction.py). It uses Python and
**python-flint==0.9.0**. It stores the exact coefficients as two rational
polynomials, converts them to certified Arb balls, and isolates all
complex roots. The JSON record includes the SHA-256 hash of the exact
coefficient lists and the script.

From the repository root:

    uv run --with python-flint==0.9.0 \
      python q-3-2/verify_q32_weighted_euler_obstruction.py \
      --control-centers audit/weighted-euler-control-centers.json \
      --json audit/weighted-euler-obstruction.json

The [dyadic candidate file](../audit/weighted-euler-control-centers.json)
speeds up the actual-family control. It is treated as untrusted data:
every support bound, endpoint sign, and residue sign is rechecked. Omitting
`--control-centers` generates fresh candidates by complex root isolation.

By default the same script also checks the corresponding actual auxiliary
pair

$$
\mathcal A=\mathrm{Trace}(A^{200}),\qquad
\mathcal H=\mathrm{Trace}(A^{197}G^4),
$$

with the normalization in the [conditional-closure note](uniform-closure.md). This is the
actual index $k=67$, $\nu=\epsilon=0$. The completed finite control certifies
all 600 roots of $\mathcal A$ using disjoint real sign-change intervals
strictly inside

$$
(-\sqrt6,\rho_+),\qquad \rho_+=(3+\sqrt3)/2,
$$

and evaluates

$$
-K_0(\alpha)\frac{\mathcal H(\alpha)}{\mathcal A'(\alpha)}
$$

by real interval arithmetic at each root. The [JSON record](../audit/weighted-euler-obstruction.json)
certifies all 600 strict positive signs. Thus both original hypotheses hold
at this particular index even though the weighted Euler certificate fails.
This finite control is logically
separate from the weighted-Euler counterexample and is not an
all-degree support or residue proof.

The centers are exact dyadic numbers with denominator $2^{600}$, and each
interval has half-width $2^{-500}$. The interval evaluations use 5200-bit
coefficient precision. For the derivative and residue numerator, a
degree-seven Taylor polynomial is supplemented by the rigorous remainder
bound

```math
\delta^8\sum_j\left|[x^j]\frac{f^{(8)}(x)}{8!}\right|
 (|c|+\delta)^j,
\qquad |x-c|\le\delta.
```

This controls interval overestimation near the roots. The opposite endpoint
signs and degree exhaustion establish the roots; the numerical candidate
finder is not used as their proof.

## 4. Why a stepwise continuant proof also fails

The intermediate weighted-Euler polynomials need not be real-rooted.
For the recurrence (2), the quadratic discriminant is exactly

$$
\mathrm{disc}(P_2)
=-\frac43(4m+1)(10m^2-351m-58).
$$

It is negative for every integer $m\ge36$. Thus even though some final
blocks have only real roots, a proof cannot require every intermediate
$P_j$ to be real-rooted.

The exact fixed-degree failure in (3) is stronger: it rules out the final
weighted-Euler interval condition itself, not only that induction.
