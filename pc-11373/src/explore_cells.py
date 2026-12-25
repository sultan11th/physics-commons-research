# Floating-point solver for one explicit cell: integrates the boundary streamline and computes area and R.
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize
rho=1-144*(np.arctanh(3**-.5)-3**-.5)**2
GX,GW=np.polynomial.legendre.leggauss(24)
def mk(n,P,a,c):
    P=np.array(P);a=np.array(a)
    def F(s,ph):   # U_s - i U_phi
        z=np.exp(n*(s+1j*ph)); r2=np.exp(2*s)
        v=1-2*r2/(1-r2)-c*n*z
        for p,al in zip(P,a): v=v+al*n*z/(z-p)
        return v
    def U(s,ph):
        z=np.exp(n*(s+1j*ph)); r2=np.exp(2*s)
        v=s+np.log1p(-r2)-c*z.real
        for p,al in zip(P,a): v=v+al*np.log(np.abs(z-p)/p)
        return v
    return F,U
def cell(n,P,a,c,full=False):
    F,U=mk(n,P,a,c)
    # saddle: first zero of U_s on phi=0 before P[0]
    g=lambda s:F(s,0.).real
    s1=np.log(P[0])/n
    ss=np.linspace(s1-3,s1-1e-9,400); v=g(ss); i=np.where(v<0)[0]
    if len(i)==0 or i[0]==0: return None
    s0=brentq(g,ss[i[0]-1],ss[i[0]])
    L=np.pi/n
    f=lambda t,y:[F(y[0],y[1]).real,-F(y[0],y[1]).imag]
    ev=lambda t,y:np.hypot(*f(t,y))-1e-7
    ev.terminal=True; ev.direction=-1
    e2=lambda t,y:y[0]+0.3
    e2.terminal=True
    e3=lambda t,y:np.hypot(*f(t,y))-300.
    e3.terminal=True
    e4=lambda t,y:y[1]-1e-9
    e4.terminal=True; e4.direction=-1
    sol=solve_ivp(f,[0,3e4],[s0,1e-6],method='LSODA',rtol=1e-8,atol=1e-10,events=[ev,e2,e3,e4])
    s,ph=sol.y
    if s[-1]>-0.31: return None
    # integrals. region: phi from gamma to L
    def inner(s,ph):
        h=(L-ph)/2; q=ph+h[:,None].T*0 if False else None
        x=ph[:,None]+(L-ph)[:,None]*(GX+1)/2
        S=np.repeat(s[:,None],len(GX),1); E=np.exp(U(S,x)); w=GW*(L-ph)[:,None]/2
        r2=np.exp(2*S); d=4*r2/(1-r2)**2*w   # dA curvature -1 in (s,phi)
        return np.stack([(d).sum(1),(d*E).sum(1),(d*E*E).sum(1)])
    x=s0+np.linspace(-6,0,1201); I=inner(x,np.zeros_like(x)); 
    from scipy.integrate import simpson
    T=simpson(I,x=x,axis=1)
    # along gamma: gauss per step w/ dense? use fine resample by cubic hermite
    t=sol.t; ds=F(s,ph).real; dp=-F(s,ph).imag
    m=2; gx,gw=np.polynomial.legendre.leggauss(3)
    for x,w in zip((gx+1)/2,gw/2):
        h=np.diff(t); h00=2*x**3-3*x**2+1;h10=x**3-2*x**2+x;h01=-2*x**3+3*x**2;h11=x**3-x**2
        S=h00*s[:-1]+h10*h*ds[:-1]+h01*s[1:]+h11*h*ds[1:]
        Q=h00*ph[:-1]+h10*h*dp[:-1]+h01*ph[1:]+h11*h*dp[1:]
        d00=6*x**2-6*x;d10=3*x*x-4*x+1;d11=3*x*x-2*x
        dS=d00*s[:-1]/h+d10*ds[:-1]-d00*s[1:]/h+d11*ds[1:]
        T=T+(inner(S,Q)*dS*h*w).sum(1)
    T=T*2*n
    R=1-T[1]**2/(2*np.pi*T[2])
    if full: return R-rho,T,s0,sol,T[1]/T[2]
    return R-rho,T[0]/(2*np.pi)-1,ph[-1]-L
def params(n,x):
    k=(len(x)-1)//2
    r=np.cumsum(np.exp(x[:k])); P=(r)**n
    a=np.array(x[k:2*k]); return P,a/n,np.exp(x[2*k])
def obj(x,n):
    try:
        P,a,c=params(n,x)
        if P[-1]**(1/n)>0.45 or a[0]<=0 or a.sum()<0: return 1
        r=cell(n,P,a,c)
        if r is None or abs(r[1])>1e-3 or abs(r[2])>1e-2: return 1
        return r[0]
    except Exception as e: return 1
