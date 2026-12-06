# Chinen's 2006 kernel-power conjecture and the two product families

## Status, scope, and provenance

This note gives a self-contained proof of Conjecture 3.3 in Koji Chinen,
*Formal weight enumerator のゼータ関数とその Riemann 予想*, RIMS
Kôkyûroku **1476** (2006), 233–239, and of both product observations in
the last paragraph of p. 238. The source is available from the
[RIMS publisher](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf).
The conjecture is on p. 237; Definitions 2.1 and 2.4 and Theorems 2.2–2.3,
which explain the different zeta normalization used here, are on p. 236.
The domain in Conjecture 3.3 is every integer `m >= 2`, without a parity
restriction. The product observations have nonnegative integer exponents.

The proof develops the coefficient multiplier, elementary circle-zero
count, and Euler-derivative method in the working manuscript
`../duursma-reference/duursma-extremal.tex` (a sibling checkout, with this
path taken relative to the repository root). All needed lemmas and all
parameter-dependent steps are proved again below: the mathematical result
in this note is not conditional on the main theorem, computations, or
unreviewed claims of that manuscript. The unrestricted product exponents
are handled by the discrete root-location lemma in Section 5. Independent
internal mathematical review of Sections 1–6 found no gap; the extended
exact verifier also passed. A literature search did not locate a subsequent
general resolution of these exact 2006 assertions; this is not a claim
of exhaustive priority verification.

The accompanying `verify_kernel_powers.py` uses exact rational arithmetic
and Sturm sequences. It checks the original coefficient definition and
root location for representative cases, including all residues of `m`
modulo four and nontrivial products. These finite checks support the
algebraic audit; the proof below supplies the unbounded quantifiers.
The extended run passed 51 original-definition, reciprocity, and circle
certificates; 27 residual-Mellin recurrence/root-location checks; and
1,248 Euler index and decay-bookkeeping cases.

## 1. Statements and the reduced zeta polynomial

For a homogeneous polynomial

```math
 W(x,y)=\sum_{j=m}^{n}A_jx^{n-j}y^j,\qquad A_m\ne0,\quad m\ge2,
```

Chinen defines $`P_{W,q}`$ by

```math
 [T^{n-m}]\frac{P_{W,q}(T)}{(1-T)(1-qT)}
       \bigl(xT+y(1-T)\bigr)^n=\frac{W(x,y)}{q-1}.
 \tag{1}
```

Unlike an ordinary normalized weight enumerator, $W$ has no $x^n$
term. The object whose zeros are considered in this note is

```math
 Z_W(T)=(q-1)\frac{P_{W,q}(T)}{(1-T)(1-qT)}.
 \tag{2}
```

For the families below this is a polynomial independent of $q$. In
particular the roots $1$ and $1/q$ of $`P_{W,q}`$ are removed before
the circle assertion is made. This is precisely the normalization of
Chinen's Theorem 2.3 and Definition 2.4.

Write

```math
\begin{aligned}
 A(x,y)&=xy(x^2-y^2),&\quad \Phi(x,y)&=x^2+y^2,\\[0pt]
 \Psi(x,y)&=x^8+14x^4y^4+y^8,&
 C(x,y)&=y(x^3-y^3),\\[0pt]
 U_0(x,y)&=y(x-y),&\quad \Phi_q(x,y)&=x^2+(q-1)y^2.
\end{aligned}
```

**Theorem.** The following conclusions hold.

1. For every integer $`m\ge2`$ and integers $`v,w\ge0`$, all zeros of
   $`Z_{A^m\Phi^v\Psi^w}(T)`$ have modulus $`1/\sqrt2`$.
2. For every integer $`m\ge2`$, all zeros of $`Z_{C^m}(T)`$ have modulus
   $`1/\sqrt3`$.
3. For every real $`q>1`$, integer $`m\ge2`$, and integer $`v\ge0`$,
   all zeros of $`Z_{U_0^m\Phi_q^v}(T)`$ have modulus $`1/\sqrt q`$.
   When $v=0$, this reduced zeta polynomial is a nonzero constant, so
   there are no roots to locate.

Conjecture 3.3 consists of the special cases

```math
 f_m=A^m,\qquad
 g_m=\{xy(x^4-y^4)\}^m=A^m\Phi^m,\qquad h_m=C^m.
```

