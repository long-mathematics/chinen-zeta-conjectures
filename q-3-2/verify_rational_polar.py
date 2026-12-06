"""Exact algebra checks accompanying the rational polar preservation proof."""
import sympy as S

if not __debug__:
    raise RuntimeError('Run without Python optimization flags.')

x,w,c,d,s,n,a,j,m=S.symbols('x w c d s n a j m')
D=(x-c)**2+d**2

# Negative homogeneous directional derivative.
p,p1=S.symbols('p p1')
affine=-(x+w)*(p1*D-s*p*S.diff(D,x))-a*p*D
claimed=(s*(x+w)*S.diff(D,x)-a*D)*p-(x+w)*D*p1
assert S.expand(affine-claimed)==0
assert S.expand(-n-(2*s-n)+2*s)==0

# The convex-disk contradiction fixes the only possible auxiliary point.
zstar=-c+d**2/(x-c)
assert S.cancel((x+zstar)*(x-c)-D)==0

# Its imaginary part is strictly negative when Im(x)>0.
u,v=S.symbols('u v',real=True)
cr,dr=S.symbols('cr dr',real=True)
assert S.simplify(S.im(-cr+dr**2/(u+S.I*v-cr))
                  +dr**2*v/((u-cr)**2+v**2))==0

# Generic coefficient identity in the all-degree proof.
assert S.combsimp(S.rf(a+j,m-j)*S.rf(a,j)/S.rf(a,m))==1
assert S.ff(-a,0)==S.rf(a,0)==1
assert S.combsimp(S.ff(-a,j+1)/S.ff(-a,j))==-a-j
assert S.combsimp(S.rf(a,j+1)/S.rf(a,j))==a+j

# Symbolic homogeneous Taylor contraction for two arbitrary directions;
# the general proof uses the elementary-symmetric coefficient identity.
r1,r2=S.symbols('r1 r2')
f0,f1,f2=S.symbols('f0 f1 f2')
from_polar=(a*(a+1)*r1*r2*f0
            +(a+1)*(r1+r2)*x*f1+x*x*f2)
from_falling=S.rf(a,2)*(r1*r2*f0
                    +(r1+r2)*x*f1/a+x*x*f2/S.rf(a,2))
assert S.cancel(from_polar-from_falling)==0

# In the Leibniz formula only the top derivative survives at a simple pole.
# The coefficient recurrence is symbolic in its current derivative index.
k=S.symbols('k',integer=True,nonnegative=True)
assert S.combsimp((-1)**(k+1)*S.rf(s,k+1)
                 +(s+k)*(-1)**k*S.rf(s,k))==0

# A fixed-quadratic preserver need not satisfy the sufficient Euler cone.
example_D=x*x+1
def example_operator(p):
    f=p/example_D
    ef=x*S.diff(f,x)
    return S.cancel(example_D**3*(x*S.diff(ef,x)+ef+S.Rational(3,4)*f))
assert S.expand(4*example_operator(1)-(11*x**4-18*x*x+3))==0
assert S.expand(4*example_operator(x)-(3*x**5-18*x**3+11*x))==0
t1=(9-4*S.sqrt(3))/11
t2=(9+4*S.sqrt(3))/11
assert S.simplify(t1*t2)==S.Rational(3,11)
assert t1.is_positive and (t2-1).is_positive

print('PASS: exact rational-polar algebra and all-degree scalar identities')
