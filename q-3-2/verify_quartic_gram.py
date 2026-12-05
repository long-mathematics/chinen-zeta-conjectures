"""Exact symbolic checks for q-3-2/quartic-gram.md.

Requires SymPy. No numerical root samples or conjectural sign tests.
"""
if not __debug__:
    raise SystemExit("Assertions are required; do not use -O or PYTHONOPTIMIZE.")

import sympy as sp

x,y,t,L,a,b,i,N,delta=sp.symbols('x y t L a b i N delta')
F=x*(x**3-y**3)
H=2*y*(x**3+y**3/sp.Integer(8))
G=x**6+sp.Rational(5,2)*x**3*y**3-y**6/sp.Integer(8)
B=F**3-H**3
A=F*H/2

def tv(P,W,r):
    return sp.expand(sum((-1)**j*sp.binomial(r,j)
        *sp.diff(P,x,r-j,y,j)*sp.diff(W,x,j,y,r-j)
        for j in range(r+1)))

def compose(P,Q):
    out=[sp.Integer(0)]*(len(P)+len(Q)-1)
    for j,p in enumerate(P):
        for k,q in enumerate(Q):
            for r in range(j+1):
                out[k+r]+=p*sp.binomial(j,r)*sp.diff(q,t,j-r)
    return [sp.expand(v) for v in out]

def j2(f,weight):
    return [weight*(weight-1)*sp.diff(f,t,2),
            -6*(weight-1)*sp.diff(f,t),12*f]

assert sp.expand(F**3+H**3-G**2)==0
assert tv(F,H,1)==8*G
assert tv(F,H,2)==0 and tv(F,H,3)==0 and tv(F,H,4)==432
assert sp.expand(tv(F,F,2)+72*H)==0
assert sp.expand(tv(H,H,2)+72*F)==0

f=F.subs({x:1,y:t})
h=H.subs({x:1,y:t})
g=G.subs({x:1,y:t})
oct=f*h/2
U,V=j2(f,L),j2(h,L)
uv,vu=compose(U,V),compose(V,U)
J=[L*(L-1)*(L-2)*(L-3)*sp.diff(oct,t,4),
   -20*(L-1)*(L-2)*(L-3)*sp.diff(oct,t,3),
   180*(L-2)*(L-3)*sp.diff(oct,t,2),
   -840*(L-3)*sp.diff(oct,t),1680*oct]
scalar=21*L*(L-1)*(L+2)*(L+3)
for j in range(5):
    assert sp.expand(J[j]-sp.Rational(35,12)*(uv[j]+vu[j])
                     +(scalar if j==0 else 0))==0

# Fischer adjoint identities: weights 2^i/binom(L,i).
w_up=2*(i+1)/(L-i)
w_down2=(L-i+1)*(L-i+2)/(4*i*(i-1))
assert sp.cancel(w_up*6*(L-i)*(2*i-L+1)-12*(i+1)*(2*i-L+1))==0
assert sp.cancel(w_down2*12*i*(i-1)-3*(L-i+1)*(L-i+2))==0

for parity in (0,1):
    weight=4*(a+b)+6*parity
    log1=a*sp.diff(f,t)/f+b*sp.diff(h,t)/h+parity*sp.diff(g,t)/g
    log2=sp.diff(log1,t)+log1**2
    ux=12*f*log2-6*(weight-1)*sp.diff(f,t)*log1+weight*(weight-1)*sp.diff(f,t,2)
    vx=12*h*log2-6*(weight-1)*sp.diff(h,t)*log1+weight*(weight-1)*sp.diff(h,t,2)
    assert sp.cancel(ux+24*a*(2*a+4*b+1+6*parity)*h/f
                     -48*b*(b-1)*f**2/h**2)==0
    assert sp.cancel(vx+24*b*(2*b+4*a+1+6*parity)*f/h
                     -48*a*(a-1)*h**2/f**2)==0

# Off-diagonal compositions and the positive diagonal metric ratio.
up=lambda aa,bb:-24*aa*(2*aa+4*bb+1+6*delta)
um=lambda aa,bb:48*bb*(bb-1)
vm=lambda aa,bb:-24*bb*(2*bb+4*aa+1+6*delta)
vp=lambda aa,bb:48*aa*(aa-1)
forward=sp.Rational(35,12)*(vp(a,b)*up(a-2,b+2)+up(a,b)*vp(a-1,b+1))
backward=sp.Rational(35,12)*(vm(a,b)*um(a+1,b-1)+um(a,b)*vm(a+2,b-2))
fp=-6720*a*(a-1)*(a-2)*(2*a+4*b+3+6*delta)
bp=-6720*b*(b-1)*(b-2)*(2*b+4*a+3+6*delta)
assert sp.expand(forward-fp)==0 and sp.expand(backward-bp)==0
weight_ratio=(b+1)*(b+2)*(b+3)*(4*a+2*b-3+6*delta)/(a*(a-1)*(a-2)*(2*a+4*b+3+6*delta))
reverse_at_next=bp.subs({a:a-3,b:b+3},simultaneous=True)
assert sp.cancel(weight_ratio*fp-reverse_at_next)==0

# Trace-chart identities, directly in T.
T=sp.Symbol('T',nonzero=True)
Y=sp.Rational(3,2)*T+1/T
Z=sp.Rational(3,2)*T-1/T
Fd=F.subs({x:1-T,y:-T})
Hd=H.subs({x:1-T,y:-T})
Gd=G.subs({x:1-T,y:-T})
Bd=B.subs({x:1-T,y:-T})
Ad=A.subs({x:1-T,y:-T})
K0=2*Y**2-6*Y+3
R4=4*(Y-sp.Rational(5,2))**4+10*(Y-sp.Rational(5,2))**2+sp.Rational(1,4)
Q=(Y-sp.Rational(5,2))*(Y**2-sp.Rational(9,2)*Y+sp.Rational(21,4))
assert sp.cancel(Fd/T**2-((Y-3)**2-(Y-2)*Z)/2)==0
assert sp.cancel(Hd/T**2-((Y-3)**2+(Y-2)*Z)/2)==0
assert sp.cancel(Gd/T**3-(Y-3)*K0/2)==0
assert sp.cancel(Bd/T**6+(Y-2)*Z*R4/4)==0
assert sp.cancel(Ad/T**4+Q)==0

print('PASS: source forms, all-L anticommutator, Fischer adjoints, both parity ladders, Jacobi metric, dual trace factors')
