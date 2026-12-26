"""Exact power series in eps with trigonometric polynomial coefficients over Q(sqrt3, i)."""
import sys, time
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
if __name__=="__main__":
    m=int(sys.argv[1]); N=int(sys.argv[2]); t=time.time()
    h=formal(m,N); L,_,_=Lam(h)
    print("L",[{k:fnum(v) for k,v in c.items()} for c in L.c])
    for k,c in enumerate(h.c): print("h",k,{j:(v,round(fnum(v).real,6)) for j,v in sorted(c.items()) if j>=0})
    _,_,_,_,gm=gamma_series(h); chi,om=conj(gm)
    print("omega",om[:S.N+1],[fnum(o).real for o in om])
    for k,c in enumerate(chi.c): print("chi",k,{j:(v,fnum(v)) for j,v in sorted(c.items()) if j>0} if k<3 else len(c), "odd",all(fadd(v,c.get(-j,Z))[:4]==(0,0,0,0) for j,v in c.items()))
    print("time",time.time()-t)
