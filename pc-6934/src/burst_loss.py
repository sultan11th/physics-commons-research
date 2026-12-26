import numpy as np, scipy.linalg as sl
def Mn(n):
    dg=[1j]+list(np.linspace(.6,-.6,n-2))+[1]
    return np.diag(np.array(dg,complex))+np.diag(np.ones(n-1),-1)
def lind(k,L):
    d=len(L); I=np.eye(d); return np.kron(k,I)+np.kron(I,k.conj())+np.kron(L,L.conj())   # row-major
for n in (3,4,5,6):
    M=Mn(n); R=M.conj().T@M; 
    # k = -iH - R/2, k_ab=0 for a>b+1, plus column 0 and column n-1 diagonal only
    H=np.zeros((n,n),complex)
    for a in range(n):
        for b in range(a):
            if a>b+1 or b==0: H[a,b]=1j*R[a,b]/2        # -iH_ab = R_ab/2
    for a in range(n-1): H[n-1,a]=0
    # column u=n-1: k_{a,u}=0 -> -iH_{a,u}=R_{a,u}/2 -> H_{u,a}=conj(H_{a,u})
    H=np.tril(H,-1)
    for a in range(n-1): H[n-1,a]=np.conj(1j*R[a,n-1]/2)
    H=H+H.conj().T; k=-1j*H-R/2
    bad=max(abs(k[a,b]) for a in range(n) for b in range(n) if a>b+1)
    S=lind(k,M); r=[]
    for m in (.4,.2,.1,.05):
        E=sl.expm(S*m); X=(E@np.eye(n*n)[:,0]).reshape(n,n); r.append(X[-1,-1].real)
    print(n,'hess',bad,'k chi',abs(k[1:,0]).max(),'k u',abs(k[:-1,-1]).max(),'loss/m^(n-1)',[round(x/m**(n-1),5) for x,m in zip(r,(.4,.2,.1,.05))])
