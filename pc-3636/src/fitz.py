# for each z: quadratic for entry, D(u) normalised; then rational reconstruction in z
import numpy as np,json,glob,sys
from sympy import symbols,factor,Poly,discriminant,together
p=2**31-1
lab=json.load(open('runs/z3.npy.lab')); K=60
def mul(a,b):
    r=[0]*(K+1)
    for i,x in enumerate(a):
        if x:
            for j in range(K+1-i): r[i+j]=(r[i+j]+x*b[j])%p
    return r
def null(A):
    A=[[v%p for v in r] for r in A];piv=[];r=0;n=len(A[0])
    for c in range(n):
        k=next((k for k in range(r,len(A)) if A[k][c]),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r];iv=pow(A[r][c],-1,p);A[r]=[v*iv%p for v in A[r]]
        for m in range(len(A)):
            if m!=r and A[m][c]:
                f=A[m][c];A[m]=[(v-f*w)%p for v,w in zip(A[m],A[r])]
        piv.append(c);r+=1
        if r==len(A): break
    N=[]
    for f in [c for c in range(n) if c not in piv]:
        v=[0]*n;v[f]=1
        for i,c in enumerate(piv): v[c]=-A[i][f]%p
        N.append(v)
    return N
def quad(y,du):
    P=[[1]+[0]*K,y,mul(y,y)]
    c=[[0]*i+q[:K+1-i] for q in P for i in range(du+1)]
    N=null([list(r) for r in zip(*c)]); 
    assert len(N)==1,len(N)
    v=N[0]; return [v[j*(du+1):(j+1)*(du+1)] for j in range(3)]
def pm(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def rat(x):
    r0,r1,s0,s1=p,x%p,0,1
    while r1*r1*2>p: q=r0//r1; r0,r1,s0,s1=r1,r0-q*r1,s1,s0-q*s1
    return (r1,s1) if s1>0 else (-r1,-s1)
def ratfun(xs,ys,Z):
    # minimal rational function num/den through all points
    n=len(xs)
    for d in range(0,(n-4)//2):
        A=[[pow(x,i,p) for i in range(d+1)]+[-y*pow(x,i,p)%p for i in range(d+1)] for x,y in zip(xs,ys)]
        N=null(A)
        if N:
            v=N[0]
            nz=next(c for c in v[d+1:][::-1] if c); iv=pow(nz,-1,p); v=[rat(c*iv%p) for c in v]
            from sympy import Rational as R
            return factor(together(sum(R(*c)*Z**i for i,c in enumerate(v[:d+1]))/sum(R(*c)*Z**i for i,c in enumerate(v[d+1:]))))
    return None
if __name__=='__main__':
    Z,u=symbols('z u'); xs=[];Ds=[]
    for z in range(2,82):
        W=np.load(f'runs/z{z}.npy'); y=[int(v) for v in W[:,lab.index('PPNP<PPPP')]]
        C,B,A=quad(y,2); d=[(a-4*b)%p for a,b in zip(pm(B,B),pm(A,C))]
        iv=pow(d[0],-1,p); Ds.append([v*iv%p for v in d]); xs.append(z)
    D=0
    for i in range(5):
        c=ratfun(xs,[d[i] for d in Ds],Z); print('d',i,c); D+=c*u**i
    print('D=',factor(D)); print('disc_u D =',factor(discriminant(Poly(together(D),u).as_expr(),u)))
