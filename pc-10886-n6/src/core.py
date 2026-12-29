# Floating-point library of the search: block tables, functional tables, Wick sum. Independent of the ball arithmetic in verify.py.
# exploration library (double precision); exact tables via Fractions in Q(sqrt2)
import numpy as np
from fractions import Fraction as Fr
from math import comb, sqrt
RS=3-2*sqrt(2)
class Q2:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): return Q2(s.a+o.a,s.b+o.b)
    def __mul__(s,o): return Q2(s.a*o.a+2*s.b*o.b,s.a*o.b+s.b*o.a)
    def sc(s,f): return Q2(s.a*f,s.b*f)
    def fl(s):
        # accurate float
        from decimal import Decimal,getcontext
        getcontext().prec=60
        r=Decimal(2).sqrt()
        v=Decimal(s.a.numerator)/Decimal(s.a.denominator)+r*Decimal(s.b.numerator)/Decimal(s.b.denominator)
        return float(v)
def tau_series(L):
    # log rho: d/dz log rho = 1/(z sqrt(1-z)); z=(1+y)/2 ; dy=2dz ; 1/(z sqrt(1-z)) dz = (1/2)*2/(1+y)*sqrt2/(sqrt(1-y)) dy
    # d tau/dy = sqrt2 /((1+y) sqrt(1-y))
    a=[Fr(comb(2*k,k),4**k) for k in range(L+1)]
    b=[sum(a[k]*(-1)**(m-k) for k in range(m+1)) for m in range(L+1)]
    return [Q2(0)]+[Q2(0,b[m]/(m+1)) for m in range(L)]
def e_polys(L,x):
    # e(y)=exp(E tau/2 + x log(1-y)); e_m as list of Q2 coefficients in E
    tau=tau_series(L); x=Fr(x)
    e=[[Q2(1)]]
    for m in range(1,L+1):
        # m e_m = sum_{k=1..m} k*(E tau_k/2 - x/k) e_{m-k}
        c=[Q2(0) for _ in range(m+1)]
        for k in range(1,m+1):
            t=tau[k].sc(Fr(k,2)); 
            for i,v in enumerate(e[m-k]):
                c[i+1]=c[i+1]+v*t
                c[i]=c[i]+v.sc(-x)
        e.append([v.sc(Fr(1,m)) for v in c])
    return e
def cpoly(K):
    # P_j(cosh s)=sum c_k(J) s^{2k}; w''+coth(s) w' = J w ; s coth s = sum_i h_i s^{2i}
    # s w'' + s coth s w'/... : multiply by s: s w'' + (s coth s) w' = J s w
    # s coth s = cosh/ (sinh/s)
    from math import factorial as f
    ch=[Fr(1,f(2*i)) for i in range(K+1)]; sh=[Fr(1,f(2*i+1)) for i in range(K+1)]
    h=[]
    for i in range(K+1): h.append(ch[i]-sum(h[q]*sh[i-q] for q in range(i)))
    c=[[Fr(1)]]
    for k in range(1,K+1):
        # coefficient of s^{2k-1}: 2k(2k-1)c_k + sum_{i} h_i 2(k-i) c_{k-i} = J c_{k-1}
        r=[Fr(0)]*(k+1)
        for q,v in enumerate(c[k-1]): r[q+1]+=v
        for i in range(1,k):
            for q,v in enumerate(c[k-i]): r[q]-=h[i]*2*(k-i)*v
        d=2*k*(2*k-1)+2*k
        c.append([v/d for v in r])
    return c
def dE(p,a):
    for _ in range(a): p=[v.sc(i) for i,v in enumerate(p)][1:]
    return p
