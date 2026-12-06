"""Exploratory parameter scan, NOT an RH or nonexistence certificate.

Coefficient construction uses mpmath; root estimates use NumPy in double
precision. The search grid is finite and does not exclude other parameters,
higher-dimensional pencils, or larger degrees. See remaining-open-questions.md.
"""
from math import comb
import mpmath as mp
import numpy as np
mp.mp.dps=70

def conv(a,b):
 c=[mp.mpf(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def power(a,n):
 out=[mp.mpf(1)]
 for _ in range(n):out=conv(out,a)
 return out

def basis(ell,a,eps,N,j):
 F=[(-1)**h*comb(ell,2*h)*a**h for h in range(ell//2+1)]
 B=[(-1)**h*mp.mpf(comb(ell,2*h+1))/ell*a**h for h in range((ell-1)//2+1)]
 G=[comb(N-ell*j,h)*a**h for h in range(N-ell*j+1)]
 return [mp.mpf(0)]*j+conv(conv(power(F,eps),G),power(B,2*j))

def zeta(n,ws,q):
 coeff=[]
 for k in range(n-1):
  v=mp.mpf(0)
  for i in range(k+1):
   if (2+i)%2:continue
   w=ws[(2+i)//2] if (2+i)//2<len(ws) else mp.mpf(0)
   v+=w/(q-1)/comb(n,2+i)*(comb(k+1,k-i)-(q*comb(k,k-i-1) if i<k else 0))
  coeff.append(v/q**(mp.mpf(k)/2))
 return coeff

def trace(Q,sgn):
 M=len(Q)-1
 # enforce reciprocal relation only to remove arithmetic error
 Q=[(Q[j]+sgn*Q[M-j])/2 for j in range(M+1)]
 if sgn<0 and M%2==0:
  H=[]
  for j in range(M-1):H.append(Q[j]+(H[j-2] if j>=2 else 0))
 elif M%2:
  H=[]
  for j in range(M):H.append(Q[j]-sgn*(H[j-1] if j else 0))
 else:H=Q
 g=(len(H)-1)//2
 return [H[g]]+[2*H[g+j] for j in range(1,g+1)]

def score(cs):
 mag=max(abs(v) for v in cs)
 if mag==0:return 1e9
 cs=np.array([float(v/mag) for v in cs])
 while len(cs)>1 and abs(cs[-1])<1e-13:cs=cs[:-1]
 rr=np.polynomial.chebyshev.chebroots(cs)
 return max([max(abs(z.imag),abs(z.real)-1) for z in rr]+[0])

if __name__=='__main__':
 for ell,j,eps in [(8,3,1),(10,3,1),(12,5,1),(5,2,0),(5,2,1)]:
  q=1/mp.cos(mp.pi*j/ell)**2;a=q-1;sgn=(-1)**(j*eps)
  print('FAMILY',ell,j,eps,'q',float(q),flush=True)
  for N in range(0,2*ell):
   n=ell*eps+2*N
   if n<4:continue
   qs=[zeta(n,basis(ell,a,eps,N,h),q) for h in range(N//ell+1)]
   ts=[trace(Q,sgn) for Q in qs]
   best=(score(ts[0]),0)
   if len(qs)>1:
    scale=a*ell*ell
    for la in list(np.linspace(-2,2,161))+[-100,-50,-20,-10,-5,5,10,20,50,100]:
     ss=score([x+mp.mpf(la)*scale*y for x,y in zip(ts[0],ts[1])])
     if ss<best[0]:best=(ss,la)
   print('n',n,'best',best,flush=True)
