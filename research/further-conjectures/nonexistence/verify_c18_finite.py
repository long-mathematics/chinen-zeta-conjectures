#!/usr/bin/env python3
"""Verify exact C18 certificates for every even degree 10 through 98.

Python 3 standard library only. No numerical linear algebra is used.

Let q=2+2/sqrt(5), s=sqrt(q), G=x^2+(q-1)y^2 and
phi_l=sum_h (-1)^h binom(l,2h)(q-1)^h x^(l-2h)y^(2h).
The degree-n negative eigenspace has basis H_l=G^((n-l)/2)phi_l,
where l=10,30,50,...<=n. For the provisional first-weight-2 zeta
polynomial P(T)=sum p_k T^k put L=n/2-2 and
 F(x)=sum_{k=0}^L p_k*s^(-k)*U_{L-k}(x),
 D_r=F^(r)(1)/(2^r*r!).

The accompanying data give strictly positive lambda_r with the exact
identity sum_r lambda_r D_r(H_l) = -p_0(H_l) for each basis element.
For an actual first-weight-2 RH example, p_0<0 and D_r<=0 for every r,
so the identity is impossible. Higher first weights reduce to smaller
degrees by the invariant radial Laplacian, as explained in the proof.

All field calculations below are in Q[s]/(5s^4-20s^2+16). Positivity
is checked by rational interval arithmetic, at the uniquely isolated
root in (1.7,1.71). The data contain the complete exact lambda values.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import sys

ZERO=(Q(0),)*4
ONE=(Q(1),Q(0),Q(0),Q(0))
S=(Q(0),Q(1),Q(0),Q(0))
Q_FIELD=(Q(0),Q(0),Q(1),Q(0))
A=(-Q(1),Q(0),Q(1),Q(0))
S_INVERSE=(Q(0),Q(5,4),Q(0),-Q(5,16))


def check(condition,message):
    if not condition:
        raise ValueError(message)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(x,a):
    return tuple(a*b for b in x)


def multiply(x,y):
    z=[Q(0)]*7
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[i+j]+=a*b
    # s^4=4s^2-16/5.
    for k in (6,5,4):
        z[k-2]+=4*z[k]
        z[k-4]-=Q(16,5)*z[k]
    return tuple(z[:4])


def powers(x,n):
    out=[ONE]
    for _ in range(n):
        out.append(multiply(out[-1],x))
    return out


def binom(n,k):
    return comb(n,k) if 0<=k<=n else 0


def convolution(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[i+j]+=a*b
    return z


def harmonic_basis(n):
    result=[]
    for ell in range(10,n+1,20):
        radial=(n-ell)//2
        phi=[(-1)**h*comb(ell,2*h) for h in range(ell//2+1)]
        gpower=[comb(radial,h) for h in range(radial+1)]
        result.append((ell,convolution(phi,gpower)))
    return result


def zeta_coefficients(n,b):
    L=n//2-2
    ap=powers(A,n//2)
    si=powers(S_INVERSE,L)
    result=[]
    for k in range(L+1):
        pk=ZERO
        for h in range(1,(k+2)//2+1):
            v=add(scale(ONE,binom(k+1,2*h-1)),
                  scale(Q_FIELD,-binom(k,2*h-1)))
            v=multiply(ap[h-1],v)
            pk=add(pk,scale(v,Q(b[h],comb(n,2*h))))
        result.append(multiply(pk,si[k]))
    return result


def endpoint_derivative(r,R):
    L=len(R)-1
    result=ZERO
    for k,Rk in enumerate(R):
        result=add(result,scale(Rk,binom(L-k+r+1,2*r+1)))
    return result


def read_element(coefficients):
    check(1<=len(coefficients)<=4,'Field element has wrong degree')
    result=[Q(0)]*4
    for k,c in enumerate(reversed(coefficients)):
        result[k]=Q(c)
    return tuple(result)


def interval_multiply(x,y):
    candidates=[a*b for a in x for b in y]
    return min(candidates),max(candidates)


def interval_evaluate(x,interval):
    result=(Q(0),Q(0))
    for coefficient in reversed(x):
        result=interval_multiply(result,interval)
        result=(result[0]+coefficient,result[1]+coefficient)
    return result


def minpoly(x):
    return 5*x**4-20*x**2+16


def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('c18_finite_certificates.json')
    raw=path.read_bytes()
    data=json.loads(raw)
    check(data['m']==10,'Wrong m')
    check(data['s_minpoly_coefficients']==[5,0,-20,0,16],'Wrong minimal polynomial')
    lo,hi=map(Q,data['s_isolating_interval'])
    check(Q(17,10)<lo<hi<Q(171,100),'Root interval outside prescribed branch')
    check(minpoly(lo)<0<minpoly(hi),'Interval does not isolate the prescribed root')
    # f'(s)=20s(s^2-2)>0 on (1.7,1.71), hence this is the desired root.
    check(multiply(S,S_INVERSE)==ONE,'Field inverse check failed')
    cases=data['cases']
    check([c['n'] for c in cases]==list(range(10,100,2)),'Missing or extra degree')
    total_identities=0
    total_positive_coefficients=0
    print('data_sha256='+sha256(raw).hexdigest())
    for case in cases:
        n=case['n']
        support=case['support']
        check(len(support)==len(set(support)),'Repeated derivative index')
        check(all(isinstance(r,int) and 0<=r<=n//2-2 for r in support),'Invalid derivative index')
        lam=[read_element(c) for c in case['lambda_coefficients']]
        check(len(lam)==len(support),'Mismatched coefficient count')
        for coefficient in lam:
            lower,upper=interval_evaluate(coefficient,(lo,hi))
            check(lower>0,f'Uncertified positivity at n={n}')
            total_positive_coefficients+=1
        basis=harmonic_basis(n)
        for ell,b in basis:
            R=zeta_coefficients(n,b)
            check(R[0]==scale(ONE,Q(n-ell*ell,n*(n-1))),f'Failed independent p0 formula at n={n}, ell={ell}')
            value=ZERO
            for r,coefficient in zip(support,lam):
                value=add(value,multiply(coefficient,endpoint_derivative(r,R)))
            check(value==scale(R[0],-1),f'Failed identity at n={n}, ell={ell}')
            total_identities+=1
        print(f'n={n} dimension={len(basis)} support={support} identities=EXACT positivity=RATIONAL_INTERVAL')
    print(f'PASS: {len(cases)} degrees; {total_identities} exact field identities; {total_positive_coefficients} strict rational positivity certificates.')


if __name__=='__main__':
    main()
