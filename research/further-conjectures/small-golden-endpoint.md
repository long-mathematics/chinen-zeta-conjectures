# C28: excluding the positive exceptional pair in every degree

Research date: December 6, 2026 (America/New_York).

**Status: a stronger partial result, not a complete RH proof.** For the
negative-sign extremals at $`q=6-2\sqrt5`$, the positive critical-circle
zero is simple and there are no positive real off-circle zeros, in every
degree. The ten cases below the differential reduction satisfy RH by
exact Sturm certificates. In every other degree, the only possible
failure of RH is one **negative** real reciprocal pair. The remaining
negative-endpoint condition is reduced below to an explicit comparison
of moments of a positive measure; that comparison is not proved.

The original assertion is C28 in the
[literature inventory](literature-status.md), from Chinen's RIMS
Kokyuroku 2148 report, §5, internal p. 9
([primary PDF](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf)).
No assertion at $q=3/2$ is used or investigated.

## 1. Exact endpoint reduction

Put

```math
 b=\sqrt5,\quad s=b-1,\quad q=s^2=6-2b,\quad a=q-1,
 \quad \phi=\frac{1+b}{2},\quad
 \kappa=\frac{100a}{q}=\frac{25(5-b)}2.
```

The forms are

```math
 G=x^2+ay^2,\qquad
 F=x^5-10ax^3y^2+5a^2xy^4,\qquad
 A=x^4y-2ax^2y^3+\frac{a^2}{5}y^5.
```

Let $W$ be the unique normalized extremal in
$`F\mathbb R[G,A^2]`$ of degree
$n=5+10k+2r$, where $`k\ge0`$ and $`0\le r\le4`$.
The [sharp bound](dihedral-bounds.md) gives first weight $d=2k+2$ and
$`A_d<0`$. The complex module has the same normalized extremals, by
uniqueness and the real triangular coefficient construction. For $`k\ge2`$, put

```math
 m=2k-3,\qquad L=10k+2r,\qquad N=L-2m=6k+2r+6.
```

The [small-parameter reduction](small-parameter-rh-attempts.md) gives

```math
 (5a^2\partial_x^4\partial_y-10a\partial_x^2\partial_y^3
    +\partial_y^5)W
 =A^mFG^r(\alpha G^5+\beta A^2),
 \quad \alpha=(d)_5 A_d<0,
```

where $`(d)_5`$ is a falling factorial. Set
$`\lambda=-\beta/(100a\alpha)`$ and define

```math
 U(z)=1+bz+z^2,\qquad V(z)=1+\phi z+z^2,
 \qquad C(z)=F(1+z/s,z/s),
```

```math
 \mathcal F(z)=((1+z)U(z))^mV(z)^rC(z)
 \{V(z)^5-\kappa\lambda z^2(1+z)^2U(z)^2\},
```

```math
 R(z)=\sum_{j=0}^N
 \frac{[z^j]\mathcal F(z)}{\binom L{m+j}}z^j.
 \tag{1}
```

Direct factorization of the differential symbol gives

```math
 R(z)=cE(z)P(z/s),\qquad
 E(z)=(1+z)(z^2-3z+1),\qquad c<0. \tag{2}
```

Here $P$ is the zeta polynomial. The scalar sign follows from
$`R(0)>0`$ and $`P(0)<0`$. The two off-circle roots of $E$ are
$`(3\pm\sqrt5)/2`$, and its third root is $-1$.
The preceding reduction bounds the number of off-circle roots of $R$
by four and therefore that of $P$ by two, with multiplicities.

The polynomial $Q(z)=P(z/s)$ is real and anti-reciprocal of odd degree.
It has the forced root $1$, and $Q(z)/(z-1)$ is reciprocal with positive
leading coefficient. A nonreal off-circle root would require a quartet.
Since $E(1)=-2$ and $E'(-1)=5$, the two strict inequalities

```math
 R'(1)>0,\qquad R'(-1)>0 \tag{3}
```

are equivalent respectively to $`Q'(1)>0`$ and $`Q(-1)<0`$.
They exclude the possible positive and negative real reciprocal pair,
respectively. Indeed, a positive reciprocal pair contributes a negative
factor at $1$, whereas a negative pair contributes a negative factor at
$-1$; all other unit-circle conjugate factors are positive there.

## 2. The two beta integrals

For $u=t(1-t)$ define

```math
 v_\pm(u)=1-(2\mp\phi)u,
 \quad b_+(u)=u(1+(b-2)u),
 \quad b_-(u)=u(1-(2+b)u),
```

```math
 c_+(u)=1+\frac{5b-7}{4}u+\frac{5b-11}{4}u^2,
 \qquad
 c_-(u)=(1-5u)\left(1-\frac{5(1+b)}4u\right).
```

