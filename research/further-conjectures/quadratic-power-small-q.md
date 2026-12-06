# Complete quadratic-power cutoffs at $q=1/2$ and $q=4/5$

Research date: December 5, 2026 (America/New_York).

**Status: all-degree negative tails proved.** Combined with the exact
finite affirmative certificates, the corrected classifications are

```math
 \begin{array}{c|c}
 q&\text{RH holds for }m\ge2\text{ exactly when}\\\hline
 1/2&3\le m\le5,\\[0pt]
 4/5&2\le m\le29.
 \end{array}
```

The first row corrects the published inclusion of $m=2$. At that degree,
$`P_{2,1/2}(T)=(T+1)(T+2)/6`$, which fails RH. The two rows are numerical
observations on p. 73 of Chinen and Imamura's 2021 paper, not additional
numbered conjectures. [1]

This proof concerns powers of the quadratic
$(x^2+(q-1)y^2)^m$. It does not concern either of the excluded
divisible-by-three extremal RH assertions at $q=3/2$.

## 1. Trace recurrence and the real-rootedness obstruction

Use the trace normalization

```math
 P_{m,q}(T)=T^{m-1}F_{m,q}(qT+T^{-1}),\qquad F_{1,q}=1.
```

The recurrence proved in `quadratic-power-thresholds.md` is

```math
 (2m-1)(X-2)F_{m,q}(X)
 =2m(q-1)F_{m-1,q}(X)+C_m(X)-qC_{m-1}(X),
 \tag{1.1}
```

where

```math
 C_0=2,\quad C_1=X,\quad C_m=XC_{m-1}-qC_{m-2}.
```

Setting $`F_{0,q}=1`$ makes (1.1) valid also at $m=1$.

If a nonconstant real polynomial $F$ has only real zeros, then at
every $Z$ in the upper half-plane,

```math
 \mathrm{Im}\,\frac{F'(Z)}{F(Z)}
 =-\mathrm{Im}(Z)\sum_{F(\xi)=0}\frac1{|Z-\xi|^2}<0.
 \tag{1.2}
```

Multiplicities are included in the sum. Therefore

```math
 \mathrm{Im}\bigl(F'(Z)\overline{F(Z)}\bigr)>0
 \tag{1.3}
```

certifies a nonreal trace root and hence failure of RH. In particular,
one does not need to approximate or isolate the complex roots themselves.

## 2. A generating function

Fix $`0<q<1`$, and put

```math
 a=1-q,\qquad d=2-X,\qquad b=a/d,
```

```math
 c_m=\frac{\binom{2m}{m}}{4^m},\qquad
 h_m=\frac{c_m}{2m-1}\quad(m\ge1),\qquad
 G_m(X)=c_mF_{m,q}(X).
```

Let $`\alpha,\beta`$ be the roots of
$u^2-Xu+q=0$, so that $`C_m=\alpha^m+\beta^m`$. Write

```math
 D_m=C_m-qC_{m-1}
     =(1-\beta)\alpha^m+(1-\alpha)\beta^m.
```

Since $`c_m/c_{m-1}=(2m-1)/(2m)`$, (1.1) becomes

```math
 G_m=bG_{m-1}-\frac{h_mD_m}{d},\qquad G_0=1.
 \tag{2.1}
```

The elementary binomial expansion

```math
 \sum_{m\ge1}h_mt^m=1-\sqrt{1-t}
```

now gives the exact generating function

```math
 \boxed{
 \sum_{m\ge0}G_m(X)t^m
 =\frac{(1-\beta)\sqrt{1-\alpha t}
        +(1-\alpha)\sqrt{1-\beta t}}
        {2-X-(1-q)t}.}
 \tag{2.2}
```

Every square root in this identity is its Taylor branch with value one
at $t=0$. Formula (2.2) follows as a formal power-series identity;
the estimates below take place strictly inside the two square-root
disks of analyticity.

## 3. The dominant pole forces nonreal trace roots

Take a fixed point $X$ in the upper half-plane satisfying

```math
 r:=\max(|\alpha|,|\beta|)<\min(1,|b|),
 \qquad \alpha\ne\beta,
 \qquad c:=1+q-X\ne0.
 \tag{3.1}
```

Such points exist for every $`0<q<1`$. Indeed, at the real point
$`X=2\sqrt q`$, the two roots coalesce at $`\sqrt q`$, while

```math
 b=\frac{1+\sqrt q}{2}>\sqrt q.
```

