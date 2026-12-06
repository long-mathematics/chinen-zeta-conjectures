# C28: all-degree RH for the negative small-golden extremals

Research date: December 6, 2026 (America/New_York).

## The theorem

Put

```math
q=6-2\sqrt5,\quad a=q-1,\quad s=\sqrt q=\sqrt5-1,
```

```math
G=x^2+ay^2,\qquad
F_5=x^5-10ax^3y^2+5a^2xy^4,\qquad
A_5=x^4y-2ax^2y^3+\frac{a^2}{5}y^5.
```

**Theorem.** Every normalized extremal in

```math
F_5\mathbb R[G,A_5^2],\qquad
n=5+10k+2r,\quad k\ge0,\quad 0\le r\le4,
```

satisfies RH: all its zeta zeros have modulus $q^{-1/2}$.
The assertion is unchanged over $`\mathbb C`$, because the normalized
extremal is unique and its triangular construction has real coefficients.

This completes C28, the negative-sign $`q=6-2\sqrt5`$ observation in
Chinen's RIMS Kokyuroku 2148 report, §5, internal p. 9
([primary report](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2148-13.pdf)).
The preceding [endpoint note](small-golden-endpoint.md) proves the positive
endpoint in every degree and reduces the other endpoint to a positive-measure
comparison. The present note proves that remaining comparison. Its analytic
part covers every $`k\ge500`$, and exact certificates cover $`2\le k<500`$.
The ten cases $k=0,1$ are separately certified by exact Sturm counts.

The new ingredient is a positive beta-moment representation of the residual
coefficient, together with an explicit integration-by-parts certificate for
the endpoint integral. The residual bound is centered at the exact value
for which the endpoint bracket vanishes at its dominant critical point.
A degree-dependent correction is controlled explicitly.

## 1. The established reduction and the remaining integral

The [small-parameter reduction](small-parameter-rh-attempts.md) proves the
first weight $d=2k+2$, the sign $`A_d<0`$, and at most two off-circle zeta
zeros for $`k\ge2`$. In the coordinate $z=sT$, the real zeta polynomial
$Q(z)=P(z/s)$ is anti-reciprocal of odd degree. It has a forced zero at
$1$. The [previous endpoint theorem](small-golden-endpoint.md) proves
$`Q'(1)>0`$ in every degree. Consequently a failure of RH can only be a
negative real reciprocal pair. It suffices to prove $`Q(-1)<0`$.

Here is the exact integral used below. Write

```math
\alpha=2+\sqrt5,\quad \beta=\frac{5+\sqrt5}{2},\quad
\kappa=\frac{25(5-\sqrt5)}2,
```

```math
b(u)=u(1-\alpha u),\qquad
v(u)=1-\beta u,\qquad
c(u)=(1-5u)\left(1-\frac{5(1+\sqrt5)}4u\right),
```

```math
\mathcal F(u)=b(u)^2(1-4u),\qquad m=2k-3.
```

The residual scalar $`\lambda=\lambda_{k,r}`$ is specified in §2. Define

```math
I(\lambda)=2\int_0^{1/4}b(u)^m(1-4u)^{m/2}c(u)v(u)^r
                   \{v(u)^5-\kappa\lambda\mathcal F(u)\}\,du. \tag{1}
```

The differential transform $R$ in the previous note satisfies

```math
R'(-1)=\frac{(L+1)(L+2)}2I(\lambda),\qquad L=10k+2r,
```

and $`R'(-1)>0`$ is equivalent to $`Q(-1)<0`$. Thus we must prove
$`I(\lambda)>0`$.

We will also use a monotonicity already supplied by the positive-measure
reduction. Put

```math
M_1=\int_0^{1/4}b(u)^m(1-4u)^{m/2}c(u)v(u)^r\mathcal F(u)\,du.
```

