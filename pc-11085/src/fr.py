import numpy as np, ctypes, os
from scipy.optimize import minimize
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libfrsb.so')); L.frsb.restype=ctypes.c_double
dp=ctypes.POINTER(ctypes.c_double); P=lambda a:a.ctypes.data_as(dp); cd=ctypes.c_double
def herm(n):
  z,w=np.polynomial.hermite_e.hermegauss(n); return np.ascontiguousarray(z),np.ascontiguousarray(w/w.sum())
def trap(n,Z=8.5):
  # trapezoid rule for a unit Gaussian. Gauss-Hermite with 40 nodes is NOT accurate enough at high pressure
  z=np.linspace(-Z,Z,n); return np.ascontiguousarray(z),np.ascontiguousarray(np.exp(-z*z/2)/np.sqrt(2*np.pi)*(z[1]-z[0]))
zq,wq=trap(int(os.environ.get('NQ','181'))); z_,w_=herm(40); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def val(D,x,pg,eta,Dr,g,mode=0,N=500,um=12.,c=.05,rep=False):
  D=np.ascontiguousarray(D,float);x=np.ascontiguousarray(x,float);K=len(D);gx=np.zeros(K);o=np.zeros(4);R=np.zeros(2*K)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  s=L.frsb(mode,K,P(D),P(x),cd(pg),cd(eta),cd(Dr),cd(g),N,cd(um),cd(c),len(zq),P(zq),P(wq),nz,P(z2),P(wz),P(gx),P(o),P(R))
  return s,gx,o,R
