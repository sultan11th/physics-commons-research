"""Search for separable certificates for m = 3, k = 2 and ALL positive maps (observation of Section 8, not part of a proof).
For a rank-2 projector P on C^3 x C^n and S = diag(1,1,b), write (S x 1)P(S x 1) = phi_1 phi_1^* + phi_2 phi_2^* and use Lemma 2 for each
phi_c in its own row basis with its own weights. If N x 1 >= M (sum of the two diagonal terms of Lemma 2), then -Tr PW <= Tr N for every
positive trace-preserving map. The program minimises Tr N and compares with the target 1 + b.
Usage: python3 -I frame_certificates.py SEED n SECONDS"""
import sys, time, numpy as np
m=3
es=lambda s,*a:np.einsum(s,*a,optimize=True)
def pol(A):
  U,_,V=np.linalg.svd(A,full_matrices=False);return U@V
def dual(M,R,it):  # max Tr M rho, rho=AA*, rho_A=1
  B,D=M.shape[:2];n=D//m
  for _ in range(it):
    R=M@R+.02*R;X=R.reshape(B,m,-1);l,U=np.linalg.eigh(X@X.conj().swapaxes(1,2))
    H=(U*np.maximum(l,1e-14)[:,None,:]**-.5)@U.conj().swapaxes(1,2);R=(H@X).reshape(B,D,D)
  return R
off=1-np.eye(m)
def cells(Y,Q,E,be):
  phi=es('bpas,bcs->bcpa',Y,Q.conj());y=es('bcpj,bcpa->bcja',E.conj(),phi);r=np.exp(be[...,:,None]-be[...,None,:])*off
  return phi,y,r
def Mof(Y,Q,E,be):
  phi,y,r=cells(Y,Q,E,be);B,n=len(Y),Y.shape[2]
  S=es('bcij,bcja,bcjd->bciad',r,y,y.conj());return es('bcpi,bcqi,bciad->bpaqd',E,E.conj(),S).reshape(B,m*n,m*n)
def grad(Y,Q,E,be,rho):
  B,n=len(Y),Y.shape[2];r4=rho.reshape(B,m,n,m,n);phi,y,r=cells(Y,Q,E,be)
  rE=es('bpaqd,bcqi->bcipad',r4,E)                       # rho acting on eps_i
  K=es('bcpi,bcipad->bciad',E.conj(),rE);Ky=es('bciad,bcjd->bcija',K,y);t=es('bcja,bcija->bcij',y.conj(),Ky).real
  yy=es('bcij,bcja,bcjd->bciad',r,y.conj(),y);g1=es('bcipad,bciad->bcpi',rE,yy)
  h=es('bcij,bcija->bcja',r,Ky);gE=g1+es('bcpa,bcia->bcpi',phi.conj(),h).conj()
  gP=es('bcpj,bcja->bcpa',E,h);gQ=es('bpas,bcpa->bcs',Y.conj(),gP).conj()
  rt=r*t;return rt.sum((1,2,3)),2*gQ,2*gE,rt.sum(3)-rt.sum(2)
