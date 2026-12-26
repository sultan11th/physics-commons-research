import sys, numpy as np
from scipy.linalg import expm
def liou(H,L):
    d=len(L);I=np.eye(d);K=-1j*H-0.5*L.conj().T@L
    return np.kron(K,I)+np.kron(I,K.conj())+np.kron(L,L.conj())
def fixH(L,vecs):
    # Hermitian H such that (-iH-L^dag L/2) v in C v for orthonormal vecs with compatible entries
    d=len(L);P=sum(np.outer(v,v.conj()) for v in vecs);G=L.conj().T@L
    H=np.zeros((d,d),complex)
    Q=np.eye(d)-P
    A=0.5j*Q@G@P
    H=A+A.conj().T
    mis=max(abs(vecs[i].conj()@G@vecs[j]) for i in range(len(vecs)) for j in range(len(vecs)) if i!=j) if len(vecs)>1 else 0
    return H,mis
def model(D=(1j,.5,-.5,1.),c=(1,1,1)):
    M=np.diag(np.array(D,complex))
    for i in range(3): M[i+1,i]=c[i]
    L=np.zeros((5,5),complex);L[:4,:4]=M
    return L
if __name__=="__main__":
    L=model();I5=np.eye(5,dtype=complex);chi=I5[0];u=I5[3];l=I5[4]
    ev,V=np.linalg.eig(L[:4,:4]);print("min overlap of eigenvectors",min(abs(V[:,i].conj()@V[:,j]) for i in range(4) for j in range(i)))
    Hb,mis=fixH(L,[chi,u]);H0,_=fixH(L,[u]);print("mismatch",mis)
    Lb=liou(Hb,L);L0=liou(H0,L)
    e=np.linalg.eigvals(L0);e=e[np.argsort(-e.real)];print("recycle slow eigenvalues",np.round(e[:4],4))
    g=-e[2].real
    W1=I5.copy();W1[[3,4]]=W1[[4,3]]            # swap u<->l
    # W2: u->chi, l->u, chi->l
    W2=np.zeros((5,5),complex);W2[0,3]=1;W2[3,4]=1;W2[4,0]=1;W2[1,1]=W2[2,2]=1
    S=lambda W:np.kron(W,W.conj())
    lv=L.T.reshape(-1)  # Tr(L rho)= sum L_ij rho_ji
    d2=25
    for m in [.2,.1,.05,.025,.0125,.00625]:
        tau=4/g*np.log(1/m)
        Eb=expm(Lb*m)
        r=np.outer(chi,chi.conj()).reshape(-1)
        delta=(Eb@r).reshape(5,5)[3,3].real
        # two-branch integral via bilinear augmented system: J'=Im(x1 conj x2)
        def seg(Lv,t):
            N=d2*d2;A=np.zeros((N+1,N+1),complex)
            A[:N,:N]=np.kron(Lv,np.eye(d2))+np.kron(np.eye(d2),Lv.conj());A[N,:N]=np.kron(lv,lv.conj())
            return expm(A*t)
        def big(W):
            s=S(W);B=np.eye(d2*d2+1,dtype=complex);B[:-1,:-1]=np.kron(s,s.conj());return B
        C=big(W2)@seg(L0,tau)@big(W1)@seg(Lb,m)
        r2=np.outer(u,u.conj()).reshape(-1);x0=np.append(np.kron(r,r2.conj()),0)
        n=max(1,int(.5/delta));x=np.linalg.matrix_power(C,n)@x0
        T=n*(m+tau);J=x[-1].imag
        print(f"m={m} delta/m^3={delta/m**3:.4f} n={n} T={T:.3e} J={J:.4e} J/(n m)={J/n/m:.4f} QFI/T>={8*J*J/T:.4e} /(T^(4/3)/log)={8*J*J/(T/np.log(T))**(4/3):.4e}",flush=True)
