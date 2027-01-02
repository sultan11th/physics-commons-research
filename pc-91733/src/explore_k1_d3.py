# Float exploration, used only to find parameters: d=3, V=R+eps|q|^6+P, K=3, k=1. Product ansatz l(q) x Gaussian(p). Find rational-friendly parameters.
import numpy as np, itertools, sys
from math import factorial
d=3
def exps(n): return [t for t in itertools.product(range(n+1),repeat=3) if sum(t)==n]
def mul(A,B):
    o={}
    for a,x in A.items():
        for b,y in B.items():
            k=tuple(i+j for i,j in zip(a,b)); o[k]=o.get(k,0)+x*y
    return o
def dif(A,j):
    o={}
    for a,x in A.items():
        if a[j]: k=list(a); k[j]-=1; o[tuple(k)]=o.get(tuple(k),0)+x*a[j]
    return o
def add(*L):
    o={}
    for c,A in L:
        for k,x in A.items(): o[k]=o.get(k,0)+c*x
    return o
R={(6,0,0):1,(0,6,0):1,(0,0,6):1,(2,2,2):3}
for t in [(4,2,0),(2,4,0),(4,0,2),(2,0,4),(0,4,2),(0,2,4)]: R[t]=-1
P={(3,1,0):1,(1,3,0):-1}
r2={(2,0,0):1,(0,2,0):1,(0,0,2):1}; r6=mul(r2,mul(r2,r2))
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
def x_(j): e=[0]*3; e[j]=1; return {tuple(e):1}
def gm(a): # gaussian moments
    r=1
    for n in a:
        if n%2: return 0
        r*=factorial(n)//(2**(n//2)*factorial(n//2))
    return r
def run(eps,kap,S,T,E,verbose=1):
    F=add((1,R),(eps,r6)); V=add((1,F),(1,P))
    e6=exps(6);e4=exps(4)
    l={}
    for e in exps(2): l[e]=T*gm(e)
    l4={e:10*T*T*gm(e) for e in e4}
    c=(3*E-6*T)/2
    l4[(3,1,0)]=c; l4[(1,3,0)]=-c
    l.update(l4)
    ev=lambda A:sum(x*l.get(k,0) for k,x in A.items())
    n0=np.array([S*(sum(np.prod([z[i]**e[i] for i in range(3)]) for z in Z)+kap*gm(e)) for e in e6],float)
    rows=[];rhs=[]
    for i in range(3):
        for j in range(3):
            A=mul(x_(i),dif(F,j)); rows.append([A.get(e,0) for e in e6]); rhs.append((T if i==j else 0)-ev(mul(x_(i),dif(P,j))))
    rows=np.array(rows,float); rhs=np.array(rhs)
    dl=np.linalg.lstsq(rows,rhs-rows@n0,rcond=None)[0]
    n=n0+dl
    for e,x in zip(e6,n): l[e]=x
    l[(0,0,0)]=1
    en=1.5*T+sum(x*l.get(k,0) for k,x in V.items())
    s2=1/(4*T)
    def lp(a): # exp(-s2 Lap/2)
        r=0
        for t in itertools.product(*[range(x//2+1) for x in a]):
            co=1
            for x,y in zip(a,t): co*=factorial(x)/(factorial(x-2*y)*factorial(y))*(-s2/2)**y
            r+=co*l.get(tuple(x-2*y for x,y in zip(a,t)),0)
        return r
    B=[e for m in range(4) for e in exps(m)]
    M=np.array([[lp(tuple(i+j for i,j in zip(a,b))) for b in B] for a in B],float)
    D=1/np.sqrt(np.abs(np.diag(M))); 
    return en, np.linalg.eigvalsh(D[:,None]*M*D)[:3], np.abs(dl).max()/S
for eps in (1e-1,3e-2,1e-2,3e-3,1e-3):
    for kap in (0.1,0.03,0.01,0.003,0.001):
        for ST in (1e2,1e4):
            T=100.;r=run(eps,kap,ST*T**3,T,1.0); print(eps,kap,ST,"E=",round(r[0],6),r[1],"%.2g"%r[2])
