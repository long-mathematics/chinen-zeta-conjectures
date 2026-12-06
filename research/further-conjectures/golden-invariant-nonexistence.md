# A sharp parameter obstruction and the golden-ratio existence question

Research date: December 6, 2026 (America/New_York).

This note resolves C13, Chinen's Problem 4.3 in [1], including its
nonconstant-zeta interpretation. The result is a consequence of a more
general sharp obstruction for polynomials divisible by two. The proof
extends the odd logarithmic moment argument in
[the C17--C19 nonexistence note](nonexistence/chinen_c17_c19.md) to both
parities of the degree and to either MacWilliams sign. It does not use
extremality, coefficient positivity, or finite root computations.

## 1. The theorem and the answer to C13

Put

```math
 q_0=4+2\sqrt3=(1+\sqrt3)^2.
```

**Theorem 1 (sharp upper parameter obstruction).** Let $`q>q_0`$, and let
$W$ be a normalized homogeneous polynomial of positive degree, with
arbitrary complex coefficients, such that

```math
 W(x,y)=x^n+\sum_{i=d}^n A_i x^{n-i}y^i,
 \qquad A_d\ne0,
 \qquad W(x,-y)=W(x,y),
```

and

```math
 W^{\sigma_q}=\varepsilon W,
 \qquad \varepsilon\in\{1,-1\},
 \qquad
 \sigma_q=\frac1{\sqrt q}
 \begin{pmatrix}1&q-1\\1&-1\end{pmatrix}.
```

Then $W$ satisfies RH if and only if

```math
 W(x,y)=x^2+(q-1)y^2.
```

Its zeta polynomial is the constant $1$. In particular, no such
polynomial with a nonconstant zeta polynomial satisfies RH, and no
negative-sign polynomial satisfies RH.

The strict parameter threshold is best possible: at $`q=q_0`$, the
polynomial $(x^2+(q-1)y^2)^2$ has the nonconstant zeta polynomial

```math
 P(T)=\frac{(\sqrt q\,T-1)^2}{3},
```

which satisfies RH. This example establishes sharpness of the threshold;
the theorem makes no complete classification claim at its boundary.

**Corollary 2 (complete classification for C13).** Put

```math
 q=6+2\sqrt5,
 \qquad a=q-1,
 \qquad G=x^2+ay^2,
 \qquad
 \Phi_5=x^5-10ax^3y^2+5a^2xy^4.
```

Among all normalized homogeneous positive-degree members of
$`\mathbb C[G,\Phi_5]`$, the only one satisfying RH is $G$ itself.
Consequently Chinen's existence question has exactly the quadratic
constant-zeta example under its literal wording, and has a negative
answer when a nonconstant zeta polynomial is required. This covers both
parities, nonextremal forms, all first weights, and arbitrary complex
coefficients.

Indeed, [1, Theorem 2.2] identifies this ring as the simultaneous
invariant ring for $`\sigma_q`$ and $`y\mapsto-y`$. Also
$`6+2\sqrt5>4+2\sqrt3`$, so Theorem 1 applies.

Degree-zero constants are outside the normalized positive-degree
enumerator definition used here: they have no first positive weight and
no zeta polynomial under that definition.

## 2. Zeta identities and degree

Write $`a=q-1>0`$ and $`s=\sqrt q`$. The defining zeta identity is

```math
 \frac{W(x,y)-x^n}{a}
 =[T^{n-d}]
 \frac{P(T)(xT+y(1-T))^n}{(1-T)(1-qT)}. \tag{1}
```

The first weight $d$ is even and at least two. The MacWilliams functional
equation, with its indicated eigenvalue, is

```math
 P(T)=\varepsilon q^{D/2}T^D P\left(\frac1{qT}\right),
 \qquad D=n+2-2d. \tag{2}
```

