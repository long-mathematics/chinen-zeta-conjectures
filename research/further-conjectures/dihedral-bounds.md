# Sharp first-weight bounds in dihedral polynomial modules

Research date: December 5, 2026 (America/New_York).

This note gives an all-degree algebraic argument. Its consequences include the
full negative-sign `q=4/3` bound, the six bounds requested in Chinen's
Problem 6.2(i), and the odd-degree `q=6+2 sqrt(5)` bound in Problem 4.2.
The literature inventory separately records whether these conclusions were
already available in subsequent publications. This note makes no novelty
claim on the basis of an unsuccessful search.

## 1. A theorem independent of MacWilliams invariance

Fix a real number `a>0` and an integer `ell>=3`. Define homogeneous real forms

```math
 G(x,y)=x^2+ay^2,
```

```math
 F(x,y)=\sum_{h=0}^{\lfloor\ell/2\rfloor}
 (-1)^h\binom\ell{2h}a^h x^{\ell-2h}y^{2h},
```

```math
 A(x,y)=\sum_{h=0}^{\lfloor(\ell-1)/2\rfloor}
 \frac{(-1)^h}{\ell}\binom\ell{2h+1}
 a^h x^{\ell-2h-1}y^{2h+1}.
```

Equivalently, `F=Re(x+i sqrt(a)y)^ell` and
`A=Im(x+i sqrt(a)y)^ell/(ell sqrt(a))`. In particular,

```math
 F^2+\ell^2aA^2=G^\ell. \tag{1}
```

For `epsilon=0,1`, let

```math
 \mathcal M_\epsilon=F^\epsilon\mathbb C[G,F^2]
 =F^\epsilon\mathbb C[G,A^2].
```

**Theorem 1.** Write an admissible positive degree as

```math
 n=\epsilon\ell+2\ell k+2r,
 \qquad k\ge0,\quad 0\le r<\ell.
```

Among homogeneous `W` in `M_epsilon` with `W(1,0)=1`, the largest first
positive `y`-exponent is exactly

```math
 d=2k+2. \tag{2}
```

There is exactly one such extremal polynomial. Its coefficient at `y^d` is
positive when `epsilon=0`, and negative when `epsilon=1`.

The degree-zero constant in `M_0` is excluded because it has no first positive
weight. No assumption about nonnegative coefficients of `W` is made.

### Proof

Put `t=y^2`, after setting `x=1`, and use the same letters for the
specializations of `G,F`. Write `A(1,y)=yB(t)`. Then

```math
 B(t)=\prod_{h=1}^{\lfloor(\ell-1)/2\rfloor}
 \left(1-a\cot^2\!\frac{h\pi}{\ell}\,t\right). \tag{3}
```

Indeed, with `theta=arctan(sqrt(a t))`, the positive roots are precisely
`t=tan^2(h pi/ell)/a` for `0<h<ell/2`, and `B(0)=1`. These exhaust its degree.
Thus every coefficient of `B(t)^(-s)` is strictly positive for every
positive integer `s`. The assumption `ell>=3` ensures that at least one
factor is present.

Set

```math
 z=\frac{tB(t)^2}{G(t)^\ell}=t+O(t^2),\qquad N=\ell k+r.
```

The homogeneous basis of `M_epsilon` shows that every normalized candidate
has the form

```math
 W(1,y)=F(t)^\epsilon G(t)^N H(z(t)),
 \qquad \deg H\le k,\quad H(0)=1. \tag{4}
```

Its basis elements have successively distinct lowest powers `t^j`, so this
representation is unique. There is a unique formal inverse `t=t(z)`. Let

```math
 C(z)=F(t(z))^{-\epsilon}G(t(z))^{-N}
 =\sum_{j\ge0}c_jz^j.
```

Cancelling the coefficients at `t,...,t^k` is equivalent to taking
`H(z)=sum_(j=0)^k c_j z^j`. For this unique choice,

```math
 W(1,y)=1-c_{k+1}t^{k+1}+O(t^{k+2}). \tag{5}
```

It remains to prove `c_(k+1)!=0`. The crucial elementary identity is

```math
 \frac{dz}{dt}=\frac{B(t)F(t)}{G(t)^{\ell+1}}. \tag{6}
```

For example, writing `t=tan^2(theta)/a` gives
`z=sin^2(ell theta)/(ell^2 a)` and verifies (6). Since both sides are
rational functions, this verification on a positive interval proves the
identity identically.

For `epsilon=1`, formal residue substitution cancels `F` exactly:

```math
\begin{aligned}
c_j
 &=\mathrm{Res}_{t=0}\,
 \frac1{F(t)G(t)^N}\,z(t)^{-j-1}z'(t)\,dt\\[0pt]
 &=[t^j]\,G(t)^{\ell j-N-1}B(t)^{-2j-1}.
\end{aligned} \tag{7}
```

