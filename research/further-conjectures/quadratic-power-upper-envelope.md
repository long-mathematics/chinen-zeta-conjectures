# Strictly decreasing endpoint bounds for quadratic powers

Research date: December 6, 2026 (America/New_York).

**Status: a new necessary-bound theorem; C39 remains partially solved.**
For every degree, the positive-endpoint obstruction defines an explicit
interval above $q=1$. These intervals are strictly nested and converge to
$1$. This note does **not** prove that the endpoint condition suffices for
RH, that the complete RH parameter set is an interval, or that its width
decreases with the degree.

Let

```math
 W_{m,q}=(x^2+(q-1)y^2)^m,\qquad m\ge2,\quad q>1,
```

and let $`P_{m,q}`$ be its zeta polynomial. The recurrence established in
[quadratic-power-thresholds.md](quadratic-power-thresholds.md) gives

```math
 Y_1=1,\qquad
 Y_m=\frac{m(1+c)}{2m-3}Y_{m-1}-\frac1c,
 \qquad c=q^{-1/2},
 \qquad Y_m=(2m-1)P_{m,q}(c). \tag{1}
```

The two excluded divisible-by-three RH conjectures at $q=3/2$ are
unrelated to this quadratic-power family.

## 1. Exact bounds in every degree

Write

```math
 C_j=\frac1{j+1}\binom{2j}{j},\qquad
 H_m(t)=2t\sum_{j=0}^{m-1}C_jt^j.
```

**Theorem.** For every integer $`m\ge2`$, $`H_m(t)=1`$ has a unique root
$`t_m\in(1/4,1/2)`$. Put

```math
 \eta_m=\frac1{2t_m}-1,\qquad \beta_m=\eta_m^{-2}.
```

Then the following statements hold.

1. For every $`q>1`$,

   ```math
   P_{m,q}(q^{-1/2})\ge0
   \quad\Longleftrightarrow\quad 1<q\le\beta_m. \tag{2}
   ```

2. RH implies $`1<q\le\beta_m`$. If $`q>\beta_m`$, the zeta polynomial
   has a positive real reciprocal pair strictly off its critical circle.
3. The bounds strictly decrease:

   ```math
   \beta_{m+1}<\beta_m,\qquad
   \lim_{m\to\infty}\beta_m=1. \tag{3}
   ```

   In particular $`\beta_2=4+2\sqrt3`$.

Thus $`(1,\beta_m]`$ is exactly the set above one permitted by the
positive-endpoint test. It is a proved upper bound on the RH set, not
an asserted formula for the RH set itself.

### Proof of the Catalan formula

Set $`Z_m(c)=cY_m(c)`$, so (1) becomes the polynomial recurrence

```math
 Z_1(c)=c,\qquad
 Z_m(c)=\frac{m(1+c)}{2m-3}Z_{m-1}(c)-1. \tag{4}
```

Define the positive factor

```math
 A_m(c)=\frac{m!(1+c)^{m-1}}{(2m-3)!!},\qquad A_1=1,
```

with $(-1)!!=1$. Dividing (4) by $`A_m`$ and telescoping gives

```math
 \frac{Z_m(c)}{A_m(c)}
 =c-\sum_{j=2}^m\frac{(2j-3)!!}{j!(1+c)^{j-1}}.
```

Set $t=1/(2(1+c))$. The identity

```math
 \frac{(2j-3)!!}{j!}=\frac{C_{j-1}}{2^{j-1}}
```

therefore yields the exact expression

```math
 \boxed{\quad
 Z_m(c)=\frac{A_m(c)}{2t}\bigl(1-H_m(t)\bigr),
 \qquad t=\frac1{2(1+c)}.
 \quad} \tag{5}
```

Every coefficient of $`H_m`$ is positive, so $`H_m`$ strictly increases on
$`t>0`$. Substitution into (4) shows by induction that
$`Z_m(1)=2m-1>0`$; equation (5) then gives $`H_m(1/4)<1`$.
At the other endpoint,

```math
 H_m(1/2)=\sum_{j=0}^{m-1}C_j2^{-j}\ge1+\frac12>1.
```

