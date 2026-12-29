import numpy as np
from math import sqrt
from scipy.linalg import solve_triangular
def ipm2(A0,A,c,z=None,mu=1.,end=1e-9,fac=.2,maxit=400,log=False):
    """min c.z, A0+sum z A >=0, start z feasible. returns val,z,X(dual),mu*tot"""
    n=len(c); z=np.zeros(n) if z is None else z; tot=sum(a.shape[0] for a in A0)
    S=[a0+np.tensordot(z,a,1) for a0,a in zip(A0,A)]
    for it in range(maxit):
        g=c/mu; J=[]; Ls=[]
        for s,a in zip(S,A):
            L=np.linalg.inv(np.linalg.cholesky(s)); W=L@a@L.T; Ls.append(L); g=g-np.trace(W,axis1=1,axis2=2); J.append(W.reshape(n,-1))
        J=np.concatenate(J,1).T  # least squares form: min |J dx|^2/2+g dx
        Qr,R=np.linalg.qr(J); u=solve_triangular(R,-g,trans='T'); dx=solve_triangular(R,u); dec=np.linalg.norm(u)
        dS=[np.tensordot(dx,a,1) for a in A]; mx=max(np.linalg.eigvalsh(-(L@d@L.T))[-1] for L,d in zip(Ls,dS)); st=1. if mx<=0 else min(1.,.9/mx)
        if dec<.1: st=1. if mx<.95 else .9/mx
        z=z+st*dx; S=[s+st*d for s,d in zip(S,dS)]
        if dec<.7:
            if mu*tot<end: break
            mu*=fac
    X=[]
    for s,a in zip(S,A): X.append(mu*np.linalg.inv(s))
    return c@z,z,X,mu*tot,it