A sufficiently small positive imaginary perturbation preserves the
strict modulus inequalities, separates the roots, and leaves $`c\ne0`$.

At $t=1/b$, direct algebra gives

```math
 1-\alpha/b=\frac{(1-\alpha)^2}{a},\qquad
 1-\beta/b=\frac{(1-\beta)^2}{a}.
```

The square-root signs are determined, rather than assumed: (3.1)
puts $`\alpha/b`$ and $`\beta/b`$ in the open unit disk, and
$`1-\alpha`$ and $`1-\beta`$ have positive real parts. Thus the
Taylor branches in (2.2) take the values
$`(1-\alpha)/\sqrt a`$ and $`(1-\beta)/\sqrt a`$.

Consequently the pole coefficient in (2.2) is

```math
 A(X)=\frac{2(1+q-X)}{\sqrt a(2-X)}=\frac{2c}{\sqrt a\,d}.
 \tag{3.2}
```

More precisely, solving (2.1) and subtracting its convergent infinite
sum gives the **exact** remainder representation

```math
 G_m=A b^m+E_m,\qquad
 E_m=\frac{b^m}{d}\sum_{j>m}h_jD_jb^{-j}.
 \tag{3.3}
```

Put

```math
 \lambda=r/|b|<1,\qquad \Delta=|\alpha-\beta|.
```

We have $`r\ge\sqrt q\ge q`$. Hence, for $`j\ge1`$,

```math
 |D_j|\le4r^j,
 \qquad |D_j'|\le\frac{4j}{\Delta}r^j.
 \tag{3.4}
```

For the derivative bound, differentiate the expression
$`D_j=\alpha^j+\beta^j-q(\alpha^{j-1}+\beta^{j-1})`$, using

```math
 \alpha'=\frac{\alpha}{\alpha-\beta},\qquad
 \beta'=-\frac{\beta}{\alpha-\beta}.
```

Also $`0<h_j\le1/(2j-1)`$, and $`jh_j\le1`$. Termwise
differentiation of the locally uniformly convergent tail in (3.3)
therefore yields

```math
 \frac{|E_m|}{|Ab^m|}
 \le e_0(m):=
 \frac{4}{|d||A|(1-\lambda)}
 \frac{\lambda^{m+1}}{2m+1},
 \tag{3.5}
```

```math
 \frac{|E_m'|}{|Ab^m|}
 \le e_1(m):=
 \frac{4}{|d||A|(1-\lambda)}
 \left(\frac1{|d|}+\frac1\Delta\right)\lambda^{m+1}.
 \tag{3.6}
```

To check (3.6), differentiating $`d^{-1}D_jb^{m-j}`$ introduces
$`D_j'+(m-j+1)D_j/d`$. For $`j>m\ge1`$,
$`|m-j+1|h_j\le jh_j\le1`$; the displayed bound is consequently
valid, including the first term of the tail.

The logarithmic derivative of the main term is

```math
 L_m=\frac{(Ab^m)'}{Ab^m}
 =\frac{m+1}{2-X}-\frac1{1+q-X}.
 \tag{3.7}
```

If $`e_0(m)<1`$, then $`G_m(X)\ne0`$ and

```math
 \left|\frac{F_{m,q}'(X)}{F_{m,q}(X)}-L_m\right|
 =\left|\frac{G_m'(X)}{G_m(X)}-L_m\right|
 \le\frac{e_1(m)+|L_m|e_0(m)}{1-e_0(m)}.
 \tag{3.8}
```

Writing $`X=x+i\varepsilon`$, $`\varepsilon>0`$, gives

```math
 \mathrm{Im}\,L_m
 =\varepsilon\left\{
 \frac{m+1}{|2-X|^2}-\frac1{|1+q-X|^2}\right\}.
 \tag{3.9}
```

This grows linearly to positive infinity, while the right side of (3.8)
tends to zero. Equations (1.2) and (3.8) prove:

**Theorem 1.** For every fixed real $`0<q<1`$, the quadratic power
$(x^2+(q-1)y^2)^m$ fails RH for every sufficiently large integer
$m$. More strongly, its trace polynomial has a nonreal root in every
sufficiently large degree.

This is an all-degree eventual-failure theorem, rather than an inference
from a growing finite list of counterexamples.

## 4. Explicit rational tail certificates

The following deliberately conservative constants make the two cutoffs
fully checkable by rational arithmetic. The symbols $`d,c,r,b,\Delta,A`$
are those of Section 3.

