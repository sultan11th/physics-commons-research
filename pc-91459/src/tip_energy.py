# Floating-point infimum of the box functional F_N of proof.md section 9 (spectral elements, large N).
# F_N tends to Xi from below, so this is a second route to Xi that uses no box energy E_K.
# usage: python3 -I tip_energy.py SRC_DIR N degree
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def tip(N,p,oned,l=0.6484406277000335):
    w0=N**-.5
    bx=np.r_[0,np.geomspace(.7*w0,N,int(np.log(N/w0/.7)/np.log(1.8))+2)]
    dn=N-np.geomspace(.35*w0,N-1.2,int(np.log((N-1.2)/w0/.35)/np.log(1.8))+2)   # graded to the top corner
    by=np.unique(np.r_[0,.6,dn,N])
    X,gx,wx,Ax,Dx,_=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4); nx,ny=len(X),len(Y)
    M=lambda A,B,w:(A.T@sp.diags(w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr(); V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy)
    R=lambda x,y:np.hypot(x,y); f1=gx+l*np.sqrt(R(gx,N)+gx)/(2*R(gx,N)); f2=gy-l*np.sqrt(R(N,gy)-N)/(2*R(N,gy))
    ex=np.zeros(nx);ex[-1]=1; ey=np.zeros(ny);ey[-1]=1; b=np.kron(Ax.T@(wx*f1),ey)+np.kron(ex,Ay.T@(wy*f2))
    I=np.arange(nx*ny).reshape(nx,ny); left=I[0,1:]; inn=I[1:,1:].ravel(); al=np.r_[left,inn]; na,ni=len(al),len(inn)
    Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    XX=np.repeat(X,ny);YY=np.tile(Y,nx);s=np.sqrt(YY);t=XX*s
    u=s*np.sqrt(.6+(t+.35)**2)*(1-np.exp(-YY)); v=s*.85*np.exp(-.7*t-.4*t*t)*(1-np.exp(-YY)); x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
    def en(x):
        a=Pu@x;c=Pv@x; return .5*a@(K@a)+.5*c@(K@c)+.5*W@((V@a)**2*(V@c)**2)-b@a
    e0=en(x); pot=lambda c:V.T@sp.diags(W*c)@V
    for it in range(80):
        a=Pu@x;c=Pv@x;u=V@a;v=V@c
        G=Pu.T@(K@a+V.T@(W*u*v*v)-b)+Pv.T@(K@c+V.T@(W*v*u*u)); O=pot(2*u*v)
        H=Pu.T@(K+pot(v*v))@Pu+Pv.T@(K+pot(u*u))@Pv+Pu.T@O@Pv+Pv.T@O@Pu
        d=sla.spsolve(H.tocsc(),-G); st=1.
        if G@d>0: d=-G/abs(H.diagonal())
        while st>1e-6 and en(x+st*d)>e0+1e-11: st/=2
        x=x+st*d; e0=en(x)
        if abs(G@d)<1e-16*N**4: break
    # constant C_N, boundary integrals in regularised variables by Gauss on the same grid
    C=4*l/15*N**2.5-l*l*N/2+l*l*N/2*np.arcsinh(1)+N**4/3+N*(wx@(gx*(f1-gx)))+N*(wy@(gy*(f2-gy)))
    return e0+C,it,nx*ny
if __name__=="__main__":
    sys.path.insert(0,sys.argv[1]); from box_energy import oned
    N=float(sys.argv[2]); print('N=%g degree=%s inf F_N ~ %.9f (newton %d, nodes %d)'%((N,sys.argv[3])+tip(N,int(sys.argv[3]),oned)))
