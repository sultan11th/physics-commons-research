import numpy as np
from math import sqrt
def scale(y0,Cs):  # Cs list of arrays (n,m,m); returns scaled by diag at y0
    out=[];d=[]
    for C in Cs:
        s=1/np.sqrt(abs(np.tensordot(y0,C,1).diagonal())); out.append(C*s[None,:,None]*s[None,None,:]); d.append(s)
    return out,d
def ipm(y0,Cs,eq,c,mu=1.,end=1e-9,maxit=500):
    """min c.y st eq.y=eq.y0, C(y)>0, y0 strictly feasible"""
    Z=np.linalg.svd(eq[None])[2][1:]; y=y0.copy(); tot=sum(C.shape[1] for C in Cs); A=[np.tensordot(Z,C,1) for C in Cs]; cz=Z@c
    for it in range(maxit):
        g=cz/mu; H=np.zeros((len(Z),)*2)
        for C,a in zip(Cs,A):
            L=np.linalg.inv(np.linalg.cholesky(np.tensordot(y,C,1))); W=L@a@L.T; g=g-np.trace(W,axis1=1,axis2=2); W=W.reshape(len(Z),-1); H+=W@W.T
        dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
        for tr in (1.,.7,.4,.2,.1,.03,.01,.003):
            try:
                for C in Cs: np.linalg.cholesky(np.tensordot(y+1.1*tr*(dx@Z),C,1))
                st=tr;break
            except np.linalg.LinAlgError: pass
        y=y+st*(dx@Z)
        if abs(y).max()>1e6*abs(y0).max(): return None,y,0
        if dec<.5:
            if mu*tot<end: break
            mu*=.4
    X=[mu*np.linalg.inv(np.tensordot(y,C,1)) for C in Cs]
    return c@y,y,X
