# The sharp parameter union for quadratic-power Riemann hypotheses

Research date: December 6, 2026 (America/New_York), fourth pass.

Let

```math
W_{m,q}(x,y)=(x^2+(q-1)y^2)^m,
\qquad m\ge2,\quad q>0,\quad q\ne1.
```

The preceding [upper-side classification](quadratic-power-upper-classification.md)
determines the RH parameters above one in each degree. This note proves
the sharp lower bound when the degree is allowed to vary, and thereby
classifies the union of all the parameter sets.

**Theorem 1.** There exists an integer $`m\ge2`$ for which $`W_{m,q}`$
satisfies RH if and only if

```math
\boxed{\quad
2\sqrt5-4\ \le q\le\ 4+2\sqrt3,
\qquad q\ne1.
\quad} \tag{1}
```

The lower endpoint $`2\sqrt5-4=0.472135954999579\ldots`$ is attained
only when $m=3$. More strongly,

```math
\boxed{\quad
m\ge4,\quad 0<q\le\frac{473}{1000}
\quad\Longrightarrow\quad W_{m,q}\text{ fails RH}.
\quad} \tag{2}
```

Every parameter in the union (1) already has a witness among $m=2,3$:
the third power covers the interval from $`2\sqrt5-4`$ to one, and the
second power covers the interval from one to $`4+2\sqrt3`$.

The exclusion (2) has an essential exact finite part. There are **763
closed rational parameter intervals**, each with a positive Bernstein
certificate, covering every $`4\le m<140`$ and every
$`0\le q\le473/1000`$. A separate analytic argument covers every
$`m\ge140`$, uniformly on the larger interval $`0<q\le49/100`$.
Thus the result is not inferred from samples of either parameter.

This completes a further precise parameter-classification problem within
C39. It does **not** determine the below-one RH set for each arbitrary
$m$, prove that every such set is an interval, or prove monotonicity of
the complete widths. C39 remains partially solved in the inventory.

## 1. Reduction to a uniform lower-side exclusion

Use the reciprocal trace normalization

```math
P_{m,q}(T)=T^{m-1}F_{m,q}(qT+T^{-1}). \tag{3}
```

The polynomial $`F_{m,q}`$ is real of degree $m-1$, with leading
coefficient $1/(2m-1)$. RH holds exactly when all its roots belong to
$`[-2\sqrt q,2\sqrt q]`$. The coefficients of $F$ are polynomials in
$q$, so they also make sense at $q=0,1$ by continuation. Neither
continuation point changes the domain of the original RH assertion.

The first two cases are

```math
F_{2,q}(X)=\frac{X+2-q}{3},\qquad
F_{3,q}(X)=\frac{X^2+(2-q)X+2-3q}{5}. \tag{4}
```

For $m=2$, the single trace root gives exactly

```math
4-2\sqrt3\le q\le4+2\sqrt3. \tag{5}
```

For $m=3$, the discriminant of the monic trace is
$q^2+8q-4$, which is negative for $`0<q<q_*:=2\sqrt5-4`$.
For $`q_*\le q\le1`$, both roots are in the critical interval.
Here are direct bounds establishing the latter assertion, including
the repeated-root endpoint. Put $`s=\sqrt q`$. Since $`q_*>4/9`$, we
have $`s>2/3`$, and the vertex $(q-2)/2$ is strictly inside
$`[-2s,2s]`$. The numerator of (4) at the right endpoint is

```math
2+s^2+4s-2s^3>0.
```

At the left endpoint it is

```math
h(s)=2s^3+s^2-4s+2,
\quad h'(s)=2(s+1)(3s-2),
\quad h(2/3)=10/27.
```

Thus both endpoint values are positive, while the real vertex value
is nonpositive. Both real roots lie inside the interval. At $`q=q_*`$,
the trace has one double root there.

The exact comparisons

```math
q_*<\frac{473}{1000}<4-2\sqrt3 \tag{6}
```

show that (2) excludes every higher degree below $`q_*`$, and that only
$m=3$ can work at $`q_*`$. Above one the preceding theorem gives
strictly decreasing endpoints $`\beta_m`$, with
$`\beta_2=4+2\sqrt3`$. No degree works beyond that largest endpoint.
Together with (4)--(6), proving (2) will therefore prove Theorem 1.

## 2. Exact trace recurrence and a nonreal-root witness

