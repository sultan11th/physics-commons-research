import numpy as np
def ipm(As,b,C,iters=60,log=print):
    """min <C,X> s.t. <A_i,X>=b_i, X>=0. As: list of (m,n,n)."""
    m=len(b);K=len(As);ns=[a.shape[1] for a in As];N=sum(ns)
    X=[np.eye(n)*10. for n in ns];Z=[np.eye(n)*10. for n in ns];y=np.zeros(m)
    def advance(X,y,Z,rp,Rd,mu):
        Zi=[np.linalg.inv(z) for z in Z]
        S=np.zeros((m,m));pre=[]
        for k in range(K):
            T=X[k]@As[k]@Zi[k]; pre.append(T); S+=T.reshape(m,-1)@As[k].transpose(0,2,1).reshape(m,-1).T
        S=(S+S.T)/2+1e-16*np.trace(S)/m*np.eye(m)
        cf=np.linalg.cholesky(S)
        def step(sig,cor=None):
            rhs=rp.copy();Rc=[]
            for k in range(K):
                R=sig*mu*Zi[k]-X[k]-(cor[k] if cor else 0)
                Rc.append(R); rhs-=np.einsum('iab,ab->i',As[k],(R+R.T)/2-(X[k]@Rd[k]@Zi[k]+Zi[k]@Rd[k]@X[k])/2)
            dy=np.linalg.solve(cf.T,np.linalg.solve(cf,rhs))
            dZ=[Rd[k]-np.tensordot(dy,As[k],1) for k in range(K)]
            dX=[]
            for k in range(K):
                D=Rc[k]-X[k]@dZ[k]@Zi[k]; dX.append((D+D.T)/2)
            return dX,dy,dZ
        def amax(M,D):
            a=1.
            for k in range(K):
                L=np.linalg.inv(np.linalg.cholesky(M[k])); e=np.linalg.eigvalsh(L@D[k]@L.T)[0]
                if e<0: a=min(a,-.95/e)
            return a
        dX,dy,dZ=step(0.); ap,ad=amax(X,dX),amax(Z,dZ)
        mua=sum(np.sum((X[k]+ap*dX[k])*(Z[k]+ad*dZ[k])) for k in range(K))/N
        dX,dy,dZ=step((mua/mu)**3,[dX[k]@dZ[k]@Zi[k] for k in range(K)])
        ap,ad=amax(X,dX),amax(Z,dZ)
        X=[X[k]+ap*dX[k] for k in range(K)];y=y+ad*dy;Z=[Z[k]+ad*dZ[k] for k in range(K)]
        return X,y,Z
    for it in range(iters):
        rp=b-sum(np.einsum('iab,ab->i',As[k],X[k]) for k in range(K))
        Rd=[C[k]-Z[k]-np.tensordot(y,As[k],1) for k in range(K)]
        mu=sum(np.sum(X[k]*Z[k]) for k in range(K))/N
        pobj=sum(np.sum(C[k]*X[k]) for k in range(K));dobj=b@y
        if it%5==0 or mu<1e-9: log(it,'p %.8f d %.8f mu %.1e rp %.1e rd %.1e'%(pobj,dobj,mu,np.linalg.norm(rp),max(np.abs(r).max() for r in Rd)),flush=True)
        best=(X,y,Z,pobj,dobj,mu,np.linalg.norm(rp))
        if mu<1e-9 and np.linalg.norm(rp)<1e-7: break
        try: X,y,Z=advance(X,y,Z,rp,Rd,mu)
        except np.linalg.LinAlgError: log('stopped at',it,'mu %.1e rp %.1e'%best[5:]); break
    return X,y,Z,pobj,dobj
