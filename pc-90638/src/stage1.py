# shifted frame, q=1. eta=(1+Y/sqrt(1+Y^2))/2, Y=sum c_ij tau^(2i+1) u^j, tau=(s-q)/(s+q), u=cos(s,q) (unshifted)
import numpy as np, sys, json
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, LinearOperator
m=float(sys.argv[1]); W=float(sys.argv[2]); h=float(sys.argv[3]); nu=int(sys.argv[4]); I=int(sys.argv[5]); J=int(sys.argv[6]); out=sys.argv[7]
a=1/(m+1); Ash=1/(m+2); lam=2*a; C=(1-a)*(1+Ash); P2=2*np.pi**2
nx=int(round(W/h)); x=h*np.arange(-nx,nx+1)
gu,gw=np.polynomial.legendre.leggauss(nu)
gu=np.r_[-(gu+1)[::-1]/2,(gu+1)/2]; gw=np.r_[gw[::-1],gw]/2; n2=2*nu
X,U=np.meshgrid(x,gu,indexing='ij'); X=X.ravel();U=U.ravel();Wt=np.broadcast_to(h*gw,(len(x),n2)).ravel()
s=np.exp(X); L=P2*np.sqrt((1-a*a)*s*s+C)
def feats(s,U):
    z=s*U-Ash; r=np.sqrt(s*s*(1-U*U)+z*z); t=(r-1)/(r+1); u=z/r
    return np.array([t**(2*i+1)*u**j for i in range(I) for j in range(J)])
F=feats(s,U)
def G(k,sg=1):
    S=s[:,None];T=s[None];A=S*S+T*T+C+sg*lam*S*T*U[:,None]*U[None];B=lam*S*T*np.sqrt((1-U[:,None]**2)*(1-U[None]**2))
    r=np.sqrt(A*A-B*B); return 2*np.pi/r*(-B/(A+r))**k
e=np.exp(1.5*X)*np.sqrt(Wt/L); mu=np.exp(1.5*X)*np.sqrt(Wt)
E=e[:,None]*e[None]; K0=-G(0)*E; K1=-G(1)*E
def top(M,d,v0=None):
    w,V=eigsh(LinearOperator(M.shape,matvec=lambda v:d*(M@(d*v.ravel()))),k=1,which='LA',tol=1e-9,v0=v0); return w[0],V[:,0]
def eta(c): Y=c@F; R=np.sqrt(1+Y*Y); return .5*(1+Y/R), .5/R**3
if __name__=="__main__":
    st={};best=[9]
    def obj(c):
        E_,dE=eta(c); E_=np.maximum(E_,1e-12); l=[];g=[]
        for k,M in ((0,K0),(1,K1)):
            q,v=top(M,1/np.sqrt(E_),st.get(k)); st[k]=v; l.append(q); g.append(-q*(F@(v*v*dE/E_)))
        l=np.array(l);mx=l.max();w=np.exp(800*(l-mx))
        if mx<best[0]: best[:]=[mx,c.copy(),l]
        return mx+np.log(w.sum())/800,(w[0]*g[0]+w[1]*g[1])/w.sum()
    c=np.zeros(I*J); c[0]=1.5; c[1]=-.5;c[2]=1; c[J]=1
    if len(sys.argv)>8:
        o=json.load(open(sys.argv[8])); c=np.zeros((I,J)); cc=np.array(o['c']); c[:cc.shape[0],:cc.shape[1]]=cc; c=c.ravel()
    r=minimize(obj,c,jac=True,method='BFGS',options=dict(maxiter=120))
    c=best[1]; print(best[0],best[2],r.nit); print(np.round(c.reshape(I,J),3).tolist())
    E_,_=eta(c); print("min eta",E_.min(),"k2,k3",[round(top(abs(G(k))*E,1/np.sqrt(E_))[0],4) for k in (2,3)])
    json.dump(dict(m=m,c=c.reshape(I,J).tolist(),l=best[2].tolist()),open(out,'w'))
