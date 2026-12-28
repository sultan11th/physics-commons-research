"""Physical minimum -log(s_L(tau/sqrt L))/L for several inclinations (numerical test, not part of the proof).
python3 -I physical_inclinations.py INC TAU2 OUTFILE L1 L2 ...   (INC in radians)"""
import sys, mpmath as mp, numpy as np
def gl(M):
    xs=[];ws=[]
    for i in range(1,M//2+1):
        x=mp.cos(mp.pi*(i-mp.mpf(1)/4)/(M+mp.mpf(1)/2)); last=False
        while True:
            p0,p1=mp.mpf(1),x
            for k in range(2,M+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=M*(x*p1-p0)/(x*x-1)
            if last: break
            dx=p1/dp; x-=dx; last=abs(dx)<mp.mpf(10)**(-mp.mp.dps*0.55)
        w=2/((1-x*x)*dp*dp); xs+=[x,-x]; ws+=[w,w]
    return xs,ws
def gram(sig2,n,dps,M):
    """Gram matrix of G_sigma*(r r^j 1_{|x|<1}), j=0..n, by Gauss-Legendre in the angle"""
    mp.mp.dps=dps; Sc=1<<int(dps*3.33); fx=lambda v:int(mp.nint(v*Sc)); xs,ws=gl(M)
    ph=[mp.pi/4*(1+x) for x in xs]; w=[mp.pi/4*v for v in ws]; Xs=[mp.sin(t) for t in ph]; Rr=[mp.cos(t) for t in ph]
    c=1/(4*mp.mpf(sig2)); pr=2*mp.sqrt(c/mp.pi); g=lambda z:mp.exp(-c*z*z)
    K=np.array([[fx(pr*(g(Xs[i]-Xs[k])+g(Xs[i]+Xs[k]))) for k in range(M)] for i in range(M)],dtype=object)
    F=np.empty((n+1,M),dtype=object); cur=[fx(w[k]*Rr[k]**2) for k in range(M)]; Ri=[fx(r) for r in Rr]
    for j in range(n+1): F[j]=cur; cur=[(u*v)//Sc for u,v in zip(cur,Ri)]
    H=(((F@K)//Sc)@F.T)//Sc
    return [[mp.mpf(int(H[i,j]))/Sc for j in range(n+1)] for i in range(n+1)]
def physical(L,T,inc):
    dps=int(4.6*L)+70; H=gram(mp.mpf(T)/L,L+1,dps,3*L+70); c=mp.cos(inc); s=mp.sin(inc)
    I=[[mp.mpf(0)]*(L+4) for _ in range(L+4)]                # I[u][v]=int cos^u sin^v over (-pi/2,pi/2)
    for u in range(L+4):
        for v in range(0,L+4-u,2): I[u][v]=mp.beta(mp.mpf(u+1)/2,mp.mpf(v+1)/2)
    mom=lambda k,j: mp.fsum(mp.binomial(j,v)*c**(j-v)*s**v*I[j-v+k][v] for v in range(0,j+1,2))
    Uj=[mom(2,j) for j in range(L+1)]; Vj=[c*mom(1,j) for j in range(L+1)]
    C=[[mp.mpf(1)],[mp.mpf(0),mp.mpf(3)]]                    # C_j=P'_{j+1}
    for j in range(1,L): 
        nx=[mp.mpf(0)]*(j+2)
        for i,v in enumerate(C[j]): nx[i+1]+=(2*j+3)*v/(j+1)
        for i,v in enumerate(C[j-1]): nx[i]-=(j+2)*v/mp.mpf(j+1)
        C.append(nx)
    M_=[]
    for l in range(1,L+1):
        q=[mp.mpf(0)]*(L+2)
        for j,v in enumerate(C[l]): q[j+1]+=Uj[j]*v
        for j,v in enumerate(C[l-1]): q[j]-=Vj[j]*v
        M_.append([v/mp.sqrt(l+1) for v in q])
    W=[[mp.fsum(H[i][j]*r[j] for j in range(L+2)) for i in range(L+2)] for r in M_]
    S_=mp.matrix(L,L)
    for i in range(L):
        for j in range(L): S_[i,j]=mp.fsum(M_[i][k]*W[j][k] for k in range(L+2))
    inv=S_**-1; v=mp.matrix([mp.mpf(1)]*L)
    for _ in range(60): v=inv*v; nr=mp.norm(v); v=v/nr
    return mp.log(nr)/(2*L)

inc=sys.argv[1]; T=sys.argv[2]
with open(sys.argv[3],'w') as f:
    for L in map(int,sys.argv[4:]):
        v=physical(L,mp.mpf(T),mp.mpf(inc)); f.write(f"{inc} {T} {L} {mp.nstr(v,14)}\n"); f.flush()
