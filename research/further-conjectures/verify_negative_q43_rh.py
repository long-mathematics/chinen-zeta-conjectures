"""Exact finite completion and tail checks for negative q=4/3 extremal RH.

Run:
  uv run --with python-flint==0.9.0 research/further-conjectures/verify_negative_q43_rh.py

The analytic proof handles k>=160. For 2<=k<=159 the proved two-exception
bound reduces RH to two endpoint derivative signs, checked over Q. The 12
cases k=0,1 are completed with rigorous Arb sign changes. This script also
independently checks the differential transform in 18 small cases.
"""
import argparse
from math import comb, prod
from flint import acb, arb, ctx, fmpq, fmpq_poly

if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O.")

Q = fmpq
t = fmpq_poly([0, 1])
q = Q(4, 3)
G = 1+t/3
B = t*(1-t)**2*(1-t/9)**2
F6 = 1-5*t+Q(5,3)*t*t-t**3/27
U = (1+t)*(1+2*t)*(1+2*t/3)*(1+4*t/3)
V = 1+2*t+q*t*t
C = (1+t)**6-5*(1+t)**4*t*t+Q(5,3)*(1+t)**2*t**4-t**6/27
E = 1-Q(8,3)*t+q*t*t


def extremal(k, r):
    basis = F6*G**(6*k+r)
    w = basis
    for j in range(1, k+1):
        basis, remainder = divmod(basis, G**6)
        assert not remainder
        basis *= B
        assert basis[j] == 1
        w -= w[j]*basis
    assert w[0] == 1 and all(w[j] == 0 for j in range(1,k+1))
    assert w[k+1] < 0
    return w


