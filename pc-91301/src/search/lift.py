# relation over Q via one large prime. Symmetrised generators.
import random,sys,json,time
from math import comb
from fractions import Fraction
p=(1<<1279)-1; n=9
def tv(F,G,r,md=p):
    m,k=len(F)-1,len(G)-1; M=m-r;K=k-r; out=[0]*(M+K+1)
    for s in range(r+1):
        c=(-1)**s*comb(r,s)
        for i in range(M+1):
            ai=c*comb(M,i)*F[i+s]
            for q in range(K+1): out[i+q]+=ai*comb(K,q)*G[q+r-s]
    if md: return [v%md*INV[comb(M+K,i)]%md for i,v in enumerate(out)]
    return [Fraction(v,comb(M+K,i)) for i,v in enumerate(out)]
class D(dict):
    def __missing__(s,k): s[k]=pow(k,-1,p); return s[k]
INV=D()
def rref(rows,ncol=None):
    rows=[r[:] for r in rows]; piv=[]; r=0
    for c in range(ncol or len(rows[0])):
        q=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if q is None: continue
        rows[r],rows[q]=rows[q],rows[r]; iv=pow(rows[r][c],-1,p); rows[r]=[v*iv%p for v in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        piv.append(c); r+=1
        if r==len(rows): break
    return rows[:r],piv
def rat(v):
    a,b,s,t=p,v%p,0,1
    while b*b*2>p: q=a//b; a,b,s,t=b,a-q*b,t,s-q*t
    return Fraction(b,t)