def opt(D,pg,eta,Dr,g,mode=0,c0=None,N=400,c=.05,um=12.,tol=1e-10):
  """minimise S over 0<=x_0<=x_1<=... on a fixed grid D; variables: scaled increments"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*(.3 if mode==0 else .3*D[-1]**.7)
  if c0 is None: c0=np.ones(K)
  bd=[(0,None)]*K
  def fun(c_):
    x=np.cumsum(c_*sc); pen=0
    if mode==1: x=np.minimum(x,1.)
    s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); gg=gx.copy()
    if mode==1: gg[np.cumsum(c_*sc)>1]=0
    return s,np.cumsum(gg[::-1])[::-1]*sc
  r=minimize(fun,np.maximum(c0,1e-6),jac=True,method='L-BFGS-B',bounds=bd,options=dict(maxiter=3000,maxfun=4000,ftol=1e-15,gtol=tol,maxcor=30))
  x=np.cumsum(r.x*sc); 
  if mode==1:x=np.minimum(x,1.)
  return r.fun,x,r.x,r.nit
def etastar(D,pg,Dr,g,eta=.33,c0=None,**k):
  for it in range(12):
    s,x,c0,nit=opt(D,pg,eta,Dr,g,0,c0,**k); o=val(D,x,pg,eta,Dr,g,0)[2]; de=-s/o[0]; eta+=de
    if abs(de)<1e-9: break
  return eta,x,c0,val(D,x,pg,eta,Dr,g,0)
from scipy.optimize import nnls
VERB=0
def newton(D,pg,eta,Dr,g,mode=0,c0=None,N=300,c=.05,um=10.,it=80,tol=1e-9,root=False):
  """projected Newton on increments (finite-difference Hessian of the exact gradient). root=True also moves eta to S=0"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*(.3 if mode==0 else .3*D[-1]**.7)
  c_=np.ones(K) if c0 is None else np.maximum(c0,0.)
  def G(c_,eta):
    x=np.cumsum(c_*sc); s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); return s,np.cumsum(gx[::-1])[::-1]*sc,o
  s,gr,o=G(c_,eta); lam=1e-6; n=0
  for n in range(it):
    kkt=max(np.abs(np.minimum(c_,gr)).max(),abs(s) if root else 0)
    if VERB: print('   ',n,s,eta,kkt,lam)
    if kkt<tol: break
    H=np.zeros((K,K))
    for i in range(K):
      e=1e-5*(1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(G(cc,eta)[1]-gr)/e
    H=(H+H.T)/2; d=np.sqrt(np.abs(np.diag(H))+1e-14); Hn=H/d[:,None]/d
    w,Q=np.linalg.eigh(Hn); w=np.maximum(np.abs(w),1e-11)
    ok=False
    for tr in range(14):
      B=(Q*np.sqrt(w+lam)).T; rhs=B@(c_*d)-np.linalg.solve(B.T,gr/d)
      cn=nnls(B,rhs,maxiter=5000)[0]/d
      st=min(1.,(3.+3*c_.max())/max(np.abs(cn-c_).max(),1e-300)); cn=c_+st*(cn-c_)
      s2,g2,o2=G(cn,eta)
      if s2<=s+1e-13: ok=True;break
      lam=max(lam*10,1e-9)
    if not ok: break
    c_,s,gr,o=cn,s2,g2,o2; lam=max(lam/10,1e-12)
    if root:
      eta+=np.clip(-s/o[0],-.05,.05); s,gr,o=G(c_,eta)
  x=np.cumsum(c_*sc); return eta,x,c_,val(D,x,pg,eta,Dr,g,mode,N,um,c),(n,kkt)
def jroot(D,x,pg,eta,Dr,g,N=300,c=.05,um=10.):
  for _ in range(30):
    v=val(D,x,pg,eta,Dr,g,0,N,um,c); de=np.clip(-v[0]/v[2][0],-.3,.3); eta+=de
    if abs(de)<1e-13: break
  return eta,v
def jam(D,pg,Dr,g,eta=.33,c0=None,r=1.,N=300,c=.05,um=10.,it=60,tol=1e-8,mono=True):
  """minimise the root eta of H over the plateau slopes; mu_{K-1}=r/D_{K-1} is the gauge"""
  K=len(D); D=np.asarray(D,float); sc=(np.diff(np.r_[0,D**-.7]) if mono else D**-.7)*r*D[-1]**-.3*.5; sc=sc[:-1]; kw=dict(N=N,c=c,um=um)
  c_=np.ones(K-1) if c0 is None else np.maximum(c0,0.); c_=c_*min(1.,r/D[-1]/np.sum(c_*sc))
  X=lambda c_:np.r_[np.cumsum(c_*sc) if mono else c_*sc,r/D[-1]]
  def gr(v):
    gx=v[1][:-1]; return (np.cumsum(gx[::-1])[::-1] if mono else gx)*sc/-v[2][0]
  eta,v=jroot(D,X(c_),pg,eta,Dr,g,**kw); G=gr(v); lam=1e-3; n=0
  for n in range(it):
    kkt=np.abs(np.minimum(c_,G)).max()
    if VERB: print('   ',n,eta,kkt,lam)
    if kkt<tol: break
    H=np.zeros((K-1,K-1))
    for i in range(K-1):
      e=1e-4*(.1+c_[i]); cc=c_.copy(); cc[i]+=e; H[i]=(gr(val(D,X(cc),pg,eta,Dr,g,0,N,um,c))-G)/e
    H=(H+H.T)/2; d=np.sqrt(np.abs(np.diag(H))+1e-9); w,Q=np.linalg.eigh(H/d[:,None]/d); w=np.maximum(np.abs(w),1e-9); ok=False
    for tr in range(12):
      B=(Q*np.sqrt(w+lam)).T; rhs=B@(c_*d)-np.linalg.solve(B.T,G/d)
      BB=np.zeros((K,K)); BB[:-1,:-1]=B; wt=1e3; cap=r/D[-1]; BB[-1,:-1]=wt*sc/d/cap; BB[-1,-1]=wt
      cn=nnls(BB,np.r_[rhs,wt],maxiter=5000)[0][:-1]/d
      tot=np.sum(cn*sc); cn=cn*min(1.,cap/tot) if tot>0 else cn
      st=min(1.,1/max(1e-300,(np.abs(cn-c_)/(.3+.7*c_)).max())); cn=c_+st*(cn-c_)
      e2,v2=jroot(D,X(cn),pg,eta,Dr,g,**kw)
      if e2<=eta+1e-12 and np.isfinite(e2) and np.all(np.isfinite(v2[1])): ok=True;break
      lam=max(lam*10,1e-9)
    if not ok: break
    c_,eta,v=cn,e2,v2; G=gr(v); lam=max(lam/10,1e-11)
  return eta,X(c_),c_,v,(n,kkt)

def grid(Dtop,Dbot,K): return np.exp(np.linspace(np.log(Dtop),np.log(Dbot),K))
def jam2(pg,Dr,g,D,x0=None,D_0=None,r=1.,**k):
  """warm start by interpolation of (D_0,x0)"""
  K=len(D); sc=np.diff(np.r_[0,D**-.7])*r*D[-1]**-.3*.5
  if x0 is None: x=.5*r*D[-1]**-.3*D**-.7*(D<D[0]*.75)
  else: x=np.exp(np.interp(np.log(D[::-1]),np.log(D_0[::-1]),np.log(np.maximum(x0[::-1],1e-6))))[::-1]*(r/D[-1])/np.exp(np.interp(np.log(D[-1]),np.log(D_0[::-1]),np.log(x0[::-1])))
  c0=(np.diff(np.r_[0,x])/sc)[:-1]
  return jam(D,pg,Dr,g,c0=c0,r=r,**k)

def full(D,x,pg,eta,Dr,g,mode=0,N=400,c=.05,um=10.):
  """value, d/dx, d/dD, derivatives (eta,Dr,gamma^2)"""
  s,gx,o,R=val(D,x,pg,eta,Dr,g,mode,N,um,c); K=len(D); G=np.zeros(K+1); G[K]=1. if mode==0 else 0.
  dn=np.r_[D[1:],0.]; xx=np.array(x,float)
  if mode==1: xx[-1]=1.
  for l in range(K-1,-1,-1): G[l]=G[l+1]+xx[l]*(D[l]-dn[l])
  J=np.zeros(K); J[0]=(2*Dr-D[0])/G[0]**2
  for l in range(1,K): J[l]=J[l-1]+(1/G[l]-1/G[l-1])/xx[l-1]
  gd=.5*(R[K:]-J) if mode==0 else None
  if mode==1:
    # innermost plateau: E f'^2 from the stored slopes, x jumps from x_{K-2} to 1
    gd=.5*(R[K:]-J)
  dx=xx-np.r_[0,xx[:-1]]
  return s,gx,gd*dx,o,R[:K],G
def unp(p,Dr):
  k=len(p)//2; sg=1/(1+np.exp(-p[:k])); D=2*Dr*np.cumprod(sg); x=np.exp(p[k])*np.cumprod(np.r_[1,1+np.exp(p[k+1:])]); return D,x
def pack(D,x,Dr):
  r=D/np.r_[2*Dr,D[:-1]]; return np.r_[np.log(r/(1-r)),np.log(x[0]),np.log(x[1:]/x[:-1]-1)]
def krsb(pg,Dr,g,p0,eta=.33,N=460,c=.05,um=18.,it=60,tol=1e-9):
  """k-step solution in the jamming limit with free plateaus: minimises the root eta. Newton with finite-difference Hessian"""
  k=len(p0)//2
  def F(p,eta):
    D,x=unp(p,Dr)
    for _ in range(40):
      r=full(D,x,pg,eta,Dr,g,0,N,c,um); de=np.clip(-r[0]/r[3][0],-.3,.3); eta+=de
      if abs(de)<1e-13: break
    gl=grad(p,r); return eta,gl,r
  def grad(p,r):
    D,x=unp(p,Dr); sg=1/(1+np.exp(-p[:k])); tD=r[2]*D; tx=r[1]*x
    gp=np.cumsum(tD[::-1])[::-1]*(1-sg); gq=np.cumsum(tx[::-1])[::-1].copy(); gq[1:]*=1/(1+np.exp(-p[k+1:])); return np.r_[gp,gq]/-r[3][0]
  p=np.array(p0,float); eta,G,r=F(p,eta); lam=1e-3; n=0
  for n in range(it):
    if VERB: print(n,eta,np.abs(G).max(),lam)
    if np.abs(G).max()<tol: break
    H=np.array([(grad(p+1e-4*v,full(*unp(p+1e-4*v,Dr),pg,eta,Dr,g,0,N,c,um))-grad(p-1e-4*v,full(*unp(p-1e-4*v,Dr),pg,eta,Dr,g,0,N,c,um)))/2e-4 for v in np.eye(2*k)])
    H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10); ok=False
    for tr in range(15):
      dp_=-Q@((Q.T@G)/(w+lam*w.max())); dp_*=min(1,1/np.abs(dp_).max()); e2,G2,r2=F(p+dp_,eta)
      if e2<=eta+1e-13 or (np.abs(G2).max()<np.abs(G).max()*.5 and e2<eta+1e-9): ok=True;break
      lam=max(lam*8,1e-9)
    if not ok: break
    p=p+dp_; eta,G,r=e2,G2,r2; lam=max(lam/20,1e-13)
  return eta,p,r,(n,np.abs(G).max())
