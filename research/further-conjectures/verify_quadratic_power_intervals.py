#!/usr/bin/env python3
"""Exact Sturm certificate for the complete m=5,6 RH parameter intervals."""
from math import comb
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions are essential; do not run with -O.")

X,q,T=s.symbols("X q T")
F5=(7*X**4+7*(q-2)*X**3+3*(6-13*q)*X**2
    -(18*q*q-48*q+16)*X+27*q*q-28*q+8)
F6=(21*X**5+21*(q-2)*X**4-7*(20*q-8)*X**3
    -7*(11*q*q-28*q+8)*X**2+(187*q*q-164*q+40)*X
    +33*q**3-110*q*q+72*q-16)
D5=224*q**6-51*q**5+3132*q**4-3940*q**3+2400*q*q-864*q+128
E5=-400*q**5+929*q**4-472*q**3+640*q*q-320*q+64
D6=(11861136*q**14+23058420*q**13+71350153*q**12
    +175248696*q**11+458188256*q**10-2175698752*q**9
    +3500665920*q**8-3524685312*q**7+2559083520*q**6
    -1396039680*q**5+571662336*q**4-170917888*q**3
    +35192832*q*q-4456448*q+262144)
E6=3721*q**6-5232*q**5-780*q**4-5120*q**3+3840*q*q-1536*q+256


def direct_zeta(m):
    n=2*m;d=2
    W={2*j:s.Integer(comb(m,j))*(q-1)**j for j in range(1,m+1)}
    c=[]
    for i in range(n-d+1):
        rhs=W.get(d+i,0)/((q-1)*s.Integer(comb(n,d+i)))
        corr=sum((-1)**(i-j)*comb(d+i-1,i-j)*c[j] for j in range(i))
        c.append(s.cancel(rhs-corr))
    return s.Poly(sum(s.cancel(c[j]-(q*c[j-1] if j else 0))*T**j
                      for j in range(len(c))),T)


def isolate(poly,intervals):
    P=s.Poly(poly,q)
    assert P.count_roots(0,s.oo)==len(intervals)
    assert s.degree(s.gcd(P,P.diff()))==0
    for lo,hi in intervals:
        lo=s.Rational(lo);hi=s.Rational(hi)
        assert P.eval(lo)!=0 and P.eval(hi)!=0
        assert P.count_roots(lo,hi)==1
    return [(s.Rational(lo),s.Rational(hi)) for lo,hi in intervals]


def run():
    for m,F,den in ((5,F5,63),(6,F6,231)):
        P=direct_zeta(m)
        trace=s.Poly(s.expand((-T)**(m-1)*F.subs(X,-q*T-1/T)/den),T)
        assert P==trace
    print("Both trace formulas independently match the defining zeta equations.")
    cubic=21*q**3+72*q*q-60*q+16
    assert s.expand(s.discriminant(F5,X)-1701*cubic*D5)==0
    assert s.expand(s.discriminant(F6,X)-4108797*D6)==0
    assert s.expand(s.resultant(F5,X*X-4*q,X)-E5)==0
    assert s.expand(s.resultant(F6,X*X-4*q,X)-E6)==0
    assert s.Poly(cubic,q).count_roots(0,s.oo)==0
    for D,E in ((D5,E5),(D6,E6)):
        assert s.degree(s.gcd(D,E),q)==0
    d5=isolate(D5,[("0.3289","0.3290"),("0.4929","0.4930")])
    e5=isolate(E5,[("2.0436","2.0437")])
    d6=isolate(D6,[("0.3272","0.3273"),("0.5157","0.5158")])
    e6=isolate(E6,[("0.2832","0.2833"),("1.8045","1.8046")])
    print("All positive critical values isolated; simple and pairwise disjoint.")
    configurations=[(5,F5,d5+e5,
        [(s.Rational(1,2),0,0),(s.Rational(3,5),2,2),
         (s.Rational(3,4),4,4),(s.Rational(3,2),4,3)]),
        (6,F6,[e6[0],d6[0],d6[1],e6[1]],
        [(s.Rational(1,2),1,0),(s.Rational(11,20),1,1),
         (s.Rational(3,5),3,3),(s.Rational(3,4),5,5),
         (s.Rational(3,2),5,4)])]
    for m,F,events,samples in configurations:
        for i,(sqrt_q,real_count,interval_count) in enumerate(samples):
            parameter=sqrt_q**2
            assert parameter>0
            if i:assert parameter>events[i-1][1]
            if i<len(events):assert parameter<events[i][0]
            P=s.Poly(F.subs(q,parameter),X)
            assert P.eval(-2*sqrt_q)!=0 and P.eval(2*sqrt_q)!=0
            assert P.count_roots(-s.oo,s.oo)==real_count
            assert P.count_roots(-2*sqrt_q,2*sqrt_q)==interval_count
            print(f"m={m}, q={parameter}: real={real_count}, in interval={interval_count}.")
    print("All exact certificates passed; quadratic-power-intervals.md explains why they cover all q>0.")


if __name__=="__main__":
    run()