| Quantity | $q=1/2$ | $q=4/5$ |
|---|---:|---:|
| $X$ | $1414213/10^6+i/10^4$ | $1788854/10^6+i/10^5$ |
| lower bound for $`\lvert d\rvert`$ | $1/2$ | $1/5$ |
| upper bound for $`\lvert d\rvert`$ | $3/5$ | $11/50$ |
| lower bound for $`\lvert c\rvert`$ | $1/12$ | $11/1000$ |
| upper bound for $r$ | $18/25$ | $9/10$ |
| lower bound for $`\lvert b\rvert`$ | $17/20$ | $47/50$ |
| lower bound for $`\Delta`$ | $1/60$ | $1/200$ |
| lower bound for $`\lvert A\rvert`$ | $2/5$ | $1/5$ |
| upper bound for $`\lambda`$ | $72/85$ | $45/47$ |
| tail starts at $M$ | 100 | 450 |

For example, the quadratic formula gives

```math
 r\le\frac{|X|+\sqrt{|X^2-4q|}}2.
```

For the first column, use $`|X|\le283/200`$ and
$`|X^2-4q|\le(17/1000)^2`$; for the second, use
$`|X|\le179/100`$ and $`|X^2-4q|\le(1/100)^2`$.
The lower bound for $`\Delta`$ follows from
$`|X^2-4q|\ge|\mathrm{Im}(X^2-4q)|`$.
The remaining bounds are direct squared rational inequalities. The
verifier checks every one of them.

For $q=1/2$, replace $`\lambda`$ in the estimates by $72/85$.
Then

```math
 e_0(m)\le\frac{1700}{13}\frac{\lambda^{m+1}}{2m+1},\qquad
 e_1(m)\le\frac{105400}{13}\lambda^{m+1},
```

```math
 |L_m|\le2m+14,\qquad
 \mathrm{Im}\,L_m\ge\frac{25m-1271}{90000}.
```

At $m=100$, exact rational arithmetic verifies

```math
 e_0<\frac12,\qquad
 e_1+(2m+14)e_0
 <\frac{25m-1271}{90000}(1-e_0).
 \tag{4.1}
```

For $q=4/5$, replace $`\lambda`$ by $45/47$. Then

```math
 e_0(m)\le2350\frac{\lambda^{m+1}}{2m+1},\qquad
 e_1(m)\le481750\lambda^{m+1},
```

```math
 |L_m|\le5m+105,\qquad
 \mathrm{Im}\,L_m\ge\frac{m-399}{4840}.
```

At $m=450$, the verified rational inequalities are

```math
 e_0<\frac12,\qquad
 e_1+(5m+105)e_0
 <\frac{m-399}{4840}(1-e_0).
 \tag{4.2}
```

In both cases the right-hand logarithmic-error bound in (3.8) decreases
thereafter: $`e_0,e_1`$ decrease geometrically, and
$(2m+14)/(2m+1)$, respectively $(5m+105)/(2m+1)$, decreases.
The lower bound for $`\mathrm{Im}\,L_m`$ increases. Thus (4.1)
and (4.2) prove failure of RH for **every** $`m\ge100`$, respectively
**every** $`m\ge450`$.

## 5. The finite bridges use exact upper-half-plane witnesses

It remains to certify $`6\le m<100`$ at $q=1/2$, and
$`30\le m<450`$ at $q=4/5$. The following ten rational points
certify all those cases by (1.3).

| $q$ | Witness $X$ | Certified values of $m$ |
|---|---|---|
| $1/2$ | $(500+20i)/1000$ | 6 |
| $1/2$ | $(854+40i)/1000$ | 7–9 |
| $1/2$ | $(926+40i)/1000$ | 10 |
| $1/2$ | $(1164+80i)/1000$ | 11–16 |
| $1/2$ | $(1304+20i)/1000$ | 17–99 |
| $4/5$ | $(17385+5i)/10000$ | 30–34 |
| $4/5$ | $(17555+5i)/10000$ | 35–48 |
| $4/5$ | $(17715+20i)/10000$ | 49–71 and 95–118 |
| $4/5$ | $(17790+20i)/10000$ | 72–94 and 128–449 |
| $4/5$ | $(17720+60i)/10000$ | 119–127 |

These choices need no assertion about the approximate location of a
zero. The certificate verifies the required sign directly. It uses
Gaussian integers to keep the arithmetic short and independently
reviewable.

Specifically, let $X=Z/D$ with $`Z\in\mathbb Z[i]`$, $`D>0`$,
and define

