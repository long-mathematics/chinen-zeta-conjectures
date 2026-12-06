# A uniform circle-zero count in all eight `q=3/2` families

Research date: December 6, 2026 (America/New_York).

**Status.** This note extends the [degree-`24k` count](face-count.tex) to
every degree class and both MacWilliams signs. It proves a uniform partial
result in unbounded degree. It does **not** prove either complete RH
assertion: the upper bound for exceptional zeros still grows with `k`.
The auxiliary support and mixed-residue inequalities in
[uniform-closure.md](uniform-closure.md) remain unproved.

## 1. The theorem

Put `q=3/2`. Write the degree and sign of a normalized extremal as

```math
n=24k+6\nu+12\epsilon,
\qquad 0\le\nu\le3,\quad\epsilon\in\{0,1\},
\qquad W^{\sigma_q}=(-1)^\epsilon W.
```

**Theorem.** For every `k>=2`, at least

$$
\boxed{12k-4+4\nu+6\epsilon}
$$

of the `18k-4+6nu+12epsilon` zeros of its zeta polynomial lie on
`|T|=sqrt(2/3)`, counted with multiplicity. Equivalently, it has at most

$$
\boxed{6k+2\nu+6\epsilon}
$$

off-circle zeros, counted with multiplicity.

For `nu=epsilon=0` this is exactly the earlier theorem. The other seven
degree/sign families are proved here, rather than inferred from the base
family. In all eight families the lower proportion
of circle zeros tends to `2/3` as `k` tends to infinity.

The admissible positive-degree cases with `k=0,1` already have complete RH certificates in
the repository. They are not used to extend this partial theorem to
unbounded degree.

## 2. The actual octic transform

Use

$$
A=xy(x^3-y^3)(x^3+y^3/8),\quad
G=x^6+\tfrac52x^3y^3-\tfrac18y^6,
$$
$$
B=x^{12}-11x^9y^3-\tfrac{11}{8}x^3y^9-\tfrac1{64}y^{12},
\qquad B^2=G^4-32A^3.
$$

Set

$$
m=3k-4,\quad
L=n-8=8m+24+6\nu+12\epsilon,\quad
N=L-2m,
\quad K=L+1-m.
$$

The exact octic differential identity from
[the original note](chinen.tex) and
[the pencil normalization](uniform-closure.md) gives the source form

$$
\mathscr W=A^mG^\nu B^\epsilon(G^4+\gamma A^3),\qquad\gamma\in\mathbb R.
\tag{1}
$$

Its inverse-binomial transform `R(z)`, with `z=sqrt(q)T`, is a nonzero
scalar multiple of

$$
E(T)P(T),\qquad
E(T)=(3T^2-6T+4)(3T^2-3T+1).
\tag{2}
$$

It has degree `N=18k+6nu+12epsilon`. Its constant and leading
coefficients are nonzero. All four roots of `E` are off the critical
circle. The proof below bounds the off-circle roots of `R` by
`6k+4+2nu+6epsilon`, uniformly for every real `gamma` for which the
constant and leading coefficients have these stated properties.

## 3. Face coordinates and the shifted sine seed

Put

$$
\alpha=e^{5\pi i/12},\quad \beta=e^{-\pi i/12},\quad
\eta=e^{\pi i/4},\quad h=7-4\sqrt3,\quad\lambda=h^2,
$$
$$
u=\frac{1+\alpha v}{1+\beta v},\qquad
c=-\frac1{4\sqrt q(\alpha-\beta)(1-\lambda)}.
$$

At `(x,y)=(1+v/sqrt(q),v/sqrt(q))`, direct homogeneous substitution gives

$$
\frac{A(x,y)}{(1+\beta v)^8}
 =c(1-u^4)(1-\lambda u^4),
\qquad
\frac{G(x,y)}{(1+\beta v)^6}
 =\frac{u(1+hu^4)}{1+h}.
\tag{3}
$$

For the negative-sign generator, the additional exact identity is

$$
\frac{B(x,y)}{(1+\beta v)^{12}}=\mathcal B(u^4),\qquad
\mathcal B(t)=
\frac{(1-ht)(1+34ht+h^2t^2)}{(1-h)(1+34h+h^2)}.
\tag{4}
$$

