"""Exploratory parameter scan, NOT an RH or nonexistence certificate.

Coefficient construction uses mpmath; root estimates use NumPy in double
precision. The search grid is finite and does not exclude other parameters,
higher-dimensional pencils, or larger degrees. See remaining-open-questions.md.
"""
from exotic_rh_probe import *
for ell,j,eps in [(8,3,1),(10,3,1),(12,5,1),(5,2,0),(5,2,1)]:
 q=1/mp.cos(mp.pi*j/ell)**2;a=q-1;sgn=(-1)**(j*eps)
 print('FAMILY',ell,j,eps,flush=True)
 for N in range(ell,2*ell):
  n=eps*ell+2*N
  ts=[trace(zeta(n,basis(ell,a,eps,N,h),q),sgn) for h in (0,1)]
  special=[]
  for point in (1,-1):
   f=[sum(c*point**i for i,c in enumerate(cs)) for cs in ts]
   if f[1]:special.append(-f[0]/f[1])
  if ts[1][-1]:special.append(-ts[0][-1]/ts[1][-1])
  test=[]
  for z in special:
   for scale in ['0.000001','0.001','0.01','0.1','1']:
    for sign in [-1,1]:test.append(z+sign*mp.mpf(scale)*max(abs(z),1))
  for i,x in enumerate(special):
   for y in special[:i]:test.append((x+y)/2)
  best=(1e99,0)
  for la in test:
   cs=[x+la*y for x,y in zip(*ts)]
   if abs(cs[-1])<mp.mpf('1e-30')*max(abs(v) for v in cs):continue
   ss=score(cs)
   if ss<best[0]:best=(ss,la)
  print(n,'best',best[0],mp.nstr(best[1],15),'critical', [mp.nstr(x,10) for x in special],flush=True)
