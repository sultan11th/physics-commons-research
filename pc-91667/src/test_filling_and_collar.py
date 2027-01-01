# independent tests: (1) explicitly mollified filling, full 3D curvature by finite differences; (2) collars at several eps
# run from the folder out/: python3 src/test_filling_and_collar.py
import importlib.util,sys,numpy as np,io,contextlib
from scipy.integrate import solve_ivp,quad
bp=lambda x:np.exp(-1/(1-x*x)) if abs(x)<1 else 0.
c=quad(bp,-1,1)[0]; gx,gw=np.polynomial.legendre.leggauss(60); kw=gw*np.array([bp(x) for x in gx]); kw/=kw.sum()
d=.004
eta0=lambda r:0 if r<.25 else (5.2*(r-.25) if r<.5 else 1.6-.6*r)
S0=lambda r:0 if r<.25 else (3.05*r*r if r<.5 else .37)
# shift so that eta=0 for r<=1/4, S>=S0 near the kinks (source smoothed on a wider scale and moved outwards at 1/2, inwards at 1/4)
Gx,Gw=np.polynomial.legendre.leggauss(120)
def split(fun,pts):  # integral of a kernel-weighted function that is smooth between the points pts
    q=[-1]+sorted(p for p in pts if -1<p<1)+[1]; t=0
    for a,b in zip(q[:-1],q[1:]):
        x=(a+b)/2+(b-a)/2*Gx; t+=(b-a)/2*np.sum(Gw*np.exp(-1/(1-x*x))/c*np.array([fun(y) for y in x]))
    return t
eta=lambda r:split(lambda x:eta0(r-d+d*x),[(.25-r+d)/d,(.5-r+d)/d]) if r<.6 else eta0(r)
def S(r):
    if r>.6: return S0(r)
    s=lambda q:0 if q<.25-3.5*d/2 else (3.05*(q+3*d)**2 if q<.5+3*d else .37)
    return split(lambda x:s(r+d/2*x),[(.25-3.5*d/2-r)/(d/2),(.5+3*d-r)/(d/2)])
sol=solve_ivp(lambda r,y:[y[1],-S(r)-2*y[1]/r],[1,.07],[1,-.2],rtol=1e-12,atol=1e-14,dense_output=True,max_step=.0005,method='DOP853')
Phi=lambda r:sol.sol(r)[0]
r0=.235; f,f1=sol.sol(r0); be=-f1*r0**2; al=f-be/r0
print("mollified: M_F=",2*2**.5*al*be," b/a=",be/al," S,eta below 6/25:",S(.2399),eta(.2399))
def g(X):
    x,y,z=X; p2=x*x+y*y; r=(p2+z*z)**.5; F=2-p2*eta(r); w=np.array([-y,x,0.])  # rho^2 dphi
    return Phi(r)**4*(F*np.eye(3)+(4/F-F)/p2*np.outer(w,w))
def Rsc(X,h=2e-4):
    E=np.eye(3)*h; D=lambda G,i,X:(8*(G(X+E[i])-G(X-E[i]))-(G(X+2*E[i])-G(X-2*E[i])))/(12*h)
    def Gam(X):
        gi=np.linalg.inv(g(X)); dg=np.array([D(g,i,X) for i in range(3)])
        return .5*np.einsum('il,jlk->ijk',gi,dg)+.5*np.einsum('il,klj->ijk',gi,dg)-.5*np.einsum('il,ljk->ijk',gi,dg)
    G=Gam(X); dG=np.array([D(Gam,i,X) for i in range(3)])
    Ric=np.einsum('iijk->jk',dG)-np.einsum('kiji->jk',dG)+np.einsum('iil,ljk->jk',G,G)-np.einsum('ikl,lji->jk',G,G)
    return np.einsum('jk,jk->',np.linalg.inv(g(X)),Ric)
rng=np.random.default_rng(5); lo=9;at=None
rs=np.concatenate([rng.uniform(.25,1,120),rng.uniform(.249,.27,80),rng.uniform(.48,.53,80)])
for r in rs:
    u=rng.normal(size=3); u[2]*=rng.choice([1,.1]); u/=np.linalg.norm(u); v=Rsc(r*u)
    if v<lo: lo=v;at=(r,u[2])
print("mollified filling: min R at",len(rs),"random points in 0.249<r<1:",lo,"at r,cos=",at)
print("annulus r=.1,.2: R=",Rsc(np.array([.06,.05,.0624])),Rsc(np.array([.12,.1,.125])))
spec=importlib.util.spec_from_file_location('v','verify.py'); V=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    try: spec.loader.exec_module(V)
    except SystemExit: pass
for eps in (3e-3,1e-3,3e-4):
    B=V.build(eps); w=0;m=9;t=9
    for X in np.arange(.1,1.5,.1):
        mu,nj,j,tp,R,f=V.data(B,eps,X); w=max(w,(nj/mu).max()); m=min(m,mu.min()); t=min(t,tp.min())
    print(f"collar eps={eps}: min mu={m:.3g} max|j|/mu={w:.4f} min theta+={t:.3g}")
