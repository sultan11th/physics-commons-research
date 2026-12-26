"""Numerical isochronal flows in the vessel  y = +-eps(sqrt(q)-(2 al/3) q^{3/2}), q=1-x^2.  (Illustration, not part of the proof.)
Map X=(x,eps*Y) from the unit disc, psi=(1-r^2)/2 times a constant is carried along, y-reflection symmetric.
Unknowns: Zernike coefficients of x and Y, the constant Jacobian j, and al. The offset x(0)=s is prescribed.
Equations: Jacobian constant, d/dtheta of the vorticity = 0, wall equation. Gauss-Newton on collocation points."""
import sys, json, numpy as np
from scipy.linalg import lstsq
from scipy.special import eval_jacobi
def rad(n,m,r):
    k=(n-m)//2; z=2*r*r-1; p=eval_jacobi(k,0,m,z); d=.5*(k+m+1)*eval_jacobi(k-1,1,m+1,z) if k else 0*r
    return r**m*p, (m*r**(m-1)*p if m else 0*r)+r**m*d*4*r
class Basis:
    def __init__(s,N):
        s.N=N; s.mx=[(n,m) for m in range(N+1) for n in range(m,N+1,2)]; s.my=[q for q in s.mx if q[1]>0]
        g=np.polynomial.legendre.leggauss(N+4)[0]; r=(g+1)/2; nt=2*N+6; t=(np.arange(nt)+.5)*np.pi/nt
        R,T=np.meshgrid(r,t,indexing='ij'); s.R=R.ravel(); s.T=T.ravel()
        s.X=s.tab(s.R,s.T,s.mx,0); s.Y=s.tab(s.R,s.T,s.my,1)
        nb=4*N+8; tb=(np.arange(nb)+.5)*np.pi/nb; o=np.ones(nb)
        s.Xb=s.tab(o,tb,s.mx,0)['v']; s.Yb=s.tab(o,tb,s.my,1)['v']
        s.X0=np.array([rad(n,0,np.zeros(1))[0][0] if m==0 else 0. for n,m in s.mx])
    def tab(s,r,t,modes,odd):
        o={k:[] for k in ('v','r','t','rt','tt','rtt','ttt')}
        for n,m in modes:
            v,d=rad(n,m,r); S,C=np.sin(m*t),np.cos(m*t)
            f=[S,m*C,-m*m*S,-m**3*C] if odd else [C,-m*S,-m*m*C,m**3*S]
            for k,x in zip(o,(v*f[0],d*f[0],v*f[1],d*f[1],v*f[2],d*f[2],v*f[3])): o[k].append(x)
        return {k:np.array(x).T for k,x in o.items()}
def wall(x,al):
    q=1-x*x; u=1-2*al/3*q
    return q*u*u, -2*x*u*u+q*2*u*(4*al/3*x), -4/3*q*q*u
def solve(B,v,eps,s=None,al=None,it=40,verbose=False):
    na,nb=len(B.mx),len(B.my); r=B.R; w=np.sqrt(r)[:,None]; X,Y=B.X,B.Y; m=len(r)
    for k in range(it):
        a,b,j,A=v[:na],v[na:na+nb],v[-2],v[-1]
        x={q:X[q]@a for q in X}; y={q:Y[q]@b for q in Y}; c=lambda u:u[:,None]
        F1=(x['r']*y['t']-x['t']*y['r'])/r-j
        J1=np.hstack([(X['r']*c(y['t'])-X['t']*c(y['r']))/c(r),(Y['t']*c(x['r'])-Y['r']*c(x['t']))/c(r),-np.ones((m,1)),np.zeros((m,1))])
        g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r
        dg=lambda M,e:(M['rtt']*c(e['t'])+M['t']*c(e['rtt'])-M['ttt']*c(e['r'])-M['r']*c(e['ttt']))/c(r)
        F2=g(x)+eps**2*g(y); J2=np.hstack([dg(X,x),eps**2*dg(Y,y),np.zeros((m,2))])
        xb,yb=B.Xb@a,B.Yb@b; h,hx,ha=wall(xb,A)
        F3=yb**2-h; J3=np.hstack([-c(hx)*B.Xb,2*c(yb)*B.Yb,np.zeros((len(xb),1)),-c(ha)])
        if s is None: F4=np.array([A-al]); J4=np.zeros((1,na+nb+2)); J4[0,-1]=1
        else: F4=np.array([B.X0@a-s]); J4=np.concatenate([B.X0,np.zeros(nb+2)])[None]
        F=np.concatenate([w[:,0]*F1,w[:,0]*F2,3*F3,10*F4]); J=np.vstack([w*J1,w*J2,3*J3,10*J4])
        if verbose: print(k,np.linalg.norm(F),v[-1],flush=True)
        d=lstsq(J,-F,cond=1e-13,lapack_driver='gelsy',check_finite=False)[0]; v=v+min(1,.3/np.abs(d).max())*d
        if np.abs(d).max()<1e-9: break
    return v,np.linalg.norm(F)/np.sqrt(len(F)),max(abs(F1).max(),abs(F2).max(),abs(F3).max())
def start(B,al):
    e=lambda M:np.array([1. if q==(1,1) else 0. for q in M]); return np.concatenate([e(B.mx),e(B.my),[1-al/2,al]])
def pad(B0,v,B1):
    na,nb=len(B0.mx),len(B0.my); d=dict(zip(B0.mx,v[:na])); f=dict(zip(B0.my,v[na:na+nb]))
    return np.concatenate([[d.get(q,0.) for q in B1.mx],[f.get(q,0.) for q in B1.my],v[-2:]])
if __name__=='__main__':
    eps=float(sys.argv[1]); N=int(sys.argv[2]); al0=float(sys.argv[3]); out=sys.argv[4]
    B=Basis(N); v=start(B,.1)
    for al in np.linspace(.1,al0,5): v,res,mx=solve(B,v,eps,al=al)
    print('sym',eps,N,al0,'res %.1e max %.1e'%(res,mx),flush=True); D={'eps':eps,'N':N,'sym':v.tolist()}
    # seed: shift by the odd kernel vector found from a small prescribed offset
    for s in [float(q) for q in sys.argv[5].split(',')]:
        v,res,mx=solve(B,v,eps,s=s); print('off s=%.2f al=%.6f res %.1e max %.1e'%(s,v[-1],res,mx),flush=True); D['off%.2f'%s]=v.tolist()
        json.dump(D,open(out,'w'))
