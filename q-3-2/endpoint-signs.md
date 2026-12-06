# Uniform endpoint inequalities for the actual octic pencils

**Status.** This note proves the two endpoint inequalities in condition (6)
of [uniform-closure.md](uniform-closure.md), in every actual degree and all eight classes.
The proof combines explicit integral estimates for $M\ge150$ with an
exact rational/quadratic-field certificate for the remaining cases.
It does **not** prove the auxiliary support condition (4) or the mixed
residue condition (5), and therefore does not by itself prove RH.

## 1. Statement and normalization

Throughout, $q=3/2$. Use the binary forms

$$
A=xy(x^3-y^3)(x^3+y^3/8),\quad
G=x^6+\frac52x^3y^3-\frac18y^6,
$$

$$
B=x^{12}-11x^9y^3-\frac{11}{8}x^3y^9-\frac1{64}y^{12}.
$$

Fix $k\ge2$, $0\le\nu\le3$, $`\epsilon\in\{0,1\}`$, and put

$$
m=3k-4,\quad M=m+3=3k-1,\quad
L=8M+6\nu+12\epsilon.
$$

Let $\mathcal A,\mathcal H$ be the monic trace polynomials of the
normalized inverse-binomial transforms of

$$
A^MG^\nu B^\epsilon,\qquad
A^{M-3}G^{\nu+4}B^\epsilon,
$$

respectively, as in the conditional-closure note. Their relative scalar
is

$$
R=\frac{\binom L{M-3}}{\binom L M}
=\frac{M(M-1)(M-2)}{(L-M+1)(L-M+2)(L-M+3)}.
\tag{1}
$$

The actual extremal pencil is $\mathcal H+\mu\mathcal A$, where

$$
e(Y)=Y^2-\frac92Y+\frac{21}4
\quad\text{divides}\quad\mathcal H+\mu\mathcal A.
$$

For $\nu=3$, cancel the common factor

$$
k_0(Y)=Y^2-3Y+\frac32
$$

from both auxiliary polynomials before evaluating at

$$
\rho_-=(3-\sqrt3)/2.
$$

The quotient $\mathcal H/\mathcal A$ is unchanged as a rational function.

**Theorem.** For every such $k,\nu,\epsilon$, the canceled auxiliary
denominator is nonzero at both endpoints and

$$
0<\mu<2,\qquad
\frac{\mathcal H}{\mathcal A}(-\sqrt6)<-\frac52,
\qquad
\frac{\mathcal H}{\mathcal A}(\rho_-)>0.
\tag{2}
$$

Consequently,

$$
\boxed{
\frac{\mathcal H+\mu\mathcal A}{\mathcal A}(-\sqrt6)<-\frac12<0,
\qquad
\frac{\mathcal H+\mu\mathcal A}{\mathcal A}(\rho_-)>0.}
\tag{3}
$$

All constants and finite verifications used below are checked exactly by
[verify_endpoints.py](verify_endpoints.py).

## 2. A uniform bound for the actual scalar

Set $n=L+8=24k+6\nu+12\epsilon$, $d=3k+3$, and

$$
C(u)=1-7u/8-u^2/8,\qquad G(u)=C(u)+27u/8.
$$

Write

$$
V=\frac{(d+1)(d+2)(d+3)}{(n-d)(n-d-1)(n-d-2)},
$$

$$
b_1=-\frac{21}8k-\frac{101}8+\frac52\nu-11\epsilon,
$$

$$
U=\frac78+R\left(\frac78(d-7)-\frac52(\nu+4)+11\epsilon\right)+Vb_1.
\tag{4}
$$

An exact expression for the actual scalar is

$$
\mu=U+V\tau,
\tag{5}
$$

where, for the positive sign,

```math
\tau=\frac{k+1}{k+2}
\frac{[u^{k+1}]G^{7-\nu}G'C^{-3k-6}}
     {[u^k]G^{3-\nu}G'C^{-3k-3}},
\tag{6+}
```

and, for the negative sign,

```math
\tau=
\frac{[u^{k+2}]G^{7-\nu}C^{-3k-7}}
     {[u^{k+1}]G^{3-\nu}C^{-3k-4}}.
\tag{6-}
```

Here $`[u^j]`$ means formal coefficient extraction.

To derive (5), write the extremal form as

$$
B^\epsilon G^{4k+\nu}
\sum_{j=0}^k a_j\left(\frac{uC^3}{G^4}\right)^j,
$$