Theorem parts 1 and 3 give the two unnumbered product observations on
p. 238. Part 3 slightly extends the source's integer $`q\ge2`$ domain.
It concerns these product polynomials, not the unresolved extremal
$q=3/2$ assertions elsewhere in Chinen's work.

### 1.1. An exact coefficient formula

Suppose

```math
 W(1+t,t)=t^mF_0(t),\qquad \deg F_0=N=n-2m.
```

Then

```math
 Z_W(T)=\sum_{j=0}^N
       \frac{[t^j]F_0(t)}{\binom n{m+j}}T^j.
 \tag{3}
```

Indeed, at $(x,y)=(1+t,t)$, equation (1), multiplied by $q-1$,
becomes

```math
 [T^{n-m}]Z_W(T)(t+T)^n=t^mF_0(t).
```

The contribution of its $j$-th coefficient is
$`\binom n{m+j}[T^j]Z_W\,t^{m+j}`$. This proves (3). Equality on the
line $(1+t,t)$ determines equality of homogeneous polynomials of degree
$n$, so this also verifies (1) in both original variables. Moreover
$`P_{W,q}=(1-T)(1-qT)Z_W/(q-1)`$ has degree
$`N+2\le n-m`$, because $`m\ge2`$, as required in Chinen's definition.

Define the coefficient multiplier

```math
 \mathcal D_{m,N}\!\left(\sum_{j=0}^Na_jz^j\right)
 =\sum_{j=0}^N(m+j)!(m+N-j)!\,a_jz^j.
 \tag{4}
```

Since $n=2m+N$, equation (3) is equivalently

```math
 Z_W(z/\sqrt q)=\frac1{n!}\mathcal D_{m,N}F(z),
 \qquad F(z)=F_0(z/\sqrt q).
 \tag{5}
```

All transformations of the zeta polynomial used below follow from (5).

## 2. The circle-preserving coefficient multiplier

**Lemma 1.** Suppose $f$ is self-inversive of degree $N$, with
nonzero constant term, and $`\mathcal D_{m,N}f`$ has $r$ roots on the
unit circle, counted with multiplicity. If $`|c|=1`$, then
$`\mathcal D_{m,N+1}((1+cz)f)`$ has at least $r+1$ roots on that
circle. Here $m$ is any nonnegative integer.

*Proof.* Put $`R=\mathcal D_{m,N}f`$ and $`E_z=z\,d/dz`$. Coefficient
comparison gives

```math
 \mathcal D_{m,N+1}((1+cz)f)
 =(m+N+1-E_z)R+cz(m+1+E_z)R.
 \tag{6}
```

The multiplier in (4) is symmetric in $j,N-j$, so $R$ is
self-inversive. Write $z=e^{2it}$, $`c=e^{-2i\alpha}`$, and
$`R(e^{2it})=\kappa e^{iNt}h(t)`$, choosing the constant phase
$`\kappa`$ so that $h$ is real. Up to a nonvanishing phase, (6) is

```math
 (2m+N+2)\cos(t-\alpha)h(t)+\sin(t-\alpha)h'(t)
 =\frac{(\sin^{2m+N+2}(t-\alpha)h(t))'}
        {\sin^{2m+N+1}(t-\alpha)}.
```

On $`(\alpha,\alpha+\pi)`$, Rolle's theorem, with both endpoint
values zero, gives one more zero than the number of interior zeros of
$h$, counted with multiplicity. An interior zero of multiplicity
$a$ contributes $a-1$ through differentiation and one counts the
intervening critical points separately. If $h$ has multiplicity
$a$ at an endpoint, the displayed expression retains multiplicity
$a$, since its leading term is multiplied by $`2m+N+2+a\ne0`$.
The endpoints represent one point on the circle. The total is at least
$r+1$. Both the constant and leading coefficients in (6) are
nonzero, so it is a polynomial of degree $N+1$. ∎

Starting with $f=1$ and inserting its linear factors proves:

**Corollary 2.** If every root of $f$ lies on the unit circle, then
every root of $`\mathcal D_{m,\deg f}f`$ lies there as well.

This proof uses only a coefficient identity and Rolle's theorem. No
external circle-preservation theorem is needed.

### 2.1. Ternary powers and the second product family

For $C^m$, direct substitution gives

```math
 C(1+t,t)^m=t^m(1+3t+3t^2)^m.
```

With $q=3$, the input in (5) is
$`(1+\sqrt3z+z^2)^m`$, whose two distinct base roots lie on the unit
circle. Corollary 2 proves theorem part 2 for every $`m\ge2`$.

