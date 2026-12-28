import sys,time,pickle,numpy as np; sys.path.insert(0,'src'); from ipm2 import ipm
from math import comb
F=3**.25/2; T=np.array([48*comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
def load():
    R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
    X=np.load('runs/X.npy'); A=np.load('runs/A.npy'); N=len(X); bl=[];S=[];o=0
    for k,w in BL:
        n=w.shape[1]; M=X[:,o:o+n*n].reshape(N,n,n); o+=n*n; e,v=np.linalg.eigh(M.mean(0)); assert e[0]>1e-9*e[-1],(k,n,e[0]/e[-1])
        v=v/np.sqrt(e); S.append((k,w@v)); bl.append(np.einsum('ai,nab,bj->nij',v,M,v,optimize=True))
    return S,bl,A
if __name__=='__main__':
    c=np.array([float(x) for x in sys.argv[1].split(',')]); t=float(sys.argv[2]); t0=time.time(); S,bl,A=load(); N=len(A); K=541
    G=sum(b.reshape(N,-1)@b.reshape(N,-1).T/b.shape[1] for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1],u[:,::-1]; print('spec',w[0],w[K-1],w[K],flush=True)
    # equations: gamma*1 - c.A - t tr - <Q',M> = 0 projected on the 541-dim space; eliminate gamma by centring
    u=u[:,:K]/np.sqrt(w[:K]); one=u.T@np.ones(N); h=np.linalg.svd(one[None])[2][1:]; Uo=h@u.T      # 540 combos orthogonal to constants
    Aop=[(Uo@b.reshape(N,-1)).reshape(K-1,b.shape[1],b.shape[1]) for b in bl]
    f=A@c+t*sum(np.trace(b,axis1=1,axis2=2) for b in bl); sc=1.
    X_,y,Z,p,d=ipm(Aop,-Uo@f,[np.eye(b.shape[1]) for b in bl],iters=45)
    Q=[x+t*np.eye(len(x)) for x in X_]; val=A@c+sum(np.einsum('nij,ij->n',b,q) for b,q in zip(bl,Q)); print('gamma',val.mean(),'spread',np.ptp(val),'need <',c@T,'min eig',min(np.linalg.eigvalsh(q)[0] for q in Q),'max',max(np.linalg.eigvalsh(q)[-1] for q in Q),'time',time.time()-t0)
    Sg=sum(a.reshape(K-1,-1)@a.reshape(K-1,-1).T for a in Aop)
    for _ in range(3):
        r=Uo@val; y=np.linalg.solve(Sg,r); Q=[q-np.tensordot(y,a,1) for q,a in zip(Q,Aop)]; val=A@c+sum(np.einsum('nij,ij->n',b,q) for b,q in zip(bl,Q))
        print('proj: |y|',np.linalg.norm(y),'gamma',val.mean(),'spread',np.ptp(val),'min eig',min(np.linalg.eigvalsh(q)[0] for q in Q))
    pickle.dump((c,t,S,Q,val.mean()),open(sys.argv[3],'wb'))
