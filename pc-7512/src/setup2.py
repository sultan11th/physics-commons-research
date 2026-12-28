import numpy as np
def setup(d,zmax=None,n=1500):
    """high accuracy h_d on grid z=log(c/a) by Gauss-Legendre panels; returns a,c,w,g,om,h,hp"""
    if zmax is None: zmax=60+6*d
    b=1/(d-1)
    # panels: fine near 0..20, coarser after
    ed=np.unique(np.concatenate([np.linspace(0,12,n),np.linspace(12,40,n//3),np.linspace(40,zmax,n//3)]))
    x,wt=np.polynomial.legendre.leggauss(8)
    def fn(z):
        a=1/(1+np.exp(z)); lc=-np.log1p(np.exp(-z)); la=-z+lc
        S=np.exp((1+b)*la)+np.exp((1+b)*lc)
        N1=np.expm1(np.log(S))
        lw=(1-d)*np.log(S)
        return a,la,lc,lw,(np.exp(b*lc)-np.exp(b*la))/(2*S)
    hh=(ed[1:]-ed[:-1])/2; mid=(ed[1:]+ed[:-1])/2
    Z=mid[:,None]+hh[:,None]*x[None,:]
    a,la,lc,lw,g=fn(Z); lW=(la+lc)*d/2
    a0,la0,lc0,lw0,g0=fn(ed); lW0=(la0+lc0)*d/2
    om=1+ (np.exp(lW-lW0[0])*np.expm1(lw)*wt).sum(1)@hh/((np.exp(lW-lW0[0])*wt).sum(1)@hh)
    f=(om-1)-np.expm1(lw)
    I=(np.exp(lW-lW0[:-1,None])*f*wt).sum(1)*hh
    H=np.zeros(len(ed)); H[-1]=2/d*(om-1)
    for i in range(len(ed)-2,-1,-1): H[i]=I[i]+H[i+1]*np.exp(lW0[i+1]-lW0[i])
    h=H*d/2; c0=1-a0
    hp=(om-1-np.expm1(lw0)-(1-2*a0)*h)*d/(2*a0*c0)
    # small a: use direct series limit when cancellation is bad
    bad=a0<1e-7
    if bad.any():
        # h'(a) = [om-w-t h] d/(2ac); expand: h' solves h'(1+2/d)=2h-w' at leading order
        hp[bad]=(2*h[bad]-2*d*g0[bad]*np.exp(lw0[bad]))/(1+2/d)
    return a0,c0,np.exp(lw0),g0,om,h,hp
