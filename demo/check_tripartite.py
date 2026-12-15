#!/usr/bin/env python3
"""Finite sanity check of the signed triangle identity (no solver or external libraries).
This does NOT replace the universal analytic proof. Run: python demo/check_tripartite.py
"""
from itertools import product

def instance(d):
    k = d//2 if d%2==0 else (d+1)//2
    V=[(p,i) for p in range(3) for i in range(d)]
    E=set()
    for p in range(3):
        q=(p+1)%3
        for i,j in product(range(d), repeat=2):
            if ((j-i)%d)<k:
                E.add(((p,i),(q,j)))
            else:
                E.add(((q,j),(p,i)))
    return V,E

def tri_count(V,E):
    return sum(((a,b) in E and (b,c) in E and (c,a) in E)
               for a,b,c in product(V,repeat=3) if len({a,b,c})==3)//3

def signed(d,E):
    X=[(0,i) for i in range(d)]
    Y=[(1,i) for i in range(d)]
    Z=[(2,i) for i in range(d)]
    x=lambda a,b: 1 if (a,b) in E else -1
    y=lambda b,c: 1 if (b,c) in E else -1
    z=lambda c,a: 1 if (c,a) in E else -1
    return d**3 + sum(sum(x(a,b) for a in X)**2 for b in Y) \
                + sum(sum(y(b,c) for b in Y)**2 for c in Z) \
                + sum(sum(x(a,b) for b in Y)**2 for a in X)

def main():
    for d in range(1,9):
        V,E=instance(d)
        assert len(V)==3*d and len(E)==3*d*d
        assert all(sum((v,w) in E for w in V)==d for v in V)
        assert all((v,u) not in E and v!=u for u,v in E)
        T=tri_count(V,E)
        rhs=signed(d,E)
        assert 4*T==rhs==d**3+3*d*(d%2), (d,T,rhs)
        print(f"d={d} vertices={3*d} triangles={T} signed_formula={rhs} PASS")
    print("ALL_TRIPARTITE_SANITY_CHECKS_PASS (finite only)")

if __name__=="__main__":
    main()