For $`U_0^m\Phi_q^v`$, the corresponding identity is

```math
 U_0(1+t,t)^m\Phi_q(1+t,t)^v
 =t^m(1+2t+qt^2)^v.
```

Its scaled input is $`(1+2z/\sqrt q+z^2)^v`$. For $`q>1`$ its two
base roots are conjugates of product one, so Corollary 2 proves part 3.
For $v=0$, (3) gives $`Z_W=1/\binom{2m}m`$.

The same argument reproves Chinen's already established Theorem 3.2:
$`\{y(x^2-y^2)\}^m`$ has input $(1+z)^m$ after $z=2T$.

## 3. A real-rootedness lemma for Euler differentiation

Throughout the binary argument let

```math
 D(x)=1-\sqrt2x+x^2,
 \qquad E=x\frac d{dx}.
```

**Lemma 3.** Let $`s\ge1`$ be an integer and let $p$ be a nonzero
real polynomial with only real roots. Suppose
$`d=2s-\deg p>0`$. If $`0<a\le d`$, the numerator of
$(E+a)(p/D^s)$, expressed over $D^{s+1}$, is nonzero and has
only real roots. Neither root of $D$ cancels. If $`a<d`$, the
order of decay at infinity remains exactly $d$.

*Proof.* The numerator is

```math
 N_a=(xp'+ap)D-sxpD'.
 \tag{7}
```

At either nonreal root $`\xi`$ of $D$,
$`N_a(\xi)=-s\xi p(\xi)D'(\xi)\ne0`$. If $`n=\deg p`$, the
coefficient of $x^{n+2}$ is $`(a-d)\,\mathrm{lc}(p)`$.

Assume first $`a<d`$. On either open half-line, $`|x|^a p(x)/D(x)^s`$
tends to zero at both ends. Its derivative is
$`|x|^a(E+a)(p/D^s)/x`$. If $p$ has $r$ roots on that half-line,
counted with multiplicity, Rolle's theorem gives at least $r+1$
roots of the derivative there: one in each gap between distinct zeros
and the endpoints, and the retained multiplicities at multiple zeros.
A root of $p$ at zero retains its multiplicity, since its first
coefficient is multiplied by $`a+\mathrm{ord}_0\,p>0`$. Thus
$`N_a`$ has at least $n+2$ real roots counted with multiplicity,
exhausting its degree. The leading coefficient just computed proves
that its decay order is $2(s+1)-(n+2)=d$.

For $a=d$, take a limit of values $`0<a<d`$. The numerators converge
coefficientwise to the nonzero polynomial $`N_d`$. Real-rooted
polynomials are closed under such a limit, allowing degree loss. For
example, a small closed disk around a hypothetical nonreal zero,
disjoint from the real axis and with zero-free boundary, contradicts
Rouché's theorem for nearby numerators. The noncancellation calculation
at $`\xi`$ still applies. ∎

## 4. The binary beta integral and its Euler multiplier

We prove theorem part 1 for arbitrary $`m\ge2`$ and $`v,w\ge0`$.
Put

```math
\begin{aligned}
 U(z)&=1+3z/\sqrt2+z^2,\\[0pt]
 V(z)&=1+\sqrt2z+z^2,\\[0pt]
 B(z)&=(1+z/\sqrt2)^8
       +14(1+z/\sqrt2)^4(z/\sqrt2)^4+(z/\sqrt2)^8,\\[0pt]
 F(z)&=U(z)^mV(z)^vB(z)^w,\\[0pt]
 N&=2m+2v+8w,\qquad L=2m+N=4m+2v+8w,\\[0pt]
 R(z)&=\mathcal D_{m,N}F(z),\qquad K=m+N+1.
\end{aligned}
 \tag{8}
```

Equation (5) gives $`Z_{A^m\Phi^v\Psi^w}(z/\sqrt2)=R(z)/L!`$.
Both the constant and leading coefficients of $R$ are nonzero.

The beta integral and then the change of variable $t=r/(z+r)$
give, for real $`z>0`$,

```math
 \frac{R(z)}{(L+1)!}
 =\int_0^1 t^m(1-t)^{m+N}F\!\left(\frac{zt}{1-t}\right)dt
 =z^K\int_0^\infty\frac{r^mF(r)}{(r+z)^{L+2}}dr.
 \tag{9}
```