where the $a_j$ are the initial coefficients of the inverse formal
series $B^{-\epsilon}G^{-4k-\nu}$. If $A_d,A_{d+3}$ are the first
two surviving weight coefficients, then

$$
\frac{A_{d+3}}{A_d}=b_1+\frac{a_{k+2}}{a_{k+1}}=b_1+\tau.
$$

Lagrange inversion gives (6+). For (6-), use

$$
G D'-4DG'=BC^2,\qquad D=uC^3,
$$

in the residue form of coefficient extraction; this cancels the factor
$B^{-1}$. Finally, comparing the first two coefficients of the octic
differential transform gives

$$
\mu=\frac78+
R\left(\frac78(d-7)-\frac52(\nu+4)+11\epsilon\right)
+V\frac{A_{d+3}}{A_d},
$$

which is (5).

### Positive coefficient estimates

For $`a>0`$, write $C(u)^{-a}=\sum f_j u^j$. Then $`f_j>0`$ and

$$
(j+1)f_{j+1}
=\frac78(a+j)f_j+\frac18(2a+j-1)f_{j-1}.
\tag{7}
$$

For $j\ge1$, it follows that

$$
\frac78\frac{a+j}{j+1}
<\frac{f_{j+1}}{f_j}
\le\frac78\frac{a+j}{j+1}+\frac27.
\tag{8}
$$

The non-strict lower inequality also holds at $j=0$.

Use the positive expansion

$$
G'=\frac{31}{14}+\frac27C+\frac{u^2}{28},
$$

and expand $G^{3-\nu}=(C+27u/8)^{3-\nu}$. Thus each denominator
series in (6) is a positive sum of shifted powers $u^sC^{-a}$.
Its coefficients are positive. Let this series be $F=\sum F_j u^j$,
and let $N=k$ in (6+) or $N=k+1$ in (6-).

For $k\ge10$, (7)--(8) give

$$
F_j\ge3F_{j-1}\quad(1\le j\le N+1),
\qquad F_{N+1}<6F_N.
\tag{9}
$$

Here are explicit worst-case checks, so that the uniformity in $k$
is transparent. In the positive case the lower bound is at least

$$
\frac78\left(1+\frac{3k-3}{k+1}\right)
\ge\frac78\left(1+\frac{27}{11}\right)>3;
$$

in the negative case it is at least

$$
\frac78\left(1+\frac{3k}{k+2}\right)
\ge\frac78\left(1+\frac{30}{12}\right)>3.
$$

For the upper bound, the positive-case components without the extra
$u^2$ are bounded by

$$
\frac78\frac{4k+\nu}{k+\nu-2}+\frac27
\le\frac78\frac{40}{8}+\frac27<6,
$$

and those with $u^2$ by

$$
\frac78\frac{4k+\nu-2}{k+\nu-4}+\frac27
\le\frac78\frac{38}{6}+\frac27<6.
$$

For the negative case use

$$
\frac78\frac{4k+\nu+2}{k+\nu-1}+\frac27
\le\frac78\frac{42}{9}+\frac27<6.
$$

Each of these three rational upper bounds decreases with $\nu$.
After setting $\nu=0$, each decreases with $k\ge10$, so its maximum
is bounded by the displayed value at $k=10$.

The multiplier $Q(u)=G(u)^4/C(u)^3$ has nonnegative coefficients,
and $Q(0)=1$. For example,

$$
Q=C+4bu+6b^2u^2/C+4b^3u^3/C^2+b^4u^4/C^3,
\qquad b=27/8;
$$

the only negative coefficients in the first term are outweighed by the
displayed coefficients at $u,u^2$. Thus (9) yields

```math
0<\tau\le\frac{[u^{N+1}]FQ}{F_N}
<6+3\bigl(Q(1/3)-1\bigr)<102.
\tag{10}
```

The factor $(k+1)/(k+2)$ in the positive case only decreases this bound.

For each of the eight parameter choices, the numerators and denominators
of both $U(k+2)$ and $1-U(k+2)$, after reduction to rational
functions, have strictly positive coefficients. This is a finite
polynomial identity check, recorded in full by the verifier. Therefore

$$
0<U<1\qquad(k\ge2).
$$

Also, for $k\ge10$,

$$
0<V\le\frac{34\cdot35\cdot36}{207\cdot206\cdot205}<\frac1{200}.
$$

Combining these estimates gives