One can verify (4) directly. Alternatively its square follows from
`B^2=G^4-32A^3`, using

$$
c^3=-\frac1{192\sqrt3(1-\lambda)^3};
$$

the sign is fixed at `v=0`, where `u=1` and `B(1,0)=1`.

Consequently (1) becomes

$$
\mathscr W(x,y)=c^m(1+\beta v)^L u^\nu(1-u^4)^mV(u^4),
\tag{5}
$$

where the real polynomial

```math
\begin{aligned}
V(t)={}&(1-\lambda t)^m
\left(\frac{1+ht}{1+h}\right)^\nu\mathcal B(t)^\epsilon\\[0pt]
&\times\left\{
\frac{t(1+ht)^4}{(1+h)^4}
 +\gamma c^3(1-t)^3(1-\lambda t)^3\right\}
\end{aligned}
\tag{6}
```

has degree at most

$$
b=m+6+\nu+3\epsilon.
\tag{7}
$$

Apply the same beta integral and face change of variables as in
[face-count.tex](face-count.tex). With

$$
x=\eta\frac{1-\beta z}{1-\alpha z},\qquad
D(x)=x^2-\sqrt2x+1,
$$

the resulting rational period is, up to a nonzero constant,

```math
S(x)=\int_1^i
\frac{u^\nu(1-u^4)^mV(u^4)}{(1-\bar\eta xu)^{L+2}}\,du.
\tag{8}
```

The numerator degree in `u` is at most
`nu+4(m+b)=L-nu<=L`, so the differential has zero residue at its
possible pole and has a rational primitive. The beta identity therefore
continues rationally, and gives

```math
D(x)^K S(x)\propto
(\eta\beta-\alpha x)^N
R\!\left(\frac{\eta-x}{\eta\beta-\alpha x}\right).
\tag{9}
```

The two roots of `D` are not roots of the polynomial on the right: they
correspond to the nonzero constant and leading coefficients of `R`.
The face transformation maps the unit circle to the real projective
line. Thus off-circle zeros of `R` correspond, with multiplicities, to
finite nonreal zeros of `S`. A zero at the point at infinity is a circle
zero and causes no difficulty for this correspondence.

For `|x|<1`, use the radial path from `1` to `0` to `i` in (8).
The coefficient at `x^j`, after one common nonzero phase is removed, is

```math
\sin\frac{(j+\nu+1)\pi}{4}
\binom{L+1+j}{j}
\int_0^1r^{j+\nu}(1-r^4)^mV(r^4)\,dr.
\tag{10}
```

With `y=(j+nu+1)/4`, write the last integral as

```math
\frac{m!\,M(y)}{4(y)_{m+b+1}},\qquad
M(y)=\sum_{l=0}^b[t^l]V(t)\,(y)_l(y+m+1+l)_{b-l}.
\tag{11}
```

Here `deg M=b`: the coefficient of `y^b` is
`sum_l [t^l]V(t)=V(1)=(1-lambda)^m>0`.

The factors removed from the binomial product are now

$$
\nu+1+4r,\qquad 0\le r\le m+b.
$$

The last is `L-nu+1`, so all are in `{1,...,L+1}`. Define

```math
J_\nu=\{1,\ldots,L+1\}
 \setminus\{\nu+1+4r:0\le r\le m+b\}.
\tag{12}
```

The shifted sine generating function is

```math
f_\nu(x)=
\sum_{j\ge0}\sin\frac{(j+\nu+1)\pi}{4}\,x^j
=\frac{\sin((\nu+1)\pi/4)-x\sin(\nu\pi/4)}{D(x)}.
\tag{13}
```

Thus, with `mathcal D=x d/dx`, coefficient comparison proves

```math
S(x)\propto
\prod_{a\in J_\nu}(\mathcal D+a)
\,M\!\left(\frac{\mathcal D+\nu+1}{4}\right)f_\nu(x).
\tag{14}
```

This shifted seed and shifted deleted progression are the changes needed
for the other residue classes. The factor `B^epsilon` changes the real
polynomial `V` and its degree; it introduces no new phase depending on
`j`.

## 4. Counting nonreal zeros

