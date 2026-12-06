# Signed Type III: exclusion of the last real-pair obstruction

**Status: a stronger partial result, not a proof of C04.** This note
completes the real-zero analysis in every degree class. Every extremal
signed Type III zeta polynomial now has at most four zeros off its
critical circle, counted with multiplicity. If RH fails, the exceptions
are exactly one nonreal reciprocal-conjugate quartet. The two forced real
critical-circle zeros are simple. Eliminating that possible quartet
remains open.

The argument below is new to the December 6, 2026 second pass. It uses
the exact coefficient transform and circle-count lemma already proved in
[signed-type-iii.md](signed-type-iii.md). It does not assume any numerical
root computation, and does not concern either of the two excluded
extremal RH assertions at $q=3/2$.

## 1. The class that remained

For degrees $n=12k+10$, $`k\ge1`$, set $m=3k-1$ and $N=2m+10$. Put

```math
 U(z)=1+\sqrt3z+z^2,\qquad
 B(z)=(1+z^2)(1+4z/\sqrt3+z^2),
```

```math
 F_m(z)=U(z)^m(1-z^2)(U(z)^2+z^2)B(z),
 \qquad R_m=\mathcal D_{m,N}F_m,
```

where

```math
 \mathcal D_{m,N}\left(\sum_{j=0}^N f_jz^j\right)
 =\sum_{j=0}^N(m+j)!(m+N-j)!f_jz^j.
```

The existing coefficient identity says

```math
 R_m(z)\asymp(1+z^2)P(z/\sqrt3), \tag{1}
```

with a nonzero scalar. The existing circle count leaves at most six
off-circle zeros. We prove that $`R_m`$ has no real zeros except the simple
zeros $`\pm1`$. In fact the proof works for every integer $`m\ge0`$.

Write $p=2m+N+2=4m+12$. The beta integral and anti-reciprocity give,
for either choice of sign and every $`r>0`$,

```math
 \frac{R_m(\pm r)}{(p-1)!r^{m+N+1}}
 =\int_0^1 u^mF_m(\pm u)K_r(u)\,du,
 \quad
 K_r(u)=\frac1{(u+r)^p}-\frac1{(1+ru)^p}. \tag{2}
```

This is the same reciprocal pairing used for the $`n\equiv6\pmod{12}`$
class in the earlier note. When $`0<r<1`$ and $`0<u<1`$, $`K_r(u)>0`$.
Since $`F_m(u)>0`$ there, (2) already proves $`R_m(r)>0`$.

For the negative argument all factors in $`u^mF_m(-u)`$ are positive
on $(0,1)$ except

```math
 1-4u/\sqrt3+u^2=(u-1/\sqrt3)(u-\sqrt3).
```

Thus its sign changes exactly once, from positive to negative, at
$`u_0=1/\sqrt3`$. The following elementary lemma handles that sign change.

## 2. A monotone ratio for the paired kernels

**Lemma.** Let $p$ be a positive integer, $`0<r<1`$, and

```math
 w(u)=\frac{1-u}{(1+u)^{p+1}}\qquad(0<u<1).
```

Then $`K_r(u)/w(u)`$ is positive and decreasing in $u$. Consequently, if
a real integrable function $a$ is nonnegative before some $`u_0\in(0,1)`$
and nonpositive after it, and

```math
 \int_0^1 a(u)w(u)\,du>0,
```

then $`\int_0^1a(u)K_r(u)\,du>0`$, provided these integrals exist.

*Proof.* Set

```math
 x=\frac{1-u}{1+u},\qquad s=\frac{1-r}{1+r}.
```

Both belong to $(0,1)$, and direct substitution gives

```math
 \frac{K_r(u)}{w(u)}
 =\left(\frac2{1+r}\right)^p
   \frac{(1-sx)^{-p}-(1+sx)^{-p}}{x}
 =2\left(\frac2{1+r}\right)^p
   \sum_{j\ge0}\binom{p+2j}{2j+1}s^{2j+1}x^{2j}. \tag{3}
```

The convergent series has positive coefficients and increases with $x$;
$x$ decreases with $u$. Write $`h=K_r/w`$. On both sides of the sign
change one has

```math
 a(u)w(u)h(u)\ge h(u_0)a(u)w(u).
```

Integration proves the conclusion, since $`h(u_0)>0`$. $`\square`$

It therefore suffices to prove

```math
 I_m:=\int_0^1 u^mF_m(-u)\frac{1-u}{(1+u)^{p+1}}\,du>0. \tag{4}
```

## 3. An explicit positive lower bound for every degree

Set

```math
 A=2+\sqrt3,\qquad B=2+4/\sqrt3,\qquad v=t(1-t).
```

In (4) substitute $t=u/(1+u)$. All denominator powers cancel because
$p=4m+12$. The resulting expression is

```math
 I_m=\int_0^{1/2}
 [v(1-Av)]^m(1-2t)^2
 \bigl((1-Av)^2+v^2\bigr)(1-2v)(1-Bv)\,dt. \tag{5}
```

The integrand is invariant under $`t\mapsto1-t`$, so its integral over
$`[0,1]`$ equals $`2I_m`$. The base $v(1-Av)$ is nonnegative throughout:
$`0\le v\le1/4`$ and $`A<4`$.

Consider