def split(p,Dr,j):
  """k -> k+1: split plateau layer j"""
  D,x=unp(p,Dr); k=len(D); lo=D[j+1] if j<k-1 else D[j]*.1
  if j<k-1: D2=np.insert(D,j+1,np.sqrt(D[j]*lo)); x2=np.insert(x,j+1,x[j]*1.05+.0*x[j+1]); x2[j]*=.97; 
  else: D2=np.r_[D,D[-1]*.2]; x2=np.r_[x[:-1],x[-1]*.9,x[-1]*3.]
  for i in range(1,len(x2)): x2[i]=max(x2[i],x2[i-1]*1.01)
  return pack(D2,x2,Dr)
def unpf(p,Dr):
  """finite pressure, k steps: D_0>..>D_k (D_k = Delta_EA), x_0<..<x_{k-1}<1"""
  k=(len(p)-1)//2; sg=1/(1+np.exp(-p[:k+1])); D=2*Dr*np.cumprod(sg); x=np.cumprod((1/(1+np.exp(-p[k+1:])))[::-1])[::-1]; return D,np.r_[x,1.]
def packf(D,x,Dr):
  r=D/np.r_[2*Dr,D[:-1]]; q=np.r_[x[:-1],1.]; t=q[:-1]/q[1:]; return np.r_[np.log(r/(1-r)),np.log(t/(1-t))]