Use the elementary rational Euler lemma from
[face-count.tex](face-count.tex): if `f=p/D^s` is real and in lowest
terms, with positive decay order `d=2s-deg p`, then for `0<a<=d` the
numerator of `(mathcal D+a)f` has no more finite nonreal zeros than `p`,
with multiplicities. For `a<d` this follows by Rolle's theorem applied
to `|x|^a f(x)` on each half-line. The endpoint case follows by a limit.

Let `s=deg M<=b`. The residual application in (14) has denominator
`D^{s+1}` and a real numerator of degree at most `2s+1`. Its number of
nonreal roots is even, and hence is at most `2s<=2b`. For `nu=0` the
degree bound is already `2s`. The seed numerator never vanishes at a
root of `D`; its highest derivative term therefore gives the stated
pole order without cancellation.

It remains to check the decay hypothesis throughout the integer block.
At infinity,

```math
f_\nu(x)
=-\sum_{j\ge1}
\sin\frac{(\nu+1-j)\pi}{4}\,x^{-j}.
\tag{15}
```

In particular, every coefficient with
`j=nu+1+4r` vanishes. The residual operator is a polynomial in
`mathcal D`, so it preserves these vanished coefficients. Apply the
factors indexed by `J_nu` in increasing order. Before the factor
`mathcal D+a`, every Laurent coefficient at `x^{-j}` for `1<=j<a` is
zero: either `j` was deleted in (12), or the earlier factor
`mathcal D+j` killed it. Thus the current decay order is at least `a`,
exactly as required by the Euler lemma. There is no upper bound on the
number of permitted factors in this argument.

The resulting `S` has at most

$$
2b=2m+12+2\nu+6\epsilon=6k+4+2\nu+6\epsilon
$$

finite nonreal zeros. By (9), this is an off-circle bound for `R`.
Subtract the four prescribed off-circle zeros of `E` in (2). The
remaining off-circle count for `P` is at most
`6k+2nu+6epsilon`, proving the theorem.

## 5. What this does and does not resolve

Both MacWilliams signs now have an explicit circle-zero count in every
degree class in unbounded degree. The constants depend only on the
residue and sign. The proof does not assume the unknown auxiliary
root-support or mixed-residue conditions, and does not assume that the
residual Euler polynomial has only real roots.

The full RH target still requires the off-circle count for `R` to be
four, uniformly. The estimate here is `6k+4+2nu+6epsilon`, so it leaves
a growing gap. The already proved endpoint signs cannot exclude these
possible nonreal quartets. Neither C31 nor C32 is marked solved.

### A dimension check on a direct source-space spectral interpretation

The positive Jacobi blocks in [quartic-gram.md](quartic-gram.md) do not
directly give a linear resolvent representation for the auxiliary trace
quotient. This can already be checked at the actual index `M=5`,
`nu=epsilon=0`. The relevant source block has basis

$$
F^{10-b}H^b,\qquad b=2,5,8,
$$

and hence dimension three. In contrast, the trace polynomial
`mathcal A=Trace(A^5)` has degree 15, and exact polynomial division gives
`gcd(mathcal A,mathcal H)=1` for
`mathcal H=Trace(A^2 G^4)`. Thus the reduced denominator of
`mathcal H/mathcal A` has degree 15.

A scalar resolvent `u^*(YI-J)^(-1)v` of this three-dimensional block has
denominator dividing `det(YI-J)`, of degree three; adding a polynomial
part does not change that bound. It therefore cannot be this quotient.
This excludes a direct identification with that particular linear
resolvent. It does not exclude a larger realization, a nonlinear spectral
parameter, or a different positive factorization of the localized
Bezoutians. The verifier checks the degrees, coprimality, and block size
in this example exactly.

## Verification

[verify_all_family_circle_count.py](verify_all_family_circle_count.py)
checks the face identities over exact algebraic fields, the two sine
generating identities, the shifted deleted progressions and degree
counts, the transformed coefficient identity in all eight families, and
the complete denominator-cleared Cayley identity in eight representative
cases constructed independently from the original source forms, and
the finite source-block dimension check.
Finite coefficient checks audit the identities; the proof of the
zero count is the all-degree argument above.

Run from the repository root:

```sh
uv run --with sympy==1.14.0 --with python-flint==0.9.0 \
  python q-3-2/verify_all_family_circle_count.py
```

The successful output is in
[all-family-circle-count-verification.txt](all-family-circle-count-verification.txt).
