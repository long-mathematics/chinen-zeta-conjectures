# A proof of the determinant–Chebyshev recurrence

Research date: December 5, 2026 (America/New_York).

This supplies a complete all-degree proof of Conjecture 6.1 recorded by Koji
Chinen and attributed there to Masakazu Yamagishi. It establishes the identity
independently of the unresolved literature-priority question about Yamagishi’s
2022 article. See `literature-status.md`, item C15, for that qualification.

Primary original source: K. Chinen, *Construction of divisible formal weight
enumerators and extremal polynomials not satisfying the Riemann hypothesis*,
[arXiv:1709.03380v2](https://arxiv.org/pdf/1709.03380v2), printed p. 16.
The coefficient matrix is defined on printed p. 5.

### Statement

Define

```math
A(n,q)_{\nu i}=\binom{2n-2i}{\nu}
 +q^{n-\nu}\binom{2n-2i}{2n-\nu},\qquad 0\leq\nu,i\leq n,
```

with out-of-range binomial coefficients interpreted as zero.
Let `D_n(q)=det A(n,q)` and let `T_s` be the Chebyshev
polynomial of the first kind. Then, for every `n>=0`,

```math
D_n(q)=2^{n+1}(-1)^{n(n+1)/2}
       \prod_{s=1}^n q^{s/2}T_s(q^{-1/2}). \tag{A1}
```

Each individual expression `q^(s/2)T_s(q^(-1/2))` is a polynomial in `q`,
so (A1) is a polynomial identity, including at `q=0` by continuation. In
particular `D_0=2`, `D_1=-4`, and

```math
D_n(q)=2(-1)^nq^{n/2}T_n(q^{-1/2})D_{n-1}(q),\qquad n\ge1. \tag{A2}
```

Thus it proves Chinen's recorded Conjecture 6.1, whose stated range is `n>=2`.
This is a derivation of the identity, not a claim that it was previously
unproved: the full text of Yamagishi's later paper has not been checked.

### 1. Interpret the matrix as a projection followed by coefficient extraction

It suffices initially to take real `q>1`. Put

```math
a=q-1,\quad \cos\theta=q^{-1/2},\quad
\sin\theta=\sqrt a/\sqrt q,\quad N=\frac{n(n+1)}2.
```

Let `V_tau` be the space of real homogeneous forms of degree `2n` that are even
in `y`, with ordered basis

```math
m_i=x^{2n-2i}y^{2i},\qquad 0\le i\le n.
```

Let `sigma=sigma_q` act by substitution, and let `E` extract the coefficients
of `t^0,...,t^n` after setting `(x,y)=(1+t,1)`. Since

```math
(m_i+m_i^\sigma)(1+t,1)
=(1+t)^{2n-2i}+q^{-n}t^{2i}(t+q)^{2n-2i},
```

the matrix of `E(I+sigma)` on this ordered basis is exactly `A(n,q)`.

In the scaled coordinates `u=x,v=sqrt(a)y`, the reflection is

```math
\sigma(u,v)=(\cos\theta\,u+\sin\theta\,v,
              \sin\theta\,u-\cos\theta\,v).
```

Writing `z=u+iv` and `G=u^2+v^2`, one has `z^sigma=e^(i theta) conjugate(z)`.

### 2. Diagonalize the projection in harmonic bases

For `0<=s<=n`, define

```math
H_s=G^{n-s}\,\mathrm{Re}(z^{2s}),\qquad
K_s=G^{n-s}\,\mathrm{Re}(e^{-is\theta}z^{2s}).
```

For `s=0` these both mean `G^n`. The `H_s` form a basis of `V_tau`, the
`K_s` are `sigma`-invariant, and direct substitution gives

```math
(I+\sigma)H_s=2\cos(s\theta)K_s. \tag{A3}
```

Let `B` be the coefficient matrix of the ordered `H_s` in the ordered `m_i`,
and let `C` be the matrix with column `s` equal to `E(K_s)`. Thus

```math
A(n,q)B=C\,\mathrm{diag}_{0\le s\le n}(2\cos(s\theta)). \tag{A4}
```

We calculate both coordinate determinants, so no unspecified nonzero factor
is lost in passing from the harmonic picture to the particular moment matrix.

### 3. The domain coordinate determinant

Put `X=x^2,Y=ay^2`. The Chebyshev identity gives

```math
H_s=(X+Y)^n T_s\!\left(\frac{X-Y}{X+Y}\right).
```

Passing from the basis `(X+Y)^(n-s)(X-Y)^s` to the `H_s` multiplies the
determinant by

```math
\prod_{s=1}^n2^{s-1}=2^{n(n-1)/2},
```

because these are the leading coefficients of `T_s`. The degree-`n`
homogeneous substitution `(X,Y) -> (X+Y,X-Y)` has determinant
`(-2)^N`: in general the determinant of the `n`th symmetric power of a
two-by-two matrix is its determinant to the power `N`. This follows first
for a diagonalizable matrix from its eigenvalues and then identically for
all matrices. Finally `Y=ay^2` contributes `a^N`. Hence

```math
\det B=(-1)^N2^{n^2}a^N. \tag{A5}
```

### 4. The target coordinate determinant

After `(x,y)=(1+t,1)`, put `R=t^2+q`. Then

```math
G=R+2t,
\qquad
V:=\mathrm{Re}(e^{-i\theta}z^2)
   =\frac R{\sqrt q}+2\sqrt q\,t.
```

Again by the Chebyshev identity,

```math
K_s=G^nT_s(V/G).
```

The ordered basis `J_i=R^(n-i)t^i`, `0<=i<=n`, has a lower triangular
coefficient-extraction matrix under `E`, with diagonal entries `q^(n-i)`;
its determinant is `q^N`. The linear substitution

```math
(R,t)\longmapsto (G,V)
 =\left(R+2t,\frac R{\sqrt q}+2\sqrt q\,t\right)
```

has determinant `2a/sqrt(q)`, so its degree-`n` substitution contributes
`(2a/sqrt(q))^N`. The Chebyshev leading coefficients contribute the same
factor as before. Consequently

```math
\det C
=q^N\left(\frac{2a}{\sqrt q}\right)^N2^{n(n-1)/2}
=2^{n^2}a^Nq^{N/2}. \tag{A6}
```

### 5. Finish

Taking determinants of (A4), using (A5) and (A6), gives

```math
\det A(n,q)
=2^{n+1}(-1)^Nq^{N/2}\prod_{s=1}^n\cos(s\theta).
```

Since `cos(s theta)=T_s(q^(-1/2))` and `N=sum_(s=1)^n s`, this is (A1)
for all real `q>1`. Both sides are polynomials in `q`, so equality on that
interval proves the identity identically. Dividing the displayed product
formally between adjacent `n` yields (A2) as a polynomial identity; no
division by a potentially vanishing determinant is required. QED.

As a check on signs and normalizations, an independent symbolic construction
of the stated binomial matrix verified (A1) exactly for `n=0,...,8` over
`Q[q]`. This finite check supplements the proof; the proof itself has no
degree cutoff or computational dependency.

## Verification

Run `python research/further-conjectures/verify_determinant_chebyshev.py` from
the repository root. The verifier builds Chinen’s binomial matrix directly,
computes its symbolic determinant over `Q[q]`, and compares the product and
recurrence through `n=8`.
