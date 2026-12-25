"""Finite volumes for the wheel domain on half a sector 0<theta<pi/N, in (s=log r, theta). Independent of the proof.
usage: python3 -I wheel_fv.py"""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve
RHO=1-144*(np.arctanh(3**-.5)-3**-.5)**2
m=lambda s:2/np.expm1(-2*s)                    # 2 r^2/(1-r^2)
s_of=lambda M:.5*np.log(M/(M+2))
def params(m0,m1,beta): return (1-m0-beta*(m1-m0))/(1-beta)+m1   # m2
def limit(m0,m1,beta,K=4000):
    """1 - I1^2/I2 for the radial profile v, plain quadrature in m."""
    m2=params(m0,m1,beta); x,w=np.polynomial.legendre.leggauss(60)
    def piece(A,B,lam,flux,v0):
        # v(m) with dv/dm = flux(m)/(m(m+2)); integrate v by gauss from A
        q=A+(B-A)*(x+1)/2; W=w*(B-A)/2
        def V(M): y=A+(M-A)*(x+1)/2; return v0+np.sum(w*(M-A)/2*flux(y)/(y*(y+2)))
        v=np.array([V(M) for M in q]); return v,W*lam,V(B)
    q=m0*(x+1)/2; r=np.exp(s_of(q)); v=np.log(r)+np.log(1-r*r); W=w*m0/2
    r0=np.exp(s_of(m0)); v0=np.log(r0)+np.log(1-r0*r0)
    P=[(v,W)]
    # split the spokes geometrically (the profile varies like log r)
    e=np.geomspace(m0,m1,30)
    for A,B in zip(e[:-1],e[1:]):
        a,b,v0=piece(A,B,beta,lambda y:(1-m0-beta*(y-m0))/beta,v0); P.append((a,b))
    a,b,v0=piece(m1,m2,1-beta,lambda y:m2-y,v0); P.append((a,b))
    v=np.concatenate([p[0] for p in P])-v0; W=np.concatenate([p[1] for p in P])
    return 1-np.sum(W*np.exp(v))**2/np.sum(W*np.exp(2*v)), W.sum()
def solve(N,m0,m1,beta,k=1,smin=-9.):
    """k refines. theta cells: nb in the spoke, nr in the room, nb behind the wall."""
    m2=params(m0,m1,beta); s0,s1,s2=map(s_of,(m0,m1,m2)); L=np.pi/N
    nb=4*k; nr=16*k
    te=np.concatenate([np.linspace(0,beta,nb+1),beta+(1-2*beta)*(1-np.cos(np.linspace(0,np.pi,nr+1)[1:]))/2,1-beta+np.linspace(0,beta,nb+1)[1:]])*L
    h=beta*L/nb
    def graded(a,b,fa,fb):                       # small cells at the ends flagged, growth 1.15
        l=b-a; pts=[0.]; d=h
        half=l/2 if (fa and fb) else l
        while pts[-1]<half: pts.append(pts[-1]+d); d=min(d*(1+.15/k),.02/k*max(1,1))
        x=np.array(pts)*half/pts[-1]
        if fa and fb: x=np.concatenate([x,l-x[::-1][1:]])
        elif fb: x=l-x[::-1]
        return a+x
    se=np.concatenate([graded(smin,s0,0,1),graded(s0,s1,1,1)[1:],graded(s1,s2,1,0)[1:]])
    ns,nt=len(se)-1,len(te)-1; sc=(se[1:]+se[:-1])/2; tc=(te[1:]+te[:-1])/2; ds=np.diff(se); dt=np.diff(te)
    act=np.zeros((ns,nt),bool)
    act[sc<s0]=True; act[(sc>s0)&(sc<s1)]=tc<beta*L; act[sc>s1]=tc<(1-beta)*L
    idx=-np.ones((ns,nt),int); idx[act]=np.arange(act.sum()); M=act.sum()
    area=np.diff(m(se))[:,None]*dt[None,:]       # exact cell areas
    rhs=area[act].copy()
    rhs[idx[0]]-= (1-m(se[0]))*dt                # flux entering through s=smin (radial there)
    I,J,V=[],[],[]
    A=act[1:]&act[:-1]; i,j=np.where(A); g=dt[j]/(sc[i+1]-sc[i]); p,q=idx[i,j],idx[i+1,j]
    I+=[p,q,p,q];J+=[p,q,q,p];V+=[g,g,-g,-g]
    A=act[:,1:]&act[:,:-1]; i,j=np.where(A); g=ds[i]/(tc[j+1]-tc[j]); p,q=idx[i,j],idx[i,j+1]
    I+=[p,q,p,q];J+=[p,q,q,p];V+=[g,g,-g,-g]
    K=sp.csr_matrix((np.concatenate(V),(np.concatenate(I),np.concatenate(J))),shape=(M,M))
    # K u = -rhs' : div flux = -area. sum(rhs) should be 0
    res=rhs.sum(); u=np.zeros(M); u[1:]=spsolve(K[1:,1:].tocsc(),rhs[1:])
    u-=u.max(); w=area[act]; X=np.exp(u)
    return 1-(w@X)**2/(w.sum()*(w@(X*X))), w.sum()/L, res, M
if __name__=="__main__":
    print("rho*",RHO)
    for m0,m1,beta in ((.02,.5,.1),(.01,2,.05),(.002,5,.01)):
        print("m0,m1,beta",m0,m1,beta,"limit",limit(m0,m1,beta),"bound",16/m1**4+m0+beta*m1)
        for N in (8,32,128,512):
            print("  N",N,[tuple(float("%.6g"%x) for x in solve(N,m0,m1,beta,k)) for k in (1,2)])
