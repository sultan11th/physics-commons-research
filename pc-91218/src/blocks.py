"""Isotypic blocks of amplitudes C^3 x prod_i V_{p_i,q_i}. sector = tuple of types: '20','11','02','10','01','00',..."""
from base import *
import scipy.sparse as sp, scipy.linalg as sl, functools
E3={(0,1):None,(1,2):None}
def site(p,q):
    """orthonormal monomial basis of bidegree (p,q) polynomials in v: returns weights, dict of (i,j)->matrix of E_ij, evaluation fn"""
    bas=[(a,b) for a in itertools.combinations_with_replacement(range(3),p) for b in itertools.combinations_with_replacement(range(3),q)]
    ix={x:i for i,x in enumerate(bas)}
    def nrm(a):
        n=math.factorial(len(a))
        for c in range(3): n//=math.factorial(a.count(c))
        return math.sqrt(n)
    wt=[tuple(b.count(c)-a.count(c) for c in range(3)) for a,b in bas]
    ops={}
    for (i,j) in [(0,1),(1,2),(1,0),(2,1)]:
        M=np.zeros((len(bas),)*2)
        for (a,b),k in ix.items():
            # basis fn = nrm(a) v^a nrm(b) vbar^b. E_ij: v_i -> -v_j , vbar_j -> vbar_i
            n0=nrm(a)*nrm(b)
            if a.count(i):
                a2=list(a);a2.remove(i);a2=tuple(sorted(a2+[j]));M[ix[(a2,b)],k]+=-a.count(i)*n0/(nrm(a2)*nrm(b))
            if b.count(j):
                b2=list(b);b2.remove(j);b2=tuple(sorted(b2+[i]));M[ix[(a,b2)],k]+=b.count(j)*n0/(nrm(a)*nrm(b2))
        ops[i,j]=sp.csr_matrix(M)
    def ev(v): # v (S,3)
        out=np.empty((len(bas),len(v)),complex)
        for (a,b),k in ix.items():
            x=np.full(len(v),nrm(a)*nrm(b),complex)
            for c in a: x=x*v[:,c]
            for c in b: x=x*v[:,c].conj()
            out[k]=x
        return out
    return wt,ops,ev
def vec3():
    wt=[tuple(int(c==a) for c in range(3)) for a in range(3)];ops={}
    for (i,j) in [(0,1),(1,2),(1,0),(2,1)]:
        M=np.zeros((3,3));M[i,j]=1;ops[i,j]=sp.csr_matrix(M)
    return wt,ops
def sector(types,V,maxD=None):
    """yield (lam,D,H,vals): H (N,m) highest weight vectors orthonormal, vals (m,D,S,3) values of all states (orthonormal in mu)"""
    st=[site(*t) for t in types];w3,o3=vec3()
    dims=[3]+[len(s[0]) for s in st];N=int(np.prod(dims))
    wts=np.zeros((N,3),int);
    for k,w in enumerate([w3]+[s[0] for s in st]):
        w=np.array(w);wts+=np.repeat(np.tile(w,(int(np.prod(dims[:k])),1)),int(np.prod(dims[k+1:])),axis=0)
    ops={}
    for key in [(0,1),(1,2),(1,0),(2,1)]:
        T=sp.csr_matrix((N,N))
        for k,o in enumerate([o3]+[s[1] for s in st]):
            T=T+sp.kron(sp.kron(sp.identity(int(np.prod(dims[:k]))),o[key]),sp.identity(int(np.prod(dims[k+1:]))),format='csr')
        ops[key]=T.tocsr()
    evs=[s[2](V[:,:,i]) for i,s in enumerate(st)]
    U=evs[0]
    for e in evs[1:]: U=np.einsum('as,bs->abs',U,e).reshape(-1,len(V))
    code=wts@np.array([10000,100,1]);idx={c:np.flatnonzero(code==c) for c in np.unique(code)}
    res=[]
    for c,I in idx.items():
        w=tuple(wts[I[0]])
        if not (w[0]>=w[1]>=w[2]): continue
        p,q=w[0]-w[1],w[1]-w[2]
        if maxD and (p+1)*(q+1)*(p+q+2)//2>maxD: continue
        R=sp.vstack([ops[0,1][:,I],ops[1,2][:,I]]).tocsr();R=R[np.unique(R.nonzero()[0])]
        if R.shape[0]==0: H=np.eye(len(I))
        else:
            g=(R.T@R).toarray();e,Q=np.linalg.eigh(g);H=Q[:,e<1e-9]
        m=H.shape[1]
        if m==0: continue
        p,q=w[0]-w[1],w[1]-w[2];D=(p+1)*(q+1)*(p+q+2)//2
        Hf=np.zeros((N,m));Hf[I]=H
        # build states by lowering; use first hwv to pick basis words level by level per weight
        states=[Hf];front=[Hf];
        while front:
            new={}
            for X in front:
                for key in [(1,0),(2,1)]:
                    Y=ops[key]@X
                    if abs(Y).max()<1e-9: continue
                    j=np.flatnonzero(abs(Y[:,0])>1e-10);
                    if len(j)==0: continue
                    new.setdefault(code[j[0]],[]).append(Y)
            front=[]
            for cc,L in new.items():
                gr=np.array([[a[:,0]@b[:,0] for b in L] for a in L]);e,Q=np.linalg.eigh(gr)
                for k in np.flatnonzero(e>1e-8*max(e.max(),1e-3)): front.append(sum(Q[a,k]*L[a] for a in range(len(L)))/math.sqrt(e[k]))
            states+=front
        assert len(states)==D,(len(states),D,w)
        M=N//3
        vals=np.empty((m,D,len(V),3),complex)
        for mu,X in enumerate(states):
            for c3 in range(3): vals[:,mu,:,c3]=X[c3*M:(c3+1)*M].T@U
        res.append((w,D,Hf,vals))
    return res,dims
