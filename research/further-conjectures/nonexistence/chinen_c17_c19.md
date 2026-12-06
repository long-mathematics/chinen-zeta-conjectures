# Negative answers to Chinen's three irrational-parameter existence questions

**Complete proof with exact finite certificates — December 6, 2026**

Research developed with ChatGPT under the direction of Christopher D. Long. The arguments and certificates received independent internal mathematical and computational checks. No claim of external review or publication priority is made.

## 1. Statement and scope

The catalog labels C17, C18 and C19 refer to the three cases of Chinen's Problem 6.2(ii) [1]. They are existence questions, not conjectures asserting an affirmative answer.

For $`q>1`$, put $a=q-1$ and define

```math
G=x^2+ay^2,\qquad
\Phi_\ell(x,y)=\frac{(x+i\sqrt a\,y)^\ell+(x-i\sqrt a\,y)^\ell}{2}.
```

Consider the following pairs:

```math
(m,q)=(8,4+2\sqrt2),\quad
(10,2+2/\sqrt5),\quad
(12,8+4\sqrt3).
```

The negative part of the corresponding Chinen ring is

```math
\mathcal M_q^-=\Phi_m\,\mathbb C[G,\Phi_m^2].
```

Its members are even in $y$ and have negative MacWilliams symmetry

```math
W^{\sigma_q}(x,y)=
W\!\left(\frac{x+ay}{\sqrt q},\frac{x-y}{\sqrt q}\right)
=-W(x,y).
```

The harmonic expressions agree with Chinen's generators; see [2, Proposition 2.1]. A basis of the negative component in degree $n$ is

```math
H_\ell=G^{(n-\ell)/2}\Phi_\ell,\qquad
\ell=m,3m,5m,\ldots,\quad \ell\le n.
```

This follows by the triangular Chebyshev relations, for example
$`\Phi_{3m}=4\Phi_m^3-3G^m\Phi_m`$. There are no nonzero members below degree $m$, and every admissible degree is even.

The signs can also be checked directly: $`q=\sec^2(j\pi/m)`$ with
$(m,j)=(8,3),(10,3),(12,5)$. In the scaled coordinates the MacWilliams
map sends an angle $t$ to $`j\pi/m-t`$, so it sends every odd-multiple
harmonic $`\Phi_{(2r+1)m}`$ to its negative and fixes $G$.

**Theorem.** For each of the three displayed parameters, no normalized nonzero homogeneous $`W\in\mathcal M_q^-`$ satisfies the Riemann hypothesis for its Duursma zeta polynomial.

Normalization means that the coefficient of $x^n$ is one. The theorem includes arbitrary complex coefficients, all admissible degrees, every first weight, and nonextremal forms. Membership of the larger algebra $`\mathbb C[G,\Phi_m]`$ alone is insufficient: its positive-sign elements, including $G$, are outside the question.

The proof uses a common reduction to first weight two. C17 and C19 then follow from an elementary moment obstruction in every degree. C18 is covered by an analytic argument for $`n\ge100`$ and exact certificates for all 45 even degrees $`10\le n\le98`$. The finite verification is an essential part of this proof of C18.

## 2. Zeta identities and normalization

Write

```math
W(x,y)=x^n+\sum_{i=d}^n A_i x^{n-i}y^i,\qquad A_d\ne0.
```

The first weight $d$ is even and at least two. The zeta polynomial is defined by

```math
\frac{W(x,y)-x^n}{a}
=[T^{n-d}]
\frac{P(T)}{(1-T)(1-qT)}(y(1-T)+xT)^n.
\tag{1}
```

The established functional equation for negative symmetry is

```math
P(T)=-q^gT^{2g}P(1/(qT)),
\qquad
g=n/2+1-d,\qquad
\deg P=2g.
\tag{2}
```

These identities are valid for the formal enumerators under consideration [1,2].

We will use

```math
P(0)=\frac{A_d}{a\binom nd},\qquad P(1)=1.
\tag{3}
```

Here is a normalization check for the second equality. Negative symmetry gives
$W(1,1)=-q^{n/2}$. Setting $x=y=1$ in (1), and writing $N=n-d$, gives

```math
W(1,1)-1=q^{N+1}P(1/q)-P(1).
```

Equation (2) makes the right side equal to
$-(q^{n/2}+1)P(1)$, proving (3).

