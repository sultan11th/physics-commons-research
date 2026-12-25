"""Builds ../d4_certificate.json: minimum-Frobenius-norm dual matrices for the d = 4 seed, exact rationals."""
import json, itertools, os
from fractions import Fraction as Fr
from math import lcm
def mul(A,B): return [[(sum(A[i][k][0]*B[k][j][0]-A[i][k][1]*B[k][j][1] for k in range(len(B))),
                        sum(A[i][k][0]*B[k][j][1]+A[i][k][1]*B[k][j][0] for k in range(len(B)))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[(A[i][j][0],-A[i][j][1]) for i in range(len(A))] for j in range(len(A[0]))]
IP=[(1,0),(0,1),(-1,0),(0,-1)]
B0=[[(1,0),(0,0)],[(0,0),(1,0)],[(1,1),(0,0)],[(0,0),(1,1)]]
def Bg(a,b):
    out=[None]*4
    for j in range(4):
        c=IP[(b*j)%4]; out[(j+a)%4]=[(c[0]*z[0]-c[1]*z[1],c[0]*z[1]+c[1]*z[0]) for z in B0[j]]
    return out
SIG=[[[(1,0),(0,0)],[(0,0),(1,0)]],[[(0,0),(1,0)],[(1,0),(0,0)]],[[(0,0),(0,-1)],[(0,1),(0,0)]],[[(1,0),(0,0)],[(0,0),(-1,0)]]]
M={(g,s):mul(mul(Bg(*divmod(g,4)),SIG[s]),dag(Bg(*divmod(g,4)))) for g in range(16) for s in range(4)}
ID=[[(int(i==j),0) for j in range(4)] for i in range(4)]
ip=lambda A,B: sum(A[i][j][0]*B[i][j][0]+A[i][j][1]*B[i][j][1] for i in range(4) for j in range(4))
def solve(G,R):
    """row reduce [G|R]; returns (solution with free variables 0, rank)"""
    n=len(G); A=[[Fr(x) for x in G[i]]+[Fr(x) for x in R[i]] for i in range(n)]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,n) if A[i][c]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; q=A[r][c]; A[r]=[x/q for x in A[r]]
        for i in range(n):
            if i!=r and A[i][c]:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
    assert all(not any(A[i][n:]) for i in range(r,n))
    X=[[Fr(0)]*len(R[0]) for _ in range(n)]
    for i,c in enumerate(piv): X[c]=A[i][n:]
    return X,r
def comb(co,Ms,base=None):
    return [[tuple((base[i][j][t] if base else 0)+sum(c*m[i][j][t] for c,m in zip(co,Ms)) for t in (0,1)) for j in range(4)] for i in range(4)]
def pack(Y):
    d=lcm(*[Fr(t).denominator for r in Y for z in r for t in z]); return {"den":d,"num":[[[int(t*d) for t in z] for z in r] for r in Y]}
def canon(S): return min(tuple(sorted(((g//4+a)%4)*4+(g+b)%4 for g in S)) for a in range(4) for b in range(4))
out=[]
for S in sorted({canon(S) for S in itertools.combinations(range(16),4)}):
    Ms=[M[g,s] for g in S for s in range(4)]; G=[[ip(p,q) for q in Ms] for p in Ms]
    X,rk=solve(G,[[ip(p,ID)] for p in Ms]); r=comb([-x[0] for x in X],Ms,ID); tr=sum(r[i][i][0] for i in range(4))
    if tr!=0:
        out.append({"S":S,"type":"inconsistent","Y":pack([[tuple(t/tr for t in z) for z in row] for row in r])})
    else:
        assert rk==16
        X,_=solve(G,[[6 if i==j else 0 for j in range(16)] for i in range(16)])
        out.append({"S":S,"type":"half","Y":[pack(comb([X[i][k] for i in range(16)],Ms)) for k in range(16)]})
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","d4_certificate.json")
json.dump(out,open(p,"w"),separators=(",",":")); print(len(out),sum(o["type"]=="half" for o in out),os.path.getsize(p))