There is consequently exactly one $`t_m\in(1/4,1/2)`$ with $`H_m(t_m)=1`$,
and this root is simple. Hence $`0<\eta_m<1`$. Because $t$ decreases
with $c$, equation (5) says

```math
 Z_m(c)\ge0\quad\Longleftrightarrow\quad c\ge\eta_m
 \qquad(0<c<1).
```

Since $`Y_m=Z_m/c`$, this proves (2).

If RH holds, the real reciprocal zeta polynomial has positive leading
coefficient and all its zeros occur in critical-circle conjugate pairs,
with any real critical-circle zero of even multiplicity. Its value at
$q^{-1/2}$ is therefore nonnegative. Alternatively, the contrapositive
follows directly: if $`q>\beta_m`$, (2) gives
$`P_{m,q}(q^{-1/2})<0`$, whereas $`P_{m,q}(0)=1/(2m-1)>0`$.
There is a zero in $(0,q^{-1/2})$, and the functional equation gives its
reciprocal partner greater than $q^{-1/2}$. This proves statement 2.

### Strict decrease and the limit

The identity

```math
 H_{m+1}(t)=H_m(t)+2C_mt^{m+1}
```

shows that $`H_{m+1}(t_m)>1`$. Since $`H_{m+1}`$ is strictly increasing,
$`t_{m+1}<t_m`$. It follows that $`\eta_{m+1}>\eta_m`$ and
$`\beta_{m+1}<\beta_m`$.

For any fixed $`t>1/4`$, the ratio

```math
 \frac{C_{j+1}t^{j+1}}{C_jt^j}
 =\frac{2(2j+1)}{j+2}\,t
```

tends to $`4t>1`$. Thus the terms eventually grow geometrically, and
$`H_m(t)\to+\infty`$. Consequently $`t_m<t`$ for all sufficiently large
$m$. Together with $`t_m>1/4`$, this proves $`t_m\downarrow1/4`$,
$`\eta_m\uparrow1`$, and $`\beta_m\downarrow1`$.

Finally $`Z_2(c)=2c^2+2c-1`$, whose positive root is
$`(\sqrt3-1)/2`$. Hence $`\beta_2=4+2\sqrt3`$. $`\square`$

## 2. What this settles and what it leaves open

The theorem gives a precise monotonicity statement in every degree for
the **necessary positive-endpoint condition**. It improves the earlier
qualitative upper-side concentration argument by specifying an algebraic
bound for each $m$, and by proving strict monotonicity of those bounds.

For a complete upper-side RH classification, one still needs

```math
 P_{m,q}(q^{-1/2})\ge0
 \quad\Longrightarrow\quad
 P_{m,q}\text{ satisfies RH}
 \qquad(q>1,\ m\ge2). \tag{6}
```

No all-degree proof of (6) is supplied here. A positive endpoint value
alone cannot rule out nonreal exceptional quartets or multiple real
reciprocal pairs. The existing recurrence determines the endpoint value,
but supplies no such bound on the remaining zeros. An appropriate
interlacing or root-count theorem would be needed to deduce (6).

Below one, the previously proved nonreal-root mechanism remains a
different obstruction. This note gives no monotonicity assertion there
and does not settle interval structure or width monotonicity for the
complete parameter sets. The earlier counterexample to universal
nestedness, $q=1/2$ absent at $m=2$ and present at $m=3$, remains valid.
Accordingly C39 retains its partial status.

## Verification and source

[verify_quadratic_power_upper_envelope.py](verify_quadratic_power_upper_envelope.py)
checks the recurrence and Catalan expression as exact polynomial
identities in representative degrees, verifies the elementary factorial
identity symbolically, and checks the first algebraic endpoint. It does
not approximate roots or scan parameter ranges; the proof above gives
the all-degree assertions.

The source observation is K. Chinen and Y. Imamura, *On the Riemann
hypothesis for self-dual weight enumerators of genera three and four*,
SUT J. Math. **57** (2021), 55--75, printed p. 73:
[publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf).
The recurrence and critical-circle normalization used here are proved in
[quadratic-power-thresholds.md](quadratic-power-thresholds.md).
