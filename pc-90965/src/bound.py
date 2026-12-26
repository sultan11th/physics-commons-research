# STEP 2 (search). Reference density by a barrier method and the residual bound in floating point
import numpy as np
b=.5; pi=np.pi
def polyks(p,x): return np.cos(2*np.outer(x,np.arange(len(p))))@p
def qp(al,p,s,K,J=None,mu_end=1e-7):
    n=2*np.arange(K+1)+1; J=J or 4*K; D=len(p)
    L=4*(2*K+D+10); th=(np.arange(L)+.5)*pi/L; dt=pi/L*b*np.sin(th)
    S=np.sin(np.outer(th,n)); C=np.cos(np.outer(th,n)); ka=np.sin(th)*polyks(p,th)
    Q=(S*dt[:,None]).T@S/pi**2; T=(C*(ka*dt)[:,None]).T@C+(S*(ka*dt)[:,None]).T@S
    F2=al*Q-T; f=np.ones(K+1)+s*(S.T@(ka*dt))/pi
    tg=(np.arange(J)+.5)/J*pi/2; Sg=np.sin(np.outer(tg,n))/pi
    a=np.zeros(K+1); a[0]=4.; a[1]=0.5 if False else 0.; mu=1e-1
    fun=lambda a,mu:(f@a+a@F2@a-mu*np.log(Sg@a).sum()/J) if (Sg@a>0).all() else np.inf
    while mu>mu_end:
        for it in range(50):
            r=Sg@a; g=f+2*F2@a-mu/J*Sg.T@(1/r); H=2*F2+mu/J*(Sg.T/r**2)@Sg
            d=np.zeros(K+1); d[1:]=-np.linalg.solve(H[1:,1:],g[1:]); dec=-g@d
            if dec<1e-11: break
            st=1.; f0=fun(a,mu)
            while fun(a+st*d,mu)>f0-.1*st*dec and st>1e-10: st*=.5
            if st<=1e-10: break
            a=a+st*d
        mu/=5
    return a,f@a+a@F2@a-10/9*al
def resid(al,p,a):
    """sin^2(th)*(r+m0 - s*kappa): cosine coefficients computed on a grid; returns function r on grid"""
    K=len(a)-1; n=2*np.arange(K+1)+1; D=len(p)
    L=4*(2*K+2*D+10); th=(np.arange(L)+.5)*pi/L
    Hr=np.cos(np.outer(th,n))@a; pp=polyks(p,th); f=np.sin(th)*pp*Hr
    N=np.arange(1,2*K+1+2*D+2); fn=2/L*(np.sin(np.outer(N,th))@f)
    return N,fn
def bound(al,p,s,a,L=8000,full=False):
    K=len(a)-1; n=2*np.arange(K+1)+1
    th=(np.arange(L)+.5)*pi/2/L; dt=2*pi/2/L*b*np.sin(th)
    rho=np.sin(np.outer(th,n))@a/pi; Hr=np.cos(np.outer(th,n))@a; ka=np.sin(th)*polyks(p,th)
    N,fn=resid(al,p,a); HkH=pi*np.cos(np.outer(th,N))@fn
    r=2/np.sin(th)**2+2*al*rho+2*HkH-2*pi**2*ka*rho+s*ka
    F0=a.sum()+al*((rho**2*dt).sum()-10/9)-(ka*(Hr**2+pi**2*rho**2-s*rho)*dt).sum()
    be=al-2*pi**2*max(ka.max(),0)
    def v(m0):
        rr=r-m0; neg=np.maximum(-rr,0); return F0-(rr*rho*dt).sum()-(neg*rho*dt).sum()-(neg**2*dt).sum()/4/be
    from scipy.optimize import minimize_scalar
    c=np.median(r[(np.cos(th)<.8)]); o=minimize_scalar(lambda m:-v(m),bounds=(c-1,c+1),method='bounded',options=dict(xatol=1e-9))
    if full: return -o.fun/2/s,o.x,th,r-o.x,rho,ka,F0/2/s
    return -o.fun/2/s,o.x
