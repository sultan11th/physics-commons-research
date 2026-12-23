import numpy as np
from scipy.optimize import minimize, linprog
def syms(d):
    B=[]
    for i in range(d):
        for j in range(i,d):
            M=np.zeros((d,d)); M[i,j]=M[j,i]=1; B.append(M)
    return np.array(B)
def f_nh(T1,T2,R,eps=(1e-2,1e-3,1e-4,1e-5,1e-6)):
    """real symmetric data: max 2TrT1X1+2TrT2X2-TrR(X1^2+X2^2)-||R^.5[X1,X2]R^.5||_1"""
    d=len(R); B=syms(d); n=len(B); w,U=np.linalg.eigh(R); s=(U*np.sqrt(w))@U.T
    def obj(v,e):
        X=np.tensordot(v[:n],B,1); Y=np.tensordot(v[n:],B,1)
        K=s@(X@Y-Y@X)@s
        l,V=np.linalg.eigh(1j*K); q=np.sqrt(l*l+e*e)
        val=2*np.sum(T1*X)+2*np.sum(T2*Y)-np.sum(R*(X@X+Y@Y))-np.sum(q-0*e)
        Z=((V*(l/q))@V.conj().T); H=np.real(1j*(s@Z@s))   # d sum q = Tr Z i dK 
        # Re Tr(Z i s dC s)=Tr(H dC), dC=dX Y - Y dX + X dY - dY X
        gX=2*T1-(R@X+X@R)-(Y@H-H@Y).T; gY=2*T2-(R@Y+Y@R)-(H@X-X@H).T
        gX=(gX+gX.T)/2; gY=(gY+gY.T)/2
        return -val,-np.concatenate([np.tensordot(B,gX,2),np.tensordot(B,gY,2)])
    v=np.random.randn(2*n)*.1
    for e in eps:
        r=minimize(obj,v,args=(e,),jac=True,method='BFGS',options=dict(gtol=1e-9,maxiter=3000)); v=r.x
    val=-obj(v,0.)[0]
    return val,np.tensordot(v[:n],B,1),np.tensordot(v[n:],B,1)
def f_mi(T1,T2,R,iters=25,N=400,rng=np.random.default_rng(0),tol=1e-7):
    """column generation, returns lower value, upper bound on f_mi, Y"""
    d=len(R); iu=[(i,j) for i in range(d) for j in range(i,d)]
    P=rng.normal(size=(N,d)); 
    for M in (T1,T2,T1+T2,T1-T2): P=np.vstack([P,np.linalg.eigh(M)[1].T])
    P/=np.linalg.norm(P,axis=1)[:,None]
    w0=np.linalg.eigvalsh(R)[0]
    for it in range(iters):
        g=(np.einsum('ni,ij,nj->n',P,T1,P)**2+np.einsum('ni,ij,nj->n',P,T2,P)**2)/np.einsum('ni,ij,nj->n',P,R,P)
        A=np.array([P[:,i]*P[:,j] for i,j in iu]); b=[1. if i==j else 0. for i,j in iu]
        r=linprog(-g,A_eq=A,b_eq=b,method='highs')
        y=-r.eqlin.marginals; Y=np.zeros((d,d))
        for (i,j),t in zip(iu,y):
            Y[i,j]+=t/2; Y[j,i]+=t/2
        lam=lambda x:np.linalg.eigh(Y-2*x[0]*T1-2*x[1]*T2+(x@x)*R)
        act=P[r.x>1e-9]; new=[]; worst=0
        X0=[np.array([p@T1@p,p@T2@p])/(p@R@p) for p in act]
        sc=max(np.linalg.norm(x) for x in X0)
        X0+=list(rng.normal(size=(12,2))*sc*.7)
        for x in X0:
            def h(x):
                l,V=lam(x); p=V[:,0]; return l[0],np.array([-2*p@T1@p+2*x[0]*(p@R@p),-2*p@T2@p+2*x[1]*(p@R@p)])
            q=minimize(h,x,jac=True,method='BFGS'); l,V=lam(q.x); new.append(V[:,0]); worst=min(worst,l[0])
            if l[1]-l[0]<1e-3: new.append(V[:,1])
        ub=np.trace(Y)-worst*d
        if ub+r.fun<tol: break
        P=np.vstack([act,P[-300:],new])
    return -r.fun,ub,Y
