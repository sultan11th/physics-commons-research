"""sos_h.py c1..c4 lam gap OUT : minimise gamma with gamma - h(P) = sum<Q,M>, h=c.A+48 lam v^2, primal barrier"""
import sys,time,pickle,numpy as np; sys.path.insert(0,'src'); from sdp import load; from quad import Fbound,FB,Tj; from ipm2 import ipm
c=np.array([0]+[float(x) for x in sys.argv[1].split(',')]); lam=float(sys.argv[2]); gap=float(sys.argv[3]); t0=time.time()
S,_,A=load(); N=len(A); Xr=np.load('runs/Xr.npy'); bl=[]; o_=0
for _k,_w in S: n_=_w.shape[1]; bl.append(Xr[:,o_:o_+n_*n_].reshape(N,n_,n_)); o_+=n_*n_
KM=np.load('runs/K.npy'); K=541
hs=A@c+16*lam*(np.einsum('njk,j,k->n',KM,c,c)-(A@c/16)**2/3)
G=sum(b.reshape(N,-1)@b.reshape(N,-1).T for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1][:K],u[:,::-1][:,:K]
U=(u/np.sqrt(w)).T; Aop=[(U@b.reshape(N,-1)).reshape(K,*b.shape[1:]) for b in bl]; e=U@np.ones(N); f=U@hs; print('h in span:',np.abs(u@(u.T@hs)-hs).max()); ns=[b.shape[1] for b in bl]; NT=sum(ns)
trv=U@sum(np.trace(b,axis1=1,axis2=2) for b in bl); del bl
SH=float(sys.argv[6]) if len(sys.argv)>6 else 0.; f=f+SH*trv   # Q = Q' + SH*I with Q' >= 0
AQ=lambda Q: sum(a.reshape(K,-1)@q.ravel() for a,q in zip(Aop,Q))
def proj(Q,g): r=g*e-f-AQ(Q); return [q+np.tensordot(r,a,1) for q,a in zip(Q,Aop)]
mn=lambda Q: min(np.linalg.eigvalsh(q)[0] for q in Q)
def ok(Q):
    try: [np.linalg.cholesky(q) for q in Q]; return True
    except np.linalg.LinAlgError: return False
# start
h1=np.linalg.svd(e[None])[2][1:]; tt=1e-4
X,y,Z,p,d=ipm([np.tensordot(h1,a,1) for a in Aop],-h1@(f+tt*trv),[np.eye(n) for n in ns],iters=14,log=lambda *a,**k:None)
Q=[x+tt*np.eye(len(x)) for x in X]; g=(e@(AQ(Q)+f))/(e@e); Q=proj(Q,g)
while not ok(Q): Q=[q+1e-4*np.eye(len(q)) for q in Q]; g=(e@(AQ(Q)+f))/(e@e); Q=proj(Q,g); print('.',end='')
print('start',g,mn(Q),round(time.time()-t0),flush=True)
def newton(Q,g,tau):
    SS=np.zeros((K,K)); Ls=[np.linalg.cholesky(q) for q in Q]
    for a,L in zip(Aop,Ls): B=(L.T@a@L).reshape(K,-1); SS+=B@B.T
    s=AQ(Q); cf=np.linalg.cholesky(SS); so=lambda x: np.linalg.solve(cf.T,np.linalg.solve(cf,x)); se,sq=so(e),so(s)
    dg=(e@sq-tau)/(e@se); y=dg*se-sq; dQ=[];dec=0
    for a,q,L in zip(Aop,Q,Ls):
        R=np.eye(len(q))+L.T@np.tensordot(y,a,1)@L; dec+=np.sum(R*R); d=L@R@L.T; dQ.append((d+d.T)/2)
    return dQ,dg,dec**.5
tau=NT/max(.02,g-12.70); it=0
while time.time()-t0<float(sys.argv[5]):
    dQ,dg,dec=newton(Q,g,tau); b=1.
    if dec>.5:
        while not ok([q+1.03*b*d for q,d in zip(Q,dQ)]): b*=.75
    Q=proj([q+b*d for q,d in zip(Q,dQ)],g+b*dg); g+=b*dg; it+=1
    if it%12==0: print(it,'g %.7f gap %.1e dec %.1e b %.2f min %.1e'%(g,NT/tau,dec,b,mn(Q)),'delta %.4e'%(FB-Fbound(g,c,lam)),round(time.time()-t0),flush=True)
    if dec<.5:
        if NT/tau<=gap: break
        tau=min(tau*2.5,NT/gap)
print('FINAL c',c,'lam',lam,'g',g,'central gap',NT/tau,'min eig',mn(Q),'dec',dec,'DELTA %.5e'%(FB-Fbound(g,c,lam)),'margin c.T-g',c@Tj(FB)-g,'t',round(time.time()-t0))
Q=[q+SH*np.eye(len(q)) for q in Q]; print('SHIFTED min eig',mn(Q),'g %.10f'%g)
pickle.dump((c,lam,S,Q,g),open(sys.argv[4],'wb'))