def comps(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2==1 and m+n<=L]
def Mexact(L,x):
    e=e_polys(L,x); c=cpoly(L//2); out={}
    de=[[dE(p,a) for a in range(len(p)+1)] for p in e]
    for (m,n) in comps(L):
        T=[[Q2(0) for _ in range(L//2+1)] for _ in range(L+1)]
        for k in range((m+n)//2+1):
            for a in range(2*k+1):
                if a>m or 2*k-a>n: continue
                p=de[m][a]; q=de[n][2*k-a]; f=comb(2*k,a)*(-1)**a
                for i,u in enumerate(p):
                    for i2,w in enumerate(q):
                        t=(u*w).sc(f)
                        for kk,cc in enumerate(c[k]):
                            if cc: T[i+i2][kk]=T[i+i2][kk]+t.sc(cc)
        out[(m,n)]=T
    return out
def Mfloat(L,x):
    M=Mexact(L,x); cs=comps(L)
    return np.array([[[M[c][i][k].fl() for k in range(L//2+1)] for i in range(L+1)] for c in cs])
# angular matrices: C[k][jout,jin,(0:E coefficient,1:const)]
def angular(kmax,J):
    n=J+2*kmax+4
    T=np.zeros((n,n)); S=np.zeros((n,n))
    for j in range(n):
        if j+1<n: T[j+1,j]=(j+1)/(2*j+1)
        if j>0: T[j-1,j]=j/(2*j+1)
        # sin d_phi P_j = -(1-t^2)P_j' = j(j+1)/(2j+1) (P_{j+1}-P_{j-1})
        if j+1<n: S[j+1,j]=j*(j+1)/(2*j+1)
        if j>0: S[j-1,j]=-j*(j+1)/(2*j+1)
    I=np.eye(n); Tn=[I,T]; Un=[I,2*T]
    for i in range(2,2*kmax+1):
        Tn.append(2*T@Tn[-1]-Tn[-2]); Un.append(2*T@Un[-1]-Un[-2])
    CE=[None]+[(2*Tn[2*k]+I)[:J+1,:J+1] for k in range(1,kmax+1)]
    CC=[None]+[2*(Un[2*k-1]@S)[:J+1,:J+1] for k in range(1,kmax+1)]
    return CE,CC
class Blocks:
    def __init__(s,N,Jmax):
        s.N=N; s.J=Jmax; s.CE,s.CC=angular(N//2,Jmax)
    def B(s,l,D):
        D=np.asarray(D,float); N=s.N; J=s.J; j=np.arange(J+1)
        B=np.zeros((N//2+1,J+1)+D.shape); B[0,l]=1
        for q in range(1,N//2+1):
            n=2*q; rhs=np.zeros((J+1,)+D.shape)
            for k in range(1,q+1):
                E=D+n-2*k
                rhs+=np.tensordot(s.CE[k],B[q-k],1)*E+np.tensordot(s.CC[k],B[q-k],1)
            for jj in range(max(0,l-n)+(0),min(J,l+n)+1):
                if (jj-l)%2: continue
                B[q,jj]=rhs[jj]/((n*(2*D+n-3)+(jj-l)*(jj+l+1))/2)
        return B
    def V(s,l,D,Ms,B=None):
        # sum_nj B r*^n M(D+n,J)   -> list over Ms of [comp, D]
        D=np.asarray(D,float)
        if B is None: B=s.B(l,D)
        j=np.arange(s.J+1); JJ=(j*(j+1)).astype(float)
        out=[np.zeros((M.shape[0],)+D.shape) for M in Ms]
        for q in range(s.N//2+1):
            E=D+2*q
            for i,M in enumerate(Ms):
                EP=E[None]**np.arange(M.shape[1])[:,None]; JP=JJ[None]**np.arange(M.shape[2])[:,None]
                out[i]+=RS**(2*q)*np.einsum('cik,id,kj,jd->cd',M,EP,JP,B[q],optimize=True)
        return out
    def h(s,l,D,r,phi,B=None):
        # block / (4 r*)^D at rho=r e^{i phi}; r,phi 1d arrays -> [D,z]
        D=np.asarray(D,float)
        if B is None: B=s.B(l,D)
        from scipy.special import eval_legendre
        P=np.array([eval_legendre(a,np.cos(phi)) for a in range(s.J+1)])
        return sum(np.einsum('jd,jz,dz->dz',B[q],P,(r[None]**(D[:,None]+2*q))/RS**D[:,None],optimize=True) for q in range(s.N//2+1))
def zof(r,phi):
    rho=r*np.exp(1j*phi); return 4*rho/(1+rho)**2
def wick(r,phi,x):
    z=zof(r,phi); u=abs(z)**2; v=abs(1-z)**2
    return 1+u**x+(u/v)**x
