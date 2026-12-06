# Exact fixed-parameter cutoffs for quadratic powers

Research date: December 5, 2026 (America/New_York).

December 6 followup: [the Catalan endpoint theorem](quadratic-power-upper-envelope.md)
now gives an exact strictly decreasing algebraic upper bound for the RH
parameters above one in every degree. It strengthens the necessary
endpoint analysis below without asserting that this condition suffices
for RH in all degrees.

This note treats the numerical observations on p. 73 of Chinen and Imamura,
*On the Riemann hypothesis for self-dual weight enumerators of genera three
and four*, SUT J. Math. **57** (2021), 55–75,
[publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf),
[DOI](https://doi.org/10.55937/sut/1622825731).
These observations concern powers of a quadratic polynomial. In particular,
the parameter `q=3/2` below does **not** refer to either of the excluded
divisible-by-three extremal RH conjectures.

Put

```math
 W_{m,q}(x,y)=(x^2+(q-1)y^2)^m,\qquad m\ge1,
```

and let `P_(m,q)` be its zeta polynomial, with `P_(1,q)=1`. For `m>=2`,
its first weight is two and its degree is `2m-2`. The functional equation is

```math
 P_{m,q}(T)=q^{m-1}T^{2m-2}P_{m,q}(1/(qT)),
 \qquad P_{m,q}(0)=\frac1{2m-1}. \tag{1}
```

## 1. A recurrence valid in every degree

**Theorem 1.** For every integer `m>=2` and real `q>0`, `q!=1`,

```math
\begin{aligned}
 (2m-1)(1-2T+qT^2)P_{m,q}(T)
 ={}&2m(q-1)T^2P_{m-1,q}(T)\\[0pt]
 &+1-qT-q^mT^{2m-1}+q^mT^{2m}.
\end{aligned} \tag{2}
```

### Proof

Write `a=q-1` and `G=x^2+ay^2`. The differential operator

```math
 \Delta_a=\partial_x^2+a^{-1}\partial_y^2
```

satisfies `Delta_a G^m=4m^2 G^(m-1)`. The zeta identity is

```math
 [T^{2m-2}]\frac{P_{m,q}(T)(xT+y(1-T))^{2m}}
 {(1-T)(1-qT)}=\frac{G^m-x^{2m}}a. \tag{3}
```

Apply `Delta_a/(2m(2m-1))`. Its action on the power of the linear form
introduces the multiplier

```math
 T^2+a^{-1}(1-T)^2=a^{-1}(1-2T+qT^2).
```

On the right, separate the result into

```math
 \frac{2m}{2m-1}\frac{G^{m-1}-x^{2m-2}}a
 +\frac{x^{2m-2}}{a(2m-1)}.
```

The first term is represented in coefficient index `2m-2` by
`(2m/(2m-1))T^2 P_(m-1,q)`. For the second use the exact identity

```math
 [T^L]\frac{(xT+y(1-T))^L}{1-T}=x^L.
```

The coefficient map is triangular and invertible on polynomials of degree
at most `L=2m-2`. Consequently, for

```math
 H(T)=(2m-1)(1-2T+qT^2)P_{m,q}(T)
       -2m(q-1)T^2P_{m-1,q}(T),
```

we have `H(T)=1-qT mod T^(2m-1)`. Both summands of `H` obey the
functional equation of formal degree `2m`; in particular the second
summand has zero coefficients at both ends of that formal range. The
remaining two coefficients are therefore `-q^m` and `q^m`. This proves
(2). The same identity extends to `q=1` by polynomial continuation of the
zeta coefficients, although the original zeta definition excludes that
parameter. QED.

## 2. A permanent obstruction after one negative endpoint value

For `q>1` set `c=q^(-1/2)` and

```math
 Y_m=(2m-1)P_{m,q}(c).
```

Substituting `T=c` into (2) and dividing by `2(1-c)` gives

```math
 Y_1=1,\qquad
 Y_m=\frac{m(1+c)}{2m-3}Y_{m-1}-\sqrt q. \tag{4}
```

**Corollary 2.** If `Y_M<0` for some integer `M>=2`, then `W_(m,q)`
fails RH for every `m>=M`. Each of these zeta polynomials has at least one
positive real reciprocal pair off the critical circle.

Indeed, the multiplier of `Y_(m-1)` in (4) is positive, so strict
negativity persists. Since `P_(m,q)(0)>0>P_(m,q)(c)`, the intermediate
value theorem supplies a zero in `(0,c)`. Equation (1) supplies a second
zero in `(c,infinity)`. We do not assert here that these are the only
exceptional zeros or that they are simple.

**Corollary 3.** For every fixed real `q>1`, `W_(m,q)` fails RH for all
sufficiently large integers `m`.

To prove this, choose `rho` with `(1+c)/2<rho<1`. For all sufficiently
large `m`, the multiplier in (4) is at most `rho`. If no negative value
has occurred, iterating the inequality
`Y_m<=rho Y_(m-1)-sqrt(q)` forces a negative value after finitely many
steps. Corollary 2 then applies. This is a proof of eventual failure for
each fixed parameter above one; it does not claim that the admissible
parameter sets are nested intervals for every `m`.

## 3. Exact finite certificates for the reported cutoffs

The recurrence reduces each of the `q>1` observations on p. 73 to a finite
certificate. The exact classifications are:

| Parameter `q` | RH holds exactly for |
|---|---|
| `2` | `2<=m<=5` |
| `3/2` | `2<=m<=8` |
| `11/10` | `2<=m<=36` |
| `21/20` | **`2<=m<=70`**, correcting the published numerical value 71 |

The first row was proved in the earlier repository manuscript. The
remaining rows are checked by the accompanying exact-arithmetic verifier:
all roots in the indicated finite affirmative ranges, followed by a
strictly negative endpoint value at `m=6,9,37,71`, respectively. The
unbounded negative tails then follow from Corollary 2.

For clarity, the verifier uses a rational trace polynomial rather than
approximating roots on a complex circle. Define

```math
 P_{m,q}(T)=T^{m-1}F_{m,q}(qT+T^{-1}). \tag{5}
```

For rational `q>0`, `F_(m,q)` has rational coefficients and degree
`m-1`. Its roots all belong to `[-2sqrt(q),2sqrt(q)]` if and only if
`P_(m,q)` satisfies RH. Put

```math
 C_0(X)=2,\quad C_1(X)=X,\quad
 C_j(X)=XC_{j-1}(X)-qC_{j-2}(X).
```

Then (2) becomes the efficient exact recurrence

```math
 (2m-1)(X-2)F_{m,q}(X)
 =2m(q-1)F_{m-1,q}(X)+C_m(X)-qC_{m-1}(X),
 \quad F_{1,q}=1. \tag{6}
```

Exact division by `X-2` is part of the certificate. Root counts use Sturm
sequences, including exact signs at the two algebraic endpoints. The
finite checks support precisely the stated finite affirmative ranges;
the recurrence proves the infinite tails.

**Verification status:** the verifier passed all four complete finite
certificates. Its trace polynomials were independently compared with the
normalized-weight definition in small degrees, every endpoint value was
checked against (4), and its primitive integer Sturm chains were checked
against ordinary rational remainder chains. The proof of (2) and its
infinite-tail consequences received a separate mathematical audit.

### A counterexample to the reported value 71

The final paper explicitly reports `2<=m<=71` at `q=21/20`. At `m=71`,
however, exact rational interval arithmetic in (4) gives

```math
 -\frac{823}{1000}<Y_{71}<-\frac{822}{1000}<0. \tag{7}
```

This certificate can be reproduced without constructing a degree-140 zeta
polynomial. Enclose `sqrt(21/20)` between consecutive rationals with
denominator `10^40` by integer square root; verify the enclosure by
squaring; then propagate (4) for seventy steps with outward rational
interval operations. The result is already enclosed in

```math
 -\frac{822370}{10^6}<Y_{71}<-\frac{822369}{10^6}.
```

For comparison, the preceding value satisfies
`200466/10^6<Y_70<200467/10^6`. All these are exact inequalities;
the decimal values are not inputs to the certificate. Thus the polynomial

```math
 W_{71,21/20}(x,y)=\left(x^2+\frac{y^2}{20}\right)^{71}
```

is an explicit counterexample to that numerical table entry. Exact Sturm
counts certify all affirmative degrees through 70, and (4) excludes every
later degree, so the corrected cutoff is completely classified.

## 4. Complete cutoffs below one

The `q=1/2` row in the source also contains an error: it includes `m=2`,
where the zeta polynomial is explicitly

```math
 P_{2,1/2}(T)=\frac{(T+1)(T+2)}6. \tag{8}
```

The zeros have moduli 1 and 2, whereas the critical radius is `sqrt(2)`.
This disproves that row as stated. The cases `m=3,4,5` do satisfy RH and
`m=6` fails, by the previously known low-degree criteria and the exact
intervals proved in `quadratic-power-intervals.md`.

The companion proof [quadratic-power-small-q.md](quadratic-power-small-q.md)
now excludes every later return and proves both below-one classifications:

| Parameter `q` | RH holds exactly for `m>=2` |
|---|---|
| `1/2` | **`3<=m<=5`** |
| `4/5` | `2<=m<=29` |

That argument uses the generating function of the trace polynomials and a
logarithmic-derivative obstruction to real-rootedness. Ten rational points
give 514 exact Gaussian-integer certificates for the finite negative
ranges; analytic bounds prove all larger degrees. For parameters below
one the trace roots can become nonreal without a negative critical-point
value, which is why the additional argument is needed.

## 5. Uniform concentration of the RH parameters at one

There is a further distinction concerning the qualitative statement that
the parameter range “becomes smaller.” If this is interpreted as universal
set inclusion of successive RH ranges, it is false: `q=1/2` is absent for
`m=2` and present for `m=3`. Statements about the widths of intervals or
eventual behavior have different quantifiers. The following is a precise
asymptotic theorem.

**Theorem 4.** For every `delta>0`, there is an integer `M_delta` such that
for every `m>=M_delta` and every `q>0`, `q!=1`,

```math
 W_{m,q}\text{ satisfies RH}\quad\Longrightarrow\quad |q-1|<\delta.
 \tag{9}
```

### Proof

It suffices to consider `0<delta<1`. Theorem 2 of
`quadratic-power-small-q.md` proves uniform failure for `0<q<=1-delta`.
For the upper side, put `Q_*=4+2sqrt(3)`. Equation (4) gives

```math
 Y_2=2+\frac2{\sqrt q}-\sqrt q\le0\quad(q\ge Q_*).
```

Thus `Y_3<0` throughout `q>=Q_*`, and every `m>=3` fails by Corollary 2.
On the remaining compact interval `[1+delta,Q_*]`, Corollary 3 supplies,
at each parameter `q_0`, an index `m_0` with `Y_(m_0)(q_0)<0`.
Continuity gives an open neighborhood on which the same strict inequality
holds. A finite subcover and the maximum of its finitely many indices
provide a uniform cutoff, because negativity persists by (4). Combining
the lower, compact upper, and large-parameter ranges proves (9). QED.

The earlier fixed-`m` near-one theorem ensures that each degree has a
punctured neighborhood of one with RH. Hence (9) describes genuine
concentration of nonempty admissible sets. It does not assert nestedness,
monotonicity of widths, or that each finite-degree set is a single interval.

These are proof notes with internal mathematical and computational audits,
not a claim of external peer review or established publication priority.
