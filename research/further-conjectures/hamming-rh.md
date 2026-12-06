# Binary and ternary Hamming symmetrizations satisfy RH

Research date: December 5, 2026 (America/New_York).

This is a proof in unbounded degree of the two cases left as conjectural
expectations in Chinen, *An abundance of invariant polynomials satisfying
the Riemann hypothesis*, arXiv:0704.3903, later Discrete Mathematics 308
(2008), 6426–6440. The literature-status note records the search for later
resolutions; this mathematical proof does not by itself establish novelty.

## 1. Statement and reduction

Let `q=2` or `q=3`, `r>=3`, and let `C=Ham(r,q)` have length

```math
 n=\frac{q^r-1}{q-1}
```

and dimension `k=n-r`. Its normalized invariant symmetrization is

```math
 \widetilde W_C=
 \frac{W_C+q^{k-n/2}W_{C^\perp}}{1+q^{k-n/2}}.
```

**Theorem.** Every zeta zero of `Wtilde_C` lies on `|T|=q^(-1/2)`.
All these zeros are simple.

Together with Chinen's theorem for prime powers `q>=4` and his MDS treatment
of `r=2`, this proves RH for all the Hamming symmetrizations he considered.
The simplicity assertion here concerns the binary and ternary families
proved in this note.

Put

```math
 d=q^{r-1},\qquad m=n-d-1=\frac{d-q}{q-1},\qquad s=d-3.
```

The simplex code `C^perp` has a single nonzero weight `d`. Its zeta
polynomial, up to a positive scalar, is

```math
 p_0(T)=\sum_{j=0}^m a_j T^j,
 \qquad
 a_j=\binom{d+j-1}{j}-q\binom{d+j-2}{j-1}
 =\frac{m+1-j}{m+1}\binom{d+j-2}{j}. \tag{1}
```

The binomial with lower index `-1` is zero. This also follows directly by
truncating `(1-qT)/(1-T)^d` at degree `n-d`: the coefficient at
`n-d=m+1` vanishes. Set `p(z)=p_0(z/sqrt(q))`, and write

```math
 p^*(z)=z^m p(1/z).
```

Chinen's symmetrization formula gives, up to a nonzero scalar,

```math
 \widetilde P(z/\sqrt q)=p^*(z)+z^s p(z). \tag{2}
```

For clarity, (2) follows from Duursma duality and linearity of the defining
coefficient identity: when the first weight is changed from `d` to `3`,
the simplex term acquires `T^(d-3)`, while its dual term is
`q^(n/2+1-d) T^m p_0(1/(qT))`. At `T=z/sqrt(q)` both terms have the
same scalar `q^(-(d-3)/2)`. These are precisely Chinen's Proposition 4.4
and Theorem 4.5 (preprint numbering).

It will suffice to show that every zero of `p` lies strictly inside the
unit disk. The case `(q,r)=(2,3)` is a boundary case handled directly below.

## 2. A disk-stability certificate for the simplex polynomial

Let

```math
 D=qm+q-2,\qquad c=q^{-1/2},
```

and normalize the reverse polynomial to have constant coefficient one:

```math
 f(z)=\frac{p^*(z)}{[z^m]p(z)}=\sum_{i=0}^m b_i z^i,
 \qquad
 b_i=(i+1)q^{i/2}\frac{m^{\underline i}}{D^{\underline i}}
     =(i+1)c^i u_i, \tag{3}
```

where `u_0=1` and

```math
 u_i=q^i\frac{m^{\underline i}}{D^{\underline i}},
 \qquad 0<u_i\le1\quad(0\le i\le m). \tag{4}
```

The inequality follows factor by factor, since

```math
 \frac{q(m-i+1)}{D-i+1}\le1
 \quad\Longleftrightarrow\quad (q-1)i\ge1.
```

Consider

```math
 E(z)=(1-cz)^2f(z)=1+\sum_{i=1}^{m+2}e_i z^i.
```

Its first coefficient is

```math
 e_1=-\frac{2c(q-2)}D. \tag{5}
```

For `2<=i<=m+2`, direct subtraction of adjacent coefficients in (3) gives

```math
 e_i=\frac{c^i u_{i-2}N_i}{(D-i+2)(D-i+1)}, \tag{6}
```

where

```math
 N_i=(q-1)^2i^3
 -\{3q(q-1)m+4q^2-5q+1\}i
 +q(q+1)(m+1). \tag{7}
```

These formulas include `i=m+1,m+2`, with `b_(m+1)=b_(m+2)=0` in the
original coefficient subtraction. All denominators in (6) are positive
in the cases used below.

If

```math
 \sum_{i=1}^{m+2}|e_i|<1, \tag{8}
```

then `E`, and therefore `f`, has no zero in the closed unit disk: there
`|E-1|<1`. Reversal puts every zero of `p` strictly inside that disk.

### Binary case: a bound for every `m>=62`

For `q=2` one has `e_1=0` and

