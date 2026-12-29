# tests: SD identities by exact Lie-algebra sums; delta3 on SU(2)/SU(3) by Monte Carlo of strips; Haar checks
import numpy as np, sys
rng=np.random.default_rng(5)
def haar(N,size=None):
    m=1 if size is None else size
    Z=(rng.normal(size=(m,N,N))+1j*rng.normal(size=(m,N,N)))/2**.5
    Q,R=np.linalg.qr(Z); d=np.einsum('kii->ki',R); Q=Q*(d/abs(d))[:,None,:]
    det=np.linalg.det(Q); Q=Q*(det**(-1/N))[:,None,None]
    return Q[0] if size is None else Q
def basis(N):
    B=[]
    for i in range(N):
        for j in range(i+1,N):
            E=np.zeros((N,N),complex);E[i,j]=1;E[j,i]=-1;B.append(E/2**.5)
            E=np.zeros((N,N),complex);E[i,j]=1j;E[j,i]=1j;B.append(E/2**.5)
    for k in range(1,N):
        D=np.zeros((N,N),complex)
        for i in range(k): D[i,i]=1j
        D[k,k]=-1j*k; B.append(D/(k*(k+1))**.5)
    return B
from scipy.linalg import expm
def lap(F,V,N,h=1e-3):
    s=0
    for T in basis(N):
        s=s+(F(V@expm(h*T))+F(V@expm(-h*T))-2*F(V))/h**2
    return s
def P(M):
    A=(M-M.conj().T)/2; return A-np.trace(A)/len(M)*np.eye(len(M))
tr=lambda M:np.trace(M)/len(M)
for N in (2,3,4,5):
    V=haar(N);K=haar(N);I=np.eye(N)
    G=lambda V:-P(V@K)@(V@K)
    if N==2: H=lambda V:.25*(V@K)*tr(V@K); g0=None
    else:
        x=N/(2*(N*N-4)); H=lambda V:.5*(x*((V@K)@(V@K)-2*(V@K)*tr(V@K))+(V@K)*np.conj(tr(V@K))/(2*N))
    D=lap(H,V,N)-G(V); dev=D-np.trace(D)/N*I
    # dG along Z
    Ke=haar(N); Xe=lambda V:np.trace(Ke@V).real
    Z=-P(Ke@V); F=lambda V:(V@K)
    h=1e-5; g=sum((F(V@expm(h*T))-F(V@expm(-h*T)))/(2*h)*(Xe(V@expm(h*T))-Xe(V@expm(-h*T)))/(2*h) for T in basis(N))
    print(N,'Delta H - G traceless residual %.1e'%abs(dev).max(),'scalar',np.round(np.trace(D)/N,5),'grad pairing %.1e'%abs(g-V@Z@K).max(),'c_N',abs(lap(F,V,N)+(N-1/N)*F(V)).max())
# strip test: MC of three-square strip for E[U]^0 with Metropolis-free reweighting is noisy; use heat: small graph exact? do importance: SU(2), Langevin-free
def test_delta(N,b,edges_,nv,steps=4000,chains=400,l=0):
    # Metropolis on vertices, fixed random A,B ; returns ||E[U_l]^0||/sqrtN (antisym proj too)
    A=[haar(N) for _ in edges_];B=[haar(N) for _ in edges_]
    # choose A,B with holonomy maximal: identity and -ish random
    V=haar(N,nv*chains).reshape(chains,nv,N,N); s=N*b
    acc=np.zeros((N,N),complex);cnt=0; Bh=[x.conj().T for x in B]
    dag=lambda M:np.conj(np.swapaxes(M,-1,-2))
    def Us(V,i): x,y=edges_[i]; return A[i]@V[:,y]@Bh[i]@dag(V[:,x])
    inc=[[i for i,e in enumerate(edges_) if v in e] for v in range(nv)]
    for t in range(steps):
        for v in range(nv):
            W=V.copy(); W[:,v]=haar(N,chains)
            d=sum(s*(np.einsum('kii->k',Us(W,i)).real-np.einsum('kii->k',Us(V,i)).real) for i in inc[v])
            ok=rng.random(chains)<np.exp(d); V[ok]=W[ok]
        if t>50:
            x,y=edges_[l]; U=V[:,y]@Bh[l]@dag(V[:,x])@A[l]
            acc+=U.sum(0);cnt+=chains
    E=acc/cnt; E0=E-np.trace(E)/N*np.eye(N); return np.linalg.norm(E0)/N**.5, np.linalg.norm(P(E))/N**.5, cnt**-.5
sq=[(0,1),(1,2),(3,2),(0,3)]
for N in (2,3):
    for b in (.1,.2): print('square N',N,'b',b,'delta/b^3 (E0, P), noise/b^3',[round(z/b**3,2) for z in test_delta(N,b,sq,4,steps=1500)])
