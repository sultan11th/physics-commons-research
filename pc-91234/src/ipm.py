import numpy as np, scipy.sparse as sp, scipy.linalg as la, time
def ipm(c,A,b,maxit=150,tol=1e-7,reg=1e-11,verbose=False,tl=1e9,x0=None):
    """min c x s.t. A x <= b. Mehrotra predictor-corrector, dense Cholesky of A^T D A."""
    m,n=A.shape; A=A.tocsr(); At=A.T.tocsr(); t0=time.time()
    x=np.zeros(n) if x0 is None else x0.copy()
    s=np.maximum(b-A@x,1.0); z=np.ones(m)*max(1e-3,abs(c).max()/m*10)
    for it in range(maxit):
        rp=b-A@x-s; rd=-(c+At@z); mu=s@z/m
        if verbose and it%5==0: print(it,'mu %.2e rp %.2e rd %.2e obj %.6e'%(mu,abs(rp).max(),abs(rd).max(),c@x),round(time.time()-t0,1),flush=True)
        if mu<tol and abs(rp).max()<tol and abs(rd).max()<tol: break
        if time.time()-t0>tl: break
        d=z/s; M=(At@sp.diags(d)@A).toarray(); M[np.diag_indices(n)]+=reg*(1+M.diagonal())
        try: F=la.cho_factor(M,lower=True,overwrite_a=True,check_finite=False)
        except Exception: reg*=100; continue
        def step(rc):  # s dz + z ds = rc ; A dx + ds = rp ; A^T dz = rd
            # dz=(rc - z ds)/s, ds=rp-A dx -> A^T[(rc - z rp)/s + d A dx]=rd
            dx=la.cho_solve(F,rd-At@((rc-z*rp)/s),check_finite=False); ds=rp-A@dx; dz=(rc-z*ds)/s; return dx,ds,dz
        def amax(v,dv): 
            q=dv<0; return min(1.0,(-v[q]/dv[q]).min()) if q.any() else 1.0
        dx,ds,dz=step(-s*z); ap,ad=amax(s,ds),amax(z,dz)
        mua=(s+ap*ds)@(z+ad*dz)/m; sig=(mua/mu)**3
        dx,ds,dz=step(-s*z-ds*dz+sig*mu); ap,ad=.99*amax(s,ds),.99*amax(z,dz)
        x+=ap*dx; s+=ap*ds; z+=ad*dz
    return x,dict(it=it,mu=mu,rp=abs(rp).max(),viol=(A@x-b).max(),z=z,t=round(time.time()-t0,1))
