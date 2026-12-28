"""Numerical search over priors with up to three shells for the smallest ratio |A^-1 beta| Q(0) / (sqrt(10/3)|b2|).
A value above 1 means the stationary point is not at mu=0. Not used in the proof."""
import numpy as np
rng=np.random.default_rng(0)
def F0(r,w,lam):
    c,s=np.cos(r),np.sin(r);E=lambda f:(w*f).sum(-1)
    C2,C4,T1,T3=E(c*c),E(c**4),E(r*s*c),E(r*s*c**3);h=1-lam;k=h*lam/4;W=lam*lam/16;H=h*h;S2=1-C2;X=C2-C4;S4=1-2*C2+C4
    a=H*C4+2*k*C2+W;b=H*S4/3+2*k*S2/3+W;x=H*X/3**.5;As=2*H*X/3+k*(C2+S2/3)+W;A2=2*H*S4/15+2*k*S2/3+W
    p1=H*T3+k*T1;p2=(H*(T1-T3)+k*T1)/3**.5;p3=.4*H*(T1-T3)+k*T1
    D=a*b-x*x;y=np.hypot((b*p1-x*p2)/D,(a*p2-x*p1)/D)
    return y*(5*A2+3*As)/((10/3)**.5*abs(p3)+1e-300)
for rmax in(np.pi/2,np.pi,8):
  best=None
  for rep in range(30):
    n=200000;m=rng.integers(1,4);r=rng.uniform(0,rmax,(n,m));w=rng.dirichlet(np.ones(m)*.6,n);lam=1/(1+np.exp(rng.uniform(-9,6,n)))
    q=F0(r,w,lam);i=q.argmin()
    if best is None or q[i]<best[0]:best=(q[i],r[i],w[i],lam[i])
  # local refinement
  q,r,w,l=best;sc=.2
  for it in range(300):
    R=np.clip(r+sc*rng.normal(size=(2000,len(r))),1e-3,rmax);W=np.abs(w*np.exp(sc*rng.normal(size=(2000,len(r)))));W/=W.sum(1,keepdims=True)
    L=1/(1+np.exp(np.log((1-l)/l)+sc*3*rng.normal(size=2000)));z=F0(R,W,L);j=z.argmin()
    if z[j]<q:q,r,w,l=z[j],R[j],W[j],L[j]
    else:sc=max(sc*.9,1e-4)
  print(round(rmax,3),'min ratio',q,'r',r,'w',w,'lam',l)
