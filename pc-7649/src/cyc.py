"""Exact series code in the cyclotomic field Q(zeta_{4q}) for the billiard near the disk.  mu = pi p/q."""
from fractions import Fraction as Fr
from math import gcd
def cyclotomic(n):
    def div(a,b):                                   # exact division of integer polynomials, low degree first
        a=a[:]; out=[0]*(len(a)-len(b)+1)
        for i in range(len(out)-1,-1,-1):
            out[i]=a[i+len(b)-1]//b[-1]
            for j,c in enumerate(b): a[i+j]-=out[i]*c
        assert not any(a); return out
    f=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0: f=div(f,cyclotomic(d))
    return f
class F:
    """setting: field and rotation number"""
    @classmethod
    def init(c,p,q):
        c.p,c.q,c.M=p,q,4*q; ph=cyclotomic(c.M); c.g=len(ph)-1
        c.pw=[]; v=[1]+[0]*(c.g-1)
        for k in range(max(c.M,2*c.g)):
            c.pw.append(tuple(v)); t=v[-1]; v=[0]+v[:-1]; v=[a-t*b for a,b in zip(v,ph)]
        c.Z=(0,)*c.g+(1,); c.ONE=c.pw[0]+(1,)
        c.i=root(q); c.S=fmul(fsub(root(2*p),root(-2*p)),finv(fmul(rat(2),c.i))); c.C=fmul(fadd(root(2*p),root(-2*p)),rat(1,2))
        w0=2*q+4*p; c.w0=w0                         # omega_0 = pi + 2 mu in units 2 pi/M
        c.ord=c.M//gcd(w0,c.M)
