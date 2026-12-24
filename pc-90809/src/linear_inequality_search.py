# search for a violation of the linear inequality (LC) of Section 10: ratio of the two sides. usage: SEED SECONDS m n
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); m=int(sys.argv[3]); n=int(sys.argv[4]); d=m*n
def parts(z):
    H=(z[:d*d]+1j*z[d*d:2*d*d]).reshape(d,d); H=(H+H.conj().T)/2
    # remove positive diagonal parts then normalise to contraction
    for i in range(m):
        a=slice(i*n,i*n+n); e,U=np.linalg.eigh(H[a,a]); H[a,a]=(U*np.minimum(e,0)*DG)@U.conj().T
    H=H/max(np.linalg.norm(H,2),1e-12); s=np.concatenate([[1],1/(1+np.exp(-z[2*d*d:2*d*d+m-1]))]); t=1/(1+np.exp(-z[-1])); return H,s,t
def f(z,full=False):
    H,s,t=parts(z); S=np.repeat(s,n); e=np.linalg.eigvalsh(S[:,None]*H*S); L=np.maximum(e-t,0).sum()
    R=sum(np.linalg.svd(H[i*n:i*n+n,j*n:j*n+n],compute_uv=False).sum()*max(s[i]*s[j]-t,0) for i in range(m) for j in range(i))
    v=(L/R if R>1e-9 else (9. if L>1e-7 else 0.)); return (v,L,R,s,t) if full else -v
t0=time.time(); best=-9; N=0
while time.time()-t0<T0:
    DG=rng.choice([0,1]); z=np.concatenate([rng.normal(size=2*d*d),rng.normal(size=m)+1]); z[-1]-=rng.choice([2,3,5]); r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=60)); N+=1
    if -r.fun>best: best=-r.fun; o=f(r.x,True); bH=parts(r.x)[0]
print('m',m,'n',n,N,'max ratio L/R %.5f'%best,'L %.4f R %.4f'%o[1:3],'s',np.round(o[3],3),'t %.3f'%o[4],flush=True)
if n==1: print(np.round(bH,3))
