# Exact finite certificates for C18, degrees 10 through 98

These certificates exclude every first-weight-two RH formal weight enumerator in the C18 ring in every even degree from 10 through 98. This is the complete finite prefix before the analytic tail beginning at degree 100; no separate small-degree exclusion is needed. The invariant Laplacian reduces any hypothetical higher-first-weight RH example to first weight two.

## Exact statement

Put

```math
q=2+2/\sqrt5,\qquad s=\sqrt q,\qquad a=q-1,\qquad
G=x^2+ay^2,
```

and

```math
\phi_\ell(x,y)=\sum_h(-1)^h\binom\ell{2h}a^h x^{\ell-2h}y^{2h}.
```

The negative eigenspace in degree $n$ has the harmonic basis

```math
H_\ell=G^{(n-\ell)/2}\phi_\ell,
\qquad \ell=10,30,50,\ldots\le n.
```

For the provisional first-weight-two zeta polynomial $`P(T)=\sum p_kT^k`$, let

```math
L=n/2-2,\quad
F(X)=\sum_{k=0}^L p_k s^{-k}U_{L-k}(X),\quad
D_r=\frac{F^{(r)}(1)}{2^r r!}.
```

For every degree in the table, the accompanying exact data specify strictly positive elements $`\lambda_r\in\mathbb Q(s)`$ such that

```math
\sum_{r\in S_n}\lambda_rD_r(H_\ell)=-p_0(H_\ell)
```

for every harmonic basis element. By linearity the identity holds throughout the negative eigenspace in degree $n$.

Under RH with actual first weight two,

```math
P(u/s)=(1-u^2)u^L F\left((u+u^{-1})/2\right),
```

and every zero of $F$ is in $`[-1,1]`$. Writing these zeros as $`x_j`$, the normalization gives

```math
1=P(1)=p_0(1-q)\prod_j(1-2s x_j+q),
```

so $`p_0<0`$. Every derivative $F^{(r)}(1)$ is therefore nonpositive. The left side of the certificate identity is nonpositive while $`-p_0>0`$, a contradiction.

## Certificate supports

The full exact coefficients, as rational polynomial expressions in $s$, are in the JSON data. The table records which endpoint derivatives occur.

| Degree $n$ | Dimension | Derivative indices $`S_n`$ |
|---:|---:|---|
| 10 | 1 | 0 |
| 12 | 1 | 0 |
| 14 | 1 | 0 |
| 16 | 1 | 0 |
| 18 | 1 | 0 |
| 20 | 1 | 0 |
| 22 | 1 | 0 |
| 24 | 1 | 0 |
| 26 | 1 | 0 |
| 28 | 1 | 0 |
| 30 | 2 | 2, 3 |
| 32 | 2 | 1, 3 |
| 34 | 2 | 2, 3 |
| 36 | 2 | 2, 3 |
| 38 | 2 | 3, 4 |
| 40 | 2 | 2, 4 |
| 42 | 2 | 3, 4 |
| 44 | 2 | 3, 4 |
| 46 | 2 | 4, 5 |
| 48 | 2 | 0, 5 |
| 50 | 3 | 0, 5, 6 |
| 52 | 3 | 0, 5, 6 |
| 54 | 3 | 0, 5, 6 |
| 56 | 3 | 0, 4, 6 |
| 58 | 3 | 0, 1, 6 |
| 60 | 3 | 0, 6, 7 |
| 62 | 3 | 3, 5, 7 |
| 64 | 3 | 0, 4, 7 |
| 66 | 3 | 0, 3, 7 |
| 68 | 3 | 0, 7, 8 |
| 70 | 4 | 4, 5, 8, 9 |
| 72 | 4 | 5, 6, 9, 10 |
| 74 | 4 | 5, 6, 9, 10 |
| 76 | 4 | 5, 6, 9, 10 |
| 78 | 4 | 5, 6, 9, 10 |
| 80 | 4 | 5, 6, 10, 11 |
| 82 | 4 | 6, 7, 10, 11 |
| 84 | 4 | 6, 7, 10, 11 |
| 86 | 4 | 6, 7, 10, 11 |
| 88 | 4 | 6, 7, 11, 12 |
| 90 | 5 | 0, 7, 8, 11, 12 |
| 92 | 5 | 0, 7, 8, 12, 13 |
| 94 | 5 | 0, 7, 8, 12, 13 |
| 96 | 5 | 0, 8, 9, 12, 13 |
| 98 | 5 | 0, 8, 9, 13, 14 |

## Independent exact verification

Run:

```text
python verify_c18_finite.py
```

The verifier uses only the Python standard library. It performs rational arithmetic in

```math
\mathbb Q[s]/(5s^4-20s^2+16),\qquad s^4=4s^2-16/5.
```

It verifies the complete degree list $`10,12,\ldots,98`$, recomputes every coefficient of every relevant harmonic basis polynomial, checks independently that $`p_0(H_\ell)=(n-\ell^2)/(n(n-1))`$, recomputes all derivative functionals, and verifies the exact field identities. It proves each multiplier is strictly positive by rational interval evaluation at the isolated root in $(1.7,1.71)$. All validation conditions raise errors explicitly, and remain active when Python is run with optimization.

The coefficient inversion used in the independent verifier is as follows. Write

```math
H_\ell=\sum_h b_h a^h x^{n-2h}y^{2h}.
```

For $`0\le k\le L`$,

```math
\frac{p_k}{s^k}=s^{-k}\sum_{h=1}^{\lfloor(k+2)/2\rfloor}
\frac{b_h a^{h-1}}{\binom n{2h}}
\left(\binom{k+1}{2h-1}-q\binom{k}{2h-1}\right).
```

Then

```math
D_r=\sum_{k=0}^L \frac{p_k}{s^k}
\binom{L-k+r+1}{2r+1},
```

using $`U_j^{(r)}(1)=2^r r!\binom{j+r+1}{2r+1}`$.

Floating-point linear programming was used only to discover derivative supports. It is not used by the verifier, and no floating-point fact is needed for the proof. The coefficients themselves are fully specified rational expressions in the data file.

## SHA-256 checksums

- `c18_finite_certificates.json`: `a40f1c7f7355111666a4964a91f73e88c60bb1aa17a75e01c8121338bbdfe1f3`
- `verify_c18_finite.py`: `0183bd467e55c7508f5da93cb825235dd2b549d9aca2fc774f559bec78570988`
