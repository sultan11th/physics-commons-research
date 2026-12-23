import numpy as np
from scipy.sparse.linalg import gmres
def bas(n):
    S=[];A=[]
    for i in range(n):
        for j in range(i,n):
            M=np.zeros((n,n)); M[i,j]=M[j,i]=1; S.append(M)
            if j>i:
                M=np.zeros((n,n)); M[i,j]=1; M[j,i]=-1; A.append(M)
    return np.array(S),np.array(A).reshape(-1,n,n)
_c={}
def solve(T1,T2,R,x0=None,steps=12):
    """Newton for the exactness system. returns ok,X1,X2,N"""
    n=len(R)
    if n not in _c: _c[n]=bas(n)
    S,A=_c[n]; ns,na=len(S),len(A); iu=np.triu_indices(n); ia=np.triu_indices(n,1)
    if x0 is None:
        # eps=0 point: SLD
        K=np.kron(R,np.eye(n))+np.kron(np.eye(n),R)
        X1=np.linalg.solve(K,2*T1.ravel()).reshape(n,n); X1=(X1+X1.T)/2
        l,V=np.linalg.eigh(X1); r=V.T@R@V; t=V.T@T2@V; x2=np.diag(t)/np.diag(r)
        X2=(V*x2)@V.T; rem=t-(r*x2+(r*x2).T)/2
        # rem = -1/2 [N,X1]= -1/2 N_kl (l_l-l_k)
        d=l[None]-l[:,None]; np.fill_diagonal(d,1); N=-2*rem/d; np.fill_diagonal(N,0); N=V@N@V.T
        x0=(X1,X2,N)
    X1,X2,N=x0
    com=lambda a,b:a@b-b@a
    for k in range(steps):
        E1=(R@X1+X1@R+com(N,X2))/2-T1; E2=(R@X2+X2@R-com(N,X1))/2-T2; E3=com(X1,X2)
        res=max(abs(E1).max(),abs(E2).max(),abs(E3).max())
        if res<1e-13: break
        e=np.concatenate([E1[iu],E2[iu],E3[ia]])
        f=lambda a,b,c:np.concatenate([a[:,iu[0],iu[1]],b[:,iu[0],iu[1]],c[:,ia[0],ia[1]]],1)
        rs=(R@S+S@R)/2
        J=np.vstack([f(rs,-(N@S-S@N)/2,S@X2-X2@S),f((N@S-S@N)/2,rs,X1@S-S@X1),f((A@X2-X2@A)/2,-(A@X1-X1@A)/2,0*A)]).T
        dx=np.linalg.solve(J,-e); 
        X1=X1+np.tensordot(dx[:ns],S,1);X2=X2+np.tensordot(dx[ns:2*ns],S,1);N=N+np.tensordot(dx[2*ns:],A,1)
    M=np.block([[R,N],[-N,R]]); m=np.linalg.eigvalsh(M)[0]/np.linalg.eigvalsh(R)[0]
    return res<1e-10 and m>0,m,(X1,X2,N)
def symanti(d):
    P=[];Q=[]
    for i in range(d):
        for j in range(i,d):
            v=np.zeros((d,d)); v[i,j]=v[j,i]=1; P.append(v.ravel()/np.linalg.norm(v))
            if j>i: w=np.zeros((d,d)); w[i,j]=1;w[j,i]=-1; Q.append(w.ravel()/np.sqrt(2))
    return np.array(P),np.array(Q)
def pair(m1,m2):
    k=np.kron; return k(m1[0],m2[0]),k(m1[1],m2[0])+k(m1[0],m2[1]),k(m1[2],m2[0])+k(m1[0],m2[2])
def res(V,m): return tuple(V@x@V.T for x in m)
def sectors2(B,A):
    """unweighted two-copy sectors [(name,power of (1-p),power of p,mult,(R,D1,D2))]"""
    sB,aB=symanti(2); sA,aA=symanti(4); BB=pair(B,B); AA=pair(A,A)
    return [('BBs',2,0,1,res(sB,BB)),('BBa',2,0,1,res(aB,BB)),('BA',1,1,2,pair(B,A)),('AAs',0,2,1,res(sA,AA)),('AAa',0,2,1,res(aA,AA))]
sx=np.array([[0,1.],[1,0]]); sz=np.diag([1.,-1]); I=np.eye(2)
B0=((I+.8*sx)/2,sz/2,.3*sx)
