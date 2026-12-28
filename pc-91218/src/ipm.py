import numpy as np, scipy.linalg as sl, time, os
from concurrent.futures import ThreadPoolExecutor
POOL=ThreadPoolExecutor(int(os.environ.get('NT','4')))
def ipm(Ts,b,C,tol=1e-9,itmax=80,verb=True):
    """min sum <C_b,X_b> s.t. sum_b <T_b[i],X_b> = b_i, X>=0. HKM predictor-corrector. returns X,y,Z"""
    m=len(b);K=[T.shape[1] for T in Ts];N=sum(K)
    fl=[T.reshape(m,-1) for T in Ts]
    nT=max(np.linalg.norm(f,axis=1).max() for f in fl);xi=max(10,abs(b).max()*10);X=[np.eye(k)*xi for k in K];Z=[np.eye(k)*max(10,nT*3) for k in K];y=np.zeros(m)
    AT=lambda y:[(y@f).reshape(k,k) for f,k in zip(fl,K)]
    A=lambda X:sum(f@x.ravel() for f,x in zip(fl,X))
    def step(X,dX):
        a=1.
        for x,d in zip(X,dX):
            L=np.linalg.cholesky(x);W=sl.solve_triangular(L,d,lower=True);W=sl.solve_triangular(L,W.T,lower=True);l=np.linalg.eigvalsh((W+W.T)/2)[0]
            if l<0: a=min(a,-.95/l)
        return a
    for it in range(itmax):
        rp=b-A(X);aty=AT(y);Rd=[c-z-q for c,z,q in zip(C,Z,aty)];gap=sum((x*z).sum() for x,z in zip(X,Z));mu=gap/N
        po=sum((c*x).sum() for c,x in zip(C,X));do=b@y;ep=np.linalg.norm(rp)/(1+np.linalg.norm(b));ed=max(abs(r).max() for r in Rd)
        if verb and it%4==0: print(it,'p %.9f d %.9f gap %.1e rp %.1e rd %.1e'%(po,do,gap,ep,ed),flush=True)
        if gap<tol*(1+abs(po)) and ep<tol and ed<tol: break
        Zi=[np.linalg.inv(z) for z in Z];Zi=[(z+z.T)/2 for z in Zi]
        S=np.zeros((m,m))
        for q in POOL.map(lambda a:a[1]@np.matmul(np.matmul(a[2],a[0]),a[3]).reshape(m,-1).T,sorted(zip(Ts,fl,X,Zi),key=lambda a:-a[2].shape[0])): S+=q
        S=(S+S.T)/2;S[np.diag_indices(m)]*=1+1e-14
        try: cf=sl.cho_factor(S)
        except np.linalg.LinAlgError: print('schur fail');break
        def solve(sig,cor):
            R=[sig*mu*zi-x-((x@rd@zi)) -(0 if cor is None else c@zi) for zi,x,rd,c in zip(Zi,X,Rd,cor or [0]*len(X))]
            R=[(r+r.T)/2 for r in R]
            dy=sl.cho_solve(cf,rp-A(R))
            q=AT(dy);dZ=[rd-t for rd,t in zip(Rd,q)];dX=[]
            for r,x,t,zi in zip(R,X,q,Zi):
                w=x@t@zi;dX.append(r+(w+w.T)/2)
            return dX,dy,dZ
        try:
            dX,dy,dZ=solve(0,None);ap,ad=step(X,dX),step(Z,dZ)
            g2=sum(((x+ap*dx)*(z+ad*dz)).sum() for x,dx,z,dz in zip(X,dX,Z,dZ));sig=min(1,max(1e-4,(g2/gap)**3))
            dX,dy,dZ=solve(sig,[dx@dz for dx,dz in zip(dX,dZ)]);ap,ad=step(X,dX),step(Z,dZ)
        except np.linalg.LinAlgError: print('chol fail');break
        if max(ap,ad)<1e-5: print('stuck');break
        X=[x+ap*d for x,d in zip(X,dX)];X=[(x+x.T)/2 for x in X];y=y+ad*dy;Z=[z+ad*d for z,d in zip(Z,dZ)];Z=[(z+z.T)/2 for z in Z]
    print('end',it,'p %.10f d %.10f gap %.1e rp %.1e rd %.1e'%(po,do,gap,ep,ed),flush=True)
    return X,y,Z
def prep(D,sel=None):
    """D: dict R,b,a -> max eta form. returns Ts,b,C, info"""
    R=[r for r in D['R'] if sel is None or sel(r)]
    a,b=D['a'],D['b'];m=len(a)
    # rotate: first row = a direction
    Q,_=np.linalg.qr(np.c_[a,np.eye(m)]);Q=Q[:,:m];na=a@Q[:,0]
    Ts=list(POOL.map(lambda r:np.tensordot(Q.T,r['T'],1),R));bb=Q.T@b
    # whiten the remaining rows
    G=sum(POOL.map(lambda T:T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T,Ts));W=np.eye(m-1)
    for _ in range(3):
        g=W@G@W.T;w,U=np.linalg.eigh((g+g.T)/2);k=w>1e-22*w[-1] if _==0 else w>1e-9*w[-1];W=((U[:,k]/np.sqrt(w[k])).T)@W;print('   eig range',w[k].min()/w[-1],w[~k].max()/w[-1] if (~k).any() else 0) if _<2 else 0
    k=np.ones(len(W),bool);U=np.zeros((m-1,0))
    C=[-T[0]/na for T in Ts];c0=bb[0]/na    # eta = sum<T0,X>/na - c0 ; minimise -eta
    rest=0
    print('rows',m,'used',k.sum(),'dropped rhs',rest)
    T2=list(POOL.map(lambda T:np.tensordot(W,T[1:],1),Ts));s=[1/np.sqrt(np.sqrt(np.linalg.eigvalsh(q)[-1])+1e-30) for q in POOL.map(lambda T:T.reshape(len(W),-1)@T.reshape(len(W),-1).T,T2)]
    # block scaling
    T2=[t*q*q for t,q in zip(T2,s)];C=[c*q*q for c,q in zip(C,s)]
    return R,T2,W@bb[1:],C,c0,s
