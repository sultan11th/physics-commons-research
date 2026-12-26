"""verify.py : checks for "Constant width and a circle of 3-periodic billiard orbits do not force a disk".
Run: python3 -I verify.py     (standard library only)
Part A uses exact arithmetic in Q(sqrt3, i). Part B uses 60 digit decimal arithmetic.
The existence theorem (Theorem 1 of proof.md) is proved on paper and is NOT verified by this program.
Prints CLAIM n: PASS or FAIL for the six numbered claims of README.md. Exit code 0 only if all pass."""
import sys, time, random, json, os
from fractions import Fraction as Fr
from math import gcd
# field element: (a,b,c,d,n) = (a + b r + i (c + d r))/n , r = sqrt 3, integers, n>0
def norm(a,b,c,d,n):
    g=gcd(gcd(gcd(a,b),gcd(c,d)),n)
    return (a//g,b//g,c//g,d//g,n//g) if g>1 else (a,b,c,d,n)
Z=(0,0,0,0,1); ONE=(1,0,0,0,1)
def fadd(x,y):
    n,m=x[4],y[4]
    if n==m: return norm(x[0]+y[0],x[1]+y[1],x[2]+y[2],x[3]+y[3],n)
    return norm(x[0]*m+y[0]*n,x[1]*m+y[1]*n,x[2]*m+y[2]*n,x[3]*m+y[3]*n,n*m)
def fmul(x,y):
    a,b,c,d,n=x; e,f,g,h,m=y
    return norm(a*e+3*b*f-c*g-3*d*h, a*f+b*e-c*h-d*g, a*g+3*b*h+c*e+3*d*f, a*h+b*g+c*f+d*e, n*m)
def finv(x):
    a,b,c,d,n=x
    # 1/(u+iv) = (u-iv)/(u^2+v^2), u=a+br, v=c+dr
    p=a*a+3*b*b+c*c+3*d*d; q=2*(a*b+c*d); N=p*p-3*q*q
    y=fmul((a,b,-c,-d,1),(p,-q,0,0,1))
    s=1 if N>0 else -1
    return norm(s*y[0]*n,s*y[1]*n,s*y[2]*n,s*y[3]*n,y[4]*abs(N))
def fnum(x): return complex(x[0]+x[1]*3**.5, x[2]+x[3]*3**.5)/x[4]
def fr(p,q=1):
    p=Fr(p,q); return (p.numerator,0,0,0,p.denominator)
R3=(0,1,0,0,1)
def root12(k):   # exp(i pi k/6)
    c={0:(2,0),1:(0,1),2:(1,0),3:(0,0),4:(-1,0),5:(0,-1),6:(-2,0),7:(0,-1),8:(-1,0),9:(0,0),10:(1,0),11:(0,1)}
    a=c[k%12]; b=c[(k-3)%12]
    return norm(a[0],a[1],b[0],b[1],2)
# trig polynomials: dict mode -> element
def tadd(p,q):
    r=dict(p)
    for k,v in q.items():
        s=fadd(r[k],v) if k in r else v
        if s[:4]==(0,0,0,0): r.pop(k,None)
        else: r[k]=s
    return r
def tscal(p,c): return {k:fmul(v,c) for k,v in p.items()} if c[:4]!=(0,0,0,0) else {}
def tmul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            s=fmul(v,w); m=k+l
            r[m]=fadd(r[m],s) if m in r else s
    return {k:v for k,v in r.items() if v[:4]!=(0,0,0,0)}
def tshift(p,j): return {k:fmul(v,root12(k*j)) for k,v in p.items()}     # f(t + pi j/6)
def tder(p): return {k:fmul(v,(0,0,k,0,1)) for k,v in p.items() if k}
class S:
    """truncated series; N = highest order kept"""
    N=4
    def __init__(s,c=None): s.c=(c or [])+[{} for _ in range(S.N+1-len(c or []))]
    def __add__(s,o): return S([tadd(a,b) for a,b in zip(s.c,o.c)])
    def __sub__(s,o): return s+o.scal(fr(-1))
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
    """f(t + pi j/6 + d(t)), d = O(eps)"""
    assert not d.c[0]
    f=f.shift(j); r=f; pw=const(ONE)
    for n in range(1,S.N+1):
        f=f.der(); pw=(pw*d).scal(fr(1,n)); r=r+f*pw
    return r
def sincos(a12,d):
    """sin and cos of (pi a12/6 + d)"""
    s=S(); c=const(ONE); pw=const(ONE); s=S()
    for n in range(1,S.N+1):
        pw=(pw*d).scal(fr(1,n))
        sg=fr([1,1,-1,-1][n%4])
        if n%2: s=s+pw.scal(sg)
        else: c=c+pw.scal(sg)
    e=root12(a12); co=(e[0],e[1],0,0,e[4]); si=(e[2],e[3],0,0,e[4])
    return s.scal(co)+c.scal(si), c.scal(co)-s.scal(si)
H12=fr(1,2)
def solve_x(h,dh):
    x=S()
    cst=fmul(fr(4,3),finv(R3))
    for _ in range(S.N):
        x1=x.shift(4); x2=x.shift(8)
        # quantities with index 0: q0=theta+pi/3+(x0+x1)/2, d0=pi/3+(x1-x0)/2
        y=(x+x1).scal(H12); d=(x1-x).scal(H12)
        s,c=sincos(2,d); hq=compose(h,y,2); hd=compose(dh,y,2)
        S2=hd*s+hq*c; S1=hd*s-hq*c
        G0=S2.shift(8)+S1                      # S2(phi_{-1},phi_0)+S1(phi_0,phi_1)
        P=G0-(G0+G0.shift(4)+G0.shift(8)).scal(fr(1,3))
        x=x+P.scal(cst)
    return x
def Lam(h):
    dh=h.der(); x=solve_x(h,dh); x1=x.shift(4)
    y=(x+x1).scal(H12); d=(x1-x).scal(H12)
    s,c=sincos(2,d); T=(compose(h,y,2)*s).scal(fr(2))
    return T+T.shift(4)+T.shift(8), y, s.scal(fr(2))
def formal(m,N):
    """m signed, m = 1 mod 6. Returns h (series) with Lambda constant through order N+1 (N odd)."""
    S.N=N+1
    h=S([{0:ONE},{m:H12,-m:H12}])
    for k in range(3,N+1,2):
        L,_,_=Lam(h)
        ak=tscal({j:fmul(v,root12(-2*j)) for j,v in L.c[k].items() if j},fmul(fr(-1,3),finv(R3)))
        assert all(j%6==3 for j in ak)
        h.c[k]=tadd(h.c[k],ak)
        L,_,_=Lam(h); assert all(j==0 for j in L.c[k])
        # f(q0): order k+1 rest. v1' = i(m-1)e^{i(m-1)q}. need (sqrt3/2) Re(conj(v1') w') = -f
        f={j:fmul(v,root12(-2*j)) for j,v in L.c[k+1].items() if j}
        assert all(j%6==0 for j in f)
        wp=tmul({m-1:(0,0,m-1,0,1)}, tscal(f,fmul(fr(-2,(m-1)**2),finv(R3))))
        assert 0 not in wp
        w={j:fmul(v,finv((0,0,j,0,1))) for j,v in wp.items()}
        u={}
        for j,v in w.items():
            v=fmul(v,H12); u=tadd(u,{j+1:v}); u=tadd(u,{-j-1:(v[0],v[1],-v[2],-v[3],v[4])})
        h.c[k]=tadd(h.c[k],u)
    return h
def gamma_series(h):
    """gamma(q) = q + 5pi/3 + gm(q)"""
    L,psi,c=Lam(h)
    inv=S()                                    # Psi^{-1}(q) = q - pi/3 + inv(q)
    for _ in range(S.N): inv=compose(psi,inv,-2).scal(fr(-1))
    return L,psi,c,inv,inv+compose(psi,inv,2)
def residual(gm,chi,om):
    dl=S([{0:o} if o[:4]!=(0,0,0,0) else {} for o in om])
    return chi+compose(gm,chi,3)-compose(chi,dl,10)-dl
def conj(gm,a2=None):
    """formal H = t + pi/2 + chi and omega = 5pi/3 + sum om_k eps^k with gamma o H = H o R_omega"""
    chi=S(); om=[Z]*(S.N+1)
    for n in range(1,S.N+1):
        r=residual(gm,chi,om); assert all(not r.c[j] for j in range(n)); r=r.c[n]
        om[n]=r.get(0,Z)
        res={k:v for k,v in r.items() if k and k%6==0}
        phi=S(); phi.c[n]={k:fmul(fmul(v,fr(-1)),finv(fadd(ONE,fmul(fr(-1),root12(10*k))))) for k,v in r.items() if k%6}
        if n<=2: assert not res
        elif res: phi.c[n-2]={k:fmul(v,finv(fmul(om[2],(0,0,k,0,1)))) for k,v in res.items()}
        chi=phi+compose(chi,phi)               # H := H o (id + phi)
    r=residual(gm,chi,om)
    assert all(not c for c in r.c)
    return chi,om

# ----------------------------------------------------------------------------------------------
# Part B: 60 digit decimal arithmetic
from decimal import Decimal as D, getcontext, Context, ROUND_CEILING, ROUND_FLOOR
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
def lowb(x): return format(Context(prec=2,rounding=ROUND_FLOOR).create_decimal(abs(x)),"e")       # printed lower bound
class Table:
    """support function h(q) = sum a_k cos(kq), a: dict k -> Decimal"""
    def __init__(s,a):
        s.a=a; s.K=max(a); s.g=0
        for k in a: s.g=gcd(s.g,k)
    def jet(s,q):
        sn,cs=sc(s.g*q); S0,C0=D(0),D(1); h=h1=h2=D(0)
        for k in range(0,s.K+1,s.g):
            v=s.a.get(k)
            if v: h+=v*C0; h1-=k*v*S0; h2-=k*k*v*C0
            S0,C0=S0*cs+C0*sn,C0*cs-S0*sn
        return h,h1,h2
def crit(T,th):
    """critical x of the perimeter with angle sum fixed. returns angles f0,f1,f2,f3"""
    x=[D(0)]*3; w=D(4)/(3*D(3).sqrt())
    for _ in range(200):
        f=[th+2*PI*i/3+x[i] for i in range(3)]; f.append(f[0]+2*PI); S1=[];S2=[]
        for i in range(3):
            h,h1,_=T.jet((f[i]+f[i+1])/2); s,c=sc((f[i+1]-f[i])/2); S1.append(h1*s-h*c); S2.append(h1*s+h*c)
        G=[S2[i-1]+S1[i] for i in range(3)]; g=sum(G)/3; dx=[w*(a-g) for a in G]; x=[a+b for a,b in zip(x,dx)]
        if max(map(abs,dx))<D(10)**-55: break
    else: raise RuntimeError("no convergence")
    f=[th+2*PI*i/3+x[i] for i in range(3)]; f.append(f[0]+2*PI); return f
def Lambda(T,th):
    f=crit(T,th); return sum(2*T.jet((f[i]+f[i+1])/2)[0]*sc((f[i+1]-f[i])/2)[0] for i in range(3))
def Psi(T,th):
    f=crit(T,th); return (f[0]+f[1])/2, 2*sc((f[1]-f[0])/2)[0]
def Psi_inv(T,q):
    t=q-PI/3
    for _ in range(200):
        r=q-Psi(T,t)[0]; t+=r
        if abs(r)<D(10)**-53: return t
    raise RuntimeError("no convergence")
def ray_trace(T,q0):
    """Billiard flow in the plane, written from the reflection law only. Finds the direction at the point with normal angle q0
    whose third collision is the starting point, and returns the direction defect after three collisions."""
    def pt(q):
        h,h1,h2=T.jet(q); s,c=sc(q); return (h*c-h1*s, h*s+h1*c),(-(h+h2)*s,(h+h2)*c),(c,s)
    def bounce(q,v,guess):
        P=pt(q)[0]; r=guess
        for _ in range(60):
            Q,dQ,_=pt(r); F=(Q[0]-P[0])*v[1]-(Q[1]-P[1])*v[0]; dF=dQ[0]*v[1]-dQ[1]*v[0]; r-=F/dF
            if abs(F/dF)<D(10)**-52: break
        n=pt(r)[2]; a=v[0]*n[0]+v[1]*n[1]; return r,(v[0]-2*a*n[0],v[1]-2*a*n[1])
    def run(ang):
        s,c=sc(ang); v=(c,s); q=q0
        for i in range(3): q,v=bounce(q,v,q0+2*PI*(i+1)/3)
        return q-q0-2*PI, v[0]*s-v[1]*c
    a,b=q0+PI/2+PI/3,q0+PI/2+PI/3+D("0.001"); fa,fb=run(a)[0],run(b)[0]
    for _ in range(60):
        if fb==fa or abs(fb)<D(10)**-48: break
        a,b,fa=b,b-fb*(b-a)/(fb-fa),fb; fb=run(b)[0]
    miss,defect=run(b); return abs(miss),abs(defect)
def table_from_series(h,eps):
    a={}
    for k,c in enumerate(h.c):
        for j,v in c.items():
            if j>=0: a[j]=a.get(j,D(0))+(1 if j==0 else 2)*(D(v[0])+D(v[1])*D(3).sqrt())/D(v[4])*D(eps)**k
    return Table(a)
zero=lambda e: e[:4]==(0,0,0,0)
def is_const(p): return all(k==0 for k in p)
results=[]
def report(n,ok,text): results.append(ok); print("CLAIM %d: %s  %s"%(n,"PASS" if ok else "FAIL",text),flush=True)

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
    t0=time.time(); rnd=random.Random(8380)
    # ---- series for all claims -------------------------------------------------------------
    data={}
    for m,N in ((-5,9),(7,5),(-11,3),(13,3)):
        h=formal(m,N); L,psi,cc,inv,gm=gamma_series(h); chi,om=conj(gm); data[m]=(h,L,gm,chi,om,N)
    # ---- Claim 1: approximate tables (illustration, does not prove Theorem 1)
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"table_n5_eps0.01.json")))
    num={int(k):D(v) for k,v in J["a"].items()}
    ok=True; ths=[D(rnd.randint(1,4188))/10000 for _ in range(6)]
    def spread(T): v=[Lambda(T,t) for t in ths]; return max(v)-min(v)
    for name,T,q0s,tol in (("order 9 series, eps=0.001",table_from_series(data[-5][0],"0.001"),(1,8,15,22),D(10)**-19),
                           ("table_n5_eps0.01.json",Table(num),(3,17),D(10)**-26)):
        wid=T.a[0]==1 and all(k==0 or k%2 for k in T.a); conv=1-sum(abs(k*k-1)*abs(v) for k,v in T.a.items() if k)
        r=[ray_trace(T,D(q)/10) for q in q0s]; sp=spread(T); miss=max(x[0] for x in r); dd=max(x[1] for x in r)
        print("  %s: %d modes, odd modes only: %s, radius of curvature >= %s"%(name,len(T.a)-1,wid,conv.quantize(D("0.0001"),rounding=ROUND_FLOOR)))
        print("    spread of Lambda %s (6 random phases), position miss %s, direction defect after 3 bounces %s"%(upb(sp),upb(miss),upb(dd)))
        ok&=wid and conv>0 and miss<D(10)**-40 and dd<tol and sp<tol
    b1=ray_trace(Table({0:D(1),5:D("0.001")}),D(1)/10)[1]; pert=dict(num); pert[15]+=D(10)**-20; b2=spread(Table(pert))
    print("  controls: 1+0.001 cos5q has direction defect >= %s. Changing one coefficient of the file by 1e-20 gives spread >= %s"%(lowb(b1),lowb(b2)))
    report(1,ok and b1>D(10)**-10 and b2>D(10)**-22,
        "ILLUSTRATION ONLY: two approximate tables of exact constant width close after three bounces up to 1e-19 and 1e-26. Theorem 1 is not tested here")
    # ---- Claim 2: linearisation and weighted cohomological identity at a table that is NOT a solution
    T=Table({0:D(1),3:D("0.004"),5:D("0.01"),7:D("-0.003"),9:D("0.001")}); worst=D(0); ctrl=D(0); sym=D(0); env=D(0)
    pc=[(k,D(rnd.randint(-99,99))/100,D(rnd.randint(-99,99))/100) for k in range(1,5)]
    def p(q):
        s=D(1)/3
        for k,a,b in pc: sn,cs=sc(k*q); s+=a*cs+b*sn
        return s
    def ch(q): return Psi(T,Psi_inv(T,q))[1]
    def rho(q): return ch(q+PI)/ch(q)
    for i in range(3):
        th=D(rnd.randint(0,6283))/1000; lhs=D(0); rhs=D(0); nov=D(0)
        for j in range(3):
            q,c=Psi(T,th+2*PI*j/3); g=Psi(T,th+2*PI*(j+1)/3)[0]; gam=g+PI
            lhs+=c*(p(q)/c-p(q+PI)/ch(q+PI)); rhs+=p(q)-rho(gam)*p(gam); nov+=p(q)-p(gam)
        worst=max(worst,abs(lhs-rhs)); ctrl=max(ctrl,abs(lhs-nov))
        q=D(rnd.randint(0,6283))/1000; sym=max(sym,abs(rho(PI-q)*rho(q)-1))
        # envelope formula against a finite difference of Lambda in the direction cos 11q
        s=D(10)**-18; up=Table({**T.a,11:s}); dn=Table({**T.a,11:-s})
        fd=(Lambda(up,th)-Lambda(dn,th))/(2*s); ex=D(0)
        for j in range(3): q,c=Psi(T,th+2*PI*j/3); ex+=c*sc(11*q)[1]
        env=max(env,abs(fd-ex))
    print("  identity error %s, envelope formula error %s, rho(pi-q)rho(q)-1: %s, control without weight >= %s"%(upb(worst),upb(env),upb(sym),lowb(ctrl)))
    report(2,worst<D(10)**-45 and env<D(10)**-30 and sym<D(10)**-45 and ctrl>D(10)**-4,
        "D Lambda_h of the constructed direction equals the weighted sum along gamma, weight has odd logarithm")
    # ---- Claim 3: formal solution
    ok=True
    for m,(h,L,gm,chi,om,N) in data.items():
        S.N=N+1
        ok&=all(is_const(c) for c in L.c) and all(not c for c in h.c[2::2]) and h.c[1]=={m:H12,-m:H12}
        ok&=all(j%m==0 and j%2 for c in h.c[1:] for j in c) and all(c.get(-j)==v and v[1]==v[2]==v[3]==0 for c in h.c for j,v in c.items())
        ok&=L.c[2]=={0:(0,(m-1)**2,0,0,4)} or zero(fadd(L.c[2][0],norm(0,-(m-1)**2,0,0,4)))
        print("  m=%d: Lambda constant through order %d, h_3 ="%(m,N+1),{j:str(Fr(2*v[0],v[4])) for j,v in h.c[3].items() if j>0})
    S.N=4; L0,_,_=Lam(S([{0:ONE},{5:H12,-5:H12}])); c1=not is_const(L0.c[3]) or not is_const(L0.c[4])
    L1,_,_=Lam(S([{0:ONE},{5:H12,-5:H12,7:H12,-7:H12}])); c2=not is_const(L1.c[2])
    print("  controls: cos5q alone fails by order 4:",c1,". cos5q+cos7q fails at order 2:",c2)
    report(3,ok and c1 and c2,"formal solution, exact arithmetic, orders 10, 6, 4, 4 for m = -5, 7, -11, 13")
    # ---- Claim 4: twist
    ok=True
    for m,(h,L,gm,chi,om,N) in data.items():
        S.N=N+1
        a2=norm(0,m*(m-1)**2,0,0,9); ok&=om[1]==Z and zero(fadd(om[2],fmul(a2,fr(-1)))) and all(not c for c in residual(gm,chi,om).c)
        ok&=all(fadd(v,c.get(-j,Z))[:4]==(0,0,0,0) for c in chi.c for j,v in c.items())
        print("  m=%d: omega = 5pi/3 + sqrt3*("%m+" + ".join("%s eps^%d"%(Fr(o[1],o[4]),k) for k,o in enumerate(om) if o!=Z)+")")
    S.N=4; h,L,gm,chi,om,N=data[7]; gm=S(gm.c[:5]); chi=S(chi.c[:5]); w=list(om[:5]); w[2]=norm(0,29,0,0,1)
    c1=any(residual(gm,chi,w).c)
    print("  control: wrong twist 29 sqrt3 for m=7 leaves a residual:",c1)
    report(4,ok and c1,"gamma conjugate to the rotation by 5pi/3 + (sqrt3 m (m-1)^2/9) eps^2 + ..., exact arithmetic")
    # ---- Claim 5: the two published arguments
    f={1:ONE}; conv={}                                    # Lemma 11: sum f_k conj f_{k-n}
    for k,v in f.items():
        for l,u in f.items(): conv[k-l]=fadd(conv.get(k-l,Z),fmul(v,(u[0],u[1],-u[2],-u[3],u[4])))
    lem=is_const(conv) and not is_const(f)
    mh=fr(-1,2); S.N=2                                   # n = cos5t - cos t satisfies n(0)=n'(0)=0, mean 0, even
    L5,_,_=Lam(S([{0:ONE},{5:H12,-5:H12,1:mh,-1:mh}])); z31=is_const(L5.c[1]) and is_const(L5.c[2])
    co=True                                              # coefficient of e^{i(k+l)q}: -(sqrt3/2)... (k-1)(l+1) u_k u_l * sqrt3
    for k in (-11,-5,1,7,13):
        for l in (-13,-7,-1,5,11):
            if k+l==0: continue
            u={}
            for j in (k,-k,l,-l): u[j]=fr(1)
            L2=tshift(Lam(S([{0:ONE},u]))[0].c[2],-2)
            pred={}
            for a in u:
                for b in u:
                    if a%6==1 and b%6==5: pred=tadd(pred,{a+b:norm(0,-(a-1)*(b+1),0,0,1)})
            co&=not tadd(L2,tscal(pred,fr(-1)))
    print("  f=e^{iz} violates the lemma:",lem,". n=cos5t-cos t passes the second order condition:",z31,". coefficient -sqrt3 (k-1)(l+1):",co)
    report(5,lem and z31 and co,"second order obstruction is |v'| = const, so it does not force a disk")
    # ---- Claim 6
    good,txt=ledger(22); bad,_=ledger(21)
    print("  "+txt); print("  control: exponent 21 is accepted:",bad)
    report(6,good and not bad,"bookkeeping of the Newton step: exponents 22 and 14, final level 26, width kept 0.74. Arithmetic of the estimates only")
    print("Theorem 1 (existence) rests on the written proof in proof.md. No line above verifies it.")
    print("time %.1f s"%(time.time()-t0)); sys.exit(0 if len(results)==6 and all(results) else 1)
if __name__=="__main__": main()
