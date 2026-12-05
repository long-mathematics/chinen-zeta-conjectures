"""Exact checks for the q=3/2 fourth-transvectant pencil reduction.

Run:
  uv run --with python-flint==0.9.0 --with sympy==1.14.0 \
      python q-3-2/verify_uniform_closure.py [--diagnostics] [--json report.json]

The default checks are exact rational or finite-field calculations. The
optional diagnostics certify finite examples of the UNPROVED auxiliary
support/residue/endpoint inequalities using Arb sign-change intervals.
They are not an all-degree proof. This file is self-contained.
"""
import argparse
import hashlib
import platform
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions are required; do not use -O or PYTHONOPTIMIZE.")
import json
from math import comb, prod

import sympy as sp
from flint import acb_poly, arb, arb_poly, ctx, fmpq, fmpq_poly, nmod_mat

q=fmpq(3,2)
u=fmpq_poly([0,1])
C=(1-u)*(1+u/8)
G=1+5*u/2-u*u/8
B=1-11*u-11*u**3/8-u**4/64
D=u*C**3
trace_e=u*u-fmpq(9,2)*u+fmpq(21,4)
trace_k=u*u-3*u+fmpq(3,2)
X,Y,degree_symbol=sp.symbols('X Y L')


def falling(n,r):
    return prod(range(n-r+1,n+1)) if n>=r else 0


def source_coefficients(M,nu,ep):
    L=8*M+6*nu+12*ep
    aa=840*falling(M,3)*(2*M-L-3)
    c1=-fmpq(7,8)*M+fmpq(5,2)*nu-11*ep
    central=-fmpq(7,8)*sum((-1)**j*comb(4,j)*falling(4,4-j)
        *falling(4,j)*falling(L-M,j)*falling(M,4-j) for j in range(5))
    bb=central+840*c1*falling(M+3,3)*(2*M-L+3)-aa*(c1+fmpq(101,8))
    return aa,bb


