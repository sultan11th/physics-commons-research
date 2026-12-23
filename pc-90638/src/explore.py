import numpy as np, sys
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh
P2=2*np.pi**2
def kern(m,k,x,u,y,v):
    a_=1/(m+1); lam=2*a_
    s=np.exp(x);t=np.exp(y)
    A=s*s+t*t+1+lam*(s*u+t*v+s*t*u*v); B=lam*s*t*np.sqrt((1-u*u)*(1-v*v))
    r=np.sqrt(A*A-B*B)
    return -2*np.pi/r*(-B/(A+r))**k
def ell(m,x,u):
    a=1/(m+1); return P2*np.sqrt((1-a*a)*2*np.cosh(x)+2*a*(1-a)*u)   # L=(sq)^{1/2} ell
def grid(W,h,nu):
    n=int(round(W/h)); x=h*np.arange(-n,n+1); u,w=np.polynomial.legendre.leggauss(nu)
    X,U=np.meshgrid(x,u,indexing='ij'); Wt=np.broadcast_to(h*w,X.shape)
    return x,u,X.ravel(),U.ravel(),Wt.ravel(),len(x),nu
def nu21(m):
    a=1/(m+1); # 2+1, l=1: kernel int u/(s^2+t^2+lam s t u), critical power
    y=np.linspace(-40,40,8001);u,w=np.polynomial.legendre.leggauss(60)
    I=sum(wi*ui/(2*np.cosh(y)+2*a*ui) for ui,wi in zip(u,w)).sum()*(y[1]-y[0])*2*np.pi
    return -I/(P2*np.sqrt(1-a*a))
def oneplus(m,W=24,h=.15,nu=16,it=400):
    x,u,X,U,Wt,nx,n=grid(W,h,nu)
    K=kern(m,1,X[:,None],U[:,None],X[None],U[None])*np.exp(1.25*(X[:,None]+X[None]))*Wt[None]
    l=ell(m,X,U); H=np.exp(-.25*abs(X))*np.sqrt(1-U*U)
    for i in range(it):
        g=K@H; N=(g.reshape(nx,n)+g.reshape(nx,n)[::-1]).ravel()/l
        nuv=(N@H)/(H@H); H=N/np.linalg.norm(N)
    return nuv,x,u,H.reshape(nx,n),(g/(l*H*np.linalg.norm(N))).reshape(nx,n)
if __name__=="__main__":
    for m in (.0735,.0747,.075,.077,.08,.1):
        r=oneplus(m,h=.2,it=300); print(m,nu21(m),r[0],flush=True)
