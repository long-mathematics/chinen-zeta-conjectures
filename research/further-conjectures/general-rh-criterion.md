# A finite coefficient criterion for the general RH question

Chinen's Problem 4.4 in arXiv:1709.03389 asks for an equivalent condition
for RH for MacWilliams-invariant polynomials. This is a broad problem:
an effective coefficient test is available from classical real algebra,
while a structural classification of all invariant families is a stronger
question. We do not count the following reformulation as a new solution
of that stronger classification problem.

The criterion below is included to make the scope explicit and to supply
a uniform exact test, valid with repeated roots and in every degree.
It is the Hermite–Sylvester criterion with a second form imposing the
interval constraint. The general real-rootedness theorem is classical;
see M. B. Nathanson, *The Hermite-Sylvester criterion for real-rooted
polynomials*, arXiv:1911.01745 (2019), for a proof by interpolation.

## The criterion

Let `P` be a nonzero real zeta polynomial for a normalized real
MacWilliams eigenpolynomial at `q>1`. Put `Q(z)=P(z/sqrt(q))` and suppose

$$
 Q(z)=\epsilon z^M Q(1/z),\qquad \epsilon\in\{1,-1\},
 \quad Q(0)\ne0.
$$

Remove one copy of each forced endpoint factor:

$$
 B(z)=(z-1)^{(1-\epsilon)/2}
       (z+1)^{(1-\epsilon(-1)^M)/2}.
$$

The quotient `R=Q/B` is reciprocal of even degree `2g`. Consequently
there is a unique real polynomial `F` of degree `g` such that

$$
 R(z)=z^gF(z+z^{-1}).
$$

For `g=0`, all zeros of `Q` are already forced endpoints, and RH holds.
Otherwise normalize `F` to be monic. Let `s_k` be its Newton power sums,
including multiplicity, with `s_0=g`. They are computed from the
coefficients of `F`, without computing its roots. Define two `g` by `g`
real symmetric matrices, with indices `0,...,g-1`:

$$
 H=(s_{i+j}),\qquad K=(4s_{i+j}-s_{i+j+2}).
$$

**Proposition.** Every zero of `P` lies on `|T|=q^(-1/2)` if and only if

$$
 H\succeq0\quad\hbox{and}\quad K\succeq0. \tag{1}
$$

Together with the coefficient inversion already established in the main
paper, this is a finite necessary-and-sufficient condition in the weight
coefficients. For rational or real algebraic data it is an exact
decision procedure. Checking positive semidefiniteness requires all
principal minors, or an equivalent exact procedure; leading principal
minors alone are insufficient in the semidefinite case.

## Proof

The equation `z+z^(-1)=x` has both roots on the unit circle precisely
when `x` is real and belongs to `[-2,2]`. Thus it remains to characterize
polynomials whose roots all lie in that interval.

Write the distinct roots of `F` as `lambda_j`, of multiplicities `mu_j`.
For a real polynomial `h` of degree at most `g-1`, the two quadratic
forms are

$$
 h^\mathsf{T}Hh=\sum_j\mu_j h(\lambda_j)^2,
 \qquad
 h^\mathsf{T}Kh=\sum_j\mu_j(4-\lambda_j^2)h(\lambda_j)^2,
$$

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

## Status interpretation

- An effective all-degree coefficient criterion is therefore available
  through existing classical machinery.
- The low-genus classifications of Nishimura and Chinen–Imamura make
  this type of condition particularly explicit in small genera.
- This does not by itself characterize which infinite invariant rings
  or extremal families satisfy RH, and it proves no unbounded-degree
  positivity for the matrices attached to a specific unresolved family.

Accordingly, the survey labels the broader structural problem
**partially solved**, rather than treating the existence of this general
test as a new resolution of the entire research question.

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

$$
 p(T)=\prod_{i=1}^{2g}(1-\omega_iT),\qquad
 s_j=\sum_{i=1}^{2g}\omega_i^j,
$$

with multiplicities included. The reciprocal roots form a positive Weil
system exactly when the following finite tests all hold:

1. The monic polynomial `X^(2g)p(1/X)` belongs to `Z[X]`.
2. The positive functional equation
   `P(T)=q^g T^(2g)P(1/(qT))` holds, and (1) above certifies RH.
3. The multiplicities at the two possible real reciprocal roots
   `omega=+-sqrt(q)` are even.
4. For `1<=j<M`, the rational numbers

   $$
   B_j=\frac1j\sum_{d\mid j}\mu(j/d)(q^d+1-s_d)
   \tag{2}
   $$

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

$$
 \frac{p(T)}{(1-T)(1-qT)}
 =\prod_{j\ge1}(1-T^j)^{-B_j}
$$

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

$$
\begin{aligned}
 jB_j
 &\ge q^j-2gq^{j/2}
       -\sum_{1\le d\le j/2}(q^d+2gq^{d/2})\\
 &\ge q^j-\left(2g+\frac q{q-1}\right)q^{j/2}
       -\frac{2g\sqrt q}{\sqrt q-1}q^{j/4}\\
 &\ge x^4-(2g+2)x^2-7gx,\qquad x=q^{j/4}. \tag{3}
\end{aligned}
$$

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
  polynomials*, arXiv:1911.01745:
  <https://arxiv.org/abs/1911.01745>.
- K. Chinen and Y. Imamura, *On the Riemann hypothesis for self-dual
  weight enumerators of genera three and four*, SUT J. Math. 57 (2021),
  55–75:
  <https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf>.
- K. Chinen and T. Hiramatsu, *Zeta functions for linear codes and an
  analogue of the Riemann hypothesis: a survey of Iwan Duursma's work*,
  RIMS Kokyuroku 1361 (2004), 91–101, Definition 6.1 and Problem 6.3:
  <https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1361-11.pdf>.