Let $`\eta=e^{i\pi/4}`$, $`L_\pm(r)=1+\eta^{\pm1}r`$, and
$`u=L_+(r)/L_-(r)`$. Direct identities are

```math
\begin{aligned}
 L_+^4-L_-^4&=4i\sqrt2\,rU(r),\\[0pt]
 L_+L_-&=V(r),\\[0pt]
 L_+^8+14L_+^4L_-^4+L_-^8&=16B(r).
\end{aligned}
 \tag{10}
```

Consequently, with a nonzero constant depending only on the parameters,

```math
 r^mF(r)\propto L_-(r)^L H(u),\qquad
 H(u)=u^v(1-u^4)^m(1+14u^4+u^8)^w.
 \tag{11}
```

The endpoints of the transformed contour are $1,i$. Put

```math
 x=\frac{\eta-z}{1-\eta z},\qquad
 S(x)=\int_1^i\frac{H(u)}{(1-\bar\eta xu)^{L+2}}\,du.
 \tag{12}
```

Substituting into (9) gives

```math
 R(z)\propto z^K(1-\eta z)^{-(L+2)}S(x).
 \tag{13}
```

For clarity, the change of variables uses
$`du/dr=(\eta-\bar\eta)/L_-^2`$ and

```math
 \frac{r+z}{L_-(r)}
 =\frac{1-\bar\eta z}{\eta-\bar\eta}(u-\omega),
 \qquad \omega=\frac{1-\eta z}{1-\bar\eta z},\quad x=\eta/\omega.
```

The numerator $H$ has degree $`v+4m+8w\le L`$. Therefore the
rational differential defining $S$ has zero residue at its only
possible finite pole: after expanding $H$ there, no term of degree
$L+1$ is present. It has a rational primitive. Thus the contour can
be changed without affecting its value as long as its endpoints and
pole avoidance are respected. The identities extend as rational
identities in their variables. For $`|x|<1`$, we may use the broken
radial path $`1\to0\to i`$.

The inverse of the map in (12) is $`z=(\eta-x)/(1-\eta x)`$. It maps
the real projective line bijectively onto the unit circle. More precisely,
(13) gives the polynomial identity

```math
 D(x)^KS(x)\propto
 (1-\eta x)^N R\!\left(\frac{\eta-x}{1-\eta x}\right).
 \tag{14}
```

Here $`(\eta-x)(1-\eta x)=\eta D(x)`$ and
$2K-(L+2)=N$. The right side is the homogenization to degree $N$ of
$R$. At $`x=\eta`$ it is nonzero because $`R(0)\ne0`$; at
$`x=\bar\eta`$ it is nonzero because the leading coefficient of $R$
is nonzero. The projective point $`x=\infty`$ corresponds to
$`z=\bar\eta`$, on the circle. It follows that it suffices to show
that the finite zeros of $S$ are real.

### 4.1. The exact multiplier

Let $`\theta=\pi/4`$, $`b_\ell=[t^\ell](1+14t+t^2)^w`$, and
$`(y)_a=y(y+1)\cdots(y+a-1)`$, with $`(y)_0=1`$. Define

```math
 M_{m,w}(y)=\sum_{\ell=0}^{2w}b_\ell
                (y)_\ell(y+m+1+\ell)_{2w-\ell}.
 \tag{15}
```

Expanding the denominator in (12) on the radial path gives

```math
 [x^j]S(x)\propto
 \sin((v+j+1)\theta)\binom{L+1+j}{j}
 \int_0^1r^{v+j}(1-r^4)^m(1+14r^4+r^8)^w\,dr,
 \tag{16}
```

with a nonzero proportionality factor independent of $j$. In fact
$`\bar\eta^j(i^{v+j+1}-1)=2i\eta^{v+1}\sin((v+j+1)\theta)`$,
so the phase is constant, including when the sine vanishes.

Set $y=(j+v+1)/4$. The integral in (16) equals

```math
 \frac{m!}{4}\sum_{\ell=0}^{2w}\frac{b_\ell}{(y+\ell)_{m+1}}
 =\frac{m!}{4}\frac{M_{m,w}(y)}{(y)_{m+2w+1}}.
 \tag{17}
```

All factors in the last denominator cancel distinct factors of the
binomial numerator, because the removed integer indices are

```math
 \mathcal A=\{v+1+4r:0\le r\le m+2w\}
 \subseteq\{1,\ldots,L+1\}.
 \tag{18}
```