$$
0<\mu<1+\frac{102}{200}=\frac{151}{100}<2
\qquad(k\ge10).
\tag{11}
$$

The same conclusion for $2\le k\le9$ is among the exact finite checks
in Section 6.

## 3. A real integral for the left endpoint

Put $r=\sqrt{3/2}$, and define real polynomials by restricting the binary
forms to

$$
x(t)=r-1-(r+1)t,\qquad y(t)=-1-t.
$$

Write $a(t)=A(x(t),y(t))$, $g(t)=G(x(t),y(t))$,
$b(t)=B(x(t),y(t))$. Then

```math
\frac{\mathcal H}{\mathcal A}(-\sqrt6)
=R\frac{\int_0^1 t^\epsilon a(t)^{M-3}g(t)^{\nu+4}b(t)^\epsilon\,dt}
         {\int_0^1 t^\epsilon a(t)^Mg(t)^\nu b(t)^\epsilon\,dt},
\tag{12}
```

whenever the denominator is nonzero.

For completeness, the full inverse-binomial transform of any homogeneous
form $W$ of degree $L$ is proportional to

```math
I_W(T)=\int_0^1 W(1-s+Ts,Ts)\,ds.
```

More explicitly, if the source has first weight $r_0$ and leading
coefficient one, its normalized inverse-binomial transform is

$$
p_W(T)=\binom L{r_0}(L+1)T^{-r_0}I_W(T).
$$

The two first weights differ by three, as do the powers of $T$ in
their trace forms. These powers cancel, leaving
$`\mathcal H/\mathcal A=R\,I_{W_H}/I_{W_A}`$.
At $T=-1/r$, substitute $t=2s-1$; after a common rescaling of the
two binary arguments one obtains the line above. The restrictions of
$A,G,B$ have parities even, even, odd, respectively.

For $\epsilon=0$, (12) follows immediately. For $\epsilon=1$, both
integrals $I_W(-1/r)$ vanish. Differentiate under the integral and use
homogeneity plus integration by parts:

```math
I_W'(T)=\frac1T\int_0^1\bigl((L+2)s-1\bigr)
                       W(1-s+Ts,Ts)\,ds.
```

At the endpoint, the odd parity leaves precisely the factor $t$ in
(12). This cancels the common signed zero without assuming RH.

### Reciprocal pairing

Let

$$
\vartheta=5-2\sqrt6\in(0,1/8).
$$

Direct factorization gives positive constants $c_a,c_g$, and a negative
constant $c_b$, such that

$$
a(t)=c_a(t^2-1)(t^2-\vartheta^2)
       (t^4+\tfrac23\vartheta t^2+\vartheta^2),
$$

$$
g(t)=c_g(t^2-\vartheta)(t^4+6\vartheta t^2+\vartheta^2),
$$

$$
b(t)=c_b t(t^2+\vartheta)
 (t^4-2\vartheta t^2+9\vartheta^2)
 (t^4-\tfrac29\vartheta t^2+\tfrac19\vartheta^2).
\tag{13}
$$

In particular, $`a<0`$ on $(\vartheta,1)$, $`g>0`$ on
$(\sqrt\vartheta,1)$, and $`b<0`$ on $`(0,1]`$. Moreover,

$$
a(\vartheta/t)=\frac{\vartheta^4}{t^8}a(t),\quad
g(\vartheta/t)=-\frac{\vartheta^3}{t^6}g(t),\quad
b(\vartheta/t)=\frac{\vartheta^6}{t^{12}}b(t).
\tag{14}
$$

Put $\Lambda=L+2\epsilon+2$,

$$
w(t)=1+(-1)^\nu(\vartheta/t^2)^{\Lambda/2},
$$

and, on $(\sqrt\vartheta,1)$,

$$
F_A=(-a)^Mg^\nu(-tb)^\epsilon,\qquad
F_H=(-a)^{M-3}g^{\nu+4}(-tb)^\epsilon.
$$

Both functions and $w$ are positive in the open interval. Pairing
$`[\vartheta,\sqrt\vartheta]`$ with $`[\sqrt\vartheta,1]`$ by (14), the integrals
in (12), after removal of their fixed signs, become

```math
J_A^*=I_A+sE_A,\qquad J_H^*=I_H-sE_H,
\quad s=(-1)^{M+\nu},
\tag{15}
```

where

```math
I_A=\int_{\sqrt\vartheta}^1F_Aw\,dt,\qquad
I_H=\int_{\sqrt\vartheta}^1F_Hw\,dt,
```

