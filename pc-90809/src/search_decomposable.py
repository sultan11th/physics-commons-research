"""Counterexample search over decomposable maps. Usage, from inside src: python3 -I search_decomposable.py SEED m n SECONDS"""
# maximise (-sum of k lowest eig of SCS)/R_k(s) over decomposable C and s; analytic gradient
import sys,numpy as np,time,itertools
from scipy.optimize import minimize
seed,m,n,T=[int(a) for a in sys.argv[1:5]];r=np.random.default_rng(seed);d=m*n;t0=time.time()
pairs=np.array(list(itertools.combinations(range(m),2)));K=len(pairs)
pt=lambda M:M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d)
def fg(x,q,pos,k):
    X=x[:2*q*d].reshape(2,q,m,n);A=X[0]+1j*X[1];ls=x[2*q*d:];sg=.5+.5*np.tanh(ls);s=.03+sg;dsl=2*sg*(1-sg);ss=np.repeat(s,n)
    e0=1e-5*np.sum(abs(A)**2);t=np.einsum('qax,qbx->ab',A,A.conj())+e0*np.eye(m);w,U=np.linalg.eigh(t);h=(U*w**-.5)@U.conj().T
    B=np.einsum('ab,qbx->qax',h,A).reshape(q,d)
    C=B[:pos].T@B[:pos].conj()+pt(B[pos:].T@B[pos:].conj())+e0*np.kron(h@h,np.eye(n)/n);W=ss[:,None]*C*ss[None]
    l,V=np.linalg.eigh(W);V=V[:,:k];P=V@V.conj().T;F=-l[:k].sum()
    pr=s[pairs[:,0]]*s[pairs[:,1]];o=np.argsort(-pr)[:k];R=pr[o].sum()
    dR=np.zeros(m)
    for a in o: dR[pairs[a,0]]+=pr[a];dR[pairs[a,1]]+=pr[a]
    dF=-2*np.array([(l[:k]*(abs(V[i*n:(i+1)*n])**2).sum(0)).sum() for i in range(m)])
    G=-ss[:,None]*P*ss[None]
    GB=np.concatenate([B[:pos]@G.T,B[pos:]@pt(G).T]).reshape(q,m,n)
    g=np.einsum('ba,qbx->qax',h.conj(),GB);Kk=np.einsum('qax,qbx->ab',GB,A.conj());Kk=Kk+Kk.conj().T;g0=np.einsum('axbx->ab',G.reshape(m,n,m,n))/n;Kk=Kk+e0*(g0@h+h@g0)
    Kt=U.conj().T@Kk@U;q2=np.sqrt(w);L=U@(-Kt/(q2[:,None]*q2[None]*(q2[:,None]+q2[None])))@U.conj().T
    e1=1e-5*(np.trace(L).real+np.trace(g0@h@h).real);g=2*(g+np.einsum('ab,qbx->qax',L,A)+e1*A);v=F/R
    ds=(dF/R-F*dR/R**2);ds=ds*dsl/s
    # normalisation of s by its maximum does not change the ratio (both homogeneous of degree 2)
    return -v,-np.concatenate([g.real.ravel()/R,g.imag.ravel()/R,ds])
best=np.full(K+1,-9.);arg=[None]*(K+1);runs=0
x=r.normal(size=2*3*d+m);e=r.normal(size=x.size);f0,g0=fg(x,3,1,2);print('grad',round((fg(x+1e-6*e,3,1,2)[0]-fg(x-1e-6*e,3,1,2)[0])/2e-6-g0@e,7),end=' ')
while time.time()-t0<T:
    k=int(r.integers(2,K));q=int(r.integers(1,7));pos=int(r.integers(0,q+1))
    if q*n<m: continue
    x=np.concatenate([(r.normal(size=(2,q,d))*np.exp(r.normal(size=(1,q,1)))).ravel(),r.choice([.05,.3,1.])*r.normal(size=m)])
    s=minimize(fg,x,args=(q,pos,k),jac=True,method='L-BFGS-B',options={'maxiter':300});runs+=1
    if -s.fun>best[k]: best[k]=-s.fun;arg[k]=(q,pos,s.x)
print(m,n,'runs',runs,{k:float(round(best[k],6)) for k in range(2,K)},flush=True)
np.save(f'../runs/cx_{m}{n}_{seed}.npy',np.array(arg,dtype=object),allow_pickle=True)