Although its displayed integrand changes sign, **$`M_1>0`$**. Indeed, in the
notation of [the preceding note, §5](small-golden-endpoint.md#5-the-remaining-condition-is-a-positive-measure-comparison),

```math
2M_1=\int_0^{4/\kappa}Z^{k-1}D_{5k+r+1}(Z)\,dZ>0.
```

Consequently $`I(\lambda)`$ is strictly decreasing in $`\lambda`$. An upper
bound for $`\lambda`$ can therefore be substituted into (1).

## 2. A uniform upper bound for the residual scalar

Set

```math
\lambda_0=1+\frac{\sqrt2}{2},\qquad
 e_r=\frac{33+17\sqrt2+r(6+4\sqrt2)}{16}+\frac1{10},
\qquad
\Lambda_{k,r}=\lambda_0+\frac{e_r}{k-2}. \tag{2}
```

We prove

```math
\lambda_{k,r}<\Lambda_{k,r}\qquad(k\ge500). \tag{3}
```

### 2.1 Rational coefficient normalization

The residual formula from the previous note is

```math
\lambda=\frac{\mathcal N-\mathcal A\mathcal Q}{100D},\qquad
D=(k-1)(2k-1),\qquad \mathcal A=(k+2)(2k+3),
```

```math
\mathcal N=400k^2+150kr+350k+20r^2+45r+145,
```

```math
\mathcal Q=
\frac{[t^{k+2}](1+t)^{9-r}(1-2t+t^2/5)^{-2k-5}}
     {[t^{k+1}](1+t)^{4-r}(1-2t+t^2/5)^{-2k-3}}. \tag{4}
```

To obtain (4), rescale the coefficient variable in the previous formula
by $a$. Its two denominator factors satisfy
$`(1+\gamma)/a=2`$ and $`\gamma/a^2=1/5`$, where
$`\gamma=9-4\sqrt5`$. In particular, $`\lambda`$ is rational.

### 2.2 A positive beta measure bounds the coefficient ratio

For $`\nu=2k+3`$, let

```math
h_j=[t^j](1-2t+t^2/5)^{-\nu},\qquad r_j=h_j/h_{j-1}.
```

All $`h_j`$ are positive. Put $`a_\pm=1\pm2/\sqrt5>0`$, let
$X$ have the beta distribution with parameters $`(\nu,\nu)`$, and put
$`Y=a_+X+a_-(1-X)`$. Expanding the binomial and evaluating beta moments gives

```math
\mu_j:=\mathbb E(Y^j)=\frac{j!}{(2\nu)_j}h_j. \tag{5}
```

Thus $`\mu_j^2\le\mu_{j-1}\mu_{j+1}`$ by Cauchy--Schwarz. In particular,
for $`j\ge2`$,

```math
r_{j-1}\le r_j
\frac{j(j+2\nu-2)}{(j-1)(j+2\nu-1)}. \tag{6}
```

Logarithmic differentiation of the generating function gives

```math
jr_j=2(j+\nu-1)-\frac{j+2\nu-2}{5r_{j-1}}.
```

Combining this with (6), and taking $j=k$, gives

```math
k^2r_k^2-(6k^2+4k)r_k+k^2-1\le0,
```

and hence

```math
r_k\le\frac{3k+2+\sqrt{8k^2+12k+5}}k.
```

The same coefficient recurrence at $j=k+1$ simplifies exactly to
$`r_{k+1}=6-1/r_k`$. Define

```math
U_k=3+2\sqrt2+\frac{2+3\sqrt2/2}{k}+\frac{\sqrt2}{16k^2},
\qquad \overline R_k=6-U_k^{-1}.
```

The square of
$`2\sqrt2k+3\sqrt2/2+\sqrt2/(16k)`$ exceeds $8k^2+12k+5$ by
$`3/(8k)+1/(128k^2)>0`$. It follows that

```math
0<R:=r_{k+1}<\overline R_k<6. \tag{7}
```

### 2.3 Five explicit increasing rational functions

The quantity in (4) reduces to a linear-fractional expression in $R$.
Write

```math
\lambda=L_r(R)=\frac{a_r(k)R+b_r(k)}{D(c_r(k)R+d_r(k))}.
```

The coefficient table is:

| $r$ | $`a_r`$ | $`b_r`$ | $`c_r`$ | $`d_r`$ |
|---:|---|---|---|---|
| 0 | $500k^3+500k^2+155k+29$ | $-3500k^3-3800k^2-1275k-225$ | $50(20k+13)$ | $-50(120k+81)$ |
| 1 | $-2(50k^2+45k+7)$ | $-2(500k^3+600k^2+265k+69)$ | $25(10k+7)$ | $-25(70k+51)$ |
| 2 | $100k^2+160k+63$ | $100k^2+40k+27$ | $0$ | $200$ |
| 3 | $2(50k^2+95k+51)$ | $-20k-8$ | $25$ | $25$ |
| 4 | $350k^2+805k+539$ | $-50k^2-125k-78$ | $100$ | $0$ |

For $`k\ge7`$, these formulas follow by expanding the two powers of $1+t$ in (4),
using the coefficient recurrence, and using twice the contiguous identity

```math
h_j^{(\nu+1)}=
\frac{5(j+1)h_{j+1}^{(\nu)}-(j+2\nu)h_j^{(\nu)}}{8\nu}. \tag{8}
```

The smallest coefficient index in that derivation is $k-7$. The verifier
checks all five identities symbolically with indeterminate $k$ and $R$,
and checks the cases $`2\le k\le6`$ directly against the original residual
formula (indeed, the direct comparisons continue through $k=9$).
The denominators have no zero for $`0<R<6`$, $`k>1`$.
The five determinants $`a_rd_r-b_rc_r`$ are respectively

```math
\begin{aligned}
&400(5k+2)(5k+3)(5k+4)(10k+3),\\[0pt]
&500(2k+1)(5k+3)(5k+4)(10k+7),\\[0pt]
&200(10k+7)(10k+9),\\[0pt]
&250(k+1)(10k+11),\\[0pt]
&100(5k+6)(10k+13).
\end{aligned}
```

Thus every $`L_r`$ is strictly increasing. It remains to check
$`L_r(\overline R_k)<\Lambda_{k,r}`$. This last step is a polynomial
certificate over $`\mathbb Q(\sqrt2)`$. Write the difference as a quotient,
replace $k$ by $500+X$, and expand numerator and denominator. **Every
coefficient of both polynomials is strictly positive.** Their respective
degrees are $(7,8),(7,8),(4,5),(6,7),(6,7)$, a total of 75 positive
coefficients. The exact coefficient lists are recorded in
[small-golden-rh-certificates.json](small-golden-rh-certificates.json), and
are regenerated and checked by the verifier. This proves (3) for the
whole half-line $`k\ge500`$; it is not a finite sample of values of $k$.

## 3. An integration-by-parts certificate for the endpoint

We now prove $`I(\Lambda_{k,r})>0`$ for every $`k\ge500`$.
The two roots of

```math
U(u)=1-(6+2\alpha)u+10\alpha u^2
```

are

```math
u_0=\frac{5+\sqrt5-\sqrt{10}}{10\alpha},\qquad
u_1=\frac{5+\sqrt5+\sqrt{10}}{10\alpha}.
```

They satisfy $`0<u_0<3/20<u_1`$, and

```math
\mathcal F'=2bU,
\qquad U=10\alpha(u-u_0)(u-u_1),
\qquad v(u_0)^5-\kappa\lambda_0\mathcal F(u_0)=0. \tag{9}
```

Define

```math
B_0=v^5-\kappa\lambda_0\mathcal F,\qquad
H_r=\frac{cv^rB_0}{2U},
```

```math
\tau_r=10^{-6}(15235,9934,6477,4223,2754)_r,
\qquad
h_r=H_r+\tau_r\frac{u-u_0}{u_1-u}. \tag{10}
```

The apparent singularity of $`H_r`$ at $`u_0`$ is removable by (9).
The only remaining possible pole of $`h_r`$ is $`u_1>3/20`$; thus $`h_r`$ is
smooth throughout the interval where it is used.

Put

```math
w_k=\mathcal F^{k-2}\sqrt{1-4u},
\qquad
p_{k,r}=(k-2)bcv^rB_0-\kappa e_rbcv^r\mathcal F. \tag{11}
```

Then $`(k-2)I(\Lambda_{k,r})/2=\int_0^{1/4}w_kp_{k,r}\,du`$.
A direct differentiation gives

```math
\frac{(w_k\mathcal Fh_r)'}{w_k}
=\mathcal Fh_r'+\left((k-1)\mathcal F'
                   -\frac{2\mathcal F}{1-4u}\right)h_r.
```

Using (9)--(10), the difference is

```math
p_{k,r}-\frac{(w_k\mathcal Fh_r)'}{w_k}=bq_{k,r}, \tag{12}
```

where

```math
\begin{aligned}
q_{k,r}={}&20\alpha\tau_r(k-2)(u-u_0)^2-2Uh_r
-b(1-4u)h_r'+2bh_r-\kappa e_r\mathcal Fcv^r.
\end{aligned} \tag{13}
```

Two exact certificates are used:

```math
q_{500,r}(u)>\frac1{10000}\quad(0\le u\le3/20),
\qquad h_r(3/20)>0. \tag{14}
```

Here is a completely algebraic specification of the first certificate.
Set $`D_1=u_1-u`$ and

```math
J_r=-\frac{cv^r}{20\alpha}\frac{B_0}{u-u_0}
                  +\tau_r(u-u_0),
\qquad h_r=J_r/D_1.
```

The quotient $`B_0/(u-u_0)`$ is a polynomial. Therefore

```math
\begin{aligned}
\mathcal P_r(u)={}&-2UJ_rD_1-b(1-4u)(J_r'D_1+J_r)+2bJ_rD_1\\[0pt]
&-\kappa e_r\mathcal Fcv^rD_1^2
+498\cdot20\alpha\tau_r(u-u_0)^2D_1^2-\frac{D_1^2}{10000}
\end{aligned} \tag{15}
```

is a polynomial of degree $9+r$, and equals
$`D_1^2(q_{500,r}-1/10000)`$. On each of the 30 rational intervals
$`[j/200,(j+1)/200]`$, $`0\le j<30`$, **all its Bernstein coefficients are
strictly positive**. There are 1,800 such positive coefficients across
the five residues. The polynomial coefficient lists are in the certificate
JSON; the verifier constructs (15) independently and checks every sign.
The same exact arithmetic verifies $`J_r(3/20)>0`$.

For clarity, the conversion being certified is elementary. If
$`\mathcal P_r(l+(h-l)t)=\sum_{j=0}^n a_jt^j`$, its Bernstein coefficients
in degree $n$ are

```math
B_i=\sum_{j=0}^i a_j\frac{\binom ij}{\binom nj},\qquad 0\le i\le n.
```

Positivity of all $`B_i`$ proves positivity on the closed interval.
All computations lie in $`\mathbb Q(\sqrt2,\sqrt5)`$. Signs are certified
by rational interval evaluation in the primitive element
$`\sqrt2+\sqrt5`$, using integer-square-root bounds with denominator
$10^{30}$. No floating-point sign decision is made.

Equation (13) now extends (14) to every $`k\ge500`$, because

```math
q_{k,r}-q_{500,r}=20\alpha\tau_r(k-500)(u-u_0)^2\ge0. \tag{16}
```

Integrate (12) on $`[0,3/20]`$. The boundary term at zero vanishes:
$`w_k\mathcal F`$ has a factor $u^{2k-2}$ and $`h_r`$ is bounded there.
The other boundary term is positive by (14). Since $`b\ge0`$ throughout
this interval,

```math
\int_0^{3/20}w_kp_{k,r}\,du
>\frac1{10000}\int_0^{3/20}w_kb\,du. \tag{17}
```

## 4. The remaining tail is exponentially smaller

On $`9/100\le u\le1/10`$, the exact polynomial inequalities give

```math
\mathcal F(u)>\frac{99}{50000},\qquad
b(u)>\frac1{20},\qquad
\sqrt{1-4u}>\frac34.
```

The interval has length $1/100$. Thus (17) is greater than

```math
\frac3{80000000}\left(\frac{99}{50000}\right)^{k-2}. \tag{18}
```

On the remaining interval $`3/20\le u\le1/4`$,

```math
0\le\mathcal F(u)<\frac3{2500},\quad
|b(u)|<\frac1{16},\quad |c(u)|\le1,\quad 0<v(u)\le1.
```

The polynomial inequalities for $`\mathcal F`$ and $b$ are certified by
Bernstein coefficients on rational subintervals. The bound on $c$ follows
because both its displayed linear factors have absolute value at most
one on $`[0,1/4]`$. Also $`\kappa\lambda_0<60`$ and
$`\kappa e_r<250`$ for all five residues. Therefore, using (11),

```math
|p_{k,r}|\le\frac{67}{1000}(k-2)+\frac3{160}<\frac{k}{10}.
```

The last strict inequality holds at $k=500$ and thereafter, since its
left-hand slope is $`67/1000<1/10`$.

Since the tail interval has length $1/10$, its absolute contribution is
less than

```math
\frac{k}{100}\left(\frac3{2500}\right)^{k-2}. \tag{19}
```

At $k=500$ the exact rational comparison is

```math
5\left(\frac{20}{33}\right)^{498}<\frac3{80000000}.
```

Moreover $`(k+1)20/(33k)<1`$ for every $`k\ge500`$. Since
$(3/2500)/(99/50000)=20/33$, (18) exceeds (19) for every $`k\ge500`$.
This proves $`I(\Lambda_{k,r})>0`$. The monotonicity in §1 and (3) now give

```math
I(\lambda_{k,r})>I(\Lambda_{k,r})>0
\qquad(k\ge500,\ 0\le r\le4). \tag{20}
```

## 5. The exact finite completion

For $`2\le k<500`$ the verifier checks (1) directly over
$`\mathbb Q(\sqrt5)`$, using a short moment recurrence rather than
constructing the full high-degree zeta polynomial.

Let $m=2k-3$ and

```math
\beta_j=\int_0^{1/4}u^j(1-4u)^{k-3/2}\,du,
\qquad
\frac{\beta_{j+1}}{\beta_j}
=\frac{j+1}{4(j+k+1/2)}.
```

Normalize the signed moments by the strictly positive number $`\beta_m`$:

```math
\mu_j=\frac1{\beta_m}\int_0^{1/4}
 u^{m+j}(1-\alpha u)^m(1-4u)^{k-3/2}\,du.
```

The two initial values $`\mu_0,\mu_1`$ are finite binomial sums, evaluated
exactly. Integration by parts with the cubic
$`u(1-\alpha u)(1-4u)`$ gives

```math
\alpha(4j+20k-18)\mu_{j+2}
=\{(\alpha+4)j+4\alpha(k-1)+12k-10\}\mu_{j+1}
 -(j+2k-2)\mu_j. \tag{21}
```

All required moments have $`j\le11`$. The verifier uses them to compute

```math
M_0/\beta_m=\sum_j[u^j](cv^{r+5})\mu_j,
\qquad
M_1/\beta_m=\sum_j[u^j](c\mathcal Fv^r)\mu_j,
```

and certifies $`M_0-\kappa\lambda M_1>0`$ in all **2,490** cases.
Signs in this quadratic field are decided by rational comparisons and
squaring, with the signs of the two terms retained.

As independent consistency checks, ten cases $k=2,3$, all $r$, compare
the complete differential transform with the moment result and verify

```math
R'(-1)=(L+1)(L+2)(M_0-\kappa\lambda M_1)
```

as an exact identity, including its scalar normalization. The residual
coefficient formulas are also compared with the preceding construction.
For $k=0,1$, exact Sturm counts certify all 100 zeta zeros of the ten
initial polynomials. These initial cases do not rely on the two-exception
bound, whose range starts at $k=2$.

The finite completion and (20) prove the missing negative endpoint in
all degrees. Combined with the established positive endpoint and
exceptional-zero bound, they prove the theorem.

## Reproducibility and dependencies

Run

```sh
uv run --with python-flint==0.9.0 --with sympy==1.14.0 \
  research/further-conjectures/verify_small_golden_rh_completion.py
```

The [verifier](verify_small_golden_rh_completion.py) checks the symbolic
coefficient identities, all uniform polynomial certificates, the tail
comparisons, the finite prefix, and the small-case Sturm counts. The
[certificate data](small-golden-rh-certificates.json) contain exact
polynomial coefficients; they are recomputed and compared in the default
run. The [run log](logs/small-golden-rh-completion.txt) records the results.

The proof uses the preceding [positive-endpoint and positive-measure
reduction](small-golden-endpoint.md), the [uniform differential and
exceptional-zero theorem](small-parameter-rh-attempts.md), and the
[sharp extremal bound](dihedral-bounds.md). The positive beta distribution
in (5), Cauchy--Schwarz, the recurrence identities, and the integration
by parts above are derived here; no asymptotic expansion is a premise of
the proof. Numerical exploration was used only to select the rational
constants in (10), after which every required inequality was certified
exactly.
