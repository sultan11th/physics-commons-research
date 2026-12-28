"""build SDP data: for F-blocks and Psi-blocks constraint tensors."""
import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
from blocks import *
import time,pickle,multiprocessing as mp
out=sys.argv[2];S=330;rng=np.random.default_rng(5)
V=samples(S,rng);mons=margins((1,2,2,2,2));ix={m:i for i,m in enumerate(mons)};n=len(mons)
def orbits(perms):
    lab=-np.ones(n,int);k=0
    for i,m in enumerate(mons):
        if lab[i]<0:
            Mt=tuple(zip(*m))
            for s in perms:
                lab[ix[permmon(m,s)]]=k;lab[ix[permmon(Mt,s)]]=k
            k+=1
    O=np.zeros((k,n));O[lab,np.arange(n)]=1;return O
S4=[(0,)+p for p in itertools.permutations((1,2,3,4))];S3=[s for s in S4 if s[1]==1]
def setup():
    A=ri(evmon(mons,V))   # n x 5400: rows monomials
    g=A@A.T;w,Q=np.linalg.eigh(g);k=w>1e-11*w[-1];print('rank',k.sum(),flush=True)
    Pinv=(Q[:,k]/w[k])@(Q[:,k].T@A)     # coef = Pinv @ vals
    O4=orbits(S4);O3=orbits(S3);print('orbits',len(O4),len(O3))
    a4=(O4/O4.sum(1,keepdims=True)).T;a3=(O3/O3.sum(1,keepdims=True)).T   # n x orbits: averaged monomial
    I=np.eye(n);P8=[]
    for y in range(1,5):
        K=Kmat(mons,y,2);P8.append(K@(2*I-K)/(1.25*.75))
    N8=[I-p for p in P8]
    def func(P,av,O):   # functional rows on orbit coefs, orthonormal
        # value of P(avg monomial): coefficient P av , evaluated
        Tm=A.T@(P@av);u,s,vt=np.linalg.svd(Tm,full_matrices=False);r=(s>1e-7*s[0]).sum();print('func rank',r,s[r-1]/s[0],s[r]/s[0] if r<len(s) else 0);return vt[:r]*(s[:r,None]/s[0])
    P3=N8[1]@N8[2]@N8[3];P4=N8[0]@P3
    L3=func(P3,a3,O3);L4=func(P4,a4,O4)
    cI=np.zeros(n);d=[[0]*5 for _ in range(5)];d[0][0]=1
    for i in range(1,5): d[i][i]=2
    cI[ix[tuple(map(tuple,d))]]=1/81
    q=[list(r) for r in d];q[0][0]=0;q[0][1]=1;q[1][0]=1;q[1][1]=1;cQ=np.zeros(n);cQ[ix[tuple(map(tuple,q))]]=1/27
    # rows: marginal then normalisation, acting on values
    sym=lambda O,av:av@O   # projector coef -> symmetrised coef
    M_F=np.vstack([L3@O3@(a4@O4)@Pinv, L4@O4@Pinv]);M_P=np.vstack([-L3@O3@Pinv,np.zeros((len(L4),Pinv.shape[1]))])
    b=np.concatenate([np.zeros(len(L3)),L4@O4@cI]);a=np.concatenate([L3@O3@cQ,np.zeros(len(L4))])
    return M_F,M_P,b,a
def work(arg):
    kind,ty=arg;fixed=() if kind=='F' else (0,);M=MF if kind=='F' else MP
    res,dims=sector(ty,V);out_=[]
    for w,D,H,vals in res:
        for d,L in stabilizer_irreps(ty,fixed):
            P=sum(t_*(H.T@siteperm(H,dims,s)) for s,t_ in L)*d/len(L);P=(P+P.T)/2;e,Q=np.linalg.eigh(P);R=Q[:,e>.5];k=R.shape[1]
            if k==0: continue
            A=np.einsum('mk,mdsc->kdsc',R,vals,optimize=True)
            T=np.empty((M.shape[0],k,k));B=A.transpose(0,2,3,1) # k,s,c,D
            for i in range(k):
                f=np.einsum('scm,lsem->lsce',B[i],B.conj(),optimize=True).reshape(k,-1);T[:,i,:]=M@np.concatenate([f.real,f.imag],1).T
            T=(T+T.transpose(0,2,1))/2
            out_.append(dict(kind=kind,ty=ty,lam=tuple(int(x) for x in w),D=D,tau=d,L=L,HR=H@R,T=T.astype(float),k=k))
    return out_
if __name__=='__main__':
    t=time.time();MF,MP,b,a=setup();print('setup',time.time()-t,MF.shape,flush=True)
    T3=[(2,0),(1,1),(0,2)];jobs=[('F',ty) for ty in itertools.product(T3,repeat=4) if list(ty)==sorted(ty)]+[('P',ty) for ty in itertools.product(T3,repeat=4) if list(ty[1:])==sorted(ty[1:])]
    jobs.sort(key=lambda j:-sum(x==(1,1) for x in j[1]))
    with mp.get_context('fork').Pool(12) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
    print('blocks',len(R),sum(r['k'] for r in R),time.time()-t);pickle.dump(dict(R=R,b=b,a=a),open(out,'wb'),protocol=4)
