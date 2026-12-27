"""Continuation in (alpha, lambda, Z, log r_max) from the easy case alpha=lambda=1, Z=8 to the physical couplings.
usage: run_atoms.py N2 OUTDIR   (N2 = number of nodes outside the core). Writes one line and one .npz profile per target."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, time
from full_radial import Atom
N2=int(sys.argv[1]); OUT=sys.argv[2]; a,l=1/137,1/9
mk=lambda a,l,Z,lR,sg: Atom(a,l,Z,lR,n1=600,n2=N2,sref=sg)
def start():
    for s0 in (-5.7,-5.,-6.5,-4.,-3.,0.,3.):
        for cut in (4.,1.,2.):
            for tail in (4.,0.):
                S=mk(1.,1.,8.,5.,-6.); y=S.y(s0); r=np.exp(y-s0); g=np.log(r/(1+r))-np.exp(y)/cut-np.exp((y-5)/2)*tail
                try: g,q,s,ok=S.solve(g-g[0]-20,1/(1+r)-0.1*r/(1+r),s0)
                except Exception: continue
                if ok and q[-1]<0 and abs(S.mass(g,s)-1+q[-1])<.01: return S,g,q,s
    sys.exit('no start')
def path(P0,P1,S,g,q,s,ds=0.05):
    L=lambda P:np.array([np.log(P[0]),np.log(P[1]),np.log(P[2]),P[3]]); A,B=L(P0),L(P1); t=0.; prev=None
    while t<1:
        t2=min(1,t+ds); v=A+(B-A)*t2; sg=s if prev is None else s+(s-prev[1])/(t-prev[0])*(t2-t); ok=False
        T=mk(*np.exp(v[:3]),v[3],sg)
        try: G,Q,s1,ok=T.solve(g.copy(),q.copy(),sg,it=25,tol=1e-6)
        except Exception: pass
        if ok and abs(Q[-1]-q[-1])<0.05 and abs(T.mass(G,s1)-1+Q[-1])<0.01: prev=(t,s); S,g,q,s,t=T,G,Q,s1,t2; ds*=1.6
        else:
            ds/=2
            if ds<1e-4: sys.exit('stuck at fraction %g'%t)
    return S,g,q,s
X=start(); P=(1.,1.,8.,5.); t0=time.time()
for T in [(1.,1.,12.,5.),(a,l,500.,9.),(a,l,1600.,9.),(a,l,2000.,9.),(a,l,2500.,8.5),(a,l,3000.,8.),(a,l,3000.,6.8),(a,l,4000.,6.),(a,l,5000.,5.3),(a,l,7000.,4.7),(a,l,1e4,4.),(a,l,2e4,3.),(a,l,5e4,2.)]:
    S,g,q,s=X=path(P,T,*X); P=T
    print('alpha %.6g lambda %.6g Z %g alpha^3Z^2 %.4g log_r_core %.3f excess %.5f excess/Z %.6f by_quadrature %.6f [%.0fs]'%(T[0],T[1],T[2],T[0]**3*T[2]**2,s,-T[2]*q[-1],-q[-1],S.mass(g,s)-1,time.time()-t0),flush=True)
    if T[0]<1: np.savez(os.path.join(OUT,'atom_Z%d.npz'%T[2]),par=np.array(T),s=s,y=S.y(s),g=g,q=q)
