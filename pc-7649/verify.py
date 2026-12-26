"""verify.py : checks for "Nonelliptic billiard tables with a 1/2 caustic and a p/q caustic".
Run: python3 -I verify.py     (standard library only)
Exact arithmetic: claims 2, 4, 5 (cyclotomic field Q(zeta_4q), rational numbers) and 6 (integers).
60 digit decimal arithmetic, numerical evidence and not a proof: claims 1 and 3.
The existence theorem (Theorem 1 of proof.md) is proved on paper and is NOT verified by this program.
Exit code 0 only if all lines are PASS. Optional arguments select claims, for example: python3 -I verify.py 2 4"""
import sys, time, random, json, os
from fractions import Fraction as Fr
from math import gcd, atan2
from decimal import Decimal as D, getcontext, Context, ROUND_CEILING, ROUND_FLOOR
# ------------------------------------------------------------------ Part A: exact series code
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

# ------------------------------------------------------------------ Part B: 60 digit decimal arithmetic
getcontext().prec=60
def dpi():
    def at(n):                                  # arctan(1/n)
        t=D(1)/n; s=t; k=1
        while abs(t)>D(10)**-70: t=-t/(n*n); k+=2; s+=t/k
        return s
    return 4*(4*at(5)-at(239))
PI=dpi()
def sc(x):
    """sin, cos by argument reduction and Taylor series"""
    x=x%(2*PI); y=x/16; s=t=y; c=u=D(1); k=1
    while abs(t)>D(10)**-64:
        u=-u*y*y/((2*k-1)*(2*k)); c+=u; t=-t*y*y/((2*k)*(2*k+1)); s+=t; k+=1
    for _ in range(4): s,c=2*s*c,c*c-s*s
    return s,c
def upb(x): return format(Context(prec=2,rounding=ROUND_CEILING).create_decimal(abs(x)),"e")      # printed upper bound
def lowb(x): return format(Context(prec=2,rounding=ROUND_FLOOR).create_decimal(x),"e")            # printed lower bound, with sign
def angle(c,s):
    """angle of the unit vector (c,s)"""
    a=D(atan2(float(s),float(c)))
    for _ in range(5): sa,ca=sc(a); a+=(s*ca-c*sa)
    return a
class Table:
    """support function h(q) = sum a_k cos(kq), rotation number P/Q of the second caustic"""
    def __init__(s,a,P,Q):
        s.a=a; s.K=max(a); s.g=0; s.P,s.Q=P,Q; s.mu=PI*P/Q
        for k in a: s.g=gcd(s.g,k)
        sm=sc(s.mu)[0]                           # circulant inverse of A on V (proof of Lemma 5.1)
        s.inv=[sum(sc(2*PI*r*m/Q)[1]/(2*sm*sc(PI*r/Q)[0]**2) for r in range(1,Q))/Q for m in range(Q)]
    def jet(s,q):
        sn,cs=sc(s.g*q); S0,C0=D(0),D(1); h=h1=h2=D(0)
        for k in range(0,s.K+1,s.g):
            v=s.a.get(k)
            if v: h+=v*C0; h1-=k*v*S0; h2-=k*k*v*C0
            S0,C0=S0*cs+C0*sn,C0*cs-S0*sn
        return h,h1,h2
    def point(s,q):
        h,h1,h2=s.jet(q); sn,cs=sc(q); return (h*cs-h1*sn, h*sn+h1*cs),(-(h+h2)*sn,(h+h2)*cs),(cs,sn)
def solve(T,theta):
    """critical polygon phi_0..phi_Q. theta is a function of x, so that the phase can be fixed together with x in one contraction"""
    Q=T.Q; x=[D(0)]*Q
    for _ in range(600):
        th=theta(x); f=[th+2*T.mu*i+x[i] for i in range(Q)]; f.append(f[0]+2*PI*T.P); S1=[];S2=[]
        for i in range(Q):
            h,h1,_=T.jet((f[i]+f[i+1])/2); s,c=sc((f[i+1]-f[i])/2); S1.append(h1*s-h*c); S2.append(h1*s+h*c)
        G=[S2[i-1]+S1[i] for i in range(Q)]; dx=[sum(T.inv[(i-j)%Q]*G[j] for j in range(Q)) for i in range(Q)]
        x=[a+b for a,b in zip(x,dx)]
        if max(map(abs,dx))<D(10)**-55: break
    else: raise RuntimeError("no convergence")
    th=theta(x); f=[th+2*T.mu*i+x[i] for i in range(Q)]; f.append(f[0]+2*PI*T.P); return th,f
