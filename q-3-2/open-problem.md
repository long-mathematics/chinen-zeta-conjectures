# The remaining q=3/2 Riemann hypotheses

**Status, December 5, 2026: both all-degree RH assertions remain unresolved.**
The new signed-classical, q=4/3, and Chinen–Imamura proofs do not settle either
MacWilliams sign here.

## What is proved

The [first note](chinen.pdf) proves sharp first-weight bounds and uniqueness of
the normalized extremal enumerator in every admissible degree. With
MacWilliams sign $(-1)^\epsilon$, the first weight is

$$
d_{\max}=3\left(1+\left\lfloor\frac{n-12\epsilon}{24}\right\rfloor\right),
\qquad \epsilon\in\{0,1\}.
$$

The first surviving coefficient satisfies $(-1)^\epsilon A_{d_{\max}}>0$.
This resolves Chinen's Conjecture 5. The separate, unnumbered RH conjecture
immediately following it remains open.

The repository's certificate through degree 2400 contains 400 invariant and
399 anti-invariant polynomials and 721,592 simple critical-circle zeros. The
December 5 audit reran the initial range through degree 240, certifying 7,352
zeros. Neither finite range establishes the unbounded-degree statement.

For invariant degree $24k$, $k\ge2$, the [second note](face-count.pdf) proves
that at least $12k-4$ of the $18k-4$ zeta zeros lie on the critical circle,
counted with multiplicity.

## A precise uniform target

The degree-$24k$ transform introduces

$$
E(T)=(3T^2-6T+4)(3T^2-3T+1).
$$

Its four zeros have moduli $2/\sqrt3$ and $1/\sqrt3$, whereas the critical
radius is $\sqrt{2/3}$. In this class, it suffices to prove that these four
prescribed zeros are the only off-circle zeros of $E(T)P_k(T)$, uniformly in
$k$. The other degree classes and the negative MacWilliams sign also need
uniform arguments.

## Why the other proofs do not close this case

The [signed-classical proof](../signed-classical/signed-classical.pdf) reduces
to residual Euler polynomials of bounded degree whose shifts are all real and
inside the required decay interval. The [q=4/3 proof](../q-4-3/chinen.pdf) uses
a quadratic residual multiplier to leave at most one off-circle reciprocal
pair; two endpoint inequalities exclude that pair.

The available q=3/2 face-coordinate multiplier has degree growing with the
parameter and can have nonreal roots. Such roots obstruct the same
factor-by-factor real-shift proof, but are not counterexamples to RH for the
zeta polynomial. The existing note also proves that a proposed second-order
transform cannot have the required all-circle input in all degrees: the
corresponding variance would tend to $-1/54$.

The remaining need is therefore a uniform zero-count argument that controls
the combined operators or otherwise proves the four-exception bound. The
current work proves neither the all-degree assertion nor its negation.
