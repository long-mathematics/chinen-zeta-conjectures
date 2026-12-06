"""Exact algebra checks for the signed classical all-degree RH proof.

Run from the repository root:
  uv run --python 3.12 --with sympy==1.14.0 signed-classical/verify.py

Checks the ten displayed initial traces, their reciprocal reconstruction and
exact root intervals, thirty coefficient transforms, and seven complete
contour/Euler identities. The all-degree proof is in signed-classical.tex.
"""

if not __debug__:
    raise RuntimeError("Verification requires assertions; disable -O and PYTHONOPTIMIZE.")

from fractions import Fraction as F
from math import comb,factorial
import sympy as s
T,z,X=s.symbols('T z X')

def trim(a):
 a=list(a)
 while a and a[-1]==0:a.pop()
 return a or [0]
def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def add(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]+=x
 for i,x in enumerate(b):c[i]+=x
 return trim(c)
def power(a,n):
 r=[1]
 for _ in range(n):r=mul(r,a)
 return r
def scale(a,x):return [c*x for c in a]
def norm(a):return [F(c,a[0]) for c in a]
def poly(a,var=T):return sum(c*var**i for i,c in enumerate(a))
info={'I':(2,2,2,4,8,[1,1],[0,1,-2,1],[1,-6,1]),'II':(2,4,8,12,24,[1,14,1],[0,1,-4,6,-4,1],[1,-33,-33,1]),'IV':(4,2,2,3,6,[1,3],[0,1,-2,1],[1,-9])}
def enumerator(kind,n):
 q,b,step,off,period,G,H,C=info[kind];k=(n-off)//period
 W=[0]
 for j in range(k+1):
  B=mul(mul(C,power(G,(n-off-period*j)//step)),power(H,j))
  W=add(W,scale(B,1 if j==0 else -W[j]))
 assert W[0]==1 and all(W[j]==0 for j in range(1,k+1)) and W[k+1]
 return W,b*(k+1)
def zeta(kind,n):
 q,b,*_=info[kind];W,d=enumerator(kind,n);degree=n+2-2*d;U=[]
 for i in range(degree+1):
  v=sum(w*W[w//b]*comb(n-w,n-d-i) for w in range(d,min(n,d+i)+1,b))
  U.append(F(v,comb(n-1,d+i-1)))
 return norm([U[i]-(q*U[i-1] if i else 0) for i in range(degree+1)])
def transformed(kind,n):
 q,b,step,off,period,G,H,C=info[kind];k=(n-off)//period;nu=(n-off-period*k)//step
 xp=[1,1];tp=[0,1]
 Cpoly=trim([s.expand(poly(C,s.Symbol('y'))).coeff(s.Symbol('y'),i) for i in range(len(C))])
 # Homogeneous anti-generator C(x,y), then x=1+T, y=T.
 anti=[0]
 for j,c in enumerate(C):anti=add(anti,scale(mul(power(xp,off-b*j),power(tp,b*j)),c))
 first=[0]
 for j,c in enumerate(G):first=add(first,scale(mul(power(xp,step-b*j),power(tp,b*j)),c))
 m=b*(k+1)+(1 if kind in ('I','II') else 0)-({'I':4,'II':6,'IV':3}[kind])
 if kind=='I':base=mul([1,1],[1,2]);aux=[1]
 elif kind=='II':base=mul(mul([1,1],[1,2]),[1,2,2]);aux=[1,-2,2]
 else:base=[1,2];aux=[1,2]
 f=mul(mul(power(base,m),power(first,nu)),anti);N=len(f)-1
 R=norm([factorial(m+j)*factorial(m+N-j)*f[j] for j in range(N+1)])
 P=norm(mul(zeta(kind,n),aux))
 assert P==R,(kind,n)
 return len(P)-1

def circle_reduction(kind,n):
 q,b,*_=info[kind];P=s.Poly(poly(zeta(kind,n)),T)
 forced=1-q*T*T if kind!='IV' else 1-2*T
 S=s.Poly(s.div(P.as_expr(),forced,T)[0],T)
 assert s.rem(P.as_expr(),forced,T)==0
 h=S.degree()//2;Ds=[2,X]
 for j in range(2,h+1):Ds.append(s.expand(X*Ds[-1]-q*Ds[-2]))
 H=S.nth(h)+sum(S.nth(h-j)*Ds[j] for j in range(1,h+1))
 return s.factor(H),s.factor(P.as_expr())

INITIAL_TRACES={
 ('I',4):s.Integer(1),
 ('I',6):X,
 ('I',8):X**2-2,
 ('I',10):X*(X-2)*(X+2),
 ('II',12):X*(X+2),
 ('II',20):X*(X+2)*(X**4-8*X**2+8),
 ('II',28):X*(X+2)*(X**2-6)*(X**2-2)*(X**2-2*X-2)*(X**2+2*X-2),
 ('IV',3):s.Integer(1),
 ('IV',5):X,
 ('IV',7):(X-2)*(X+2),
}

def verify_initial(kind,n,expected):
 H,P=circle_reduction(kind,n)
 assert s.expand(H-expected)==0,('initial trace table',kind,n,H)
 q=info[kind][0]
 forced=1-q*T*T if kind!='IV' else 1-2*T
 S=s.cancel(P/forced)
 hp=s.Poly(H,X,domain=s.QQ)
 h=hp.degree()
 assert s.Poly(S,T).degree()==2*h,('initial trace degree',kind,n)
 assert s.cancel(S-T**h*H.subs(X,q*T+1/T))==0,('initial reciprocal reconstruction',kind,n)
 # A rational interval strictly inside the critical trace interval works for
 # every displayed polynomial. Sturm counting uses exact rational arithmetic.
 bound=s.Rational(11,4)
 assert bound**2<4*q
 assert hp.eval(-bound)!=0 and hp.eval(bound)!=0
 assert hp.gcd(hp.diff()).degree()==0,('initial trace simplicity',kind,n)
 assert hp.count_roots(-bound,bound)==h,('initial trace root interval',kind,n)
 print('checked initial trace, reciprocal reconstruction, and exact root interval',kind,n,
       'P=',P,'H=',H,flush=True)

if __name__=='__main__':
 for (kind,n),expected in INITIAL_TRACES.items():
  verify_initial(kind,n,expected)
 for kind in info:
  q,b,step,off,period,*_=info[kind]
  for k in range(1,4):
   for nu in range(period//step):
    n=period*k+off+step*nu;degree=transformed(kind,n)
    print('checked transform',kind,n,degree,flush=True)

def edge_check(kind,k,nu):
 q,b,step,off,period,*_=info[kind];n=period*k+off+step*nu
 if kind=='I':
  assert nu==0
  r=4;m=2*k-1;N=2*m+4;b0=0;vcoeff=[1,1];omega=s.I;c=(1+s.I)/2;aux=[1]
 elif kind=='II':
  r=4;m=4*k-1;N=4*m+12+8*nu;b0=m
  vcoeff=mul(power([1,14,1],nu),[1,-33,-33,1]);omega=s.I;c=(1+s.I)/2;aux=[1,-2,2]
 else:
  r=3;m=2*k-1;N=m+3+2*nu;b0=nu;vcoeff=[1,1];omega=(-1+s.sqrt(3)*s.I)/2;c=(1+s.sqrt(3)*s.I)/4;aux=[1,2]
 ell=len(vcoeff)-1;L=2*m+N;K=m+N+1
 holes={b0+1+r*t for t in range(m+ell+1)}
 shifts=[h for h in range(1,L+2) if h not in holes]
 assert len(holes)==m+ell+1 and max(holes)<=L+1
 def moment(j):
  y=F(j+b0+1,r)
  rising=lambda a,num:__import__('math').prod(a+l for l in range(num))
  M=sum(vcoeff[l]*rising(y,l)*rising(y+m+1+l,ell-l) for l in range(ell+1))
  return M*__import__('math').prod(j+h for h in shifts)
 samples=[moment(j) for j in range(K)]
 coeff=[sum((-1)**h*comb(K,h)*samples[j-h] for h in range(j+1)) for j in range(K)]
 u=s.Symbol('u');dom=s.QQ.algebraic_field(s.I) if kind!='IV' else s.QQ.algebraic_field(s.sqrt(3)*s.I)
 pp=lambda ex:s.Poly(ex,u,domain=dom)
 numerator=pp(c*(1-u));denominator=pp(1-omega*u)
 Q=mul(zeta(kind,n),aux)
 lhs=pp(Q[-1]);pw=pp(1)
 for j in range(len(Q)-2,-1,-1):
  pw*=denominator
  lhs=numerator*lhs+pw*Q[j]
 A=pp(sum(a*u**j for j,a in enumerate(coeff)))
 Aw=pp(sum(a*(omega*u)**j for j,a in enumerate(coeff)))
 rhs=pp(omega**(b0+1))*(pp(1-u)**K)*Aw-denominator**K*A
 assert lhs.degree()==rhs.degree(),(kind,n,lhs.degree(),rhs.degree())
 assert rhs.monic()==lhs.monic(),(kind,n)
 print('checked full contour/Euler identity',kind,n,flush=True)

if __name__=='__main__':
 edge_check('I',1,0)
 for nu in range(3):edge_check('II',1,nu)
 for nu in range(3):edge_check('IV',1,nu)