def krsbf(pg,Dr,g,eta,p0,N=460,c=.05,um=18.,it=80,tol=1e-9):
  """finite pressure: minimises S at fixed (eta,Dr,gamma)"""
  k=(len(p0)-1)//2
  def F(p):
    D,x=unpf(p,Dr); r=full(D,x,pg,eta,Dr,g,1,N,c,um); sg=1/(1+np.exp(-p)); tD=r[2]*D; tx=(r[1]*x)[:-1]
    return r[0],np.r_[np.cumsum(tD[::-1])[::-1]*(1-sg[:k+1]),np.cumsum(tx)*(1-sg[k+1:])],r
  p=np.array(p0,float); s,G,r=F(p); lam=1e-3; n=0; m=len(p)
  for n in range(it):
    if np.abs(G).max()<tol: break
    H=np.array([(F(p+1e-4*v)[1]-F(p-1e-4*v)[1])/2e-4 for v in np.eye(m)]); H=(H+H.T)/2; w,Q=np.linalg.eigh(H); w=np.maximum(np.abs(w),1e-10); ok=False
    for tr in range(15):
      d=-Q@((Q.T@G)/(w+lam*w.max())); d*=min(1,1/np.abs(d).max()); s2,G2,r2=F(p+d)
      if s2<=s+1e-13 or (np.abs(G2).max()<.5*np.abs(G).max() and s2<s+1e-9): ok=True;break
      lam=max(lam*8,1e-9)
    if not ok: break
    p=p+d; s,G,r=s2,G2,r2; lam=max(lam/20,1e-13)
  return s,p,r,(n,np.abs(G).max())