The RH condition is that every root of $P$ has modulus $q^{-1/2}$. Under RH, the root multiset is invariant under conjugation, because (2) preserves it under $`\alpha\mapsto1/(q\alpha)`$, which on the critical circle is complex conjugation. Consequently $P(1)=1$ forces the coefficients of $P$, and hence those of $W$, to be real.

Its leading coefficient is positive: at $T=1$, all real root factors are positive and nonreal root pairs contribute positive factors. Comparing extreme coefficients in (2) therefore gives

```math
P(0)<0.
\tag{4}
```

This sign will be used in the finite certificates.

## 3. Reduction to first weight two

Let $`d\ge4`$, and define the invariant Laplacian

```math
\Delta_q=\partial_x^2+a^{-1}\partial_y^2,\qquad
W^*=\frac{\Delta_qW}{n(n-1)}.
```

In the scaled coordinates $`X=x,Y=\sqrt a\,y`$, this is the ordinary Laplacian. It commutes with the orthogonal transformations defining the dihedral symmetry. Thus $`W^*`$ remains in $`\mathcal M_q^-`$.

Module preservation can be checked without a group-theoretic premise:
for odd $p$,

```math
\Delta_q(G^r\Phi_m^p)
=4r(r+mp)G^{r-1}\Phi_m^p
+p(p-1)m^2G^{r+m-1}\Phi_m^{p-2},
```

where terms with zero prefactors are omitted. Both remaining powers of
$`\Phi_m`$ are odd.

Since $`A_2=0`$, its leading coefficient is one. Its degree is $n-2$, and its first weight is $d-2$, with nonzero coefficient

```math
\frac{d(d-1)A_d}{a\,n(n-1)}.
```

Applying $`\Delta_q`$ to (1) gives

```math
P_{W^*}(T)=\frac{1-2T+qT^2}{a}P_W(T).
\tag{5}
```

The coefficient extraction index stays $n-d$. The right side has degree
$`n+4-2d\le n-d`$, so the uniqueness in the defining zeta identity applies.

The added roots are

```math
\frac{1\pm i\sqrt a}{q},
```

both on the critical circle. Therefore $`W^*`$ satisfies RH if and only if $W$ does.

Iteration produces a normalized RH member with first weight two and degree $n-d+2$. It remains nonzero in the same module and hence still has degree at least $m$. To prove the theorem, it suffices to exclude first-weight-two members in every admissible degree.

From now on, $d=2$, $D=n-2$, and $`p_0=P(0)\ne0`$.

## 4. Odd logarithmic moments

Taking coefficients of $x^{n-i}y^i$ in (1) gives

```math
\frac{A_i}{a\binom ni}
=[T^{i-2}]\frac{P(T)(1-T)^{i-1}}{1-qT}.
```

The formal substitution $T=v/(1+v)$ converts this into

```math
\frac{A_i}{a\binom ni}=[v^{i-2}]E(v),
\qquad
E(v)=\frac{P(v/(1+v))}{(1+v)(1-av)}.
\tag{6}
```

This substitution follows directly by expressing the coefficient as a residue and including its Jacobian.

Since the odd weights vanish, $`E(v)/p_0`$ has no odd terms through degree $n-3$. Its formal logarithm has the same property.

Let the zeta roots, with multiplicity, be $`\alpha_1,\ldots,\alpha_D`$, and put

```math
\beta_j=\alpha_j^{-1}-1.
```

Then

```math
\frac{E(v)}{p_0}
=\frac{\prod_{j=1}^{D}(1-\beta_jv)}
{(1+v)^{n-1}(1-av)}.
```

The odd coefficients of its formal logarithm give the exact identities

```math
\boxed{\sum_{j=1}^{n-2}\beta_j^k=a^k-(n-1),
\qquad k=1,3,\ldots,n-3.}
\tag{7}
```

Under RH, putting $`s=\sqrt q`$, the points $`\beta_j`$ lie on

```math
|\beta_j+1|=s.
\tag{8}
```

In particular, $`|\beta_j|\le s+1`$.

The two identities at $k=1,3$ only require $`A_3=A_5=0`$. The higher moments use the corresponding higher odd-weight vanishings.

## 5. Complete exclusions for C17 and C19

By (7) and (8),

```math
a^k\le(n-2)(s+1)^k+(n-1).
```

Since $a=(s-1)(s+1)$,

```math
\boxed{(s-1)^k\le n-2+\frac{n-1}{(s+1)^k}.}
\tag{9}
```

