# exploratory: N=3, d=2, S_3-symmetric rotation scalars. Growth matrix of the regular solutions of M^1.
import numpy as np, sys
from scipy.special import hyp1f1, lpmv, gamma
def LLNN(r,xi,d):
    z=-r*r/4
    LL=(d-1)/d*(hyp1f1(-xi/2,d/2+1,z)-1)
    g=hyp1f1(-xi/2,d/2,z)-1            # trace/(d-1)
    NN=g-LL/(d-1)
    return LL,NN
def norm_const(xi,d):                   # LL -> K (d-1) r^xi
    return gamma(d/2+1)/gamma(d/2+1+xi/2)/4**(xi/2)/d
def ideal(r,xi,d):
    K=norm_const(xi,d); return K*(d-1)*r**xi, K*(d-1+xi)*r**xi
def basis(J):
    return [(j,m) for j in range(J+1) for m in range(0,j+1,3) if (j-m)%2==0]
def setup(J,nt=48,nf=96):
    c,w=np.polynomial.legendre.leggauss(nt); f=(np.arange(nf)+.37)*2*np.pi/nf
    C,F=np.meshgrid(c,f,indexing='ij'); W=(w[:,None]*np.ones(nf)*2*np.pi/nf).ravel(); C=C.ravel();F=F.ravel()
    S=np.sqrt(1-C**2)
    # point on S^3 with n=(a-b,2x.y,2 x^y)=(S cosF,S sinF,C): complex z1=x1+i x2, z2=y1+i y2
    a=(1+S*np.cos(F))/2;b=(1-S*np.cos(F))/2
    x=np.stack([np.sqrt(a),0*a],1); y=np.stack([S*np.sin(F)/2/np.sqrt(a), C/2/np.sqrt(a)],1)
    X=np.concatenate([x,y],1)
    # gradients of n1,n2,n3
    g1=np.concatenate([2*x,-2*y],1); g2=np.concatenate([2*y,2*x],1)
    g3=2*np.stack([y[:,1],-y[:,0],-x[:,1],x[:,0]],1)
    # tangential projection: gradients of theta-coordinate c=n3/|n| and angle F
    P=lambda g:g-(g*X).sum(1)[:,None]*X
    gc=P(g3); gF=(np.cos(F)[:,None]*P(g2)-np.sin(F)[:,None]*P(g1))/S[:,None]
    Y=[];G=[]
    for j,m in basis(J):
        p=lpmv(m,j,C); dp=((j*C*p-(j+m)*(lpmv(m,j-1,C) if j>0 else 0*C)))/(C*C-1)
        y_=p*np.cos(m*F); gr=dp[:,None]*np.cos(m*F)[:,None]*gc-(m*p*np.sin(m*F))[:,None]*gF
        n=np.sqrt((W*y_**2).sum()); Y.append(y_/n);G.append(gr/n)
    return X,W,np.array(Y),np.array(G)
def Amat(X,xi,kap,reg):
    s2,s6=np.sqrt(2),np.sqrt(6); I=np.eye(2)
    R=np.array([[1/s2,1/s6],[-1/s2,1/s6],[0,-2/s6]])    # a_n=R[n,0]px+R[n,1]py ; x_n same matrix
    pos=np.einsum('na,qai->qni',R,X.reshape(-1,2,2))
    A=np.zeros((len(X),4,4))
    for n,m in((0,1),(0,2),(1,2)):
        r=pos[:,n]-pos[:,m]; rr=np.sqrt((r**2).sum(1)); L,T=(LLNN if reg else ideal)(rr,xi,2)
        u=r/rr[:,None]; d=T[:,None,None]*I+(L-T)[:,None,None]*u[:,:,None]*u[:,None,:]
        K=-np.outer(R[n],R[m]); K=(K+K.T)/2
        A+=np.einsum('ab,qij->qaibj',K,d).reshape(-1,4,4)
    return A+(kap*np.eye(4) if reg else 0)
def abc(S,A):
    X,W,Y,G=S
    AX=np.einsum('qij,qj->qi',A,X); rr=(AX*X).sum(1)
    a=np.einsum('q,iq,jq->ij',W*rr,Y,Y); AG=np.einsum('qij,kqj->kqi',A,G)
    b=np.einsum('q,iq,jq->ij',W,Y,(AG*X).sum(2)); c=np.einsum('q,iqk,jqk->ij',W,G,AG)
    return a,b,c
def pencil(S,xi,D=4):
    a,b,c=abc(S,Amat(S[0],xi,0,False))
    # (r^{D-1+xi}(a phi'+b phi/r))' = r^{D-2+xi}(b^T phi'+c phi/r), phi=r^z
    n=len(a); q=D-2+xi; ai=np.linalg.inv(a)
    # z^2 a + z(b+q a-b^T) + q b - c =0
    M=np.block([[np.zeros((n,n)),np.eye(n)],[-ai@(q*b-c),-ai@(b-b.T+q*a)]])
    w,v=np.linalg.eig(M); o=np.argsort(w.real); return w[o],v[:n,o]
def growth(S,xi,kap,R0=1e-2,R1=1e4,h=0.02,D=4):
    js=np.array([2*j for j,m in basis(S[2].shape[0]*3)][:len(S[2])],float)
    t=np.log(R0); n=int((np.log(R1)-t)/h); St=None; out=[]
    def co(t): 
        r=np.exp(t); return abc(S,Amat(S[0]*r,xi,kap,True))
    k0=co(t); St=k0[0]@np.diag(js)
    f=lambda St,k:k[2]-(D-2)*St-(St-k[1].T)@np.linalg.solve(k[0],St-k[1])
    return k0,St,f,co,n,h
if __name__=='__main__':
    J=int(sys.argv[1])
    S=setup(J); print(basis(J)[:12], abs(S[2]@(S[1][:,None]*S[2].T)-np.eye(len(S[2]))).max())
    for xi in(.25,.5,1.,1.5):
        w,_=pencil(S,xi); w=w[w.real>-1e-6]; print(xi,'pencil',np.round(w[:7],5))
