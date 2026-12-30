#!/usr/bin/env python3
"""Finite checks of the ingredients of proof.md. Run: python3 -I verify.py
Exact parts use integers and fractions. The numerical parts (marked) are tests, not proofs.
The limit theorem itself rests on the written proof."""
import sys, random, math, multiprocessing
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
from scipy.special import jv, gammaln, j0
random.seed(20261230)
R = Q(24)
ANG = [(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13)),(Q(8,17),Q(-15,17)),(Q(-7,25),Q(-24,25)),(Q(1),Q(0)),(Q(20,29),Q(21,29))]

# ---------- polynomials as dicts exponent -> Fraction ----------
def add(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def mul(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            k=tuple(i+j for i,j in zip(a,b)); r[k]=r.get(k,0)+x*y
    return {k:v for k,v in r.items() if v!=0}
def power(p,n):
    r={(0,0,0):Q(1)}
    for _ in range(n): r=mul(r,p)
    return r
def d(p,i):
    r={}
    for a,x in p.items():
        if a[i]:
            k=list(a); k[i]-=1; r[tuple(k)]=x*a[i]
    return r
def sc(p,c): return {k:v*c for k,v in p.items()} if c else {}
def var(i): return {tuple(int(i==j) for j in range(3)):Q(1)}
def box(u): return add(add(d(d(u,2),2),d(d(u,0),0),-1),d(d(u,1),1),-1)
def boxn(u,n):
    for _ in range(n): u=box(u)
    return u
def lap(p): return add(add(d(d(p,0),0),d(d(p,1),1)),d(d(p,2),2))
V=[var(i) for i in range(3)]
ONE={(0,0,0):Q(1)}
VV=add(add(mul(V[0],V[0]),mul(V[1],V[1])),mul(V[2],V[2]))
Z2={(0,0,0):Q(4),(0,0,1):Q(1),(2,0,0):Q(-1,4),(0,2,0):Q(-1,4)}      # z^2 in t
def split(p):
    """p(v) = u0(t)+z u1(t), exact."""
    out=[{},{}]
    pw=[ONE]
    for (a,b,c),x in p.items():
        while len(pw)<=c//2: pw.append(mul(pw[-1],Z2))
        out[c%2]=add(out[c%2],mul({(a,b,0):x/Q(2)**(a+b)},pw[c//2]))
    return out
def order_ok(p,m):
    u0,u1=split(p); return not boxn(u0,m) and not boxn(u1,m-1)
def La(c,s): return add(add(VV,V[0],-2*c),V[1],-2*s)
def generator(m,deg):
    p={}
    for _ in range(2):
        c,s=random.choice(ANG); b=[0,0,0]
        for _ in range(m-1): b[random.randrange(3)]+=1
        p=add(p,mul({tuple(b):Q(random.randint(1,5))},power(La(c,s),random.randint(m+1,m+1+deg))))
    return p

def rank_mod(rows,P=2147483629):
    A=np.array(rows,dtype=object)%P; r=0
    for c in range(A.shape[1]):
        piv=next((i for i in range(r,A.shape[0]) if A[i,c]),None)
        if piv is None: continue
        A[[r,piv]]=A[[piv,r]]; A[r]=A[r]*pow(int(A[r,c]),-1,P)%P
        for i in range(A.shape[0]):
            if i!=r and A[i,c]: A[i]=(A[i]-A[i,c]*A[r])%P
        r+=1
        if r==A.shape[0]: break
    return r

def check_algebra():
    ok=True; neg=True
    # (b) span of t^alpha (omega.t)^(k-|alpha|), |alpha|<m, equals ker box^m in degree k. Pythagorean integer omega.
    P=2147483629
    for m,k in [(1,3),(1,5),(2,4),(2,6),(3,6),(3,7)]:
        mons=[(a,b,k-a-b) for a in range(k+1) for b in range(k+1-a)]
        idx={e:i for i,e in enumerate(mons)}; rows=[]
        for x in range(1,2*k+3):
            for sg in (1,-1):
                n=1+x*x; om=(sg*(1-x*x),2*x,n)       # integer null vector
                l={(1,0,0):om[0],(0,1,0):om[1],(0,0,1):om[2]}
                for al in [(a,b,m-1-a-b) for a in range(m) for b in range(m-a)]:
                    q=mul({al:1},power(l,k-m+1)); assert not boxn(q,m)
                    row=[0]*len(mons)
                    for e,v in q.items(): row[idx[e]]=int(v)
                    rows.append(row)
        dim=math.comb(k+2,2)-(math.comb(k-2*m+2,2) if k>=2*m else 0)
        ok&=rank_mod(rows)==dim
    # (a),(c) closure rules
    for m in (1,2,3):
        for _ in range(3):
            p=generator(m,1); ok&=order_ok(p,m)
            i=random.randrange(3)
            ok&=order_ok(mul(V[i],p),m+1) and order_ok(d(p,i),m+1) and order_ok(lap(p),m)
            E={}
            for l in range(3): E=add(E,mul(V[l],d(p,l)))
            ok&=order_ok(E,m+1)
            # falling factorial of E3=(v-e3).grad equals r-derivatives at r=1
            E3=lambda q: add(add(add(mul(V[0],d(q,0)),mul(V[1],d(q,1))),mul(V[2],d(q,2))),d(q,2),-1)
            q=E3(p); q2=add(E3(q),q,-1); pt=[Q(2,3),Q(-1,2),Q(5,7)]
            f=lambda r: sum(v*(r*pt[0])**k[0]*(r*pt[1])**k[1]*(1+r*(pt[2]-1))**k[2] for k,v in p.items())
            ev=lambda g: sum(v*pt[0]**k[0]*pt[1]**k[1]*pt[2]**k[2] for k,v in g.items())
            # exact second derivative of a polynomial in r by interpolation
            D=max(sum(k) for k in p); ys=[f(Q(1)+j) for j in range(D+1)]
            df=[ys]
            for _j in range(D): df.append([b-a for a,b in zip(df[-1],df[-1][1:])])
            coef=[Q(0)]*3; cur=[Q(1),Q(0),Q(0)]                # x(x-1)...(x-j+1)/j! mod x^3
            for j in range(D+1):
                for t in range(3): coef[t]+=cur[t]*df[j][0]
                cur=[(( -j)*cur[0])/(j+1),(cur[0]-j*cur[1])/(j+1),(cur[1]-j*cur[2])/(j+1)]
            ok&=ev(q)==coef[1] and ev(q2)==2*coef[2] and order_ok(q2,m+2)
            neg&=not order_ok(mul(V[2],p),m) and not order_ok(E,m)
    return ok,neg

def check_maps():
    ok=True; neg=0; T=0
    rnd=lambda a,b: a+(b-a)*Q(random.randint(0,10**6),10**6)
    while T<6000:
        case=random.random()<.7
        w0=None; a=Q(1,random.choice([10,30,10**3,10**5])); th=2*a/(1+a*a); ch=(1+a*a)/(1-a*a); sh=th*ch
        if case:
            rho=rnd(Q(12),R); rp=(rho+th)/(1+rho*th); e=rho-rp   # equivalent to tanh = eps/(rho rho'-1)
            if not 0<e<=Q(1,8):
                e=Q(1,random.choice([8,50,10**4])); continue
            assert th==e/(rho*rp-1); kap=ch*(rp*rp-1)/(rho*rp-1)
        else: rho=rnd(Q(0),Q(12)); rp=rho; e=Q(1,random.choice([8,9,100,10**5])); ch,sh,kap=Q(1),Q(0),Q(1)
        T+=1
        while 1:
            w=[rnd(-R,R),rnd(-R,R)]
            if random.random()<.5:
                h=random.choice([1,100,10**4]); w=[rho+rnd(Q(-1),Q(1))/h,rnd(Q(-1),Q(1))/h]
            if w[0]**2+w[1]**2<=R*R: break
        top=R*R-w[0]**2-w[1]**2; z2=random.choice([Q(0),top,rnd(Q(0),top),rnd(Q(0),top)/10**6])
        s=(2*(w[0]-rho),2*w[1],w[0]**2+w[1]**2+z2-rho**2); n=s[2]-rho*s[0]; dw=(w[0]-rho)**2+w[1]**2
        def img(lam):
            t=(2*rp+lam*(ch*s[0]+sh*s[2]),lam*s[1],rp**2-4+lam*(sh*s[0]+ch*s[2]))
            return t,4+t[2]-(t[0]**2+t[1]**2)/4
        lam=1-4*e; t,zz=img(lam); aa=ch+rho*sh
        wp=(lam*(aa*(w[0]-rho)+sh*n/2),lam*w[1])
        ok&= n==z2+dw and (t[0]/2-rp,t[1]/2)==wp and zz==lam*kap*n-wp[0]**2-wp[1]**2
        ok&= (1-5*e)*z2<=zz<=(1+e)*z2+5*e*dw
        ok&= t[2]+4<=(R*R-rho*e if case else R*R-4*e*(R*R-144))
        if case: ok&= sh<=e/139 and 1<=aa<=1+e/4 and 1-e/9<=kap<=1 and lam*ch<=1      # constants used in (4.2)
        if case:
            _,zz=img(Q(1)); neg+=zz<0
    # Lorentz covariance: box(u(Lt)) = lam^2 (box u)(Lt), exact
    ch,sh=Q(5,3),Q(4,3); lam=Q(2,3)
    L=[{(1,0,0):lam*ch,(0,0,1):lam*sh},{(0,1,0):lam},{(1,0,0):lam*sh,(0,0,1):lam*ch}]
    def comp(u):
        r={}
        for k,v in u.items(): r=add(r,sc(mul(mul(power(L[0],k[0]),power(L[1],k[1])),power(L[2],k[2])),v))
        return r
    for _ in range(5):
        u={tuple(random.randint(0,3) for _ in range(3)):Q(random.randint(1,9)) for _ in range(4)}
        ok&= add(box(comp(u)),sc(comp(box(u)),lam**2),-1)=={}
    return ok,neg>0

def check_division():
    """Lemma 2, steps 3 and 4: for any measure sigma, int u dsigma = <u,Rem>/q! for u in ker box^n, with Rem from the
    expansion at rho^2=1. Exact with complex rationals avoided by using the monomials of zeta=xi1+i xi2."""
    ok=True; neg=False
    atoms=[([Q(random.randint(-9,9),7) for _ in range(3)],Q(random.randint(-5,5) or 1)) for _ in range(5)]
    for n,q in [(1,3),(1,4),(2,5),(2,6),(3,7)]:
        P={}
        for a in range(q+1):
            for b in range(q+1-a):
                c=q-a-b; co=Q(math.factorial(q),math.factorial(a)*math.factorial(b)*math.factorial(c))
                P[(a,b,c)]=co*sum(w*t[0]**a*t[1]**b*t[2]**c for t,w in atoms)
        P={k:v for k,v in P.items() if v}
        # remainder: reduce powers of X=xi1^2+xi2^2 modulo (X-xi3^2)^n in each angular part.
        # equivalent and exact: repeatedly divide by D^n in xi1 (remainder has degree <2n in xi1) and compare functionals.
        Dn=power({(0,0,2):Q(1),(2,0,0):Q(-1),(0,2,0):Q(-1)},n); lead=Dn[(2*n,0,0)]; rem=dict(P)
        while True:
            k=next((k for k in sorted(rem,reverse=True) if k[0]>=2*n),None)
            if k is None: break
            rem=add(rem,mul({(k[0]-2*n,k[1],k[2]):rem[k]/lead},Dn),-1)
        for _ in range(3):
            x=random.randint(1,6); om=(1-x*x,2*x,1+x*x); al=[0,0,0]
            for _ in range(n-1): al[random.randrange(3)]+=1
            u=mul({tuple(al):Q(1)},power({(1,0,0):Q(om[0]),(0,1,0):Q(om[1]),(0,0,1):Q(om[2])},q-n+1))
            pair=lambda A,B: sum(v*B.get(k,0)*math.factorial(k[0])*math.factorial(k[1])*math.factorial(k[2]) for k,v in A.items())
            I=sum(w*sum(v*t[0]**k[0]*t[1]**k[1]*t[2]**k[2] for k,v in u.items()) for t,w in atoms)
            ok&= pair(u,P)==math.factorial(q)*I and pair(u,rem)==pair(u,P)
            u2=mul(u,{(0,0,0):Q(1)}); u2=add(u2,{(q,0,0):Q(1)}); neg|= pair(u2,rem)!=pair(u2,P)
    return ok,neg

def check_kernels():
    """Lemma 4, the localizing polynomial S_N, the circle selection and Lemma 6 (numerical, mpmath 50 digits)."""
    mp.mp.dps=50; ok=True; neg=False
    for N in (4,9,20):                                   # derivatives of (1-|s|^2)^N along unit directions
        for _ in range(12):
            r=mp.mpf(random.random())**mp.mpf('0.3'); co=mp.mpf(2*random.random()-1)
            # 1-|s+xu|^2 = A - 2Bx - x^2
            A=1-r*r; B=r*co; pol=[mp.mpf(1)]
            for _i in range(N):
                new=[mp.mpf(0)]*(len(pol)+2)
                for j,c in enumerate(pol): new[j]+=A*c; new[j+1]-=2*B*c; new[j+2]-=c
                pol=new
            for i in range(N+1):
                val=abs(pol[i])*mp.factorial(i); ok&= val<=(mp.e**3*N)**i; neg|= val>(mp.mpf(N)/4)**i
    for N in (1,5,30):
        for x in [mp.mpf(j)/200 for j in range(1,201)]:
            S=mp.sin((2*N+1)*mp.asin(x))/((2*N+1)*x)
            ok&= abs(S)<=min(1,1/((2*N+1)*x))+mp.mpf(10)**-40
            if (2*N+1)*mp.asin(x)<=mp.pi/2: ok&= S>=2/mp.pi-mp.mpf(10)**-40
    for _ in range(300):                                 # radius in [n,4n] with |D|>=n^2/4 on the circle
        n=random.randint(3,60); z=[complex(random.uniform(-9*n,9*n),random.uniform(-9*n,9*n)) for _ in range(3)]
        rt=(z[0]**2+z[1]**2)**.5; dist=[abs(z[2]-rt),abs(z[2]+rt)]
        good=[rr for rr in np.linspace(n,4*n,3001) if all(abs(rr-dd)>=n/2 for dd in dist)]
        ok&=bool(good); rr=good[len(good)//2]
        m=min(abs((z[2]+rr*np.exp(1j*t))**2-rt**2) for t in np.linspace(0,2*np.pi,721)); ok&= m>=n*n/4*(1-1e-9)
    # transform of (1-|s|^2)_+^{4n} in R^3 is explicit: pi^{3/2} Gamma(N+1) (2/x)^{N+3/2} J_{N+3/2}(x), x=sqrt(xi.xi)
    for n in (3,6):
        N=4*n
        for a in (30*n,200*n,2000*n):
            for im in (0,n,10*n):
                x=mp.mpc(a,im)                            # xi=(a+i im) u
                g=mp.pi**mp.mpf(1.5)*mp.gamma(N+1)*(2/x)**(N+mp.mpf(1.5))*mp.besselj(N+mp.mpf(1.5),x)
                bd=4*mp.pi/3*(mp.e**3*N)**N*(mp.sqrt(2)/abs(x))**N*mp.exp(abs(im)); ok&= abs(g)<=bd
    return bool(ok),bool(neg)

_gl={}
def GL(N):
    if N not in _gl:
        x,_=np.polynomial.legendre.leggauss(N); X=[];W=[]
        for a in x:
            a=mp.mpf(float(a))
            for _i in range(3):
                p0,p1=mp.mpf(1),a
                for j in range(2,N+1): p0,p1=p1,((2*j-1)*a*p1-(j-1)*p0)/j
                dd=N*(a*p1-p0)/(a*a-1); a-=p1/dd
            X.append(a); W.append(2/((1-a*a)*dd*dd))
        _gl[N]=(X,W)
    return _gl[N]
def transfer(n,k,tau0=mp.mpf('2.2'),w=mp.mpf(4),kT=mp.mpf('0.5'),r=mp.mpf('0.35'),dl=mp.mpf('0.25')):
    """1D model: symbol xi^n on [-1,1]. Base: a packet corrected to kill all degrees <n."""
    xs,ws=GL(2*n+80); N=len(xs)
    S=[mp.expj(n*tau0*x)*mp.exp(-(n*x/w)**2/2) for x in xs]; W0=list(S)
    P0=[mp.mpf(1)]*N; P1=list(xs)
    for j in range(n):
        if j==0: P=P0
        elif j==1: P=P1
        else:
            P=[((2*j-1)*x*b-(j-1)*a)/j for x,a,b in zip(xs,P0,P1)]; P0,P1=P1,P
        c=sum(wi*v*p for wi,v,p in zip(ws,W0,P))*(2*j+1)/2; S=[q-c*p for q,p in zip(S,P)]
    tv=sum(wi*abs(s) for wi,s in zip(ws,S)); S=[s/tv for s in S]
    M=k*n; qz,qw=GL(int(3*float(r)*M)+60); zs=[tau0+2*r*q for q in qz]
    Fv=[sum(wi*s*mp.expj(-n*z*x) for wi,s,x in zip(ws,S,xs)) for z in zs]
    H=[mp.sqrt(mp.pi/(kT*M))*mp.exp(-M*(z-tau0)**2/(4*kT))/f**k for z,f in zip(zs,Fv)]
    c=lambda s: abs(M/mp.pi*r*sum(q*h*mp.expj(M*z*s) for q,h,z in zip(qw,H,zs)))
    mom=max(abs(sum(wi*s*x**j for wi,s,x in zip(ws,S,xs))) for j in range(n))
    return max(c(dl+(2-dl)*mp.mpf(i)/40) for i in range(41)), c(0), mom

def check_transfer():
    mp.mp.dps=35; v=[transfer(40,k) for k in (2,4,8)]
    rate=[mp.log(v[i][0]/v[i+1][0])/(40*(k2-k1)) for i,(k1,k2) in enumerate([(2,4),(4,8)])]
    ok=all(x>mp.mpf('0.04') for x in rate) and all(x[2]<mp.mpf(10)**-25 for x in v) and v[2][0]<mp.mpf('1e-6') and v[2][1]>1
    # control: an uncorrected frequency inside the forbidden interval. The corrected base has almost no transform there.
    xs,ws=GL(160); n=40
    def rel(tau):
        S=[mp.expj(n*tau*x)*mp.exp(-(n*x/4)**2/2) for x in xs]; P0=[mp.mpf(1)]*160; P1=list(xs); cor=[mp.mpc(0)]*160
        for j in range(n):
            if j==0: P=P0
            elif j==1: P=P1
            else: P=[((2*j-1)*x*b-(j-1)*a)/j for x,a,b in zip(xs,P0,P1)]; P0,P1=P1,P
            c=sum(wi*q*p for wi,q,p in zip(ws,S,P))*(2*j+1)/2; cor=[a+c*p for a,p in zip(cor,P)]
        return sum(wi*abs(q) for wi,q in zip(ws,cor))/sum(wi*abs(q) for wi,q in zip(ws,S))
    lo,hi=rel(mp.mpf('0.3')),rel(mp.mpf('2.2'))
    return bool(ok),bool(lo>mp.mpf('0.5') and hi<mp.mpf('1e-4')),[mp.nstr(x,4) for x in rate]

def check_data():
    """Boost derivatives of the even radial moments vanish below order m on the annual circle for the exact family
    G=box^m prod(1-t_i^2)^(4m) (weight G dt on the upper sheet and on the lower sheet), and not at order m."""
    ok=True; neg=False
    I=lambda k: Q(0) if k%2 else Q(2,k+1)
    for m in (1,2):
        g=ONE
        for i in range(3): g=mul(g,power(add(ONE,mul(V[i],V[i]),-1),4*m))
        G=boxn(g,m)
        integ=lambda p: sum(v*I(k[0])*I(k[1])*I(k[2]) for k,v in p.items())
        # |v-x|^2 = 4+t3 - x1 t1 - x2 t2 - 2 x3 z + |x|^2. Expand around x=e(a)+y with y a formal vector on a line y=r*dir
        for (c,s) in ANG[:3]:
            for dr in [(Q(1),Q(0),Q(0)),(Q(1,2),Q(-2),Q(0)),(Q(1),Q(1),Q(3)),(Q(0),Q(0),Q(1))]:
                # A + r B + r^2 C with A,B polynomials in t and z. store as list in r of (even,odd) parts in z
                A=({(0,0,0):Q(5),(0,0,1):Q(1),(1,0,0):-c,(0,1,0):-s},{})
                B=({(0,0,0):2*(c*dr[0]+s*dr[1]),(1,0,0):-dr[0],(0,1,0):-dr[1]},{(0,0,0):-2*dr[2]})
                C=({(0,0,0):sum(x*x for x in dr)},{})
                def zm(p,q): return (add(mul(p[0],q[0]),mul(mul(p[1],q[1]),Z2)),add(mul(p[0],q[1]),mul(p[1],q[0])))
                cur=[(ONE,{})]+[({},{}) for _ in range(m)]
                for i in range(1,2*m+3):
                    new=[({},{}) for _ in range(m+1)]
                    for o in range(m+1):
                        for sh,fac in ((0,A),(1,B),(2,C)):
                            if o+sh<=m:
                                x=zm(cur[o],fac); new[o+sh]=(add(new[o+sh][0],x[0]),add(new[o+sh][1],x[1]))
                    cur=new
                    vals=[integ(mul(cur[o][0],G)) for o in range(m+1)]
                    ok&=all(x==0 for x in vals[:m]); neg|= vals[m]!=0
    # choice of the order in Section 9, checked at 50 digits
    mp.mp.dps=50
    for Cp in (3,1000,10**9):
        for B in (10,1000,10**6):
            for l in (mp.log(Cp)*mp.mpf('1.01'),mp.log(Cp)+1,mp.mpf(10)**4):
                x=B*l/(l-mp.log(Cp)); mm=mp.ceil(x); ok&= mm*(mp.log(Cp)-l)<=-B*l*(1-mp.mpf(10)**-40)
    c2=Q(21,25); ok&= c2+Q(2,5)**2==1                    # daily displacement has length eps
    return ok,neg

# ---- tests on the real cone in three dimensions
def cone_base(n):
    """sigma = box^n (1-|t|^2)^(4n) on the unit ball. Exact polynomial in (r^2,t3^2), r^2=t1^2+t2^2. It annihilates
    ker box^n by parts. Returns log of its L1 norm from two quadratures (100 and 150 nodes per variable)."""
    N=4*n; p={(i,j):(-1)**(i+j)*math.factorial(N)//(math.factorial(i)*math.factorial(j)*math.factorial(N-i-j)) for i in range(N+1) for j in range(N+1-i)}
    for _ in range(n):
        q={}
        for (i,j),v in p.items():
            if j: q[(i,j-1)]=q.get((i,j-1),0)+v*2*j*(2*j-1)
            if i: q[(i-1,j)]=q.get((i-1,j),0)-v*4*i*i
        p=q
    mp.mp.dps=60; D=max(i+j for i,j in p); out=[]
    rows=[[mp.mpf(p.get((i,j),0)) for j in range(D-i,-1,-1)] for i in range(D,-1,-1)]
    for K in (100,150):
        x,w=np.polynomial.legendre.leggauss(K); tot=mp.mpf(0)
        for a,wa in zip(x,w):
            t3=(mp.mpf(a)+1)/2; pol=[mp.polyval(r,t3*t3) for r in rows]
            for b,wb in zip(x,w): tot+=abs(mp.polyval(pol,(1-t3*t3)*(mp.mpf(b)+1)/2))*(1-t3*t3)*mp.pi*wa*wb/4
        out.append(float(mp.log(2*tot)))
    return out
def cone_logF(n,q,z):
    """log |transform of sigma at n(q,z)|, q=|horizontal part|, real frequency below the first Bessel zero."""
    N=4*n; x=n*np.sqrt(q*q+z*z); J=jv(N+1.5,x); assert (J>0).all() and (z*z>q*q).all()
    return n*np.log(n*n*(z*z-q*q))+1.5*math.log(math.pi)+gammaln(N+1)+(N+1.5)*np.log(2/x)+np.log(J)
def cone_transfer(arg):
    """The kernel c(s) of Proposition 10 for this sigma, kappa=1/2, frequency ball of radius r2 about tau0=(0,0,z0).
    Returns the edge exponent max over |zeta-tau0|=r2 of -r2^2/(4 kappa)-(1/n)log|F|, and for each k the log of
    max|c(s)| over 40 sample points in 0.6<=|s|<=2 and log|c(0)|."""
    n,r2,z0,ks=arg; kap=.5; la,lb=cone_base(n); zz=np.linspace(1,4,3001)
    if z0 is None: z0=float(zz[(cone_logF(n,0*zz,zz)).argmax()])
    th=np.linspace(0,np.pi,721); edge=float((-r2*r2/(4*kap)-(cone_logF(n,r2*np.sin(th),z0+r2*np.cos(th))-lb)/n).max()); out=[]
    for k in ks:
        M=k*n; x,w=np.polynomial.legendre.leggauss(int(2.5*M*r2)+80)
        A,B=np.meshgrid((x+1)/2*r2,(x+1)/2*np.pi,indexing='ij'); W=np.outer(w,w)*r2*np.pi/4*A*A*np.sin(B)*2*np.pi
        q=A*np.sin(B); y=A*np.cos(B); lH=1.5*math.log(math.pi/(kap*M))-M*A*A/(4*kap)-k*(cone_logF(n,q,z0+y)-lb)
        m=lH.max(); H=np.exp(lH-m)*W; c=lambda s,ph: abs((H*np.exp(1j*M*y*s*np.cos(ph))*j0(M*q*s*np.sin(ph))).sum())
        g=m+3*math.log(M/2/math.pi)
        out.append((math.log(max(c(s,ph) for s in np.linspace(.6,2,8) for ph in np.linspace(0,np.pi/2,5)))+g,math.log(c(0,0))+g))
    return edge,out,abs(la-lb)
CONE=[(8,1.0,None,(2,4,8)),(12,.9,None,(2,4,8)),(16,.8,None,(2,4,8)),(16,1.0,None,(4,6,10)),(8,.5,1.6,(2,4))]
def check_cone(res):
    """Three good cases must decay. Two controls must grow: a frequency ball with positive edge exponent (|F| is too
    small at its edge) and a frequency that is almost absent from sigma."""
    ok=all(q<.02 for _,_,q in res); rates=[]
    for (n,_,_,ks),(edge,out,_) in zip(CONE[:3],res[:3]):
        v=[a for a,_ in out]; rate=(v[0]-v[-1])/(n*(ks[-1]-ks[0])); rates.append(rate)
        ok&= edge<0 and v[0]>v[1]>v[2] and rate>.05 and v[2]<-5 and all(b>0 for _,b in out)
    neg=res[3][0]>0 and res[3][1][0][0]<res[3][1][1][0]<res[3][1][2][0] and res[4][0]>0 and res[4][1][0][0]<res[4][1][1][0]
    return bool(ok),bool(neg),["%.3f"%r for r in rates]

def cheb(n):
    a,b=[1],[0,1]
    for _ in range(n-1):
        c=[0]+[2*x for x in b]
        for i,x in enumerate(a): c[i]-=x
        a,b=b,c
    return b
def check_runge():
    """Lemma 8 on the real cone, n=2. p=t3*(average over a of (T_48+T_12)(omega.t/sqrt2)/2) is in ker box^2, degree 49, |p|<=1 on
    the unit ball. It is convolved twice with the normalized (1-|s|^2/h^2)_+^8, h=1/4, exactly by the Laplacian series.
    Then it is fitted on 180 points of the ball of radius 1/2 by axially symmetric elements of ker box^2 of degree <=12."""
    mp.mp.dps=50; h=mp.mpf('0.25'); N=8; deg=48
    A=lambda k: {(i,k-2*i):mp.mpf(math.comb(k,2*i)*math.comb(2*i,i))/4**i for i in range(k//2+1)}   # average of (omega.t)^k
    def lapl(p,sg=1):
        q={}
        for (i,j),v in p.items():
            if j>1: q[(i,j-2)]=q.get((i,j-2),0)+v*j*(j-1)
            if i: q[(i-1,j)]=q.get((i-1,j),0)+sg*v*4*i*i
        return q
    def smooth(p):
        out=dict(p); i=0; q=p
        while q:
            i+=1; q=lapl(q); m=h**(2*i)*mp.beta(i+mp.mpf(3)/2,N+1)/mp.beta(mp.mpf(3)/2,N+1)/mp.factorial(2*i+1)
            for e,v in q.items(): out[e]=out.get(e,0)+m*v
        return out
    val=lambda p,x: mp.fsum(v*x[0]**i*x[1]**j for (i,j),v in p.items())
    c=cheb(deg); c12=cheb(12)+[0]*(deg-12); p={}
    for k in range(deg+1):
        co=mp.mpf(c[k]+c12[k])/2/mp.sqrt(2)**k
        if co:
            for (i,j),v in A(k).items(): p[(i,j+1)]=p.get((i,j+1),0)+co*v
    top=max(abs(v) for v in p.values()); ok=all(abs(v)<top*mp.mpf(10)**-40 for v in lapl(lapl(p,-1),-1).values())
    pts=[]
    for a in range(15):
        for b in range(12):
            ra=mp.sin(mp.pi/2*(a+1)/15)/2; th=mp.pi*(b+mp.mpf(1)/2)/12; pts.append(((ra*mp.sin(th))**2,ra*mp.cos(th)))
    Qs=[]
    for D in range(13):
        for B in ([A(D)] if D==0 else [A(D),{(i,j+1):v for (i,j),v in A(D-1).items()}]):
            v=[val(B,x) for x in pts]
            for _ in range(2):
                for q in Qs:
                    d_=mp.fdot(q,v); v=[x-d_*y for x,y in zip(v,q)]
            nn=mp.sqrt(mp.fdot(v,v))
            if nn>mp.mpf(10)**-35: Qs.append([x/nn for x in v])
    def err(f):
        r=[val(f,x) for x in pts]
        for q in Qs:
            d_=mp.fdot(q,r); r=[x-d_*y for x,y in zip(r,q)]
        return max(map(abs,r))
    a,b=err(smooth(smooth(p))),err(p); return bool(ok and a<mp.mpf('1e-4')),bool(b>mp.mpf('0.05')),[mp.nstr(a,2),mp.nstr(b,2)]

def check_pairs():
    """Lemma 14: G=box^m prod(1-t_i^2)^(4m) on [-1,1]^3. Ratio of the L1 norms of the partial derivatives and of G, divided by m.
    Control: the same ratio for cos(m^2 x_3)(1-x_3^2)^(4m), which is not of this type, is not bounded."""
    x,w=np.polynomial.legendre.leggauss(120); P=np.polynomial.polynomial; W=w[:,None,None]*w[None,:,None]*w[None,None,:]; rat=[]; ctl=[]
    for m in (1,2,4,8):
        # exact integer coefficients of the derivatives, evaluated in 60 digits and scaled by (4m)^-order
        co=[0]*(8*m+1)
        for i in range(4*m+1): co[2*i]=(-1)**i*math.comb(4*m,i)
        mp.mp.dps=60; tab=[]; c=co
        for o in range(2*m+2):
            tab.append(np.array([float(mp.polyval([mp.mpf(v) for v in c[::-1]],mp.mpf(float(a)))/mp.mpf(4*m)**o) for a in x])); c=[i*c[i] for i in range(1,len(c))]
        def total(e):
            G=0
            for i in range(m+1):
                for j in range(m+1-i):
                    k=m-i-j; f=(-1)**(i+j)*math.factorial(m)/(math.factorial(i)*math.factorial(j)*math.factorial(k))
                    G=G+f*np.einsum('i,j,k->ijk',tab[2*i+e[0]],tab[2*j+e[1]],tab[2*k+e[2]])
            return float((abs(G)*W).sum())
        g=total((0,0,0)); rat.append(max(total(e) for e in ((1,0,0),(0,0,1)))*4*m/g/m)
        f=np.cos(m*m*x)*(1-x*x)**(4*m); df=-m*m*np.sin(m*m*x)*(1-x*x)**(4*m)-8*m*x*np.cos(m*m*x)*(1-x*x)**(4*m-1)
        ctl.append(float((abs(df)*w).sum()/(abs(f)*w).sum()/m))
    return max(rat)<8,ctl[-1]>1.5*ctl[-2],["%.2f"%r for r in rat]

def main():
    allok=True
    def line(k,res,txt):
        nonlocal allok
        good=bool(res[0]) and bool(res[1]); allok&=good
        print(f"CLAIM {k}: {'PASS' if good else 'FAIL'} ({txt}. Negative control {'failed as it must' if res[1] else 'DID NOT FAIL'})",flush=True)
    # the checks are independent. Each starts from the same seed, so the output is deterministic.
    fs=[check_transfer,check_kernels,check_runge,check_algebra,check_data,check_division,check_maps,check_pairs]; jobs=[(f,()) for f in fs]+[(cone_transfer,(a,)) for a in CONE]
    try:
        with ProcessPoolExecutor(6,mp_context=multiprocessing.get_context("fork")) as ex: res=[x.result() for x in [ex.submit(f,*a) for f,a in jobs]]
    except (OSError,ValueError): res=[f(*a) for f,a in jobs]
    tr,ke,ru,al,da,dv,ma,pa=res[:8]; co=check_cone(res[8:])
    line(2,al,"exact: span and kernel dimensions agree in 6 cases, order rules on 9 random elements")
    line(3,ma,"exact: 6000 random rational points satisfy the map identities and inequalities, covariance on 5 polynomials")
    line(4,(ke[0] and ru[0],ke[1] and ru[1]),"numerical, 50 digits: kernel, localizer and circle bounds. Test on the cone, order 2, one function of degree 49: fit of degree 12 has error "+ru[2][0]+" on the sample points after smoothing and "+ru[2][1]+" without. The lemmas are proved in proof.md")
    line(5,(tr[0] and co[0],tr[1] and co[1]),"numerical: sampled off-center kernel decays on the cone in three dimensions at mean rates "+", ".join(co[2])+" per unit of M for n=8, 12, 16, and in a one-dimensional model at rates "+", ".join(tr[2])+". The proposition is proved in proof.md")
    comb=(dv[0] and da[0] and pa[0],dv[1] and da[1] and pa[1])
    line(6,comb,"exact: remainder identity in 5 cases, hidden family has vanishing boost derivatives below order m for m=1,2, order choice. Numerical: gradient ratio of Lemma 14 divided by m is "+", ".join(pa[2])+" for m=1, 2, 4, 8")
    print(f"CLAIM 1: {'PASS' if allok else 'FAIL'} (this line only says that all finite checks above passed. Existence of the limit rests on the written proof)")
    return 0 if allok else 1
if __name__=="__main__": sys.exit(main())