Suppose $`s>13/5`$ and $`n\ge8`$ is even. Set $k=n-3$. For every integer $`n\ge8`$,

```math
(8/5)^{n-3}>n-1,\qquad 3^{n-3}>n-1.
```

Both assertions follow by induction from $n=8$. For the first, the base comparison is $`32768/3125>7`$, and $`(8/5)(n-1)>n`$ for $`n\ge8`$.

The left side of (9) is therefore greater than $n-1$; its right side is less than $n-2+1=n-1$. This contradiction excludes every first-weight-two RH form with these parameters.

For C17,

```math
q=4+2\sqrt2>34/5>169/25,
```

using $`\sqrt2>7/5`$. Hence $`s>13/5`$, and all possible degrees are at least eight.

For C19,

```math
q=8+4\sqrt3>8>169/25,
```

so again $`s>13/5`$, and all possible degrees are at least twelve.

The first-weight reduction now proves the theorem for C17 and C19 in every degree. Neither of these cases requires finite computation.

## 6. C18: an analytic obstruction for every $`n\ge100`$

Fix

```math
q=2+2/\sqrt5,\quad a=q-1,\quad s=\sqrt q,\quad
t_*=\frac{\tan(\pi/20)}{\sqrt a}.
```

Every $`W\in\mathcal M_q^-`$ has the factor $`\Phi_{10}`$, and

```math
\Phi_{10}(1,t_*)=0.
```

Thus

```math
W(1,t_*)=0.
\tag{10}
```

We will show that RH forces $`|W(1,t_*)-1|<1`$ whenever $`n\ge100`$.

### 6.1 A logarithmic inequality on the root circle

For every $`\beta`$ satisfying $`|\beta+1|=s`$,

```math
\boxed{\log|\beta|
\ge-\frac1{20}-\frac49\,\mathrm{Re}\,\beta
+\frac1{96}\,\mathrm{Re}(\beta^3).}
\tag{11}
```

Here is the fixed, rigorous certificate for this elementary inequality. Write $`x=\mathrm{Re}\,\beta`$. Then

```math
-s-1\le x\le s-1,\quad
|\beta|^2=a-2x,\quad
\mathrm{Re}(\beta^3)=4x^3+6x^2-3ax.
```

The difference between the two sides of (11) is

```math
f(x)=\frac12\log(a-2x)+\frac1{20}
+\left(\frac49+\frac a{32}\right)x
-\frac{x^2}{16}-\frac{x^3}{24}.
```

The sign of $f'(x)$ is the sign of

```math
N(x)=72x^3+(72-36a)x^2-(256+54a)x+128a+9a^2-288,
```

because $N(x)=288(a-2x)f'(x)$ and $`a-2x>0`$.

Exact rational sign checks isolate the three roots of $N$ in

```math
(-2.238881,-2.238880),\quad
(-0.036875,-0.036874),\quad
(2.222968,2.222970).
```

These terminating decimals denote exact rational endpoints. The third root lies outside the domain. The possible minima are the two domain endpoints and the first stationary point.

The accompanying verifier uses the rational parameter intervals

```math
1.894427190999915<a<1.894427190999916,
```

```math
1.701301616704079<s<1.701301616704080.
```

Their validity is checked by squaring. At all possible minima it proves

```math
f(x)>1/400.
```

For reference, its rigorous lower enclosures are above $0.04848$ at the left endpoint, $0.0026899$ at the stationary minimum, and $0.0032795$ at the right endpoint.

The logarithm enclosures use

```math
\log y=2\sum_{r=0}^{M-1}\frac{z^{2r+1}}{2r+1}+R_M,
\qquad z=\frac{y-1}{y+1},
```

for $`y\ge1`$, with

```math
0\le R_M\le
\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
```

For $`0<y<1`$, inversion and $`\log y=-\log(1/y)`$ give the enclosure. All calculations establishing (11) use rational arithmetic.

### 6.2 Exponential smallness of the constant coefficient

The moments (7) at $k=1,3$ give

```math
\sum_j\beta_j=a-(n-1),\qquad
\sum_j\beta_j^3=a^3-(n-1).
```

Set

```math
L=\frac{553}{1440},\qquad
C_0=\frac{125}{288}-\frac{4a}{9}+\frac{a^3}{96}.
```

Summing (11) gives

```math
\sum_j\log|\beta_j|\ge L(n-2)+C_0.
\tag{12}
```