Indeed their largest value is $`4m+v+8w+1\le L+1`$. Put
$`J=\{1,\ldots,L+1\}\setminus\mathcal A`$. The generating function

```math
 s_v(x)=\sum_{j\ge0}\sin((v+j+1)\theta)x^j
       =\frac{\sin((v+1)\theta)-x\sin(v\theta)}{D(x)}
 \tag{19}
```

has a nonzero real linear or constant numerator. Equations (16)–(19)
give the rational identity

```math
 S(x)\propto
 M_{m,w}\!\left(\frac{E+v+1}{4}\right)
 \prod_{h\in J}(E+h)s_v(x).
 \tag{20}
```

This formula is valid for every residue of $m$ and $v$. In
particular there is no specialization to $`m\equiv3\pmod4`$, and
there is no assumption that $w$ is at most two.

## 5. The residual Mellin polynomial has simple real roots

The following elementary lemma is the needed uniform replacement for
checking residual quadratics and quartics one at a time.

**Lemma 4.** Let $`m\ge0`$ be an integer and
$`B(t)=\prod_{j=1}^{s}(1+\alpha_jt)=\sum_{\ell=0}^sb_\ell t^\ell`$,
where every $`\alpha_j>0`$. Define

```math
 \mathcal M_{m,B}(y)=\sum_{\ell=0}^sb_\ell
                     (y)_\ell(y+m+1+\ell)_{s-\ell}.
 \tag{21}
```

If $`s\ge1`$, this polynomial has $s$ simple real roots in
$(-m-s,0)$. Consecutive roots are more than one unit apart.
For $s=0$, it is the constant one.

*Proof.* Adding a factor $`(1+\alpha t)`$ to $B$ gives the exact
recurrence

```math
 \mathcal M_{m,(1+\alpha t)B}(y)
 =(y+m+s+1)\mathcal M_{m,B}(y)
       +\alpha y\mathcal M_{m,B}(y+1).
 \tag{22}
```

For $s=0$, the new polynomial is $`(1+\alpha)y+m+1`$, whose
single root belongs to $(-m-1,0)$. Assume the assertion for degree
$`s\ge1`$, and write its roots $`r_1<\cdots<r_s`$, its positive
leading coefficient being understood. Put $M=m+s$ and denote the
right side of (22) by $Q$.

Because $`-M<r_1`$ and $`r_{j+1}-r_j>1`$, direct sign comparison
gives a root of $Q$ in each of the disjoint intervals

```math
 (-M-1,r_1-1),\qquad
 (r_j,r_{j+1}-1)\ (1\le j<s),\qquad
 (r_s,0).
 \tag{23}
```

Here are the signs explicitly. At $-M-1$, the first term of (22)
vanishes and $Q$ has sign $(-1)^{s+1}$. At $`r_1-1`$, its
second term vanishes and its sign is $(-1)^s$, since
$`r_1+M>0`$. At $`r_j`$, its sign is $(-1)^{s-j+1}$; at
$`r_{j+1}-1`$, its sign is $(-1)^{s-j}$. Finally $`Q(r_s)<0`$
and $`Q(0)>0`$. None of these values is zero, by the strict induction
hypotheses. The degree of $Q$ is $s+1$, with positive leading
coefficient, so these $s+1$ roots exhaust its degree and are simple.
If they are $`q_1<\cdots<q_{s+1}`$, (23) gives
$`q_j<r_j-1<r_j<q_{j+1}`$, so their spacing is greater than one.
They all belong to $(-m-s-1,0)$. This completes the induction. ∎

Now

```math
 1+14t+t^2=(1+(7+4\sqrt3)t)(1+(7-4\sqrt3)t),
```

and both factors have positive parameters. Lemma 4 applied with
$s=2w$ proves that, when $`w\ge1`$, every zero $`\rho`$ of
$`M_{m,w}`$ is real and

```math
 -m-2w<\rho<0.
 \tag{24}
```

Thus the residual factor in (20) is, up to a nonzero constant, a
product of $2w$ Euler factors $E+a$ with

```math
 a=v+1-4\rho,\qquad
 v+1<a<4m+v+8w+1=L+1-v\le L+1.
 \tag{25}
```

For $w=0$, it is the constant one.

## 6. Every Euler factor is admissible

The Laurent expansion at infinity of the seed (19) is exactly