def check_source_identity(M,nu,ep):
    L=8*M+6*nu+12*ep
    W=C**M*G**nu*B**ep
    output=[fmpq(0)]*(L+1)
    # Direct binary differentiation, independent of the two-coefficient formula.
    for j,vj in enumerate(W):
        weight=M+3*j
        for r,ar in [(1,fmpq(1)),(4,fmpq(-7,8)),(7,fmpq(-1,8))]:
            cc=sum((-1)**i*comb(4,i)*falling(8-r,4-i)*falling(r,i)
                *falling(L-weight,i)*falling(weight,4-i) for i in range(5))
            if 0<=weight+r-4<=L:
                output[weight+r-4]+=vj*ar*cc
    aa,bb=source_coefficients(M,nu,ep)
    H=C**(M-3)*G**(nu+4)*B**ep
    for j,value in enumerate(output):
        expected=fmpq(0)
        if j>=M-3 and (j-M+3)%3==0:
            expected+=aa*H[(j-M+3)//3]
        if j>=M and (j-M)%3==0:
            expected+=bb*W[(j-M)//3]
        assert value==expected,(M,nu,ep,j)


def trace_from_p(p,ep):
    if ep:
        p,remainder=divmod(p,1-q*u*u)
        assert not remainder
    p=p/p[0]
    g=p.degree()//2
    assert p.degree()==2*g
    assert all(p[g+j]==q**j*p[g-j] for j in range(g+1))
    coeff=[fmpq(0)]*(g+1)
    for l in range(g+1):
        coeff[g-l]=p[l]-sum(coeff[g-l+2*r]*comb(g-l+2*r,r)*q**r
                            for r in range(1,l//2+1))
    return fmpq_poly(coeff)


def auxiliary_trace(M,nu,ep):
    L=8*M+6*nu+12*ep
    W=C**M*G**nu*B**ep
    coeff=[fmpq(0)]*(L+1)
    for j,v in enumerate(W):
        coeff[M+3*j]=v
    shifted=fmpq_poly(coeff[::-1])(1+u)
    p=fmpq_poly([shifted[L-M-j]/comb(L,M+j) for j in range(L-2*M+1)])
    return trace_from_p(p,ep)


def reduce_relation(f):
    return sp.Poly(sp.expand(f),Y).rem(sp.Poly(Y*Y-X*X+6,Y)).as_expr().expand()


def theta(f):
    return reduce_relation(Y*sp.diff(f,X)+X*sp.diff(f,Y))


def symbolic_trace_operator(ep):
    L=degree_symbol
    Q=(X-sp.Rational(5,2))*(X*X-sp.Rational(9,2)*X+sp.Rational(21,4))
    aa=[Q]
    for r in range(4):
        aa.append(reduce_relation(theta(aa[-1])+(4-r)*aa[-1]))
    ff=[[Y**ep,0,0,0,0]]
    for r in range(4):
        old=ff[-1]
        ff.append([reduce_relation(theta(old[j])+(-L/2-1-r)*old[j]
                   +(Y*old[j-1] if j else 0)) for j in range(5)])
    cc=[1680,840*(L+5),180*(L+4)*(L+5),20*(L+3)*(L+4)*(L+5),
        (L+2)*(L+3)*(L+4)*(L+5)]
    result=[]
    for j in range(5):
        v=reduce_relation(-sum(cc[r]*aa[r]*ff[4-r][j] for r in range(5)))
        if ep:
            assert v.subs(Y,0)==0
            v=sp.expand(v/Y)
        assert not v.has(Y)
        assert sp.degree(v,X)<=j+3
        result.append(v)
    expected=-210*(2*X-5)*(X*X-6)**2*(4*X*X-18*X+21)
    assert sp.expand(result[4]-expected)==0
    return result


def rational_poly(expr,L):
    values=sp.Poly(expr.subs(degree_symbol,L),X).all_coeffs()[::-1]
    return fmpq_poly([fmpq(int(c.p),int(c.q)) for c in values])


def check_shadow_identity(M,nu,ep,operator):
    L=8*M+6*nu+12*ep
    A=auxiliary_trace(M,nu,ep)
    H=auxiliary_trace(M-3,nu+4,ep)
    derivatives=[A]
    for j in range(4):
        derivatives.append(derivatives[-1].derivative())
    output=sum((rational_poly(op,L)*derivatives[j] for j,op in enumerate(operator)),fmpq_poly([]))
    _,bb=source_coefficients(M,nu,ep)
    normalization=840*(L-M+1)*(L-M+2)*(L-M+3)*(L-2*M+3)
    assert H==(bb*A-output)/normalization,(M,nu,ep)
    quotient,remainder=divmod(H,A)
    assert quotient[3]==1 and quotient[2]==-3 and quotient[1]==-fmpq(3,2)
    if nu==3:
        assert not (A%trace_k) and not (H%trace_k)


def extremal(k,nu,ep):
    basis=B**ep*G**(4*k+nu)
    W=basis
    for j in range(1,k+1):
        basis,remainder=divmod(basis,G**4)
        assert not remainder
        basis*=D
        W-=W[j]*basis
    assert W[0]==1 and all(W[j]==0 for j in range(1,k+1))
    return W


def actual_mu(k,nu,ep):
    n=24*k+6*nu+12*ep
    d=3*k+3
    m=d-7
    W=extremal(k,nu,ep)
    aa=-8*W[k+1]*(n-d)*falling(d,7)
    next_coeff=-7*W[k+1]*falling(n-d,4)*falling(d,4)
    next_coeff-=8*W[k+2]*(n-d-3)*falling(d+3,7)
    gamma=next_coeff/aa-(C**m*B**ep*G**(nu+4))[1]
    return gamma*fmpq(comb(n-8,m),comb(n-8,m+3)),W


def mu_from_extraneous_factor(A,H):
    """Independent construction from the two linear remainders modulo e."""
    ar=A%trace_e
    hr=H%trace_e
    assert ar
    assert hr[0]*ar[1]-hr[1]*ar[0]==0
    index=0 if ar[0] else 1
    mu=-hr[index]/ar[index]
    assert not ((H+mu*A)%trace_e)
    return mu


def independent_zeta(n,d,W):
    # Direct triangular solution of the defining coefficient identity.
    values=[]
    for i in range(n-d+1):
        weight=d+i
        rhs=W[weight//3]/((q-1)*comb(n,weight)) if weight%3==0 else 0
        values.append(rhs-sum((-1)**(i-j)*comb(weight-1,i-j)*v
                              for j,v in enumerate(values)))
    return (fmpq_poly(values)*(1-q*u)).truncate(n-d+1)


def check_actual_normalization(k,nu,ep):
    m=3*k-4
    A=auxiliary_trace(m+3,nu,ep)
    H=auxiliary_trace(m,nu+4,ep)
    mu,W=actual_mu(k,nu,ep)
    assert mu==mu_from_extraneous_factor(A,H)
    n=24*k+6*nu+12*ep
    P=independent_zeta(n,3*k+3,W)
    P_trace=trace_from_p(P,ep)
    assert H+mu*A==trace_e*P_trace,(k,nu,ep)
    quotient,remainder=divmod(P_trace,A)
    assert quotient==u+fmpq(3,2)
    assert remainder.degree()<=A.degree()-2


def rank_obstruction(m,nu,ep,order):
    prime=1000000007
    A=auxiliary_trace(m+3,nu,ep)
    H=auxiliary_trace(m,nu+4,ep)
    derivatives=[A]
    for j in range(order):derivatives.append(derivatives[-1].derivative())
    polynomials=[derivatives[j]*u**i for j in range(order+1) for i in range(j+4)]
    def mod(v):
        return int(v.numerator)%prime*pow(int(v.denominator)%prime,-1,prime)%prime
    rows=[[mod(P[k]) for P in polynomials] for k in range(H.degree()+1)]
    rank=nmod_mat(rows,prime).rank()
    augmented=nmod_mat([r+[mod(H[k])] for k,r in enumerate(rows)],prime).rank()
    assert rank==len(polynomials)
    assert augmented==rank+(order==3),(m,nu,ep,order,rank,augmented)
    return dict(m=m,nu=nu,epsilon=ep,order=order,prime=prime,
                columns=len(polynomials),rank=rank,augmented_rank=augmented)


def certify_diagnostic(m,nu,ep):
    A=auxiliary_trace(m+3,nu,ep)
    H=auxiliary_trace(m,nu+4,ep)
    common=A.gcd(H)
    assert common==(trace_k if nu==3 else fmpq_poly([1]))
    A=A//common
    H=H//common
    remainder=H%A
    bits=max(2000,400+12*A.degree())
    ctx.prec=bits
    ap=acb_poly([arb(c) for c in A])
    roots=sorted(ap.roots(tol=arb(2)**(-bits//3),maxprec=bits),key=lambda z:float(z.real))
    lo=-arb(6).sqrt()
    rho=(3-arb(3).sqrt())/2
    hi=(3+arb(3).sqrt())/2
    centers=[z.real.mid() for z in roots]
    endpoints=[lo]+[(a+b)/2 for a,b in zip(centers,centers[1:])]+[hi]
    assert all(a<b for a,b in zip(endpoints,endpoints[1:]))
    real_poly=arb_poly([arb(c) for c in A])
    signs=[int(real_poly(t)>0)-int(real_poly(t)<0) for t in endpoints]
    # Degree-many disjoint real sign-change intervals certify reality and support.
    assert all(a*b==-1 for a,b in zip(signs,signs[1:])),(m,nu,ep,'real roots')
    rp=acb_poly([arb(c) for c in remainder])
    dp=ap.derivative()
    for z in roots:
        assert z.imag.contains(0) and z.real>lo and z.real<hi
        assert (rp(z)/dp(z)).real*(2*z.real*z.real-6*z.real+3)<0
    assert (m+4)%3==0
    mu=mu_from_extraneous_factor(A,H)
    actual=arb_poly([arb(c) for c in H+mu*A])
    assert actual(lo)/real_poly(lo)<0
    assert actual(rho)/real_poly(rho)>0
    return dict(m=m,nu=nu,epsilon=ep,degree=A.degree(),bits=bits,
                real_sign_intervals=A.degree(),strict_residue_signs=A.degree(),
                endpoint_signs=True,common_factor_degree=common.degree())


def check_first_continuant_obstruction():
    """Verify the all-m cubic identity; its sign proof is in the note."""
    x = sp.Symbol('x')
    m = sp.Symbol('m', positive=True)
    n, s = 4*m, 6*m+1
    a = (4+7/sp.sqrt(3))*m+1
    delta = sp.simplify(a+n-2*s)
    r = sp.sqrt(2)*(s+delta)/(2*s-a)
    denominator = x*x-sp.sqrt(2)*x+1
    cc = n+a+sp.sqrt(2)*r*(a-s)
    cubic = n*x*denominator+(x-r)*(a*denominator-s*x*sp.diff(denominator,x))
    assert sp.simplify(cubic-(delta*x**3+cc*x-a*r)) == 0
    assert sp.simplify(cubic.subs(x,r)-n*r*denominator.subs(x,r)) == 0
    assert sp.simplify(1/(7/sp.sqrt(3)-4)-(12+7*sp.sqrt(3))) == 0
    assert 24 < 12+7*sp.sqrt(3) < 25
    assert sp.simplify(delta.subs(m,25)) > 0
    assert sp.simplify(delta.subs(m,24)) < 0


def check_symbolic_duality():
    """Interior monomial identity; actual sheared support avoids boundary terms."""
    L, i = sp.symbols('L i')
    def fall(t, count):
        return sp.prod(t-j for j in range(count))
    def h(ell, power, weight):
        return sum((-1)**j*comb(4,j)*fall(8-ell,4-j)*fall(ell,j)
            *fall(weight-power,j)*fall(power,4-j) for j in range(5))
    for ell in range(9):
        shift=ell-4
        if shift>=0:
            ratio=sp.prod(i+j for j in range(1,shift+1))/sp.prod(L-i-j for j in range(shift))
        else:
            ratio=sp.prod(L-i+j for j in range(1,1-shift))/sp.prod(i-j for j in range(-shift))
        difference=(-1)**ell*h(ell,i-L-1,-L-2)-h(ell,i,L)*ratio
        assert sp.cancel(difference)==0,ell


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--diagnostics',action='store_true')
    parser.add_argument('--json',type=str)
    args=parser.parse_args()
    report={'scope':'Exact identity certificates and finite RH diagnostics; the uniform sign law remains unproved.'}
    check_first_continuant_obstruction()
    report['exact_first_continuant_obstruction']=True
    check_symbolic_duality()
    report['symbolic_duality_monomials']=9
    source_count=0
    for M in [3,4,5,6,7,8]:
        for ep in [0,1]:
            for nu in range(4):
                check_source_identity(M,nu,ep);source_count+=1
    report['exact_source_identities']=source_count
    shadow_count=0
    for ep in [0,1]:
        operator=symbolic_trace_operator(ep)
        for M in [5,8]:
            for nu in range(4):
                check_shadow_identity(M,nu,ep,operator);shadow_count+=1
    report['exact_shadow_identities']=shadow_count
    normalization_count=0
    for k in [2,3]:
        for ep in [0,1]:
            for nu in range(4):
                check_actual_normalization(k,nu,ep);normalization_count+=1
    report['independent_zeta_normalizations']=normalization_count
    report['rank_certificates']=[rank_obstruction(m,nu,ep,order)
        for m,nu,ep in [(8,0,0),(14,0,0),(14,1,0),(14,0,1)]
        for order in [3,4]]
    print('Exact source, shadow, normalization, and rank checks passed.',flush=True)
    if args.diagnostics:
        cases=[(m,nu,ep) for m in [2,5,8] for ep in [0,1] for nu in range(4)]
        cases += [(20,0,0),(20,3,0),(20,3,1),(50,0,0),(50,2,1)]
        report['finite_arb_diagnostics']=[]
        for case in cases:
            value=certify_diagnostic(*case)
            report['finite_arb_diagnostics'].append(value)
            print('Certified diagnostic',value,flush=True)
    report['verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['python_version']=platform.python_version()
    if args.json:
        with open(args.json,'w',encoding='utf-8') as stream:
            json.dump(report,stream,indent=2)
            stream.write('\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ['rank_certificates','finite_arb_diagnostics']},indent=2))


if __name__=='__main__':main()