def crit(T,th): return solve(T,lambda x:th)[1]
def wval(T,f): h,h1,_=T.jet((f[0]+f[1])/2); s,c=sc((f[1]-f[0])/2); return h*c+h1*s
def Lambda(T,th):
    f=crit(T,th); return sum(2*T.jet((f[i]+f[i+1])/2)[0]*sc((f[i+1]-f[i])/2)[0] for i in range(T.Q))
def Psi(T,th):
    f=crit(T,th); return (f[0]+f[1])/2, 2*sc((f[1]-f[0])/2)[0]
def Psi_inv(T,q): return solve(T,lambda x:q-T.mu-(x[0]+x[1])/2)[0]
def caustic_w(T,phi):
    """support function w of the P/Q caustic at the normal angle phi (Proposition 8.2)"""
    return wval(T,solve(T,lambda x:phi-2*T.mu-x[1])[1])
def hit(T,phi,w,guess):
    """boundary point on the line {z.n_phi = w} near the normal angle guess"""
    s,c=sc(phi); r=guess
    for _ in range(80):
        P,dP,_=T.point(r); e=(P[0]*c+P[1]*s-w)/(dP[0]*c+dP[1]*s); r-=e
        if abs(e)<D(10)**-52: return r
    raise RuntimeError("no convergence")
def trace(T,phi,w,steps,half):
    """Billiard flow in the plane from the reflection law only. The first chord is on the line {z.n_phi = w}, followed in the direction t_phi.
    half = expected half angle between consecutive lines. Yields (normal angle, support number) of every later line."""
    s,c=sc(phi); v=(-s,c); r=hit(T,phi,w,phi+half); first=r
    for _ in range(steps):
        Pt,_,n=T.point(r); a=v[0]*n[0]+v[1]*n[1]; v=(v[0]-2*a*n[0],v[1]-2*a*n[1])
        ph=angle(v[1],-v[0]); wn=Pt[0]*v[1]-Pt[1]*v[0]; yield ph,wn
        r=hit(T,ph,wn,r+2*half)
    yield r-first,None
def table_from_series(h,eps,P,Q):
    F.init(P,Q); a={}; sq=PI/(2*Q)
    for k,c in enumerate(h.c):
        for j,v in c.items():
            if j>=0: a[j]=a.get(j,D(0))+(1 if j==0 else 2)*sum(D(x)*sc(i*sq)[1] for i,x in enumerate(v[:-1]) if x)/D(v[-1])*D(eps)**k
    return Table(a,P,Q)
results=[]
def report(n,ok,text): results.append(bool(ok)); print("CLAIM %d: %s  %s"%(n,"PASS" if ok else "FAIL",text),flush=True)
def is_const(p): return all(k==0 for k in p)
def pq_caustic(T,phis,wrong=None):
    """largest tangency defect over all reflections, closing defect, winding"""
    W=wrong or (lambda f:caustic_w(T,f)); bad=D(0); close=D(0); wind=True
    for f0 in phis:
        w0=W(f0); out=list(trace(T,f0,w0,T.Q,T.mu)); bad=max([bad]+[abs(w-W(f)) for f,w in out[:-1]])
        fl,wl=out[-2]; d=(fl-f0)%(2*PI); d=min(d,2*PI-d); close=max(close,d,abs(wl-w0)); wind&=abs(out[-1][0]-2*PI*T.P)<D("0.001")
    return bad,close,wind
def exact_half(h):
    """1/2 caustic for h = sum a_k cos(kq) with rational a_k, in exact arithmetic with complex Fourier coefficients.
    Points of the plane are complex numbers, so n_q = e^{iq}, t_q = i e^{iq}. A curve is a dict mode -> Gaussian rational."""
    def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def add(*L):
        r={}
        for A in L:
            for k,v in A.items(): u=r.get(k,(0,0)); r[k]=(u[0]+v[0],u[1]+v[1])
        return {k:v for k,v in r.items() if v!=(0,0)}
    sc_=lambda A,z:{k:mul(v,z) for k,v in A.items()}; der=lambda A:{k:mul(v,(0,Fr(k))) for k,v in A.items() if k}
    half=lambda A:{k:((v[0],v[1]) if k%2==0 else (-v[0],-v[1])) for k,v in A.items()}
    en=lambda A:{k+1:v for k,v in A.items()}      # times n_q
    H={}
    for k,a in h.items():
        for j in ({k,-k}): H[j]=(a if k==0 else a/2,Fr(0))
    H1,H2=der(H),der(der(H)); H3=der(H2); I=(Fr(0),Fr(1)); M=(Fr(-1),Fr(0))
    G=add(en(H),sc_(en(H1),I)); X=add(sc_(en(H1),I),sc_(en(H2),M))
    ok=add(G,sc_(half(G),M))=={1:(Fr(2),Fr(0))} and add(half(X),sc_(X,M))=={} and add(der(X),en(add(H1,H3)))=={}
    return ok
