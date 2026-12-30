# slice of M over GF(p): rational reconstruction of det DF, a_i, u_i, prefix-1 ; factor degrees and matching
import sys,random
from math import comb
from sympy import GF, Poly, symbols, factor_list
p=1000003; y=symbols('y'); n=int(sys.argv[1]); random.seed(int(sys.argv[2])); inv=lambda x: pow(x,p-2,p)
q0=[random.randrange(p) for _ in range(n-1)]; q1=[random.randrange(p) for _ in range(n-1)]
def peel(q):
    P=[comb(n,k)*(-1)**(n-k)%p for k in range(n+1)]; a=[];u=[]
    while len(P)>1:
        if len(q)==1: a.append(P[0]);break
        an=P[0]*inv(q[0])%p; j=len(P)-1
        r=[(P[k]-(q[k-1] if k else 0)-(an*q[k] if k<len(q) else 0))%p for k in range(j+1)]
        un=-r[j-1]%p; iv=inv(un); a.append(an);u.append(un);P,q=q,[-x*iv%p for x in r[1:j]]
    return a[::-1],u[::-1]
def ch(a,u):
    if not a:return [1]
    p0=[1];p1=[a[0],1]
    for j in range(1,len(a)):
        r=[0]*(j+2)
        for k,x in enumerate(p1): r[k+1]+=x; r[k]+=a[j]*x
        for k,x in enumerate(p0): r[k+1]-=u[j-1]*x
        p0,p1=p1,[x%p for x in r]
    return p1
def det(M):
    d=1;N=len(M)
    for i in range(N):
        s=next((r for r in range(i,N) if M[r][i]%p),None)
        if s is None:return 0
        if s!=i:M[i],M[s]=M[s],M[i];d=-d
        d=d*M[i][i]%p;iv=inv(M[i][i])
        for r in range(i+1,N):
            f=M[r][i]*iv%p
            if f:M[r]=[(x-f*z)%p for x,z in zip(M[r],M[i])]
    return d%p
def ev(t):
    a,u=peel([(c+d*t)%p for c,d in zip(q0,q1)]+[1]); M=[]
    for i in range(n-1):
        A=ch(a[:i],u[:max(i-1,0)]);B=ch(a[i+2:],u[i+2:]); r=[0]*(n-1)
        for s,x in enumerate(A):
            for k,z in enumerate(B): r[s+k]=(r[s+k]-x*z)%p
        M.append(r)
    o={'det':det(M)}; pr=1
    for i,x in enumerate(a):
        o['a%d'%(i+1)]=x; pr=pr*x%p
        if i<n-1:o['P%d-1'%(i+1)]=(pr-1)%p
    for i,x in enumerate(u):o['u%d'%(i+1)]=x
    return o
N=int(sys.argv[3]); xs=random.sample(range(p),N); E=[ev(x) for x in xs]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,z in enumerate(b): r[i+j]=(r[i+j]+x*z)%p
    return r
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def rr(vals): # rational reconstruction by EEA, minimal total degree at largest quotient
    m=[1]; f=[0]
    for x,v in zip(xs,vals): # newton interpolation
        fe=0;me=0
        for c in reversed(f):fe=(fe*x+c)%p
        for c in reversed(m):me=(me*x+c)%p
        k=(v-fe)*inv(me)%p; f=[((f[i] if i<len(f) else 0)+k*c)%p for i,c in enumerate(m)]; m=pmul(m,[-x%p,1])
    A,B=m,trim(f); s0,s1=[0],[1]; best=(9**9,None)
    if not B:return [0],[1]
    while B:
        cost=len(B)+len(s1)
        if cost<best[0]:best=(cost,(B[:],s1[:]))
        Q=[0]*(len(A)-len(B)+1);R=A[:];iv=inv(B[-1])
        for k in range(len(Q)-1,-1,-1):
            c=R[k+len(B)-1]*iv%p;Q[k]=c
            for j,z in enumerate(B):R[k+j]=(R[k+j]-c*z)%p
        R=trim(R); t=pmul(Q,s1); L=max(len(t),len(s0)); s2=trim([((s0[i] if i<len(s0) else 0)-(t[i] if i<len(t) else 0))%p for i in range(L)])
        A,B,s0,s1=B,R,s1,s2
    return best[1]
names={}
def fac(c):
    if len(c)<2:return []
    o=[]
    for f,k in Poly(c[::-1],y,modulus=p).factor_list()[1]:
        key=tuple(int(z)%p for z in f.monic().all_coeffs()); names.setdefault(key,'%s%d'%('f',len(names))+'(%d)'%f.degree()); o.append(names[key]+('^%d'%k if k>1 else ''))
    return o
for k in ['P%d-1'%i for i in range(1,n)]+['a%d'%i for i in range(1,n+1)]+['u%d'%i for i in range(1,n)]+['det']:
    a,b=rr([e[k] for e in E]); print(k,len(a)+len(b)-2,'/',N,'num',*fac(a),' den',*fac(b))
