"""Grid linear programs for C(r)=cosh(a r)M(r) at r=N+rho, compared with exp(phi(pi rho/2))."""
import sys,numpy as np
from scipy.optimize import linprog
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import phi,a
L=np.pi/3
for rho in (.25,.5,.75):
    out=[]
    for N in (3,6,9,12):
        r=N+rho; x=np.linspace(0,r,int(60*r)+1); t=np.linspace(0,np.pi,60*N+1); u=1.5*L+.5*L*np.cos(t)
        A=np.cos(np.outer(u,x))
        R=linprog(-np.ones(len(x)),A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(u)),method='highs')
        out.append((r,np.cosh(a*r)/(-R.fun)) if R.status==0 else (r,None))
    good=[(1/p,q) for p,q in out if q]
    c=np.polyfit([p for p,_ in good],[q for _,q in good],2)[-1]
    print(rho,[(p,round(q,6) if q else None) for p,q in out],'extrap %.5f'%c,'theory %.6f'%np.exp(phi(np.pi*rho/2)),flush=True)