Also, $P(1)=1$ and the root factorization yield

```math
|p_0|=\prod_j|\beta_j|^{-1}.
```

Consequently

```math
|p_0|\le e^{-L(n-2)-C_0}.
\tag{13}
```

### 6.3 A bound on the zeta polynomial

The vanishing of $`A_3`$ gives $`p_1=(2-q)p_0`$, hence

```math
\sum_j\alpha_j^{-1}=q-2.
```

For $`|T|=\rho`$, RH and the arithmetic-geometric mean inequality give

```math
\begin{aligned}
\prod_j|1-T/\alpha_j|^2
&\le\left(1+q\rho^2+\frac{2\rho(q-2)}{D}\right)^D,\\[0pt]
|P(T)|
&\le |p_0|(1+q\rho^2)^{D/2}
\exp\!\left(\frac{\rho(q-2)}{1+q\rho^2}\right).
\end{aligned}
\tag{14}
```

The first line follows by averaging the squared moduli of the $D$ factors. The second uses $`(1+u)^D\le e^{Du}`$.

### 6.4 Contradiction at the forced zero

Take $`\rho=1/3<1/q`$, which is valid because $`q<3`$. Applying Cauchy's coefficient estimate to (1), at $(x,y)=(1,t)$, gives

```math
|W(1,t)-1|
\le
\frac{a\,\max_{|T|=\rho}|P(T)|}
{(1-\rho)(1-q\rho)}
\,\rho^2(1+2t)^n,
\qquad 0<t<1.
```

Indeed, $`|t+(1-t)T|\le t+(1-t)\rho`$, and the extraction index is $n-2$.

Put

```math
A=1+q/9,\qquad
B=e^{-L}\sqrt A\,(1+2t_*),
```

```math
C=\frac{a\rho^2}{(1-\rho)(1-q\rho)A}
\exp\!\left(2L-C_0+\frac{\rho(q-2)}A\right).
```

Combining (13) and (14) gives

```math
|W(1,t_*)-1|\le CB^n.
\tag{15}
```

The exact rational tail certificate verifies

```math
C<34,\qquad B<193/200,\qquad
34(193/200)^{100}<1.
\tag{16}
```

The trigonometric bound is elementary:

```math
t_*<1120/9679<29/250,
```

using $`\pi<22/7`$, $`\sin u<u`$, $`\cos u>1-u^2/2`$, and $`\sqrt a>11/8`$. The verifier also proves
$`e^{-L}\sqrt A<7831/10000`$, which implies the asserted bound for $B$. Exponential enclosures use Taylor sums with geometric bounds for the positive remainder.

Thus (15) is strictly less than one for every $`n\ge100`$, contradicting (10). This excludes every first-weight-two RH form in the infinite tail.

## 7. C18: exact certificates for the complete finite prefix

It remains to consider the 45 even degrees

```math
n=10,12,\ldots,98.
```

For one such degree, write

```math
P(T)=\sum_k p_kT^k,\qquad h=n/2-2,
```

and define

```math
\mathcal F_W(X)=\sum_{k=0}^h p_ks^{-k}U_{h-k}(X),
```

where $`U_j`$ is the Chebyshev polynomial of the second kind. The negative functional equation gives

```math
P(u/s)=(1-u^2)u^h\mathcal F_W\!\left(\frac{u+u^{-1}}2\right).
\tag{17}
```

This follows from

```math
(1-u^2)u^hU_{h-k}((u+u^{-1})/2)
=u^k-u^{2h+2-k}.
```

Under RH, all roots of $`\mathcal F_W`$ lie in $`[-1,1]`$. Its leading coefficient is $`2^h p_0<0`$. Hence

```math
D_r(W):=\frac{\mathcal F_W^{(r)}(1)}{2^r r!}\le0
\qquad(r\ge0).
\tag{18}
```

Indeed, $`\mathcal F_W(1+v)`$ is a negative scalar times a product of factors $`v+(1-\xi_j)`$, with $`1-\xi_j\ge0`$.

For every one of the 45 degrees, the data provide positive numbers
$`\lambda_r\in\mathbb Q(s)`$, with finite support $`S_n`$, satisfying the exact identity

```math
\boxed{\sum_{r\in S_n}\lambda_rD_r(W)=-p_0(W)}
\tag{19}
```

on the entire homogeneous negative space.