def optimise(P,b,L,rg,B,steps):
  n=P.shape[0]//3;bb=np.full(B,b);S=np.stack([np.ones(B),np.ones(B),bb],1);Y=S[:,:,None,None]*np.broadcast_to(P,(B,)+P.shape).reshape(B,3,n,2)
  c=lambda *s:rg.standard_normal(s)+1j*rg.standard_normal(s)
  Q=pol(c(B,L,2));E=pol(c(B,L,3,3));be=.3*rg.standard_normal((B,L,3));h=B//2
  phi=es('bpas,bcs->bcpa',Y,Q.conj());U,s,_=np.linalg.svd(phi[:h],full_matrices=True)
  s=np.concatenate([s,np.zeros(s.shape[:-1]+(3-s.shape[-1],))],-1);g=s**2+1e-4*(s**2).sum(-1,keepdims=True);E[:h]=U;a=np.minimum(1,np.sqrt((g[...,1]+g[...,2])/g[...,0]))
  be[:h]=np.log(g);be[:h,:,0]+=np.log(a);be-=be.mean(-1,keepdims=True);be=np.clip(be,-6,6)
  # a quarter of the starts: explicit solution at b = 0. Rows (V + e3), H = 2 Y_1^* Y_1, columns of the frame = eigenvectors of H
  for j in range(h,h+B//4):
    V=pol(c(2,2)) if j>h else np.eye(2);W=np.eye(3,dtype=complex);W[:2,:2]=V;yr=es('pj,pas->jas',W.conj(),P.reshape(3,n,2));A=yr[0].conj().T@yr[0];l,q=np.linalg.eigh(A)
    if L!=2:break
    Q[j]=q.conj().T;E[j]=W;r=np.sqrt(np.maximum(2*l,1e-2))        # beta_1/beta_2 = 2 l
    be[j]=np.log(np.stack([r,1/r,np.full(2,max(b,1e-3))],-1))
  x=[Q,E,be];mo=[0*q for q in x];ve=[0*q.real for q in x];R=np.broadcast_to(np.eye(3*n),(B,3*n,3*n))+.05*c(B,3*n,3*n)
  for k in range(1,steps+1):
    R=dual(Mof(Y,*x),R,5);_,*gr=grad(Y,*x,R@R.conj().swapaxes(1,2));lr=.03*(.5+.5*np.cos(np.pi*k/steps))+2e-4
    for i in range(3):
      mo[i]=.9*mo[i]+.1*gr[i];ve[i]=.98*ve[i]+.02*abs(gr[i])**2;x[i]=x[i]-lr*(mo[i]/(1-.9**k))/np.sqrt(ve[i]/(1-.98**k)+1e-10)
    x[0]=pol(x[0]);x[1]=pol(x[1]);x[2]=np.clip(x[2]-x[2].mean(-1,keepdims=True),-7,7)
  M=Mof(Y,*x);R=dual(M,R,3000);rho=R@R.conj().swapaxes(1,2)
  N=es('bpaqd,bqdra->bpr',M.reshape(B,3,n,3,n),rho.reshape(B,3,n,3,n));N=(N+N.conj().swapaxes(1,2))/2
  low=es('bij,bji->b',M,rho).real                                            # lower estimate of the best Tr N
  gap=np.linalg.eigvalsh(M-es('bpr,ad->bpard',N,np.eye(n)).reshape(B,3*n,3*n))[:,-1]
  # check that sum_c phi_c phi_c^* + M is the phase average of product vectors: the frame must resolve P_S
  phi=es('bpas,bcs->bcpa',Y,x[0].conj());PS=es('bpas,bqds->bpaqd',Y,Y.conj());err=abs(es('bcpa,bcqd->bpaqd',phi,phi.conj())-PS).max()
  return np.trace(N,axis1=1,axis2=2).real+3*np.maximum(gap,0),low,err          # N + gap*1 is feasible, so this is an upper bound
def sample(rg,n):   # projectors near two families of tight planes, and generic ones
  c=lambda *s:rg.standard_normal(s)+1j*rg.standard_normal(s);u=rg.random();sg=10**rg.uniform(-1.7,-.2);A=np.zeros((3*n,2),complex);b=rg.random()
  if u<.4:A[1,0]=1;A[n,0]=-1;A[2,1]=1;A[2*n,1]=-1
  elif u<.8:
    b=.6*b*b;U=np.linalg.qr(c(n,n))[0];f=c(n);A[:n,0]=f;A[n:2*n,0]=U@f;h=c(n);A[:n,1]=h;A[n:2*n,1]=U@h;A[2*n:,1]=c(n)*rg.random()*2
  else:sg=1;A[0,0]=1
  return np.linalg.qr(A+sg*c(3*n,2)*(rg.random((3*n,1))<.7)*np.linalg.norm(A)/3)[0],b
if __name__=='__main__':
  seed,n,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]);rg=np.random.default_rng(seed);t0=time.time();res=[];e=0
  while time.time()-t0<T:
    P,b=sample(rg,n);z=9
    for steps in (300,800,2000,4000):
      up,low,err=optimise(P,b,2,rg,16,steps);z=min(z,up.min()-1-b);e=max(e,err)
      if z<-1e-6:break
    res.append((z,b))
  a=np.array([r[0] for r in res]);i=int(a.argmax())
  print(f'seed {seed} n {n}: {len(a)} projectors, certificate with Tr N <= 1+b found for {int((a<=0).sum())}, largest (Tr N)-(1+b) = {a[i]:.2e} at b = {res[i][1]:.3f}, frame error {e:.0e}')