def nrm(v,n):
    g=n
    for a in v:
        g=gcd(g,a)
        if g==1: return tuple(v)+(n,)
    return tuple(a//g for a in v)+(n//g,)
def root(k): return F.pw[k%F.M]+(1,)
def rat(a,b=1):
    x=Fr(a,b); return (x.numerator,)+(0,)*(F.g-1)+(x.denominator,)
def fadd(x,y):
    n,m=x[-1],y[-1]
    if n==m: return nrm([a+b for a,b in zip(x[:-1],y[:-1])],n)
    return nrm([a*m+b*n for a,b in zip(x[:-1],y[:-1])],n*m)
def fneg(x): return tuple(-a for a in x[:-1])+(x[-1],)
def fsub(x,y): return fadd(x,fneg(y))
def fmul(x,y):
    g=F.g; r=[0]*(2*g-1)
    for i in range(g):
        a=x[i]
        if a:
            for j in range(g): r[i+j]+=a*y[j]
    o=r[:g]
    for k in range(g,2*g-1):
        if r[k]:
            for j,c in enumerate(F.pw[k]): o[j]+=r[k]*c
    return nrm(o,x[-1]*y[-1])
_inv={}
def finv(x):
    key=(F.M,x)
    if key in _inv: return _inv[key]
    g=F.g; cols=[fmul(x,F.pw[k]+(1,)) for k in range(g)]
    A=[[Fr(cols[j][i],cols[j][-1]) for j in range(g)]+[Fr(int(i==0))] for i in range(g)]
    for i in range(g):
        k=next(k for k in range(i,g) if A[k][i]); A[i],A[k]=A[k],A[i]; t=A[i][i]; A[i]=[a/t for a in A[i]]
        for k in range(g):
            if k!=i and A[k][i]: t=A[k][i]; A[k]=[a-t*b for a,b in zip(A[k],A[i])]
    s=[A[i][g] for i in range(g)]; n=1
    for a in s: n=n*a.denominator//gcd(n,a.denominator)
    _inv[key]=nrm([int(a*n) for a in s],n); return _inv[key]
def fconj(x):
    r=F.Z
    for k in range(F.g):
        if x[k]: r=fadd(r,fmul(root(-k),rat(x[k],x[-1])))
    return r
def zero(x): return not any(x[:-1])
def fnum(x):
    from cmath import exp,pi
    return sum(a*exp(2j*pi*k/F.M) for k,a in enumerate(x[:-1]))/x[-1]
def sin_(k): return fmul(fsub(root(2*F.p*k),root(-2*F.p*k)),finv(fmul(rat(2),F.i)))      # sin(k mu)
def cos_(k): return fmul(fadd(root(2*F.p*k),root(-2*F.p*k)),rat(1,2))
def cot_(k): return fmul(cos_(k),finv(sin_(k)))
def Dk(k): return fsub(fmul(rat(k),cot_(k)),cot_(1))                                      # D_k of Lemma 3.1
# trigonometric polynomials: dict mode -> element
def tadd(p,q):
    r=dict(p)
    for k,v in q.items():
        s=fadd(r[k],v) if k in r else v
        if zero(s): r.pop(k,None)
        else: r[k]=s
    return r
def tscal(p,c): return {} if zero(c) else {k:fmul(v,c) for k,v in p.items()}
def tmul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            s=fmul(v,w); m=k+l; r[m]=fadd(r[m],s) if m in r else s
    return {k:v for k,v in r.items() if not zero(v)}
def tshift(p,j): return {k:fmul(v,root(k*j)) for k,v in p.items()}                        # f(t + 2 pi j/M)
def tder(p): return {k:fmul(v,fmul(F.i,rat(k))) for k,v in p.items() if k}
class S:
    N=4
    def __init__(s,c=None): s.c=(c or [])+[{} for _ in range(S.N+1-len(c or []))]
    def __add__(s,o): return S([tadd(a,b) for a,b in zip(s.c,o.c)])
    def __sub__(s,o): return s+o.scal(rat(-1))
    def scal(s,c): return S([tscal(a,c) for a in s.c])
    def __mul__(s,o):
        r=[{} for _ in range(S.N+1)]
        for i,a in enumerate(s.c):
            if a:
                for j in range(S.N+1-i):
                    if o.c[j]: r[i+j]=tadd(r[i+j],tmul(a,o.c[j]))
        return S(r)
    def shift(s,j): return S([tshift(a,j) for a in s.c])
    def der(s): return S([tder(a) for a in s.c])
def const(c): return S([{0:c}])
def compose(f,d,j=0):
    """f(t + 2 pi j/M + d(t)) with d = O(eps)"""
    assert not d.c[0]
    f=f.shift(j); r=f; pw=const(F.ONE)
    for n in range(1,S.N+1): f=f.der(); pw=(pw*d).scal(rat(1,n)); r=r+f*pw
    return r
def sincos(d):
    """sin and cos of mu + d"""
    s=S(); c=const(F.ONE); pw=const(F.ONE)
    for n in range(1,S.N+1):
        pw=(pw*d).scal(rat(1,n)); sg=rat([1,1,-1,-1][n%4])
        if n%2: s=s+pw.scal(sg)
        else: c=c+pw.scal(sg)
    return s.scal(F.C)+c.scal(F.S), c.scal(F.C)-s.scal(F.S)
def solve_x(h):
    dh=h.der(); x=S(); u=2*F.p; half=rat(1,2)
    for _ in range(S.N):
        x1=x.shift(2*u); y=(x+x1).scal(half); d=(x1-x).scal(half)
        s,c=sincos(d); hq=compose(h,y,u); hd=compose(dh,y,u)
        G=(hd*s+hq*c).shift(-2*u)+(hd*s-hq*c)
        x=x+S([{k:fmul(v,finv(fmul(fmul(rat(2),F.S),fmul(sin_(k),sin_(k))))) for k,v in g.items() if k%F.q} for g in G.c])
    return x
def Lam(h):
    """Lambda, Psi - theta - mu, chord factor, as series in theta"""
    x=solve_x(h); u=2*F.p; x1=x.shift(2*u); y=(x+x1).scal(rat(1,2)); d=(x1-x).scal(rat(1,2))
    s,_=sincos(d); T=(compose(h,y,u)*s).scal(rat(2)); L=S([{k:fmul(v,rat(F.q)) for k,v in t.items() if k%F.q==0} for t in T.c])
    return L,y,s.scal(rat(2))
def toq0(p): return tshift(p,-2*F.p)                                                      # theta -> q0 = theta + mu
def formal(n,N):
    """Proposition 4.1: h with Lambda constant through order N+1"""
    S.N=N+1; h=S([{0:F.ONE},{n:rat(1,2),-n:rat(1,2)}]); qS=fmul(rat(F.q),F.S)
    for k in range(3,N+1,2):
        f=toq0(Lam(h)[0].c[k])
        if F.q%2==0: assert not f
        assert all(j%2 and j%(F.q*n)==0 for j in f)
        h.c[k]=tadd(h.c[k],tscal(f,fmul(rat(-1,2),finv(qS))))
        L=Lam(h)[0]; assert not L.c[k]
        f={j:v for j,v in toq0(L.c[k+1]).items() if j}; assert all(j%2==0 and j%(F.q*n)==0 for j in f)
        b={}
        for j,v in f.items():                       # b_{j-n} = b_{n-j} = - f_j/(2 q S D_n D_{j-n})
            t=fmul(v,finv(fmul(rat(-2),fmul(qS,fmul(Dk(n),Dk(j-n)))))); b=tadd(b,{j-n:t}); b=tadd(b,{n-j:t})
        h.c[k]=tadd(h.c[k],b)
    return h
def gamma_series(h):
    """gamma(t) = t + omega_0 + gm(t)"""
    L,psi,c=Lam(h); inv=S(); u=2*F.p
    for _ in range(S.N): inv=compose(psi,inv,-u).scal(rat(-1))
    return L,inv+compose(psi,inv,u)
def residual(gm,chi,om):
    dl=S([{0:o} if not zero(o) else {} for o in om])
    return chi+compose(gm,chi,F.q)-compose(chi,dl,F.w0)-dl
def conj(gm):
    """H = t + pi/2 + chi and omega with gamma H = H R_omega, order by order (Proposition 4.2)"""
    chi=S(); om=[F.Z]*(S.N+1)
    for n in range(1,S.N+1):
        r=residual(gm,chi,om); assert all(not r.c[j] for j in range(n)); r=r.c[n]; om[n]=r.get(0,F.Z)
        res={k:v for k,v in r.items() if k and k%F.ord==0}; phi=S()
        phi.c[n]={k:fmul(fneg(v),finv(fsub(F.ONE,root(F.w0*k)))) for k,v in r.items() if k%F.ord}
        if n<=2: assert not res
        elif res: phi.c[n-2]={k:fmul(v,finv(fmul(om[2],fmul(F.i,rat(k))))) for k,v in res.items()}
        chi=phi+compose(chi,phi)
    return chi,om
