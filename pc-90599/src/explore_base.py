import numpy as np,sys
P=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
def H(m):
    n=m+1;h=np.zeros((2**n,)*2)
    for i in range(m):
        for a in (1,2,3):
            o=np.eye(1)
            for j in range(n): o=np.kron(o,P[a] if j in(i,i+1) else P[0])
            h=h+o.real/4
    return h
def pauli(M,n):
    T=np.array([[P[a][j,i]/2 for i in range(2) for j in range(2)] for a in range(4)])  # coefficient=tr(P M)/2
    X=M.reshape([2]*(2*n)); X=X.transpose([k for i in range(n) for k in(i,n+i)]).reshape([4]*n).astype(complex)
    for i in range(n): X=np.moveaxis(np.tensordot(T,X,axes=(1,i)),0,i)
    return X.real
def site():
    T=np.zeros((4,4,4))
    T[0,0,0]=1
    for a in(1,2,3): T[0,a,a]=T[a,a,0]=1;T[a,0,a]=1   # (left,phys,right)
    return T
def Dt(m,b):
    T=site();v=T[0]  # phys,right
    for i in range(m):
        w=np.array([0,b,b,b]);v=np.tensordot(v*w,T,axes=(-1,0))
    return v[...,0]
for beta in map(float,sys.argv[2:]):
    A=(3*np.exp(-beta/4)+np.exp(3*beta/4))/4;B=(np.exp(-beta/4)-np.exp(3*beta/4))/4;b=B/A
    K=1/(1+6*b);K1=1/(1+3*b);D=[np.array([0,1.,1,1])*0+np.array([1.,0,0,0])];E=[D[0]]
    print("beta",beta,"b",b,"K",K,"K1",K1)
    for m in range(1,int(sys.argv[1])+1):
        w,U=np.linalg.eigh(H(m));e=pauli((U*np.exp(-beta*w))@U.T,m+1)/A**m
        d=e.copy()
        # last run: E_m = E_{m-1}x1 + sum_k E_{m-k-1} D_k + D_m
        one=D[0]
        d-=np.multiply.outer(E[m-1],one)
        for k in range(1,m): d-=np.multiply.outer(E[m-k-1],D[k])
        E.append(e);D.append(d);x=d-Dt(m,b)
        r=abs(x).sum()
        print(m,"D %.3e Delta %.3e  r*K^(m+2) %.3e"%(abs(d).sum(),r,r*K**(m+2)), "id %.2e"%x.flat[0], [ "%.2e"%x[tuple(1 if j in(p,q) else 0 for j in range(m+1))] for p in range(m+1) for q in range(p+1,m+1)][:6] if m<4 else "")