Consequently,

```math
 c_{k+1}=[t^{k+1}]
 G(t)^{\ell-r-1}B(t)^{-2k-3}>0. \tag{8}
```

Here `ell-r-1>=0`, so `G^(ell-r-1)` has nonnegative coefficients and
positive constant term, while the other factor has strictly positive
coefficients by (3).

For `epsilon=0`, the Lagrange inversion formula instead gives, for `j>=1`,

```math
 c_j=-\frac{Na}{j}[t^{j-1}]
 G(t)^{\ell j-N-1}B(t)^{-2j}.
```

At `j=k+1`, therefore,

```math
 c_{k+1}=-\frac{Na}{k+1}[t^k]
 G(t)^{\ell-r-1}B(t)^{-2k-2}<0, \tag{9}
```

because the positive-degree assumption gives `N>0`. Equations (5), (8),
and (9) prove existence, uniqueness, the sharp bound, and the signs.
Every other normalized candidate has a nonzero earlier coefficient, so the
argument bounds all candidates, not only the constructed one. QED.

## 2. Differential transport of extremals

Define

```math
 \Delta_a=\partial_x^2+a^{-1}\partial_y^2.
```

**Theorem 2.** For `epsilon=0,1`, let `k>=1` and
`n=epsilon ell+2ell k`. If `W` is the unique normalized extremal in
`M_epsilon` of degree `n`, then

```math
 W^*=\frac{\Delta_a W}{n(n-1)} \tag{10}
```

is the unique normalized extremal in the same module of degree `n-2`.
If in addition `W` is a MacWilliams eigenpolynomial for `q=1+a`, then its
zeta polynomial and that of `W^*` satisfy

```math
 P^*(T)=\left(T^2+\frac{(1-T)^2}{a}\right)P(T). \tag{11}
```

Under this additional invariance hypothesis, `W` satisfies RH if and only
if `W^*` does.

### Proof

The operator preserves the indicated modules. This can be checked directly:
with powers that occur in a homogeneous basis,

```math
 \Delta_a(G^sF^p)
 =4s(s+p\ell)G^{s-1}F^p
  +p(p-1)\ell^2G^{s+\ell-1}F^{p-2}. \tag{12}
```

Terms with zero prefactors are omitted. This follows from harmonicity of
`F` for `Delta_a`, Euler homogeneity, and
`(partial_x F)^2+a^(-1)(partial_y F)^2=ell^2 G^(ell-1)`.

By Theorem 1, `d=2k+2>=4`. The normalized derivative retains leading
coefficient one and first positive weight `d-2=2k`, with coefficient

```math
 \frac{a^{-1}d(d-1)}{n(n-1)}A_d\ne0.
```

There is no contribution from `partial_x^2` at this first weight.
The target degree is

```math
 n-2=\epsilon\ell+2\ell(k-1)+2(\ell-1),
```

so Theorem 1 makes it the unique extremal there.

Apply `Delta_a/(n(n-1))` to the coefficient identity defining `P`.
The linear form `xT+y(1-T)` contributes the multiplier in (11), and the
coefficient index stays the same because
`(n-2)-(d-2)=n-d`. MacWilliams covariance implies
`deg P=n+2-2d`, so the multiplied polynomial has degree
`n+4-2d<=n-d`, using `d>=4`. It is therefore within the defining degree
bound, and uniqueness proves (11). Without the MacWilliams hypothesis the
same calculation gives the identity only modulo `T^(n-d+1)`; we do not
assert the full zeta identity in that generality.
Its extra factor has zeros

```math
 T=\frac{1\pm i\sqrt a}{1+a},
 \qquad |T|=(1+a)^{-1/2}.
```

Thus its zeros are exactly on the critical circle, proving the equivalence.
QED.

## 3. Application to Chinen's questions

For the dihedral cases one has
`q=sec^2(j pi/ell)` and `a=q-1`. In the scaled coordinates
`u=x, v=sqrt(a)y`, put `theta=j pi/ell`. The MacWilliams reflection is
the matrix `[[cos(theta),sin(theta)],[sin(theta),-cos(theta)]]`
(its reflection axis has angle `theta/2`), and it sends `F` to
`(-1)^j F`. Thus the following specializations match the
original rings and signs (the generators also agree by their explicit
binomial expansions).

