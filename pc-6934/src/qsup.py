import numpy as np, sys
from scipy.linalg import expm
# QFI for constant H without projection, by a linear system on two-copy space
def liou(H,L):
    d=len(H);I=np.eye(d);LL=L.conj().T@L
    # row-major vec: A X B -> kron(A,B^T)
    return -1j*(np.kron(H,I)-np.kron(I,H.T))+np.kron(L,L.conj())-.5*np.kron(LL,I)-.5*np.kron(I,LL.T)
def gen(H,L):
    d=len(H);I=np.eye(d);S=liou(H,L);D=d*d
    S2=np.kron(S,np.eye(D))+np.kron(np.eye(D),S)
    inL=np.kron(L,I); inR=np.kron(I,L.conj())       # X->L X ,  X->X L^dag
    src=np.kron(inL,inR)
    vI=np.eye(d).reshape(-1)
    fL=vI@inL                       # Tr(L X)
    fLd=vI@np.kron(L.conj().T,I)    # Tr(L^dag X)
    # u=E(L rho), ud=E(rho L^dag)=u^dag ; |Tr(L^dag u)|^2=Tr(L^dag u)Tr(L ud); |Tr(L u)|^2=Tr(L u)Tr(L^dag ud)
    out=np.kron(fLd,fL)-np.kron(fL,fLd)
    N=D*D
    M=np.zeros((2*N+1,2*N+1),complex)
    M[:N,:N]=S2; M[N:2*N,N:2*N]=S2; M[N:2*N,:N]=src; M[2*N,N:2*N]=2*out
    return M,S
def nphot(S,L,rho,Ts):
    d=len(L);D=d*d
    M=np.zeros((D+1,D+1),complex);M[:D,:D]=S
    M[D,:D]=(np.eye(d).reshape(-1)@np.kron(L,L.conj()))
    return [ (expm(M*T)@np.r_[rho.reshape(-1),0])[-1].real for T in Ts]