Let $`C_0(X)=2`$, $`C_1(X)=X`$, and

```math
C_j(X)=XC_{j-1}(X)-qC_{j-2}(X).
```

The [quadratic-power differential recurrence](quadratic-power-thresholds.md)
gives, with $`F_{0,q}=F_{1,q}=1`$,

```math
(2m-1)(X-2)F_{m,q}(X)
=2m(q-1)F_{m-1,q}(X)+C_m(X)-qC_{m-1}(X). \tag{7}
```

The numerator on the right is divisible by $X-2$. In particular, (7)
constructs the trace polynomial exactly without root approximation.

If a nonconstant real polynomial $F$ has only real roots, then, for
every $X$ in the upper half-plane,

```math
\mathrm{Im}\,\frac{F'(X)}{F(X)}
=-\mathrm{Im}\,X\sum_{F(\xi)=0}\frac1{|X-\xi|^2}<0. \tag{8}
```

Consequently the strict inequality

```math
\mathrm{Im}\bigl(F'(X)\overline{F(X)}\bigr)>0 \tag{9}
```

proves that $F$ has a nonreal root. This proves failure of RH, without
needing to locate that root or prove anything about the remaining roots.
It is also valid when some other roots have multiplicity greater than one.

## 3. A uniform analytic exclusion for every m at least 140

We prove a slightly larger uniform domain than (2):

```math
m\ge140,\quad0<q\le\frac{49}{100}
\quad\Longrightarrow\quad F_{m,q}\text{ has a nonreal root}. \tag{10}
```

The following generating-function estimates were derived in the
[below-one cutoff proof](quadratic-power-small-q.md). We recall their
exact form, then supply constants uniform over the whole parameter
interval in (10).

For fixed $`q<1`$, write

```math
a=1-q,\quad d=2-X,\quad b=\frac{a}{d},\quad
\chi=1+q-X,
```

and let $`\alpha,\beta`$ be the roots of $u^2-Xu+q=0$. Put

```math
r=\max(|\alpha|,|\beta|),\quad
\Delta=|\alpha-\beta|,\quad \lambda=r/|b|,
\quad c_m=\frac{\binom{2m}{m}}{4^m},\quad G_m=c_mF_{m,q}.
```

When $`r<\min(1,|b|)`$, the exact generating function is

```math
\sum_{m\ge0}G_m(X)t^m
=\frac{(1-\beta)\sqrt{1-\alpha t}
       +(1-\alpha)\sqrt{1-\beta t}}
       {2-X-(1-q)t}. \tag{11}
```

Each square root is its Taylor branch at zero. The pole coefficient
and exact remainder are

```math
G_m=A b^m+E_m,\qquad
A=\frac{2\chi}{\sqrt a\,d},
```

```math
E_m=\frac{b^m}{d}\sum_{j>m}h_j
       \{C_j-qC_{j-1}\}b^{-j},
\qquad h_j=\frac{c_j}{2j-1}. \tag{12}
```

There is no branch ambiguity: $`|\alpha|,|\beta|<1`$ and
$`|\alpha/b|,|\beta/b|<1`$ ensure that the square roots at $t=1/b$
are $`(1-\alpha)/\sqrt a`$ and $`(1-\beta)/\sqrt a`$.
The bounds $`h_j\le1/(2j-1)`$, $`jh_j\le1`$,
$`|C_j-qC_{j-1}|\le4r^j`$, and
$`|(C_j-qC_{j-1})'|\le4jr^j/\Delta`$ give

```math
\frac{|E_m|}{|Ab^m|}
\le\frac{4\lambda^{m+1}}
 {|d||A|(1-\lambda)(2m+1)},
```

```math
\frac{|E_m'|}{|Ab^m|}
\le\frac{4\lambda^{m+1}}{|d||A|(1-\lambda)}
       \left(\frac1{|d|}+\frac1\Delta\right). \tag{13}
```

The derivatives here are with respect to $X$ at fixed $q$.

### Uniform constants

Set

```math
s=\sqrt q\le\frac7{10},\qquad
\varepsilon=\frac1{10000},\qquad X=2s+i\varepsilon.
```

Direct estimates give

```math
\frac35\le|d|<\frac{201}{100},\qquad
|\chi|\ge\frac9{100},\qquad |A|>\frac2{25},\qquad
\Delta\ge\varepsilon. \tag{14}
```