| Original question | Parameters | Consequence of Theorem 1 |
|---|---|---|
| Negative-sign `q=4/3` full bound, remark after Example 4.3 | `ell=6, j=1, epsilon=1` | `d<=2 floor((n-6)/12)+2`, sharply in every admissible degree |
| Problem 6.2(i), `q=4+-2 sqrt(2)` | `ell=8, j=1,3, epsilon=1` | `d<=2 floor((n-8)/16)+2`, sharply |
| Problem 6.2(i), `q=2+-2/sqrt(5)` | `ell=10, j=1,3, epsilon=1` | `d<=2 floor((n-10)/20)+2`, sharply |
| Problem 6.2(i), `q=8+-4 sqrt(3)` | `ell=12, j=1,5, epsilon=1` | `d<=2 floor((n-12)/24)+2`, sharply |
| Problem 4.2, odd-degree `q=6+2 sqrt(5)` | `ell=5, j=2, epsilon=1` | `d<=2 floor((n-5)/10)+2`, sharply |

The signs in the last row require care: `F` is MacWilliams invariant there,
but the odd-degree sector of `C[G,F]` is exactly `F C[G,F^2]`. Thus
`epsilon` denotes the parity of the power of `F`, not automatically the
MacWilliams sign.

For `q=4/3`, Theorem 2 gives exactly the conjectural degree transport in the
remark after Example 4.7:

```math
 12k+6\longrightarrow12k+4,\qquad
 P^*(T)=(4T^2-6T+3)P(T).
```

Theorems 1 and 2 concern first weights and differential transport. They do
not establish all-degree RH in any of the irrational-parameter rings.

## 4. An all-degree obstruction in the odd invariant sector

**Corollary 3.** Every odd-degree normalized extremal in
`C[x^2+(5+2 sqrt(5))y^2, F_5]`, with `q=6+2 sqrt(5)`, fails RH.
Its zeta polynomial has a positive real zero `beta>1` and its reciprocal
partner `alpha=1/(q beta)<1/q`.

More generally, the same conclusion holds for every normalized extremal
in `F_ell C[G,F_ell^2]` whenever `F_ell` is MacWilliams invariant for
the parameter `q=1+a>1`.

### Proof

For a normalized MacWilliams eigenpolynomial with sign `sigma=+-1` and
first weight `d>=2`, the defining zeta identity and functional equation
give

```math
 P(1)=1,\qquad
 P(0)=\frac{A_d}{(q-1)\binom nd},\qquad
 [T^M]P=\sigma q^{M/2}P(0),\quad M=n+2-2d. \tag{13}
```

For completeness, the first normalization can be derived without a
positivity assumption on the weight coefficients. Take residues of

```math
 \frac{P(T)(y(1-T)+xT)^n}
 {(1-T)(1-qT)T^{n-d+1}}\,dT
```

at `0,1,1/q,infinity`. The residues at zero and infinity are respectively
`(W-x^n)/(q-1)` and
`-(W-sigma ((x+(q-1)y)/sqrt(q))^n)/(q-1)`; the latter follows by the
substitution `T=1/(qS)` and the functional equation. Summing residues,
the coefficient of `x^n` in the basis consisting of `x^n` and
`(x+(q-1)y)^n` is `P(1)-1`, and must vanish. This proves (13).

Theorem 1 gives `A_d<0` throughout the indicated odd-power module. When
the MacWilliams sign is positive, (13) makes both the constant and leading
coefficients of `P` negative. As `P(1)=1`, the intermediate value theorem
gives a real zero `beta>1`. The functional equation gives its reciprocal
partner below `1/q`. Both lie off the critical circle.

At `q=6+2 sqrt(5)`, the generator has `ell=5,j=2`, hence positive
MacWilliams sign. Every odd-degree homogeneous element in `C[G,F_5]`
belongs to the odd-power module. This proves the stated corollary. QED.

This does not decide Chinen's existence Problem 4.3 for arbitrary
nonextremal polynomials, or for all even-degree polynomials.
That broader question is now settled separately by
[the sharp parameter obstruction](golden-invariant-nonexistence.md): the
quadratic generator is the only normalized RH member at this parameter.

## Primary source locations

- K. Chinen, *On some families of divisible formal weight enumerators and
  their zeta functions*, arXiv:1709.03396v1 (2017), remarks after Examples
  4.3 and 4.7, printed pp. 18–19.
  <https://arxiv.org/pdf/1709.03396>
- K. Chinen, *Construction of divisible formal weight enumerators and
  extremal polynomials not satisfying the Riemann hypothesis*,
  arXiv:1709.03380v2 (2018), Problem 6.2(i), printed p. 16.
  <https://arxiv.org/pdf/1709.03380>
- K. Chinen, *Extremal invariant polynomials not satisfying the Riemann
  hypothesis*, arXiv:1709.03389v1 (2017), Problem 4.2, printed p. 8.
  <https://arxiv.org/pdf/1709.03389>

The companion verifier checks the identities and extremal constructions
over exact rational polynomial rings. These checks supplement the proofs;
no finite computation is used as a substitute for the universal argument.