The left side of (19) would be nonpositive under RH, and its right side would be strictly positive. Thus every candidate is excluded.

### Exact verification and coverage

The basis used in each degree is

```math
H_\ell=G^{(n-\ell)/2}\Phi_\ell,\qquad
\ell=10,30,50,\ldots,\quad\ell\le n.
```

Verifying (19) on this basis proves it for all coefficients, including arbitrary normalized real combinations. The reality consequence in Section 2 covers complex candidates.

The field is represented as

```math
\mathbb Q[s]/(5s^4-20s^2+16),
```

using the unique root $`s\in(1.7,1.71)`$. Every multiplier is stored as an exact rational coefficient vector in the basis $1,s,s^2,s^3$.

The verifier reconstructs the zeta coefficients directly:

```math
p_k=
\sum_{\substack{i\ge2\\i\ {\mathrm{even}}}}
\frac{A_i}{a\binom ni}
\left[\binom{k+1}{i-1}-q\binom{k}{i-1}\right],
\tag{20}
```

with out-of-range binomial coefficients zero. It computes (18) through the identity

```math
D_r(W)=
\sum_{k=0}^h p_ks^{-k}
\binom{h-k+r+1}{2r+1}.
```

It also checks the independent formula

```math
p_0(H_\ell)=\frac{n-\ell^2}{n(n-1)}
```

on every basis vector.

All identities are checked exactly in the quartic quotient; positivity is checked by rational interval evaluation at the isolated real embedding. The verifier enforces the complete degree list, so omitted degrees cannot silently pass.

The final run establishes:

- **45 degrees**, covering every even $`n=10,\ldots,98`$;
- **125 exact field identities**, one per harmonic basis vector;
- **125 strictly positive multiplier certificates**;
- the independent constant-coefficient formula on all 125 basis vectors.

The exact data and a readable support table accompany this note. Floating-point optimization was used only to discover supports; it is not used in verification.

## 8. Completion, reproducibility and audit

For C18 there are no nonzero negative members below degree ten. Section 7 excludes every first-weight-two member in degrees 10 through 98, and Section 6 excludes every such member in degrees at least 100. Section 3 then excludes every higher first weight.

Combined with Section 5, this proves the theorem for all three rings.

This proof has no remaining hypothesis about endpoint signs, root support, extremality, or unbounded degree. The finite certificates and elementary logarithmic inequality are exact certificates included with the proof, not unverified numerical observations.

The final package contains:

- this complete proof;
- a standard-library Python verifier and exact data for the entire finite prefix;
- a standard-library Python verifier for the logarithmic inequality and tail constants;
- the two successful verification logs;
- the readable certificate support table;
- a SHA-256 manifest.

Run the two verification commands listed in the package README. They use Python 3's standard library only. Validation checks remain active under optimized Python. Decimal output is explanatory; every mathematical comparison used in verification is rational.

The proof was internally reviewed independently: the moment argument, differential descent, the tail inequalities, and the finite-certificate logic were checked separately. The packaged verifiers were then run independently. This is a completed internally audited argument with a computer-assisted component for C18; it has not undergone external review.

The earlier radial and low-dimensional exclusion arguments remain useful partial theorems, but are not premises of this streamlined complete proof.

## 9. References

[1] K. Chinen, *Divisible formal weight enumerators and extremal polynomials not satisfying the Riemann hypothesis*, Discrete Mathematics **342** (2019), no. 12, article 111601. DOI: [10.1016/j.disc.2019.111601](https://doi.org/10.1016/j.disc.2019.111601). Preprint: *Construction of divisible formal weight enumerators and extremal polynomials not satisfying the Riemann hypothesis*, [arXiv:1709.03380v2](https://arxiv.org/pdf/1709.03380v2). Problem 6.2(ii), printed page 16, is the question resolved here.

[2] N. Kaneko and M. Yamagishi, *On the Riemann hypothesis for a certain family of formal weight enumerators*, Kyushu Journal of Mathematics **76** (2022), no. 2, 441–450. DOI: [10.2206/kyushujm.76.441](https://doi.org/10.2206/kyushujm.76.441); [publisher PDF](https://www.jstage.jst.go.jp/article/kyushujm/76/2/76_441/_pdf/-char/en). Proposition 2.1 supplies the harmonic generator formula, and equation (2.1) records the zeta functional equation. Their primitive-generator classification does not itself decide arbitrary members of the rings.