For example, $`\chi=(1-s)^2-i\varepsilon`$ and
$`d=2(1-s)-i\varepsilon`$. Also

```math
r\le s+\frac\varepsilon2+
       \frac12\sqrt{4s\varepsilon+\varepsilon^2}
<s+\frac9{1000}<1,
```

```math
|b|=\frac{1+s}{2}
\left(1+\frac{\varepsilon^2}{4(1-s)^2}\right)^{-1/2}
>\frac{999}{1000}\frac{1+s}{2}.
```

Since $(s+9/1000)/(1+s)$ increases with $s$, these inequalities imply

```math
\lambda<\frac{2000}{999}\frac{709/1000}{17/10}
<\gamma:=\frac{17}{20}. \tag{15}
```

In particular the hypotheses preceding (11) hold throughout the
parameter domain. Equations (13)--(15) supply the uniform bounds

```math
e_0(m)=\frac{5000}{9}\frac{\gamma^{m+1}}{2m+1},\qquad
e_1(m)=\frac{5000}{9}\frac{30005}{3}\gamma^{m+1}. \tag{16}
```

The logarithmic derivative of the pole term is

```math
L_m=\frac{(Ab^m)'}{Ab^m}
=\frac{m+1}{d}-\frac1\chi,
\qquad |L_m|\le\frac{15m+115}{9}. \tag{17}
```

Moreover, with $`u=1-s\in[3/10,1]`$,

```math
\frac{|d|^2}{|\chi|^2}
=\frac{4u^2+\varepsilon^2}{u^4+\varepsilon^2}
\le\frac4{u^2}\le\frac{400}{9},
\qquad |d|^2<5.
```

Therefore, for $`m\ge140`$,

```math
\mathrm{Im}\,L_m
=\frac{\varepsilon}{|d|^2}
   \left(m+1-\frac{|d|^2}{|\chi|^2}\right)
\ge\frac{9m-391}{450000}. \tag{18}
```

At $m=140$, rational arithmetic verifies

```math
e_0(140)<\frac1{1000},\qquad
e_1(140)+\frac{2215}{9}e_0(140)
<\frac{869}{450000}\{1-e_0(140)\}. \tag{19}
```

One simple exact bound sufficient for checking these small inequalities
is $`(17/20)^{141}<1/8{,}000{,}000{,}000`$.
For every later $m$, $`e_0,e_1`$ decrease, and so does
$`(15m+115)e_0(m)`$: its rational prefactor
$(15m+115)/(2m+1)$ decreases. The lower bound in (18) increases.
Consequently (19) persists for all $`m\ge140`$.

Since $`e_0<1`$, the polynomial does not vanish at the chosen $X$, and
the exact remainder estimate gives

```math
\left|\frac{F_{m,q}'(X)}{F_{m,q}(X)}-L_m\right|
\le\frac{e_1(m)+|L_m|e_0(m)}{1-e_0(m)}
<\mathrm{Im}\,L_m.
```

Its logarithmic derivative thus has positive imaginary part, contrary
to (8) for a real-rooted polynomial. This proves (10) uniformly. No
compactness argument or unspecified degree threshold remains in this tail.

## 4. Finite degrees, with exact coverage of a continuous parameter

It remains to exclude every $`4\le m<140`$ and every
$`0<q\le473/1000`$. The
[certificate data](quadratic-power-lower-certificates.json) contain
763 rational closed intervals partitioning $`[0,473/1000]`$ separately
for each of these 136 values of $m$. Each interval is assigned a
rational Gaussian point

```math
X=\frac{A+iB}{D},\qquad A\in\mathbb Z,\ B,D\in\mathbb Z_{>0}.
```

There are 102 distinct points in the data and 56,894 strictly positive
Bernstein coefficients. At each point the verifier
constructs, as polynomials in $q$,

```math
K_m=(2m-1)!!D^{m-1}F_{m,q}(X),\qquad
J_m=(2m-1)!!D^{m-2}F_{m,q}'(X). \tag{20}
```

Their real and imaginary components have integer coefficients. To
check this and compute them, put $Z=A+iB$ and
$`\widetilde C_j=D^jC_j(Z/D)`$. Then

```math
\widetilde C_j=Z\widetilde C_{j-1}-qD^2\widetilde C_{j-2},
```

```math
(Z-2D)K_m
=2m(q-1)D^2K_{m-1}
 +(2m-3)!!(\widetilde C_m-qD\widetilde C_{m-1}), \tag{21}
```

