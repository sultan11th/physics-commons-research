# Independent floating-point test of the endpoint law in one box (spectral elements, upper half symmetric).
# usage: python3 -I box_energy.py L H degree
import numpy as np, sys, scipy.sparse as sp, scipy.sparse.linalg as sla
from numpy.polynomial import legendre as Lg
l=0.64844062770003351741
def gll(p):
    c=np.zeros(p+1);c[p]=1; x=np.r_[-1,np.sort(Lg.legroots(Lg.legder(c)).real),1]; return x
def lag(xn,x):
    n=len(xn); V=Lg.legvander(xn,n-1); Vi=np.linalg.inv(V); A=Lg.legvander(x,n-1)@Vi
    D=np.zeros((len(x),n))
    for j in range(n):
        c=np.zeros(n);c[j]=1; D[:,j]=Lg.legval(x,Lg.legder(c)) if j else 0
    return A,D@Vi
def oned(br,p,q):
    xn=gll(p); g,w=Lg.leggauss(q); A,D=lag(xn,g); ne=len(br)-1; n=ne*p+1
    R=[];C=[];VA=[];VD=[];X=np.zeros(n);G=[];W=[]
    for e in range(ne):
        h=br[e+1]-br[e]; X[e*p:e*p+p+1]=br[e]+(xn+1)*h/2; G.append(br[e]+(g+1)*h/2); W.append(w*h/2)
        for i in range(q):
            for j in range(p+1): R.append(e*q+i);C.append(e*p+j);VA.append(A[i,j]);VD.append(D[i,j]*2/h)
    sh=(ne*q,n)
    d0=lag(xn,np.array([-1.]))[1][0]*2/(br[1]-br[0])
    return X,np.concatenate(G),np.concatenate(W),sp.csr_matrix((VA,(R,C)),sh),sp.csr_matrix((VD,(R,C)),sh),d0
def run(L,H,p,dl,s0=None,q=1.8):   # s0: smallest cell, graded to the corner because Z has a square root there
    dm=min(dl)
    s0=s0 or dm*0.1
    bx=np.r_[0,np.geomspace(s0,L,int(np.log(L/s0)/np.log(q))+2)]
    by=np.r_[0,np.geomspace(s0,H/2,int(np.log(H/2/s0)/np.log(q))+2)]
    X,gx,wx,Ax,Dx,d0=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4)
    nx,ny=len(X),len(Y); print('dof',nx*ny,flush=True)
    V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy); Wd=sp.diags(W)
    M=lambda A,B,w:(A.T@sp.diags(w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr()
    I=np.arange(nx*ny).reshape(nx,ny)
    inn=I[1:-1,1:].ravel(); left=I[0,1:]; al=np.r_[left,inn]
    pot=lambda c:(V.T@sp.diags(W*c)@V)
    # S
    s=np.zeros(nx*ny); s[inn]=(0.9*np.outer(np.sin(np.pi*X/L),np.sin(np.pi*Y/H)))[1:-1,1:].ravel()
    for it in range(40):
        q=V@s; g=(K@s+V.T@(W*(q**3-q)))[inn]; J=(K+pot(3*q*q-1))[inn][:,inn]
        d=sla.spsolve(J.tocsc(),-g); s[inn]+=d
        if abs(d).max()<1e-13: break
    q=V@s; Einf=.5*s@(K@s)+W@(q**4/4-q**2/2)
    # weak a(y): int a phi(0,.) = -(K s+ (s^3-s))_left ; and pointwise derivative
    a=d0@s.reshape(nx,ny)[:len(d0)]
    ag=Ay@a; Aq=2*l/3*(wy@np.abs(ag)**1.5)
    dy0=lag(gll(p),np.array([-1.]))[1][0]*2/(by[1]-by[0]); c=dy0@a[:len(dy0)]
    # Z
    KZ=(K+pot(3*q*q-1)).tocsr(); Z=np.zeros(nx*ny); Z[left]=l*np.sqrt(np.abs(a[1:]))
    Z[inn]=sla.spsolve(KZ[inn][:,inn].tocsc(),-(KZ[inn][:,left]@Z[left])); B=.5*Z@(KZ@Z)
    print(f'Einf(half)={Einf:.12f} A={Aq:.12f} B={B:.12f} c={c:.10f}',flush=True)
    XX=np.repeat(X,ny); aa=np.tile(np.sqrt(np.abs(a)),nx)
    na=len(al); ni=len(inn); out=[]
    # unknown: u on al, v on inn ; v(left)=u(left)
    P=sp.lil_matrix((nx*ny,na+ni)); Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    prev=None
    for dlt in dl:
        Kc=dlt**-4.
        if True:
            t=XX*aa/dlt; g=np.exp(-.9*t-.35*t*t)*.4
            r=dlt**(2/3)*c**(-1/3); yy=np.tile(Y,nx); ch=1-np.exp(-(yy/r)**1.0)
            u=s+dlt*Z*ch+dlt*aa*ch*g; v=dlt*aa*ch*(l+.4)*np.exp(-.7*t-.4*t*t)
            x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
        def en(x):
            u=V@(Pu@x);v=V@(Pv@x); return .5*(Pu@x)@(K@(Pu@x))+.5*(Pv@x)@(K@(Pv@x))+W@(-(u*u+v*v)/2+(u**4+v**4)/4+Kc/2*u*u*v*v)
        e0=en(x)
        for it in range(80):
            uu=Pu@x; vv=Pv@x; u=V@uu; v=V@vv
            G=Pu.T@(K@uu+V.T@(W*(-u+u**3+Kc*u*v*v)))+Pv.T@(K@vv+V.T@(W*(-v+v**3+Kc*v*u*u)))
            off=pot(2*Kc*u*v)
            Hh=Pu.T@(K+pot(-1+3*u*u+Kc*v*v))@Pu+Pv.T@(K+pot(-1+3*v*v+Kc*u*u))@Pv+Pu.T@off@Pv+Pv.T@off@Pu
            d=sla.spsolve(Hh.tocsc(),-G); st=1.
            if G@d>0: d=-G/abs(Hh.diagonal())
            while st>1e-5 and en(x+st*d)>e0+1e-14: st/=2
            x=x+st*d; e1=en(x); dec=abs(G@d); e0=e1
            if dec<1e-17: break
        # half box counts one end; N/(delta^(8/3) c^(2/3))
        N=e1-Einf+dlt*Aq-dlt**2*B; w=Pu@x-Pv@x
        print(f'delta={dlt:.6g} K={Kc:.3g} it={it} N={N:.6e} ratio={N/(dlt**(8/3)*c**(2/3)):.6f} minw={w.min():.1e}',flush=True)
        out.append(N/(dlt**(8/3)*c**(2/3)))
    z=np.array(dl)**(1/3); o=np.array(out)     # fit c0+c1 z+c3 z^3+c4 z^4, z=delta^(1/3)
    for m in range(4,len(dl)+1):
        F=np.array([[1,y,y**3,y**4] for y in z[-m:]]); co,*_=np.linalg.lstsq(F,o[-m:],rcond=None)
        print('fit through the last',m,'points: limit %.5f, slope %.4f, largest residual %.1e'%(co[0],co[1],abs(F@co-o[-m:]).max()))
if __name__=="__main__":
    L,H,p=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); s0=float(sys.argv[4])
    run(L,H,p,[.1,.07,.05,.035,.025,.0175,.0125,.00875,.00625,.0044,.003125],s0)
