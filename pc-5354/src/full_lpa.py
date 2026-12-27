# full-potential LPA (order-n expansion about the minimum), Litim, N=4: spectrum of Q=x.L.grad/2 - tr A hess in harmonic sectors l
import numpy as np
from numpy.polynomial import polynomial as Po
from scipy.optimize import fsolve
c=1/(6*np.pi**2)
def tm(a,n): return np.concatenate([a,np.zeros(n+1)])[:n+1]
def mu(a,b,n): return tm(np.convolve(a,b),n)
def inv(a,n):
    r=np.zeros(n+1); r[0]=1/a[0]
    for k in range(1,n+1): r[k]=-sum(a[i]*r[k-i] for i in range(1,k+1))/a[0]
    return r
def run(n,seed=None):
    X=lambda ka:tm(np.array([ka,1.]),n)
    def parts(z):
        ka=z[0]; v=np.concatenate([[0,0],z[1:]])         # v coefficients 0..n+1 in (x-ka), v'(ka)=0
        v1=Po.polyder(v); v2=Po.polyder(v,2); v1=tm(v1,n); v2=tm(v2,n)
        gt=inv(tm(np.array([1.]),n)+v1,n); gl=inv(tm(np.array([1.]),n)+v1+2*mu(X(ka),v2,n),n); return v1,v2,gt,gl
    def eq(z):
        v1,v2,gt,gl=parts(z); v=np.concatenate([[0,0],z[1:]]); r=-3*tm(v,n)+mu(X(z[0]),v1,n)+c*(3*gt+gl); return r[1:]
    best=None
    if seed is None:
        for ka in np.linspace(.03,.12,10):
            for l in (1.5,3,5,8):
                for w in (2,10):
                    z0=np.zeros(n); z0[0]=ka; z0[1]=l/2; z0[2]=w/6
                    z,i,ok,_=fsolve(eq,z0,full_output=True)
                    if ok==1 and abs(eq(z)).max()<1e-9 and z[0]>.01 and z[1]>.1: best=z
    else:
        best=fsolve(eq,np.concatenate([seed,np.zeros(n-len(seed))]),xtol=1e-13); assert abs(eq(best)).max()<1e-7
    z=best; v1,v2,gt,gl=parts(z); ka=z[0]; At=c*mu(gt,gt,n); Al=c*mu(gl,gl,n)
    # (Al-At)/x : exact series, Al-At = c (gl-gt)(gl+gt) = -c 2x v2 gl gt (gl+gt)
    Dx=-2*c*mu(mu(v2,mu(gl,gt,n),n),gl+gt,n)
    ev={}
    m=max(n-2,1)
    for l in (0,2,4):
        M=np.zeros((m+1,m+1))
        for j in range(m+1):
            g=np.zeros(m+3); g[j]=1; g1=tm(Po.polyder(g),n); g2=tm(Po.polyder(g,2),n); g=tm(g,n); x=X(ka)
            # f=r^l g: L.grad f/2=(l g+2x g')/2 ; f_rr/r^l = l(l-1)g/r2+(2l+1)g'+2x g'' ; f_r/(r r^l)=l g/r2+g'
            q=(l*g+2*mu(x,g1,n))/2-mu(Al,(2*l+1)*g1+2*mu(x,g2,n),n)-3*mu(At,g1,n)-l*(l-1)*mu(Dx,g,n)/2
            M[:,j]=q[:m+1]
        w=np.linalg.eigvals(M); ev[l]=w[np.argsort(w.real)][:4]
    return ka,ev,z
if __name__=='__main__':
    sd=None
    for n in range(3,15):
        ka,ev,sd=run(n,sd); print(n,ka,{l:np.round(a,4) for l,a in ev.items()})
