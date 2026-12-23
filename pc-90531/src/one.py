import numpy as np
from scipy.optimize import minimize
from fns import *; from model import *
def one_copy(A,p,w,B=B0,eps=(1e-2,1e-3,1e-4,1e-5,1e-6,1e-7)):
    """primal NH: min sum_i TrR Xi^2 + ||[X1,X2]|| s.t. sum c Tr D_j Xi = sqrt(Wi) delta. returns value, alpha, Xs"""
    secs=[((1-p)*B[0],(1-p)*B[1],(1-p)*B[2]),tuple(p*x for x in A)]; sw=np.array([1,np.sqrt(w)])
    dat=[]; n0=0
    for R,D1,D2 in secs:
        S=bas(len(R))[0]; l,U=np.linalg.eigh(R); dat.append((R,S,(U*np.sqrt(l))@U.T,n0,len(S))); n0+=len(S)
    c=np.array([np.concatenate([np.tensordot(d[1],s[k],2) for d,s in zip(dat,secs)]) for k in (1,2)])
    # variables: X1 coeffs, X2 coeffs; constraint c x_i = sw_i e_i
    M=np.linalg.pinv(c); Nn=np.linalg.svd(c)[2][2:].T; x0=np.concatenate([M@np.array([1,0])*sw[0],M@np.array([0,1])*sw[1]])
    # whiten by diag of quadratic
    def full(v,e):
        val=0; g=np.zeros(2*n0)
        for R,S,s,o,n in dat:
            X=np.tensordot(v[o:o+n],S,1); Y=np.tensordot(v[n0+o:n0+o+n],S,1); K=s@(X@Y-Y@X)@s
            l,V=np.linalg.eigh(1j*K); q=np.sqrt(l*l+e*e); val+=np.sum(R*(X@X+Y@Y))+np.sum(q)
            q=np.where(q==0,1,q); H=np.real(1j*(s@((V*(l/q))@V.conj().T)@s))
            gX=(R@X+X@R)+(Y@H-H@Y).T; gY=(R@Y+Y@R)+(H@X-X@H).T
            g[o:o+n]=np.tensordot(S,(gX+gX.T)/2,2); g[n0+o:n0+o+n]=np.tensordot(S,(gY+gY.T)/2,2)
        return val,g
    k=Nn.shape[1]; h=np.zeros((n0,n0))
    for R,S,s,o,n in dat: h[o:o+n,o:o+n]=2*np.einsum('aij,jk,bki->ab',S,R,S)
    L=np.linalg.inv(np.linalg.cholesky(Nn.T@h@Nn)).T; Z=Nn@L; Z2=np.block([[Z,0*Z],[0*Z,Z]])
    u=np.zeros(2*k)
    for e in eps:
        r=minimize(lambda u:(lambda f:(f[0],Z2.T@f[1]))(full(x0+Z2@u,e)),u,jac=True,method='BFGS',options=dict(gtol=1e-10,maxiter=2000)); u=r.x
    v=x0+Z2@u; val,g=full(v,eps[-1]); val0=full(v,0.)[0]
    al=np.array([np.linalg.lstsq(c.T,g[:n0]/2,rcond=None)[0],np.linalg.lstsq(c.T,g[n0:]/2,rcond=None)[0]])
    return val0,al,v
def mi_lower(al,A,p,w,B=B0,tol=1e-9):
    f=lambda m,t:f_mi(al[0,0]*m[1]+al[0,1]*m[2],al[1,0]*m[1]+al[1,1]*m[2],m[0],iters=20,tol=t,N=100)
    b=f(B,tol)[1]; a=f(A,tol)
    return 2*(al[0,0]+al[1,1]*np.sqrt(w))-(1-p)*b-p*a[1],a
