# An all-degree equivalent coefficient condition for RH

Updated December 6, 2026, after rechecking the exact scope of C14.

Chinen's Problem 4.4 in arXiv:1709.03389, p. 9, asks for an equivalent
condition for a MacWilliams-invariant polynomial to satisfy RH. It does
not impose an additional requirement to classify invariant rings or
infinite extremal families. The finite coefficient criterion below answers
that stated question, in every degree, for all real `q>0`, `q!=1`,
including initially complex coefficients. It also works with negative
MacWilliams sign, odd zeta degree, and repeated roots.

This is an application of classical real algebra, rather than a new
real-rootedness theorem. The Hermite–Sylvester criterion supplies the
first matrix, and an elementary weighted version imposes the interval
constraint. See M. B. Nathanson, *The Hermite-Sylvester criterion for
real-rooted polynomials*, Math. Gazette **105** (2021), 122–125,
[arXiv:1911.01745v2](https://arxiv.org/abs/1911.01745v2), for the classical
criterion and its interpolation proof. No claim of priority for this
application is made.

The earlier version of this note treated only real input and `q>1`,
and retained C14 as partial because it attached a stronger structural
classification requirement. The present version supplies the full
parameter and coefficient scope and separates that additional research
objective from the original equivalent-condition problem.

## Domain, normalization, and coefficient inversion

Let

```math
 W(x,y)=x^n+\sum_{i=d}^n A_i x^{n-i}y^i,
 \qquad A_d\ne0,\quad d\ge2,
 \qquad W^{\sigma_q}=\epsilon W,
 \quad \epsilon\in\{1,-1\}.
```

Assume `q>0`, `q!=1`; the coefficients may initially be complex. Its
zeta polynomial has nonzero constant term and satisfies

```math
 P(T)=\epsilon q^{M/2}T^M P(1/(qT)),
 \qquad M=n+2-2d=\deg P\ge0.
 \tag{A}
```

The usual zeta coefficient identity gives, for `0<=k<=n-d`,

```math
 p_k=\frac1{q-1}\sum_{i=d}^{\min(n,d+k)}
 \frac{A_i}{\binom ni}
 \left\{\binom{k+d-1}{i-1}
       -q\binom{k+d-2}{i-1}\right\}.
 \tag{B}
```

Here `p_k=[T^k]P`, and a binomial coefficient is zero when its lower
index exceeds its nonnegative upper index. In particular,
`p_0=A_d/((q-1) binom(n,d))!=0`; coefficients with `k>M` vanish.
One derivation is to put

```math
 b_i=\frac{A_i}{(q-1)\binom ni},\qquad
 E(v)=\sum_{j=0}^{n-d}b_{d+j}v^j.
```

The coefficient identity and the substitution `T=v/(1+v)` give

```math
 E(v)\equiv
 \frac{P(v/(1+v))}{(1+v)^{d-1}(1-(q-1)v)}
 \pmod{v^{n-d+1}}.
```

Substituting back and expanding
`P(T)=(1-qT) sum_i b_i T^(i-d)/(1-T)^i`
to degree `n-d` proves (B). Thus every matrix below is explicitly
computable from the weight coefficients without finding any roots.

We also have `P(1)=1`. Indeed, evaluating the zeta identity at `x=y=1`
and using (A) gives

```math
 \epsilon q^{n/2}-1
 =q^{n-d+1}P(1/q)-P(1)
 =(\epsilon q^{n/2}-1)P(1).
```

The common factor is nonzero because `q!=1` and `n>=2`.

**Reality lemma.** If `W` satisfies RH, every `A_i` is real.
Under RH the reciprocal map `alpha -> 1/(q alpha)` on the zeta roots
equals complex conjugation. Equation (A) therefore makes the root
multiset conjugation invariant. The monic polynomial with those roots
is real, and `P(1)=1` fixes a real scalar multiple of it. The defining
coefficient identity then makes `W` real. This argument works on both
sides of `q=1`, and also when `P` is constant.

Consequently nonreal weight coefficients are an immediate negative
answer; otherwise one applies the following two real matrix tests.

## The criterion

Let `P` be the real zeta polynomial obtained above. Put
`Q(z)=P(z/sqrt(q))`. By (A),

```math
 Q(z)=\epsilon z^M Q(1/z),\qquad \epsilon\in\{1,-1\},
 \quad Q(0)\ne0.
```

Remove one copy of each forced endpoint factor:

```math
 B(z)=(z-1)^{(1-\epsilon)/2}
       (z+1)^{(1-\epsilon(-1)^M)/2}.
```

The quotient `R=Q/B` is reciprocal of even degree `2g`. Consequently
there is a unique real polynomial `F` of degree `g` such that

```math
 R(z)=z^gF(z+z^{-1}).
```

For `g=0`, all zeros of `Q` are already forced endpoints, and RH holds.
Otherwise normalize `F` to be monic. Let `s_k` be its Newton power sums,
including multiplicity, with `s_0=g`. They are computed from the
coefficients of `F`, without computing its roots. Define two `g` by `g`
real symmetric matrices, with indices `0,...,g-1`:

```math
 H=(s_{i+j}),\qquad K=(4s_{i+j}-s_{i+j+2}).
```

**Theorem (complete coefficient criterion).** A normalized MacWilliams
eigenpolynomial in the stated domain satisfies RH if and only if its
weight coefficients are real and, when `g>0`,

```math
 H\succeq0\quad\text{and}\quad K\succeq0. \tag{1}
```

Together with (B), this is a finite necessary-and-sufficient condition
in the weight coefficients. For rational or real algebraic data it is
an exact decision procedure. Checking positive semidefiniteness requires all
principal minors, or an equivalent exact procedure; leading principal
minors alone are insufficient in the semidefinite case.

## Proof

The equation `z+z^(-1)=x` has both roots on the unit circle precisely
when `x` is real and belongs to `[-2,2]`. Thus it remains to characterize
polynomials whose roots all lie in that interval.

Write the distinct roots of `F` as `lambda_j`, of multiplicities `mu_j`.
For a real polynomial `h` of degree at most `g-1`, the two quadratic
forms are

```math
 h^\mathsf{T}Hh=\sum_j\mu_j h(\lambda_j)^2,
 \qquad
 h^\mathsf{T}Kh=\sum_j\mu_j(4-\lambda_j^2)h(\lambda_j)^2,
```

where `h` on the left denotes its coefficient vector. If all roots are
real and in the interval, both forms are nonnegative.

Conversely, if a nonreal conjugate pair exists, interpolation at all
distinct roots produces a real polynomial of degree at most `g-1` taking
values `i,-i` on that pair and zero on every other root. Its `H` form
is negative. Thus `H` positive semidefinite forces every root to be real.
Once that is known, interpolation with value one at a chosen distinct
root and zero at the others shows that `K` positive semidefinite forces
`4-lambda_j^2>=0` separately for each root. This proves (1).

Repeated roots are allowed because the interpolation uses distinct
roots, and their multiplicities are positive weights in both forms.
Additional copies of `z=+-1` may remain in `R`; they correspond to
trace roots `+-2` and are correctly allowed by semidefiniteness.

## Status interpretation and limits

C14 is **solved as the equivalent-condition problem actually stated**:
the reality test, formula (B), forced-endpoint removal, and the two
positive-semidefinite conditions form a uniform finite criterion in every
degree. This conclusion uses a classical theorem; it should not be counted
as a new structural classification or a new theorem of comparable novelty
to the nonexistence results.

The low-genus classifications of Nishimura and Chinen–Imamura make this
type of condition especially explicit in small genera. The criterion here
does not prove that its matrices are positive semidefinite in an arbitrary
infinite extremal family. Such family-specific RH theorems, and a structural
classification of code families, remain separate questions. No assertion
about either excluded `q=3/2` extremal family follows from this test alone.

### Verification

The [exact verifier](verify_general_rh_criterion.py) independently solves
the defining triangular equations and compares them with (B) in 90
cases. It also checks 56 matrix examples with known root locations,
covering both signs, both zeta-degree parities, both ranges of `q`,
repeated roots, and extra endpoint multiplicities. Two explicitly
constructed complex invariant examples test the reality condition.
All checks use exact arithmetic and remain active under `python -O`.
The [successful output](logs/general-rh-criterion.txt) audits these
identities and edge cases; the proof above supplies the all-degree result.

## An effective version of the positive-Weil-system question

Chinen and Hiramatsu's earlier RIMS survey, Problem 6.3, asks for a
characterization of codes whose reciprocal zeta roots form a *positive
Weil system*. Its Definition 6.1 imposes algebraic integrality, conjugacy,
even multiplicity of real roots, RH, and nonnegative exponents in the Euler
product. This is stronger than RH. The following elementary finite test
addresses the computational aspect, without providing a structural
classification of codes.

Let `q>=2` be an integer and `P` a real rational polynomial of even degree
`2g` with `P(0)!=0`. Normalize `p(T)=P(T)/P(0)` and define

```math
 p(T)=\prod_{i=1}^{2g}(1-\omega_iT),\qquad
 s_j=\sum_{i=1}^{2g}\omega_i^j,
```

with multiplicities included. The reciprocal roots form a positive Weil
system exactly when the following finite tests all hold:

1. The monic polynomial `X^(2g)p(1/X)` belongs to `Z[X]`.
2. The positive functional equation
   `P(T)=q^g T^(2g)P(1/(qT))` holds, and (1) above certifies RH.
3. The multiplicities at the two possible real reciprocal roots
   `omega=+-sqrt(q)` are even.
4. For `1<=j<M`, the rational numbers

   ```math
   B_j=\frac1j\sum_{d\mid j}\mu(j/d)(q^d+1-s_d)
   \tag{2}
   ```

   are nonnegative. Here `M>=2` may be any integer satisfying
   `q^M>=(4g+4)^4`.

The conjugacy condition is automatic for a real polynomial. RH, conjugacy,
and the even multiplicities of real roots force the positive functional
equation, so rejecting its failure loses no positive Weil systems.
Test 1 is
equivalent to algebraic integrality of all reciprocal roots: the
coefficients are rational, and rational algebraic integers are integers.
Newton's identities give every `s_d` exactly from the coefficients.
Formula (2) follows by taking the logarithm of

```math
 \frac{p(T)}{(1-T)(1-qT)}
 =\prod_{j\ge1}(1-T^j)^{-B_j}
```

and applying Möbius inversion. This agrees with the survey's exponent
definition, rather than substituting positivity of point-count analogues
for the stronger Euler-product condition.
Test 1 also makes each `B_j` an integer: the normalized zeta series has
integer coefficients and constant term one, and recursively removing its
first nonconstant term by an Euler factor proves integrality of every
Euler exponent.

It remains to justify the finite cutoff. Under RH, `|s_d|<=2gq^(d/2)`.
For `j>=2`, the constant terms in the Möbius sum cancel. Every proper
divisor of `j` is at most `j/2`, so

```math
\begin{aligned}
 jB_j
 &\ge q^j-2gq^{j/2}
       -\sum_{1\le d\le j/2}(q^d+2gq^{d/2})\\[0pt]
 &\ge q^j-\left(2g+\frac q{q-1}\right)q^{j/2}
       -\frac{2g\sqrt q}{\sqrt q-1}q^{j/4}\\[0pt]
 &\ge x^4-(2g+2)x^2-7gx,\qquad x=q^{j/4}.
\end{aligned} \tag{3}
```

We used `q/(q-1)<=2` and
`2sqrt(q)/(sqrt(q)-1)<=4+2sqrt(2)<7`. If `j>=M`, then
`x>=4g+4`, and the last expression is strictly positive. For example,
`x^2-2(g+1)>=14(g+1)` and
`x(x^2-2(g+1))>7g` immediately give this. Thus all untested `B_j`
are automatically positive. This proves the finite characterization.

This addition eliminates the infinite list of positivity tests for an
individual candidate code. It does not characterize the code families
for which the tests succeed, and it is not presented as a new
classification theorem or as a substitute for the unresolved structural
question in the survey.

## Sources

- K. Chinen, *Extremal invariant polynomials not satisfying the Riemann
  hypothesis*, arXiv:1709.03389, Problem 4.4:
  <https://arxiv.org/pdf/1709.03389>.
- M. B. Nathanson, *The Hermite-Sylvester criterion for real-rooted
  polynomials*, Math. Gazette **105** (2021), 122–125;
  arXiv:1911.01745v2:
  <https://arxiv.org/abs/1911.01745>.
- K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
  weight enumerators of genera three and four*, SUT J. Math. 57 (2021),
  55–75:
  <https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf>.
- K. Chinen and T. Hiramatsu, *Zeta functions for linear codes and an
  analogue of the Riemann hypothesis: a survey of Iwan Duursma's work*,
  RIMS Kokyuroku 1361 (2004), 91–101, Definition 6.1 and Problem 6.3:
  <https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1361-11.pdf>.
