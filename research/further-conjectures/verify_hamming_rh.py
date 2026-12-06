#!/usr/bin/env python3
"""Exact certificates for hamming-rh.md; no approximate root finding."""
from fractions import Fraction as F
from math import comb
import json
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")


def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0


def small_certificate(q,m):
    c=F(5,7) if q==2 else F(3,5)
    D=q*m+q-2
    u=[F(1)]
    for i in range(1,m+1):
        u.append(u[-1]*F(q*(m-i+1),D-i+1))
    assert all(0<v<=1 for v in u)
    # Coefficients of E_i/c^i obtained directly by second differences.
    v=[(i+1)*u[i] for i in range(m+1)]+[F(0),F(0)]
    direct=[v[i]-(2*v[i-1] if i else 0)+(v[i-2] if i>=2 else 0)
            for i in range(m+3)]
    assert direct[0]==1
    assert direct[1]==F(-2*(q-2),D)
    for i in range(2,m+3):
        N=(q-1)**2*i**3-(3*q*(q-1)*m+4*q*q-5*q+1)*i+q*(q+1)*(m+1)
        assert direct[i]==u[i-2]*F(N,(D-i+2)*(D-i+1))
    bound=sum(abs(direct[i])*c**i for i in range(1,m+3))
    assert bound<1
    return bound


def symbolic_subtraction():
    i,m,q=sp.symbols("i m q")
    D=q*m+q-2
    numerator=((i+1)*q*q*(m-i+2)*(m-i+1)
               -2*q*i*(m-i+2)*(D-i+1)
               +(i-1)*(D-i+2)*(D-i+1))
    claim=((q-1)**2*i**3-(3*q*(q-1)*m+4*q*q-5*q+1)*i
           +q*(q+1)*(m+1))
    assert sp.expand(numerator-claim)==0
    assert sp.expand(claim.subs(q,2)-(i-1)*(i*i+i-6*m-6))==0
    assert sp.expand(claim.subs(q,3)-(4*i**3-(18*m+22)*i+12*m+12))==0


def verify_symmetrization(q,r):
    """Construct both code enumerators, then solve the zeta definition."""
    d=q**(r-1);n=(q**r-1)//(q-1);m=n-d-1;s=d-3
    simplex=[sp.Integer(1) if w==0 else sp.Integer(q**r-1) if w==d
             else sp.Integer(0) for w in range(n+1)]
    hamming=[]
    for w in range(n+1):
        v=choose(n,w)*(q-1)**w+(q**r-1)*sum(
            choose(n-d,w-j)*(q-1)**(w-j)*choose(d,j)*(-1)**j
            for j in range(w+1))
        assert v%q**r==0
        hamming.append(sp.Integer(v//q**r))
    gamma=sp.Integer(q)**(sp.Rational(2*r-n,2))
    weights=[sp.simplify((simplex[w]+gamma*hamming[w])/(1+gamma))
             for w in range(n+1)]
    assert weights[0]==1 and weights[1]==weights[2]==0 and weights[3]!=0
    C=[]
    for i in range(n-3+1):
        rhs=weights[3+i]/((q-1)*sp.Integer(comb(n,3+i)))
        correction=sum((-1)**(i-j)*comb(i+2,i-j)*C[j] for j in range(i))
        C.append(sp.simplify(rhs-correction))
    P=[sp.simplify(C[j]-(q*C[j-1] if j else 0)) for j in range(len(C))]
    a=[sp.Integer(comb(d+j-1,j)-q*choose(d+j-2,j-1)) for j in range(m+1)]
    normalizer=sp.Rational(n,comb(n,d))/(1+gamma)
    for j in range(len(P)):
        target=a[j-s] if 0<=j-s<=m else 0
        if j<=m:
            target+=sp.Integer(q)**(sp.Rational(n,2)+1-d-(m-j))*a[m-j]
        assert sp.simplify(P[j]-normalizer*target)==0,(q,r,j)
    # Independently check the reversal coefficients from the binomial a_j.
    D=q*m+q-2
    ratio=sp.Integer(1)
    for i in range(m+1):
        if i:
            ratio*=sp.Rational(m-i+1,D-i+1)
        assert sp.cancel(a[m-i]/a[m]-(i+1)*ratio)==0


def run():
    symbolic_subtraction()
    print("Symbolic adjacent-coefficient identity: verified.")
    bounds={}
    simple_bounds={(2,6):F(7,10),(2,14):F(2,5),(2,30):F(1,4),
                   (3,3):F(7,10),(3,12):F(3,10)}
    for (q,m),upper in simple_bounds.items():
        bound=small_certificate(q,m)
        assert bound<upper
        bounds[f"q={q},m={m}"]={"bound":str(bound),"less_than":str(upper)}
    print(json.dumps(bounds,indent=2))
    b2=F(300*62+3975,8*62*61)
    b3=F(6,5*(3*39+1))+F(675*39+4302,20*39*(2*39+1))
    assert b2==F(22575,30256)<1
    assert b3==F(122931,242372)<1
    assert F(5,7)**2>F(1,2) and F(3,5)**2>F(1,3)
    print(f"Analytic-tail starting bounds: binary {b2}; ternary {b3}.")
    for q,r in ((2,3),(2,4),(3,3),(3,4)):
        verify_symmetrization(q,r)
    print("Full code enumerators versus defining zeta equations: (q,r)=(2,3),(2,4),(3,3),(3,4).")
    print("All exact checks passed. The all-degree argument is in hamming-rh.md.")


if __name__=="__main__":
    run()
