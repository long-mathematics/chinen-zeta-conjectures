#!/usr/bin/env python3
"""Exact algebraic checks for dihedral-bounds.md.

The proof is uniform in degree and in a>0. These checks compare its residue
formula with a separate triangular construction and test differential/zeta
transport from the defining coefficient identity.
"""
from math import comb
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run Python with -O.")

t, a, x, y, T = s.symbols("t a x y T")


def forms(ell, parameter):
    G = 1 + parameter*t
    F = sum((-1)**h*comb(ell, 2*h)*parameter**h*t**h
            for h in range(ell//2+1))
    B = sum(s.Rational((-1)**h*comb(ell, 2*h+1), ell)*parameter**h*t**h
            for h in range((ell-1)//2+1))
    return G, F, B


def series_coefficient(expr, index):
    return s.expand(s.series(expr, t, 0, index+1).removeO()).coeff(t, index)


def extremal(ell, parameter, eps, k, r):
    """Direct triangular cancellation, without using the residue formula."""
    G, F, B = forms(ell, parameter)
    N = ell*k+r
    basis = [s.Poly(s.expand(F**eps * G**(N-ell*j) * t**j * B**(2*j)),t)
             for j in range(k+1)]
    W = basis[0]
    coeffs = [s.Integer(1)]
    for j in range(1, k+1):
        cj = -W.nth(j)  # basis[j] has coefficient 1 at its first power t^j
        coeffs.append(cj)
        W += basis[j].mul_ground(cj)
    return W, coeffs


def zeta(n, d, W, q):
    """Solve the original triangular coefficient equations."""
    c = []
    for i in range(n-d+1):
        weight = W.nth((d+i)//2) if (d+i)%2 == 0 else 0
        rhs = weight / ((q-1)*s.Integer(comb(n,d+i)))
        correction = sum((-1)**(i-j)*comb(d+i-1,i-j)*c[j] for j in range(i))
        c.append(s.cancel(rhs-correction))
    return s.Poly(sum(s.cancel(c[j]-(q*c[j-1] if j else 0))*T**j
                      for j in range(len(c))), T)


def differential(n, W, parameter):
    coeffs = {}
    for j in range(W.degree()+1):
        val = W.nth(j)*(n-2*j)*(n-2*j-1)
        val += W.nth(j+1)*(2*j+2)*(2*j+1)/parameter
        coeffs[j] = s.cancel(val/(n*(n-1)))
    return s.Poly.from_dict({(j,):v for j,v in coeffs.items()},t)


def run():
    # All identities retain the formal parameter a; no numerical rounding.
    for ell in range(3,17):
        G,F,B = forms(ell,a)
        assert s.expand(F*F+ell*ell*a*t*B*B-G**ell) == 0, ell
        assert s.expand((B+2*t*s.diff(B,t))*G-ell*t*B*s.diff(G,t)-F) == 0, ell
    print("Polynomial norm and Jacobian identities: ell=3,...,16, symbolic a.")

    checks = 0
    for ell in (3,4,5,6,8,10,12):
        parameter = s.Rational(1,3) if ell%2==0 else s.Rational(7,3)
        G,F,B = forms(ell,parameter)
        for eps in (0,1):
            for k in range(3):
                for r in range(ell):
                    if eps==k==r==0:
                        continue
                    N=ell*k+r
                    W,c = extremal(ell,parameter,eps,k,r)
                    assert W.nth(0)==1
                    assert all(W.nth(j)==0 for j in range(1,k+1))
                    if eps:
                        next_c=series_coefficient(G**(ell-r-1)/B**(2*k+3),k+1)
                        assert next_c>0
                    else:
                        next_c=-N*parameter/s.Integer(k+1)*series_coefficient(
                            G**(ell-r-1)/B**(2*k+2),k)
                        assert next_c<0
                    assert s.cancel(W.nth(k+1)+next_c)==0,(ell,eps,k,r)
                    checks+=1
    print(f"Residue formula versus independent triangular construction: {checks} cases.")

    transports=0
    for ell,parameter in ((3,s.Integer(3)),(4,s.Integer(1)),
                          (5,s.Rational(7,3)),(6,s.Rational(1,3)),
                          (8,s.Rational(5,2))):
        for eps in (0,1):
            for k in (1,2):
                n=eps*ell+2*ell*k
                W,_=extremal(ell,parameter,eps,k,0)
                target,_=extremal(ell,parameter,eps,k-1,ell-1)
                DW=differential(n,W,parameter)
                assert DW==target,(ell,eps,k)
                P=zeta(n,2*k+2,W,1+parameter)
                Pstar=zeta(n-2,2*k,target,1+parameter)
                mult=s.Poly(T*T+(1-T)**2/parameter,T)
                multiplied=mult*P
                if (ell,parameter) in ((3,s.Integer(3)),(4,s.Integer(1)),
                                       (6,s.Rational(1,3))):
                    assert Pstar==multiplied,(ell,eps,k)
                else:
                    assert Pstar==s.Poly(sum(multiplied.nth(j)*T**j
                        for j in range(n-(2*k+2)+1)),T),(ell,eps,k)
                transports+=1
    print(f"Differential extremal transport and independent zeta identity: {transports} cases.")


if __name__ == "__main__":
    run()
