# Chinen’s zeta conjectures for weight enumerators

This repository tracks four problems about Duursma zeta polynomials. For a weight enumerator with parameter $q$, the Riemann hypothesis (RH) means that every zero of its zeta polynomial $P(T)$ lies on the circle $|T|=1/\sqrt q$. The two research notes here concern $q=3/2$.

## 1. Extremal invariants and anti-invariants at $q=3/2$

Chinen’s **Conjecture 5** gives upper bounds for the first nonzero weight $d$. The **unnumbered conjecture immediately following it** asks whether all extremal enumerators of both MacWilliams signs satisfy RH. [Chinen, §3, p. 181](https://www.math.okayama-u.ac.jp/mjou/mjou63/_11_Chinen.pdf#page=7)

The first note proves both weight bounds are sharp in every admissible positive degree. In degree $n$, with MacWilliams sign $(-1)^\epsilon$ for $\epsilon\in\{0,1\}$, there is a unique normalized extremal enumerator and its first weight is $3(1+\lfloor(n-12\epsilon)/24\rfloor)$. The accompanying certificate places all **721,592 zeros** from 400 invariant and 399 anti-invariant extremal polynomials through degree 2400 on the circle of radius $\sqrt{2/3}$. It also certifies that each zero is simple. [Weight bounds and finite certificate (PDF)](q-3-2/chinen.pdf) · [LaTeX](q-3-2/chinen.tex) · [Verifier](q-3-2/verify_chinen.py)

The second note proves that, for invariants of degree $24k$ with $k\ge2$, at least $12k-4$ of the $18k-4$ zeta zeros lie on the circle, counted with multiplicity. **Open:** prove the circle property for every zero in unbounded degree for each sign. In the $24k$ invariant class, it suffices to show that the four zeros of $E(T)=(3T^2-6T+4)(3T^2-3T+1)$ are the only off-circle zeros of the transform $E(T)P_k(T)$. [Uniform circle-zero count (PDF)](q-3-2/face-count.pdf) · [LaTeX](q-3-2/face-count.tex) · [Verifier](q-3-2/verify_face.py)

## 2. Sign-changing analogues of Duursma’s conjecture

Here the MacWilliams transform sends $W$ to $-W$. Chinen’s original question concerns extremal binary doubly even (Type II) formal weight enumerators. The signed functional equation forces zeros at $T=\pm1/\sqrt2$. **Open:** prove that every remaining zero lies on that circle in every admissible degree. Chinen also conjectures all-degree RH for the sign-changing Type I and Type IV families, with radii $1/\sqrt2$ and $1/2$, respectively. The related Duursma manuscript treats the invariant families of classical Types I–IV. [Chinen, Problem 3.3](https://doi.org/10.3792/pjaa.81.168) · [Chinen, Conjecture 3.7](https://arxiv.org/pdf/1709.03396) · [Duursma research repository](https://github.com/long-mathematics/duursma-extremal-enumerators)

## 3. Extremal invariants at $q=4/3$

Chinen’s Conjecture 4.5 predicts RH for every extremal invariant in $R_{4/3}$. His Theorem 4.6 proves that for $k\ge1$,

$$
P_{12k-2}(T)=(4T^2-6T+3)P_{12k}(T).
$$

The two additional zeros $(3\pm i\sqrt3)/4$ have modulus $\sqrt3/2$, so RH in either degree implies RH in the other. **Open:** prove RH for all admissible degrees. The reduction couples the classes $0$ and $10$ modulo 12. The classes $2,4,6,8$ also require an all-degree argument. [Chinen, Conjecture 4.5 and Theorem 4.6](https://arxiv.org/pdf/1709.03396#page=19)

## 4. The Chinen–Imamura parameter family

For $W_{m,q}(x,y)=(x^2+(q-1)y^2)^m$, the authors pose two questions with different quantifiers.

- **Conjecture 6.1, open.** For every integer $m\ge2$, find a real $q>0$, $q\ne1$, near 1 for which $W_{m,q}$ satisfies RH. The choice of $q$ may depend on $m$.
- **Conjecture 6.3, open in the exclusion direction.** At $q=2$, the cases $m=2,3,4,5$ satisfy RH. It remains to prove that for every $m\ge6$ there is a zero off the circle $|T|=1/\sqrt2$.

The paper gives low-genus criteria and works out the case $m=5$, $q=2$ in Example 5.1. [Chinen–Imamura, §§5–6](https://doi.org/10.55937/sut/1622825731)

## Reproduce the $q=3/2$ checks

Run from the repository root with [uv](https://docs.astral.sh/uv/). Both commands use Python 3.13.

```sh
uv run --python 3.13 --with python-flint==0.9.0 q-3-2/verify_chinen.py 2400
uv run --python 3.13 --with python-flint==0.9.0 --with sympy==1.14.0 q-3-2/verify_face.py
```

The first command constructs the zeta polynomials over the rationals and counts zeros using rigorous interval signs. Expected totals are **360,200** zeros for sign $+1$ and **361,392** for sign $-1$. The second checks two algebraic coordinate identities, the full degree-48 transform, and a Rouché certificate for the auxiliary polynomial in degree 240.