and $E_A,E_H\ge0$ are the absolute integrals on $`[0,\vartheta]`$.
The original ratio of integrals is $`-J_H^*/J_A^*`$.

### Explicit concentration bounds

Let

```math
t_0=41/50,\qquad [t_1,t_2]=[171/200,87/100].
```

The following inequalities are exact algebraic inequalities:

| Region | Bounds |
|---|---|
| $\sqrt\vartheta\le t\le t_0$ | $-a\le684/25,\quad0\le g\le74,\quad0\le-tb\le4600$ |
| $t_1\le t\le t_2$ | $-a\ge57/2,\quad g\ge90,\quad-tb\ge7000$ |
| $`t_0\le t<1`$ | $`g^4/(-a)^3>1400`$ |
| $0\le t\le\vartheta$ | $`\lvert a\rvert<1,\quad\lvert g\rvert<1,\quad\lvert tb\rvert<1`$ |

Here is an algebraic verification of their interval scope. The derivative
of $a$, apart from a positive factor, is

$$
t\bigl(3t^6-21\vartheta t^4-7\vartheta^2t^2-7\vartheta^3\bigr).
$$

The cubic in $t^2$ has exactly one positive root by Descartes' rule.
Its value at $t_0$ is negative. Hence $-a$ is increasing up to
$t_0$, and its minimum on $`[t_1,t_2]`$ is at one of the endpoints.
The factorizations in (13) show that $g$ and $-tb$ increase on
$`[\sqrt\vartheta,1]`$. For the ratio, the exact identity

```math
4ag'-3a'g=3\sqrt6\,b
```

makes $g^4/(-a)^3$ strictly increasing there. It remains only to check
the displayed bounds at the indicated rational endpoints; the verifier
does so by exact signs in $\mathbb Q(\sqrt6)$. On $`[0,\vartheta]`$, use
$0\le x(t)\le1/4$, $|y(t)|\le9/8$, and $t\le1/8$ directly in the
binary forms.

On $t\ge t_0$, one has $`\vartheta/t^2<1/5`$, hence $`w>99/100`$.
Everywhere in the paired interval, $w\le2$. Set

```math
\mathcal G=\int_{t_0}^1 F_Aw\,dt,\qquad
\mathcal B=\int_{\sqrt\vartheta}^{t_0}F_Aw\,dt.
```

Then

$$
\mathcal G\ge\frac{297}{20000}
 (57/2)^M90^\nu7000^\epsilon,
$$

$$
\frac{\mathcal B}{\mathcal G}
\le\frac{32800}{297}(24/25)^M<\frac13
\qquad(M\ge150).
\tag{16}
$$

For the last inequality, the integer check
$`400\cdot24^{150}<25^{150}`$ suffices. The central tails satisfy

$$
E_A,E_H<\frac18<\frac{\mathcal G}{1000}
\qquad(M\ge150).
\tag{17}
$$

In fact the last comparison already follows from the displayed lower
bound for $\mathcal G$ at $M=3$.

Finally, $`I_H>1400\mathcal G`$. Equations (15)--(17) show that the
denominator is nonzero and

```math
\frac{J_H^*}{J_A^*}
>\frac{1400-1/1000}{1+1/3+1/1000}>1000.
```

For all eight classes and $M\ge150$,

$$
R\ge\left(\frac{M-2}{7M+33}\right)^3
\ge\left(\frac{148}{1083}\right)^3>\frac1{400}.
$$

Substitution into (12) proves

$$
\frac{\mathcal H}{\mathcal A}(-\sqrt6)<-\frac52
\qquad(M\ge150).
\tag{18}
$$

## 4. A dual radial integral at the second endpoint

Put

$$
h=7-4\sqrt3,\quad\lambda=h^2,
$$

```math
a_*(u)=(u^4-1)(u^4-\lambda),\quad
g_*(u)=u(u^4+h),\quad
b_*(u)=(u^4-h)(u^8+34hu^4+\lambda).
```

Let $\delta=0$ for $\nu=0,1,2$, and $\delta=1$ for $\nu=3$.
Define

```math
J_A=\int_0^1u^\delta a_*^M g_*^\nu b_*^\epsilon\,du,
\quad
J_H=\int_0^1u^\delta a_*^{M-3}g_*^{\nu+4}b_*^\epsilon\,du.
```

