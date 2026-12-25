# Lowest eigenvalues of the positive operator whose kernel is the space of exceptional singlets, on the ring of 2t sites (floating point). usage: singlet_scan.py t1 t2 ...
import numpy as np, sys, itertools
import scipy.sparse as sp, scipy.sparse.linalg as sl
for t in map(int,sys.argv[1:]):
    n=2*t
    idx=np.array([sum(1<<i for i in c) for c in itertools.combinations(range(n),t)]) if t<8 else np.array([x for x in range(1<<n) if bin(x).count('1')==t])
    idx.sort(); D=len(idx); pos={int(x):k for k,x in enumerate(idx)}
    M=0
    lookup=np.full(1<<n,-1); lookup[idx]=np.arange(D)
    ops=[]
    for io in (0,1):
        diag=np.zeros(D); O=sp.csr_matrix((D,D))
        for i in range(io,n,2):
            j=(i+1)%n; bi=(idx>>i)&1; bj=(idx>>j)&1
            diag+=2*np.where(bi==bj,1,-1)               # 2ZZ-XX-YY
            k=np.nonzero(bi!=bj)[0]
            O=O-2*sp.csr_matrix((np.ones(len(k)),(lookup[idx[k]^(1<<i)^(1<<j)],k)),shape=(D,D))
        ops.append(O+sp.diags(diag))
    up=np.array([x for x in range(1<<n) if bin(x).count('1')==t+1]); lu=np.full(1<<n,-1); lu[up]=np.arange(len(up))
    r=[];c=[]
    for i in range(n):
        k=np.nonzero(((idx>>i)&1)==0)[0]; r.append(lu[idx[k]|(1<<i)]); c.append(k)
    Sp=sp.csr_matrix((np.ones(sum(map(len,r))),(np.concatenate(r),np.concatenate(c))),shape=(len(up),D))
    G=(sum(o.T@o for o in ops)+Sp.T@Sp).tocsc()
    if D<4000: w=np.linalg.eigvalsh(G.toarray())[:5]
    else: w=np.sort(sl.eigsh(G,k=4,which='SA',return_eigenvectors=False,tol=1e-6,maxiter=100000))
    print(t,D,'lowest',w.round(6),flush=True)
