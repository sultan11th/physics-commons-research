"""Checks for the family of embedded loops with power tending to zero. Run: python3 -I verify.py
The claims are proved in proof.md. This program tests each of them on samples with n=3, drift kappa=0.6 and offset delta=0.25.
The finite loops have moderate size: N=80K (K=12, 20) in claim 3, N=2Kq with K=12, q=10 to 80 in claim 4, N=240 in claim 5,
N=40K (K=6, 12, 24) in claim 6. The proof uses N=2K^4 and large K. The total power is not small for these samples and is not tested.
Lines marked exact use fractions. All other lines are floating point tests on samples, not certificates.
Optional arguments select claims, for example: python3 -I verify.py 1 4"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
TP=2*np.pi
def arclen(curve_d, npts, over=16384):
    """curve_d(t): derivative w.r.t. t in [0,1). returns unit tangent at npts equal arclength points, and t values, total length"""
    t=np.arange(over)/over; sp=np.linalg.norm(curve_d(t),axis=-1); f=np.fft.rfft(sp)/over; L=f[0].real
    k=np.arange(1,len(f)); keep=np.abs(f[1:])>1e-17; k=k[keep]; ck=f[1:][keep]/(1j*TP*k)
    F=lambda x:(L*x+2*np.real(np.exp(1j*TP*np.outer(x,k))@ck)-2*np.real(ck.sum()))/L
    target=np.arange(npts)/npts; x=target.copy()
    for _ in range(60):
        dx=(F(x)-target)/(np.linalg.norm(curve_d(x),axis=-1)/L); x-=dx
        if np.abs(dx).max()<1e-14: break
    T=curve_d(x); return T/np.linalg.norm(T,axis=-1,keepdims=True),x,L
def beta_d(c): return lambda t: np.stack([np.sin(TP*t),0*t,2*c*np.cos(2*TP*t)],-1)
def D_d(eta,c): return lambda t: np.stack([eta*np.cos(TP*t),np.sin(TP*t),2*c*np.cos(2*TP*t)],-1)
def frame(d):
    """smooth frame of d^perp on S^2 minus -e3"""
    x,y,z=d[...,0],d[...,1],d[...,2]; q=1/(1+z)
    f1=np.stack([1-x*x*q,-x*y*q,-x],-1); f2=np.stack([-x*y*q,1-y*y*q,-y],-1)
    return f1,f2
def spectral_smooth(h,su,st):
    F=np.fft.fft2(h); ku=np.fft.fftfreq(h.shape[0],1/h.shape[0])[:,None]; kt=np.fft.fftfreq(h.shape[1],1/h.shape[1])[None]
    return np.real(np.fft.ifft2(F*np.exp(-0.5*(su*TP*ku)**2-0.5*(st*kt)**2)))
class Loop:
    def __init__(s,cb=0.125,eta=0.5,cd=0.5,delta=0.1,su=0.01,st=0.05,NU=256,NT=512):
        s.NU,s.NT=NU,NT
        s.d,_,_=arclen(D_d(eta,cd),NU); s.bt,_,_=arclen(beta_d(cb),1024)
        s.chim=np.pi/2+np.arctan(2*cb)
        s.f1,s.f2=frame(s.d); th=TP*np.arange(NT)/NT; s.th=th
        chi=np.linspace(-s.chim,s.chim,1201); lam=np.stack([np.sin(chi),0*chi,np.cos(chi)],-1)
        den=1+lam@s.d.T; X=(lam@s.f1.T)/den; Y=(lam@s.f2.T)/den   # (chi,u)
        s.mindenom=den.min()
        h=np.stack([(X[:,i,None]*np.cos(th)+Y[:,i,None]*np.sin(th)).max(0) for i in range(NU)]); s.h=h
        hs=spectral_smooth(h,su,st); s.smooth_err=(np.min(hs-h),np.max(hs-h))
        H=hs+delta; F=np.fft.rfft(H,axis=1); k=np.arange(F.shape[1]); k[-1]=0
        H1=np.fft.irfft(1j*k*F,NT,axis=1); H2=np.fft.irfft(-k*k*F,NT,axis=1)
        s.curv=(H+H2).min(); s.H=H
        x=H*np.cos(th)-H1*np.sin(th); y=H*np.sin(th)+H1*np.cos(th); s.x=np.stack([x,y],-1)
        r2=x*x+y*y
        s.c=((2*x)[...,None]*s.f1[:,None]+(2*y)[...,None]*s.f2[:,None]+(1-r2)[...,None]*s.d[:,None])/(1+r2)[...,None]
    def tilt(s,m):
        """lambda(u) with exp-tilted mean m(u)"""
        lam=np.zeros((s.NU,3)); c=s.c-m[:,None]
        for it in range(400):
            e=np.einsum('utk,uk->ut',c,lam); mx=e.max(1,keepdims=True); w=np.exp(e-mx); Z=w.mean(1); w/=Z[:,None]*s.NT
            g=np.einsum('ut,utk->uk',w,c); Hs=np.einsum('ut,utk,utl->ukl',w,c,c)-g[:,:,None]*g[:,None]
            st=np.linalg.solve(Hs+1e-15*np.eye(3),g[...,None])[...,0]
            f0=np.log(Z)+mx[:,0]; a=np.ones(s.NU)
            dec=(g*st).sum(1)
            for _ in range(40):
                e2=np.einsum('utk,uk->ut',c,lam-a[:,None]*st); m2=e2.max(1); f=np.log(np.exp(e2-m2[:,None]).mean(1))+m2
                bad=f>f0-0.25*a*dec+1e-14
                if not bad.any(): break
                a[bad]/=2
            lam-=a[:,None]*st
            if np.abs(g).max()<1e-13: break
        s.res=np.abs(g).max(1); s.lam=lam; return lam,w
def fser(vals,tol=1e-14):
    """rfft coefficients along axis 0 (period 1 grid)"""
    return np.fft.rfft(vals,axis=0)/vals.shape[0]
def feval(F,x):
    """evaluate real Fourier series F[k,...] at points x -> (len(x),...)"""
    k=np.arange(F.shape[0]); w=np.where(k==0,1,2.0)
    E=np.exp(1j*TP*np.outer(x,k))*w
    return np.real(np.tensordot(E,F,(1,0)))
def profile(L,m,NP=256):
    """table G[u,p] of unit velocities with p-mean m[u]"""
    lam,w=L.tilt(m); w=w*L.NT; out=np.empty((L.NU,NP,3)); k=np.arange(L.NT//2+1)
    tg=np.arange(NP)/NP
    for i in range(L.NU):
        f=np.fft.rfft(w[i])/L.NT; fc=np.fft.rfft(L.c[i],axis=0)/L.NT; kk=k[1:]; ck=f[1:]/(1j*TP*kk)
        xx=np.arange(4097)/4096; Pd=xx+2*np.real(np.exp(1j*TP*np.outer(xx,kk))@ck)-2*np.real(ck.sum())
        x=np.interp(tg,Pd,xx)
        for _ in range(6):
            E=np.exp(1j*TP*np.outer(x,kk)); P=x+2*np.real(E@ck)-2*np.real(ck.sum()); x-=(P-tg)/(1+2*np.real(E@f[1:]))
        g=feval(fc,x); out[i]=g/np.linalg.norm(g,axis=1,keepdims=True)
    return out
def primitive(F):
    k=np.arange(F.shape[0]); k[0]=1; G=F/(1j*TP*k).reshape((-1,)+(1,)*(F.ndim-1)); G[0]=0; return G

from scipy.optimize import minimize
T0=time.time(); OK={}
def rec(c,name,cond,info=''):
    OK.setdefault(c,[]).append(bool(cond)); print('   [%s] claim %d, %s %s (%.0f s)'%('ok' if cond else 'FAILED',c,name,info,time.time()-T0),flush=True)
CB,ETA,CD,DELTA=1/32,1/4,1/4,0.25
n=3; KAP=0.6
L=Loop(CB,ETA,CD,DELTA,su=.012,st=.08,NU=128,NT=256)
BF=fser(L.bt); BP=primitive(BF)
beta=lambda y:feval(BP,np.atleast_1d(y))

# ---------- claim 1: geometry of the two explicit curves, and the outer curve lemma
def claim1():
    # exact: beta' = (sin t,0,cos(2t)/16)/speed. Angle from +z is at most 90 deg + atan(1/16). d at y=0 has angle atan(1/2) from +z.
    tb,td=Fr(1,16),Fr(1,2)
    rec(1,'drift avoids minus the arc of B (exact)',tb*td<1)
    # speed^2 of beta in s=sin^2 t: s+(1-2s)^2/256 >0 on [0,1]; of D: (1-s)/16+s+(1-2s)^2/4>0. Both are quadratics in s, minimum exact.
    def qmin(a,b,c):
        v=[c,a+b+c]; s=-b/(2*a)
        if 0<s<1: v.append(c-b*b/(4*a))
        return min(v)
    m1=qmin(Fr(4,256),1-Fr(4,256),Fr(1,256)); m2=qmin(Fr(1),1-Fr(1,16)-1,Fr(1,16)+Fr(1,4))
    rec(1,'both speeds positive (exact)',m1>0 and m2>0,'min speed^2 %s and %s'%(m1,m2))
    bf=arclen(beta_d(CB),8192)[0]; mb,md=np.abs(bf.mean(0)).max(),np.abs(L.d.mean(0)).max(); rec(1,'mean of beta\' and of d is zero',mb<1e-9 and md<1e-9,'%.1e %.1e'%(mb,md))
    chi=np.arctan2(L.bt[:,0],L.bt[:,2]); rec(1,'tangent image of beta inside the arc',np.abs(chi).max()<=L.chim+1e-12)
    # outer curve encloses the hull with a margin and turns once with increasing argument
    x=L.x; cr=x[:,:,0]*np.roll(x[:,:,1],-1,1)-x[:,:,1]*np.roll(x[:,:,0],-1,1)
    ang=np.arctan2(cr,(x*np.roll(x,-1,1)).sum(-1)); marg=(L.H-L.h).min()
    rec(1,'outer curve: margin, convexity, one turn',marg>0.2 and L.curv>0 and ang.min()>0 and np.abs(ang.sum(1)-TP).max()<1e-9,'margin %.3f'%marg)
    # zero in the interior of the convex hull of the lifted curve: tilted density exists
    lam,w=L.tilt(np.zeros((L.NU,3))); mean=np.einsum('ut,utk->uk',w,L.c); r2=(x**2).sum(-1); dz=w*2/(1+r2)
    rec(1,'closed outer profile exists for all sampled drift directions',np.abs(mean).max()<1e-10 and w.min()>0,'min density %.3f'%(w.min()*L.NT))
    rec(1,'planar mean 0 and mean square 1',np.abs(np.einsum('ut,utk->uk',dz,x)).max()<1e-10 and np.abs((dz*r2).sum(1)-1).max()<1e-10 and np.abs(dz.sum(1)-1).max()<1e-10)
    y=np.linspace(-L.chim,L.chim,2001); lamb=np.stack([np.sin(y),0*y,np.cos(y)],-1)
    gap=np.sqrt(2-2*(L.c.reshape(-1,3)@lamb.T).max()); rec(1,'tangent images disjoint',gap>0.05,'distance %.3f'%gap)
    # negative control: a drift direction close to the centre of -arc makes the hull unbounded
    L2=lamb@np.array([0,0,-1.]); rec(1,'control: drift -z is excluded',(1+L2).min()<1e-12)

# ---------- claim 2: limiting local problem
def minratio(G,d,kap,S=1.0,nn=n):
    Af=primitive(fser(G)); al=lambda p:feval(Af,np.atleast_1d(p)); bh=lambda q:beta(nn*np.atleast_1d(q))/nn
    p=np.arange(64)/64; q=np.arange(32)/32/nn; NX=16*nn; xs=(np.arange(NX)-NX//2)/NX; ys=np.arange(16)/16/nn
    aP=al(p); PA=[al(p+x)-aP for x in xs]; bQ=bh(q); QB=[bh(q+y)-bQ for y in ys]; best=[]
    for a,x in enumerate(xs):
        for b,y in enumerate(ys):
            sg=x-y+np.arange(-nn,2*nn+1)/nn
            for s in sg[(sg>-1e-12)&(sg<=S)]:
                r=abs(x)+s
                if r<1e-9: continue
                V=PA[a]+kap*s*d; D=((V[:,None]-QB[b][None])**2).sum(-1); j=D.argmin(); best.append((np.sqrt(D.flat[j])/r,x,s,p[j//32],q[j%32]))
    best.sort(); cand=best[:8]+best[8:160:19]
    def f(v):
        x,s,pp,qq=v; s=abs(s); r=abs(x-np.round(x))+s+1e-300
        return np.linalg.norm(al(pp+x)-al(pp)-bh(qq+x-s)+bh(qq)+kap*s*d)/r
    return min(minimize(f,c[1:],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=400)).fun for c in cand)
def claim2():
    G=profile(L,np.zeros((L.NU,3)),128); idx=[0,8,20,32,44,56]
    v1=[minratio(G[i],L.d[i],1.0) for i in idx]; v2=[minratio(G[i],L.d[i],KAP) for i in idx]
    rec(2,'local chords never match, drift 1',min(v1)>0.004,'min ratio %.4f'%min(v1))
    rec(2,'local chords never match, drift %.1f'%KAP,min(v2)>0.01,'min ratio %.4f'%min(v2))
    v3=minratio(G[8],L.d[8],0.1); rec(2,'control: drift 0.1 does cross',v3<1e-4,'min ratio %.1e'%v3)

# ---------- finite loops
class Finite:
    def __init__(s,K,q,kap=KAP,P=128):
        s.K,s.N,s.M,s.eps,s.P,s.kap=K,2*K*q,(2*K-1)*q,1/(2*K),P,kap; e=np.zeros(3)
        for it in range(4):
            G=profile(L,kap*s.eps*L.d+e,P); F=np.fft.fft(G,axis=0)/L.NU
            k=np.fft.fftfreq(L.NU,1/L.NU); out=np.empty((s.N,P,3))
            for c in range(P):
                pad=np.zeros((s.N,3),complex); kk=k.astype(int); ph=np.exp(1j*TP*k*c/(P*s.N))[:,None]
                np.add.at(pad,kk%s.N,F[:,c]*ph); out[:,c]=np.real(np.fft.ifft(pad,axis=0)*s.N)
            mean=out.mean((0,1)); 
            if np.abs(mean).max()<1e-14: break
            e=e-mean
        s.e=e; s.mean=np.abs(mean).max(); s.dev=np.abs(np.linalg.norm(out,axis=2)-1).max(); s.dA=out.reshape(-1,3)
        f=np.fft.rfft(s.dA,axis=0); kk=np.arange(len(f)); kk[0]=1; f=f/(1j*TP*kk)[:,None]; f[0]=0; s.A=np.fft.irfft(f,len(s.dA),axis=0)
    def IA(s,j,om):
        S=np.arange(len(s.A))/len(s.A); return np.array([(np.exp(1j*TP*(j*S-j*(s.A@o)))@s.dA)/len(s.A) for o in om])
def IB(l,om,npt=4096):
    y=np.arange(npt)/npt; b=beta(y); t=feval(BF,y); return np.array([(np.exp(1j*TP*l*(y-b@o))@t)/npt for o in om])
def chordscan(F,A,nu=24,npf=32):
    """min over h in (0,1/2] of N|dA-dB|/(||H||+eps H), coarse grid. Pairs that are far apart by the triangle inequality are not refined"""
    P,N,M=F.P,F.N,F.M; tot=N*P; sb=P//npf
    u=(np.arange(nu)*(N//nu))[:,None]*P+np.arange(npf)*sb; u=u.ravel(); v=np.arange(32)/32; bv=beta(v)
    r=np.arange(1,N//2*16+1)*(P//16); best=[]
    for rr in r:
        H=rr/P; dA=N*(A[(u+rr)%tot]-A[u]); y=n*(1-F.eps)*H; dB=(N/M)*(beta(v+y%1)-bv)/n
        w=np.linalg.norm(dA,axis=1).min()
        den=abs(H-round(H))+F.eps*H
        if w-1.0/n>0.5: best.append(((w-1.0/n)/den,H,-1,-1)); continue
        D=((dA[:,None]-dB[None])**2).sum(-1); j=D.argmin(); best.append((np.sqrt(D.flat[j])/den,H,u[j//32]/tot,v[j%32]))
    best.sort(key=lambda t:t[0]); return best
def refine(F,A,best,cnt=16):
    tot=len(A); k=None
    def Aat(s):   # local 8-point Lagrange interpolation
        x=(s%1)*tot; i=int(np.floor(x))-3; t=x-i; nodes=np.arange(8); w=np.array([np.prod([(t-m)/(a-m) for m in nodes if m!=a]) for a in nodes]); return w@A[(i+nodes)%tot]
    def f(z):
        H,uu,v=z; H=abs(H); den=abs(H-round(H))+F.eps*H; u=uu/F.N
        return np.linalg.norm(F.N*(Aat(u+H/F.N)-Aat(u))-(F.N/F.M)*(beta(v+n*(1-F.eps)*H)-beta(v))[0]/n)/den
    c=[b for b in best if b[2]>=0][:cnt]
    return min((minimize(f,[b[1],b[2]*F.N,b[3]],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=300)) for b in c),key=lambda r:r.fun)

# ---------- claim 3: finite loops, closed, unit speed, embedded at every time
def claim3():
    for K,q in ((12,40),(20,40)):
        F=Finite(K,q); rec(3,'K=%d N=%d M=%d: closed, unit speed'%(K,F.N,F.M),F.mean<1e-12 and F.dev<1e-3,'|e| %.1e, speed error of the table %.1e'%(np.abs(F.e).max(),F.dev))
        b=chordscan(F,F.A); r=refine(F,F.A,b); m=min(b[0][0],r.fun)
        rec(3,'all chords of equal duration differ, 0<h<=1/2 (sampled and refined)',m>0.02,'min N|dA-dB|/(||H||+eps H) = %.4f'%m)
        if K==12:
            S=np.arange(len(F.A))/len(F.A); f=np.fft.fft(F.A,axis=0); k=np.fft.fftfreq(len(F.A),1/len(F.A)); f[np.abs(k)>F.N/2]=0
            A0=F.A-np.real(np.fft.ifft(f,axis=0)); b=[t for t in chordscan(F,A0) if t[1]<60]; r=refine(F,A0,b)
            rec(3,'control: the same loop without its slow part has a crossing',r.fun<1e-3,'min ratio %.1e at H=%.2f'%(r.fun,r.x[0]))
# ---------- claim 4: harmonics with l n <= K
def nonres(kap,K):
    """exact: theta=l n eps(1+kap c)-l n eps^2 kap c lies in [n eps(1-kap), (1+kap)/2] (linear in c, so c=+-1 suffice)"""
    e=Fr(1,2*K); lo=n*e*(1-kap) if kap<1 else n*e*Fr(1,20); hi=(1+kap)/2 if kap<1 else Fr(19,20)
    return all(lo<=l*n*e*(1+kap*c)-l*n*e*e*kap*c<=hi for l in range(1,K//n+1) for c in (-1,1))
def sphere(m):
    i=np.arange(m)+.5; z=1-2*i/m; a=np.pi*(1+5**.5)*i; r=np.sqrt(1-z*z); return np.stack([r*np.cos(a),r*np.sin(a),z],-1)
def gamma_low(F,om,ls=None):
    tot=0; f=np.linalg.svd(om[:,None,:])[2][:,1:]
    for l in ls or range(1,F.K//n+1):
        j=l*n*F.M; a=np.einsum('oik,ok->oi',f,F.IA(j,om)); b=np.einsum('oik,ok->oi',f,IB(l,om))
        g=abs(a[:,0]*b[:,0]-a[:,1]*b[:,1])**2+abs(a[:,0]*b[:,1]+a[:,1]*b[:,0])**2
        nb=2*(abs(a)**2).sum(1)*(abs(b)**2).sum(1); assert (g<=nb*(1+1e-9)+1e-60).all(); tot+=8*np.pi*j*j*4*np.pi*g.mean()
    return tot
LOW={}
def claim4():
    kap=Fr(3,5); rec(4,'no resonance, exact, K=3..400',all(nonres(kap,K) for K in range(3,401)))
    rec(4,'control: drift 1 is resonant',not nonres(Fr(1),200))
    om=sphere(180)
    for q in (10,20,40,80):
        F=Finite(12,q,P=64); mx=max(np.linalg.norm(F.IA(l*n*F.M,om[::9]),axis=1).max() for l in range(1,5)); LOW[q]=(mx,gamma_low(F,om))
        if q==10: print('   for information, not a test: for q=10 the next harmonics l=5..8 (l n>K) carry power %.1e. The total is large at this K.'%gamma_low(F,om,range(5,9)))
        if q==40: res=np.linalg.norm(F.IA(6*n*F.M,om[::9]),axis=1).max()
    v=[LOW[q] for q in (10,20,40,80)]; print('   q, max |I_A|, power in harmonics l n<=K:',' | '.join('%d %.1e %.1e'%(q,*LOW[q]) for q in LOW))
    rec(4,'max |I_A| falls faster and faster as q doubles',v[0][0]>5*v[1][0]>25*v[2][0]>2500*v[3][0])
    rec(4,'power in harmonics l n<=K tends to zero',v[0][1]>v[1][1]>v[2][1]>v[3][1] and v[3][1]<1e-6,'%.1e at q=80'%v[3][1])
    rec(4,'control: a resonant harmonic (l n=18) is not small',res>1e-3,'%.1e'%res)
# ---------- claim 5: harmonics with l n > K
def ibp(vel,psi1,D,j,m):
    """L1 norm of (T^m vel)/(2 pi j)^m with T f=(f/psi')' on a periodic grid"""
    f=vel
    for _ in range(m): f=D(f/psi1[:,None])
    return np.abs(np.linalg.norm(f,axis=1)).mean()/(TP*j)**m
def claim5():
    F=Finite(12,10); y=np.linspace(-L.chim,L.chim,1501); lam=np.stack([np.sin(y),0*y,np.cos(y)],-1); C=L.c[:,::2].reshape(-1,3)
    om=sphere(3000); dl=np.sqrt(np.maximum(0,2-2*(om@lam.T).max(1))); dc=np.sqrt(np.maximum(0,2-2*np.stack([(C@o).max() for o in om])))
    rho=np.maximum(dl,dc).min(); rec(5,'each direction is away from one tangent image',rho>0.04,'min over directions of the larger distance %.3f'%rho)
    n1=len(F.dA); dev=lambda f:np.real(np.fft.ifft(np.fft.fft(f,axis=0)*(1j*TP*np.fft.fftfreq(n1,1/n1))[:,None],axis=0))
    NB=4096; yb=np.arange(NB)/NB; bt=feval(BF,yb); dvb=lambda f:np.real(np.fft.ifft(np.fft.fft(f,axis=0)*(1j*TP*np.fft.fftfreq(NB,1/NB))[:,None],axis=0))
    rng=np.random.default_rng(5); ok=[]; 
    for o in sphere(40):
        da=np.sqrt(max(0,2-2*(C@o).max())); db=np.sqrt(max(0,2-2*(lam@o).max()))
        for l in (5,8,12):
            if da>.4:
                v=np.linalg.norm(F.IA(l*n*F.M,o[None])[0]); ok+=[v<=ibp(F.dA,1-F.dA@o,dev,l*n*F.M,m)*(1+1e-6)+1e-12 for m in (1,2)]
            if db>.4:
                v=np.linalg.norm(IB(l,o[None])[0]); ok+=[v<=ibp(bt,1-bt@o,dvb,l,m)*(1+1e-6)+1e-12 for m in (1,2)]
    rec(5,'integration by parts bounds hold (orders 1 and 2)',all(ok) and len(ok)>100,'%d tests'%len(ok))
    # only multiples of n M occur in B
    s=np.arange(2**15)/2**15; nM=3*7; b=beta(nM*s)/nM; t=feval(BF,nM*s); o=sphere(5)
    I=lambda j:max(np.linalg.norm((np.exp(1j*TP*j*(s-b@w))@t)/len(s)) for w in o)
    rec(5,'B has only harmonics that are multiples of n M',max(I(j) for j in range(1,64) if j%nM)<1e-10 and I(nM)>1e-2)
    # exponents with N=2K^4: low part K^(11-2p) for any p. high part N^3 K^(3-2m)=8 K^(15-2m)
    rec(5,'exponent bookkeeping: any power P is reached (exact)',all(3*4+3-2*m<=-P for P in range(1,60) for m in [(15+P+1)//2]) and all(3*m+2-4*m==2-m for m in range(1,99)))
# ---------- claim 6: consequences
def claim6():
    r=[]
    for K in (6,12,24):
        F=Finite(K,20,P=64); g=np.sqrt(np.maximum(0,2-2*max((F.dA[i::97]@L.bt[::8].T).max() for i in (0,31,64)))); dA=np.ptp(F.A,axis=0).max(); r.append((K,g,dA*K,np.ptp(beta(np.arange(512)/512),axis=0).max()))
    rec(6,'no cusp: |A\'-B\'| bounded below',min(t[1] for t in r)>0.05,'%.3f'%min(t[1] for t in r))
    rec(6,'diameter of A is of order 1/K',max(t[2] for t in r)<2*min(t[2] for t in r),' '.join('%.3f'%t[2] for t in r))
    rec(6,'diameter of B is c/(n M), so min diameter >= c/K^4 for N=2K^4',r[0][3]>0.3)

if __name__=='__main__':
    todo=[int(a) for a in sys.argv[1:]] or [1,2,3,4,5,6]; print('python',sys.version.split()[0],'numpy',np.__version__)
    for c in todo:
        try: globals()['claim%d'%c]()
        except Exception as ex: rec(c,'exception '+repr(ex),False)
    names={1:'closed outer profile around the convex hull exists for every drift direction (Lemmas 1 to 3)',2:'limiting local problem has no matching chords (Lemma 4)',
     3:'the loops are closed, unit speed and embedded at every time (Theorem A)',4:'harmonics with l n<=K are smaller than any power of K (Lemma 6)',
     5:'ingredients of the bound C_P K^-P on the power hold on samples (Lemma 7, Theorem B). Total power not evaluated',6:'no cusps and the diameter orders used in the Corollary hold on samples'}
    for c in todo: print('CLAIM %d: %s  %s'%(c,'PASS' if all(OK[c]) else 'FAIL',names[c]))
    print('The theorem itself is proved in proof.md. These are tests at moderate K.')
    sys.exit(0 if all(all(OK[c]) for c in todo) else 1)