def zeta_from_weights(n,d,w):
    derivative = [0]*n
    for weight in range(d,n+1,2):
        derivative[n-weight] = weight*w[weight//2]
    shifted = fmpq_poly(derivative)(1+t)
    denominator = comb(n-1,d-1)
    values = []
    for i in range(n-d+1):
        values.append(shifted[n-d-i]/denominator)
        denominator = denominator*(n-d-i)//(d+i)
    p = (fmpq_poly(values)*(1-q*t)).truncate(n-d+1)/(n*(q-1))
    degree = n+2-2*d
    assert p.degree() == degree
    assert p[0] == w[d//2]/((q-1)*comb(n,d)) < 0
    g = degree//2
    assert all(p[g+i] == -q**i*p[g-i] for i in range(g+1))
    assert p(1) == 1
    return p


def zeta_from_definition(n,d,w):
    values = []
    for i in range(n-d+1):
        weight = d+i
        rhs = w[weight//2]/((q-1)*comb(n,weight)) if weight%2 == 0 else 0
        values.append(rhs-sum((-1)**(i-j)*comb(weight-1,i-j)*a
                              for j,a in enumerate(values)))
    return (fmpq_poly(values)*(1-q*t)).truncate(n-d+1)


def inverse_power(exponent, denominator, order):
    return fmpq_poly([Q(comb(exponent+j-1,j),denominator**j) for j in range(order)])


def residual_lambda(k,r):
    order=k+3
    power = inverse_power(2*k+3,1,order)*inverse_power(2*k+3,9,order)
    c = (G**(5-r)*power).truncate(order)
    f0 = (G**6*inverse_power(2,1,order)*inverse_power(2,9,order)).truncate(order)
    ratio = (c*f0)[k+2]/c[k+1]
    den=(k-1)*(2*k-1)*(5*k+r+2)
    num=(4320*k**3+1728*k*k*r+6048*k*k+270*k*r*r+1458*k*r+3798*k
         +20*r**3+75*r*r+619*r+564)
    a=(k+2)*(2*k+3)*(5*k+r+1)
    return Q(num,432*den)-Q(a,48*den)*ratio


def transformed(k,r,lam=None):
    m=2*k-3
    L=12*k+2*r
    N=L-2*m
    if lam is None:
        lam=residual_lambda(k,r)
    f=U**m*V**r*C*(V**6-48*lam*t*t*U**2)
    assert f.degree() == N
    return fmpq_poly([f[j]/comb(L,m+j) for j in range(N+1)])


def falling(n,r):
    return prod(range(n-r+1,n+1)) if n>=r else 0


def check_transform(k,r):
    n=6+12*k+2*r
    d=2*k+2
    m=d-5
    w=extremal(k,r)
    p=zeta_from_weights(n,d,w)
    assert p == zeta_from_definition(n,d,w)
    h=[Q(0)]*(n-5)
    for j,coef in enumerate(w):
        weight=2*j
        for xo,yo,scalar in ((5,1,1),(3,3,-10),(1,5,9)):
            if weight>=yo and n-weight>=xo:
                h[weight-yo] += scalar*coef*falling(n-weight,xo)*falling(weight,yo)
    base=((1-t)*(1-t/9))**m*F6*G**r
    a=h[m]
    b=h[m+2]-a*(base*G**6)[1]
    assert a == 9*(n-d)*falling(d,5)*w[d//2] < 0
    expected=base*(a*G**6+b*B)
    assert all(coef == (expected[(j-m)//2] if j>=m and (j-m)%2==0 else 0)
               for j,coef in enumerate(h))
    lam=-b/(48*a)
    assert lam == residual_lambda(k,r)
    R=transformed(k,r,lam)
    assert R/R[0] == E*p/(E*p)[0]
    assert R[0] > 0


def endpoint_derivatives_positive(R):
    """R'(+-sqrt(3)/2)>0 iff a>0 and a^2>(3/4)b^2, all over Q."""
    dR=R.derivative()
    a=b=Q(0)
    power=Q(1)
    for j in range(0,dR.degree()+1,2):
        a += dR[j]*power
        b += dR[j+1]*power
        power *= Q(3,4)
    assert a>0 and a*a>Q(3,4)*b*b


def certify_reciprocal_circle(p):
    """Validated Arb signs exhaust the degree with circle zeros."""
    degree=p.degree()
    g=degree//2
    assert degree == 2*g
    assert all(p[g+i] == q**i*p[g-i] for i in range(g+1))
    if not g:
        return 0
    p=p/p[0]
    ctx.prec=150+2*g
    mesh=1 << (12*g).bit_length()
    root=arb(q).sqrt()
    scale=(1/root)**g
    coefficients=[acb(0)]*mesh
    for i in range(g,-1,-1):
        coefficients[(i-g)%mesh]=coefficients[g-i]=acb(arb(p[i])*scale)
        scale *= root
    previous=changes=0
    for value in acb.dft(coefficients)[:mesh//2+1]:
        assert value.imag.contains(0)
        sign=int(value.real>0)-int(value.real<0)
        if sign:
            changes += int(previous != 0 and previous != sign)
            previous=sign
    assert changes == g, (g,changes)
    return degree


def check_harmonic_endpoint_identity():
    """Check (6) in Q(sqrt(3))[t], represented by two rational polynomials."""
    u=t*(1-t)
    for sign in (-1,1):
        a=b=fmpq_poly([])
        for j in range(7):
            term=C[j]*t**j*(1-t)**(6-j)*Q(3,4)**(j//2)
            if j%2:
                b += sign*term/2
            else:
                a += term
        assert a == (1-2*t)*(1-4*u+Q(21,2)*u*u)
        assert b == sign*(1-2*t)*(3*u-6*u*u)


def check_lambda_bounds():
    K=t+20
    for r in range(6):
        den=(K-1)*(2*K-1)*(5*K+r+2)
        a=(K+2)*(2*K+3)*(5*K+r+1)
        num=(4320*K**3+1728*K*K*r+6048*K*K+270*K*r*r+1458*K*r+3798*K
             +20*r**3+75*r*r+619*r+564)
        assert all(c>0 for c in num-180*a-216*den)
        assert all(c>0 for c in 2592*den-5*num)
    rho=Q(7,20)
    assert (1+rho/3)**6/((1-rho)**2*(1-rho/9)**2)<5
    assert Q(29*20-6,9*(20-3))<4
    assert Q(20+2,3*20+4)<rho


def check_tail_inequalities():
    # The shared rational inequalities in the positive-sector endpoint proof.
    for upper in (Q(175,101),Q(40,23),Q(4000,2309),Q(7,4)):
        assert upper>0 and upper*upper>3
    for lower in (Q(3500,2021),Q(400,231),Q(350,203),Q(17,10)):
        assert lower>0 and lower*lower<3
    b23lower=Q(23,100)*(1+Q(23,5000))*(1+Q(69,1000))
    b23upper=Q(23,100)*(1+Q(483,100000))*(1+Q(713,10000))
    b24lower=Q(6,25)*(1+Q(3,625))*(1+Q(9,125))
    assert 18*b23lower*b23lower>1
    assert b23upper<Q(1,4)
    assert b24lower>Q(129,500)
    assert 18*Q(129,500)**2-1>Q(1,10)
    assert Q(9,10)**5>Q(1,2)
    # c_+(u) lies in [1,4/3], and weighted central interval length is 1/375.
    assert Q(17,10)**2 < 3 < Q(7,4)**2
    assert -4+3*Q(17,10)>0
    assert Q(21,2)-6*Q(7,4)>=0
    assert Q(21,32)+Q(3,8)*Q(7,4)<Q(4,3)
    assert Q(1,5)**3/3 == Q(1,375)
    assert Q(125,129)**317 < Q(1,10000)
    f=(1-Q(15,4)*t)**3-Q(20,3)*t*(1-4*t)**2
    assert f(Q(1,10))==Q(53,12800)>0
    assert f.derivative()(Q(1,10))==-Q(4601,1280)<0
    assert f.derivative().derivative()(Q(1,10))==Q(18317,192)>0
    assert f.derivative().derivative().derivative()[0]<0
    assert Q(20,3)**2>Q(216,5)
    lower=t*(1-Q(403,100)*t)*(1-Q(431,100)*t)
    assert lower(Q(3,40))>Q(351,10000)
    assert lower(Q(9,100))>Q(351,10000)
    assert lower.derivative().derivative()(Q(9,100))<0
    assert Q(53,80)**5>Q(1,8)
    assert Q(53,80)**6-Q(216,5)/27**2>Q(1,40)
    assert Q(83,100)**2<Q(7,10)
    assert Q(3,100)*Q(1,8)*Q(1,40)>Q(1,12000)
    # c_- decreases and remains positive through u=1/10; it exceeds 1/3 at 9/100.
    assert Q(141,200)-Q(6,25)*Q(7,4)>0
    assert Q(14501,20000)-Q(1107,5000)*Q(7,4)>Q(1,3)
    assert 1-4*Q(9,100)==Q(16,25)
    assert Q(1,12000)*Q(1,3)*Q(16,25)>Q(1,60000)
    # c_-(1/4)=21/32-3sqrt(3)/8 is in (0,1); minimum is -1/(42+24sqrt(3)).
    assert Q(21,32)-Q(3,8)*Q(7,4)>=0
    assert Q(21,32)<1
    assert 42>1
    upper=t*(1-Q(201,50)*t)*(1-Q(4309,1000)*t)
    assert upper(Q(1,10))<Q(341,10000)
    assert upper.derivative()(Q(1,10))<0
    assert upper.derivative()(Q(1000,4309))<0
    assert upper.derivative()[2]>0
    assert Q(201,50)/Q(431,100)>Q(9,10)
    assert Q(431,100)/4-1<Q(1,10)
    assert Q(1,400)<Q(341,10000)
    assert Q(63,100)**6+Q(216,5)*Q(341,10000)**2<Q(1,8)
    assert Q(341,351)**317<Q(1,7500)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--maximum-k',type=int,default=159)
    args=parser.parse_args()
    if args.maximum_k<1:
        parser.error('--maximum-k must be at least 1')
    check_harmonic_endpoint_identity()
    check_lambda_bounds()
    check_tail_inequalities()
    print('PASS: exact harmonic endpoint identities; all uniform lambda and tail inequalities over Q.',flush=True)
    for k in (2,3,4):
        for r in range(6):
            check_transform(k,r)
    print('PASS: 18 independent differential, residual, and zeta-transform identities.',flush=True)
    cases=zeros=0
    for k in range(2):
        for r in range(6):
            n=6+12*k+2*r
            p=zeta_from_weights(n,2*k+2,extremal(k,r))
            assert p == zeta_from_definition(n,2*k+2,extremal(k,r))
            reciprocal,remainder=divmod(p,q*t*t-1)
            assert not remainder
            zeros += 2+certify_reciprocal_circle(reciprocal)
            cases += 1
    print(f'PASS: {cases} low-k polynomials; {zeros} critical-circle zeros.',flush=True)
    endpoint_cases=0
    for k in range(2,args.maximum_k+1):
        for r in range(6):
            R=transformed(k,r)
            p,remainder=divmod(R,E)
            assert not remainder
            reciprocal,remainder=divmod(p,q*t*t-1)
            assert not remainder
            assert R[0]>0
            half=R.degree()//2
            assert all(R[half+i]==-q**i*R[half-i] for i in range(half+1))
            endpoint_derivatives_positive(R)
            endpoint_cases += 1
        if k%20==0:
            print(f'Certified derivative signs through k={k}: {endpoint_cases} cases.',flush=True)
    assert endpoint_cases==6*(args.maximum_k-1)
    print(f'PASS: {endpoint_cases} pairs of exact endpoint derivative signs; '
          f'{cases+endpoint_cases} total extremals through degree {12*args.maximum_k+16}.',flush=True)
    if args.maximum_k>=159:
        print('The complete finite remainder k<160 is covered; analytic tail covers every k>=160.',flush=True)


if __name__=='__main__':
    main()
