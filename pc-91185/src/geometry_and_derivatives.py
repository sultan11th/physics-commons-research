"""Floating point test of Lemmas 3.1 and 3.2 and of Proposition 5.3. Not part of the proof.
Part 1: random points of the strip. The ratios to the bounds in (3.2) must stay bounded as e -> 1.
Part 2: truncated system (2.2) on the real line, modes |k|<=6, with omega derivatives v and u.
Printed: sup_x of <x>^2 w n(w), <x> w n(v), and n(u)/log P at t=-T, and the distance to a more nearly parabolic ellipse."""
import numpy as np, math
from scipy.integrate import solve_ivp
rng=np.random.default_rng(5)
for eps in (1e-2,1e-3,1e-4,1e-5,1e-6):
    e=1-eps; et=math.acosh(1/e); n=400000
    xi=np.concatenate([rng.uniform(-math.pi,math.pi,n),np.clip(math.sqrt(eps)*10**rng.uniform(-4,3.5,n)*rng.choice([-1,1],n),-math.pi,math.pi)]); eta=et*(1-10**rng.uniform(-6,0,2*n)); E=xi+1j*eta
    t=eps**-1.5*(E-e*np.sin(E)); sg=eps**-1.5*(et-e*math.sinh(et)); r=(1-e*np.cos(E))/eps; nu=(1-e)/(1+e); D=np.tan(E/2)/math.sqrt(nu)
    ab=(1+nu*D*D)**3*(1+1j*D)**-5/(1-1j*D); a=(1+nu*D*D)**3*(1-1j*D)**-5/(1+1j*D)
    dr=eps**-.5*e*np.sin(E)/r; df=math.sqrt(1+e)/r**2; dab=ab*(-3*dr/r-2j*df); da=a*(-3*dr/r+2j*df)
    ok=np.abs(E-1j*et)>1e-4*math.sqrt(eps); rho=np.abs(t-1j*sg); J=1+np.abs(t); near=rho<=1
    q=[np.max((np.abs(f)/(np.where(near,rho**-p,0)+J**-m))[ok]) for f,p,m in ((ab,2.5,2),(dab,3.5,3),(a,.5,2),(da,1.5,3))]
    # Lemma 3.1: on each level Im t = tau in [0,sigma_e] the root eta(xi) lies in [0,eta_*] and Re t increases from -P/2 to P/2
    g=math.sqrt(eps)*np.sinh(np.linspace(-1,1,4001)*math.asinh(math.pi/math.sqrt(eps))); g[0],g[-1]=-math.pi,math.pi; good=True
    for fr in (0.01,0.3,0.7,0.95,0.999,1.0):
        tau=fr*(et-e*math.sinh(et)); lo=np.zeros_like(g); hi=np.full_like(g,et)
        good&=bool(np.all(et-e*np.cos(g)*math.sinh(et)>=tau*(1-1e-9)))
        for _ in range(60):
            m=(lo+hi)/2; b=m-e*np.cos(g)*np.sinh(m)<tau; lo=np.where(b,m,lo); hi=np.where(b,hi,m)
        R=(g-e*np.sin(g)*np.cosh(lo)); good&=bool(np.all(np.diff(R)>0) and abs(R[-1]-math.pi)<1e-9 and abs(R[0]+math.pi)<1e-9)
    print("e=1-%g: Lemma 3.1 level curves %s, |sigma_e-sigma|/(1-e)=%.3f, largest ratios to (3.2): %s"%(eps,"ok" if good else "FAIL",abs(sg-2*math.sqrt(2)/3)/eps," ".join("%.2f"%x for x in q)))
N=6; ks=np.arange(-N,N+1)
def solve(eps,w,T):
    e=1-eps; X=math.pi*eps**-1.5; nu=eps/(1+e)
    def coef(E):
        D=np.tan(E/2)/math.sqrt(nu); r=(1-e*math.cos(E))/eps; ph=2*math.atan(D); return r**-3*np.exp(-2j*ph),r
    ad=lambda ab:(lambda z:(z.__setitem__(N+1,.075*ab/(2j*w)),z.__setitem__(N-1,-.075*np.conj(ab)/(2j*w)),z)[2])(np.zeros(2*N+1,complex))
    E0=-math.pi; a0=-1/(( (1+e)/eps)**3)*-1
    w0=ad(a0+0j); y0=np.concatenate([w0,-w0/w,2*w0/w**2])
    def conv(p,q): return np.convolve(p,q)[N:3*N+1]
    def f(E,y):
        W,V,Q=y[:2*N+1],y[2*N+1:4*N+2],y[4*N+2:]; ab,r=coef(E); kw=ks*W;kv=ks*V;kq=ks*Q
        s=np.zeros(2*N+1,complex); s[N+1]=.075*ab; s[N-1]=.075*np.conj(ab)
        dW=-2j*w*kw+2*conv(kw,kw)+s; dV=-2j*w*kv-2j*kw+4*conv(kv,kw); dQ=-2j*w*kq-4j*kv+4*(conv(kq,kw)+conv(kv,kv))
        return np.concatenate([dW,dV,dQ])*r/math.sqrt(eps)
    from scipy.optimize import brentq
    E1=brentq(lambda E:eps**-1.5*(E-e*math.sin(E))+T,-math.pi,0)
    sol=solve_ivp(f,(E0,E1),y0,method='DOP853',rtol=1e-9,atol=1e-13); E=sol.t; x=1+np.abs(eps**-1.5*(E-e*np.sin(E))); c=np.abs(ks)
    n=lambda Y,d:(c[:,None]*np.abs(Y)*np.exp(2*c*d)[:,None]).sum(0)
    W,V,Q=sol.y[:2*N+1],sol.y[2*N+1:4*N+2],sol.y[4*N+2:]
    return (x*x*w*n(W,.5)).max(),(x*w*n(V,.25)).max(),n(Q,.125)[-1]/math.log(2*X),W[:,-1],V[:,-1]
for w in (0.3,1.0):
    ref=solve(.006,w,20.0)
    for eps in (.06,.03,.012):
        A=solve(eps,w,20.0); print("w=%g e=%g T=20: %.3f %.3f %.4f | distance to e=0.994: w %.2e, dw/domega %.2e"%(w,1-eps,A[0],A[1],A[2],abs(A[3]-ref[3])[ks!=0].sum(),abs(A[4]-ref[4])[ks!=0].sum()))
