"""Exploration in extended floats: scaled constants of the chain and the smallest N that passes the sufficient test. Not part of the proof."""
import numpy as np
def run(eps,al,C=None):
    lam=al+2; C=al+1 if C is None else C
    # lam p^2-1+2(lam-1)eps p+(lam-1)eps^2=C eps^2
    b=2*(lam-1)*eps; c=-1+(lam-1-C)*eps**2
    p=(-b+np.sqrt(b*b-4*lam*c))/(2*lam)
    th=np.arccos(p)/2; v=np.array([np.cos(th),np.sin(th)]);u=v*[1,-1]; om=v+eps*u
    n=np.arange(1,400001,dtype=np.longdouble)
    def F(ax,ay):
        g=lambda x,y:(x*x+y*y)**(-np.longdouble(al)/2)
        return g(ax-eps*u[0],ay-eps*u[1])+g(ax+eps*u[0],ay+eps*u[1])-2*g(ax,ay)
    A=F(n*om[0],n*om[1]);B=F(v[0]+n*om[0],v[1]+n*om[1])
    Xm=(n*np.minimum(B,0)).sum();Xp=(n*np.maximum(B,0)).sum();Y=-(n*(n-1)*np.minimum(B,0)).sum()
    J=min(A[0],1-np.hypot(*om)**-al)
    # smallest N by sufficient test
    best=None
    for N in np.unique(np.logspace(.5,5,400).astype(int)):
        m=np.minimum(n[:2*N-1],2*N-n[:2*N-1]); xm=(m*np.minimum(B[:2*N-1],0)).sum();xp=(m*np.maximum(B[:2*N-1],0)).sum()
        E=v+N*om; mono=np.hypot(*(2*E))**-al
        k=np.arange(1,N+1)[:,None]; d=2*v+(N+k-1)*om; mono+=2*(np.hypot(*d.T)**-al-np.hypot(*(d+eps*u).T)**-al).sum()
        if xm+xp+mono<0 and J>xp+mono: best=N;break
    print(f"eps{eps} al{al} C{C:.2f} slope {np.tan(th):.5f} minA n^(al+2)/e4 {float((A*n**(al+2))[:2000].min())/eps**4:.4f} lim {al*(al+1)*(5*al+6)/(6*(al+2)):.4f} X-/e3 {float(Xm)/eps**3:.4f} X+/e^(4+al) {float(Xp)/eps**(4+al):.4f} Y/e3 {float(Y)/eps**3:.4f} J {float(J):.3g} aII {eps**-al-2:.3g} N {best}")
for e in (.05,.1,.2,.3,.4,.5,.6): run(e,1)
for e in (.3,.4,.5,.6,.8): run(e,1,3);run(e,1,5)
for al in (.5,2,3,6): run(.05,al);run(.02,al)
