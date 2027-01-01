import numpy as np, ctypes, os, sys
from scipy.optimize import linprog, minimize
L_=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libpol.so')); cd=ctypes.c_double
dp=ctypes.POINTER(cd); P=lambda a:a.ctypes.data_as(dp)
z_,w_=np.polynomial.hermite_e.hermegauss(40); w_=w_/w_.sum(); Z2=np.ascontiguousarray(z_[z_>0]**2); WZ=np.ascontiguousarray(2*w_[z_>0])
def ev(D,b,s,pg,eta,Dr,g,A=7.,B=6.,H=None):
  D,b,s=[np.ascontiguousarray(a,float) for a in (D,b,s)]; L=len(D); V=np.zeros(L); S=np.zeros(L+1); t=np.zeros(1); d=np.sqrt(np.min(-np.diff(np.r_[D,0]))) 
  if H is None: H=min(.5*np.sqrt(np.min((D[:-1]-D[1:]))),.05)
  nz,z2,wz=(len(Z2),Z2,WZ) if g>0 else (1,np.zeros(1),np.ones(1))
  L_.pol(L,P(D),P(b),P(s),cd(pg),cd(eta),cd(Dr),cd(g),nz,P(z2),P(wz),cd(A),cd(B),cd(H),P(V),P(S),P(t)); return V,S,t[0]
def slacks(D,V,S,tot,Dr):
  """normalised slacks (all must be >=0)"""
  L=len(D); out=[]; T=0.
  for l in range(L-1,-1,-1):
    lo=D[l+1] if l<L-1 else 0.; s=S[l+1]
    out.append((lo+V[l]/max(s,1.)-T-V[l])/D[l]); T+=V[l]
  top=tot-T; s=S[0]; out.append((D[0]+top/max(s,1.)-T-top)/D[0]); out.append((2*Dr-tot)/(2*Dr)); return np.array(out)
def optimise(pg,Dr,g,D,eta,b,s,it=40,verb=0,free_D=True):
  """sequential LP: maximise eta subject to all slacks>=0 over (log D, logit b, log s)"""
  L=len(D); p=np.r_[np.log(D),np.log(b/(1-b)),np.log(s),eta]; n=len(p)
  def F(p):
    D=np.exp(p[:L]); b=1/(1+np.exp(-p[L:2*L])); s=np.exp(p[2*L:3*L]); 
    if D[0]>1.98*Dr or np.any(np.diff(D)>=-.02*D[1:]): return np.full(L+2,-1.)
    return slacks(D,*ev(D,b,s,pg,p[-1],Dr,g),Dr)
  def proj(p): # largest eta with slacks>=0 along eta
    lo,hi=p[-1]-.02,p[-1]+.02; q=p.copy()
    for _ in range(12):
      q[-1]=lo
      if F(q).min()>=0: break
      hi=lo; lo-=.04
    for _ in range(24):
      q[-1]=(lo+hi)/2
      if F(q).min()>=0: lo=q[-1]
      else: hi=q[-1]
    q[-1]=lo; return q
  p=proj(p); tr=.3
  for k in range(it):
    f0=F(p); J=np.array([(F(p+1e-4*v)-F(p-1e-4*v))/2e-4 for v in np.eye(n)]).T
    bd=[(-tr,tr)]*(n-1)+[(-.05,.05)]
    if not free_D: bd[:L]=[(0,0)]*L
    r=linprog(-np.eye(n)[-1],A_ub=-J,b_ub=f0,bounds=bd,method='highs')
    if r.status!=0: tr*=.5; continue
    q=proj(p+r.x)
    if q[-1]>p[-1]: 
      dd=q[-1]-p[-1]; p=q; tr=min(.5,tr*1.5)
      if verb: print('  ',k,p[-1],dd,tr,flush=True)
      if dd<1e-7: break
    else: tr*=.4
    if tr<1e-4: break
  return p[-1],np.exp(p[:L]),1/(1+np.exp(-p[L:2*L])),np.exp(p[2*L:3*L])
def init(Dr,L,Dmin,frac=.3):
  D=np.exp(np.linspace(np.log(frac*2*Dr),np.log(Dmin),L)); r=D/np.r_[D[1:],Dmin/3]; return D,1-r**-.35,.8*np.sqrt(D)
if __name__=='__main__':
  import time; pg,Dr,g,L,Dmin=[float(v) for v in sys.argv[1:6]]; L=int(L); t=time.time()
  D,b,s=init(Dr,L,Dmin); e,D,b,s=optimise(pg,Dr,g,D,.29,b,s,it=int(sys.argv[6]) if len(sys.argv)>6 else 40)
  print('POL pg',pg,'Dr',Dr,'g',g,'L',L,'eta %.6f phi %.5f'%(e,pg*np.exp(e)),'D',np.round(D,4),'b',np.round(b,3),'s',np.round(s,3),'sl',np.round(slacks(D,*ev(D,b,s,pg,e,Dr,g),Dr),5),'t%.0f'%(time.time()-t))
