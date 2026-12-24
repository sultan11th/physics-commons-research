# Independent nonperturbative test of the final rule at D=infinity: Hirsch-Fye quantum Monte Carlo (numpy only).
# usage: python3 -I hirsch_fye.py eps U Delta beta slices sweeps seed   -> prints one line of raw estimates
import sys, numpy as np
eps,U,Del,beta=map(float,sys.argv[1:5]); L,sweeps,seed=map(int,sys.argv[5:8]); rng=np.random.default_rng(seed)
x,w=np.polynomial.legendre.leggauss(1500); th=x*np.pi/2; E0=np.tan(th)          # energies, measure rho dE
def g0(e,tau):      # <d(tau) d^*> of the free level, 0<=tau<=beta
    E=e+Del*np.tan(th)
    a=np.where(E>0,np.exp(-np.outer(tau,np.maximum(E,0)))/(1+np.exp(-beta*np.abs(E))),np.exp(np.outer(beta-tau,np.minimum(E,0)))/(1+np.exp(-beta*np.abs(E))))
    return a@(w/2)
dt=beta/L; tau=np.arange(L+1)*dt; g=g0(eps+U/2,tau)
idx=np.arange(L)[:,None]-np.arange(L)[None,:]; G0=np.where(idx>=0,g[np.abs(idx)],-g[L-np.abs(idx)])
lam=np.arccosh(np.exp(dt*U/2)); s=rng.choice([-1,1],L)
def full(sig):
    return np.linalg.solve(np.eye(L)-(G0-np.eye(L))*(np.exp(lam*sig*s)-1)[None,:],G0)
G=[full(1),full(-1)]; acc=np.zeros(L); cnt=0; bins=[]
for sw in range(sweeps):
    for i in range(L):
        v=[np.exp(-2*lam*sg*s[i])-1 for sg in (1,-1)]; r=[1+(1-G[a][i,i])*v[a] for a in (0,1)]; R=r[0]*r[1]
        if rng.random()<R/(1+R):
            for a in (0,1):
                c=G[a][:,i].copy(); c[i]-=1; G[a]+=np.outer(c*(v[a]/r[a]),G[a][i])
            s[i]=-s[i]
    if sw%50==49: G=[full(1),full(-1)]
    if sw>=sweeps//10:
        M=(G[0]+G[1])/2
        for k in range(L): acc[k]+=(np.trace(M,-k)-(np.trace(M,L-k) if k else 0))/L
        cnt+=1
gt=np.append(acc/cnt,0); gt[L]=1-gt[0]; n=gt[L]
e1=eps+U*n; ref=g0(e1,tau); d=gt-ref; wt=np.full(L+1,dt); wt[0]=wt[-1]=dt/2; S=[]
for m in range(3):
    om=(2*m+1)*np.pi/beta; Gi=1/(1j*om-e1+1j*Del)-np.sum(wt*np.exp(1j*om*tau)*d); S.append(1-2j*Del*Gi)
print(eps,U,Del,beta,L,seed,"n %.5f"%n,"S0 %.5f %.5f S1 %.5f %.5f S2 %.5f %.5f"%tuple(y for z in S for y in (z.real,z.imag)),flush=True)
