"""Independent floating-point test. Shares no code and no lemma with verify.py. Usage: python3 -I independent_test.py CLASS SECONDS
1. Random starts U in U(6)^4, Levenberg-Marquardt on Im(U v) = 0. Each solution is a real AME tensor Phi in the class.
2. S_j = U_j^T U_j is compared with the theorem: S_j diagonal on labels 0,3,4,5, and I, X or Z type on labels 1,2.
3. Phi + noise is projected back to the real AME set (LM), then fitted by (O1,O2,O3,O4) Phi with O_j orthogonal. The misfit is reported."""
import sys, time, numpy as np
c=int(sys.argv[1]); T1=time.time()+float(sys.argv[2]); rng=np.random.default_rng(1000+c)
tab="""-12+21 -02+20 -01+10 *44 *55 *33|-01-10 +00+54 +35+43 -15-32 -23+41 -24+52|+02+20 -35+43 +00-54 -25+31 -13+42 +14+51|*34 -23-41 +13+42 *50 -11+22 *05|*53 +15-32 +25+31 +11+22 *04 *40|*45 -14+51 +24+52 *03 *30 +12+21"""
v=np.zeros((6,)*4); wd=[]
for a,row in enumerate(tab.split("|")):
  for b,s in enumerate(row.split()):
    if s[0]=="*": wd.append((a,b,int(s[1]),int(s[2])))
    else:
      for q in (s[:3],s[3:]): v[a,b,int(q[1]),int(q[2])]=1 if q[0]=="+" else -1
if c>8: wd=[tuple(map(int,x)) for x in "0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405".split()]
fl=["","0344 3505","5303","5430","5045","0533","0455","0344","","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"][c-1].split()
for x in wd: v[x]=2**.5*(-1 if "%d%d%d%d"%x in fl else 1)
v/=2**.5                                             # flattenings are orthogonal matrices
app=lambda M,t,j:np.moveaxis(np.tensordot(M,t,(1,j)),0,j)
def allapp(U,t):
  for j in range(4): t=app(U[j],t,j)
  return t
HB=[]                                                # basis of i*Hermitian
for a in range(6):
  for b in range(a+1):
    M=np.zeros((6,6),complex); M[a,b]=M[b,a]=1j; HB.append(M)
    if a!=b: M=np.zeros((6,6),complex); M[a,b]=1; M[b,a]=-1; HB.append(M)
AB=[M.real for M in HB if abs(M.real).max()>0]
def ex(X):
  w,Q=np.linalg.eigh(-1j*X); return (Q*np.exp(1j*w))@Q.conj().T
def ortho(X): 
  u,_,w=np.linalg.svd(X); return u@w
def real_search():
  U=[np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0] for _ in range(4)]; mu=1.; t=allapp(U,v); r=t.imag.ravel(); f=r@r
  for it in range(250):
    J=np.array([app(B,t,j).imag.ravel() for j in range(4) for B in HB]); H=J@J.T; g=J@r
    for _ in range(12):
      d=-np.linalg.solve(H+mu*np.eye(144),g); U2=[ex(sum(x*B for x,B in zip(d[36*j:36*j+36],HB)))@U[j] for j in range(4)]
      t2=allapp(U2,v); r2=t2.imag.ravel(); f2=r2@r2
      if f2<f: mu=max(mu/4,1e-12); break
      mu*=4
    else: return None
    U,t,r=U2,t2,r2; done=f-f2<1e-7*f and f>1e-3; f=f2
    if f<1e-24: return U,t.real
    if done: return None
  return None
PM=((0,1,2,3),(0,2,1,3),(0,3,1,2)); ID=[np.arange(1296).reshape((6,)*4).transpose(p).reshape(36,36) for p in PM]; iu=np.triu_indices(36)
def F(h): return np.concatenate([(h[I]@h[I].T-np.eye(36))[iu] for I in ID])
def project(h):
  h=h.copy(); r=F(h); mu=1e-3; f=r@r; n=len(iu[0])
  for it in range(60):
    JT=np.zeros((1296,3*n))
    for k,I in enumerate(ID):
      M=h[I]; q=np.arange(n)+k*n
      for s in range(36):
        np.add.at(JT,(I[iu[0],s],q),M[iu[1],s]); np.add.at(JT,(I[iu[1],s],q),M[iu[0],s])
    H=JT@JT.T; g=JT@r; H[np.diag_indices(1296)]+=mu*1.
    h2=h-np.linalg.solve(H,g); r2=F(h2); f2=r2@r2
    if f2<f: h,r,f=h2,r2,f2; mu=max(mu*.1,1e-10)
    else: mu*=10
    if f<1e-22 or mu>1e6: break
  return h,f
def fit(Phi,w):
  O=[np.eye(6)]*4; last=9
  for it in range(4000):
    for j in range(4):
      t=Phi
      for k in range(4):
        if k!=j: t=app(O[k],t,k)
      O[j]=ortho(np.moveaxis(w,j,0).reshape(6,-1)@np.moveaxis(t,j,0).reshape(6,-1).T)
    e=np.linalg.norm(app(O[j],t,j)-w)
    if abs(last-e)<1e-13: break
    last=e
  return e
tries=found=0; types={}; bad=0; tests=[]
while time.time()<T1:
  tries+=1; q=real_search()
  if q is None: continue
  found+=1; U,Phi=q; ty=[]
  for M in U:
    S=M.T@M; Q=[0,3,4,5]; X=S[np.ix_(Q,Q)]; Y=S[1:3,1:3]; Y=Y/np.exp(1j*np.angle(Y.ravel()[np.argmax(abs(Y).ravel()>.5)]))
    off=max(abs(X-np.diag(np.diag(X))).max(),abs(S[np.ix_(Q,[1,2])]).max()); k=[n for n,Z in (("I",np.eye(2)),("X",np.eye(2)[::-1]),("Z",np.diag([1,-1]))) if abs(Y-Z).max()<1e-5]
    ty.append(k[0] if k and off<1e-5 else "BAD")
  ty="".join(ty); types[ty]=types.get(ty,0)+1; bad+=len(set(ty))!=1 or "B" in ty
  if len(tests)<6 and time.time()<T1-15:
    noise=rng.normal(size=1296); noise*=.02*6/np.linalg.norm(noise); w,f=project(Phi.ravel()+noise); tests.append((f**.5,np.linalg.norm(w-Phi.ravel())/6,fit(Phi,w.reshape((6,)*4))/6))
print("class",c,"starts",tries,"real forms found",found,"types",types,"outside theorem",bad)
for t in tests: print("   residual %.2e  moved %.2e  misfit to O(6)^4 orbit %.3e"%t)
