"""Independent finite checks of the general dihedral kernel-product theorem.

The proof is uniform. These checks use exact quadratic fields for the
original reduced-zeta identity and validated Arb signs for exhaustive
circle counts. Run with python-flint 0.9.0.
"""
from math import comb
from flint import fmpq as Q
import verify_higher_small_parameter_obstruction as ar

if not __debug__:
    raise RuntimeError("Assertions are essential; do not use -O.")


def construct(ell, m, h, v, cs, a):
    G, F, B = ar.forms(ell, a)
    AA = ar.mul(ar.mul(B, B), (ar.T, ar.Poly([])))
    Gell = ar.power(G, ell)
    w = ar.mul(ar.power(B, m), ar.mul(ar.power(F, h), ar.power(G, v)))
    for c in cs:
        factor = ar.sub(Gell, ar.scale(ar.mul(a, AA), c*ell*ell))
        w = ar.mul(w, factor)
    n = ell*(m+h+2*len(cs))+2*v
    N = n-2*m
    f = ar.pair(0)
    for e in range(ar.degree(w)+1):
        f = ar.add(f, ar.mul(ar.nth(w, e),
                   (ar.T**(2*e)*(1+ar.T)**(n-m-2*e), ar.Poly([]))))
    assert ar.degree(f) == N and ar.nth(f, 0) == ar.pair(1)
    z = tuple(ar.Poly([part[j]/comb(n,m+j) for j in range(N+1)]) for part in f)
    # Compare every original coefficient of x^(n-i)y^i with the defining
    # reduced-zeta equation, rather than just the substituted line.
    for i in range(n+1):
        actual = ar.pair(0)
        for b in range(max(0,min(N,i-m))+1) if i>=m else ():
            actual = ar.add(actual, ar.scale(ar.nth(z,b),
                          (-1)**(i-m-b)*comb(i,i-m-b)*comb(n,i)))
        expected = ar.nth(w,(i-m)//2) if i>=m and (i-m)%2==0 else ar.pair(0)
        assert ar.zero(ar.sub(actual,expected)), (ell,m,h,v,cs,i)
    if m>=2:
        q = ar.add(a,ar.pair(1))
        ordinary = ar.divexact(ar.mul(z,ar.mul((1-ar.T,ar.Poly([])),
                    ar.sub(ar.pair(1),ar.mul(q,(ar.T,ar.Poly([])))))),a)
        assert ar.degree(ordinary)<=n-m
    return n,z


def remove_forced(z,q,root,epsilon):
    N = ar.degree(z)
    if N==0:
        return z,0
    if N%2:
        factor=ar.add(ar.pair(epsilon),ar.mul(root,(ar.T,ar.Poly([]))))
        return ar.divexact(z,factor),1
    if epsilon==-1:
        factor=ar.sub(ar.mul(q,(ar.T*ar.T,ar.Poly([]))),ar.pair(1))
        return ar.divexact(z,factor),2
    return z,0


def main():
    # ell,j,quadratic discriminant,q rational part,q radical part,
    # sqrt(q) rational part,sqrt(q) radical part (needed only for odd ell).
    families=[
        (3,1,2,Q(4),Q(0),Q(2),Q(0)),
        (4,1,2,Q(2),Q(0),Q(0),Q(1)),
        (5,1,5,Q(6),Q(-2),Q(-1),Q(1)),
        (5,2,5,Q(6),Q(2),Q(1),Q(1)),
        (6,1,3,Q(4,3),Q(0),Q(0),Q(2,3)),
        (8,1,2,Q(4),Q(-2),None,None),
        (8,3,2,Q(4),Q(2),None,None),
        (10,1,5,Q(2),Q(-2,5),None,None),
        (10,3,5,Q(2),Q(2,5),None,None),
        (12,1,3,Q(8),Q(-4),None,None),
        (12,5,3,Q(8),Q(4),None,None),
    ]
    examples=[
        (2,0,0,[]),(3,1,0,[]),(2,2,1,[]),
        (4,1,2,[Q(1,4)]),(3,2,0,[Q(1,2),Q(1)]),
        (2,0,3,[Q(0),Q(1,3)]),(1,1,2,[Q(1,4)]),
        (0,2,1,[Q(3,4)]),
    ]
    cases=zeros=0
    for ell,j,disc,qa,qb,sa,sb in families:
        ar.D=disc;q=ar.pair(qa,qb);a=ar.sub(q,ar.pair(1))
        root=ar.pair(sa,sb) if sa is not None else None
        local_roots=0
        for m,h,v,cs in examples:
            n,z=construct(ell,m,h,v,cs,a)
            epsilon=(-1)**(m*(j+1)+h*j)
            reciprocal,forced=remove_forced(z,q,root,epsilon)
            want,found=ar.circle(reciprocal,q)
            assert want==found,(ell,j,m,h,v,cs,want,found)
            assert 2*found+forced==ar.degree(z)
            local_roots+=ar.degree(z);cases+=1
        zeros+=local_roots
        print(f"PASS ell={ell}, angle index={j}: 8 exact defining identities and exhaustive circle certificates; {local_roots} zeros.",flush=True)
    # This identifies the already established binary product as a special
    # member, including its normalization.
    ar.D=2;a=ar.pair(1);G,F,B=ar.forms(4,a)
    K=ar.sub(ar.power(G,4),ar.scale(ar.mul(ar.mul(B,B),(ar.T,ar.Poly([]))),4))
    assert K==(ar.Poly([1,0,14,0,1]),ar.Poly([]))
    print("PASS: ell=4,c=1/4 is exactly x^8+14x^4y^4+y^8.",flush=True)
    print(f"PASS: {cases} exact construction/normalization checks, {zeros} rigorously certified circle zeros.",flush=True)
    print("The all-degree theorem follows from the Mellin/Euler proof; C25-C27 residual combinations remain unresolved.",flush=True)


if __name__=='__main__':main()
