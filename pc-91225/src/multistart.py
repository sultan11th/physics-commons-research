import numpy as np, sys
from scipy.optimize import least_squares
from scipy.linalg import eigh
def setup(j):
    d=int(2*j+1); m=np.array([j-k for k in range(d)])
    Jp=np.zeros((d,d))
    for k in range(1,d): Jp[k-1,k]=np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    Jx=(Jp+Jp.T)/2; Vx=eigh(Jx)[1].T
    D=np.diag(np.exp(-1j*np.pi/2*m))   # Jy = Rz(pi/2) Jx Rz^-1
    return d,m,np.vstack([Vx, Vx@D.conj()])
def run(j,n,seed):
    d,m,A=setup(j); rng=np.random.default_rng(seed)
    def f(p):
        a=np.exp(1j*np.r_[0,p])/np.sqrt(d); return d*np.abs(A@a)**2-1
    def jac(p):
        a=np.exp(1j*np.r_[0,p])/np.sqrt(d); v=A@a
        return (2*d*np.real(v.conj()[:,None]*(A*(1j*a)[None,:])))[:,1:]
    out=[]
    for _ in range(n):
        r=least_squares(f,rng.uniform(0,2*np.pi,d-1),jac=jac,method='lm',xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=400)
        out.append((2*r.cost,r.x%(2*np.pi)))
    out.sort(key=lambda t:t[0]); return out,f,jac
if __name__=="__main__":
    for j,n in [(1,30),(1.5,50),(2,100),(2.5,200),(3,500),(3.5,1000),(4,6000)]:
        o,f,J=run(j,n,1); c=np.array([t[0] for t in o])
        vals,cnt=np.unique(np.round(c,7),return_counts=True)
        s=np.linalg.svd(J(o[0][1]),compute_uv=0)
        print('j',j,'min',c[0],'levels',list(zip(vals[:8],cnt[:8])),'sv',np.round(s,3),flush=True)
        if j==4:
            for t in o[:4]: print(np.round(t[1]/np.pi,6), np.round(f(t[1]),4))