and differentiation with respect to $Z$ gives

```math
\begin{aligned}
(Z-2D)J_m={}&2m(q-1)D^2J_{m-1}\\[0pt]
&+(2m-3)!!(\widetilde C_m'-qD\widetilde C_{m-1}')-K_m.
\end{aligned} \tag{22}
```

The initial conditions are $`K_1=1`$, $`J_1=0`$,
$`\widetilde C_0=2`$, and $`\widetilde C_1=Z`$.
Every Gaussian-integer coefficient division in (21)--(22) is checked
to be exact. Independently reconstructing the original zeta polynomial,
then its reciprocal trace, checks (20) and the derivative normalization
in 21 small cases.

The certificate polynomial is

```math
Q_{m,X}(q)=\mathrm{Im}(J_m\overline{K_m})\in\mathbb Z[q]. \tag{23}
```

Conjugation acts on the Gaussian coefficients, keeping real $q$ fixed.
Its sign is the sign in (9), because the omitted factor in (20) is
$`( (2m-1)!! )^2D^{2m-3}>0`$. Removing a positive integer content
does not change that sign.

### Bernstein certificates and coverage

For a polynomial $p(q)$ of degree $d$ and a rational interval $`[l,r]`$,
write

```math
p(l+(r-l)t)=\sum_{j=0}^d a_jt^j
=\sum_{i=0}^d b_i\binom di t^i(1-t)^{d-i},
```

```math
b_i=\sum_{j=0}^i a_j\frac{\binom ij}{\binom dj}. \tag{24}
```

All the Bernstein basis terms are nonnegative on $`[0,1]`$ and their
sum is one. Thus $`b_i>0`$ for every $i$ proves strict positivity on the
entire closed interval, including both endpoints. The verifier clears
only positive denominators and checks each coefficient sign by integer
arithmetic. Every record in the data passes (24) for the polynomial
(23). The verifier also checks that the intervals have no gaps,
start at zero, and end at $473/1000$ for every $`m=4,\ldots,139`$.

Equations (8)--(9) therefore prove failure of RH on all these continuous
parameter intervals. The auxiliary value $q=0$ only closes the
certificate domain; the theorem itself requires $`q>0`$.
Combining these exact certificates with (10) proves (2), and Section 1
then proves the sharp union (1).

## 5. Reproducibility and remaining scope

Run from the repository root with assertions enabled:

```sh
uv run --with sympy==1.14.0 --with python-flint==0.9.0 python research/further-conjectures/verify_quadratic_power_global_envelope.py
```

The [verifier](verify_quadratic_power_global_envelope.py) checks the
original-zeta normalizations, every integer polynomial certificate and
parameter interval, every rational tail estimate, and the exact
low-degree endpoints. The archived run is
[quadratic-power-global-envelope.txt](logs/quadratic-power-global-envelope.txt).
Floating-point exploration was used to find useful witness points;
it is absent from the verifier and supplies no premise of the proof.

The source's qualitative observation concerns shrinking ranges as $m$
grows [1]. The present result instead identifies the optimal **global
lower parameter**, and combines it with the previous optimal global
upper parameter. An arbitrary-degree formula below one and a proof or
counterexample for complete-width monotonicity remain separate open
parts of C39. The two divisible-by-three extremal conjectures at
$q=3/2$ concern different polynomials and are unaffected by this theorem.

## References

1. K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
   weight enumerators of genera three and four*, SUT J. Math. **57**
   (2021), 55--75, especially pp. 72--74.
   [Publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf),
   [DOI](https://doi.org/10.55937/sut/1622825731).
2. This project, [*Complete RH classification of quadratic powers for every parameter above one*](quadratic-power-upper-classification.md),
   Theorem 1: the exact decreasing upper endpoints.
3. This project, [*Exact fixed-parameter cutoffs for quadratic powers*](quadratic-power-thresholds.md),
   the differential and reciprocal-trace recurrences.
4. This project, [*Complete quadratic-power cutoffs at q=1/2 and q=4/5*](quadratic-power-small-q.md),
   Sections 2--3: the generating function, exact pole remainder, and
   logarithmic-derivative obstruction.

This is a new internally checked repository result. The exact finite
certificates are an essential computer-assisted part of its proof.
No external refereeing or publication priority is asserted.