def siteperm(Hf,dims,s):
    """permute sites: tensor factor i -> position s[i] (types must match)."""
    m=Hf.shape[1];T=Hf.reshape(dims+[m]);inv=[s.index(i) for i in range(4)]
    return T.transpose([0]+[1+i for i in inv]+[5]).reshape(Hf.shape)
@functools.lru_cache(None)
def youngorth(n):
    """irreps of S_n, orthogonal, as list of dict perm->matrix"""
    def parts(n,mx):
        if n==0: yield ()
        for k in range(min(n,mx),0,-1):
            for r in parts(n-k,k): yield (k,)+r
    out=[]
    for la in parts(n,n):
        T=[]
        def rec(sh,fill,k):
            if k==n: T.append(dict(fill));return
            for r in range(len(la)):
                if sh[r]<la[r] and (r==0 or sh[r-1]>sh[r]):
                    sh2=list(sh);sh2[r]+=1;f=dict(fill);f[k]=(r,sh[r]);rec(sh2,f,k+1)
        rec([0]*len(la),{},0)
        key=[tuple(sorted(t.items())) for t in T];d=len(T);gens={}
        for k in range(n-1):
            M=np.zeros((d,d))
            for a,t in enumerate(T):
                ct=lambda x:t[x][1]-t[x][0]
                r=1/(ct(k+1)-ct(k));M[a,a]=r
                t2=dict(t);t2[k],t2[k+1]=t[k+1],t[k];kk=tuple(sorted(t2.items()))
                if kk in key: M[key.index(kk),a]=math.sqrt(1-r*r)
            gens[k]=M
        G={tuple(range(n)):np.eye(d)};q=list(G)
        while q:
            p=q.pop()
            for k,M in gens.items(): # left-multiply by s_k: (s_k p)(i)=s_k(p(i))
                p2=tuple({k:k+1,k+1:k}.get(x,x) for x in p)
                if p2 not in G: G[p2]=M@G[p];q.append(p2)
        out.append(G)
    return out
def stabilizer_irreps(types,fixed=()):
    """group = perms of sites preserving types (sites in fixed kept). returns list of irreps: (d, [(perm, tau_11)])"""
    cl={}
    for i,t in enumerate(types): cl.setdefault((t,i if i in fixed else -1),[]).append(i)
    cl=list(cl.values());irr=[(1,[((0,1,2,3),1.)])]
    for c in cl:
        new=[]
        for d,L in irr:
            for G in youngorth(len(c)):
                dd=len(next(iter(G.values())));L2=[]
                for s,t in L:
                    for p,M in G.items():
                        s2=list(s)
                        for a,i in enumerate(c): s2[i]=c[p[a]]
                        L2.append((tuple(s2),t*M[0,0]))
                new.append((d*dd,L2))
        irr=new
    return irr
