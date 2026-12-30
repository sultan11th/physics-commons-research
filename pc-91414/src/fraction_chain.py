# param of critical manifold by p_{n-1}: peel off; exact fractions
import sys,random
from fractions import Fraction as Fr
from math import comb
def peel(q,n):
    # q = p_{n-1} ascending monic coefficients; returns a,u with p_n=(t-1)^n or None
    P=[Fr(comb(n,k)*(-1)**(n-k)) for k in range(n+1)]; a=[];u=[]
    while len(P)>1:
        if len(q)==1: a.append(P[0]);break
        if q[0]==0:return None
        an=P[0]/q[0]; j=len(P)-1
        r=[(P[k]-(q[k-1] if k>0 else 0)-(an*q[k] if k<len(q) else 0)) for k in range(j+1)]
        # r=-t u p_{j-2}: r[0]=0,r[j]=0
        un=-r[j-1]
        if un==0:return None
        a.append(an);u.append(un);P,q=q,[-x/un for x in r[1:j]]
    return a[::-1],u[::-1]
def chain(a,u):
    p0=[Fr(1)];p1=[a[0],Fr(1)]
    for j in range(1,len(a)):
        r=[Fr(0)]*(j+2)
        for k,x in enumerate(p1): r[k+1]+=x; r[k]+=a[j]*x
        for k,x in enumerate(p0): r[k+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def mul(p,q):
    r=[Fr(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def det(M):
    M=[r[:] for r in M]; d=Fr(1); N=len(M)
    for i in range(N):
        p=next((r for r in range(i,N) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,N):
            f=M[r][i]/M[i][i]; M[r]=[x-f*y for x,y in zip(M[r],M[i])]
    return d
def sub(a,u,i,j): # chain on coords i..j-1
    return [Fr(1)] if i>=j else chain(a[i:j],u[i:j-1])
def detDF(a,u):
    n=len(a); M=[[-x for x in mul(sub(a,u,0,i),sub(a,u,i+2,n))] for i in range(n-1)]
    return det([[M[i][k] for i in range(n-1)] for k in range(n-1)])
