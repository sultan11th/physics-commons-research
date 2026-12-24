"""Counterexample search over filtered Choi-type and Breuer-Hall maps, m = n. Usage: python3 -I search_nondecomposable.py SEED m"""
import sys,numpy as np,time
seed,m,T=int(sys.argv[1]),int(sys.argv[2]),50;r=np.random.default_rng(seed);t0=time.time();n=m
cg=lambda *s:r.normal(size=s)+1j*r.normal(size=s)
def base(kind):
    C=np.zeros((n,m,n,m),complex).transpose(1,0,3,2)*0;C=np.zeros((m,n,m,n),complex)
    if kind=='BH':   # Tr X - X - U X^T U*, U antisymmetric unitary (m even)
        U=np.zeros((m,m));
        for i in range(0,m,2): U[i,i+1]=1;U[i+1,i]=-1
        for i in range(m):
            for j in range(m):
                E=np.zeros((m,m));E[i,j]=1;C[i,:,j,:]=(i==j)*np.eye(m)-E-U@E.T@U.T
    else:            # Choi type tau_{m,q}: (m-q)eps(X)+sum_{p<=q} eps(S^p X S^p*) - X, q=1..m-2
        q=int(kind)
        for i in range(m):
            for j in range(m):
                E=np.zeros((m,m));E[i,j]=1;D=np.zeros((m,m))
                if i==j:
                    D[i,i]+=m-q
                    for p in range(1,q+1): D[(i+p)%m,(i+p)%m]+=1
                C[i,:,j,:]=D-E
    return C
kinds=[str(q) for q in range(1,m-1)]+(['BH'] if m%2==0 else [])
B={k:base(k) for k in kinds}
for k in kinds:   # sanity: positivity on random product vectors
    x=cg(20000,m);y=cg(20000,n);v=np.einsum('ai,ap,ipjq,aj,aq->a',x.conj(),y.conj(),B[k],x,y,optimize=True).real;assert v.min()>-1e-9,k
pairs=[(i,j) for i in range(m) for j in range(i)];K=len(pairs)
def ratios(k,X,Y,g,s):
    C=np.einsum('ab,pq,bqcr,dc,er->apde',X,Y,B[k],X.conj(),Y.conj(),optimize=True)+0j
    if g is not None: C=C+np.einsum('ajp,aiq->ipjq',g,g.conj())
    if CHK:
        x=cg(4000,m);y=cg(4000,n);assert np.einsum('ai,ap,ipjq,aj,aq->a',x.conj(),y.conj(),C,x,y,optimize=True).real.min()>-1e-8
    t=np.einsum('ipjp->ij',C);l,U=np.linalg.eigh(t);
    if l[0]<1e-7*l[-1]: return np.zeros(K)
    R=np.diag(s)@U.conj().T@np.diag(l**-.5)@U.conj().T if False else np.diag(s)@(U@np.diag(l**-.5)@U.conj().T)
    W=np.einsum('ab,bpcq,dc->apdq',R,C,R.conj()).reshape(m*n,m*n);w=np.linalg.eigvalsh(W)[:K]
    pr=np.sort([s[i]*s[j] for i,j in pairs])[::-1];return -np.cumsum(w)/np.cumsum(pr)
best=np.zeros(K);cnt=0;CHK=False
while time.time()-t0<T:
    k=kinds[r.integers(len(kinds))];tgt=r.integers(K);z=[cg(m,m),cg(n,n),cg(r.integers(1,3),m,n)*r.choice([0,.1,.5]),r.uniform(.05,1,m)]
    if r.random()<.5: z[0]=np.eye(m)+.2*z[0];z[1]=np.eye(n)+.2*z[1]
    f=lambda z:ratios(k,z[0],z[1],z[2],np.abs(z[3])/np.abs(z[3]).max()+.02)
    CHK=True;v=f(z);CHK=False;best=np.maximum(best,v);st=.4;cnt+=1
    while st>4e-3 and time.time()-t0<T:
        q=[a+st*(cg(*a.shape) if a.dtype==complex else r.normal(size=a.shape))*(r.random(a.shape)<.3)*(1 if i!=2 else (np.abs(a).max()>0)) for i,a in enumerate(z)]
        try: w=f(q)
        except np.linalg.LinAlgError: continue
        best=np.maximum(best,w)
        if w[tgt]>v[tgt]: z,v=q,w;st*=1.3
        else: st*=.93
print('nondecomposable m=n=',m,'kinds',kinds,'best F_k/R_k for k=1..K',best.round(4),'starts',cnt)