```math
 K_m=(2m-1)!!D^{m-1}F_{m,q}(Z/D),\qquad
 J_m=(2m-1)!!D^{m-2}F_{m,q}'(Z/D).
```

Scale $`C_m`$ and $`C_m'`$ similarly by $D^m$ and $D^{m-1}$.
Equation (1.1) and its derivative give Gaussian-integer recurrences for
$`K_m,J_m`$; division by $Z-2D$ is exact at every step. The verifier
checks that divisibility and then checks the integer inequality

```math
 \mathrm{Im}(J_m\overline{K_m})>0.
```

The omitted scaling factor between this quantity and (1.3) is positive.
All 514 finite negative cases in the two bridges passed, and the listed
degree intervals have no gaps or overlaps. The program then checks all
rational bounds from Section 4 and their two base inequalities. Thus
these are finite certificates joined to an analytic proof of the
unbounded tails, not finite experiments presented as a universal proof.

The affirmative ranges $m=3,4,5$ at $q=1/2$ and
$`2\le m\le29`$ at $q=4/5$ are verified by exact trace Sturm
counts, as documented by the companion threshold verifier. Together
with the explicit $m=2,q=1/2$ counterexample, this proves the complete
classifications stated at the beginning.

## 6. Uniform eventual failure below one

The proof also gives a useful quantitative-qualifier improvement over
the pointwise statement of Theorem 1.

**Theorem 2.** For each $`\delta\in(0,1)`$, there is an integer
$`M_\delta`$ such that for every $`m\ge M_\delta`$ and every
$`0<q\le1-\delta`$, the trace polynomial $`F_{m,q}`$ has a nonreal
root. In particular, no parameter bounded a fixed positive distance
below one can reappear in the RH range in arbitrarily high degree.

### Proof

Put $`s=\sqrt q`$, $`S=\sqrt{1-\delta}<1`$, and use
$`X=2s+i\varepsilon`$ with one sufficiently small
$`\varepsilon>0`$ for all $`0\le s\le S`$. At
$`\varepsilon=0`$,

```math
 r=s,\qquad |b|=(1+s)/2,
```

so the gap is uniformly at least $`(1-S)/2>0`$. More explicitly,

```math
 r\le s+\varepsilon/2+
 \tfrac12\sqrt{4S\varepsilon+\varepsilon^2},
```

while

```math
 |b|=\frac{1+s}{2}
 \left(1+\frac{\varepsilon^2}{4(1-s)^2}\right)^{-1/2}.
```

Thus small uniform $`\varepsilon`$ gives $`r<1`$ and
$`r/|b|\le\lambda_*<1`$ uniformly. Also

```math
 \Delta=\sqrt{|4is\varepsilon-\varepsilon^2|}
 \ge\varepsilon,
```

and $`|d|`$, $`|c|`$, and $`|A|`$ have positive uniform lower
bounds on this compact parameter interval. Therefore (3.5) and (3.6)
have uniform geometrically decreasing upper bounds. Meanwhile

```math
 \mathrm{Im}\,L_m
 \ge\varepsilon\left\{
 \frac{m+1}{4+\varepsilon^2}-\frac1{(1-S)^4}\right\},
```

which is uniformly positive and increasing for all sufficiently large
$m$. Equation (3.8) proves (1.3) uniformly. The endpoint $q=0$
is used only as a compactness aid through the polynomial recurrence;
the assertion itself is for $`q>0`$. QED.

Together with the uniform version of the above-one endpoint recurrence
in `quadratic-power-thresholds.md`, this provides a precise replacement
for an ambiguous assertion that the parameter ranges “become smaller.”
It does not assert that the successive finite-degree RH parameter sets
are nested; the $q=1/2,m=2,3$ comparison already disproves that
stronger interpretation.

## Verification and source

`verify_quadratic_power_small_q.py` is a standalone standard-library
verifier. It contains no floating-point arithmetic and checks the
Gaussian-integer witnesses, exact interval coverage, all geometric
constants, and the two rational tail inequalities. Its complete run
passed on December 5, 2026.

[1] K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
weight enumerators of genera three and four*, SUT Journal of Mathematics
**57** (2021), 55–75, numerical observations on p. 73.
[Publisher PDF](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf).
DOI: [10.55937/sut/1622825731](https://doi.org/10.55937/sut/1622825731).

The generating-function, logarithmic-derivative, and Gaussian-integer
arguments above are new work in this repository. The note does not claim
external peer review or publication priority based on its literature
search.
