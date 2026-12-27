"""Radial Euler system of the exchange-free Engel-Dreizler atom, free mass (chemical potential 0).
y = log r, g = log(r p / Z^{1/3}), psi = r * (screened potential)/Z.
  g'' + g'^2 - g' + eta (g'-1)^2 + (4 al Z^{4/3}/(3 lam f^2)) e^g (psi - r T(p)/(al Z)) = 0
  psi'' - psi' = (4/(3 pi)) e^{3g},   eta = p f'/f.
The core position s (y of the core) is an unknown, fixed by g(y_left) = -20 at y_left = s-20.
Newton, exact Jacobian by complex step with coloring, bordered banded solve."""
import numpy as np, sys
from scipy.linalg import solve_banded
C3=4/(3*np.pi)
def f2eta(lp):
    big=np.real(lp)>18; q=np.where(big,0,lp); p=np.exp(q); w=1+p*p; sq=np.sqrt(w)
    A=np.log(p+sq); A=np.where(np.abs(p)<1e-4,p-p**3/6,A); a=p/sq; b=p*p/w
    f2=a+2*b*A; d=a/w+4*b*A/w+2*b*a
    f2=np.where(big,1+2*(lp+np.log(2.)),f2); d=np.where(big,2.,d)
    tp=np.where(big,1-np.exp(-np.where(big,lp,18.)),p/(1+sq))   # T(p)/p
    return f2,d/(2*f2),tp
def theta(n,A,B):   # nodes on [0,1], spacing ~ (x+A)(1-x+B): fine near both ends
    u=np.linspace(0,1,n); G=lambda x:np.log((x+A)/(1-x+B)); g=G(0.)+(G(1.)-G(0.))*u; e=np.exp(g)
    x=(e*(1+B)-A)/(1+e); x[0]=0; x[-1]=1; return x
class Atom:
    def __init__(S,al,lam,Z,ymax,n1=800,n2=3000,A=None,B=None,sref=-10.):
        S.al,S.lam,S.Z,S.ymax=al,lam,Z,ymax; S.n1,S.n2=n1,n2
        L=ymax-sref; S.t1=np.linspace(-20,0,n1,endpoint=False); S.A=A or 8/L; S.B=B or 8/L; S.th=theta(n2,S.A,S.B); S.n=n1+n2
        S.K=4*al*Z**(4/3)/(3*lam)
    def y(S,s): return np.concatenate([S.t1+s, s+(S.ymax-s)*S.th])
    def h(S,s):   # spacings without cancellation in y
        return np.concatenate([np.full(S.n1,20./S.n1), (S.ymax-s)*np.diff(S.th)])
    def res(S,g,q,s):
        y=S.y(s); h=S.h(s); hm,hp=h[:-1],h[1:]
        def D(v): 
            a=(v[1:-1]-v[:-2])/hm; b=(v[2:]-v[1:-1])/hp
            return (a*hp+b*hm)/(hm+hp), 2*(b-a)/(hm+hp)
        g1,g2=D(g); q1,q2=D(q); gi=g[1:-1]; f2,eta,tp=f2eta(np.log(S.Z)/3+gi-y[1:-1])
        rT=S.Z**(1/3)*np.exp(gi)*tp
        R=np.zeros((S.n,2),dtype=np.result_type(g,q,s,float))
        R[1:-1,0]=g2+g1*g1-g1+eta*(g1-1)**2+S.K/f2*np.exp(gi)*(q[1:-1]-rT/(S.al*S.Z))
        R[1:-1,1]=q2-q1-C3*np.exp(3*gi)
        R[0,0]=(g[1]-g[0])/h[0]-1; R[0,1]=(q[1]-q[0])/h[0]-((q[0]+q[1])/2-1)
        gm=(g[-1]+g[-2])/2; ym=(y[-1]+y[-2])/2; qm=(q[-1]+q[-2])/2
        f2,eta,tp=f2eta(np.log(S.Z)/3+gm-ym); gp=(g[-1]-g[-2])/h[-1]
        R[-1,0]=gp/2+gp*gp-gp+eta*(gp-1)**2+S.K/f2*np.exp(gm)*(qm-S.Z**(1/3)*np.exp(gm)*tp/(S.al*S.Z))
        R[-1,1]=(q[-1]-q[-2])/h[-1]
        return R.ravel()
    def solve(S,g,q,s,it=60,tol=1e-9,verb=False):
        n=S.n; e=1e-30
        for k in range(it):
            R=S.res(g,q,s); ph=g[0]+20; nr=np.abs(R).max()
            ab=np.zeros((7,2*n))
            for c in range(3):
                for v in range(2):
                    gg=g.astype(complex); qq=q.astype(complex); (gg if v==0 else qq)[c::3]+=1j*e
                    J=S.res(gg,qq,s).imag/e
                    j=np.arange(c,n,3)
                    for di in (-1,0,1):
                        i=j+di; ok=(i>=0)&(i<n)
                        for w in range(2):
                            row=2*i[ok]+w; col=2*j[ok]+v; ab[3+row-col,col]=J[row]
            # boundary rows couple 2 nodes only; phase condition g0=-20 replaces nothing: s is the extra unknown
            Js=S.res(g,q,s+1j*e).imag/e
            X=solve_banded((3,3),ab,np.column_stack([-R,-Js]))
            ds=(-ph-X[0,0])/X[0,1]; d=X[:,0]+ds*X[:,1]
            m=max(np.abs(d).max(),abs(ds)/3); t=min(1,1.0/m) if m>0 else 1
            g=g+t*d[::2]; q=q+t*d[1::2]; s=s+t*ds
            if verb: print(k,nr,m,s)
            if not np.isfinite(m): return g,q,s,False
            if t==1 and m<tol: return g,q,s,True
        return g,q,s,False
    def mass(S,g,s):
        y=S.y(s); f=C3*np.exp(3*g); return float(np.sum(S.h(s)*(f[1:]+f[:-1])/2))
    def remesh(S,g,q,s,T):
        y=S.y(s); y2=T.y(s)
        def ip(v,ext):
            r=np.interp(y2,y,v); o=y2>y[-1]; r[o]=ext(v,y2[o]); return r
        sl=(g[-1]-g[-40])/(y[-1]-y[-40])
        return ip(g,lambda v,z:v[-1]+sl*(z-y[-1])),ip(q,lambda v,z:0*z+v[-1]),s