Then the canceled ratio at the endpoint has the exact formula

$$
\frac{\mathcal H}{\mathcal A}(\rho_-)
=-R\frac{192\sqrt3(1-\lambda)^3}{(1+h)^4}\frac{J_H}{J_A}.
\tag{19}
$$

To derive this identity, use the exact face identities in
[face-count.tex](face-count.tex), extended to every residue and sign in
[structure.tex](structure.tex). Define the face constants

$$
\alpha=e^{5\pi i/12},\qquad
\beta=e^{-\pi i/12},\qquad
\eta=e^{\pi i/4},\qquad
c=-\frac1{4\sqrt q(\alpha-\beta)(1-\lambda)}.
$$

In particular,

$$
c^3=-\frac1{192\sqrt3(1-\lambda)^3}.
$$

With $u=(1+\alpha v)/(1+\beta v)$, the exact substitutions are

```math
\frac{A(1+v/\sqrt q,v/\sqrt q)}{(1+\beta v)^8}
 =c\,a_f(u),\qquad a_f(u)=(1-u^4)(1-\lambda u^4),
```

$$
\frac{G(1+v/\sqrt q,v/\sqrt q)}{(1+\beta v)^6}
 =\frac{g_f(u)}{1+h},\qquad g_f(u)=u(1+hu^4),
$$

$$
\frac{B(1+v/\sqrt q,v/\sqrt q)}{(1+\beta v)^{12}}
 =c_B b_f(u),\qquad
b_f(u)=(1-hu^4)(1+34hu^4+\lambda u^8),
$$

where

$$
c_B=\frac1{(1-h)(1+34h+\lambda)}.
$$

The identity for $B$ follows either by direct substitution or from
$B^2=G^4-32A^3$ and its value at $v=0$, where $u=1$.

Write $`z=\sqrt q\,T`$. The real face coordinate is

$$
X=\eta\frac{1-\beta z}{1-\alpha z},
$$

and its relation to the trace coordinate is

$$
Y(X)=\frac{\rho_-X^2-3\sqrt2X+\rho_+}{X^2-\sqrt2X+1},
\qquad \rho_+=\frac{3+\sqrt3}{2}.
$$

Thus

```math
Y(X)-\rho_-=-\frac{\sqrt2\,\rho_+}{X}+O(X^{-2}),
```

so $Y-\rho_-$ has a simple zero at $X=\infty$.

For either source form, let $p(u)$ be the transformed polynomial of
degree at most $L$, including its scalar factor from the displayed
identities, and set $\check p(v)=v^Lp(1/v)$. Both source forms have
degree $L$ and the same sign. The powers in $p$ are congruent to
$\nu\pmod4$, and $L\equiv2\nu\pmod4$, so the powers in $\check p$
are also congruent to $\nu\pmod4$. For every integer $\delta\ge0$,
reversal followed by radial integration gives the exact phase identity

```math
\begin{aligned}
\int_1^i p(u)u^{-L-2-\delta}\,du
 &=-\int_1^{-i}v^\delta\check p(v)\,dv\\[0pt]
 &=\bigl(1-(-i)^{\nu+\delta+1}\bigr)
       \int_0^1v^\delta\check p(v)\,dv.
\end{aligned}
```

The two reversed polynomials, apart from their displayed scalar
factors, are exactly $`a_*^Mg_*^\nu b_*^\epsilon`$ and
$`a_*^{M-3}g_*^{\nu+4}b_*^\epsilon`$.

To see that these are the appropriate coefficients of the face period,
expand it at infinity:

```math
\begin{aligned}
S_p(X)
&=\int_1^i\frac{p(u)}{(1-\bar\eta Xu)^{L+2}}\,du\\[0pt]
&=(-\bar\eta X)^{-L-2}
 \sum_{\delta\ge0}\binom{L+1+\delta}{\delta}
       (\bar\eta X)^{-\delta}
       \int_1^i p(u)u^{-L-2-\delta}\,du.
\end{aligned}
```

For $\nu=0,1,2$, the phase for $\delta=0$ is nonzero. For $\nu=3$,
that phase is zero, while the phase for $\delta=1$ is $1+i\ne0$.
The nonvanishing integrals proved below therefore show that these are
the first nonzero coefficients. Both sources have the same degree $L$,
so their phase, binomial coefficient, powers of $\eta$, and other common
face factors cancel in the ratio, also when $\delta=1$.
Because $Y-\rho_-$ vanishes simply, the $\delta=1$ coefficient is
precisely the value of the trace ratio after canceling the common
quadratic $k_0$. The only remaining relative face scalar is

