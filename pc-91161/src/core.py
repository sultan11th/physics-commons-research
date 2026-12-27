import numpy as np
TP=2*np.pi
def arclen(curve_d, npts, over=4096):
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