For the positive sign this is [1, (1.3) and the paragraph following it];
the same covariance gives the negative sign, as used in
[the preceding nonexistence proof](nonexistence/chinen_c17_c19.md#2-zeta-identities-and-normalization).
The exponent $D$ is an integer, including when $n$ is odd. No
integrality of $D/2$ is needed.

Taking the first nonzero weight in (1) gives

```math
 p_0:=P(0)=\frac{A_d}{a\binom nd}\ne0. \tag{3}
```

Equation (2) therefore gives

```math
 \deg P=D\ge0,
 \qquad n\ge2d-2. \tag{4}
```

These facts hold for arbitrary complex coefficients. The argument below
does not need to deduce that the coefficients are real under RH.

## 3. Descent to first weight two

Suppose $`d\ge4`$. Define

```math
 \Delta_q=\partial_x^2+a^{-1}\partial_y^2,
 \qquad W^*=\frac{\Delta_qW}{n(n-1)}.
```

In the coordinates $X=x$, $`Y=\sqrt a\,y`$, the operator is the ordinary
Laplacian and $`\sigma_q`$ is the orthogonal matrix
$`s^{-1}\left(\begin{smallmatrix}1&\sqrt a\\\sqrt a&-1\end{smallmatrix}\right)`$.
Thus $`\Delta_q`$ commutes with the MacWilliams action. It also preserves
evenness in $y$. Since $`A_2=0`$, $`W^*`$ is normalized, retains the sign
$`\varepsilon`$, has degree $n-2$, and has first weight $d-2$, whose
coefficient is

```math
 \frac{d(d-1)A_d}{a\,n(n-1)}\ne0.
```

Applying this operator to (1), with coefficient index $n-d$ unchanged,
gives

```math
 P_{W^*}(T)=\frac{1-2T+qT^2}{a}P_W(T). \tag{5}
```

The candidate on the right has degree
$`n+4-2d\le n-d`$ because $`d\ge4`$; uniqueness in (1) therefore identifies
it with the zeta polynomial of $`W^*`$. The two added roots are
$`(1\pm i\sqrt a)/q`$, both of modulus $q^{-1/2}$. Hence $`W^*`$ satisfies
RH if and only if $W$ does.

After $(d-2)/2$ steps, a hypothetical RH polynomial becomes a normalized
RH polynomial with first weight two and degree

```math
 n'=n-d+2.
```

By (4), if the original $`d\ge4`$, then

```math
 n'\ge d\ge4. \tag{6}
```

This inequality is essential: a higher-first-weight polynomial cannot
descend to the quadratic constant-zeta exception.

## 4. Odd root moments in both degree parities

Now suppose $d=2$. Then $D=n-2$. Extracting the coefficient of
$x^{n-i}y^i$ from (1), and substituting $T=v/(1+v)$ in the coefficient
residue, gives

```math
 \frac{A_i}{a\binom ni}=[v^{i-2}]E(v),
 \qquad
 E(v)=\frac{P(v/(1+v))}{(1+v)(1-av)}. \tag{7}
```

Let $`\alpha_1,\ldots,\alpha_D`$ be the roots of $P$, counted with
multiplicity, and put $`\beta_j=\alpha_j^{-1}-1`$. By (3), no $`\alpha_j`$
is zero. We have the formal identity

```math
 \frac{E(v)}{p_0}
 =\frac{\prod_{j=1}^{n-2}(1-\beta_jv)}
 {(1+v)^{n-1}(1-av)}. \tag{8}
```

Evenness of $W$ makes all odd coefficients of $`E(v)/p_0`$ vanish through
the largest odd integer $`k\le n-2`$. The same is true of its formal
logarithm, whose constant term is zero. Taking those logarithmic
coefficients in (8) yields

```math
 \boxed{\quad
 \sum_{j=1}^{n-2}\beta_j^k=a^k-(n-1)
 \quad(1\le k\le n-2,\ k\text{ odd}).
 \quad} \tag{9}
```

In particular the last available moment is $k=n-3$ for even $n$, and
$k=n-2$ for odd $n$. The odd-degree extension uses the zero coefficient
$`A_n`$ when $n$ is odd; it does not assume an additional nonzero weight.

Under RH, $`|\alpha_j^{-1}|=s`$, so $`|\beta_j+1|=s`$ and
$`|\beta_j|\le s+1`$. Equation (9) gives

```math
 a^k\le(n-2)(s+1)^k+(n-1),
```

or equivalently

```math
 \boxed{\quad
 (s-1)^k\le n-2+\frac{n-1}{(s+1)^k}.
 \quad} \tag{10}
```

No sign restriction on $`p_0`$ or on a coefficient of $W$ is involved.

## 5. Excluding every degree above two

Assume $`q>q_0`$, so $`s-1>\sqrt3`$.

First let $`n\ge5`$ and choose the largest odd $`k\le n-2`$. If $n=5$,
then $k=3$ and

```math
 (s-1)^k>3\sqrt3>5>n-1.
```

For every integer $`n\ge6`$,

```math
 3^{(n-3)/2}>n-1. \tag{11}
```

The base case is $`3\sqrt3>5`$, which follows from $`27>25`$.
The induction step follows from $`\sqrt3(n-1)>n`$ for $`n\ge6`$;
after squaring, its difference is
$`3(n-1)^2-n^2=2(n-6)^2+18(n-6)+39>0`$.
Since $`k\ge n-3`$, (11) again gives $`(s-1)^k>n-1`$.
Also $`(s+1)^k>(s-1)^k>n-1`$. Therefore the left side of (10) is
greater than $n-1$ and its right side is less than $n-1$, a
contradiction. This excludes every $`n\ge5`$.

For $n=3,4$, the first moment in (9) gives

```math
 \sum_{j=1}^{n-2}\alpha_j^{-1}
 =\sum_j\beta_j+(n-2)=q-2.
```

Consequently RH would require

```math
 q-2\le(n-2)\sqrt q\le2\sqrt q. \tag{12}
```

But $`q>4+2\sqrt3`$ is exactly the condition
$`q-2>2\sqrt q`$ for $`q>1`$. This excludes both remaining degrees.

Thus every first-weight-two RH polynomial has $n=2$. In that degree
$`W=x^2+A_2y^2`$; invariance under $`\sigma_q`$ forces $`A_2=a`$ and
$`\varepsilon=1`$, or equivalently (1)--(3) with the functional equation
give $P=1$ and $W=G$. Direct substitution verifies $`P_G=1`$.
Equation (6) excludes all first weights $`d\ge4`$. This proves
Theorem 1 and its corollary.

Finally, direct use of (1) gives, for every $`q>1`$,

```math
 P_{G^2}(T)=\frac{1+(2-q)T+qT^2}{3}. \tag{13}
```

At $`q=q_0`$, $`q-2=2\sqrt q`$, giving the displayed square and proving
sharpness. At the particular golden parameter,
$`s=1+\sqrt5`$ and $`P_{G^2}(1/s)=-2/(3s)<0`$, an additional direct
check on the smallest excluded even degree.

## 6. Verification and limits of the result

The accompanying
[exact verifier](verify_golden_invariant_nonexistence.py) checks the
zeta normalization and functional equations on homogeneous bases of the
golden invariant ring, the odd logarithmic moments in both parities by
independent Newton sums, and differential transport for examples with
first weight greater than two. It also checks the low-degree formula and
the exact algebraic comparisons used by the all-degree induction.

Those finite checks audit the identities and the parity issue; they are
not premises replacing the uniform proof. No numerical approximation of
a root is used. The theorem does not settle the signed Type III or the
small-parameter negative-sign extremal RH assertions, whose parameters
are below $`q_0`$. The two excluded $q=3/2$ extremal RH conjectures are not
used or investigated here.

## References

1. K. Chinen, *Extremal invariant polynomials not satisfying the Riemann
   hypothesis*, [arXiv:1709.03389v1](https://arxiv.org/pdf/1709.03389v1)
   (2017), especially (1.3), Theorem 2.2, and Problem 4.3 on printed p. 8.
   Published in *Applicable Algebra in Engineering, Communication and
   Computing* **30** (2019), 275--284. The problem numbering here is
   checked against the cited preprint.
2. This project, [*Negative answers to Chinen's three irrational-parameter
   existence questions*](nonexistence/chinen_c17_c19.md), December 6,
   2026, Sections 2--5. The present proof extends its Laplacian and
   odd-moment argument to the positive sign and to odd degree, and
   improves the universal parameter threshold to its sharp value.
