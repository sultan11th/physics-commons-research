"""Exact tests of the identities (1.2), rho entries, Lemma 3.1, (6.4) and U_K >= 0 of proof.md.
Run: python3 -I identities.py   (standard library only)"""
from fractions import Fraction as F
from math import comb, factorial as f
def C(J,q):
    r=F(1)
    for i in range(q): r*=J*(J+1)-i*(i+1)
    return r/f(q)**2
# ---- constraint entries from the raw definition: polynomials in (s,t) truncated at total degree n
def st_raw(x,J,n,k):
    """left (min form) minus right, coefficient of s^k t^(n-k), unit weight"""
    left=F(0)
    for a in range(n+1):
        b=n-a; m=C(J,min(a,b))*F(x)**(1-n)
        if k>=a: left+=m*(-1)**b*comb(b,k-a)
    # right: x^2 (-1)^J sum_q C(J,q)(t/x)^q * [sum_m s^m/x^(m+1) + sum_m (-1)^m (s+t)^m/x^(m+1)]
    q=n-k; right=C(J,q)*F(x)**(-q-k-1)
    for i in range(n-k+1):
        m=n-i; right+=C(J,i)*F(x)**(-i-m-1)*(-1)**m*comb(m,k)
    return left-F(x)**2*(-1)**J*right
bad=0
for n in range(2,9):
    for k in range(1,n+1):
        want=2 if n==2 else 0
        bad+= st_raw(1,1,n,k)!=want
    for J in range(1,8):
        for x in (F(7,2),F(11)):
            if n==2:
                for k in (1,2): bad+= st_raw(x,J,2,k)!=-(J*(J+1)-2*(1-(-1)**J))/x
    for k in range(1,n+1): bad+= st_raw(F(5),0,n,k)!=0
print("rho, J=0 and order-2 entries: mismatches",bad)
# ---- (6.4)
def mul(a,b,M):
    r=[F(0)]*M
    for i,p in enumerate(a[:M]):
        if p:
            for j,q in enumerate(b[:M-i]): r[i+j]+=p*q
    return r
def inv(a,M):
    r=[F(0)]*M; r[0]=1/a[0]
    for m in range(1,M): r[m]=-sum(a[i]*r[m-i] for i in range(1,m+1))*r[0]
    return r
def powser(e,M):           # (1-x)^(-e)
    r=[F(1)]
    for m in range(1,M): r.append(r[-1]*(e+m-1)/m)
    return r
def legendre_coeffs(p):    # polynomial in z -> Legendre coefficients, by exact projection
    n=len(p); out=[]
    P=[[F(1)],[F(0),F(1)]]
    for J in range(1,n):
        a=[F(0)]+[F(2*J+1,J+1)*c for c in P[J]]
        for i,c in enumerate(P[J-1]): a[i]-=F(J,J+1)*c
        P.append(a)
    p=p[:]; out=[F(0)]*n
    for J in range(n-1,-1,-1):
        out[J]=p[J]/P[J][J]
        for i,c in enumerate(P[J]): p[i]-=out[J]*c
    return out
def pm(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,p in enumerate(a):
        for j,q in enumerate(b): r[i+j]+=p*q
    return r
mis=neg=0; negR=0
for eps in (F(1,200),F(1,50),F(1,7)):
    for n in range(3,12):
        N=n+eps; M=2*n+6
        # a(z)=1-eps-N(1-z)/2
        a0,a1=1-eps-N/2,N/2
        R=[F(1)]
        for i in range(n): R=pm(R,[a0+i,a1])
        R=pm(R,[(a0+n-1+3*eps/2)*2/eps/f(n),a1*2/eps/f(n)])
        RJ=legendre_coeffs(R); negR+=sum(c<0 for c in RJ)
        Lx=[F(1,m+1) for m in range(M)]          # L(x)/x
        Li=inv(Lx,M); pw=[[F(1)]+[F(0)]*(M-1)]
        for _ in range(n+4): pw.append(mul(pw[-1],Li,M))   # pw[k]=(x/L)^k
        def ext(series_e,deg,terms):              # [x^deg] (1-x)^(-e) sum c_k L^-k
            s=powser(series_e,M); tot=F(0)
            for k,c in terms: tot+=c*mul(s,pw[k],deg+k+1)[deg+k]
            return tot
        lam=lambda J:[(k+1,F((-1)**k*f(J+k),f(J-k)*f(k))/N**(k+1)) for k in range(J+1)]
        U=[ext(1-eps,n-1,lam(K)) for K in range(n)]
        neg+=sum(u<0 for u in U)
        # q(z)*sum (2K+1)U_K P_K through the recurrence
        c=[(2*K+1)*U[K] for K in range(n)]
        for sh in (4*eps/N,eps/N):
            d=[F(0)]*(len(c)+1)
            for K,v in enumerate(c):
                d[K]+=(1-sh)*v; d[K+1]+=v*F(K+1,2*K+1)
                if K: d[K-1]+=v*F(K,2*K+1)
            c=d
        c=[v*N*N/(2*eps*n) for v in c]
        for J in range(n-2):
            l=lam(J)
            t=[(k,eps/2*v) for k,v in l]+[(k+1,-k*v) for k,v in l]   # N*Lambda' at p=N L: -k c_k L^-(k+1)
            V=2/eps*ext(2*eps,n,t)
            mis+= RJ[J]!=c[J]-(-1)**(n-J)*(2*J+1)*V
print("identity (6.4): mismatches",mis," negative U_K:",neg," negative R_{n,J}:",negR)
raise SystemExit(bool(bad or mis or neg))
