# local search: minimise w1+..+wk + R_k(s) over decomposable trace-preserving maps (co-CP part, unit marginal). usage: SEED "[s1,..]" n k SECONDS
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); s=np.array(eval(sys.argv[2]),float); n=int(sys.argv[3]); k=int(sys.argv[4]); T0=float(sys.argv[5]); m=len(s); d=m*n
srt=sorted([s[i]*s[j] for i in range(m) for j in range(i)],reverse=True); R=sum(srt[:k])
def pt(M): return M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d)
def f(x,r,full=False):
    A=(x[:d*r]+1j*x[d*r:]).reshape(m,n*r); tau=A@A.conj().T; l,U=np.linalg.eigh(tau); g=l**-.5; H=(U*g)@U.conj().T; SH=s[:,None]*H
    B=(SH@A).reshape(d,r); W=pt(B@B.conj().T); w,V=np.linalg.eigh(W); q=V[:,:k]; v=w[:k].sum()
    Pg=pt(q@q.conj().T)                 # v=Tr Pg B B^*
    Y=(Pg@B).reshape(m,n*r)             # dv=2Re<Y,dB>, dB=S dH A + S H dA
    G=SH.conj().T@Y
    Z=(s[:,None]*Y)@A.conj().T          # 2Re tr(Z^* dH)
    Zu=U.conj().T@(Z+Z.conj().T)/2@U; D=l[:,None]-l[None]; F=np.where(abs(D)<1e-9*l.max(),-.5*np.minimum(l[:,None],l[None])**-1.5,(g[:,None]-g[None])/np.where(D==0,1,D))
    K=U@(F*Zu)@U.conj().T; G=G+2*K@A
    gr=2*G
    if full: return v,B,w
    return v,np.concatenate([gr.real.ravel(),gr.imag.ravel()])
if __name__=="__main__":
    t0=time.time(); best=9; N=0; r0=2; x=rng.normal(size=2*d*r0); g=f(x,r0)[1]; e=rng.normal(size=2*d*r0); ck=(f(x+1e-6*e,r0)[0]-f(x-1e-6*e,r0)[0])/2e-6-g@e
    vals=[]
    while time.time()-t0<T0:
        r=int(rng.integers(max(1,-(-m//n)),7)); q=minimize(f,rng.normal(size=2*d*r)*np.exp(.7*rng.normal(size=2*d*r)),args=(r,),jac=True,method='L-BFGS-B',options=dict(maxiter=500)); N+=1; vals.append(q.fun+R)
        if q.fun<best: best=q.fun; X=(q.x,r)
    v=np.array(vals); print(s,'n',n,'k',k,'climbs',N,'gc %.0e'%ck,'min w1+..+wk + R_k = %.7f'%(best+R),'r',X[1],'frac tight %.2f'%np.mean(v<1e-5),'eig',np.round(f(*X,True)[2][:5],4),flush=True)