def ledger(q):
    """Recomputes exponents and strip levels of Lemma 6.1 and Proposition 6.2 from the rules (R1)-(R3) and (5.2)-(5.5).
    A bound is (list of monomials (i,j,k) for C eps^-i s^-j e^k, level). Smallness (6.4): e <= c (eps s)^q."""
    mul=lambda x,y,l=None:([(a+d,b+f,c+g) for a,b,c in x[0] for d,f,g in y[0]],max(x[1],y[1]) if l is None else l)
    add=lambda *x:(sum((y[0] for y in x),[]),max(y[1] for y in x))
    s_=lambda n:([(0,n,0)],0); one=lambda l:([(0,0,0)],l)
    cauchy=lambda x,n:mul(s_(n),x,x[1]+1)                 # (R1)
    comp=lambda x,n=1:(x[0],x[1]+n)                       # (R2)
    divis=lambda x:mul(([(3,3,0)],0),x,x[1]+1)            # (R3)
    dh=lambda x,l,n=1:mul(s_(n),x,x[1]+l)                 # (5.2)-(5.4), base strip = level of x
    def A(f,E2,base=0):                                   # Lemma 6.1, levels relative to the base strip
        F=comp((f[0],3)); rhs=(F[0],max(comp(F)[1],4)); Q=divis(rhs); P=(Q[0],max(Q[1],4)); p=comp(P)
        eta=cauchy(p,2); d=cauchy(p,1)                    # (rho p)' on level d
        X=mul(d,(E2[0],3),d[1]+2)                         # t two levels further: R_omega H, then the segment
        Y=comp(comp(X))                                   # H^{-1}, then Psi
        return (eta[0],base+eta[1]),(Y[0],base+Y[1])
    e=([(0,0,1)],3); d1,Y=A(e,e); G1=dh(d1,2)
    a=(mul(([(1,0,0)],0),add(e,comp(G1)))[0],0); dl=add(d1,a)
    E1=add(Y,mul(a,e),dh(mul(dl,dl),1,2))
    G=dh(dl,2); R=add(e,comp(G)); xi=divis(R)
    partA=(mul(s_(2),mul(e,e))[0],5)
    partB=add(mul(cauchy(G,1),e,13),mul(mul(s_(2),e),G,13),mul(mul(s_(1),e),G,13)); cl=add(partA,partB)
    ch=xi; ch1=cauchy(ch,1); top=max(dl[1],ch[1]); z=add(dl,ch)
    E2=add(cl,mul(cauchy(e,1),xi),mul(s_(2),mul(z,z),top+4))
    b=add((dh(dl,2)[0],13),(mul(s_(1),ch)[0],13)); Bp=divis(b)
    base=max(Bp[1],ch1[1],dl[1]); f=add(e,dh(dl,1,2)); dz,E3=A(f,E2,base)
    T=add(dh(dl,0,2),dh(dz,0,1),mul(s_(2),ch),mul(s_(1),ch1))
    red=lambda x,k:[(i-q*(c-k),j-q*(c-k)) for i,j,c in x[0]]     # use e <= (eps s)^q for surplus powers
    err=[max(max(t) for t in red(x,2)) for x in (E1,E2,E3)]; chg=[max(max(t) for t in red(x,1)) for x in (dl,ch,ch1,dz,Bp,T)]
    tau=Fr(1,100); w=lambda l:1-l*tau; lev=max(E1[1],E2[1],E3[1],dz[1],Bp[1])
    ok=max(err)<=q and max(chg)<=14 and all(x[1]<=26 for x in (E1,E2,E3,dz,Bp)) and w(lev)>Fr(1,2)
    ok&=w(base)*w(3)<=w(E2[1]) and w(base)*w(4)<=w(Bp[1])        # inclusions used in Step 4
    show=lambda x:"eps^-%d s^-%d (level %d)"%(max(t[0] for t in x[0]),max(t[1] for t in x[0]),x[1])
    return ok,"E1+ "+show(E1)+", E2+ "+show(E2)+", E3+ "+show(E3)+" e^3, zeta "+show(dz)+", B "+show(Bp)+", base level %d"%base
