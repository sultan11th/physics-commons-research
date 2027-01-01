#!/usr/bin/env python3
"""Checks for the gravity-wave existence theorem of proof.md. Run: python3 -I verify.py
What is rigorous here: CLAIM 2 (interval arithmetic plus the short argument in section 12 of proof.md).
CLAIMS 1, 3, 4, 5 are floating-point tests of statements that are proved in proof.md."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')
import sys, time, math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
import numpy as np
from mpmath import iv, mp, mpf
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import gmres, LinearOperator

# ================= numerical solver (floating point) =================
def cheb(n, d):
    """Chebyshev nodes on [-d,0] (first node s=0) and differentiation matrix."""
    j = np.arange(n+1); x = np.cos(np.pi*j/n)
    c = np.ones(n+1); c[0] = c[-1] = 2; c *= (-1.0)**j
    X = np.tile(x, (n+1, 1)).T; dX = X-X.T
    D = np.outer(c, 1/c)/(dX+np.eye(n+1)); D -= np.diag(D.sum(1))
    return (x-1)*d/2, D*2/d

class Wave:
    """k=(m0,n0) shifts all modes: functions are e_k times a trigonometric polynomial."""
    def __init__(s, g, d, k1, N=24, Ns=20, K=8, shift=(0, 0), depth=None):
        s.g, s.d, s.k1, s.N, s.Ns, s.K, s.shift = g, d, k1, N, Ns, K, shift
        L = d if depth is None else min(d, depth)
        s.s, s.Ds = cheb(Ns, L)
        fr = np.fft.fftfreq(N, 1.0/N)
        s.M, s.Nn = np.meshgrid(fr, fr, indexing='ij')
        s.keep = (abs(s.M) <= K) & (abs(s.Nn) <= K)
        t = 2*np.pi*np.arange(N)/N
        s.X, s.Y = np.meshgrid(t, t, indexing='ij')
        s.cache = {}
    def ft(s, f): return np.fft.fft2(f, axes=(0, 1))/s.N**2
    def ift(s, F): return np.fft.ifft2(F, axes=(0, 1))*s.N**2
    def filt(s, f):
        r = s.ift(s.ft(f)*s.keep)
        return r if np.iscomplexobj(f) else r.real
    def der(s, f, ax, shifted=False):
        """d/dX or d/dY. shifted: f stands for e_k f."""
        q = (s.M+(s.shift[0] if shifted else 0)) if ax == 0 else (s.Nn+(s.shift[1] if shifted else 0))
        q = q*s.keep
        F = s.ft(f); q = q.reshape(q.shape+(1,)*(f.ndim-2))
        r = s.ift(1j*q*F)
        return r if (np.iscomplexobj(f) or shifted) else r.real
    def flat(s, mu):
        key = float(mu)
        if key not in s.cache:
            n = s.Ns+1
            kap2 = s.k1**2*(s.M+s.shift[0])**2+mu**2*(s.Nn+s.shift[1])**2
            A = np.broadcast_to(s.Ds@s.Ds, (s.N, s.N, n, n)).copy()
            i = np.arange(n); A[:, :, i, i] -= kap2[:, :, None]
            A[:, :, 0, :] = 0; A[:, :, 0, 0] = 1
            A[:, :, -1, :] = s.Ds[-1]
            if len(s.cache) > 6: s.cache.clear()
            s.cache[key] = np.linalg.inv(A)
        return s.cache[key]
    def metric(s, r, mu):
        """Coefficient matrix A of the slab map R and the inverse transposed Jacobian at s=0.
        r=(xt,yt,eta): x=(X+xt)/k1, y=(Y+yt)/mu, z=eta on the surface."""
        xt, yt, et = r; e = (1+s.s/s.d); d = s.d
        o = np.ones(len(e)); J = np.zeros((s.N, s.N, len(e), 3, 3))
        for a in (0, 1):
            J[..., 0, a] = ((a == 0)+s.der(xt, a)[:, :, None]*e**2)/s.k1
            J[..., 1, a] = ((a == 1)+s.der(yt, a)[:, :, None]*e**2)/mu
            J[..., 2, a] = s.der(et, a)[:, :, None]*e
        J[..., 0, 2] = xt[:, :, None]*2*e/d/s.k1
        J[..., 1, 2] = yt[:, :, None]*2*e/d/mu
        J[..., 2, 2] = o+et[:, :, None]/d
        Ji = np.linalg.inv(J); det = np.linalg.det(J)
        A = det[..., None, None]*(Ji@np.swapaxes(Ji, -1, -2))
        return A, np.swapaxes(Ji[:, :, 0], -1, -2), J[:, :, 0]
    def solve(s, r, mu, psi, tol=1e-13, maxit=200):
        """Harmonic extension of psi. Returns flux density N(r)psi and grad phi (Cartesian) at s=0."""
        key = (id(r[0]), id(r[1]), id(r[2]), mu)
        if getattr(s, 'mk', None) != key:      # r is kept alive in s.mr, so the ids stay valid
            s.mk, s.mr, s.mA = key, r, s.metric(r, mu)[:2]
        A, JiT = s.mA
        sh = s.shift != (0, 0)
        Inv = s.flat(mu); w0 = s.k1*mu
        cplx = sh or np.iscomplexobj(psi)
        def back(rhs):
            F = s.ft(rhs)*s.keep[:, :, None]
            f = s.ift(np.einsum('abij,abj->abi', Inv, F))
            return f if cplx else f.real
        rhs = np.zeros((s.N, s.N, s.Ns+1), dtype=complex if cplx else float); rhs[:, :, 0] = psi
        phi = back(rhs); first = None
        for it in range(maxit):
            G = np.stack([s.der(phi, 0, sh), s.der(phi, 1, sh), phi@s.Ds.T], -1)
            P = np.einsum('abcij,abcj->abci', A, G)
            res = s.der(P[..., 0], 0, sh)+s.der(P[..., 1], 1, sh)+P[..., 2]@s.Ds.T
            res[:, :, 0] = 0; res[:, :, -1] = P[:, :, -1, 2]
            dphi = back(-res*w0); phi = phi+dphi
            n = abs(dphi).max()/max(abs(phi).max(), 1e-300)
            if n < tol: break
        else:
            raise RuntimeError('no convergence %g' % n)
        G = np.stack([s.der(phi, 0, sh), s.der(phi, 1, sh), phi@s.Ds.T], -1)
        flux = np.einsum('abcj,abcj->abc', A[..., 2, :], G)[:, :, 0]
        s.phi = phi
        return s.filt(flux), np.einsum('abij,abj->abi', JiT, G[:, :, 0])
    # ---- rotational part v: gradient of sum a sin(mX)cos(nY) exp(-kap(z+z0)) + mean, in physical x,y
    def v(s, r, mu, vp):
        xt, yt, et = r; out = np.zeros((s.N, s.N, 3))
        for (m, n, a) in vp:
            if m == 0: out[..., 0] += a; continue
            k = np.hypot(s.k1*m, mu*n); X = s.X+xt; Y = s.Y+yt; E = a*np.exp(-k*(et+0.5))
            out[..., 0] += s.k1*m*np.cos(m*X)*np.cos(n*Y)*E
            out[..., 1] -= mu*n*np.sin(m*X)*np.sin(n*Y)*E
            out[..., 2] -= k*np.sin(m*X)*np.cos(n*Y)*E
        return out
    def fields(s, U, vp=()):
        """All surface quantities for U=(xt,yt,eta,psi,c,mu)."""
        xt, yt, et, psi, c, mu = U; r = (xt, yt, et); q = {}
        flux, gp = s.solve(r, mu, psi)
        _, _, J = s.metric(r, mu); rX, rY = J[..., 0], J[..., 1]
        v = s.v(r, mu, vp); e = v.copy(); e[..., 0] += c
        u = e+gp
        j = rX[..., 0]*rY[..., 1]-rX[..., 1]*rY[..., 0]
        VX = (u[..., 0]*rY[..., 1]-u[..., 1]*rY[..., 0])/j
        VY = (rX[..., 0]*u[..., 1]-rX[..., 1]*u[..., 0])/j
        b = u[..., 2]
        q['F1'] = flux+np.einsum('abi,abi->ab', e, np.cross(rX, rY))
        q['F2'] = 0.5*(u**2).sum(-1)-c*c/2+s.g*et
        a = s.g+VX*s.der(b, 0)+VY*s.der(b, 1)
        gXX = (rX**2).sum(-1); gXY = (rX*rY).sum(-1); gYY = (rY**2).sum(-1)
        q['G1'] = VY
        q['G2'] = np.log(j*VX**2/(a*np.sqrt(gXX))/s.nu0)
        q.update(u=u, gp=gp, j=j, VX=VX, VY=VY, b=b, a=a, gXX=gXX, gXY=gXY, gYY=gYY, rX=rX, rY=rY)
        return q

def rnd(W,rng,px,py,amp,M=2):
    f=0*W.X
    for m in range(M+1):
        for n in range(M+1):
            if (m+n)%2: continue
            f=f+rng.normal()*(np.sin(m*W.X) if px else np.cos(m*W.X))*(np.sin(n*W.Y) if py else np.cos(n*W.Y))*np.exp(-(m+n)/2)
    return amp*f
# ---- section 7: error of the column estimate for e_k
def column(k,e,mode='good',seed=1,mu=1.02,Ns=40):
    d=2.;nu0=2.;N=24;K=brentq(lambda K:K*np.tanh(K*d)-2,1,3);k1=np.sqrt(K*K-1)
    m,n=k;rng=np.random.default_rng(seed)
    kap=np.hypot(k1*m,mu*n)
    W=Wave(1.,d,k1,N=N,Ns=Ns,K=N//2-1,shift=k,depth=36/kap)
    B=Wave(1.,d,k1,N=N,Ns=4,K=N//2-1)
    r=(rnd(B,rng,1,0,e),rnd(B,rng,0,1,e),rnd(B,rng,0,0,e))
    _,_,J=B.metric(r,mu);rX,rY=J[...,0],J[...,1]
    gXX=(rX**2).sum(-1);al=(rX*rY).sum(-1)/gXX
    F=B.ft(al);M=B.M.copy();M[0]=1;ia=B.ift(np.where(B.M==0,0,F/(1j*M))).real
    sg=np.sign(n)
    if mode=='bad':sg=-sg
    be=(k1**2*gXX)**-.25*np.exp(-1j*sg/(2*nu0)*ia)
    if mode=='one':be=be*0+1
    fl,_=W.solve(r,mu,be,tol=1e-12)
    g=np.sqrt(gXX)
    Lt=(fl+nu0*W.der(g*W.der(be,0,True),0,True))/g
    T=np.tanh(kap*d) 
    Dk=nu0*m*m-kap*T/mu
    E=Lt+Dk*be
    return abs(W.ft(E)).sum()/e/(1+m*m/(1+abs(n)))
# ---- section 9: approximate right inverse, section 10: Newton iteration
def setup(d,nu0,mu0,N,Ns,Kc,g=1.):
    K=brentq(lambda K:K*np.tanh(K*d)-nu0*mu0,1e-3,50);k1=np.sqrt(K*K-mu0**2);c0=np.sqrt(nu0*g*mu0/k1**2)
    W=Wave(g,d,k1,N=N,Ns=Ns,K=Kc);W.nu0=nu0
    return W,K,k1,c0
def parts(W,U,vp,eps):
    q=W.fields(U,vp);f=W.filt
    G2=q['G2'];m=G2.mean();sc=np.sin(W.X)*np.cos(W.Y)
    p11=lambda a:4*(a*sc).mean()
    R=[f(q['F1']),f(q['F2']),f(q['G1']),f(G2-m),m,p11(U[3])-eps]
    return R,q,p11,sc
def size(W,R): return max([abs(W.ft(a)).sum() for a in R[:4]]+[abs(R[4]),abs(R[5])])
def right_inverse(W,U,vp,eps,q,p11,sc,rhs):
    mu=U[5];nu0=W.nu0;r=U[:3];dX=lambda f:W.der(f,0);dY=lambda f:W.der(f,1)
    g=np.sqrt(q['gXX']);al=W.filt(q['gXY']/q['gXX'])
    def iX(f):
        F=W.ft(f);M=np.where(W.M==0,1,W.M);return W.ift(np.where(W.M==0,0,F/(1j*M))*W.keep).real
    def iY(f):
        F=W.ft(f);M=np.where(W.Nn==0,1,W.Nn);return W.ift(np.where(W.Nn==0,0,F/(1j*M))*W.keep).real
    bp=(W.k1**2*q['gXX'])**-.25*np.exp(-1j/(2*nu0)*iX(al));b0=(W.k1**2*q['gXX'])**-.25
    def B(f):
        F=W.ft(f)
        return W.filt((2*bp*W.ift(F*(W.Nn>0))+b0*W.ift(F*(W.Nn==0))).real)
    kap=np.hypot(W.k1*W.M,mu*W.Nn);D=nu0*W.M**2-kap*np.tanh(kap*W.d)/mu
    res=(abs(W.M)==1)&(abs(W.Nn)==1);ok=W.keep&(W.M!=0)&~res;Di=np.where(ok,1/np.where(ok,D,1),0)
    def Dinv(f):
        f=f-p11(f)*sc;return W.ift(W.ft(f)*Di).real
    def Lt(w):
        fl,_=W.solve(r,mu,w);return W.filt((fl+nu0*dX(g*dX(w)))/g)
    Q=lambda f:f-p11(f)*sc
    par=lambda f:0.5*(f-np.roll(f[::-1],1,0))   # odd in X
    n=W.N**2
    cnt=[0]
    def mv(z): cnt[0]+=1; return mv0(z)
    mv0=lambda z:(lambda z:(z-Q(par(z))+Q(par(Lt(B(Dinv(par(z))))))).ravel())(z.reshape(W.N,W.N))
    op=LinearOperator((n,n),matvec=mv,dtype=float)
    phz=q['gp'][...,2]
    def dGam(h,w,s=1e-5):
        dr=[0*h,0*h,h,w+phz*h,0,0]
        P=W.fields([a+s*b for a,b in zip(U,dr)],vp);M=W.fields([a-s*b for a,b in zip(U,dr)],vp)
        return [(P[k]-M[k])/(2*s) for k in('G1','G2')]
    def sub(f,alpha):
        f1,f2,g1,g2,m,nn=f
        F=W.filt((f1+dX(q['j']*q['VX']/q['a']*f2))/g)
        base=alpha*B(sc)
        rh=F-(Lt(base) if alpha else 0)
        if size(W,[rh]*4+[0,0])<1e-15: wt=0*rh
        else:
            z,info=gmres(op,Q(par(rh)).ravel(),rtol=1e-8,atol=0,restart=25,maxiter=1)
            
            wt=Dinv(par(z.reshape(W.N,W.N)))
        w=B(wt)+base
        s1=p11(Lt(w)-F)
        h=W.filt((f2-q['VX']*dX(w))/q['a'])
        P1,P2=dGam(h,w)
        t0=-iX((g1-P1)/q['VX'])
        T=g2-(P2-P2.mean())+al*dX(t0)
        TX=T.mean(0,keepdims=True)*np.ones((W.N,1))
        sY=iY(TX-TX.mean())-dY(t0).mean()*0-(t0.mean(0,keepdims=True)*np.ones((W.N,1)))
        tY=t0+sY
        rest=T-T.mean()-dY(tY)
        tX=-0.5*iX(rest)
        s2=P2.mean()-(al*dX(tY)).mean()-m
        ad=lambda f:tX*dX(f)+tY*dY(f)
        dU=[W.filt(tX+ad(U[0])),W.filt(tY+ad(U[1])),W.filt(h+ad(U[2])),W.filt(w+phz*h+ad(U[3]))]
        s3=p11(dU[3])-nn
        return dU,np.array([s1,s2,s3])
    def dpar(i,s=1e-5):
        P=list(U);M=list(U);P[i]+=s;M[i]-=s
        a=parts(W,P,vp,eps)[0];b=parts(W,M,vp,eps)[0]
        return [(x-y)/(2*s) for x,y in zip(a,b)]
    zero=[0*sc]*4+[0,0]
    A=sub(rhs,0);C=sub([-x for x in dpar(4)],0);E=sub([-x for x in dpar(5)],0);H=sub(zero,1.)
    Mx=np.stack([C[1],E[1],H[1]],1);co=np.linalg.solve(Mx,-A[1])
    dU=[A[0][i]+co[0]*C[0][i]+co[1]*E[0][i]+co[2]*H[0][i] for i in range(4)]+[co[0],co[1]]
    return dU,np.linalg.cond(Mx),Mx
def first(W,K,c0,mu0,eps):
    X,Y=W.X,W.Y;k1=W.k1
    A=mu0**2/(c0*k1)+2*k1/c0-c0*k1*W.nu0*mu0/W.g
    return [eps*A/2*np.sin(X)*np.cos(Y),eps*mu0**2/(c0*k1)*np.cos(X)*np.sin(Y),-eps*c0*k1/W.g*np.cos(X)*np.cos(Y),eps*np.sin(X)*np.cos(Y),c0,mu0]
def run(eps,N=24,Ns=18,Kc=9,vp=(),steps=7,d=2.,nu0=2.,mu0=1.,verbose=True):
    W,K,k1,c0=setup(d,nu0,mu0,N,Ns,Kc);U=first(W,K,c0,mu0,eps);hist=[]
    for it in range(steps):
        R,q,p11,sc=parts(W,U,vp,eps);hist.append(size(W,R))
        if verbose:print(it,'res %.3e'%hist[-1],'c-c0 %.3e mu-mu0 %.3e'%(U[4]-c0,U[5]-mu0),flush=True)
        if hist[-1]<1e-12 or it==steps-1:break
        dU,cond,Mx=right_inverse(W,U,vp,eps,q,p11,sc,[-x for x in R])
        U=[a+b for a,b in zip(U,dU)]
    return W,U,hist,K,k1,c0

# ================= checks =================
T0 = time.time(); results = {}
def claim(n, ok, text):
    results[n] = bool(ok); print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)
def info(*a): print('   ', *a, flush=True)
def rounded(x, digits, mode):
    """x with the given number of significant digits, rounded up (maxima) or down (minima)."""
    x = Decimal(float(x)); q = Decimal(1).scaleb(x.adjusted()-digits+1)
    y = x.quantize(q, rounding=mode); return ('%.*e' % (digits-1, y)) if abs(y) < Decimal('0.001') else format(y, 'f')
up = lambda x, digits=2: rounded(x, digits, ROUND_CEILING)
down = lambda x, digits=2: rounded(x, digits, ROUND_FLOOR)
def constants(d, nu0, mu0, g=1.0):
    K = brentq(lambda K: K*np.tanh(K*d)-nu0*mu0, 1e-3, 1e3); k1 = math.sqrt(K*K-mu0**2)
    return K, k1, math.sqrt(nu0*g*mu0)/k1

# ---------------------------------------------------------------- CLAIM 2 (rigorous)
def claim2():
    iv.dps = 40
    lo = lambda x: mpf(x.a); hi = lambda x: mpf(x.b)
    t2 = iv.tanh(iv.mpf(2)) if hasattr(iv, 'tanh') else (1-iv.exp(-4))/(1+iv.exp(-4))
    ratio_hi = 2/t2                       # K/mu0 lies in (2, ratio_hi] for all x=Kd>=2
    b_hi = ratio_hi**2-1                  # (k1/mu0)^2 lies in (3, b_hi]
    ok = []
    # H2: n^2 > (2m^2-1)^2 needs (4-b) m^2 > 1 for m>=2. n^2 < 4m^4 needs 4m^2 th+th^2 < 3m^2.
    ok.append(lo((4-b_hi)*4) > 1)
    A = 2*t2                              # kappa d >= A m^2, theta/mu0 <= 2 (kappa d) e^{-2 kappa d}/(mu0 d)
    ok.append(lo(A*4) > 0.5)              # x e^{-2x} decreases beyond 1/2
    th = 2*A*4*iv.exp(-2*A*4)/t2          # value at m=2, and m^2 e^{-2 A m^2} decreases in m
    ok.append(hi(4*th+th**2/4) < 3)
    # H3 (q=1): b/4 in (3/4, b_hi/4], not an integer
    ok.append(hi(b_hi/4) < 1)
    # H4: (tanh x + x sech^2 x) mu0/K - 2 < 0, with mu0/K < 1/2 and x sech^2 x <= 4 x e^{-2x} <= 8 e^{-4}
    ok.append(hi((1+8*iv.exp(-4))/2-2) < 0)
    # H5: k1^2 < mu0^2 cosh^2 x and mu0 < k1
    c2 = ((iv.exp(2)+iv.exp(-2))/2)**2
    ok.append(hi(b_hi) < lo(c2))
    info('tanh 2 > 0.9640: %s, (k1/mu0)^2 <= 3.3043: %s, theta/mu0 at m=2 < 3.4e-6: %s' %
         (lo(t2) > mpf('0.9640'), hi(b_hi) < mpf('3.3043'), hi(th) < mpf('3.4e-6')))
    ok += [lo(t2) > mpf('0.9640'), hi(b_hi) < mpf('3.3043'), hi(th) < mpf('3.4e-6')]
    # direct floating-point search for the smallest divisor, several mu0 (d=1), for information and as a cross-check
    worst = 9
    for mu0 in (math.tanh(2), 1.0, 1.3, 2.0, 5.0, 20.0):
        K, k1, _ = constants(1.0, 2.0, mu0)
        m = np.arange(1, 401)[:, None]; base = 2*m*m
        n = np.concatenate([base+j for j in range(-6, 7)], 1); n = np.where(n < 0, 0, n)
        keep = ((n+m) % 2 == 0) & ~((m == 1) & (n == 1))
        kap = np.hypot(k1*m, mu0*n); D = 2*m*m-kap*np.tanh(kap)/mu0
        worst = min(worst, abs(D[keep]).min())
    info('smallest |D(m,n)| over six values of mu0, m<=400, near n=2m^2 (rounded down): %s' % down(worst, 3))
    ok.append(worst > 0.14)               # the minimum (between 0.1467 and 0.1469) sits at (3,17) for mu0 d = tanh 2, the limit gap is 1-b/4
    # negative control: an irrational-like value, nu0=2.01 with the same test, has much smaller divisors
    K, k1, _ = constants(1.0, math.sqrt(4.1), 1.0); m = np.arange(1, 20001); nu = math.sqrt(4.1)
    y = (nu*m*m)**2-(k1*m)**2; n = np.sqrt(y).round(); D = nu*m*m-np.sqrt((k1*m)**2+n**2)
    info('control, irrational nu0=sqrt(4.1): smallest |D| for 2<=m<=20000 is at most %s' % up(abs(D[1:]).min()))
    ok.append(abs(D[1:]).min() < 1e-2)
    claim(2, all(ok), 'hypotheses H1-H5 hold for nu0=2 and every mu0 with mu0 d >= tanh 2 (interval arithmetic, argument in section 12)')

# ---------------------------------------------------------------- CLAIM 3: derivative formulas
def claim3():
    K, k1, c0 = constants(2., 2., 1.); W = Wave(1., 2., k1, N=32, Ns=22, K=15); W.nu0 = 2.
    worst = 0; ctrl = []
    for seed in range(3):
        rng = np.random.default_rng(seed); e = 0.02
        U = [rnd(W, rng, 1, 0, e), rnd(W, rng, 0, 1, e), rnd(W, rng, 0, 0, e), rnd(W, rng, 1, 0, e), c0*1.03, 1.02]
        vp = [(1, 1, .02), (2, 0, .01), (0, 0, .01)]; q = W.fields(U, vp)
        def dd(v, h=1e-4):
            P = W.fields([a+h*b for a, b in zip(U, v)], vp); M = W.fields([a-h*b for a, b in zip(U, v)], vp)
            return {k: (P[k]-M[k])/(2*h) for k in ('F1', 'F2', 'G1', 'G2')}
        dX = lambda f: W.der(f, 0); dY = lambda f: W.der(f, 1)
        h = rnd(W, rng, 0, 0, 1.); w = rnd(W, rng, 1, 0, 1.); D = dd([0*h, 0*h, h, w+q['gp'][..., 2]*h, 0, 0])
        Nw, gw = W.solve(U[:3], U[5], w); un = q['F1']/q['j']
        # d_z u_3 from the symmetric trace-free gradient of u, fitted to the tangential derivatives
        uX = np.stack([dX(q['u'][..., i]) for i in range(3)], -1); uY = np.stack([dY(q['u'][..., i]) for i in range(3)], -1)
        bas = [np.diag([1., 0, -1]), np.diag([0, 1., -1])]
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1; bas.append(m)
        A = np.stack([np.concatenate([q['rX']@B, q['rY']@B], -1) for B in bas], -1)
        b = np.concatenate([uX, uY], -1)[..., None]; At = np.swapaxes(A, -1, -2)
        s = np.linalg.solve(At@A, At@b)[..., 0]; dzu3 = -s[..., 0]-s[..., 1]
        err = [abs(D['F1']-(Nw-dX(q['j']*q['VX']*h)-dY(q['j']*q['VY']*h))).max()]
        r2 = D['F2']-(q['VX']*dX(w)+q['VY']*dY(w)+q['a']*h)
        err.append(abs(r2-un*(gw[..., 2]+dzu3*h)).max()); ctrl.append(abs(r2).max())
        tX = rnd(W, rng, 1, 0, 1.); tY = rnd(W, rng, 0, 1, 1.); ad = lambda f: tX*dX(f)+tY*dY(f)
        D = dd([tX+ad(U[0]), tY+ad(U[1]), ad(U[2]), ad(U[3]), 0, 0]); al = q['gXY']/q['gXX']
        err += [abs(D['F1']-dX(tX*q['F1'])-dY(tY*q['F1'])).max(), abs(D['F2']-ad(q['F2'])).max(),
                abs(D['G1']-ad(q['G1'])+q['VX']*dX(tY)+q['VY']*dY(tY)).max(),
                abs(D['G2']-ad(q['G2'])+2*dX(tX)-dY(tY)+al*dX(tY)+2*q['VY']/q['VX']*dY(tX)).max()]
        worst = max(worst, max(err))
    info('largest error of the six formulas at most %s, control without the residual term at least %s' % (up(worst), down(min(ctrl))))
    claim(3, worst < 1e-6 and min(ctrl) > 1e-4, 'derivative formulas of section 6 agree with central differences to 1e-6 (test of a proved statement)')

# ---------------------------------------------------------------- CLAIM 4: column estimate
def claim4():
    good, bad = [], []
    for m in (1, 2, 3, 5, 8, 12, 16, 24):
        n = 2*m*m-1+(m+1) % 2
        good.append(column((m, n), .02)); bad.append(column((m, n), .02, 'bad'))
    other = [column(k, .02) for k in ((10, 0), (30, 1), (30, -30), (20, 40), (3, 301), (1, 501), (6, -72), (12, -288))]
    half = column((12, 288), .01)
    info('error/(eps Lambda_k) near n=2m^2, m=1..24:', ' '.join(up(x, 3) for x in good), '(rounded up)')
    info('other directions:', ' '.join(up(x, 3) for x in other), ' half eps, (12,288):', up(half, 3), '(rounded up)')
    info('control, wrong sign in beta:', ' '.join(down(x, 3) for x in bad), '(rounded down)')
    claim(4, max(good+other) < 6 and abs(half/good[5]-1) < .1 and bad[-1] > 5*max(good) and bad[-1] > 1.7*bad[-3],
          'column estimate (7.1): the error is O(eps Lambda_k), up to mode (24,1152) (test of a proved statement)')

# ---------------------------------------------------------------- CLAIMS 1 and 5
def harmonic_fit(W, U):
    """phi = sum b sin(m k1 x)cos(n mu y)cosh(kap(z+d))/cosh(kap d), fitted to the surface trace."""
    xt, yt, et, psi, c, mu = U; X, Y = W.X+xt, W.Y+yt; cols, modes = [], []
    for m in range(1, 8):
        for n in range(0, 8):
            if (m+n) % 2: continue
            k = math.hypot(W.k1*m, mu*n); modes.append((m, n, k))
            cols.append((np.sin(m*X)*np.cos(n*Y)*np.cosh(k*(et+W.d))/np.cosh(k*W.d)).ravel())
    b, *_ = np.linalg.lstsq(np.stack(cols, 1), psi.ravel(), rcond=None)
    return b, modes
def velocity(p, b, modes, c, k1, mu, d):
    x, y, z = p; u = [c+0*x, 0*x, 0*x]
    for a, (m, n, k) in zip(b, modes):
        C = np.cosh(k*(z+d))/np.cosh(k*d); S = np.sinh(k*(z+d))/np.cosh(k*d)
        u[0] = u[0]+a*k1*m*np.cos(m*k1*x)*np.cos(n*mu*y)*C
        u[1] = u[1]-a*mu*n*np.sin(m*k1*x)*np.sin(n*mu*y)*C
        u[2] = u[2]+a*k*np.sin(m*k1*x)*np.cos(n*mu*y)*S
    return u
def claims15():
    ok = True; store = {}
    for eps in (.0125, .05):
        W, U, hist, K, k1, c0 = run(eps, N=20, Ns=14, Kc=7, steps=5, verbose=False)
        info('eps=%.4f, Newton residuals:' % eps, ' '.join('%.1e' % h for h in hist))
        b, modes = harmonic_fit(W, U); xt, yt, et, psi, c, mu = U
        x, y = (W.X+xt)/k1, (W.Y+yt)/mu; u = velocity((x, y, et), b, modes, c, k1, mu, 2.)
        q = W.fields(U); N = np.cross(q['rX'], q['rY'])
        kin = abs(u[0]*N[..., 0]+u[1]*N[..., 1]+u[2]*N[..., 2]).max()
        ber = abs((u[0]**2+u[1]**2+u[2]**2)/2-c*c/2+et).max()
        info('   independent harmonic series on the surface: kinematic at most %s, Bernoulli at most %s, c-c0=%.4e, mu-mu0=%.4e' % (up(kin), up(ber), c-c0, mu-1))
        quad = all(y <= 50*x*x+1e-8 for x, y in zip(hist, hist[1:]))      # quadratic up to the difference-quotient floor
        ok &= hist[-1] < 2e-8 and quad and max(kin, ber) < 1e-6
        ok &= abs(et+eps*c0*k1*np.cos(W.X)*np.cos(W.Y)).max() < 6*eps**2
        store[eps] = (b, modes, c, k1, mu, K, c0)
    Wv, Uv, hv, *_ = run(.05, N=20, Ns=14, Kc=7, steps=5, vp=[(1, 1, .002), (2, 0, .001), (0, 0, .003)], verbose=False)
    info('with a given rotational part, residuals:', ' '.join('%.1e' % h for h in hv)); ok &= hv[-1] < 2e-8
    claim(1, ok, 'the inverse of section 9 drives a Newton iteration to a nonflat pure gravity wave (numerical illustration, the theorem rests on the written proof)')
    dev = {}; rel = 0; closed = 0
    for eps, (b, modes, c, k1, mu, K, c0) in store.items():
        lam = 2*math.pi/k1; out = []; vals = []
        for yh in (0., .7, 1.5707):
            for z0 in (-2., -1.5, -1., -.5, -.15):
                def f(x, s):
                    u = velocity((x, s[0], s[1]), b, modes, c, k1, mu, 2.); return [u[1]/u[0], u[2]/u[0], 1/u[0]]
                sol = solve_ivp(f, (0, lam), [yh/mu, z0, 0], rtol=1e-12, atol=1e-13).y[:, -1]
                C = math.cosh(K*(z0+2)); S = math.sinh(K*(z0+2)); C0 = math.cosh(2*K)
                lev = ((k1**2*math.cos(yh)**2+math.sin(yh)**2)*C*C+K*K*math.cos(yh)**2*S*S)/(2*c0**2*C0**2)
                got = (sol[2]*c/lam-1)/eps**2; out.append(abs(got-lev)); vals.append(lev)
                closed = max(closed, abs(sol[1]-z0), abs(sol[0]-yh/mu))          # closed streamlines
        dev[eps] = max(out); rel = max(vals)
    info('largest deviation of (qc/Lx-1)/eps^2 from formula (11.2), divided by eps: at most %s (eps=.0125), %s (eps=.05), largest level at most %s' % (up(dev[.0125]/.0125, 4), up(dev[.05]/.05, 4), up(rel, 3)))
    bed = max(k1**2, 1)/(2*c0**2*C0**2); surf = min(C0**2, k1**2*C0**2+K*K*math.sinh(2*K)**2)/(2*c0**2*C0**2)
    info('streamlines close up to %s' % up(closed))
    info('levels: bed at most %s, surface at least %s' % (up(bed, 3), down(surf, 3)))
    claim(5, abs(dev[.0125]/.0125/(dev[.05]/.05)-1) < .3 and closed < 1e-9 and bed < surf,
          'orbital time formula (11.2) with error proportional to eps, closed streamlines, bed and surface levels disjoint (test of a proved statement)')

claims15(); claim2(); claim3(); claim4()
print('time %.0f s' % (time.time()-T0))
print('ALL PASS' if len(results) == 5 and all(results.values()) else 'SOME CLAIM FAILED')
sys.exit(0 if len(results) == 5 and all(results.values()) else 1)
