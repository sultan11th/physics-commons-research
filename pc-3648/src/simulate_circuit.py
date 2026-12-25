# End-to-end check: Monte Carlo of the time-reversal-symmetric circuit against tr T^L of the space transfer matrix.
# Circuit: F = calU D calW D^T, D = tensor product of independent Haar u_x, gates S exp(i J ZZ/4). usage: simulate_circuit.py SAMPLES
import numpy as np, sys
from math import pi
def gate(J): return np.eye(4)[[0,2,1,3]]@np.diag(np.exp(1j*J/4*np.array([1,-1,-1,1])))
def shift(n):
    N=2**n; P=np.zeros((N,N))
    for x in range(N): P[((x<<1)|(x>>(n-1)))&(N-1),x]=1
    return P
def layer(J,k):
    m=np.eye(1)
    for _ in range(k): m=np.kron(m,gate(J))
    return m
def transfer(t,J,Jp):
    # T restricted to operators commuting with SU(2) (range of the Haar average)
    n=2*t;N=2**n
    Sz=np.array([n-2*bin(x).count('1') for x in range(N)])
    Sm=np.zeros((N,N))
    for x in range(N):
        for i in range(n):
            if not (x>>i)&1: Sm[x|(1<<i),x]=1
    B=[]
    for m in range(0,n+1,2):
        idx=np.nonzero(Sz==m)[0]
        u,s,vh=np.linalg.svd(Sm.T[:,idx]); r=(s>1e-9).sum(); hw=vh[r:].T
        V=np.zeros((N,hw.shape[1])); V[idx]=hw; f=[V]
        for _ in range(m):
            V=Sm@V; V=V/np.linalg.norm(V[:,0]); f.append(V)
        for a in range(hw.shape[1]):
            for b in range(hw.shape[1]): B.append(sum(np.outer(V[:,a],V[:,b]) for V in f).ravel()/np.sqrt(m+1))
    B=np.array(B).T; P=shift(n); V=layer(J,t); Vp=P@layer(Jp,t)@P.T
    ad=lambda F:np.array([(F@b.reshape(N,N)@F.conj().T).ravel() for b in B.T]).T
    return (B.T@ad(V))@(B.T@ad(Vp))
def mc(job):
    J,Jp,L,samples,seed=job; rng=np.random.default_rng(seed)
    n=2*L; P=shift(n); U=layer(J,L); W=P@layer(Jp,L)@P.T; r=np.empty((samples,3))
    for k in range(samples):
        D=np.eye(1)
        for _ in range(n):
            q=rng.normal(size=4); q/=np.linalg.norm(q)
            D=np.kron(D,np.array([[q[0]+1j*q[3],q[2]+1j*q[1]],[-q[2]+1j*q[1],q[0]-1j*q[3]]]))
        F=U@D@W@D.T; F2=F@F
        r[k]=abs(np.array([np.trace(F),np.trace(F2),(F*F2.T).sum()]))**2
    return r
if __name__=='__main__':
    from multiprocessing import Pool
    S=int(sys.argv[1]); par=((pi,pi),(1.9,1.1),(pi,1.1)); C=8
    jobs=[(J,Jp,L,S//C,100000*a+1000*L+c) for a,(J,Jp) in enumerate(par) for L in (4,3,2,1) for c in range(C)]
    with Pool(24) as pool: res=dict(zip(jobs,pool.map(mc,jobs,chunksize=1)))
    for J,Jp in par:
        ev={t:np.linalg.eigvals(transfer(t,J,Jp)) for t in (1,2,3)}
        for t,e in ev.items():
            w=np.sort(abs(e))[::-1]; print(f'J={J:.3f} Jp={Jp:.3f} t={t}: eigenvalues of modulus 1: {(w>1-1e-9).sum()}, next modulus {max(w[w<1-1e-9],default=0):.4f}, tr T^30 = {(e**30).sum().real:.4f}')
        for L in (1,2,3,4):
            r=np.concatenate([v for k,v in res.items() if k[:3]==(J,Jp,L)]); m=r.mean(0); d=r.std(0)/len(r)**.5
            print(f'  L={L} samples {len(r)}: ','  '.join(f't={t}: circuit {m[t-1]:.3f}+-{d[t-1]:.3f}, tr T^L {(ev[t]**L).sum().real:.3f}' for t in ev),flush=True)