```math
 E=[1/8,1/4]\cup[3/4,7/8],\qquad |E|=1/4.
```

On $E$, $`7/64\le v\le3/16`$. Since $`A<15/4`$, concavity and the two
endpoint values give

```math
 v(1-Av)>\frac1{20}.
```

Indeed, the corresponding rational lower bounds at the endpoints are
$1057/16384$ and $57/1024$, both greater than $1/20$. Also, on $E$,

```math
 (1-2t)^2\ge\frac14,\qquad
 (1-Av)^2+v^2>\left(\frac{19}{64}\right)^2,
```

```math
 (1-2v)(1-Bv)>\frac{15}{128},
```

where the last inequality follows from $`B<13/3`$. Thus the positive
contribution from $E$ is greater than

```math
 c_+\left(\frac1{20}\right)^m,
 \qquad c_+=\frac14\cdot\frac14
                  \left(\frac{19}{64}\right)^2\frac{15}{128}
              =\frac{5415}{8388608}. \tag{6}
```

The integrand can be negative only when $`v>1/B>3/13`$. This set is
contained in $(1/4,3/4)$ and has length less than $1/2$. Since $`A>11/3`$
and $v(1-11v/3)$ decreases on $`[3/13,1/4]`$,

```math
 0<v(1-Av)<\frac6{169}<\frac1{20}.
```

On the same negative set,

```math
 (1-2t)^2<\frac1{13},\qquad
 (1-Av)^2+v^2<\frac4{169}+\frac1{16},
```

```math
 (1-2v)(Bv-1)<\frac7{13}\cdot\frac1{12}.
```

Therefore the absolute value of the entire negative contribution is
less than

```math
 c_-\left(\frac1{20}\right)^m,
 \qquad
 c_-=\frac12\cdot\frac1{13}
        \left(\frac4{169}+\frac1{16}\right)
        \frac7{13}\cdot\frac1{12}
      =\frac{1631}{10967424}. \tag{7}
```

The difference is the positive rational number

```math
 c_+-c_-=\frac{357084229}{718761099264}>0. \tag{8}
```

Equations (5)--(8) prove the uniform bound

```math
 2I_m>(c_+-c_-)20^{-m}>0 \qquad(m\ge0). \tag{9}
```

No limiting or finite-degree argument is involved.

## 4. Consequences for the zeta zeros

Apply the lemma to $`a(u)=u^mF_m(-u)`$. Equations (2), (4), and (9)
give $`R_m(-r)>0`$ for every $`0<r<1`$. The positive-argument calculation
gave $`R_m(r)>0`$ on the same interval. Anti-reciprocity excludes all real
roots outside $`[-1,1]`$, and the constant coefficient is nonzero.

The endpoint roots are simple as well. In (2),

```math
 \left.\frac{\partial K_r(u)}{\partial r}\right|_{r=1}
   =-p\frac{1-u}{(1+u)^{p+1}}.
```

At $r=1$ the integral itself vanishes, so differentiation of the positive
prefactor in (2) contributes zero. At the negative argument (4) proves
that the derivative with respect to $r$ is strictly negative; at the
positive argument every remaining factor is positive, giving the same
strict sign. Thus neither endpoint can have multiplicity greater than
one. Differentiation under the integral is justified by bounded smooth
integrands for $r$ in a fixed neighborhood of 1.

By (1), the same real-zero conclusions hold for the zeta polynomial.
The earlier bound of six exceptional zeros, real coefficients, and the
reciprocal symmetry now leave at most four: every nonreal off-circle
zero belongs to a quartet of four distinct zeros, with equal
multiplicities. The $k=0$ member in this degree class has trace
$X^2-6$ in the unscaled coordinate $X=3T+T^{-1}$; its roots
$`\pm\sqrt6`$ lie in $`(-2\sqrt3,2\sqrt3)`$, so it already satisfies RH.

The earlier note proves these same conclusions in the $`n\equiv6`$
class and transports them to $`n\equiv2`$ using
$`P_{n-4}(T)=(1-3T+3T^2)P_n(T)`$. The multiplier's roots are nonreal
points on the critical circle. This proves the assertion in the opening
paragraph for **all** admissible degrees.

**Remaining gap.** The proof excludes every additional real zero. It
does not exclude one nonreal reciprocal-conjugate quartet. Accordingly
C04 remains partially solved; this note must not be cited as an
all-degree RH theorem.

## Exact verification and references

The accompanying
[verify_signed_type_iii_real_support.py](verify_signed_type_iii_real_support.py)
checks the kernel substitutions, the transformed residual in (5), and
all rational constants and inequalities used in (6)--(9). It performs
no floating-point root scan. The analytic argument above supplies the
unbounded-degree quantifier.

The original conjectural assertion and the published degree-lowering
identity are cited precisely in
[signed-type-iii.md](signed-type-iii.md): K. Chinen, *Zeta functions for
formal weight enumerators and the extremal property*, Proc. Japan Acad.
Ser. A **81** (2005), 168--173, Section 4, and K. Chinen, *On some
families of invariant polynomials divisible by three and their zeta
functions*, Math. J. Okayama Univ. **63** (2021), 175--182, Theorem 1.2.
The coefficient transform and the circle count used here are proved
in that repository note; the present kernel-ratio argument and explicit
endpoint estimate are self-contained.