```math
 s_v(x)=\sum_{j\ge1}c_jx^{-j},\qquad
 c_j=\sin((j-v-1)\theta).
 \tag{26}
```

This follows either by substituting $1/x$ into (19), or by the same
second-order sine recurrence used for its Taylor series. The seed is
nonzero, has only real numerator roots, has no cancellation at either
root of $D$, and has positive decay order one or two.

Apply the factors $E+h$, $`h\in J`$, in increasing order. Just
before the factor with index $h$, its Laurent coefficient at
$x^{-j}$ is

```math
 c_j\prod_{\substack{t\in J\\t<h}}(t-j).
 \tag{27}
```

For every positive integer $`j<h`$, this vanishes. If $`j\in J`$,
the factor $t=j$ has already occurred. Otherwise $`j\in\mathcal A`$,
and (18) and (26) give $`c_j=\sin(r\pi)=0`$. Therefore the current
decay order is at least $h$. Lemma 3 is applicable at every step,
including equality with the decay order. It keeps the numerator
real-rooted and keeps both poles, so the rational function is never
zero.

After all integer factors, every Laurent coefficient with
$`1\le j\le L+1`$ has vanished for the same reason. Let its exact
decay order be $`d_*`$; it is finite because the function is a nonzero
rational function, and

```math
 d_*\ge L+2.
 \tag{28}
```

Each remaining shift in (25) satisfies $`0<a<L+2\le d_*`$. Lemma 3
therefore applies in its strict form. The leading Laurent coefficient
is multiplied by $`a-d_*\ne0`$, so the decay order stays exactly
$`d_*`$ throughout all remaining steps. Every numerator remains
real-rooted. Equation (20) proves that all finite zeros of $S$ are
real. Finally (14) puts every zero of $R$ on the unit circle, and
(5) proves theorem part 1.

There are $`|J|+2w=L-m`$ Euler factors in total. The noncancellation
statement of Lemma 3 consequently gives denominator $D^{L-m+1}=D^K$
for $S$, in agreement with the independent projective identity
(14). This also checks that no zero has been lost at a pole.

## 7. Audit summary and boundaries of the result

- The zeta object is the reduced, parameter-independent polynomial
  $`Z_W`$ of Chinen's 2006 note, not the unreduced $`P_{W,q}`$.
- All three kernel assertions hold for every integer $`m\ge2`$.
  No parity or congruence restriction is used.
- Both product families on p. 238 are covered with unbounded
  nonnegative integer exponents. The special identity
  $`g_m=f_m\Phi^m`$ provides an additional direct check on the second
  kernel family.
- Lemma 4 proves the needed shift location for every $w$; numerical
  evidence for finitely many residual polynomials is not used.
- Every integer Euler shift satisfies its current decay bound, every
  residual shift is strictly below the decay order, and both complex
  poles persist throughout the proof.
- The contour reduction has a rational primitive, and the homogeneous
  identity (14) accounts for both possible finite poles and the point
  at infinity.
- No claim is made here about simplicity of every final zeta root.
- No unresolved extremal $q=3/2$ assertion is used or proved.

### References and historical status

1. K. Chinen, *Formal weight enumerator のゼータ関数とその Riemann 予想*,
   RIMS Kôkyûroku **1476** (2006), 233–239. Conjecture 3.3 and Theorem
   3.2: p. 237; informal product assertions: p. 238; reduced normalization:
   p. 236. [Publisher PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1476-30.pdf).
2. I. Duursma, *Extremal weight enumerators and ultraspherical
   polynomials*, Discrete Mathematics **268** (2003), 103–127,
   [doi:10.1016/S0012-365X(02)00683-0](https://doi.org/10.1016/S0012-365X(02)00683-0).
   Its coefficient-transform framework motivates the common kernels;
   no unquoted result from it is required in this proof.
3. C. D. Long, *Duursma's Riemann hypothesis for extremal weight
   enumerators in the four classical Gleason rings*, working manuscript,
   source `../duursma-reference/duursma-extremal.tex` in the sibling
   checkout (path relative to this repository's root), Sections 2–4. This is
   the source of the circle/Euler approach rederived here; its main
   theorem is not a dependency of this note.

The exact 2006 conjecture and product observations were checked against
the publisher's scanned pages. Searches by title, conjecture number,
kernel formulas, and English/Japanese terminology did not identify a
later paper resolving the same full assertions. That limited literature
finding must not be promoted to an exhaustive novelty claim.
