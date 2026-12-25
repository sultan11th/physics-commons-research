# dims of commutants of the reduced (traceless) generator set, and solutions of the source conditions (74), t=1..4
import numpy as np, sys
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
def run(t,Js):
    n=2*t;N=2**n
    site=lambda a,i:np.kron(np.kron(np.eye(2**i),s[a]),np.eye(2**(n-i-1)))
    M=[sum(site(a,i) for i in range(n)) for a in range(3)]
    Sz=np.real(np.diag(M[2])).round().astype(int)
    Sm=(M[0]-1j*M[1])/2; Sp=Sm.conj().T
    # basis of End(H)^{SU2}: highest weight vectors by total spin
    fams=[]
    for m in range(0,n+1,2):   # Sz = m  -> spin m/2
        idx=np.nonzero(Sz==m)[0]
        A=np.real(Sp[:,idx]); 
        if m<n:
            u,sv,vh=np.linalg.svd(A); r=(sv>1e-9).sum(); hw=vh[r:].T
        else: hw=np.ones((1,1))
        V=np.zeros((N,hw.shape[1])); V[idx]=hw; f=[V]
        for k in range(m):
            V=np.real(Sm)@V; V=V/np.linalg.norm(V[:,0]) if V.shape[1] else V; f.append(V)
        fams.append(f)
    # X = sum_S sum_ab x^S_ab sum_M |S M a><S M b|
    B=[(f,a,b) for f in fams for a in range(f[0].shape[1]) for b in range(f[0].shape[1])]
    D=len(B)
    def mat(f,a,b): return sum(np.outer(V[:,a],V[:,b]) for V in f)
    zz=[np.zeros((N,N)),np.zeros((N,N))];cas=[0,0]
    for i in range(n):
        j=(i+1)%n
        for a in range(3):
            K=np.real(site(a,i)@site(a,j)); cas[i%2]=cas[i%2]+K
            if a==2: zz[i%2]=zz[i%2]+K
    E=[3*zz[k]-cas[k] for k in (0,1)]
    def nulldim(ops,ret=False):
        G=0
        for op in ops:
            C=np.empty((D,N*N),dtype=op.dtype)
            for k,(f,a,b) in enumerate(B):
                C[k]=sum(np.outer(op@V[:,a],V[:,b])-np.outer(V[:,a],V[:,b]@op) for V in f).ravel()
            G=G+C.conj()@C.T
        w,v=np.linalg.eigh(G)
        return int((w<1e-8).sum()),(list(w[w>=1e-8])+[0])[0], v[:,w<1e-8]
    d0,g0,_=nulldim(E); d1,g1,_=nulldim(E+cas)
    print('t',t,'reduced set (traceless) dim',d0,'gap',g0,' full set dim',d1,'gap',g1,flush=True)
    if t>3: return
    S=np.eye(4)[[0,2,1,3]]
    Pi=np.zeros((N,N))
    for x in range(N): Pi[((x<<1)|(x>>(n-1)))&(N-1),x]=1
    def layer(J):
        g=S@np.diag(np.exp(1j*J/4*np.array([1,-1,-1,1]))); m=np.eye(1)
        for _ in range(t): m=np.kron(m,g)
        return m
    for J,Jp in Js:
        V=layer(J);Vp=Pi@layer(Jp)@Pi.T; F=V@Vp
        H=[Vp.conj().T@m@Vp for m in M]
        dim,g,v=nulldim(H)
        X=[sum(v.conj()[k,c]*mat(*B[k]) for k in range(D)) for c in range(dim)]
        X=np.array([x.ravel() for x in X]).T; q,_=np.linalg.qr(X); 
        while True:
            Tq=np.array([(F@q[:,c].reshape(N,N)@F.conj().T).ravel() for c in range(q.shape[1])]).T
            R=Tq-q@(q.conj().T@Tq); u,sv,vh=np.linalg.svd(R,full_matrices=False)
            _,sv,vh=np.linalg.svd(R.conj().T@R); k=int((sv>1e-10).sum())
            if k==0: break
            q=np.linalg.qr(q@vh.conj().T[:,k:])[0]
        print('  J',J,Jp,'before',dim,'invariant',q.shape[1],'phases',np.angle(np.linalg.eigvals(q.conj().T@Tq)).round(6),flush=True)
for t in range(1,int(sys.argv[1])+1): run(t,[(1.0,.7),(np.pi,np.pi),(np.pi,.3)])