def main():
    t0=time.time(); part=[int(x) for x in sys.argv[1:]] or [1,2,3,4,5,6]     # optional: numbers of the claims to run
    cases=[(1,3,5,9),(1,3,7,5),(1,4,3,9),(1,4,5,5),(1,5,3,7),(2,5,3,7),(1,5,9,3),(1,6,5,3),(3,7,5,3),(3,8,3,7)]; data={}
    for P,Q,n,N in (cases if set(part)&{1,2,4,5} else []):
        F.init(P,Q); h=formal(n,N); L,gm=gamma_series(h); chi,om=conj(gm); data[P,Q,n]=(h,L,gm,chi,om,N)
    if set(part)&{1,2}:
        J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"table_n5_eps0.01.json")))
        num={int(k):D(v) for k,v in J["a"].items()}; ok=True; tabs=[]
        tabs.append(("1/3, file table_n5_eps0.01.json",Table(num,1,3),D(10)**-25,1))
        for key,eps in (((1,3,5),"0.002"),((1,3,7),"0.001"),((1,4,3),"0.002"),((1,5,3),"0.002"),((2,5,3),"0.002"),((3,8,3),"0.0005")):
            tabs.append(("%d/%d, n=%d, order %d series, eps=%s"%(key+(data[key][5],eps)),table_from_series(data[key][0],eps,key[0],key[1]),D(10)**-11,3))
    # ---- Claim 1
    if 1 in part:
        rnd=random.Random(7649+1)
        for name,T,tol,cnt in tabs:
            n=T.g; cm=sc(T.mu)[1]; phis=[D(rnd.randint(0,6283))/1000 for _ in range(cnt)]; bad,close,wind=pq_caustic(T,phis)
            st=D(10)**-10; rad=[]; far=[]
            for i in range(12):                          # one half period in 12 steps, second derivative by central differences
                th=PI*i/(11*n); (fm,wm),(f0,w0),(fp,wp)=[(f[1],wval(T,f)) for f in (crit(T,th-st),crit(T,th),crit(T,th+st))]
                f1=(fp-fm)/(2*st); f2=(fp-2*f0+fm)/st**2; w1=(wp-wm)/(2*st)/f1; w2=((wp-2*w0+wm)/st**2-w1*f2)/f1**2     # derivatives in phi
                rad.append(w0+w2); far.append((w0**2+w1**2).sqrt())
            hmin=2-sum(abs(v) for v in T.a.values()); conv=1-sum(abs(k*k-1)*abs(v) for k,v in T.a.items() if k)
            T0=Table({0:D(1),n:T.a[n].quantize(D("0.0001"))},T.P,T.Q); b0,_,_=pq_caustic(T0,[D("0.1")])
            good=bad<tol and close<tol and wind and (min(rad)>0)==(T is not tabs[0][1]) and max(far)<hmin and conv>0 and b0>100*bad
            print("  p/q = %s: tangency defect over all reflections %s, closing defect %s, winds p times: %s, caustic convex: %s"%(name,upb(bad),upb(close),wind,min(rad)>0))
            print("     caustic: radius of curvature >= %s, distance from 0 <= %s < %s <= inradius. Table: radius of curvature >= %s. Control 1+eps cos(nq): defect >= %s"
                  %(lowb(min(rad)),upb(max(far)),lowb(hmin),lowb(conv),lowb(b0))); ok&=good
        T=tabs[0][1]; w1,_,_=pq_caustic(T,[D("0.3")],wrong=lambda f:sc(T.mu)[1]); print("  control: the circle of radius cos(pi/3) as a wrong caustic has tangency defect >= %s"%lowb(w1)); ok&=w1>D(10)**-3
        print("  note: for n=5 and eps=0.01 (file) the envelope of the triangles is not convex yet. Proposition 8.2 needs small eps. At eps=0.002 it is convex")
    report(1,ok,"ILLUSTRATION ONLY (60 digits, approximate tables): chords tangent to the p/q caustic stay tangent and close. Theorem 1 is not tested here")
    # ---- Claim 2
    if 2 in part:
        rnd=random.Random(7649+2)
        ok=True; rat_={k:Fr(str(v)) for k,v in num.items()}; exs=[("file, n=5",rat_)]+[("series %d/%d n=%d"%k,{j:Fr(str(v)) for j,v in t.a.items()}) for k,t in
            zip([(1,3,5),(1,3,7),(1,4,3),(1,5,3),(2,5,3),(3,8,3)],[t[1] for t in tabs[1:]])]
        for name,a in exs:
            n=min(k for k in a if k); idn=exact_half(a); odd=all(k==0 or (k%2 and k%n==0) for k in a) and a[0]==1
            lead=(n**3-n)*abs(a[n]); rest=sum(Fr(k,n)*(k**3-k)*abs(v) for k,v in a.items() if k>n)       # |sin(kq)/sin(nq)| <= k/n
            xmax=sum((k+k*k)*abs(v) for k,v in a.items() if k); inr=2-sum(abs(v) for v in a.values())
            good=idn and odd and lead>rest and xmax<inr and a[n]!=0 and n>=3; ok&=good
            print("  %s: chord identities %s, |X| <= %s < %s, the first plus third derivative of h has only the 2n simple zeros pi k/n: %s, mode n present (not an ellipse): %s"%(name,idn,upb(D(xmax.numerator)/xmax.denominator),lowb(D(inr.numerator)/inr.denominator),lead>rest,a[n]!=0))
        c=exact_half({0:Fr(1),4:Fr(1,100)}); print("  control: 1 + 0.01 cos 4q passes the chord identities:",c)
        report(2,ok and not c,"1/2 caustic: double normals of length 2, envelope inside the table with n cusps, table not an ellipse. Exact rational arithmetic for these coefficient lists")
    # ---- Claim 3
    if 3 in part:
        rnd=random.Random(7649+3)
        ok=True
        for P,Q,a in ((1,3,{0:D(1),3:D("0.004"),5:D("0.01"),7:D("-0.003")}),(1,4,{0:D(1),3:D("0.01"),5:D("0.004")}),(2,5,{0:D(1),3:D("0.01"),5:D("-0.003")})):
            T=Table(a,P,Q); pc=[(k,D(rnd.randint(-99,99))/100,D(rnd.randint(-99,99))/100) for k in range(1,5)]
            def f(q):
                s=D(1)/3
                for k,u,v in pc: sn,cs=sc(k*q); s+=u*cs+v*sn
                return s
            ch=lambda q: Psi(T,Psi_inv(T,q))[1]; rho=lambda q: ch(q+PI)/ch(q)
            th=D(rnd.randint(0,6283))/1000; lhs=rhs=nov=D(0)
            for j in range(Q):
                q,c=Psi(T,th+2*T.mu*j); gam=Psi(T,th+2*T.mu*(j+1))[0]+PI
                lhs+=c*(f(q)/c-f(q+PI)/ch(q+PI)); rhs+=f(q)-rho(gam)*f(gam); nov+=f(q)-f(gam)
            q=D(rnd.randint(0,6283))/1000; sym=abs(rho(PI-q)*rho(q)-1); s=D(10)**-18
            fd=(Lambda(Table({**a,11:s},P,Q),th)-Lambda(Table({**a,11:-s},P,Q),th))/(2*s); ex=D(0)
            for j in range(Q): q,c=Psi(T,th+2*T.mu*j); ex+=c*sc(11*q)[1]
            print("  %d/%d: identity error %s, envelope formula error %s, rho(pi-q)rho(q)-1: %s, control without weight >= %s"%(P,Q,upb(lhs-rhs),upb(fd-ex),upb(sym),lowb(abs(lhs-nov))))
            ok&=abs(lhs-rhs)<D(10)**-45 and abs(fd-ex)<D(10)**-28 and sym<D(10)**-45 and abs(lhs-nov)>D(10)**-5
        report(3,ok,"D Lambda_h of the constructed direction equals the weighted sum along gamma, weight has odd logarithm (60 digit test at tables that are not solutions)")
    # ---- Claim 4
    if 4 in part:
        rnd=random.Random(7649+4)
        ok=True
        for (P,Q,n),(h,L,gm,chi,om,N) in data.items():
            F.init(P,Q); S.N=N+1; qS=fmul(rat(Q),F.S)
            good=all(is_const(c) for c in L.c) and all(not c for c in h.c[2::2]) and h.c[1]=={n:rat(1,2),-n:rat(1,2)}
            good&=all(j%n==0 and j%2 for c in h.c[1:] for j in c) and all(c.get(-j)==v and fconj(v)==v for c in h.c for j,v in c.items())
            good&=zero(fsub(L.c[2][0],fmul(rat(1,2),fmul(qS,fmul(Dk(n),Dk(n))))))
            S.N=2; u={}                                  # formula (3.1) for a random real u with modes outside QZ
            for k in range(1,2*Q+2):
                if k%Q: z=fadd(rat(rnd.randint(-5,5)),fmul(F.i,rat(rnd.randint(-5,5)))); u=tadd(u,{k:z}); u=tadd(u,{-k:fconj(z)})
            L2=toq0(Lam(S([{0:F.ONE},u]))[0].c[2]); pred={}
            for k,v in u.items():
                for l,w in u.items():
                    if (k+l)%Q==0: pred=tadd(pred,{k+l:fmul(fmul(qS,fmul(Dk(k),Dk(l))),fmul(v,w))})
            f31=not tadd(L2,tscal(pred,rat(-1))) and bool(pred); ok&=good and f31
            N3=[(k,j,v) for k,c in enumerate(h.c) if k>1 for j,v in c.items() if j>0][:1]
            print("  p/q=%d/%d n=%d: Lambda constant through order %d: %s, formula (3.1): %s, first correction: %s"%(P,Q,n,N+1,good,f31,"order %d, mode %d, coefficient %.4f"%(N3[0][0],N3[0][1],2*fnum(N3[0][2]).real) if N3 else "none up to order %d"%N))
        F.init(1,3); S.N=4; c1=any(not is_const(c) for c in Lam(S([{0:F.ONE},{5:rat(1,2),-5:rat(1,2)}]))[0].c)
        c2=not is_const(Lam(S([{0:F.ONE},{k:rat(1,2) for k in (5,-5,7,-7)}]))[0].c[2])
        L5=Lam(S([{0:F.ONE},{5:rat(1,2),-5:rat(1,2),1:rat(-1,2),-1:rat(-1,2)}]))[0]; z31=is_const(L5.c[1]) and is_const(L5.c[2])
        print("  controls for 1/3: cos5q alone fails by order 4:",c1,". cos5q+cos7q fails at order 2:",c2,". cos5t-cos t passes the second order test:",z31)
        report(4,ok and c1 and c2 and z31,"second order formula and formal solutions, exact arithmetic in cyclotomic fields")
    # ---- Claim 5
    if 5 in part:
        rnd=random.Random(7649+5)
        ok=True
        for (P,Q,n),(h,L,gm,chi,om,N) in data.items():
            F.init(P,Q); S.N=N+1; a2=fmul(fmul(rat(n),cot_(n)),fmul(Dk(n),Dk(n)))
            good=zero(om[1]) and zero(fsub(om[2],a2)) and not zero(a2) and all(not c for c in residual(gm,chi,om).c) and all(zero(fadd(v,c.get(-j,F.Z))) for c in chi.c for j,v in c.items())
            good&=F.ord>=3 and n%F.ord!=0 and (2*n)%F.ord!=0; ok&=good
            print("  p/q=%d/%d n=%d: ord %d, omega = pi + 2 pi p/q %+.6f eps^2 %+.4f eps^4 ...: %s"%(P,Q,n,F.ord,fnum(om[2]).real,fnum(om[4]).real,good))
        F.init(1,4); h,L,gm,chi,om,N=data[1,4,3]; S.N=N+1; w=list(om); w[2]=fadd(w[2],F.ONE); c1=any(residual(gm,chi,w).c); print("  control: twist changed by 1 leaves a residual:",c1)
        report(5,ok and c1,"gamma is formally conjugate to the rotation by pi + 2 pi p/q + a_2 eps^2 + ..., a_2 = n cot(n mu)(n cot(n mu) - cot(mu))^2, exact arithmetic")
    # ---- Claim 6
    if 6 in part:
        rnd=random.Random(7649+6)
        good,txt=ledger(22); bad,_=ledger(21)
        print("  "+txt); print("  control: exponent 21 is accepted:",bad)
        report(6,good and not bad,"bookkeeping of the Newton step: exponents 22 and 14, final level 26, width kept 0.74. Arithmetic of the estimates only")
    print("Theorem 1 (existence) rests on the written proof in proof.md. No line above verifies it.")
    print("time %.1f s"%(time.time()-t0)); sys.exit(0 if len(results)==len(part) and all(results) else 1)
if __name__=="__main__": main()
