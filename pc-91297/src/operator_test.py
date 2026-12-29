"""Random float test with full matrices: exact loss, cost of the hybrid test, its bound, yield bound, final gap.
Prints the smallest slack of: numerator formula, cost bound, loss bound (4), yield bound (3), final gap.
Run: python3 -I operator_test.py SEED (about 45 s)."""
import numpy as np, sys, time
from numpy.linalg import eigh
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def paulis(N):
    out=[]
    for j in range(N):
        out.append([np.kron(np.kron(np.eye(2**j),p),np.eye(2**(N-1-j))) for p in s])
    return out
def bop(Bs,ta):
    return [sum(B[a,c]*ta[j][c] for j,B in enumerate(Bs) for c in range(3)) for a in range(3)]

rng=np.random.default_rng(int(sys.argv[1]))
def comm(A,B): return A@B-B@A
sig=[np.kron(p,np.eye(2)) for p in s];sigp=[np.kron(np.eye(2),p) for p in s]
P4=(np.eye(4)-sum(sig[i]@sigp[i] for i in range(3)))/4
TA={N:paulis(N) for N in range(1,5)}
def phi(Bs,n,k,b):
    M=2**len(Bs);H=.5*sum(np.kron(sig[a],n[a]*np.eye(M)+b[a])+np.kron(sigp[a],n[a]*np.eye(M)) for a in range(3))
    w,v=np.linalg.eigh(H);P=np.kron(P4,np.eye(M));Pt=v.conj().T@P@v
    d=w[:,None]-w[None,:];return ((np.abs(Pt)**2)*(k*k/(k*k+d*d))).sum()/M,H,P
mn=[9]*6;t0=time.time();cnt=0
while time.time()-t0<45:
    N=int(rng.integers(1,5));ta=TA[N];M=2**N
    Bs=rng.normal(size=(N,3,3))*rng.choice([.03,.3,1],size=(1,3,1),p=[.3,.3,.4])*np.exp(.5*rng.normal(size=(N,1,1)))
    if rng.random()<.3: Bs=np.einsum('ij,njk->nik',np.diag([1,rng.random()*.5,rng.random()*.5]),np.array([np.eye(3)]*N))*rng.choice([-1,1],size=(N,1,3))
    h=np.exp(rng.uniform(-2,6));Bs*=np.sqrt(h/(Bs**2).sum());k=np.exp(rng.uniform(-6,2));z=k*k
    G=sum(B@B.T for B in Bs);ev,O=np.linalg.eigh(G);O=O[:,::-1];O[:,2]*=np.linalg.det(O)
    Bs=np.array([O.T@B for B in Bs]);b=bop(Bs,ta);n=rng.normal(size=3);n/=np.linalg.norm(n)
    if rng.random()<.3:n=np.eye(3)[rng.integers(3)]
    ph,H,P=phi(Bs,n,k,b);g=ev[2]/h;e=1-g
    wx,vx=np.linalg.eigh(b[0]);F=vx*np.where(abs(wx)>1e-9*np.sqrt(h),np.sign(wx),0)@vx.conj().T
    a=np.abs(wx).mean()/np.sqrt(h);mu=2*a/(1+e)*rng.choice([1,.5,1.4])
    U=[F,mu/np.sqrt(h)*b[1],mu/np.sqrt(h)*b[2]]
    J=sum(np.kron(sig[i],U[i]) for i in range(3));Y=comm(J,P)
    LP=comm(H,P);LY=comm(H,Y);ip=lambda A,B:np.vdot(A,B)/M
    num=ip(Y,LP);cost=z*ip(Y,Y).real+ip(LY,LY).real
    xs=np.linalg.norm(Bs[:,0,:],axis=1);th=1
    n1=a+mu*e;c0=1+g+4*a*e*mu+mu*mu*e*(1+5*e);w=1+mu*mu*e
    cb=h*c0+2*(1+z)*w
    mn[0]=min(mn[0],-abs(num-np.sqrt(h)*n1)/np.sqrt(h));mn[1]=min(mn[1],(cb-cost)/cb)
    mn[2]=min(mn[2],(1-ph)-abs(num)**2/cost)
    mn[3]=min(mn[3],ph-(.25+.25/(1+h)+z/2/(z+h)))
    n2=rng.normal(size=3);n2/=np.linalg.norm(n2);D=max(abs(phi(Bs,n2,k,b)[0]-ph),0);mn[4]=min(mn[4],.5-D-h/400/(1+h)**2);cnt+=1
print(cnt,[float(x) for x in mn[:5]])
