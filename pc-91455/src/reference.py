"""independent reference: Gauss-Legendre in theta, 4th order Rosenbrock-free RK4 on a fine grid by time marching, Simpson in phi"""
import numpy as np
from numpy.polynomial.legendre import leggauss
def ref_T(eps, N=2880):
    """tau for each eps by marching (period map secant)"""
    eps=np.atleast_1d(np.asarray(eps,float)); h=2*np.pi/N; sub=max(1,int(np.ceil(6*h/eps.min()/1.0)))
    def F(x,t): return (max(np.sin(x),0.)-t**4)/eps
    def period(t0,keep=False):
        t=t0.copy();out=[t.copy()]
        for i in range(N):
            for q in range(sub):
                H=h/sub;x=i*h+q*H; day=i<N//2
                f=(lambda x,t:(np.sin(x)-t**4)/eps) if day else (lambda x,t:-t**4/eps)
                a=f(x,t);b=f(x+H/2,t+H/2*a);c=f(x+H/2,t+H/2*b);d=f(x+H,t+H*c);t=t+H/6*(a+2*b+2*c+d)
            if keep: out.append(t.copy())
        return (t,np.array(out)) if keep else t
    t=np.minimum((eps/9.5)**(1/3.),np.pi**-.25)
    for _ in range(40):
        r=period(t)-t;d=1e-6;J=(period(t+d)-(t+d)-r)/d;t=t-r/J
        if np.abs(r/J).max()<1e-13:break
    return period(t,True)[1][:N]
def ref_F(e,b,NT=70,N=2880,kind=0):
    x,w=leggauss(NT);th=(x+1)*np.pi/4;w=w*np.pi/4;s=np.sin(th);T=ref_T(e/s**.75,N)*s**.25
    if b==0: B=T
    else: B=b/np.expm1(b/T)
    I=B@(w*s*s);h=2*np.pi/N;Q=N//4;v=np.arange(-Q,Q+1)*h;W=np.ones(2*Q+1);W[1:-1:2]=4;W[2:-1:2]=2;W*=h/3
    ii=(np.arange(N)[:,None]+np.arange(-Q,Q+1))%N;J=I[ii]
    return J@(W*np.sin(v)),J@(W*np.cos(v)),I,(th,w,s,T)