The harmonic identities are

```math
 F(1-t+t/s,t/s)=(1-2t)c_+(u),\qquad
 F(1-t-t/s,-t/s)=c_-(u). \tag{4}
```

At the negative endpoint the odd factor comes instead from
$(1+z)^m$: its homogeneous specialization is $(1-2t)^m$, with $m$ odd.
In both cases the full homogeneous integrand is antisymmetric under
$`t\mapsto1-t`$. The beta integral and Euler's homogeneous identity,
followed by integration by parts exactly as in
[the negative-sector proof](negative-q43-rh.md#2-the-endpoint-derivative-identity) at $q=4/3$,
give

```math
 \frac{\varepsilon R'(\varepsilon)}{L+1}
 =-\frac{L+2}{2}I_\varepsilon. \tag{5}
```

Explicitly,

```math
 I_+=\int_0^1(1-4u)c_+(u)b_+(u)^m v_+(u)^r
       \{v_+(u)^5-\kappa\lambda b_+(u)^2\}\,dt. \tag{6}
```

If
$`f(u)=b_-(u)\sqrt{1-4u}`$, changing from $t$ to $u$ in the other
integral gives the particularly useful identity

```math
 I_-=2\int_0^{1/4} f(u)^m c_-(u)v_-(u)^r
       \{v_-(u)^5-\kappa\lambda f(u)^2\}\,du. \tag{7}
```

The sign of $f$ is retained in (7); $m$ is odd.

## 3. A uniform residual bound

In this section use a separate coefficient variable $t$ and write

```math
 G(t)=1+at,\qquad B(t)=(1-t)(1-\gamma t),
 \qquad \gamma=9-4\sqrt5=\frac{a^2}{5}.
```

The exact residual coefficient is

```math
 \lambda=\frac{\mathcal N}{100D}
    -\frac{\mathcal A}{100aD}Q_{k,r}, \tag{8}
```

```math
 D=(k-1)(2k-1),\quad \mathcal A=(k+2)(2k+3),
```

```math
 \mathcal N=400k^2+150kr+350k+20r^2+45r+145,
```

```math
 Q_{k,r}=
 \frac{[t^{k+2}]G(t)^{9-r}B(t)^{-2k-5}}
 {[t^{k+1}]G(t)^{4-r}B(t)^{-2k-3}}.
```

For a derivation, the residue formula for the extremal first gives
$`A_{d+2}/A_d=Q_{k,r}+a(r-19-4k)`$. The next coefficient of the
differential identity then gives

```math
 \frac\beta\alpha
 =\frac{(d+2)(d+1)}{(d-3)(d-4)}\frac{A_{d+2}}{A_d}
 -\frac{10a(n-d)(n-d-1)}{(d-3)(d-4)}-a(r+1-4k),
```

which simplifies to (8).

We have the uniform bounds

```math
 1<\lambda<\frac52\qquad(k\ge20). \tag{9}
```

Here are explicit coefficient estimates proving them. Set
$`C_0=G^{4-r}B^{-2k-3}`$, $`F_0=G^5B^{-2}`$ and $`c_j=[t^j]C_0`$.
Convolution with $(1-t)^{-2k-3}$ gives

```math
 \frac{c_{j-1}}{c_j}\le\frac{j}{2k+j+2},
 \qquad
 \frac{c_{k+2-j}}{c_{k+2}}\le\rho^j,
 \quad\rho=\frac{k+2}{3k+4}<\frac7{20}.
```

For $`h_j=[t^j]B^{-2k-3}`$,
$`(j+1)h_{j+1}\le(j+(2k+3)(1+\gamma))h_j`$.
For example, this follows by comparing coefficients in
$(1-t)(B^{-2k-3})'$; the coefficients after the constant term in
$`\gamma(1-t)/(1-\gamma t)`$ are nonpositive.
Convolving with the nonnegative polynomial $G^{4-r}$ of degree at most
four, and using $`\gamma<3/50`$, gives

```math
 \frac{c_{k+2}}{c_{k+1}}
 <\frac{156k+9}{50(k-2)}<4.
```

Since $`a<53/100`$, a rational evaluation gives $`F_0(7/20)<6`$.
Consequently $`0<Q_{k,r}<24`$. As $`a>1/2`$, (8) implies
$`\lambda>(\mathcal N-48\mathcal A)/(100D)>1`$; the last numerator
after subtracting $100D$ is

```math
104k^2+(150r+314)k+20r^2+45r-243>0.
```

For the upper bound, $`\lambda<\mathcal N/(100D)`$ and $`\mathcal N`$
is largest at $r=4$. On writing $k=20+x$,

```math
 250D-\mathcal N\big|_{r=4}=100x^2+2300x+5605>0.
```

## 4. The positive endpoint is now settled

For $`k\ge20`$, $`m\ge37`$. The following rational bounds follow from
$`447/200<\sqrt5<56/25`$:

```math
 \kappa>34,\quad \frac{23}{100}<b-2<\frac6{25},
 \quad 1\le c_+(u)<\frac43,\quad v_+(u)^r>\frac12.
```

On $`u\le9/50`$, $`b_+(u)<19/100`$. On $`u\ge9/50`$,
$`b_+(u)>187/1000`$ and $`34(187/1000)^2>1`$, so the bracket in (6) is
negative. On the smaller central region $`u\ge6/25`$,
$`b_+(u)>253/1000`$ and $`34(253/1000)^2-1>1`$, so that bracket is
less than $-1$. Its weighted length is

```math
 \int_{2/5}^{3/5}(1-2t)^2\,dt=\frac1{375}.
```

It follows that

```math
 I_+<\frac43\left(\frac{19}{100}\right)^m
       -\frac1{750}\left(\frac{253}{1000}\right)^m<0,
```

because $`(190/253)^{37}<1/1000`$. Equation (5) proves $`R'(1)>0`$
uniformly for $`k\ge20`$.

The [exact verifier](verify_small_golden_endpoint.py) completes every
remaining case. For $k=0,1$, it independently constructs the ten zeta
polynomials, removes the forced factor, and uses Sturm sequences over
$`\mathbb Q(\sqrt5)`$ to certify all 100 zeta zeros on the critical circle.
For $`2\le k<20`$, it certifies $`R'(1)>0`$ in all 90 residue classes,
using exact ordered-field arithmetic. Thus the exclusion of the positive
real reciprocal pair has **no finite-degree gap**.

## 5. The remaining condition is a positive-measure comparison

Write $`v=v_-`$, $`c=c_-`$ and put

```math
 Z(u)=\frac{f(u)^2}{v(u)^5}.
```

Two exact polynomial identities are

```math
 Z'(u)=\frac{2u(1-(2+\sqrt5)u)c(u)}{v(u)^6},
 \qquad
 c(u)^2+\frac\kappa4 f(u)^2=v(u)^5. \tag{10}
```

Consequently $Z$ has four monotone inverse branches on the successive
intervals

```math
 [0,1/5],\quad [1/5,\sqrt5-2],\quad
 [\sqrt5-2,(\sqrt5-1)/5],\quad
 [(\sqrt5-1)/5,1/4].
```

Each branch has range $`[0,4/\kappa]`$, with orientations $+,-,+,-$.
For an interior value $Z$, denote the four inverse images by
$`u_1(Z)<u_2(Z)<u_3(Z)<u_4(Z)`$. Put

```math
 \Psi_J(u)=v(u)^J\sqrt{1-4u},\qquad
 D_J(Z)=\Psi_J(u_1)-\Psi_J(u_2)+\Psi_J(u_3)-\Psi_J(u_4).
```

For $`J>0`$, $`\Psi_J`$ is strictly decreasing. Therefore
$`D_J(Z)>0`$ on the open interval. Substituting (10) into (7), preserving
the four orientations and using $m=2k-3$, gives

```math
 \boxed{
 I_-=\int_0^{4/\kappa}
 Z^{k-2}D_{5k+r+1}(Z)(1-\kappa\lambda Z)\,dZ.
 } \tag{11}
```

Both moments in the following ratio are finite and strictly positive.
The missing endpoint sign is therefore exactly

```math
 \boxed{
 \kappa\lambda<
 \frac{\displaystyle\int_0^{4/\kappa}Z^{k-2}D_{5k+r+1}(Z)\,dZ}
      {\displaystyle\int_0^{4/\kappa}Z^{k-1}D_{5k+r+1}(Z)\,dZ}.
 } \tag{12}
```

No proof of (12) for every $`k\ge2`$ and $`0\le r\le4`$ is supplied.
The elementary bound (9) is insufficient to establish it. In particular,
neither numerical endpoint signs nor an unproved saddle asymptotic is
used to assert RH. C28 remains partially solved, with its possible
exceptional zeros narrowed to a single negative real reciprocal pair.

## Verification

Run

```sh
uv run --with python-flint==0.9.0 research/further-conjectures/verify_small_golden_endpoint.py
```

Besides the finite completion in Section 4, the verifier checks (4) and
(10) as exact polynomial identities, all rational comparisons used in
the uniform positive-endpoint proof, and ten independently constructed
differential residual and zeta-transform identities. It deliberately
does not claim to verify the unresolved comparison (12). Its successful
output is archived in [logs/small-golden-endpoint.txt](logs/small-golden-endpoint.txt).
