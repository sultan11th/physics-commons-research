# exact chain by even and odd sectors. prints sup deviation in the bulk, B, and L1 distances of one-interval kernels
import sys,numpy as np
from scipy.linalg import expm
def chain(N,L,tol=1e-10):
    p=1/L; q=1-p; i=np.arange(1,N+2); V=np.sqrt(2/(N+2))*np.sin(np.pi*np.outer(i,i)/(N+2)); e=2*np.cos(np.pi*i/(N+2))
    U=(V*np.exp(1j*e))@V.T; S=U[1:N,1:N]; bR=U[N,1:N]; bL=U[0,1:N]
    n=N-1; h=n//2; c=n-2*h            # sites 1..n, reflection s->n+1-s
    T=np.zeros((n,n))                 # columns: even then odd sector basis
    r=1/np.sqrt(2)
    for a in range(h): T[a,a]=T[n-1-a,a]=r; T[a,h+c+a]=r; T[n-1-a,h+c+a]=-r
    if c: T[h,h]=1
    ne=h+c; SE=T[:,:ne].T@S@T[:,:ne]; SO=T[:,ne:].T@S@T[:,ne:]
    XE=np.eye(ne,dtype=complex); XO=np.eye(h,dtype=complex); be=bR@T[:,:ne]; bo=bR@T[:,ne:]
    P1=np.zeros((h,h)); P2=np.zeros((h,h)); Pm=np.zeros(h); aR=np.zeros(h); aL=np.zeros(h); w=1.
    while w>tol:
        x=be@XE; y=bo@XO; u=x[:h]; aR+=w*abs(u*r+y*r)**2; aL+=w*abs(u*r-y*r)**2
        XE=SE@XE; XO=SO@XO; D=XE[:h,:h]
        P1+=p*w*abs((D+XO)/2)**2; P2+=p*w*abs((D-XO)/2)**2      # y=a and y=mirror(a), x in the left half
        if c: Pm+=p*w*abs(XE[h,:h]*r)**2
        w*=q
    x=np.arange(1,h+1); P1=P1.T; P2=P2.T
    # F odd: F=(P1-P2)F+p d
    d=P1@x+P2@(N-x)+Pm*(N/2)+N*aR-x
    F=np.linalg.solve(np.eye(h)-P1+P2,p*d)
    B=p*p/(2-p)*np.sum((F+p*x)*d)
    return x,F,d,B,aL+aR,P1,P2
if __name__=="__main__":
    ell=2.324810223701
    for a in sys.argv[1:]:
        L,N=map(int,a.split(',')); x,F,d,B,ab,P1,P2=chain(N,L); s=1-2*x/N
        out=[np.max(abs(F-ell*s)[x>=eta*N]) for eta in (.1,.2,.3)]
        print("1/p",L,"N",N,"Np",N/L,"B %.6f"%B,"sup dev eta=.1,.2,.3:",np.round(out,6),"max|F| %.4f"%abs(F).max(),"kink-free F/(1-2x/N) at .3: %.6f"%(F/s)[int(.3*N)-1],flush=True)
