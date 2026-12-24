# search for a violation of inequality (E1) of Proposition F. usage: SEED SECONDS KIND, KIND in W3 W4 choi dec
# W3, W4: extremal block-positive matrices on C^3 x C^3 and C^3 x C^4 from ../runs/extremal_witnesses.npz (found by a search)
import sys,time,os
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); kind=sys.argv[3]
D=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','runs','extremal_witnesses.npz'))
def gam(C,n): return C.reshape(3,n,3,n).transpose(0,3,2,1).reshape(3*n,3*n)
def psd(d,r,rng):
    G=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r)); return G@G.conj().T
def choi(rng,n=3):
    # generalized Choi maps a+b+c=2 type: Phi[a,b,c] extremal: 0<=a<=1, bc=(1-a)^2, a+b+c=2
    a=rng.uniform(0,1); s=2-a; p=(1-a)**2; d=s*s-4*p; B=(s+np.sqrt(d))/2; c=s-B
    if rng.random()<.5: B,c=c,B
    C=np.zeros((9,9),complex)
    for i in range(3):
        for j in range(3):
            C[3*i+j,3*i+j]+= [a,B,c][(j-i)%3]
            if i!=j: C[3*i+i,3*j+j]-=1
    return C
def cn(M,n,F=None):
    d=3*n
    if F is not None: G=np.kron(np.eye(3),F); M=G@M@G.conj().T
    t=np.einsum('iaja->ij',M.reshape(3,n,3,n)); w,U=np.linalg.eigh(t); G=np.kron((U*w**-.5)@U.conj().T,np.eye(n)); return G@M@G.conj().T
def filt(n): return np.eye(n)+rng.choice([0,.4,1])*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
def draw():
    if kind in('W3','W4'):
        A=D[kind]; n=int(kind[1]); M=A[rng.integers(len(A))]; d=3*n
        if n==3 and rng.random()<.5: M=M.reshape(3,3,3,3).transpose(1,0,3,2).reshape(9,9)
        if rng.random()<.5: M=gam(M,n)
        return cn(M,n,filt(n)),n
    if kind=='choi': return cn(choi(rng),3,filt(3)),3
    n=int(rng.integers(2,4)); return cn(gam(psd(3*n,int(rng.integers(1,3)),rng),n)+rng.random()*psd(3*n,1,rng),n),n
# violation of E1: min over unit phi=(p,f) scaled and w perp u of x M[u]+2 sqrt x Re<u|X|f>+1+M[w] ; minimise over p in C^{2n}, f unit, w perp p
t0=time.time(); worst=9; N=0; cnt=0
while time.time()-t0<T0:
    C,n=draw(); q=2*n; M=C[:q,:q]+np.eye(q); 
    # rotate rows: random unitary on A
    Q=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]; G=np.kron(Q,np.eye(n)); C=G@C@G.conj().T
    def f(z):
        A=np.linalg.svd((z[:6]+1j*z[6:12]).reshape(3,2),full_matrices=True)[0]; G=np.kron(A.conj().T,np.eye(n)); D=G@C@G.conj().T; M=D[:q,:q]+np.eye(q); X=D[:q,q:]
        w=z[12:12+q]+1j*z[12+q:12+2*q]; w=w/np.linalg.norm(w); P=np.eye(q)-np.outer(w,w.conj())
        c=1+(w.conj()@M@w).real
        # min over u perp w, f: c*M - X X^* restricted to w^perp must be >=0
        B=np.linalg.svd(P)[0][:,:q-1]; return np.linalg.eigvalsh(B.conj().T@(c*M-X@X.conj().T)@B)[0]
    z=rng.normal(size=12+2*q); r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=80)); N+=1; worst=min(worst,r.fun); cnt+=r.fun<-1e-6
print(kind,'C:',N,'min eig of (1+M[w])M-XX* on w^perp: %.6f'%worst,'violations',cnt)