```math
 N_i=(i-1)(i^2+i-6m-6).
```

The denominator in (6) is at least `m(m-1)`. Using `u_i<=1` gives

```math
\begin{aligned}
 \sum_{i=1}^{m+2}|e_i|
 &\le\frac{1}{m(m-1)}\left\{
 6(m+1)\sum_{i\ge2}(i-1)c^i+
 \sum_{i\ge2}(i^3-i)c^i\right\}\\[0pt]
 &=\frac{6(m+1)c^2/(1-c)^2+6c^2/(1-c)^4}{m(m-1)}\\[0pt]
 &<\frac{300m+3975}{8m(m-1)}.
\end{aligned} \tag{9}
```

The last bound uses the rational upper bound `1/sqrt(2)<5/7`.
The final expression decreases with `m>1`, and at `m=62` it is
`22575/30256<1`. Since `m=2^(r-1)-2`, this covers every `r>=7`.

### Ternary case: a bound for every `m>=39`

For `q=3`,

```math
 N_i=4i^3-(18m+22)i+12m+12,
```

and the denominator in (6) is at least `2m(2m+1)`. With
`c=1/sqrt(3)<3/5`, define the geometric sums starting at `i=2`.
Their values at `c=3/5` are

```math
 S_0=\frac9{10},\qquad S_1=\frac{63}{20},\qquad
 S_3=\frac{3501}{40}.
```

Equations (5)–(7) therefore give

```math
\begin{aligned}
 \sum_{i=1}^{m+2}|e_i|
 &\le \frac{2c}{3m+1}
 +\frac{m(18S_1+12S_0)+4S_3+22S_1+12S_0}{2m(2m+1)}\\[0pt]
 &<\frac{6}{5(3m+1)}+
 \frac{675m+4302}{20m(2m+1)}.
\end{aligned} \tag{10}
```

The final expression decreases with `m>0`. At `m=39` it is
`122931/242372<1`. Because `m=(3^(r-1)-3)/2`, this covers every `r>=5`.

### The five remaining strict cases

Use (5) and (6) exactly, replacing `c` by `5/7` or `3/5` only in the
positive upper bound for absolute values. All resulting quantities are
rational. The following fractions bound the full sum in (8):

| `q` | `r` | `m` | Rational upper bound |
|---|---|---|---|
| 2 | 4 | 6 | `43150175/63412811 < 7/10` |
| 2 | 5 | 14 | `93528874134650225/246887441201565829 < 2/5` |
| 2 | 6 | 30 | `57672353364700035528065294495860681240925/263336041861109588328577717138934327465569 < 1/4` |
| 3 | 3 | 3 | `10506/15625 < 7/10` |
| 3 | 4 | 12 | `13717141059535233/48319055175781250 < 3/10` |

The verifier recomputes these fractions from (3)–(7), independently checks
the coefficient-subtraction formula, and checks the displayed upper bounds
using integer arithmetic. Thus (8) holds in every case except `(2,3)`.

## 3. Passing to the invariant symmetrization

Suppose first that all zeros `alpha_j` of `p` are in the open disk. Then

```math
 \frac{p(z)}{p^*(z)}=
 \prod_{j=1}^m\frac{z-\alpha_j}{1-\overline{\alpha_j}z}
```

is a finite Blaschke product (the leading coefficient is real). Its
modulus is less than one in the open disk. As `s=d-3>=1`, (2) has no
zero there. It is a real reciprocal polynomial of degree `m+s=n-4`,
with nonzero constant and leading coefficients. Reciprocity excludes zeros
outside the disk as well. All its zeros consequently lie on the circle.

They are simple. On `z=e^(i theta)`, the derivative of the argument of
`z^s p(z)/p^*(z)` is

```math
 s+\sum_{j=1}^m
 \frac{1-|\alpha_j|^2}{|e^{i\theta}-\alpha_j|^2}>0.
```

Every crossing of the value `-1` is therefore simple, and `p^*` has no
zeros on the circle.

Finally, for `(q,r)=(2,3)`, `d=4,m=2,s=1`, and

```math
 p(z)=1+\sqrt2z+z^2,
 \qquad p^*(z)+zp(z)=(1+z)(1+\sqrt2z+z^2).
```

The three zeros are distinct and on the unit circle. This completes the
proof in every binary and ternary degree. QED.

## Source and verification

- K. Chinen, *An abundance of invariant polynomials satisfying the Riemann
  hypothesis*, Discrete Math. **308** (2008), 6426–6440,
  DOI: <https://doi.org/10.1016/j.disc.2007.12.022>.
- Accessible preprint: <https://arxiv.org/pdf/0704.3903>.
  Theorem 1.6 and the following discussion; Proposition 4.4; Theorem 4.5;
  Section 6, Remark (2), and Example 6.3(i). Numbering differs in the
  final journal version.
- `verify_hamming_rh.py` supplies exact checks for the five small cases,
  algebraic identities, and the analytic-tail constants. No approximate
  root calculation is required by this proof.