$$
c^{-3}(1+h)^{-4}
=-192\sqrt3(1-\lambda)^3/(1+h)^4,
$$

which proves (19), including its sign. The standalone verifier also
checks (12) and (19) exactly against independently constructed trace
polynomials in all eight classes at $M=5,8$.

### Sign of the dual integrals

For $`3/5\le u<1`$, $`a_*<0`$, $`g_*>0`$, $`b_*>0`$. Thus any wrong-sign
contribution is confined to $`u<3/5`$.

For either integral, write its exponent of $`a_*`$ as $r$, and that
of $`g_*`$ as $j$. Here $r=M$ or $M-3$, $0\le j\le7$, and
$0\le\delta\le1$. On $0\le u\le3/5$,

```math
|a_*|<13/100,\qquad |u^\delta g_*^j b_*^\epsilon|<10.
```

On the fixed interval $`[41/50,43/50]`$,

```math
-a_*>1/5,\qquad u^\delta g_*^j b_*^\epsilon>1/20000.
```

These estimates follow directly from $`7/100<h<8/100`$. For example,

$$
(1-(43/50)^4)((41/50)^4-(8/100)^2)>1/5,
$$

and

$$
((41/50)^4-8/100)(41/50)^8>1/20.
$$

Also $`(4/5)^8>1/6`$, $`u^4+h>1/2`$ on the good interval, and
$`(1/6)2^{-7}(1/20)>1/20000`$.

Consequently the wrong-sign contribution is less than
$6(13/100)^r$, while the good-sign contribution is greater than
$(1/500000)(1/5)^r$. For $r\ge147$, the exact integer inequality

$$
3{,}000{,}000\cdot13^{147}<20^{147}
$$

shows that the latter dominates. Thus for $M\ge150$,

```math
\mathrm{sgn}\,J_A=(-1)^M,\qquad
\mathrm{sgn}\,J_H=(-1)^{M-3}.
```

Both are nonzero and their signs are opposite. Equation (19) proves

$$
\frac{\mathcal H}{\mathcal A}(\rho_-)>0
\qquad(M\ge150).
\tag{20}
$$

## 5. Why the estimates are unconditional

The integral representations and comparisons above do not assume that
the auxiliary trace polynomials are real rooted or that any residue
has a specified sign. They establish nonvanishing of the auxiliary
denominator at the endpoints directly. They therefore prove a separate
part of the proposed closure criterion, without circular use of (4)
or (5).

## 6. Exact completion below the analytic threshold

The actual parameters are $M=3k-1$. Therefore $`M<150`$ is exactly
$2\le k\le50$, a total of $49\cdot8=392$ cases.

For each case, `verify_endpoints.py` independently constructs both
auxiliary inverse-binomial transforms over $\mathbb Q$, passes to their
monic trace forms, and constructs $\mu$ in two independent ways:

1. From the two remainders modulo $e(Y)$.
2. From the coefficient formulas (4)--(6).

The two values agree exactly. The program verifies $`0<\mu<2`$, cancels
$k_0$ exactly when $\nu=3$, and checks

```math
\mathrm{sgn}(\mathcal H+\tfrac52\mathcal A)(-\sqrt6)
\mathrm{sgn}\,\mathcal A(-\sqrt6)=-1,
```

```math
\mathrm{sgn}\,\mathcal H(\rho_-)
\mathrm{sgn}\,\mathcal A(\rho_-)=1.
```

Evaluations are reduced modulo $Y^2-6$ or $Y^2-3Y+3/2$. The sign of
an element $a+b\sqrt D$, $a,b\in\mathbb Q$, is decided exactly by
the signs of $a,b,a^2-Db^2$. There is no numerical root finder or
floating-point tolerance in these checks.

Run from the repository root:

```sh
uv run --python 3.12 --with python-flint==0.9.0 --with sympy==1.14.0 \
  q-3-2/verify_endpoints.py --json audit/endpoint-verification.json
```

The [recorded JSON](../audit/endpoint-verification.json) contains the eight positive-coefficient certificates
for $U$ and $1-U$, all 392 finite records, the 16 parameter cases checking
both integral normalizations (32 exact comparisons), and the verifier's
SHA-256 hash. Together with
Sections 2--4, this completes the proof of (2)--(3) in unbounded degree.
